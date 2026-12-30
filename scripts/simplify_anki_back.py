"""Simplify the answer of the two square-card decks without changing identities.

The published APKG is the input: keep the original note/card/deck IDs, notetype
and fields, all audio, and source content. Only Back and the note's modification
timestamp change. The unshown original context is still stored in Back as HTML
and page/source/topic tags remain searchable in Anki.

Example:
  python scripts/simplify_anki_back.py --out D:/separate-output
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ("arapca-anki-mp3-290.apkg", "arapca-anki-ses-destekli-290.apkg")
MODEL_ID = 1798578983972
HIDDEN_OPEN = '<div class="source-meta" hidden style="display:none" aria-hidden="true">'
HIDDEN_CLOSE = '</div>'
BACK = re.compile(r'(<b>[^<]+</b>)<br>(.+)', re.S)
SOURCE = re.compile(r' · PDF s\. (\d+) · (p\d+-\d+)$')


def simplify_back(back: str, tags: str) -> str:
    if HIDDEN_OPEN in back:
        return back
    match = BACK.fullmatch(back)
    if not match:
        raise ValueError("Unexpected Back layout; refusing to change a custom note")
    meaning, rest = match.groups()
    source = SOURCE.search(rest)
    if not source:
        raise ValueError("Source reference missing")
    page, key = source.groups()
    if {key.replace("-", "_"), f"pdf_p{int(page):02d}"} - set(tags.split()):
        raise ValueError("Expected source tags are missing")
    return meaning + HIDDEN_OPEN + rest + HIDDEN_CLOSE


def original_back(simplified: str) -> str:
    """Reconstruct the entire original Back, including contextual notes."""
    if HIDDEN_OPEN not in simplified or not simplified.endswith(HIDDEN_CLOSE):
        raise ValueError("Expected a preserved hidden source block")
    meaning, rest = simplified.split(HIDDEN_OPEN, 1)
    if not re.fullmatch(r'<b>[^<]+</b>', meaning):
        raise ValueError("Visible answer was not a single bold meaning")
    return meaning + "<br>" + rest.removesuffix(HIDDEN_CLOSE)


def open_collection(data: bytes) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.deserialize(data)
    return db


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build(src: Path, dest: Path) -> dict:
    if src.resolve() == dest.resolve():
        raise ValueError("Choose a separate output directory")
    with zipfile.ZipFile(src) as zin:
        if zin.testzip():
            raise ValueError("Invalid source ZIP")
        with open_collection(zin.read("collection.anki21")) as db:
            models = json.loads(db.execute("SELECT models FROM col").fetchone()[0])
            assert models[str(MODEL_ID)]["flds"][1]["name"] == "Back"
            rows = db.execute("SELECT id,mid,tags,flds,mod FROM notes ORDER BY id").fetchall()
            assert len(rows) == 290 and all(r[1] == MODEL_ID for r in rows)
            assert db.execute("SELECT count(*) FROM cards").fetchone()[0] == 290
            now = max(int(time.time()), max(row[4] for row in rows) + 1)
            changed = 0
            for nid, _, tags, raw, _ in rows:
                fields = raw.split("\x1f")
                before = fields[1]
                fields[1] = simplify_back(before, tags)
                if fields[1] != before:
                    assert original_back(fields[1]) == before
                    db.execute("UPDATE notes SET flds=?,mod=? WHERE id=?",
                               ("\x1f".join(fields), now, nid))
                    changed += 1
            if changed:
                db.execute("UPDATE col SET mod=?", (now * 1000,))
            db.commit()
            assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            result = db.serialize()
        dest.parent.mkdir(parents=True, exist_ok=True)
        # Copy every archive entry as-is except the actual collection DB.
        with zipfile.ZipFile(dest, "w") as zout:
            for item in zin.infolist():
                zout.writestr(item, result if item.filename == "collection.anki21" else zin.read(item.filename))
    return verify(src, dest) | {"changed": changed, "sha256": sha256(dest.read_bytes())}


def verify(src: Path, dest: Path) -> dict:
    """Compare packages exactly apart from the limited approved edit."""
    with zipfile.ZipFile(src) as zo, zipfile.ZipFile(dest) as zn:
        assert zo.namelist() == zn.namelist()
        assert zn.testzip() is None
        for name in zo.namelist():
            if name != "collection.anki21":
                assert zo.read(name) == zn.read(name), name
        with open_collection(zo.read("collection.anki21")) as old, open_collection(zn.read("collection.anki21")) as new:
            old.row_factory = new.row_factory = sqlite3.Row
            assert new.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            old_notes = [dict(r) for r in old.execute("SELECT * FROM notes ORDER BY id")]
            new_notes = [dict(r) for r in new.execute("SELECT * FROM notes ORDER BY id")]
            assert len(old_notes) == len(new_notes) == 290
            for a, b in zip(old_notes, new_notes):
                unchanged = set(a) - {"mod", "flds"}
                assert all(a[k] == b[k] for k in unchanged), a["id"]
                af, bf = a["flds"].split("\x1f"), b["flds"].split("\x1f")
                assert af[:1] + af[2:] == bf[:1] + bf[2:]
                if HIDDEN_OPEN in af[1]:
                    assert af[1] == bf[1] and a["mod"] == b["mod"]
                else:
                    assert original_back(bf[1]) == af[1] and b["mod"] > a["mod"]
            for table in ("cards", "revlog", "graves"):
                assert old.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall() == new.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall(), table
            a = dict(old.execute("SELECT * FROM col").fetchone())
            b = dict(new.execute("SELECT * FROM col").fetchone())
            assert all(a[k] == b[k] for k in set(a) - {"mod"}), "collection metadata changed"
            return {"notes": len(new_notes), "cards": new.execute("SELECT count(*) FROM cards").fetchone()[0],
                    "media": len(json.loads(zn.read("media"))), "guid_and_schedule_unchanged": True}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=ROOT / "anki")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    for name in PACKAGES:
        print(name, json.dumps(build(args.source / name, args.out / name), ensure_ascii=False))


if __name__ == "__main__":
    main()

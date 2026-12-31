"""Verify current square-card Anki downloads, source metadata and answer render.

Run standard structural/Chromium checks: python test_anki_sade.py
Also verify existing reviewed cards with official Anki backend:
    python test_anki_sade.py --baseline-dir /path/to/previous/anki --native
Install the optional native test dependency: anki==26.11.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import tempfile
import zipfile
from pathlib import Path

from scripts.simplify_anki_back import (
    HIDDEN_OPEN, MODEL_ID, PACKAGES, PRESET_ID, manual_layout, open_collection, original_back, simplify_back, verify,
)

ROOT = Path(__file__).resolve().parent


def structural(package: Path):
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None
        media = json.loads(z.read("media"))
        with open_collection(z.read("collection.anki21")) as db:
            assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            models = json.loads(db.execute("SELECT models FROM col").fetchone()[0])
            model = models[str(MODEL_ID)]
            assert (model["tmpls"][0]["qfmt"],model["tmpls"][0]["afmt"])==manual_layout(model)
            decks,configs=map(json.loads,db.execute("SELECT decks,dconf FROM col").fetchone())
            (did,),=db.execute("SELECT DISTINCT did FROM cards").fetchall()
            assert decks[str(did)]["conf"]==PRESET_ID and decks["1"]["conf"]==1
            assert not configs[str(PRESET_ID)]["autoplay"] and not configs[str(PRESET_ID)]["replayq"]
            assert configs["1"]["autoplay"] is True
            ignore={"id","name","mod","usn","autoplay","replayq"}
            assert {k:v for k,v in configs["1"].items() if k not in ignore}=={k:v for k,v in configs[str(PRESET_ID)].items() if k not in ignore}
            notes = db.execute("SELECT id,guid,tags,flds FROM notes ORDER BY id").fetchall()
            assert len(notes) == len({n[1] for n in notes}) == 290
            assert db.execute("SELECT count(*) FROM cards").fetchone()[0] == 290
            ids = set()
            speaker_count = 0
            media_refs = set()
            cases = []
            for _, _, tags, fields in notes:
                fields = fields.split("\x1f")
                front, back, speak, first_form = fields[:4]
                assert front and HIDDEN_OPEN in back and back.count(HIDDEN_OPEN) == 1
                orig = original_back(back)
                assert simplify_back(orig, tags) == back
                key = re.search(r' · (p\d+-\d+)$', orig).group(1)
                ids.add(key)
                if speak:
                    speaker_count += 1
                if len(fields) == 5 and fields[4]:
                    name = re.fullmatch(r'\[sound:([^]]+)\]', fields[4]).group(1)
                    media_refs.add(name)
                # Test each actual Back in Chromium with its answer wrapper.
                cases.append({"back": back, "expected": html.unescape(re.match(r'<b>([^<]+)</b>', orig).group(1))})
            assert len(ids) == 290 and speaker_count == 266
            assert media_refs == set(media.values())
            assert len(media_refs) == (266 if "mp3" in package.name else 0)
            print(package.name, "290 notes / 290 cards / source metadata / exact media references PASS")
            return cases, model


def browser(cases, model):
    from playwright.sync_api import sync_playwright
    chrome = os.environ.get("CHROME_PATH")
    fallback = Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    if not chrome and os.name == "nt" and fallback.exists():
        chrome = str(fallback)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, headless=True)
        for width in (320, 390, 1366):
            page = b.new_page(viewport={"width":width, "height":900})
            for cls in ("card", "card nightMode"):
                page.set_content('<body class="'+cls+'"><style>'+model["css"]+'</style>' + ''.join('<section class="meaning">'+case["back"]+'</section>' for case in cases)+'</body>')
                assert page.locator(".source-meta:visible").count() == 0
                assert page.locator(".source-meta").count() == 290
                assert page.locator(".meaning").all_inner_texts() == [case["expected"] for case in cases]
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            page.close()
            print(width, "px: all 290 answers show only meanings in both themes PASS")
        b.close()


def native_audio(col):
    # Native renderer emits the platform replay token instead of custom JS.
    playable = 0
    for cid, nid in col.db.all("SELECT id,nid FROM cards ORDER BY id"):
        card=col.get_card(cid)
        note=col.get_note(nid)
        assert not card.autoplay()
        assert not card.answer_av_tags()
        q, a=card.question(),card.answer()
        assert note["Front"] in q and HIDDEN_OPEN not in q
        assert '<main class="square">' not in a and '[anki:play:' not in a
        assert not '<small>' in q
        if note["Ses Metni"]:
            assert len(card.question_av_tags())==1 and "[anki:play:q:0]" in q
            playable+=1
        else:
            assert not card.question_av_tags() and "[anki:play:" not in q
    assert playable==266
    return playable


def native(old: Path, new: Path) -> None:
    # Real Anki core; no access to the user's collection.
    from anki.collection import Collection, ImportAnkiPackageOptions, ImportAnkiPackageRequest
    with tempfile.TemporaryDirectory(prefix="anki-manual-fresh-") as tmp:
        fresh=Collection(str(Path(tmp)/"collection.anki2"))
        try:
            fresh.import_anki_package(ImportAnkiPackageRequest(package_path=str(new),options=ImportAnkiPackageOptions(merge_notetypes=True,with_scheduling=False,with_deck_configs=True)))
            assert fresh.decks.get_config(1)["autoplay"] is True
            assert native_audio(fresh)==266
            print(new.name, "fresh import with deck configs ON: 290 autoplay OFF, 266 native front replay tokens, no answer audio; Default unaffected PASS")
        finally:
            fresh.close()
    with tempfile.TemporaryDirectory(prefix="anki-sade-test-") as tmp:
        col = Collection(str(Path(tmp)/"collection.anki2"))
        try:
            def imp(path):
                return col.import_anki_package(ImportAnkiPackageRequest(package_path=str(path), options=ImportAnkiPackageOptions(merge_notetypes=True,with_scheduling=False,with_deck_configs=False)))
            imp(old)
            before_ids = col.db.all("select id,guid from notes order by id")
            assert len(before_ids) == 290
            did = col.db.first("select did from cards order by id")[0]
            col.decks.select(did)
            # Simulate user-customized shared settings, which must survive
            # reimport without preset settings and cloning for this deck only.
            cfg=col.decks.get_config(1)
            cfg["new"]["perDay"]=7
            cfg["rev"]["perDay"]=123
            col.decks.update_config(cfg)
            default_before=col.decks.get_config(1)
            reviewed = []
            for _ in range(3):
                card = col.sched.getCard()
                assert card is not None
                col.sched.answerCard(card, 4)
                reviewed.append(card.id)
            schedules = col.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,odue,odid,flags,data from cards order by id")
            revlog = col.db.all("select * from revlog order by id")
            assert len(revlog) == 3 and len(set(reviewed)) == 3
            result=imp(new)
            assert col.db.all("select id,guid from notes order by id")==before_ids
            assert col.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,odue,odid,flags,data from cards order by id")==schedules
            assert col.db.all("select * from revlog order by id")==revlog
            assert len(result.log.updated)==290, result.log
            assert not result.log.new and not result.log.conflicting
            # Existing import without deck configs protects all preferences:
            # it intentionally leaves the existing audio setting unchanged.
            assert col.decks.get_config(1)==default_before
            assert col.get_card(schedules[0][0]).autoplay() is True
            # Clone current config, touching only manual audio for this deck.
            custom=col.decks.add_config("Arabic manual test",clone_from=col.decks.config_dict_for_deck_id(did))
            custom["autoplay"]=False
            custom["replayq"]=False
            col.decks.update_config(custom)
            col.decks.set_config_id_for_deck_dict(col.decks.get(did),custom["id"])
            assert col.decks.get_config(1)==default_before
            current=col.decks.config_dict_for_deck_id(did)
            assert current["new"]["perDay"]==7 and current["rev"]["perDay"]==123
            assert native_audio(col)==266
            assert col.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,odue,odid,flags,data from cards order by id")==schedules
            assert col.db.all("select * from revlog order by id")==revlog
            for (nid, _) in before_ids:
                note=col.get_note(nid)
                assert HIDDEN_OPEN in note["Back"]
                cid=col.db.first("select id from cards where nid=?",nid)[0]
                c=col.get_card(cid)
                assert HIDDEN_OPEN in c.answer()
                assert note["Front"] in c.question()
            print(new.name, "native Anki: 290 existing notes updated, 0 new, 3 real reviews preserved along with all scheduling/card IDs and personalized deck settings; manual replay PASS")
        finally:
            col.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--packages", type=Path,default=ROOT/"anki")
    parser.add_argument("--baseline-dir",type=Path)
    parser.add_argument("--native",action="store_true")
    args=parser.parse_args()
    if args.native:
        assert args.baseline_dir
    for name in PACKAGES:
        package=args.packages/name
        cases, model=structural(package)
        if args.baseline_dir:
            print("Exact baseline comparison:", verify(args.baseline_dir/name,package))
        browser(cases, model)
        if args.native:
            native(args.baseline_dir/name, package)


if __name__ == "__main__":
    main()

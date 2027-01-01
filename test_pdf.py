"""Public PDF asset integrity, navigation, and local download regression."""
from contextlib import closing
import functools, hashlib, html, http.server, json, os, re, sqlite3, tempfile, threading, unicodedata, zipfile
from pathlib import Path
from pypdf import PdfReader
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'pdf/manifest.json').read_text(encoding='utf-8'))
def pdf_href(name):return 'pdf/'+name+('?v=20270101-comics12' if name=='kelime-kartlari.pdf' else '')
expected={'kelime-kartlari.pdf':31,'temel-dilbilgisi.pdf':8,'fiil-aileleri.pdf':19,'fiil-edat.pdf':3,'fatiha.pdf':7,'ihlas-kevser.pdf':7}
docs=manifest['documents']
assert {x['file']:x['pages'] for x in docs}==expected
assert {p.name for p in (ROOT/'pdf').glob('*.pdf')}==set(expected)
def blobsha(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
assert set(manifest['sourceBlobSha'])=={'course-data.js','course.js','lessons.js'}
for f,h in manifest['sourceBlobSha'].items():
 b=(ROOT/f).read_bytes().replace(b'\r\n',b'\n')
 # Current repository normalizes JS line endings to LF.
 if f=='course.js' and blobsha(b)!=h:
  compat=manifest['compatibleWebCourse']
  assert blobsha(b)==compat['blobSha'],(f,h,blobsha(b))
  # The PDF generator only reads the quiz-exclusion ID set from course.js.
  review=re.search(r'const vocabReviewOnly=new Set\("([^"]+)"',b.decode('utf-8')).group(1).split()
  assert sorted(review)==compat['vocabReviewOnly'] and len(review)==31
 else:
  assert blobsha(b)==h,(f,h,blobsha(b))
data=json.loads((ROOT/'course-data.js').read_text(encoding='utf-8').removeprefix('const COURSE_DATA=').strip().removesuffix(';'))
# The public Anki package is the exact independently checked deck; verify all
# notes against live vocabulary, including the canonical short Turkish meaning.
anki=ROOT/'anki/kuranda-en-sik-gecen-kelimeler.apkg'
assert hashlib.sha256(anki.read_bytes()).hexdigest()=='e85acc5f828c3a563db1ce7cc2dc492f9bb56f3caaa9eb1f9733e8fb185d5bf5'
assert anki.stat().st_size==250074
vocab={c['id']:c for c in data['vocab']}
gloss=json.loads(re.search(r'const VOCAB_LEARNING_GLOSSES=Object\.freeze\((\{.*?\})\);',(ROOT/'course.js').read_text(encoding='utf8'),re.S).group(1))
with zipfile.ZipFile(anki) as z,tempfile.TemporaryDirectory() as temp:
 assert z.testzip() is None and set(z.namelist())=={'collection.anki2','media'}
 assert json.loads(z.read('media'))=={}
 db=Path(temp)/'collection.anki2';db.write_bytes(z.read(db.name))
 with closing(sqlite3.connect(db)) as con:
  assert con.execute('pragma integrity_check').fetchone()==('ok',)
  assert con.execute('select count(*) from notes').fetchone()==(340,)
  assert con.execute('select count(*) from cards').fetchone()==(340,)
  assert con.execute('select count(distinct nid),count(distinct did) from cards').fetchone()==(340,28)
  assert con.execute('select count(*) from revlog').fetchone()==(0,)
  assert con.execute('select distinct type,queue from cards').fetchall()==[(0,0)]
  assert con.execute('select count(*) from cards left join notes on cards.nid=notes.id where notes.id is null').fetchone()==(0,)
  seen=set();groups={}
  for fields,did in con.execute('select notes.flds,cards.did from notes join cards on cards.nid=notes.id'):
   ident,arabic,turkish,icon,topic,cue,context,source=map(html.unescape,fields.split(chr(31)))
   assert ident in vocab and ident not in seen
   c=vocab[ident];seen.add(ident)
   assert arabic==c['ar'] and turkish==(gloss.get(ident) or c.get('learningCounterpart') or c['tr'])
   assert icon and topic and 'İlim Talibi' in source
   groups.setdefault(c['group'],set()).add(did)
  assert seen==set(vocab) and len(groups)==28 and all(len(ids)==1 for ids in groups.values())
  deckinfo,modelinfo=con.execute('select decks,models from col').fetchone()
  assert 'İlim Talibi' in json.dumps(json.loads(deckinfo),ensure_ascii=False)
  assert not re.search(r'(?i)libfile_|file:///|@gmail\.com|@outlook\.com|private-review',deckinfo+modelinfo)
print('Anki: 340/340 Arabic/Turkish matching notes, 28 topics, new cards and exact package verified.')
for d in docs:
 f=ROOT/'pdf'/d['file']; b=f.read_bytes(); assert b.startswith(b'%PDF-') and len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']
 reader=PdfReader(f); assert len(reader.pages)==d['pages']
 text='\n'.join(x.extract_text() or '' for x in reader.pages)
 assert not re.search(r'(?i)(?:libfile_|file:///|[CD]:\\Users\\|@gmail\.com|@outlook\.com|private-review)',text+str(reader.metadata))
 for x in reader.pages:
  assert abs(float(x.mediabox.width)-595.28)<2 and abs(float(x.mediabox.height)-841.89)<2
  if d['file']!='kelime-kartlari.pdf': assert 'Öğrenme amaçlı' in x.extract_text()
  for a in x.get('/Annots',[]):
   obj=a.get_object();uri=obj.get('/A',{}).get('/URI','')
   if obj.get('/Dest') is not None:
    assert d['file']=='kelime-kartlari.pdf' and obj['/Dest'] in reader.named_destinations
   else: assert uri.startswith(('https://www.ilimtalibi.com/','https://cisey.github.io/arapca-atolyesi/')),uri
 for name,key in [('fiil-aileleri.pdf','verbs'),('fiil-edat.pdf','edat')]:
  if d['file']==name:
   assert all(text.count(x['id'])==1 for x in data[key])
 assert d['bytes']<5_000_000
 if d['file']=='kelime-kartlari.pdf':
  cover=reader.pages[0].extract_text()
  assert 'Kur’an’da' in cover and 'Kelime Çalışma Kartları' in cover and '340' not in cover
  expected_pages=[{'page':i,'group':g['id'],'ids':[c['id'] for c in data['vocab'] if c['group']==g['id']]} for i,g in enumerate(data['vocabGroups'],3)]
  assert manifest['vocabCardPages']==expected_pages
  assert len({k for x in expected_pages for k in x['ids']})==340
  assert not any(c['id'] in text for c in data['vocab'])
  assert len(reader.pages[1]['/Annots'])==29 and len(reader.pages[-1]['/Annots'])==4
  dests={str(a.get_object()['/Dest']) for a in reader.pages[1]['/Annots']}
  assert dests=={'/'+g['id'] for g in data['vocabGroups']}|{'/source'}
  for xp in expected_pages:
   idx=xp['page']-1
   dst=reader.named_destinations['/'+xp['group']]
   assert reader.get_destination_page_number(dst)==idx
   pagetxt=reader.pages[idx].extract_text()
   assert f"{len(xp['ids'])} kart" in pagetxt and f"{idx+1:02d} / 31" in pagetxt
   assert 'Kaynak Ve Teşekkür' not in pagetxt and 'Kullanım izni:' not in pagetxt
  assert reader.get_destination_page_number(reader.named_destinations['/source'])==30
  toc=reader.pages[1].extract_text()
  for expected_title,page_idx in [('Fiiller Ve Ameller',24),('İyi Dilekler',25),('Fiil Ve İsim Ekleri',12),('Resûller Ve Adlar',18),('Üstün İsimler',16)]:
   assert expected_title in toc and expected_title in reader.pages[page_idx].extract_text()
  assert 'Kaynak Ve Teşekkür' in toc
  final=reader.pages[-1].extract_text()
  assert 'Kaynak Ve Teşekkür' in final
  assert 'İlim Talibi' in final and 'uzman denetimi henüz' in final and '500 kelimenin tamamı anlamına gelmez' in final
assert sum(x['bytes'] for x in docs)<5_500_000
lessons=json.loads((ROOT/'lessons.js').read_text(encoding='utf-8').removeprefix('const LESSONS = ').strip().removesuffix(';'))
for name,rows in [('temel-dilbilgisi.pdf',data['grammar']),('fatiha.pdf',lessons[:7]),('ihlas-kevser.pdf',lessons[7:])]:
 for page,row in zip(PdfReader(ROOT/'pdf'/name).pages,rows,strict=True):
  got=re.findall(r'\b(\d+)-([ABC])\b',page.extract_text())
  want=[(str(j),chr(65+(q[2] if isinstance(q,list) else q['correct']))) for j,q in enumerate(row['questions'],1)]
  assert got==want,(name,got,want)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as srv:
 threading.Thread(target=srv.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{srv.server_port}/{ROOT.name}/'
 with sync_playwright() as p:
  path=os.environ.get('CHROME_PATH')
  if not path and os.name=='nt':
   c=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe');path=str(c) if c.exists() else None
  browser=p.chromium.launch(executable_path=path,headless=True)
  for width in (320,390,1366):
   cx=browser.new_context(viewport={'width':width,'height':900},color_scheme='light',accept_downloads=True)
   cx.route('**/*',lambda route:route.continue_() if route.request.url.startswith(base) else route.abort())
   pg=cx.new_page();errors=[]; pg.on('pageerror',lambda e:errors.append(str(e)))
   for url in [base,base+'course.html#vocab']:
    pg.goto(url);pg.locator('#theme').wait_for()
    menu=pg.locator('.pdf-menu');summary=menu.locator('summary');panel=menu.locator('.pdf-panel')
    assert not panel.is_visible()
    for theme in ('light','dark'):
     if pg.locator('html').get_attribute('data-theme')!=theme: pg.locator('#theme').click()
     summary.focus();pg.keyboard.press('Enter');assert panel.is_visible()
     assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
     box=panel.bounding_box();assert box and box['x']>=0 and box['x']+box['width']<=width+1
     assert panel.locator('a').count()==7
     assert panel.locator('a strong').all_text_contents()==['Kelime Kartları','Anki Destesi','Temel Dilbilgisi','Fiil Aileleri','Fiil + Edat','Fâtiha','İhlâs Ve Kevser']
     assert {a.get_attribute('href') for a in panel.locator('a').all()}=={pdf_href(n) for n in expected}|{'anki/kuranda-en-sik-gecen-kelimeler.apkg'}
     assert all(a.bounding_box()['height']>=44 for a in panel.locator('a').all())
     if width==390 and url==base and os.environ.get('PDF_SCREENSHOT_DIR'):
      pg.screenshot(path=str(Path(os.environ['PDF_SCREENSHOT_DIR'])/f'menu-{theme}.png'))
     pg.keyboard.press('Escape');assert not panel.is_visible();assert summary.evaluate('x=>document.activeElement===x')
     summary.click();pg.mouse.click(width-1,1);assert not panel.is_visible()
    summary.click()
    # Actual browser download of every direct link, exact bytes and no external services.
    for i,d in enumerate(docs):
     if i:summary.click()
     with pg.expect_download() as dl:
      panel.locator(f'a[href="{pdf_href(d["file"])}"]').click()
     assert dl.value.suggested_filename==d['file']
     assert hashlib.sha256(Path(dl.value.path()).read_bytes()).hexdigest()==d['sha256']
    assert not panel.is_visible()
    summary.click()
    with pg.expect_download() as dl:panel.locator('a[href$=".apkg"]').click()
    assert dl.value.suggested_filename=='kuranda-en-sik-gecen-kelimeler.apkg'
    assert dl.value.path().read_bytes()==(ROOT/'anki/kuranda-en-sik-gecen-kelimeler.apkg').read_bytes()
    assert not panel.is_visible()
    pg.goto(base+'pdf-notlari.html#anki');pg.locator('#anki h2').wait_for()
    with pg.expect_download() as dl:pg.locator('#anki a[download]').click()
    assert dl.value.path().read_bytes()==(ROOT/'anki/kuranda-en-sik-gecen-kelimeler.apkg').read_bytes()
    pg.goto(url)
    pg.wait_for_function('navigator.serviceWorker.controller !== null')
    cx.set_offline(True);pg.reload();summary.click();assert panel.is_visible()
    assert 'internet gerekir' in panel.inner_text().lower()
    pg.keyboard.press('Escape');cx.set_offline(False)
   assert not errors,errors
   print(f'{width}px: both themes, both Pages, keyboard, PDF and Anki downloads and offline menu passed')
   cx.close()
  browser.close()
 srv.shutdown()
print('6 PDFs, 75 pages; source hashes, manifest card coverage, internal destinations and local assets verified.')

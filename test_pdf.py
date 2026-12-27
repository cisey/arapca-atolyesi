"""Public PDF asset integrity, navigation, and local download regression."""
import functools, hashlib, http.server, json, os, re, threading
from pathlib import Path
from pypdf import PdfReader
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'pdf/manifest.json').read_text(encoding='utf-8'))
expected={'kelime-kartlari.pdf':28,'temel-dilbilgisi.pdf':8,'fiil-aileleri.pdf':19,'fiil-edat.pdf':3,'fatiha.pdf':7,'ihlas-kevser.pdf':7}
docs=manifest['documents']
assert {x['file']:x['pages'] for x in docs}==expected
assert {p.name for p in (ROOT/'pdf').glob('*.pdf')}==set(expected)
def blobsha(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
assert set(manifest['sourceBlobSha'])=={'course-data.js','course.js','lessons.js'}
for f,h in manifest['sourceBlobSha'].items():
 b=(ROOT/f).read_bytes().replace(b'\r\n',b'\n')
 # Current repository normalizes JS line endings to LF.
 assert blobsha(b)==h,(f,h,blobsha(b))
data=json.loads((ROOT/'course-data.js').read_text(encoding='utf-8').removeprefix('const COURSE_DATA=').strip().removesuffix(';'))
for d in docs:
 f=ROOT/'pdf'/d['file']; b=f.read_bytes(); assert b.startswith(b'%PDF-') and len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']
 reader=PdfReader(f); assert len(reader.pages)==d['pages']
 text='\n'.join(x.extract_text() or '' for x in reader.pages)
 assert not re.search(r'(?i)(?:libfile_|file:///|[CD]:\\Users\\|@gmail\.com|@outlook\.com|private-review)',text+str(reader.metadata))
 for x in reader.pages:
  assert abs(float(x.mediabox.width)-595.28)<2 and abs(float(x.mediabox.height)-841.89)<2
  assert 'Öğrenme amaçlı' in x.extract_text()
  for a in x.get('/Annots',[]):
   obj=a.get_object();uri=obj.get('/A',{}).get('/URI','')
   assert uri.startswith(('https://www.ilimtalibi.com/','https://cisey.github.io/arapca-atolyesi/')),uri
 for name,key in [('kelime-kartlari.pdf','vocab'),('fiil-aileleri.pdf','verbs'),('fiil-edat.pdf','edat')]:
  if d['file']==name:
   assert all(text.count(x['id'])==1 for x in data[key])
assert sum(x['bytes'] for x in docs)<2_000_000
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
     assert panel.locator('a').count()==6
     assert {a.get_attribute('href') for a in panel.locator('a').all()}=={'pdf/'+n for n in expected}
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
      panel.locator(f'a[href="pdf/{d["file"]}"]').click()
     assert dl.value.suggested_filename==d['file']
     assert hashlib.sha256(Path(dl.value.path()).read_bytes()).hexdigest()==d['sha256']
    assert not panel.is_visible()
    pg.wait_for_function('navigator.serviceWorker.controller !== null')
    cx.set_offline(True);pg.reload();summary.click();assert panel.is_visible()
    assert 'internet gerekir' in panel.inner_text().lower()
    pg.keyboard.press('Escape');cx.set_offline(False)
   assert not errors,errors
   print(f'{width}px: both themes, both Pages, keyboard, all 12 PDF downloads and offline menu passed')
   cx.close()
  browser.close()
 srv.shutdown()
print('6 PDFs, 72 A4 sheets, source hashes/IDs and local assets verified.')

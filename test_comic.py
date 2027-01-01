"""Twelve approved noncommercial comics: exact media, old PDF URL, real Chromium playback and offline paths."""
from pathlib import Path
import hashlib,json,re,os,threading,http.server,functools,sys
from html.parser import HTMLParser
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent
NAME='kayip-anahtarin-pesinde.html'
URL='https://cisey.github.io/arapca-atolyesi/'+NAME
PAGES=['bir-album-uc-nesil.html','bir-bahcenin-bereketi.html','bir-gun-bin-isaret.html','bir-iyilik-gunu.html','bir-senlik-on-iki-karsilastirma.html','evden-kasabaya.html','keremin-iyilik-gunu.html','kutuphanede-gonullu-ekip.html','mavi-defter-nerede.html','toplulugun-sozlugu.html',NAME,'firtinadan-sonra.html']
m=json.loads((ROOT/'media/cizgi-hikayeler-manifest.json').read_text(encoding='utf8'))
assert [s['page'] for s in m['stories']]==PAGES
COUNTS={s['page']:len(s['cards']) for s in m['stories']}
assert [COUNTS[p] for p in PAGES]==[12,12,12,12,12,12,12,11,12,12,12,12]
assert m['audio_license']=='ByteAI Non-Commercial License v1.0'
assert m['model_revision']=='90817724610644fcafc2e76d5af4a50846cc9eed'
ids=[]
class ComicParser(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.image=[];self.audio=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='article' and a.get('class')=='story-card':self.ids.append(a['data-source-id'])
  if tag=='img' and a.get('class')=='art':self.image.append(a['src'])
  if tag=='button' and a.get('class')=='arabic-audio':self.audio.append(a['data-audio'])
  if tag=='audio':assert 'autoplay' not in a
sw=(ROOT/'sw.js').read_text()
for s in m['stories']:
 p=ROOT/s['page'];source=p.read_text(encoding='utf8');html=ComicParser();html.feed(source)
 assert len(html.ids)==COUNTS[s['page']] and html.ids==[c['id'] for c in s['cards']]
 assert html.image==[c['image']['path'] for c in s['cards']] and html.audio==[c['audio']['path'] for c in s['cards']]
 assert './'+s['page'] in sw
 for c in s['cards']:
  ids.append(c['id'])
  for kind in ['image','audio']:
   a=c[kind];b=(ROOT/a['path']).read_bytes();assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256'];assert './'+a['path'] in sw
 assert 'issuecomment' not in source and 'chatgpt.site' not in source and 'cisey/cisey' not in source and 'data:image/' not in source and 'data:audio/' not in source
assert len(ids)==len(set(ids))==143
license=(ROOT/'media/licenses/BYTEAI-NC-LICENSE.txt').read_text(encoding='utf8')
assert 'ByteAI Non-Commercial License v1.0' in license and 'audio/outputs' in license and 'THIRD-PARTY LICENSE NOTICES' in license
rights=(ROOT/'cizgi-hikayeler-kaynak.html').read_text(encoding='utf8')
assert 'ticari amaç taşımaz' in rights and 'MIT dahil' in rights and '90817724610644fcafc2e76d5af4a50846cc9eed' in rights
assert 'review_issues' not in json.dumps(m) and 'owner_review' not in json.dumps(m) and 'issuecomment' not in json.dumps(m)
index=(ROOT/'index.html').read_text(encoding='utf8')
assert index.count('href="cizgi-hikayeler.html"')==1 and 'Çizgi Hikâyeler' in index
pdf=PdfReader(ROOT/'pdf/kelime-kartlari.pdf')
pdfmanifest=json.loads((ROOT/'pdf/manifest.json').read_text(encoding='utf8'))
expected_links=[(x['page'],x['url']) for x in pdfmanifest['vocabComicLinks']['links']]
valid_urls={'https://cisey.github.io/arapca-atolyesi/'+p for p in PAGES}
links=[(i+1,a.get_object().get('/A',{}).get('/URI')) for i,p in enumerate(pdf.pages) for a in p.get('/Annots',[]) if a.get_object().get('/A',{}).get('/URI') in valid_urls]
assert links==expected_links and len(links)==12 and (7,URL) in links
assert set(u for _,u in links)==valid_urls
for page,url in links:assert 'Çizgiromanla çalış' in pdf.pages[page-1].extract_text()
groups={x['group']:set(x['ids']) for x in pdfmanifest['vocabCardPages']}
story_ids={x['page']:set(c['id'] for c in x['cards']) for x in m['stories']}
for link in pdfmanifest['vocabComicLinks']['links']:
 page=link['url'].rsplit('/',1)[-1];g=link['group'];actual=story_ids[page]
 if g=='g5':assert len(actual&groups[g])==10 and len(actual)==12
 else:assert actual==groups[g],(g,page)
print('Static: 12 approved stories, 143 images + 143 voices hash/size, 12 exact PDF topic URIs, license and no private-review fields PASS')
if '--static' in sys.argv:sys.exit(0)
from playwright.sync_api import sync_playwright
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT))) as server:
 threading.Thread(target=server.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{server.server_port}/'
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME_PATH'),headless=True,args=['--mute-audio'])
  for width in [320,390,1366]:
   ctx=b.new_context(viewport={'width':width,'height':900},color_scheme='light')
   pg=ctx.new_page(); errors=[]; pg.on('pageerror',lambda e:errors.append(str(e)))
   pg.add_init_script("window.starts=[];document.addEventListener('playing',e=>{if(e.target.id==='comic-audio')window.starts.push(e.target.currentSrc)},true)")
   pg.goto(base+'index.html');pg.wait_for_function('navigator.serviceWorker.controller!==null')
   pg.locator('#theme').click();assert pg.locator('html').get_attribute('data-theme')=='dark'
   pg.locator('.path-extra a[href="cizgi-hikayeler.html"]').click();pg.wait_for_url(base+'cizgi-hikayeler.html')
   assert pg.locator('.comic-link').count()==12 and pg.locator('html').get_attribute('data-theme')=='dark'
   assert pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
   # Existing vocabulary topic link still opens the exact old URL.
   pg.goto(base+'kelimeler.html#vocab');pg.locator('#group').select_option('g5')
   x=pg.locator('[data-comic-group="g5"] a');assert x.is_visible()
   pg.locator('#group').select_option('g1');assert not x.is_visible()
   pg.locator('#group').select_option('g5');x.click();pg.wait_for_url(base+NAME)
   assert pg.locator('.story-card').count()==12 and pg.evaluate('window.starts.length')==0
   ctx.set_offline(True)
   for page_name in PAGES:
    pg.goto(base+'cizgi-hikayeler.html')
    pg.locator('.comic-link[href="'+page_name+'"]').click();pg.wait_for_url(base+page_name)
    assert pg.locator('.story-card').count()==COUNTS[page_name] and pg.evaluate('window.starts.length')==0
    assert pg.locator('html').get_attribute('data-theme')=='dark'
    for theme in ['light','dark']:
     if pg.locator('html').get_attribute('data-theme')!=theme:pg.locator('#theme').click()
     assert pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
    for im in pg.locator('.art').all():
     im.scroll_into_view_if_needed();im.evaluate('(x)=>x.decode()');assert im.evaluate('(x)=>x.naturalWidth>0')
    buttons=pg.locator('.arabic-audio').all();tested=buttons if width==390 else buttons[:2]
    for i,btn in enumerate(tested):
     before=pg.evaluate('window.starts.length');expected=btn.get_attribute('data-audio');btn.click()
     pg.wait_for_function('(n)=>window.starts.length===n+1',arg=before,timeout=5000)
     assert pg.url==base+page_name and pg.evaluate('window.starts.at(-1)').endswith(expected)
     if i:assert tested[i-1].get_attribute('aria-pressed')=='false'
    assert not pg.locator('.audio-error:visible').count()
    pg.reload();pg.locator('.story-card').first.wait_for();assert pg.evaluate('window.starts.length')==0
   assert not errors,errors
   ctx.close();print(f'Chromium {width}px: 12 stories, images, light/dark, offline, manual same-page playback PASS')
  b.close()


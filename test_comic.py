"""Approved noncommercial comic: source integrity, PDF link, manual playback."""
from pathlib import Path
import base64,hashlib,json,re,os,threading,http.server,functools
from pypdf import PdfReader
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
NAME='kayip-anahtarin-pesinde.html'
URL='https://cisey.github.io/arapca-atolyesi/'+NAME
s=(ROOT/NAME).read_text(encoding='utf8')
audio=json.loads(re.search(r'const AUDIO_DATA=(\{.*?\});\nlet player=',s,re.S).group(1))
ids=['p10-112','p8-053','p8-054','p8-047','p8-051','p8-048','p8-056','p8-049','p8-050','p8-052','p8-055','p10-108']
assert list(audio)==ids
for a in audio.values():assert hashlib.sha256(base64.b64decode(a['base64'])).hexdigest()==a['sha256']
assert len(re.findall('data:image/jpeg;base64,',s))==12
assert 'ByteAI Non-Commercial License v1.0' in s and '90817724610644fcafc2e76d5af4a50846cc9eed' in s
assert not re.search(r'<audio\b[^>]*autoplay',s,re.I)
pdf=PdfReader(ROOT/'pdf/kelime-kartlari.pdf')
links=[(i+1,a.get_object().get('/A',{}).get('/URI')) for i,p in enumerate(pdf.pages) for a in p.get('/Annots',[]) if a.get_object().get('/A',{}).get('/URI')==URL]
assert links==[(7,URL)] and 'Çizgiromanla çalış' in pdf.pages[6].extract_text()
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT))) as server:
 threading.Thread(target=server.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{server.server_port}/'
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROME_PATH'),headless=True,args=['--mute-audio'])
  for width in [320,390,1366]:
   ctx=b.new_context(viewport={'width':width,'height':900},color_scheme='light')
   pg=ctx.new_page()
   pg.add_init_script("""window.starts=[]; const OriginalAudio=window.Audio; window.Audio=function(...args){const a=new OriginalAudio(...args);a.addEventListener('playing',()=>window.starts.push(a.src.slice(0,25)));return a};""")
   pg.goto(base+'kelimeler.html#vocab')
   pg.evaluate('navigator.serviceWorker.ready')
   pg.wait_for_function('navigator.serviceWorker.controller!==null')
   pg.locator('#group').select_option('g5')
   a=pg.locator('[data-comic-group="g5"] a')
   assert a.is_visible()
   pg.locator('#group').select_option('g1')
   assert not a.is_visible()
   pg.locator('#group').select_option('g5')
   a.click()
   pg.wait_for_url(base+NAME)
   assert pg.locator('.story-card').count()==12 and pg.evaluate('window.starts.length')==0
   assert pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
   for img in pg.locator(".art").all():
    img.scroll_into_view_if_needed();img.evaluate("(x)=>x.decode()");assert img.evaluate("(x)=>x.naturalWidth>0")
   ctx.set_offline(True)
   for btn in pg.locator('.arabic-audio').all():
    before=pg.evaluate('window.starts.length')
    btn.click();pg.wait_for_function('(n)=>window.starts.length===n+1',arg=before,timeout=5000)
   assert pg.evaluate('window.starts.length')==12
   assert not pg.locator('.audio-error:visible').count()
   pg.reload();pg.locator('.story-card').first.wait_for()
   assert pg.locator('.story-card').count()==12 and pg.evaluate('window.starts.length')==0
   ctx.close()
  b.close()
print('Comic: 12 images and voices, exact target PDF link, manual offline playback 320/390/1366')

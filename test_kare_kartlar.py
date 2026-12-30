"""Kare cards: exact source coverage, mock voice dispatch, real Chromium downloads and offline entry."""
import os, json, base64, functools, http.server, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
raw=(ROOT/'kare-kartlar.html').read_text(encoding='utf8')
words=json.loads(raw.split('const words=',1)[1].split(';\n',1)[0]); vocab=json.loads((ROOT/'course-data.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))['vocab']; v={x['id']:x for x in vocab}
assert len(words)==len(v)==340 and {w['id'] for w in words}==set(v)
assert all(w['sourceAr']==v[w['id']]['sourceAr'] and w['sourceGloss']==v[w['id']]['sourceGloss'] for w in words)
assert sum(bool(w['speak']) for w in words)==313
pkg=(ROOT/'anki/arapca-anki-ses-destekli-290.apkg').read_bytes(); downloads=json.loads(raw.split('const downloads=',1)[1].split(';\n',1)[0]); assert base64.b64decode(downloads['sesli']['base64'])==pkg
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as srv:
 server_thread=threading.Thread(target=srv.serve_forever,daemon=True); server_thread.start(); base=f'http://127.0.0.1:{srv.server_port}/{ROOT.name}/'
 with sync_playwright() as p:
  chrome=os.environ.get('CHROME_PATH'); fallback=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
  if not chrome and os.name=='nt' and fallback.exists(): chrome=str(fallback)
  b=p.chromium.launch(executable_path=chrome,headless=True)
  for width in (320,390,1366):
   c=b.new_context(viewport={'width':width,'height':900},accept_downloads=True,color_scheme='light')
   c.add_init_script('''window.__calls=[];window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}};const v={name:"mock Arabic",lang:"ar-SA",voiceURI:"ar",localService:true};const remote={name:"remote Arabic",lang:"ar-SA",voiceURI:"remote",localService:false};Object.defineProperty(window,"speechSynthesis",{value:{getVoices:()=>[v,remote],cancel(){},addEventListener(){},speak(u){__calls.push({text:u.text,rate:u.rate,lang:u.lang});u.onstart?.();u.onend?.()}}});''')
   page=c.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(base+'index.html');page.wait_for_function('navigator.serviceWorker.controller!==null');page.get_by_role('link',name='Kare Kelime Kartları',exact=False).click();page.wait_for_url(base+'kare-kartlar.html');page.locator('.tile').first.wait_for()
   assert page.locator('#pageinfo').inner_text().split(' / ')[1].startswith('340'); seen=set()
   while True:
    seen.update(page.locator('.tile').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.id)'))
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,page.locator('#pageinfo').inner_text())
    if page.locator('#next').is_disabled():break
    page.locator('#next').click()
   assert seen==set(v)
   page.locator('#study').select_option('main');assert '290' in page.locator('#pageinfo').inner_text() or '290' in page.locator('#study option:checked').inner_text()
   assert page.locator('#voices option').count()==1
   page.locator('details summary').filter(has_text='Ses seçenekleri').click();page.locator('#speed').select_option('0.65');page.locator('.tile .card').first.click();call=page.evaluate('__calls.at(-1)');assert call=={'text':'هَذَا','rate':0.65,'lang':'ar-SA'}
   page.locator('#hide').click();assert page.locator('.tr.hidden-meaning').count()>0
   with page.expect_download() as dl:page.locator('#export').click()
   assert dl.value.suggested_filename=='arapca-anki-ses-destekli-290.apkg' and dl.value.path().read_bytes()==pkg
   page.locator('button[data-view=mobile]').click();assert page.locator('html').get_attribute('data-view')=='mobile';page.locator('button[data-view=desktop]').click();assert page.locator('html').get_attribute('data-view')=='desktop';page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='dark'
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   c.set_offline(True);page.reload();page.locator('.tile').first.wait_for();assert not errors,errors
   print(f'{width}px: 340 IDs, view/theme, local mock TTS, exact Anki download and offline reload PASS');c.close()
  b.close()
 srv.shutdown();server_thread.join(timeout=5)

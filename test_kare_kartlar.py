"""Kare cards: exact source coverage, actual MP3 playback, real Chromium downloads and offline entry."""
import os, json, base64, functools, http.server, threading, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
raw=(ROOT/'kare-kartlar.html').read_text(encoding='utf8')
words=json.loads(raw.split('const words=',1)[1].split(';\n',1)[0]); vocab=json.loads((ROOT/'course-data.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))['vocab']; v={x['id']:x for x in vocab}
assert len(words)==len(v)==340 and {w['id'] for w in words}==set(v)
assert all(w['sourceAr']==v[w['id']]['sourceAr'] and w['sourceGloss']==v[w['id']]['sourceGloss'] for w in words)
assert sum(bool(w['speak']) for w in words)==313
pkg=(ROOT/'anki/arapca-anki-mp3-290.apkg').read_bytes(); downloads=json.loads(raw.split('const downloads=',1)[1].split(';\n',1)[0]); assert downloads['sesli']['url']=='anki/arapca-anki-mp3-290.apkg'
manifest=json.loads((ROOT/'docs/kare-kartlar-ses-manifest.json').read_text(encoding="utf8")); audio=json.loads((ROOT/'kare-kartlar-ses.js').read_text(encoding="utf8").split('Object.freeze(',1)[1].split(');',1)[0]);assert set(audio)==set(manifest)=={w['id'] for w in words if w['speak']};assert all(hashlib.sha256(base64.b64decode(audio[k])).hexdigest()==manifest[k]['sha256'] for k in audio);assert all(manifest[w['id']]['text']==w['speak'] for w in words if w['speak'])
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as srv:
 server_thread=threading.Thread(target=srv.serve_forever,daemon=True); server_thread.start(); base=f'http://127.0.0.1:{srv.server_port}/{ROOT.name}/'
 with sync_playwright() as p:
  chrome=os.environ.get('CHROME_PATH'); fallback=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
  if not chrome and os.name=='nt' and fallback.exists(): chrome=str(fallback)
  b=p.chromium.launch(executable_path=chrome,headless=True)
  migration=b.new_context(color_scheme='dark')
  old=migration.new_page()
  old.add_init_script("if(!localStorage.getItem('arapca-theme'))localStorage.setItem('ar-kare-full-theme','light')")
  old.goto(base+'kelimeler.html#vocab')
  assert old.locator('html').get_attribute('data-theme')=='light'
  assert old.evaluate("localStorage.getItem('arapca-theme')")=='light'
  migration.close()
  for width in (320,390,1366):
   c=b.new_context(viewport={'width':width,'height':900},accept_downloads=True,color_scheme='light')
   c.add_init_script("Object.defineProperty(window,'speechSynthesis',{value:undefined});window.SpeechSynthesisUtterance=undefined;")
   page=c.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   # Reproduce a conflicting older square-card preference under a dark OS.
   # The main site choice must win and round-trip, including browser history.
   page.emulate_media(color_scheme='dark')
   page.goto(base+'index.html');page.wait_for_function('navigator.serviceWorker.controller!==null')
   page.evaluate("localStorage.setItem('ar-kare-full-theme','dark')")
   assert page.locator('html').get_attribute('data-theme')=='dark'
   page.locator('#theme').click()
   assert page.locator('html').get_attribute('data-theme')=='light'
   page.get_by_role('link',name='Kare Kelime Kartları',exact=False).click();page.wait_for_url(base+'kare-kartlar.html');page.locator('.tile').first.wait_for()
   assert page.locator('html').get_attribute('data-theme')=='light'
   page.locator('#theme').click()
   assert page.evaluate("localStorage.getItem('arapca-theme')")=='dark'
   page.go_back()
   assert page.locator('html').get_attribute('data-theme')=='dark'
   page.locator('#theme').click()
   for path in ('kelimeler.html#vocab','dilbilgisi.html#grammar','tekrar.html','sureler.html','gunluk.html','pdf-notlari.html','kaynaklar.html','course.html','kare-kartlar.html'):
    page.goto(base+path)
    assert page.locator('html').get_attribute('data-theme')=='light',(width,path)
   tab=c.new_page();tab.goto(base+'index.html');tab.locator('#theme').click()
   page.wait_for_function("document.documentElement.dataset.theme==='dark'")
   assert page.locator('#theme').get_attribute('aria-pressed')=='true'
   tab.locator('#theme').click()
   page.wait_for_function("document.documentElement.dataset.theme==='light'")
   tab.close()
   assert page.locator('#theme').get_attribute('aria-pressed')=='false'
   assert page.locator('#pageinfo').inner_text().split(' / ')[1].startswith('340'); seen=set()
   while True:
    seen.update(page.locator('.tile').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.id)'))
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,page.locator('#pageinfo').inner_text())
    if page.locator('#next').is_disabled():break
    page.locator('#next').click()
   assert seen==set(v)
   page.locator('#study').select_option('main');assert '290' in page.locator('#pageinfo').inner_text() or '290' in page.locator('#study option:checked').inner_text()
   page.locator('details summary').filter(has_text='Ses seçenekleri').click();page.locator('#speed').select_option('0.65');page.locator('.tile .card').first.click(); page.wait_for_function("activeAudio!==null && activeAudio.currentTime>0.03 && activeAudio.readyState>=2");assert page.evaluate('activeAudio.playbackRate')==0.65;assert page.evaluate('activeAudio.src.startsWith(\"data:audio/mpeg;base64,\")');page.locator('#stop').click()
   page.locator('#hide').click();assert page.locator('.tr.hidden-meaning').count()>0
   with page.expect_download() as dl:page.locator('#export').click()
   assert dl.value.suggested_filename=='arapca-anki-mp3-290.apkg' and dl.value.path().read_bytes()==pkg
   page.locator('button[data-view=mobile]').click();assert page.locator('html').get_attribute('data-view')=='mobile';page.locator('button[data-view=desktop]').click();assert page.locator('html').get_attribute('data-view')=='desktop';page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='dark'
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   c.set_offline(True);page.reload();page.locator('.tile').first.wait_for();page.locator('.tile .card').first.click();page.wait_for_function('activeAudio!==null && activeAudio.currentTime>0.03');assert not errors,errors
   print(f'{width}px: 340 IDs, view/theme, actual MP3 on/offline, exact Anki download and offline reload PASS');c.close()
  b.close()
 srv.shutdown();server_thread.join(timeout=5)

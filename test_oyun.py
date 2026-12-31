"""Pilot: mobile/desktop real Chromium, explicit playback, wrong-answer retry and offline shell."""
import functools,http.server,threading,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as srv:
 threading.Thread(target=srv.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{srv.server_port}/{ROOT.name}/oyun.html'
 with sync_playwright() as p:
  chrome=os.environ.get('CHROME_PATH')
  fallback=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
  if not chrome and os.name=='nt' and fallback.exists():chrome=str(fallback)
  b=p.chromium.launch(executable_path=chrome,headless=True)
  for width in (320,390,1366):
   c=b.new_context(viewport={'width':width,'height':900},color_scheme='light',has_touch=width<400)
   page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   c.add_init_script("window.__plays=0; const oldPlay=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.__plays++;return oldPlay.call(this)}")
   page.goto(base);page.locator('.scene-object').first.wait_for();assert page.locator('.scene-object').count()==4
   assert page.evaluate('window.__plays')==0
   page.locator('[data-id="p14-215"]').click();assert page.locator('#word-tr').inner_text()=='güneş'
   assert page.evaluate('window.__plays')==0
   page.locator('#word-sound').click();page.wait_for_function("audio!==null && audio.currentTime>0.03 && audio.readyState>=2")
   assert page.evaluate('window.__plays')==1
   page.locator('#start').click();assert page.locator('#detail').is_hidden()
   ids={'شَمْس':'p14-215','جَبَل (جِبَال)':'p14-213','بَحْر':'p14-214','بَيْت (بُيُوت)':'p19-317'}
   word=page.locator('#mission-ar').inner_text();correct=ids[word]
   page.locator('[data-id="'+next(v for v in ids.values() if v!=correct)+'"]').click()
   assert page.locator('#mission-ar').inner_text()==word and page.locator('#mission-progress').inner_text()=='1 / 4'
   assert 'Henüz değil' in page.locator('#feedback').inner_text()
   for _ in range(4):
    word=page.locator('#mission-ar').inner_text()
    page.locator('[data-id="'+ids[word]+'"]').click()
   assert page.locator('#summary').is_visible() and '4 / 4 nesne bulundu · 5 deneme' in page.locator('#score').inner_text()
   assert page.locator('#mistakes li').count()==1
   page.locator('#indoor').click();page.locator('[data-id="p16-264"]').click();assert page.locator('#word-tr').inner_text()=='kitap'
   for theme in ('light','dark'):
    if page.locator('html').get_attribute('data-theme')!=theme:page.locator('#theme').click()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    for button in page.locator('.scene-object').all():
     box=button.bounding_box();assert box['width']>=44 and box['height']>=44
   page.wait_for_function("navigator.serviceWorker.controller!==null")
   c.set_offline(True);page.reload();page.locator('.scene-object').first.wait_for()
   page.locator('[data-id="p14-215"]').click();assert page.locator('#word-tr').inner_text()=='güneş'
   page.locator('#word-sound').click();page.wait_for_function("audio!==null && audio.currentTime>0.03")
   assert not errors,errors
   print(f'{width}px: exploration, no autoplay, actual MP3 playback, wrong retry, score, two themes, offline interaction and audio PASS')
   c.close()
  b.close()

"""Learning path: real pages, legacy routes, existing question policy, persistence and offline."""
from pathlib import Path
import functools,http.server,threading,os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as srv:
 threading.Thread(target=srv.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{srv.server_port}/{ROOT.name}/'
 with sync_playwright() as p:
  chrome=os.environ.get('CHROME_PATH')
  if not chrome and os.name=='nt':
   c=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe');chrome=str(c) if c.exists() else None
  b=p.chromium.launch(executable_path=chrome,headless=True)
  for width in (320,390,1366):
   ctx=b.new_context(viewport={'width':width,'height':900},color_scheme='light')
   page=ctx.new_page();errors=[];requests=[]
   page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
   page.goto(base);page.wait_for_function('navigator.serviceWorker.controller!==null')
   for theme in ('light','dark'):
    if page.locator('html').get_attribute('data-theme')!=theme:page.locator('#theme').click()
    for file in ('index.html','kelimeler.html#vocab','dilbilgisi.html#grammar','tekrar.html','sureler.html','pdf-notlari.html','kaynaklar.html','gunluk.html'):
     page.goto(base+file);page.locator('#theme').wait_for()
     assert page.locator('html').get_attribute('data-theme')==theme
     assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,theme,file)
   page.goto(base+'kelimeler.html#vocab');page.locator('#study-card .card-ar').wait_for()
   assert page.locator('#modules button:visible').count()==3
   for m,n in [('vocab',340),('verbs',206),('edat',24)]:
    page.locator(f'[data-module="{m}"]').click()
    assert page.locator('#counts').inner_text().startswith(f'1 / {n} kart')
   page.goto(base+'dilbilgisi.html#grammar')
   assert page.locator('#modules button:visible').count()==1
   assert page.locator('#counts').inner_text().startswith('1 / 8 kart')
   for old,target in [('#study','sureler.html#study'),('#examples','sureler.html#examples'),('#pdf-notlari','pdf-notlari.html#pdf-notlari'),('#grammar','dilbilgisi.html#grammar')]:
    page.goto(base+old);page.wait_for_url(base+target)
   page.goto(base+'gunluk.html')
   page.wait_for_function("document.getElementById('daily-stage').textContent.includes('Kelimeler')")
   assert page.locator('#daily-stage').inner_text().startswith('Ders 1')
   for _ in range(5):page.locator('#next').click()
   assert 'Kısa ek kural' in page.locator('#daily-stage').inner_text()
   page.locator('#next').click()
   for j in range(5):
    page.get_by_role('button',name='Cevabı göster').click()
    page.get_by_role('button',name='Tekrar et' if j==0 else 'Bildim',exact=True).click()
    page.locator('#next').click()
   assert '5 / 5' in page.locator('#daily-finish').inner_text()
   assert page.evaluate('ArapcaPath.state.batch')==1
   page.goto(base+'tekrar.html');page.wait_for_function("document.getElementById('review-summary').textContent.includes('1 soru')")
   assert page.locator('#counts').inner_text()=='1 / 1 soru'
   page.locator('#review-all').click();assert page.locator('#counts').inner_text()=='1 / 5 soru'
   page.reload();page.wait_for_function("document.getElementById('review-summary').textContent.includes('1 soru')")
   # Mid-week spacing, no same-day duplicate credit, and wrong answer reset.
   page.evaluate('''()=>{const rec=ArapcaPath.state.records;const id=Object.keys(rec).find(i=>rec[i].ok);let row=rec[id];let today=ArapcaPath.day();if(row.streak!==1||row.due!==ArapcaPath.day(1))throw Error("initial record");ArapcaPath.record(id,true);if(rec[id].streak!==1)throw Error("same-day double credit");rec[id].last=ArapcaPath.day(-1);ArapcaPath.record(id,true);if(rec[id].streak!==2||rec[id].due!==ArapcaPath.day(3))throw Error("second day");rec[id].last=ArapcaPath.day(-3);ArapcaPath.record(id,true);if(rec[id].streak!==3||rec[id].due!==ArapcaPath.day(7))throw Error("third day");ArapcaPath.record(id,false);if(rec[id].streak!==0||rec[id].due!==today)throw Error("wrong reset")}''')
   if width==1366:
    page.goto(base+'gunluk.html')
    vb=page.evaluate('Math.ceil(D.vocab.filter(c=>questions("vocab",c).length>0).length/5)')
    eb=page.evaluate('Math.ceil(D.verbs.filter(c=>questions("verbs",c).length>0).length/5)')
    total=page.evaluate('Math.ceil(D.edat.filter(c=>questions("edat",c).length>0).length/5)')+vb+eb
    for batch,label in [(vb,'Fiil aileleri'),(vb+eb,'Fiil + edat'),(total,'tamamı bitti')]:
     page.evaluate('(v)=>{ArapcaPath.state.batch=v;ArapcaPath.save()}',batch);page.reload()
     page.wait_for_function('(v)=>document.getElementById("daily-stage").textContent.includes(v)',arg=label)
    assert page.locator('#daily-finish').is_visible()
   ctx.set_offline(True)
   for target in ('index.html','kelimeler.html#verbs','dilbilgisi.html#grammar','tekrar.html','sureler.html','pdf-notlari.html','kaynaklar.html','gunluk.html'):
    page.goto(base+target);page.locator('#main').wait_for()
   page.goto(base+'index.html#study');page.wait_for_url(base+'sureler.html#study')
   assert not errors,errors
   assert all(u.startswith(base) for u in requests),requests
   print(f'{width}px: all new routes, both themes, old anchors, daily lesson, persisted review and offline passed')
   ctx.close()
  b.close()
 srv.shutdown()

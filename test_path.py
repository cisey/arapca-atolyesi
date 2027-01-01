"""Learning path: real pages, legacy routes, existing question policy, persistence and offline."""
from pathlib import Path
import functools,http.server,threading,os,re
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
CACHE_NAME=re.search(r'const CACHE = "([^"]+)"',(ROOT/"sw.js").read_text(encoding="utf8")).group(1)
STALE_CACHE="arapca-public-v15"
assert CACHE_NAME!=STALE_CACHE
class Quiet(http.server.SimpleHTTPRequestHandler):
 stale=False
 def do_GET(self):
  path=urlsplit(self.path).path
  if path.endswith('/sw.js'):
   source=(ROOT/'sw.js').read_text(encoding='utf8')
   if self.stale:
    # Reproduce the previous worker: no immediate activation.
    source=source.replace(CACHE_NAME,STALE_CACHE).replace('cache.addAll(fresh)).then(() => self.skipWaiting())','cache.addAll(ASSETS))')
   body=source.encode('utf8')
   self.send_response(200);self.send_header('Content-Type','application/javascript');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body);return
  if self.stale and path.endswith('/course.js'):
   body=(ROOT/'course.js').read_text(encoding='utf8').replace('Şu / o (eril tekil)','ESKİ KART').encode('utf8')
   self.send_response(200);self.send_header('Content-Type','application/javascript');self.send_header('Cache-Control','public, max-age=86400');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body);return
  super().do_GET()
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
     assert page.locator('.pdf-panel a strong').all_text_contents()[:2]==['Kelime Kartları','Anki Destesi']
     assert 'ücretsiz öğrenme projesi' not in page.locator('footer').inner_text()
     assert 'Hesap veya ücret yok' not in page.locator('footer').inner_text()

     if file=='index.html':
      assert page.locator('#learning-path').bounding_box()['y']<page.locator('#daily-start').bounding_box()['y']
      assert page.locator('#learning-path .path-step').count()==4
      for step in page.locator('#learning-path .path-step').all():
       box=step.bounding_box()
       assert box['height']>=44 and box['width']>=44 and box['y']+box['height']<840,(width,theme,box)
      assert page.locator('.path-extra a').count()==3
      assert page.locator('.path-extra a[href="cizgi-hikayeler.html"]').count()==1
      assert page.locator('footer a[href="kaynaklar.html"]').count()==1
      assert page.locator('footer').evaluate("e=>getComputedStyle(e).textAlign")== 'center'
      assert page.locator('#daily-start').get_attribute('href')=='gunluk.html'
     if file=='pdf-notlari.html':
      assert page.locator('.pdf-library-grid a[download]').count()==7
      assert page.locator('.pdf-library-grid a strong').first.evaluate("e=>getComputedStyle(e).fontWeight")=='750'
      assert page.locator('footer a[href="kaynaklar.html"]').count()==1
     if file=='kelimeler.html#vocab':
      page.locator('#study-card .card-ar').wait_for()
      assert page.locator('.course-notice summary').is_visible()
      if width<=390:
       boxes={sel:page.locator(sel).bounding_box() for sel in ('#modules','#topic-pdf','#topic-anki','#group','#learn','#quiz','#shuffle','#study-card')}
       row=[boxes[sel] for sel in ('#modules','#topic-pdf','#topic-anki')]
       assert max(r['y'] for r in row)-min(r['y'] for r in row)<2,(width,theme,row)
       for sel,box in boxes.items():
        assert box['height']>=44 and box['width']>=44,(width,theme,sel,box)
       assert boxes['#study-card']['y']<=340,(width,theme,boxes)
       assert page.locator('.course-notice').bounding_box()['y']>boxes['#study-card']['y']
       for sel in ('#topic-pdf','#topic-anki'):
        assert page.locator(sel).evaluate("e=>e.scrollWidth<=e.clientWidth+1"),(width,theme,sel)
       print(f"Compact vocabulary layout {width}px {theme}: card y={boxes['#study-card']['y']:.0f}px")
   page.goto(base+'index.html')
   initial_view=page.locator('html').get_attribute('data-view')
   for mode in ('mobile','desktop'):
    page.locator('button[data-view="'+mode+'"]').click()
    assert page.locator('html').get_attribute('data-view')==mode
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    four=page.locator('#learning-path .path-step').all()
    assert max(x.bounding_box()['y']+x.bounding_box()['height'] for x in four)<page.locator('.daily-compact').bounding_box()['y']
    if width<=390:
     assert max(x.bounding_box()['y']+x.bounding_box()['height'] for x in four)<700
   page.locator('button[data-view="'+initial_view+'"]').click()
   page.goto(base+'kelimeler.html#vocab');page.locator('#study-card .card-ar').wait_for()
   assert page.locator('#modules option').count()==3 and page.locator('#modules').is_visible()
   assert page.locator('#search,.course-modules').count()==0
   for m,n in [('vocab',340),('verbs',206),('edat',24)]:
    page.locator("#modules").select_option(m)
    assert page.locator('#counts').inner_text().startswith(f'1 / {n} kart')
    file={'vocab':'kelime-kartlari.pdf','verbs':'fiil-aileleri.pdf','edat':'fiil-edat.pdf'}[m]
    href='pdf/'+file+('?v=20270101-comics12' if m=='vocab' else '')
    assert page.locator('#topic-pdf').get_attribute('href')==href
    assert page.locator('#topic-anki').is_visible()==(m=='vocab')
    if m=='vocab':
     with page.expect_download() as dl:page.locator('#topic-anki').click()
     assert dl.value.path().read_bytes()==(ROOT/'anki/kuranda-en-sik-gecen-kelimeler.apkg').read_bytes()
     # Real learner entry: no answer clue in the Arabic-first prompt, then
     # mark the result and explicitly move to the next hidden-answer card.
     page.locator('#quiz').click()
     assert page.locator('#study-card .card-ar').inner_text()=='هَذَا'
     assert page.locator('#study-card h2').inner_text()=='Türkçesi?'
     assert page.locator('.answer-panel').is_hidden()
     assert page.locator('#counts').inner_text()=='1 / 591 soru · 0 yanıtlandı'
     page.get_by_role('button',name='Cevabı göster').click()
     assert page.locator('.answer-panel').is_visible() and 'bu (erkek)' in page.locator('.answer-panel').inner_text()
     page.get_by_role('button',name='Bildim',exact=True).click()
     assert page.locator('.feedback').get_attribute('data-result')=='correct'
     assert page.locator('#counts').inner_text()=='1 / 591 soru · 1 yanıtlandı'
     assert page.locator('#next').is_enabled() and page.locator('.answer-panel').is_visible()
     page.locator('#next').click()
     assert page.locator('#counts').inner_text()=='2 / 591 soru · 1 yanıtlandı'
     assert page.locator('#study-card h2').inner_text()=='Arapçası?'
     assert page.locator('#study-card .card-ar').inner_text()=='bu (erkek)'
     assert page.locator('.answer-panel').is_hidden()
     page.get_by_role('button',name='Cevabı göster').click()
     page.get_by_role('button',name='Tekrar et',exact=True).click()
     assert page.locator('.feedback').get_attribute('data-result')=='incorrect'
     page.locator('#next').click()
     assert page.locator('#counts').inner_text()=='3 / 591 soru · 2 yanıtlandı'
     assert page.locator('.answer-panel').is_hidden()
     page.locator('#learn').click()
    with page.expect_download() as dl:page.locator('#topic-pdf').click()
    assert dl.value.suggested_filename==file and dl.value.path().read_bytes()==(ROOT/'pdf'/file).read_bytes()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   # Browser fragment change must update displayed module even without reload.
   page.locator("#modules").select_option("verbs")
   page.evaluate("location.hash='vocab'")
   page.wait_for_function('moduleName==="vocab"')
   assert page.locator('#counts').inner_text().startswith('1 / 340 kart')
   page.evaluate("location.hash='study-card'")
   page.wait_for_function('location.hash==="#study-card"')
   assert page.evaluate('moduleName')=='vocab'
   page.goto(base+'course.html#verbs');page.wait_for_function('moduleName==="verbs"')
   page.evaluate("location.hash='grammar'");page.wait_for_function('moduleName==="grammar"')
   assert page.locator('#counts').inner_text().startswith('1 / 8 kart')
   page.goto(base+'index.html');page.evaluate("location.hash='lesson'");page.wait_for_url(base+'sureler.html#lesson')
   page.goto(base+'dilbilgisi.html#grammar')
   assert page.locator('#modules option').count()==1 and not page.locator('#modules').is_visible()
   assert page.locator('#search,.course-modules').count()==0
   assert page.locator('#counts').inner_text().startswith('1 / 8 kart')
   assert page.locator('#topic-pdf').get_attribute('href')=='pdf/temel-dilbilgisi.pdf'
   with page.expect_download() as dl:page.locator('#topic-pdf').click()
   assert dl.value.path().read_bytes()==(ROOT/'pdf/temel-dilbilgisi.pdf').read_bytes()
   # The reported mobile grammar question: wrong choice red, correct green,
   # an explicit status before the explanation, then the correct retry.
   page.locator('#quiz').click()
   page.evaluate('()=>{pos=items.findIndex(q=>q.prompt.includes("Erkeğe")&&q.prompt.includes("bağımsız zamir"));if(pos<0)throw Error("reported example missing");render()}')
   correct=page.evaluate('items[pos].correct')
   wrong=(correct+1)%3
   page.locator('.option').nth(wrong).click()
   assert page.locator('.feedback').inner_text()=='✕ Yanlış Cevap'
   assert page.locator('.option').nth(wrong).evaluate('e=>e.classList.contains("incorrect")')
   assert page.locator('.option').nth(correct).evaluate('e=>e.classList.contains("correct")')
   assert page.locator('.feedback').evaluate('e=>e.nextElementSibling.classList.contains("answer-panel")')
   page.locator('.option').nth(correct).click()
   assert page.locator('.feedback').inner_text()=='✓ Doğru Cevap'
   assert not page.locator('.option.incorrect').count()
   # Use a separate clean storage context for the daily/review test below.
   page.evaluate('()=>{for(const k of Object.keys(localStorage))if(k.startsWith("arapca-learning-path-v2:event:"))localStorage.removeItem(k)}')
   page.goto(base+'sureler.html')
   for j,file in [(0,'fatiha.pdf'),(1,'ihlas-kevser.pdf'),(2,'ihlas-kevser.pdf')]:
    page.locator('#surahs button').nth(j).click()
    assert page.locator('#sura-pdf').get_attribute('href')=='pdf/'+file
    with page.expect_download() as dl:page.locator('#sura-pdf').click()
    assert dl.value.path().read_bytes()==(ROOT/'pdf'/file).read_bytes()
   for old,target in [('#study','sureler.html#study'),('#examples','sureler.html#examples'),('#pdf-notlari','pdf-notlari.html#pdf-notlari'),('#grammar','dilbilgisi.html#grammar'),('#lesson','sureler.html#lesson'),('#progress','sureler.html#progress'),('#surahs','sureler.html#surahs'),('#verses','sureler.html#verses'),('#study-title','sureler.html#study-title'),('#demo-title','sureler.html#demo-title'),('#pdf-title','pdf-notlari.html#pdf-title')]:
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
   # Same-day duplicate credit and a wrong answer reset.
   page.evaluate('''()=>{const id=Object.keys(ArapcaPath.state.records).find(i=>ArapcaPath.state.records[i].ok);const row=ArapcaPath.state.records[id];if(row.streak!==1||row.due!==ArapcaPath.day(1))throw Error("initial record");ArapcaPath.record(id,true);if(ArapcaPath.state.records[id].streak!==1)throw Error("same-day double credit");ArapcaPath.record(id,false);if(ArapcaPath.state.records[id].streak!==0||ArapcaPath.state.records[id].due!==ArapcaPath.day())throw Error("wrong reset");ArapcaPath.record(id,true);if(ArapcaPath.state.records[id].streak!==1)throw Error("same-day retry")}''')
   if width==1366:
    page.goto(base+'gunluk.html')
    vb=page.evaluate('Math.ceil(D.vocab.filter(c=>questions("vocab",c).length>0).length/5)')
    eb=page.evaluate('Math.ceil(D.verbs.filter(c=>questions("verbs",c).length>0).length/5)')
    total=page.evaluate('Math.ceil(D.edat.filter(c=>questions("edat",c).length>0).length/5)')+vb+eb
    for batch,label in [(vb,'Fiil aileleri'),(vb+eb,'Fiil + edat'),(total,'tamamı bitti')]:
     page.evaluate('(v)=>{ArapcaPath.advanceBatch(v)}',batch);page.reload()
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
  # Independent regression: tabs opened before either answer, each edits a
  # different query. No overwritten question or completed batch.
  c=b.new_context();a=c.new_page();v=c.new_page()
  a.goto(base+'kelimeler.html#vocab');v.goto(base+'kelimeler.html#verbs')
  assert a.evaluate('new Set(ArapcaActiveIds).size===1443 && [...ArapcaActiveIds].sort().join()===["vocab","verbs","edat","grammar"].flatMap(m=>D[m].flatMap(x=>questions(m,x).map(q=>q.id))).sort().join()')
  a.locator('#quiz').click();a.get_by_role('button',name='Cevabı göster').click();a.get_by_role('button',name='Bildim',exact=True).click()
  v.locator('#quiz').click();v.get_by_role('button',name='Cevabı göster').click();v.get_by_role('button',name='Bildim',exact=True).click()
  a.wait_for_function('Object.keys(ArapcaPath.state.records).length===2')
  v.wait_for_function('Object.keys(ArapcaPath.state.records).length===2')
  a.evaluate('ArapcaPath.advanceBatch(2)');v.evaluate('ArapcaPath.advanceBatch(1)')
  a.reload();v.reload()
  assert a.evaluate('Object.keys(ArapcaPath.state.records).length===2&&ArapcaPath.state.batch===2')
  assert v.evaluate('Object.keys(ArapcaPath.state.records).length===2&&ArapcaPath.state.batch===2')
  # Legacy seeds: impossible dates and retired IDs are rejected consistently;
  # valid dates still feed review, and v1 is never erased/replaced.
  a.evaluate('''()=>{const yesterday=ArapcaPath.day(-1);localStorage.setItem("arapca-learning-path-v1",JSON.stringify({version:1,batch:0,records:{"vocab:retired:ar":{last:yesterday,due:yesterday,streak:0,ok:false},"vocab:p6-001:tr":{last:"2026-99-99",due:"2026-99-99",streak:0,ok:false},"vocab:p6-005:ar":{last:yesterday,due:ArapcaPath.day(),streak:1,ok:true}}}))}''')
  a.goto(base+'index.html');assert a.evaluate('ArapcaPath.dueCount()')==1
  assert a.evaluate('!ArapcaPath.state.records["vocab:retired:ar"]&&!ArapcaPath.state.records["vocab:p6-001:tr"]')
  a.goto(base+'tekrar.html');assert a.locator('#counts').inner_text()=='1 / 1 soru'
  a.evaluate('ArapcaPath.record("vocab:p6-005:ar",true)')
  assert a.evaluate('ArapcaPath.state.records["vocab:p6-005:ar"].streak===2&&ArapcaPath.state.records["vocab:p6-005:ar"].due===ArapcaPath.day(3)')
  # Time progression uses real persisted events, not an artificial mutable record.
  third=a.evaluate('(Date.now()+4*86400000)')
  from datetime import datetime,timezone
  a.clock.set_fixed_time(datetime.fromtimestamp(third/1000,timezone.utc))
  a.evaluate('ArapcaPath.record("vocab:p6-005:ar",true)')
  assert a.evaluate('ArapcaPath.state.records["vocab:p6-005:ar"].streak===3&&ArapcaPath.state.records["vocab:p6-005:ar"].due===ArapcaPath.day(7)')
  a.reload();assert a.evaluate('ArapcaPath.state.records["vocab:p6-005:ar"].streak===3')
  assert a.evaluate('JSON.parse(localStorage.getItem("arapca-learning-path-v1")).records["vocab:retired:ar"]!==undefined')
  c.close()
  # Disk-full persistence failure: visible warning on same screen, no false
  # durability claim after finishing a daily lesson; old storage preserved.
  c=b.new_context();q=c.new_page();q.add_init_script('''()=>{}'''.replace('()=>{}','const real=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k.startsWith("arapca-learning-path-v2:event:"))throw new DOMException("Full","QuotaExceededError");return real.call(this,k,v)}'))
  q.goto(base+'gunluk.html');q.wait_for_function("document.getElementById('daily-stage').textContent.includes('Kelimeler')")
  for _ in range(6):q.locator('#next').click()
  for j in range(5):
   q.get_by_role('button',name='Cevabı göster').click()
   q.get_by_role('button',name='Tekrar et' if j==0 else 'Bildim',exact=True).click()
   assert q.locator('#path-storage-warning').is_visible()
   q.locator('#next').click()
  assert 'kalıcı olarak kaydedilemedi' in q.locator('#daily-finish').inner_text()
  assert 'Kaydetmeden ana sayfaya dön' in q.locator('#daily-finish').inner_text()
  q.reload();q.wait_for_function("document.getElementById('daily-stage').textContent.includes('Ders 1')")
  c.close()
  print("Concurrent tabs, monotonic batch, active-ID/real-date validation, 1/3/7-day events and quota failure passed")
  # An older installed worker must update with two controlled tabs still open,
  # bypass a fresh HTTP-cached old course.js, and retain learning progress.
  Quiet.stale=True
  c=b.new_context(viewport={'width':390,'height':844})
  a=c.new_page();v=c.new_page()
  a.goto(base+'kelimeler.html#vocab')
  a.wait_for_function('navigator.serviceWorker.controller!==null')
  v.goto(base+'kelimeler.html#vocab')
  v.wait_for_function('navigator.serviceWorker.controller!==null')
  a.locator('#next').click()
  assert a.locator('.vocab-meaning').inner_text()=='ESKİ KART'
  assert a.evaluate("caches.keys().then(k=>k.includes('arapca-public-v15'))")
  a.evaluate('ArapcaPath.record("vocab:p6-005:ar",true)')
  assert a.evaluate('ArapcaPath.state.records["vocab:p6-005:ar"].ok')
  Quiet.stale=False
  a.evaluate('()=>{window.__oldWorker=navigator.serviceWorker.controller;return navigator.serviceWorker.getRegistration().then(r=>r.update())}')
  # A synchronous controller-state predicate avoids a promise-valued polling race.
  a.wait_for_function("navigator.serviceWorker.controller!==window.__oldWorker&&navigator.serviceWorker.controller?.state==='activated'")
  keys=a.evaluate("caches.keys()")
  assert CACHE_NAME in keys and STALE_CACHE not in keys,keys
  assert not v.is_closed()
  cached=a.evaluate("""async(cacheName)=>{const cache=await caches.open(cacheName);const keys=await cache.keys();const key=keys.find(k=>new URL(k.url).pathname.endsWith('/course.js'));if(!key)throw Error(JSON.stringify(keys.map(k=>k.url)));return (await cache.match(key)).text()}""",CACHE_NAME)
  assert 'Şu / o (eril tekil)' in cached and 'ESKİ KART' not in cached,'stale script in new release cache'
  a.reload()
  a.locator('#next').click()
  assert a.locator('.vocab-meaning').inner_text()=='Şu / o (eril tekil)',a.locator('#study-card').inner_text()
  assert a.evaluate('ArapcaPath.state.records["vocab:p6-005:ar"].ok')
  v.reload();v.locator('#next').click()
  assert v.locator('.vocab-meaning').inner_text()=='Şu / o (eril tekil)',v.locator('#study-card').inner_text()
  c.set_offline(True)
  a.reload();a.locator('#next').click()
  assert a.locator('.vocab-meaning').inner_text()=='Şu / o (eril tekil)',a.locator('#study-card').inner_text()
  assert a.evaluate('ArapcaPath.state.records["vocab:p6-005:ar"].ok')
  c.close()
  print("Old open tabs upgraded, HTTP cache bypassed, study progress and offline preserved")
  b.close()
 srv.shutdown()

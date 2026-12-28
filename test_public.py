"""Offline public starter smoke and coverage test (Python 3 + Playwright)."""
import json, os, re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent
raw=(ROOT/'lessons.js').read_text(encoding='utf-8')
lessons=json.loads(raw.removeprefix('const LESSONS = ').rstrip().removesuffix(';'))
assert len(lessons)==14
assert sum(len(l['words']) for l in lessons)==54
assert sum(len(l['questions']) for l in lessons)==43
assert not re.search(r'(?i)library|libfile|file:///|Kelime kitabı s\.|Fiil ailesi s\.|Dilbilgisi [0-9]|@gmail|sourceAr|sourceMatch|private-review',raw)
assert all(set(l)=={'title','ar','focus','sura','verse','words','questions'} for l in lessons)
assert all(set(w)=={'ar','role','note','parts'} for l in lessons for w in l['words'])
assert all(set(q)=={'prompt','options','correct','explanation'} and len(q['options'])==3 and len(set(q['options']))==3 and 0<=q['correct']<3 for l in lessons for q in l['questions'])
with sync_playwright() as p:
    path=os.environ.get("CHROME_PATH")
    if not path and os.name=="nt":
        candidate=Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        path=str(candidate) if candidate.exists() else None
    browser=p.chromium.launch(executable_path=path,headless=True)
    for width in (320,390,1366):
        ctx=browser.new_context(viewport={'width':width,'height':860}, color_scheme='light')
        page=ctx.new_page()
        errors=[]; requests=[]
        page.on('pageerror', lambda e:errors.append(str(e)))
        page.on('request', lambda req:requests.append(req.url))
        page.goto((ROOT/'sureler.html').as_uri())
        page.locator('.ayah').wait_for()
        assert page.locator('html').get_attribute('lang')=='tr'
        for theme in ('light','dark'):
            if theme=='dark': page.locator('#theme').click()
            assert page.locator('html').get_attribute('data-theme')==theme
            assert page.locator('.path-sidebar a').count()==7
            assert page.locator('.flash').count()==4
            for card in page.locator('.flash').all():
                assert not card.locator('p').is_visible()
                card.locator('summary').focus()
                page.keyboard.press('Enter')
                assert card.locator('p').is_visible()
                page.keyboard.press('Enter')
                assert not card.locator('p').is_visible()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            for idx,name in enumerate(('Fâtiha','İhlâs','Kevser')):
                page.locator('#surahs button').nth(idx).click()
                group=[l for l in lessons if l['sura']==name]
                assert page.locator('#verses button').count()==len(group)
                for li,l in enumerate(group):
                    page.locator('#verses button').nth(li).click()
                    assert page.locator('.ayah').inner_text()==l['ar']
                    assert page.locator('.ayah').get_attribute('dir')=='rtl'
                    assert page.locator('.ayah').get_attribute('lang')=='ar'
                    assert page.locator('.word').count()==len(l['words'])
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    # Mixed Arabic words must preserve source string and have explicit RTL isolates.
                    for selector in ('.focus', '.word p:not(.parts)', '.question legend', '.option'):
                        for el in page.locator(selector).all():
                            assert el.evaluate(r"""el=>{const re=/\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*(?:[ \t]+\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*)*/gu; return [...el.textContent.matchAll(re)].map(x=>x[0]).join('|')===[...el.querySelectorAll('bdi[lang=ar][dir=rtl]')].map(x=>x.textContent).join('|')}"""),el.inner_text()
                    pairs={('İhlâs',4):[('.focus','يَكُنْ','كَانَ'),('.word p','يَكُونُ','لَمْ')],('Fâtiha',6):[('.word p','اِهْدِ','نَا')],('Kevser',2):[('.word p','صَلِّ','صَلَّى')]}
                    if (name,l['verse']) in pairs:
                        for container,first,second in pairs[(name,l['verse'])]:
                            el=page.locator(container).filter(has_text=first).filter(has_text=second).first
                            a=el.locator('bdi').filter(has_text=re.compile('^'+re.escape(first)+'$')).first
                            b=el.locator('bdi').filter(has_text=re.compile('^'+re.escape(second)+'$')).first
                            ar,br=a.bounding_box(),b.bounding_box()
                            assert ar and br
                            assert ar['y']<br['y']-3 or (abs(ar['y']-br['y'])<=3 and ar['x']+ar['width'] <= br['x']+2), (width,theme,first,second,ar,br)
                            if width==1366 and theme=='light':
                                # exact punctuation is a separate LTR text node
                                assert a.evaluate("n=>n.nextSibling.nodeType===3 && /[,;]/.test(n.nextSibling.textContent)")
                    assert page.locator('.ayah bdi').count()==0
                    assert page.locator('.parts bdi').count()==0
                    for qidx,q in enumerate(l['questions']):
                        Q=page.locator('.question').nth(qidx)
                        Q.locator('.option').nth((q['correct']+1)%3).click()
                        assert Q.locator('.feedback').inner_text().startswith('✕ Yanlış Cevap.')
                        Q.locator('.option').nth(q['correct']).click()
                        assert Q.locator('.feedback').inner_text().startswith('✓ Doğru Cevap.')
                        assert Q.locator('.feedback').evaluate(r'''el=>{const re=/\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*(?:[ \t]+\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*)*/gu;return [...el.textContent.matchAll(re)].map(x=>x[0]).join('|')===[...el.querySelectorAll('bdi[lang=ar][dir=rtl]')].map(x=>x.textContent).join('|')}''')
            assert page.locator('#progress').inner_text()=='43 / 43 yanıtlandı · 43 doğru'
        page.locator('#surahs button').first.click()
        page.locator('.option').first.focus()
        page.keyboard.press('Enter')
        assert page.locator('.feedback').first.inner_text()
        assert not errors, errors
        assert not any(x.startswith(('http://','https://')) for x in requests),requests
        print(f'{width}px: 2 themes / 14 verses / 86 correct and 86 incorrect responses; keyboard and no horizontal overflow; zero remote requests')
        ctx.close()
    browser.close()
import contextlib, functools, http.server, threading
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as server:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=path,headless=True)
        ctx=browser.new_context(viewport={'width':390,'height':860},color_scheme='light')
        page=ctx.new_page()
        # Test project subpath and actual offline reload.
        page.goto(f'http://127.0.0.1:{server.server_port}/{ROOT.name}/sureler.html')
        page.wait_for_function('navigator.serviceWorker.controller !== null')
        ctx.set_offline(True)
        page.reload()
        page.locator('.ayah').wait_for()
        page.locator('#surahs button').nth(2).click()
        assert page.locator('.ayah').inner_text()==lessons[11]['ar']
        page.locator('.question').first.locator('.option').first.click()
        assert page.locator('.feedback').first.inner_text()
        print('Service worker: offline reload and interactive quiz passed.')
        browser.close()
    server.shutdown()
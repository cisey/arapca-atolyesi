"""Public course data and actual Chromium integration checks."""
from pathlib import Path
import ast,json,re,os,functools,http.server,threading
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
raw=(ROOT/'course-data.js').read_text(encoding='utf8')
d=json.loads(raw.removeprefix('const COURSE_DATA=').strip().removesuffix(';'))
assert len(d['vocab'])==340 and len(d['vocabGroups'])==28 and len(d['verbs'])==206 and len(d['edat'])==24 and len(d['grammar'])==8
assert len({c['id'] for c in d['vocab']})==340
assert sum(c['sourceGloss'] is None for c in d['vocab'])==13
assert sum(not c.get('studyExcluded') for c in d['verbs'])==205
assert not re.search(r'(?i)libfile_|file:///|[CD]:\\\\|@gmail|@outlook|private-review|data:image|<script',raw)
assert sum(len(c['forms']) for c in d['verbs'])==1030
assert set(c['group'] for c in d['vocab'])==set(x['id'] for x in d['vocabGroups'])
# The concise web card uses exactly the already-published PDF learning meanings.
pdf_tree=ast.parse((ROOT/'scripts/generate_vocab_booklet.py').read_text(encoding='utf8'))
pdf_gloss=next(ast.literal_eval(n.value) for n in ast.walk(pdf_tree) if isinstance(n,ast.Assign) and any(isinstance(k,ast.Name) and k.id=='override' for k in n.targets))
web_gloss=json.loads(re.search(r'const VOCAB_LEARNING_GLOSSES=Object\.freeze\((\{.*?\})\);', (ROOT/'course.js').read_text(encoding='utf8'), re.S).group(1))
assert web_gloss==pdf_gloss and len(web_gloss)==164
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT.parent))) as server:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/{ROOT.name}/'
    with sync_playwright() as p:
        chrome=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
        b=p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or (str(chrome) if chrome.exists() else None),headless=True)
        for width in (320,390,1366):
            ctx=b.new_context(viewport={'width':width,'height':900},color_scheme='light')
            page=ctx.new_page();errors=[];requests=[]
            page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda r:requests.append(r.url))
            page.goto(url)
            page.goto(url+"course.html#vocab")
            page.locator('#study-card .card-ar').wait_for()
            assert page.title().startswith('Arapça Atölyesi')
            expected={'vocab':(340,591),'verbs':(206,779),'edat':(24,33),'grammar':(8,40)}
            for theme in ('light','dark'):
                if theme=='dark': page.locator('#theme').click()
                assert page.locator('html').get_attribute('data-theme')==theme
                for view in ('mobile','desktop'):
                    page.locator(f'button[data-view="{view}"]').click()
                    assert page.locator('html').get_attribute('data-view')==view
                    for m,(n,q) in expected.items():
                        page.locator("#modules").select_option(m)
                        page.locator('#learn').click()
                        assert page.locator('#counts').inner_text().startswith(f'1 / {n} kart')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        assert page.locator('#study-card').inner_text()
                        page.locator('#quiz').click()
                        assert page.locator('#counts').inner_text().startswith(f'1 / {q} soru')
                        if m=='grammar':
                            correct=page.evaluate('items[pos].correct')
                            wrong=(correct+1)%page.locator('.option').count()
                            page.locator('.option').nth(wrong).click()
                            assert page.locator('.feedback').inner_text()=='✕ Yanlış Cevap'
                            assert page.locator('.option.incorrect').count()==1 and page.locator('.option.correct').count()==1
                            assert page.locator('.option').nth(wrong).get_attribute('aria-pressed')=='true'
                            color=lambda loc:loc.evaluate("e=>[getComputedStyle(e).color,getComputedStyle(e).backgroundColor]")
                            assert color(page.locator('.option.incorrect'))!=color(page.locator('.option.correct'))
                            page.locator('.option').nth(correct).click()
                            assert page.locator('.feedback').inner_text()=='✓ Doğru Cevap'
                            assert page.locator('.option.incorrect').count()==0
                            assert page.locator('.option.correct').get_attribute('aria-pressed')=='true'
                        else:
                            page.get_by_role('button',name='Cevabı göster').click()
                            page.get_by_role('button',name='Bildim',exact=True).click()
                        assert page.locator('.answer-panel').is_visible()
                        assert page.locator('.feedback').inner_text()
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        page.locator('#next').click()
                        assert page.locator('#counts').inner_text().startswith(f'2 / {q} soru')
            # All questions, including every excluded/restricted field, independently mapped
            if width==1366:
                result=page.evaluate("""()=>{const result={};for(const [m,cards] of Object.entries(D)){if(!["vocab","verbs","edat","grammar"].includes(m))continue;const qq=cards.flatMap(c=>questions(m,c));result[m]={count:qq.length,ids:new Set(qq.map(q=>q.id)).size,valid:qq.every(q=>q.prompt&&q.answer&&(!q.options||q.options[q.correct]===q.answer))};if(m==="verbs")result[m].excluded=qq.filter(q=>q.c.studyExcluded||q.c.studyRestricted||flagged(q.c,q.id.split(":").at(-1))).length}return result}""")
                assert result=={'vocab':{'count':591,'ids':591,'valid':True},'verbs':{'count':779,'ids':779,'valid':True,'excluded':0},'edat':{'count':33,'ids':33,'valid':True},'grammar':{'count':40,'ids':40,'valid':True}},result
                # Reviewed semantic conflicts, duplicate reverse entries and note display.
                assert page.evaluate("""()=>{const vocab=D.vocab,find=id=>vocab.find(c=>c.id===id),ids=["p6-002","p6-004","p10-094","p10-095","p10-096","p10-098","p10-099","p11-136"];return vocabReviewOnly.size===31&&ids.every(id=>questions("vocab",find(id)).length===0)&&vocab.filter(c=>!vocabReviewOnly.has(c.id)&&ambiguousReverse(c)).length===21&&questions("vocab",find("p14-218")).length===1&&questions("vocab",find("p6-019")).every(q=>q.review.includes("dişil"))}""")
                assert page.evaluate("""()=>{selectModule("vocab");changeMode("learn");pos=items.findIndex(c=>c.id==="p6-002");render();const p=document.querySelector("#study-card");return p.children.length===3&&p.querySelector(".card-ar").textContent==="ذَلِكَ"&&p.querySelector(".vocab-meaning").textContent==="Şu / o (eril tekil)"&&!p.querySelector(".warning,.card-kicker")}""")
                assert page.locator("#search").count()==0
                assert page.evaluate("""()=>{changeMode("quiz");for(const direction of ["ar","tr"]){pos=items.findIndex(q=>q.id.endsWith("p6-019:"+direction));if(pos<0)return false;render();[...document.querySelectorAll("#study-card button")].find(x=>x.textContent==="Cevabı göster").click();const t=document.querySelector(".answer-panel").textContent;if(!t.includes("Öğrenme / denetim notu")||!t.includes("dişil")||!t.includes("Kaynakta verilen karşılık"))return false}return true}""")
                assert page.evaluate("""()=>{selectModule("verbs");changeMode("quiz");pos=items.findIndex(q=>q.c.id==="v25-03");render();document.querySelector("#study-card button").click();const t=document.querySelector(".answer-panel").textContent;return t.includes("Kaynakta verilen karşılık")&&t.includes("zannetmek")&&t.includes("test dışında")}""")
                assert page.evaluate("""()=>{selectModule("edat");changeMode("quiz");pos=items.findIndex(q=>q.c.id==="e40-L01");render();document.querySelector("#study-card button").click();const t=document.querySelector(".answer-panel").textContent;return t.includes("darbe, vuruş")&&t.includes("vurdu")&&t.includes("etken mâzi")}""")
                # No identical visible course prompt has competing answers; homographs use verified context.
                assert page.evaluate("""()=>{const byPrompt=new Map(),norm=s=>s.normalize("NFC").trim().replace(/\s+/g," ").toLocaleLowerCase("tr");for(const m of ["vocab","verbs","edat","grammar"]){for(const q of D[m].flatMap(c=>questions(m,c))){const k=norm(q.prompt),answers=byPrompt.get(k)||new Set();answers.add(norm(q.answer));byPrompt.set(k,answers)}}return [...byPrompt.values()].every(s=>s.size===1)}""")
                assert page.evaluate("""()=>{const ids=["p6-003","p6-010","p6-011","p6-008","p6-012","p6-018","p8-059"];return D.vocab.filter(c=>!vocabReviewOnly.has(c.id)&&ambiguousForward(c)).length===6&&ids.every(id=>questions("vocab",D.vocab.find(c=>c.id===id)).every(q=>!q.id.endsWith(":ar")))}""")
                assert page.evaluate("""()=>{const q=D.verbs.flatMap(c=>questions("verbs",c));const a=q.find(q=>q.id==="verbs:v28-09:present"),b=q.find(q=>q.id==="verbs:v28-10:present");return a.prompt.includes("Az kalsın")&&b.prompt.includes("Hile/tuzak kurmak")&&a.answer==="يَكَادُ"&&b.answer==="يَكِيدُ"&&a.prompt!==b.prompt}""")
                assert page.evaluate("""()=>{selectModule("verbs");changeMode("quiz");for(const [id,cue,answer] of [["verbs:v28-09:present","Az kalsın","يَكَادُ"],["verbs:v28-10:present","Hile/tuzak kurmak","يَكِيدُ"]]){pos=items.findIndex(q=>q.id===id);render();if(!document.querySelector(".card-ar").textContent.includes(cue))return false;document.querySelector("#study-card button").click();if(!document.querySelector(".answer-panel").textContent.includes(answer))return false}return true}""")
                # Newly reviewed source rows remain accessible, not taught as wrong quiz equivalents.
                assert page.evaluate("""()=>{const ids=["p6-023","p8-070","p10-103","p10-104","p11-138","p6-018","p9-085","p9-086"];return ids.every(id=>{const c=D.vocab.find(c=>c.id===id);return c.learningCounterpart&&c.learningNote&&questions("vocab",c).length===0})}""")
                assert page.evaluate("""()=>{const ids=["p6-003","p6-008","p6-010","p6-011","p6-012"];return ids.every(id=>{const c=D.vocab.find(c=>c.id===id),q=questions("vocab",c);return q.length===1&&q[0].id.endsWith(":tr")&&q[0].prompt.includes(c.learningCounterpart)&&q[0].review===c.learningNote})}""")
                assert page.evaluate("""()=>{selectModule("vocab");changeMode("learn");for(pos=0;pos<items.length;pos++){render();const c=items[pos],p=document.querySelector("#study-card"),expected=VOCAB_LEARNING_GLOSSES[c.id]||c.learningCounterpart||c.tr;if(p.children.length!==3||!p.querySelector(".card-visual").textContent.trim()||p.querySelector(".card-ar").textContent!==c.ar||p.querySelector(".vocab-meaning").textContent!==expected||p.querySelector(".warning,.card-kicker"))return false;if(vocabReviewOnly.has(c.id)&&(!VOCAB_LEARNING_GLOSSES[c.id]||questions("vocab",c).length!==0))return false}return items.length===340}""")
                assert page.evaluate("""()=>{selectModule("vocab");changeMode("quiz");for(const id of ["p6-003","p6-008","p6-010","p6-011","p6-012"]){pos=items.findIndex(q=>q.id==="vocab:"+id+":tr");if(pos<0)return false;render();const q=items[pos];if(!document.querySelector(".card-ar").textContent.includes(q.c.learningCounterpart))return false;document.querySelector("#study-card button").click();const t=document.querySelector(".answer-panel").textContent;if(!t.includes(q.c.sourceGloss)||!t.includes(q.c.learningNote)||!t.includes(q.c.ar))return false}return true}""")
                # All source cards render, followed by every question and answer.
                count=page.evaluate("""()=>{let total=0;for(const m of ["vocab","verbs","edat","grammar"]){selectModule(m);changeMode("learn");for(pos=0;pos<items.length;pos++){render();if(!document.querySelector("#study-card").textContent.trim())throw Error(m+pos);total++}}return total}""")
                assert count==578,count
                # Every question is rendered and answer is checked, without serial UI IPC.
                result=page.evaluate("""()=>{let total=0;for(const m of ["vocab","verbs","edat","grammar"]){selectModule(m);changeMode("quiz");for(pos=0;pos<items.length;pos++){const q=items[pos];render();if(m==="vocab"){const forward=q.id.endsWith(":ar"),expected=forward?q.c.ar:(q.c.learningCounterpart||q.c.tr),heading=forward?"Türkçesi?":"Arapçası?";if(q.prompt!==expected||document.querySelector(".card-ar").textContent!==expected||document.querySelector("#study-card h2").textContent!==heading||!document.querySelector(".answer-panel").hidden)throw Error("visible recall hint "+q.id)}if(q.options){document.querySelectorAll(".option")[q.correct].click()}else{[...document.querySelectorAll("#study-card button")].find(x=>x.textContent==="Cevabı göster").click();[...document.querySelectorAll(".quiz-actions button")].find(x=>x.textContent==="Bildim").click()}if(document.querySelector(".answer-panel").hidden||!mark.get(q.id)||!document.querySelector(".answer-panel").textContent.includes(q.answer))throw Error(q.id);total++}}return total}""")
                assert result==1443,result
            page.locator("#modules").select_option("vocab");page.locator('#learn').click()
            page.locator('#group').select_option(index=1)
            assert page.locator('#counts').inner_text()!='1 / 340 kart'
            assert page.locator('#search').count()==0
            page.locator('#group').select_option('')
            assert page.locator('#counts').inner_text()=='1 / 340 kart'
            page.locator('button[data-view="desktop"]').click();page.reload();assert page.locator('html').get_attribute('data-view')=='desktop'
            page.locator('button[data-view="mobile"]').click();page.reload();assert page.locator('html').get_attribute('data-view')=='mobile'
            page.wait_for_function('navigator.serviceWorker.controller !== null')
            ctx.set_offline(True);page.reload();page.locator('#study-card .card-ar').wait_for()
            page.locator("#modules").select_option("edat");page.locator('#quiz').click();page.get_by_role('button',name='Cevabı göster').click();assert page.locator('.answer-panel').is_visible()
            assert not errors,errors
            assert all(x.startswith(url) for x in requests),requests
            print(f'{width}px: both view modes, both themes, 4 modules, filters, questions, no overflow/errors, persistence and offline PASS')
            ctx.close()
        b.close()
    server.shutdown()
print('1443 generated quiz items and answers checked, all source exceptions excluded')
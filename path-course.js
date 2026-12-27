"use strict";
document.addEventListener("DOMContentLoaded",()=>{
 const p=window.ArapcaPath;if(!p)return;const file=location.pathname.split("/").pop();
 const originalSet=mark.set.bind(mark);const allQuestions=()=>["vocab","verbs","edat","grammar"].flatMap(m=>D[m].flatMap(c=>questions(m,c)));
 const persistIds=new Set(allQuestions().map(q=>q.id));mark.set=(id,ok)=>{if(persistIds.has(id))p.record(id,ok);return originalSet(id,ok)};
 if(["kelimeler.html","dilbilgisi.html","course.html"].includes(file)){
  const enabled=file==="kelimeler.html"?["vocab","verbs","edat"]:file==="dilbilgisi.html"?["grammar"]:["vocab","verbs","edat","grammar"];
  function routeModule(){const target=location.hash.slice(1);if(enabled.includes(target)&&moduleName!==target){selectModule(target)}else if(["vocab","verbs","edat","grammar"].includes(target)&&!enabled.includes(target)){selectModule(enabled[0])}}
  document.querySelectorAll("#modules button").forEach(b=>b.hidden=!enabled.includes(b.dataset.module));if(!enabled.includes(moduleName))selectModule(enabled[0]);window.addEventListener("hashchange",routeModule);const filters=document.querySelector(".path-filter-details");if(filters)filters.open=matchMedia("(min-width: 1000px)").matches;return
 }
 if(file!=="tekrar.html"&&file!=="gunluk.html")return;
 // Keep the already-tested renderer, source notes and exclusion logic intact.
 // Custom controllers replace only navigation and selection, never the questions.
 const prev=$("prev"),next=$("next"),panel=$("study-card"),count=$("counts");
 const all=allQuestions(),byId=new Map(all.map(q=>[q.id,q]));
 function present(q){moduleName=q.id.split(":")[0];mode="quiz";panel.replaceChildren();renderQuiz(q,panel)}
 if(file==="tekrar.html"){
  let list=[],index=0,showAll=false;
  function load(){const today=p.day();list=Object.keys(p.state.records).filter(id=>byId.has(id)&&(showAll||p.state.records[id].due<=today)).sort((a,b)=>p.state.records[a].due.localeCompare(p.state.records[b].due)||a.localeCompare(b)).map(id=>byId.get(id));index=0;paint()}
  function refreshCounts(){const due=Object.keys(p.state.records).filter(id=>byId.has(id)&&p.state.records[id].due<=p.day()).length;$("review-summary").textContent=due+" soru bugün tekrar bekliyor."+(p.persistent?"":" Tarayıcı kaydına erişilemedi; ilerleme yalnız bu oturumda.");count.textContent=list.length?(index+1)+" / "+list.length+" soru":""}updateCounts=refreshCounts;window.addEventListener("arapca-path-change",()=>{if(!list.length)load();else refreshCounts()});function paint(){refreshCounts();prev.disabled=index===0;next.disabled=index>=list.length-1;if(!list.length){panel.replaceChildren(el("p",null,"Henüz burada soru yok. Önce kartlarla veya günlük dersle çalışın."));panel.append(el("p",null,"Doğru cevaplar farklı günlerde 1, 3 ve 7 gün aralıklarla tekrar edilir."));return}present(list[index])}
  $("review-due").onclick=()=>{showAll=false;load()};$("review-all").onclick=()=>{showAll=true;load()};prev.onclick=()=>{if(index>0){index--;paint();panel.focus()}};next.onclick=()=>{if(index<list.length-1){index++;paint();panel.focus()}};load();return
 }
 const decks=[];
 for(const m of ["vocab","verbs","edat"]){const cards=D[m].filter(c=>questions(m,c).length>0);for(let i=0;i<cards.length;i+=5)decks.push({m,cards:cards.slice(i,i+5)})}
 const batches=decks.length,batch=Math.min(p.state.batch,batches);
 if(batch>=batches){$("daily-stage").textContent="Kısa derslerin tamamı bitti.";$("daily-controller").hidden=true;const finish=$("daily-finish");finish.hidden=false;const link=el("a","primary","Tekrar bölümüne geç");link.href="tekrar.html";finish.append(el("h2",null,"Şimdi öğrendiklerini pekiştir."),el("p",null,"Tüm kaynak kartları Kelimeler bölümünde açık. Sure çözümlemelerine de başlayabilirsin."),link);return}
 const {m:dailyModule,cards}=decks[batch],moduleLabel={vocab:"Kelimeler",verbs:"Fiil aileleri",edat:"Fiil + edat"}[dailyModule];
 let phase="learn",index=0;updateCounts=()=>{count.textContent="İşaretlenen: "+dailyAnswers.size+" / "+quiz.length};const quiz=cards.map(c=>questions(dailyModule,c)[0]),dailyAnswers=new Set();
 const originalDaily=mark.set;mark.set=(id,ok)=>{dailyAnswers.add(id);return originalDaily(id,ok)};
 function stage(){const progress=$("daily-stage"),actions=$("daily-actions");actions.replaceChildren();panel.replaceChildren();$("daily-controller").hidden=false;prev.hidden=false;next.hidden=false;
  if(phase==="learn"){progress.textContent="Ders "+(batch+1)+" / "+batches+" · "+moduleLabel+" ("+(index+1)+"/"+cards.length+")";count.textContent="Kaynak sırasındaki kartlar";moduleName=dailyModule;mode="learn";renderLearn(cards[index],panel);if(dailyModule==="verbs"){const grid=panel.querySelector(".course-forms");if(grid&&grid.children.length>2){const more=el("details","path-extra");more.append(el("summary",null,"Diğer fiil biçimleri"));const rest=el("div","course-forms");while(grid.children.length>2)rest.append(grid.children[2]);more.append(rest);grid.after(more)}}prev.disabled=index===0;next.disabled=false;next.textContent=index===cards.length-1?"Kısa kurala geç":"Sonraki kart"}
  else if(phase==="rule"){progress.textContent="2 · Kısa ek kural ve bir örnek";count.textContent="Temel dilbilgisi";const g=D.grammar[batch%D.grammar.length];panel.append(el("h2",null,g.title),para("Kural:",g.rule));if(g.examples?.length){const x=g.examples[0];panel.append(ar("p","card-ar",x.ar),para("Karşılık:",x.tr),para("Açıklama:",x.why))}panel.append(para("Dikkat:",g.caveat,"note"));prev.disabled=false;next.disabled=false;next.textContent="Kartları hatırla"}
  else if(phase==="quiz"){progress.textContent="3 · Hatırlama ("+(index+1)+"/"+quiz.length+")";count.textContent="Kısa değerlendirme";present(quiz[index]);prev.disabled=false;next.disabled=false;next.textContent=index===quiz.length-1?"Dersi bitir":"Sonraki soru"}
  else {const complete=dailyAnswers.size===quiz.length;progress.textContent=complete?"Ders tamamlandı":"Eksik sorular var";$("daily-controller").hidden=true;const finish=$("daily-finish");finish.hidden=false;if(complete)p.advanceBatch(batch+1);finish.replaceChildren(el("h2",null,complete?"Bugünkü kısa döngü tamamlandı.":"Atlanan soruları tamamla."),el("p",null,dailyAnswers.size+" / "+quiz.length+" soru işaretlendi."));if(complete){finish.append(el("p",null,p.persistent?"Zor sorular Tekrar bölümünde bekliyor.":"İlerleme kalıcı olarak kaydedilemedi. Kaydedilemeyen yanıtlar bu sayfadan ayrıldığında kaybolabilir."));const a=el("a","primary",p.persistent?"Öğrenme yoluna dön":"Kaydetmeden ana sayfaya dön");a.href="index.html";finish.append(a)}else{const b=el("button",null,"Atlanan sorulara dön");b.onclick=()=>{finish.hidden=true;phase="quiz";index=quiz.findIndex(q=>!dailyAnswers.has(q.id));stage()};finish.append(b)}}
 }
 prev.onclick=()=>{if(phase==="learn"&&index>0)index--;else if(phase==="rule"){phase="learn";index=cards.length-1}else if(phase==="quiz"){if(index>0)index--;else phase="rule"}stage();panel.focus()};
 next.onclick=()=>{if(phase==="learn"){if(index<cards.length-1)index++;else phase="rule"}else if(phase==="rule"){phase="quiz";index=0}else if(phase==="quiz"){if(index<quiz.length-1)index++;else phase="finish"}stage();if(phase!=="finish")panel.focus()};stage()
});
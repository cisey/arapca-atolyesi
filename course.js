"use strict";
const D=COURSE_DATA,$=id=>document.getElementById(id);
function mixed(node,text){node.replaceChildren();text=String(text??"");let end=0;for(const m of text.matchAll(/\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*(?:[ \t]+\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*)*/gu)){if(m.index>end)node.append(document.createTextNode(text.slice(end,m.index)));const b=document.createElement("bdi");b.lang="ar";b.dir="rtl";b.textContent=m[0];node.append(b);end=m.index+m[0].length}if(end<text.length)node.append(document.createTextNode(text.slice(end)))}
function el(tag,cls,text){const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)mixed(n,text);return n}
function ar(tag,cls,text){const n=el(tag,cls);n.lang="ar";n.dir="rtl";n.textContent=text;return n}
const labels={past:"Geçmiş zaman",present:"Muzâri",imperative:"Emir",agent:"İsm-i fâil",masdar:"Mastar"};
const modes={vocab:["Kelime kartları","340 kart · 591 hatırlama"],verbs:["Fiil aileleri","206 kaynak · 205 etkin"],edat:["Fiil + edat","24 satır · 33 soru"],grammar:["Temel dilbilgisi","8 konu · 40 soru"]};
const groups={vocab:Object.fromEntries(D.vocabGroups.map(g=>[g.id,g.topic+" · "+g.category])),verbs:D.verbGroups,edat:D.edatGroups,grammar:Object.fromEntries(D.grammar.map(g=>[g.id,g.title]))};
const categories={vocab:c=>c.group,verbs:c=>c.category,edat:c=>c.group,grammar:c=>c.id};
let moduleName="vocab",mode="learn",pos=0,items=[],shuffleMode=false,mark=new Map();
const root=document.documentElement,theme=$("theme");function setTheme(dark){root.dataset.theme=dark?"dark":"light";theme.setAttribute("aria-pressed",String(dark));theme.textContent=dark?"☀ Açık tema":"☾ Koyu tema";try{localStorage.setItem("arapca-theme",root.dataset.theme)}catch{}}let pref;try{pref=localStorage.getItem("arapca-theme")}catch{}setTheme(pref==="dark"||(!pref&&matchMedia("(prefers-color-scheme: dark)").matches));theme.onclick=()=>setTheme(root.dataset.theme!=="dark");
function flagged(c,k){return c.review?.field===k||Boolean(c.review?.fields?.includes(k))}
function eligible(c,k){return !c.studyExcluded&&Boolean(c.forms[k])&&!flagged(c,k)}
function normalize(s){return String(s).normalize("NFD").replace(/[\u064b-\u065f\u0670]/g,"").normalize("NFC").toLocaleLowerCase("tr")}
// Reviewed semantic/context conflicts stay in the source catalogue, never in recall.
const vocabReviewOnly=new Set("p6-002 p6-004 p8-057 p10-094 p10-095 p10-096 p10-098 p10-099 p10-102 p11-117 p11-118 p11-119 p11-129 p11-130 p11-131 p11-136 p13-175 p14-212 p15-237 p16-257 p16-268 p18-307 p19-328 p6-023 p8-070 p10-103 p10-104 p11-138 p6-018 p9-085 p9-086".split(" "));
const meaningKey=c=>c.tr.trim().toLocaleLowerCase("tr");
const meaningCounts=new Map(),arabicMeanings=new Map();
const visibleKey=s=>s.normalize("NFC").trim().replace(/\s+/g," ").toLocaleLowerCase("tr");
for(const c of D.vocab){const k=meaningKey(c);meaningCounts.set(k,(meaningCounts.get(k)||0)+1);const ar=visibleKey(c.ar), meanings=arabicMeanings.get(ar)||new Set();meanings.add(visibleKey(c.tr));arabicMeanings.set(ar,meanings)}
function ambiguousReverse(c){return meaningCounts.get(meaningKey(c))>1}
function ambiguousForward(c){return arabicMeanings.get(visibleKey(c.ar)).size>1}
function vocabStatus(c){
 if(vocabReviewOnly.has(c.id))return "Anlam/bağlam incelemesi: bu kart iki yönde test dışı.";
 const notes=[];
 if(ambiguousReverse(c))notes.push("Aynı Türkçe karşılığa sahip başka kart var: Türkçeden Arapçaya test dışı.");
 if(ambiguousForward(c))notes.push("Aynı Arapça yazım farklı bağlamlarda başka karşılık taşır: Arapçadan Türkçeye test dışı.");
 return notes.join(" ")
}
function questions(m,c){
 const q=(id,prompt,answer,info,source,review)=>({id:m+":"+c.id+":"+id,c,prompt,answer,info,source,review});
 if(m==="vocab"){
   if(vocabReviewOnly.has(c.id))return [];
   const source=c.sourceGloss??"Kaynakta Türkçe karşılık yok; Türkçe ad biçimi öğretim için eklenmiştir.";
   const review=c.learningNote||c.note||"";
   const out=[];if(!ambiguousForward(c))out.push(q("ar",c.ar+" — Bu kaynak kartındaki karşılığı hatırla",c.tr,c.mnemonic,source,review));
   if(!ambiguousReverse(c))out.push(q("tr",(c.learningCounterpart||c.tr)+" — Bu kaynak kartındaki biçimi hatırla",c.ar,"Aynı anlam başka Arapça ifadelerle verilebilir; tek geçerli çeviri iddiası değildir.",source,review));
   return out
 }
 if(m==="verbs"){
   // Two source rows spell the same past form but have different roots/contexts.
   // These short cues are taken from the existing verified reverseCue/learningNote.
   const clue={"v28-09":"Az kalsın bir şey olacakken; yaklaşma anlamı.","v28-10":"Hile/tuzak kurmak"}[c.id];
   return Object.keys(labels).filter(k=>k!=="past"&&eligible(c,k)).map(k=>q(k,c.forms.past+(clue?" · "+clue:"")+" — Kaynak satırındaki "+labels[k]+" biçimi?",c.forms[k],c.mnemonic,c.gloss,[c.learningNote,c.review?.note].filter(Boolean).join(" · ")))
 }
 if(m==="edat"){const out=[];if(c.meaningQuiz)out.push(q("meaning",c.sourceArabic+" — Bağlamdaki öğrenme karşılığı?",c.learnGloss,"",c.sourceGloss,c.note));if(c.blank)out.push(q("context",c.blank,c.answer,c.example+" · "+c.exampleGloss,c.sourceGloss,c.note));return out}
 return c.questions.map((x,i)=>({...q(i,x[0],x[1][x[2]],x[3]),options:x[1],correct:x[2]}))
}
function selectModule(m){moduleName=m;pos=0;shuffleMode=false;$("search").value="";const sel=$("group");sel.replaceChildren(new Option("Tüm konular",""));for(const [id,name] of Object.entries(groups[m]))sel.append(new Option(name,id));document.querySelectorAll("#modules button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.module===m)));if(location.hash!=="#"+m){try{history.replaceState(null,"","#"+m)}catch{location.hash=m}}rebuild()}
function buildItems(){const cat=$("group").value,s=normalize($("search").value.trim());const cards=D[moduleName].filter(c=>(!cat||categories[moduleName](c)===cat)&&(!s||normalize(JSON.stringify(c)).includes(s)));const out=mode==="quiz"?cards.flatMap(c=>questions(moduleName,c)):cards;if(shuffleMode){for(let i=out.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[out[i],out[j]]=[out[j],out[i]]}}return out}
function rebuild(){items=buildItems();pos=0;render()}
function para(label,text,cls){const n=el("p",cls);n.append(el("strong",null,label+" "),el("span",null,text));return n}
function renderLearn(c,p){const icon=c.visual||c.icon;if(icon)p.append(el("span","card-visual",icon));if(moduleName==="vocab"){p.append(ar("p","card-ar",c.ar),para("Kaynakta verilen karşılık:",c.sourceGloss??"Kaynakta Türkçe karşılık verilmemiş."));if(c.learningCounterpart)p.append(para("Öğrenme karşılığı (bağlam):",c.learningCounterpart,"note"));else if(c.sourceGloss==null||c.tr!==c.sourceGloss)p.append(para("Öğrenme için eklenen karşılık:",c.tr));if(vocabStatus(c))p.append(el("p","warning",vocabStatus(c)));if(c.learningNote)p.append(para("Öğrenme notu (bağlam/yazım):",c.learningNote,"warning"));if(c.sourceAr&&c.sourceAr!==c.ar)p.append(para("Kaynak yazımı:",c.sourceAr));if(c.mnemonic&&!vocabReviewOnly.has(c.id))p.append(para("Görsel çağrışım:",c.mnemonic,"note"));if(c.note)p.append(para("Not:",c.note));p.append(el("p","card-kicker","Kaynak: basılı s. "+(c.page-5)+" · "+c.topic));return}
 if(moduleName==="verbs"){p.append(ar("p","card-ar",c.forms.past),para("Kaynak anlamı:",c.gloss),el("p","card-kicker","Kaynak: basılı s. "+(c.page-6)+" · Frekans (kaynağa göre): "+c.freq));if(c.studyExcluded)p.append(el("p","warning","Bu kaynak ailesi tamamen ezber ve test dışıdır."));else if(c.studyRestricted)p.append(el("p","warning","Yalnız mâzi ve anlam çalışılır; diğer biçimler kaynak gösterimi/test dışıdır."));const grid=el("div","course-forms");for(const k of Object.keys(labels)){const f=el("div","form-card"+(!eligible(c,k)?" flag":""));f.append(ar("strong",null,c.forms[k]||"—"),el("small",null,labels[k]),el("small",null,eligible(c,k)?"Çalışılır":"Test dışı"));grid.append(f)}p.append(grid);if(c.review?.note)p.append(para("Denetim notu:",c.review.note,"warning"));if(c.learningNote)p.append(para("Öğrenme notu:",c.learningNote,"note"));if(!c.studyExcluded&&c.mnemonic)p.append(para("Çağrışım:",c.mnemonic));return}
 if(moduleName==="edat"){p.append(ar("p","card-ar",c.sourceArabic),para("Kaynak anlamı:",c.sourceGloss),para("Öğrenme karşılığı:",c.learnGloss),para("Bağlam:",c.note,"note"));if(!c.meaningQuiz)p.append(el("p","warning","Anlam örtüşmesi: bu satır anlam testine alınmaz."));if(c.example)p.append(ar("p","card-ar",c.example),para("Özgün örnek:",c.exampleGloss));return}
 p.append(el("h2",null,c.title),para("Kural:",c.rule),para("Dikkat:",c.caveat,"note"));if(c.table?.length){const sc=el("div","table-scroll"),tbl=el("table","course-table");tbl.setAttribute("aria-label",c.title+" örnek tablosu");for(const row of c.table){const tr=el("tr");for(const cell of row)tr.append(el("td",null,cell));tbl.append(tr)}sc.append(tbl);p.append(sc)}for(const x of c.examples||[]){const ex=el("div","course-example");ex.append(ar("p","card-ar",x.ar),para("Karşılık:",x.tr),para("Açıklama:",x.why));p.append(ex)}}
function renderQuiz(q,p){p.append(el("h2",null,"Hatırla, sonra cevabı aç"),el("p","card-ar",q.prompt));const feedback=el("p","feedback");feedback.setAttribute("role","status");const ans=el("div","answer-panel");ans.hidden=true;ans.append(para(moduleName==="vocab"?"Bu karttaki hatırlama cevabı:":"Cevap:",q.answer));if(q.source!==undefined)ans.append(para("Kaynakta verilen karşılık:",q.source));if(q.review)ans.append(para("Öğrenme / denetim notu:",q.review,"warning"));if(q.info)ans.append(para("Açıklama:",q.info));if(q.options){q.options.forEach((x,i)=>{const b=el("button","option",x);b.onclick=()=>{mark.set(q.id,i===q.correct);feedback.textContent=i===q.correct?"Doğru.":"Tekrar düşün.";ans.hidden=false;updateCounts()};p.append(b)})}else{const reveal=el("button",null,"Cevabı göster");reveal.onclick=()=>{ans.hidden=false;reveal.disabled=true;const acts=el("div","quiz-actions");for(const [text,ok] of [["Bildim",true],["Tekrar et",false]]){const b=el("button",null,text);b.onclick=()=>{mark.set(q.id,ok);feedback.textContent=ok?"Bildim olarak işaretlendi.":"Tekrar için işaretlendi.";updateCounts()};acts.append(b)}ans.append(acts)};p.append(reveal)}p.append(ans,feedback)}
function updateCounts(){$("counts").textContent=items.length?((pos+1)+" / "+items.length+" "+(mode==="quiz"?"soru":"kart")+(mode==="quiz"?" · "+items.filter(x=>mark.has(x.id)).length+" yanıtlandı":"")):"Sonuç bulunamadı."}
function render(){const p=$("study-card");p.replaceChildren();$("prev").disabled=pos<=0;$("next").disabled=pos>=items.length-1;updateCounts();if(!items.length){p.append(el("p",null,"Aramayı veya kategoriyi değiştirin."));return}if(mode==="quiz")renderQuiz(items[pos],p);else renderLearn(items[pos],p)}
for(const [m,[name,sub]] of Object.entries(modes)){const b=el("button",null);b.type="button";b.dataset.module=m;b.append(el("strong",null,name),el("small",null,sub));b.onclick=()=>selectModule(m);$("modules").append(b)}
$("group").onchange=rebuild;$("search").oninput=rebuild;function changeMode(m){mode=m;shuffleMode=false;$("learn").setAttribute("aria-pressed",String(m==="learn"));$("quiz").setAttribute("aria-pressed",String(m==="quiz"));rebuild()}$("learn").onclick=()=>changeMode("learn");$("quiz").onclick=()=>changeMode("quiz");$("shuffle").onclick=()=>{shuffleMode=true;rebuild()};$("prev").onclick=()=>{if(pos>0){pos--;render();$("study-card").focus()}};$("next").onclick=()=>{if(pos<items.length-1){pos++;render();$("study-card").focus()}};selectModule(Object.hasOwn(modes,location.hash.slice(1))?location.hash.slice(1):"vocab");
if("serviceWorker" in navigator&&location.protocol!=="file:")navigator.serviceWorker.register("./sw.js").catch(()=>{});
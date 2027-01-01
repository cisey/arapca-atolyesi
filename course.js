"use strict";
const D=COURSE_DATA,$=id=>document.getElementById(id);
function mixed(node,text){node.replaceChildren();text=String(text??"");let end=0;for(const m of text.matchAll(/\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*(?:[ \t]+\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*)*/gu)){if(m.index>end)node.append(document.createTextNode(text.slice(end,m.index)));const b=document.createElement("bdi");b.lang="ar";b.dir="rtl";b.textContent=m[0];node.append(b);end=m.index+m[0].length}if(end<text.length)node.append(document.createTextNode(text.slice(end)))}
function el(tag,cls,text){const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)mixed(n,text);return n}
function ar(tag,cls,text){const n=el(tag,cls);n.lang="ar";n.dir="rtl";n.textContent=text;return n}
const labels={past:"Geçmiş zaman",present:"Muzâri",imperative:"Emir",agent:"İsm-i fâil",masdar:"Mastar"};
const modes={"vocab":"Kelime Kartları","verbs":"Fiil Aileleri","edat":"Fiil + Edat","grammar":"Temel Dilbilgisi"};
const topicPdfs={"vocab":"kelime-kartlari.pdf?v=20270101-comics12","verbs":"fiil-aileleri.pdf","edat":"fiil-edat.pdf","grammar":"temel-dilbilgisi.pdf"};
const groups={vocab:Object.fromEntries(D.vocabGroups.map(g=>[g.id,g.topic+" · "+g.category])),verbs:D.verbGroups,edat:D.edatGroups,grammar:Object.fromEntries(D.grammar.map(g=>[g.id,g.title]))};
const categories={vocab:c=>c.group,verbs:c=>c.category,edat:c=>c.group,grammar:c=>c.id};
let moduleName="vocab",mode="learn",pos=0,items=[],shuffleMode=false,mark=new Map();
const root=document.documentElement,theme=$("theme");function setTheme(dark){root.dataset.theme=dark?"dark":"light";theme.setAttribute("aria-pressed",String(dark));theme.textContent=dark?"☀ Açık tema":"☾ Koyu tema";try{localStorage.setItem("arapca-theme",root.dataset.theme)}catch{}}let pref;try{pref=localStorage.getItem("arapca-theme")}catch{}setTheme(pref==="dark"||(!pref&&matchMedia("(prefers-color-scheme: dark)").matches));theme.onclick=()=>setTheme(root.dataset.theme!=="dark");
function flagged(c,k){return c.review?.field===k||Boolean(c.review?.fields?.includes(k))}
function eligible(c,k){return !c.studyExcluded&&Boolean(c.forms[k])&&!flagged(c,k)}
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
   const out=[];if(!ambiguousForward(c))out.push(q("ar",c.ar,c.tr,c.mnemonic,source,review));
   if(!ambiguousReverse(c))out.push(q("tr",(c.learningCounterpart||c.tr),c.ar,"Aynı anlam başka Arapça ifadelerle verilebilir; tek geçerli çeviri iddiası değildir.",source,review));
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
function selectModule(m){if(!Array.from($("modules").options).some(o=>o.value===m))return;moduleName=m;pos=0;shuffleMode=false;const sel=$("group");sel.replaceChildren(new Option("Tüm konular",""));for(const [id,name] of Object.entries(groups[m]))sel.append(new Option(name,id));$("modules").value=m;const pdf=$("topic-pdf");if(pdf){pdf.href="pdf/"+topicPdfs[m];pdf.setAttribute("aria-label",modes[m]+" PDF indir")}if(location.hash!=="#"+m){try{history.replaceState(null,"","#"+m)}catch{location.hash=m}}rebuild()}
function buildItems(){const cat=$("group").value;const cards=D[moduleName].filter(c=>!cat||categories[moduleName](c)===cat);const out=mode==="quiz"?cards.flatMap(c=>questions(moduleName,c)):cards;if(shuffleMode){for(let i=out.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[out[i],out[j]]=[out[j],out[i]]}}return out}
function rebuild(){for(const link of document.querySelectorAll("[data-comic-group]"))link.hidden=moduleName!=="vocab"||!!$("group").value&&$("group").value!==link.dataset.comicGroup;items=buildItems();pos=0;render()}
function para(label,text,cls){const n=el("p",cls);n.append(el("strong",null,label+" "),el("span",null,text));return n}
// Learning meanings are the same reviewed, concise display counterparts as the digital vocabulary booklet.
const VOCAB_LEARNING_GLOSSES=Object.freeze({
  "p10-094": "…dığı şey ile; …ması nedeniyle",
  "p10-095": "…dığı şey hakkında / …den",
  "p10-096": "…dığı şeyde; konuda",
  "p10-098": "…dığı şeye; … için",
  "p10-099": "…dığı şeyden; …den dolayı",
  "p10-102": "… olduğunu; ki (bağlama göre)",
  "p10-103": "Ancak; sadece",
  "p10-104": "Sanki; …miş gibi",
  "p10-107": "…den; hakkında",
  "p10-110": "İçin; ait (bağlama göre)",
  "p10-111": "…den; …dan; bir kısmı",
  "p10-112": "…e doğru; …e kadar",
  "p10-113": "Hatta; …e kadar (bağlama göre)",
  "p10-114": "Üstünde; üzerine; aleyhine",
  "p10-116": "Ve (bağlama göre diğer görevler)",
  "p11-117": "Gerçekleşme, vurgu veya ihtimal",
  "p11-118": "…ecek (gelecek zaman)",
  "p11-119": "…ecek (gelecek zaman)",
  "p11-122": "Elbette; gerçekten (vurgu)",
  "p11-123": "…sın; …sin (emir lâmı)",
  "p11-124": "Belirli isim takısı",
  "p11-128": "Her; bütün; tümü",
  "p11-129": "Gerçekten; şüphesiz",
  "p11-130": "… olduğunu; ki",
  "p11-131": "Sanki; …miş gibi",
  "p11-135": "Eğer; şayet (bağlama göre)",
  "p11-136": "Nesne zamiri tabanı + ek",
  "p11-138": "…dığı zaman; henüz …madı",
  "p11-139": "Eğer … olsaydı",
  "p12-142": "Rab; sahip, terbiye eden (bağlama göre)",
  "p12-143": "Çok merhametli",
  "p12-146": "Çok şükreden / şükre karşılık veren",
  "p12-148": "Çok bağışlayan",
  "p12-152": "Vekil; güvenilip dayanılan",
  "p12-154": "Son; ahiret (dişil biçim)",
  "p12-156": "Güvenilir; emin",
  "p12-159": "Tövbeleri çokça kabul eden",
  "p13-170": "Daha çok; en çok; çoğu",
  "p13-173": "Daha yakın; daha düşük / az",
  "p13-175": "Daha doğru yolda; daha iyi rehber",
  "p13-176": "Daha layık; öncelikli; daha yakın",
  "p13-179": "Çok bilen; bilgisi geniş",
  "p13-184": "Merhametli; esirgeyen",
  "p13-185": "Pek büyük; çok ulu",
  "p13-187": "Şerefli; değerli; cömert",
  "p13-188": "Lütufkâr; incelikleri bilen",
  "p14-189": "Resûl; elçi",
  "p14-190": "Nebî; peygamber",
  "p14-191": "Nebîler; peygamberler",
  "p14-205": "Şeytan (çoğulu: şeytanlar)",
  "p14-206": "Firavun",
  "p14-207": "Âd kavmi",
  "p14-209": "Ayet; işaret; mucize (bağlama göre)",
  "p14-210": "Açık delil; açık kanıt",
  "p14-212": "Koyun, keçi, sığır, deve gibi hayvanlar",
  "p14-218": "Gündüz",
  "p15-221": "Arkadaş; yoldaş; ... ehli (bağlama göre)",
  "p15-222": "Akıbet; son; sonuç",
  "p15-226": "Buluşma; kavuşma; görüşme",
  "p15-227": "Belirlenmiş; adı konmuş",
  "p15-230": "Vay haline; yazıklar olsun",
  "p15-234": "Ücret; ödül; ecir (bağlama göre)",
  "p15-235": "Belirlenmiş süre; ecel",
  "p15-237": "Elem verici; acı veren",
  "p15-238": "Sevap; ödül; mükâfat",
  "p15-240": "Karşılık; ceza ya da mükâfat",
  "p15-241": "Bahçe; cennet (bağlama göre)",
  "p15-244": "Saat; zaman dilimi; kıyamet saati",
  "p16-246": "Takvâ; Allah’a karşı gelmekten sakınma",
  "p16-247": "Hak; gerçek; hakikat",
  "p16-250": "Hamd; övgü ve şükür",
  "p16-251": "Din; hesap/karşılık (bağlama göre)",
  "p16-252": "Zekât; arınma (bağlama göre)",
  "p16-253": "Şahit, tanık; şehit (bağlama göre)",
  "p16-256": "Nur; ışık; aydınlık",
  "p16-257": "Bir; kimse; eşsiz tek (bağlama göre)",
  "p16-260": "Şahitlik; tanıklık; görünen (bağlama göre)",
  "p16-262": "Ahit; söz; antlaşma",
  "p16-263": "Gayb; görülmeyen, bilinmeyen",
  "p16-265": "Kelime; söz",
  "p16-268": "Bir (eril / dişil)",
  "p17-272": "Hayır; iyilik; daha iyi / mal (bağlama göre)",
  "p17-276": "Günah; sakınca; vebal",
  "p17-277": "Haram; yasak; dokunulmaz (bağlama göre)",
  "p17-279": "Hadis; söz; haber; anlatı",
  "p17-282": "Otorite; yetki; delil (bağlama göre)",
  "p17-283": "Lütuf; fazilet; üstünlük",
  "p17-285": "Mülkiyet; hükümranlık",
  "p17-289": "Azap; sıkıntı; güç/şiddet (bağlama göre)",
  "p17-291": "Aynı; eşit; fark etmez (bağlama göre)",
  "p18-294": "Baba; babacığım; babalar",
  "p18-295": "Eş; çift; tür (bağlama göre)",
  "p18-299": "Baba; anne ve baba (ikili)",
  "p18-306": "Göz; su kaynağı (bağlama göre)",
  "p18-307": "Gözler; bakışlar; görme yetileri",
  "p18-311": "Göğüs; gönül (bağlama göre)",
  "p18-314": "Nefis; kişi; benlik (bağlama göre)",
  "p19-321": "Sırat; yol",
  "p19-322": "Âlem; âlemler (çoğul)",
  "p19-324": "Yerleşim yeri; kasaba, şehir",
  "p19-327": "Mescit; cami",
  "p19-328": "Yer; mevki/itibar (ikinci biçim)",
  "p19-329": "Ümmet; topluluk; millet",
  "p19-330": "Kavim; halk; topluluk",
  "p19-334": "Dişi; kadın (bağlama göre)",
  "p19-335": "Kul; köle (bağlama göre)",
  "p19-337": "İnkâr edenler (bağlama göre)",
  "p19-340": "Dost; koruyucu; veli (bağlama göre)",
  "p6-001": "Bu (eril tekil)",
  "p6-002": "Şu / o (eril tekil)",
  "p6-003": "Bu (dişil tekil)",
  "p6-004": "Şu / o (dişil tekil)",
  "p6-005": "Bunlar (çoğul)",
  "p6-006": "Şunlar / onlar (çoğul)",
  "p6-007": "O ki (eril tekil)",
  "p6-008": "O ki (dişil tekil)",
  "p6-009": "Onlar ki (eril ya da karma çoğul)",
  "p6-010": "Bu / bunlar (insan dışı çoğul)",
  "p6-011": "Şu / şunlar (insan dışı çoğul)",
  "p6-012": "O ki (insan dışı çoğul)",
  "p6-013": "İlah yoktur",
  "p6-014": "Ancak Allah (cc)",
  "p6-015": "Hayır!; asla",
  "p6-016": "Gelecek zaman olumsuzluğu",
  "p6-017": "Geçmiş zaman olumsuzluğu",
  "p6-018": "Olumsuzluk edatı (bağlama göre)",
  "p6-019": "Değil (isim cümlesinde)",
  "p6-020": "Evet (olumsuzluğu reddeden cevap)",
  "p6-023": "Hariç; ancak (istisna)",
  "p7-025": "Onun (eril tekil)",
  "p7-026": "Onların (eril / karma çoğul)",
  "p7-027": "Senin (eril tekil)",
  "p7-028": "Sizin (eril / karma çoğul)",
  "p7-031": "Onun (dişil tekil)",
  "p7-032": "Onların (dişil çoğul)",
  "p7-033": "Senin (dişil tekil)",
  "p7-034": "İkisinin (ikili)",
  "p7-035": "Siz ikinizin (ikili)",
  "p7-036": "O (eril tekil)",
  "p7-037": "Onlar (eril / karma çoğul)",
  "p7-038": "Sen (eril tekil)",
  "p7-039": "Siz (eril / karma çoğul)",
  "p7-042": "O (dişil tekil)",
  "p7-043": "Onlar (dişil çoğul)",
  "p7-044": "Sen (dişil tekil)",
  "p8-049": "Önünde; karşısında; öncesinde",
  "p8-052": "Arkasında; ötesinde",
  "p8-057": "Bulunduğu yerde; nerede",
  "p8-060": "Kim; kimse (bağlama göre)",
  "p8-064": "Kaç; nice (bağlama göre)",
  "p8-070": "… olmasaydı; neden …mıyor/madı?",
  "p9-071": "… sahibi (eril)",
  "p9-072": "… sahibi (dişil)",
  "p9-074": "Ehl; aile; mensuplar",
  "p9-075": "Aile; hanedan; yakın çevre",
  "p9-076": "Dikkat!; …mez misiniz?",
  "p9-080": "Örnek; mesel",
  "p9-081": "Kimden; …kimseden",
  "p9-082": "Önce; …den önce",
  "p9-085": "…dığı zaman (geçmiş)",
  "p9-086": "…ınca; …dığı zaman (koşul/zaman)",
  "p9-087": "Sonra; ardından",
  "p9-090": "Yanında; katında; nezdinde",
  "p9-093": "…mamak; …masın"
});
function renderLearn(c,p){const icon=moduleName==="vocab"&&["p6-010","p6-011"].includes(c.id)?"📚":c.visual||c.icon;if(icon)p.append(el("span","card-visual",icon));if(moduleName==="vocab"){p.append(ar("p","card-ar",c.ar),el("p","vocab-meaning",VOCAB_LEARNING_GLOSSES[c.id]||c.learningCounterpart||c.tr));return}
 if(moduleName==="verbs"){p.append(ar("p","card-ar",c.forms.past),para("Kaynak anlamı:",c.gloss),el("p","card-kicker","Kaynak: basılı s. "+(c.page-6)+" · Frekans (kaynağa göre): "+c.freq));if(c.studyExcluded)p.append(el("p","warning","Bu kaynak ailesi tamamen ezber ve test dışıdır."));else if(c.studyRestricted)p.append(el("p","warning","Yalnız mâzi ve anlam çalışılır; diğer biçimler kaynak gösterimi/test dışıdır."));const grid=el("div","course-forms");for(const k of Object.keys(labels)){const f=el("div","form-card"+(!eligible(c,k)?" flag":""));f.append(ar("strong",null,c.forms[k]||"—"),el("small",null,labels[k]),el("small",null,eligible(c,k)?"Çalışılır":"Test dışı"));grid.append(f)}p.append(grid);if(c.review?.note)p.append(para("Denetim notu:",c.review.note,"warning"));if(c.learningNote)p.append(para("Öğrenme notu:",c.learningNote,"note"));if(!c.studyExcluded&&c.mnemonic)p.append(para("Çağrışım:",c.mnemonic));return}
 if(moduleName==="edat"){p.append(ar("p","card-ar",c.sourceArabic),para("Kaynak anlamı:",c.sourceGloss),para("Öğrenme karşılığı:",c.learnGloss),para("Bağlam:",c.note,"note"));if(!c.meaningQuiz)p.append(el("p","warning","Anlam örtüşmesi: bu satır anlam testine alınmaz."));if(c.example)p.append(ar("p","card-ar",c.example),para("Özgün örnek:",c.exampleGloss));return}
 p.append(el("h2",null,c.title),para("Kural:",c.rule),para("Dikkat:",c.caveat,"note"));if(c.table?.length){const sc=el("div","table-scroll"),tbl=el("table","course-table");tbl.setAttribute("aria-label",c.title+" örnek tablosu");for(const row of c.table){const tr=el("tr");for(const cell of row)tr.append(el("td",null,cell));tbl.append(tr)}sc.append(tbl);p.append(sc)}for(const x of c.examples||[]){const ex=el("div","course-example");ex.append(ar("p","card-ar",x.ar),para("Karşılık:",x.tr),para("Açıklama:",x.why));p.append(ex)}}
function renderQuiz(q,p){p.append(el("h2",null,moduleName==="vocab"?(q.id.endsWith(":ar")?"Türkçesi?":"Arapçası?"):"Hatırla, sonra cevabı aç"),el("p","card-ar",q.prompt));const feedback=el("p","feedback");feedback.setAttribute("role","status");const ans=el("div","answer-panel");ans.hidden=true;ans.append(para(moduleName==="vocab"?"Bu karttaki hatırlama cevabı:":"Cevap:",q.answer));if(q.source!==undefined)ans.append(para("Kaynakta verilen karşılık:",q.source));if(q.review)ans.append(para("Öğrenme / denetim notu:",q.review,"warning"));if(q.info)ans.append(para("Açıklama:",q.info));if(q.options){const buttons=[];q.options.forEach((x,i)=>{const b=el("button","option",x);b.type="button";b.setAttribute("aria-pressed","false");b.onclick=()=>{const ok=i===q.correct;mark.set(q.id,ok);buttons.forEach((choice,j)=>{choice.classList.toggle("correct",j===q.correct);choice.classList.toggle("incorrect",j===i&&!ok);choice.setAttribute("aria-pressed",String(j===i))});feedback.textContent=ok?"✓ Doğru Cevap":"✕ Yanlış Cevap";feedback.dataset.result=ok?"correct":"incorrect";ans.hidden=false;updateCounts()};buttons.push(b);p.append(b)})}else{const reveal=el("button",null,"Cevabı göster");reveal.onclick=()=>{ans.hidden=false;reveal.disabled=true;const acts=el("div","quiz-actions");for(const [text,ok] of [["Bildim",true],["Tekrar et",false]]){const b=el("button",null,text);b.onclick=()=>{mark.set(q.id,ok);feedback.textContent=ok?"✓ Bildim olarak işaretlendi.":"✕ Tekrar için işaretlendi.";feedback.dataset.result=ok?"correct":"incorrect";updateCounts()};acts.append(b)}ans.append(acts)};p.append(reveal)}p.append(feedback,ans)}
function updateCounts(){$("counts").textContent=items.length?((pos+1)+" / "+items.length+" "+(mode==="quiz"?"soru":"kart")+(mode==="quiz"?" · "+items.filter(x=>mark.has(x.id)).length+" yanıtlandı":"")):"Sonuç bulunamadı."}
function render(){const p=$("study-card");p.replaceChildren();$("prev").disabled=pos<=0;$("next").disabled=pos>=items.length-1;updateCounts();if(!items.length){p.append(el("p",null,"Başka Bir Kategori Seçin."));return}if(mode==="quiz")renderQuiz(items[pos],p);else renderLearn(items[pos],p)}
$("modules").onchange=e=>selectModule(e.target.value);$("group").onchange=rebuild;function changeMode(m){mode=m;shuffleMode=false;$("learn").setAttribute("aria-pressed",String(m==="learn"));$("quiz").setAttribute("aria-pressed",String(m==="quiz"));rebuild()}$("learn").onclick=()=>changeMode("learn");$("quiz").onclick=()=>changeMode("quiz");$("shuffle").onclick=()=>{shuffleMode=true;rebuild()};$("prev").onclick=()=>{if(pos>0){pos--;render();$("study-card").focus()}};$("next").onclick=()=>{if(pos<items.length-1){pos++;render();$("study-card").focus()}};selectModule(Array.from($("modules").options).some(o=>o.value===location.hash.slice(1))?location.hash.slice(1):$("modules").options[0].value);
if("serviceWorker" in navigator&&location.protocol!=="file:")navigator.serviceWorker.register("./sw.js").catch(()=>{});
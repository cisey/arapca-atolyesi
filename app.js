"use strict";
const $=id=>document.getElementById(id);
// Isolate Arabic runs inside LTR Turkish text. Spaces between Arabic words
// belong to the run; Latin punctuation (comma, semicolon, etc.) stays outside.
function mixed(node,text){
 node.replaceChildren();let end=0;
 for(const m of text.matchAll(/\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*(?:[ \t]+\p{Script=Arabic}[\p{Script=Arabic}\p{M}]*)*/gu)){
   if(m.index>end) node.append(document.createTextNode(text.slice(end,m.index)));
   const b=document.createElement("bdi");b.lang="ar";b.dir="rtl";b.textContent=m[0];node.append(b);end=m.index+m[0].length;
 }
 if(end<text.length)node.append(document.createTextNode(text.slice(end)));
}
const make=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)mixed(n,text);return n};
const ar=(tag,cls,text)=>{const n=make(tag,cls);n.lang="ar";n.dir="rtl";n.textContent=text;return n};
const groups=["Fâtiha","İhlâs","Kevser"];let group=groups[0],active=0,answers=new Map();
const root=document.documentElement,theme=$("theme");
function setTheme(dark){root.dataset.theme=dark?"dark":"light";theme.setAttribute("aria-pressed",String(dark));theme.textContent=dark?"☀ Açık tema":"☾ Koyu tema";try{localStorage.setItem("arapca-theme",root.dataset.theme)}catch{}}
let pref;try{pref=localStorage.getItem("arapca-theme")}catch{}setTheme(pref==="dark"||(!pref&&matchMedia("(prefers-color-scheme: dark)").matches));theme.onclick=()=>setTheme(root.dataset.theme!=="dark");
function key(l,i){return l.sura+":"+l.verse+":"+i}
function updateProgress(){let correct=0;for(const value of answers.values())if(value.correct)correct++;$("progress").textContent=answers.size+" / 43 yanıtlandı · "+correct+" doğru"}
function render(){
 const pdf=$("sura-pdf");if(pdf){const title=group==="Fâtiha"?"Fâtiha":"İhlâs Ve Kevser";pdf.href=group==="Fâtiha"?"pdf/fatiha.pdf":"pdf/ihlas-kevser.pdf";pdf.textContent=title+" PDF İndir ↓";pdf.setAttribute("aria-label",title+" PDF indir")}
 const nav=$("surahs");nav.replaceChildren();
 for(const name of groups){const ls=LESSONS.filter(l=>l.sura===name),b=make("button");b.type="button";b.setAttribute("aria-pressed",String(name===group));b.append(make("strong",null,name),make("small",null,ls.length+" ayet"));b.onclick=()=>{group=name;active=0;render();$("lesson").focus()};nav.append(b)}
 const list=LESSONS.filter(l=>l.sura===group),l=list[active],verses=$("verses");verses.replaceChildren();
 list.forEach((item,index)=>{const b=make("button");b.type="button";b.setAttribute("aria-pressed",String(active===index));b.setAttribute("aria-label",item.sura+" "+item.verse+". ayet");b.append(document.createTextNode(item.verse),make("span","verse-label",". ayet"));b.onclick=()=>{active=index;render();$("lesson").focus()};verses.append(b)});
 const panel=$("lesson");panel.replaceChildren();panel.tabIndex=-1;
 panel.append(make("p","eyebrow",l.sura+" · "+l.verse+". AYET"),make("h2",null,l.title),ar("p","ayah",l.ar),make("p","focus",l.focus),make("h3",null,"Kelime ve yapı"));
 const words=make("div","word-grid");
 for(const w of l.words){const box=make("article","word"),head=make("div","word-head");head.append(ar("strong",null,w.ar),make("span","badge",w.role));box.append(head,make("p",null,w.note));if(w.parts)box.append(ar("p","parts",w.parts));words.append(box)}panel.append(words);
 const quiz=make("section","quiz");quiz.append(make("h3",null,"Kendini dene"));l.questions.forEach((q,i)=>{const f=make("fieldset","question");f.append(make("legend",null,(i+1)+". "+q.prompt));const k=key(l,i),fb=make("p","feedback");fb.setAttribute("role","status");const btns=[];
 function paint(){const a=answers.get(k);btns.forEach((b,j)=>{b.classList.toggle("correct",!!a&&j===q.correct);b.classList.toggle("incorrect",!!a&&j===a.index&&j!==q.correct);b.setAttribute("aria-pressed",String(!!a&&j===a.index))});fb.dataset.result=a?(a.correct?"correct":"incorrect"):"";mixed(fb,a?(a.correct?"✓ Doğru Cevap. ":"✕ Yanlış Cevap. Doğru cevap: "+q.options[q.correct]+". ")+q.explanation:"")}
 q.options.forEach((option,j)=>{const b=make("button","option",option);b.type="button";b.onclick=()=>{answers.set(k,{index:j,correct:j===q.correct});paint();updateProgress()};btns.push(b);f.append(b)});f.append(fb);paint();quiz.append(f)});panel.append(quiz);
 const actions=make("div","lesson-actions"),prev=make("button",null,"← Önceki ayet"),next=make("button",null,"Sonraki ayet →");prev.disabled=active===0;next.disabled=active===list.length-1;prev.onclick=()=>{active--;render();panel.focus()};next.onclick=()=>{active++;render();panel.focus()};actions.append(prev,next);panel.append(actions);updateProgress()
}
render();
if ("serviceWorker" in navigator && location.protocol !== "file:") {
 navigator.serviceWorker.register("./sw.js").catch(()=>{});
}
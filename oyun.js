"use strict";
const el=id=>document.getElementById(id);
let active=SCENES[0],cards=[],selected=null,mission=null,audio=null,wrong=null;
function feedback(text,state=""){el("feedback").textContent=text;el("feedback").dataset.state=state}
function stopAudio(){if(audio){audio.pause();audio=null}}
function listen(card){if(!card)return;stopAudio();const data=window.KARE_KART_SESLERI?.[card.id];if(!data){feedback("Bu kelimenin sesi bulunamadı.");return}audio=new Audio("data:audio/mpeg;base64,"+data);audio.play().catch(()=>feedback("Ses başlatılamadı; yeniden dokun."))}
function renderScene(){
 const scene=el("scene");scene.className="game-scene "+active.id;scene.replaceChildren();
 for(const c of cards){const b=document.createElement("button");b.type="button";b.className="scene-object";b.dataset.id=c.id;b.textContent=c.visual;b.setAttribute("aria-label",c.tr);b.setAttribute("aria-pressed",String(!mission&&selected?.id===c.id));if(wrong===c.id)b.dataset.state="wrong";
 b.onclick=()=>{if(mission){stopAudio();const outcome=guess(mission,c.id);wrong=outcome==="wrong"?c.id:null;if(outcome==="wrong"){feedback("Henüz değil, bir daha dene.","wrong");renderScene()}else if(outcome==="complete"){finish()}else{feedback("Doğru! Sıradaki nesne.","correct");renderScene();renderTarget()}}
 else{selected=c;wrong=null;stopAudio();el("detail").hidden=false;el("word-ar").textContent=c.ar;el("word-tr").textContent=c.tr;feedback("");renderScene()}
 const replacement=[...scene.children].find(x=>x.dataset.id===c.id);if(replacement&&!el("scene").hidden)replacement.focus({preventScroll:true})};
 scene.append(b);
 }
}
function selectScene(scene){stopAudio();active=scene;cards=sceneCards(COURSE_DATA.vocab,scene);selected=null;mission=null;wrong=null;for(const s of SCENES)el(s.id).setAttribute("aria-pressed",String(s===active));el("instructions").hidden=false;el("mission-title").hidden=true;el("detail").hidden=true;el("summary").hidden=true;el("scene").hidden=false;el("leave").hidden=true;el("start").hidden=false;feedback("");renderScene()}
function renderTarget(){el("mission-progress").textContent=(mission.index+1)+" / "+cards.length;el("mission-ar").textContent=target(mission).ar}
function start(){stopAudio();mission=newMission(cards);selected=null;wrong=null;el("instructions").hidden=true;el("mission-title").hidden=false;el("detail").hidden=true;el("summary").hidden=true;el("scene").hidden=false;el("leave").hidden=false;el("start").hidden=true;feedback("Arapça kelimenin nesnesini seç.");renderTarget();renderScene()}
function finish(){stopAudio();el("mission-title").hidden=true;el("detail").hidden=true;el("scene").hidden=true;el("summary").hidden=false;el("score").textContent=cards.length+" / "+cards.length+" nesne bulundu · "+mission.attempts+" deneme";feedback("");const box=el("mistakes");box.replaceChildren();if(!mission.misses.size){box.textContent="Tüm nesneler ilk denemede bulundu.";return}const h=document.createElement("h3");h.textContent="Tekrar bak";box.append(h);const ul=document.createElement("ul");for(const c of cards.filter(c=>mission.misses.has(c.id))){const li=document.createElement("li"),ar=document.createElement("span");ar.lang="ar";ar.textContent=c.ar;li.append(ar,document.createTextNode(" — "+c.tr));ul.append(li)}box.append(ul)}
for(const s of SCENES)el(s.id).onclick=()=>selectScene(s);
el("word-sound").onclick=()=>listen(selected);el("mission-sound").onclick=()=>listen(mission&&target(mission));el("start").onclick=start;el("again").onclick=start;el("leave").onclick=()=>selectScene(active);selectScene(active);
if("serviceWorker" in navigator&&location.protocol!=="file:")navigator.serviceWorker.register("sw.js").catch(()=>{});
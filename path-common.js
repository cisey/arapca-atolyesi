"use strict";
(function(){
 // Never overwrite a shared snapshot. One immutable, uniquely keyed event per
 // answer or completed batch means concurrent tabs and stale documents cannot
 // erase unrelated progress; reconstruct a deterministic view of the journal.
 const v1="arapca-learning-path-v1",prefix="arapca-learning-path-v2:event:";
 const active=new Set(window.ArapcaActiveIds||[]);
 const state={version:2,batch:0,records:Object.create(null)};
 const seed={batch:0,records:Object.create(null)},events=new Map(),byId=new Map(),unsaved=new Map();
 let readOK=true,latestAt=0;
 const day=()=>{const d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
 function validDay(x){if(typeof x!=="string"||!/^\d{4}-\d{2}-\d{2}$/.test(x))return false;const d=new Date(x+"T00:00:00Z");return Number.isFinite(d.getTime())&&d.toISOString().slice(0,10)===x}
 function shift(date,n){const d=new Date(date+"T00:00:00Z");d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)}
 const calendarDay=(n=0)=>shift(day(),n);
 const validBatch=n=>Number.isInteger(n)&&n>=0&&n<=1000;
 const intervals=[0,1,3,7];
 const validRecord=r=>r&&validDay(r.last)&&validDay(r.due)&&Number.isInteger(r.streak)&&r.streak>=0&&r.streak<=3&&typeof r.ok==="boolean"&&(r.ok?r.streak>=1&&r.due===shift(r.last,intervals[r.streak]):r.streak===0&&r.due===r.last);
 function parse(raw){try{return JSON.parse(raw)}catch{return null}}
 function loadSeed(raw){const p=parse(raw);if(p?.version!==1||typeof p.records!=="object"||!p.records)return;seed.batch=validBatch(p.batch)?p.batch:0;for(const [id,r] of Object.entries(p.records)){if(active.has(id)&&validRecord(r))seed.records[id]={last:r.last,due:r.due,streak:r.streak,ok:r.ok}}state.batch=Math.max(state.batch,seed.batch)}
 function validEvent(e){return e&&e.v===2&&(e.kind==="batch"?validBatch(e.batch)&&e.batch>=1:e.kind==="answer"&&active.has(e.id)&&validDay(e.day)&&Number.isSafeInteger(e.at)&&e.at>=0&&typeof e.ok==="boolean")}
 function rebuildId(id){let prev=seed.records[id]||null;const sorted=(byId.get(id)||[]).slice().sort((a,b)=>a.e.day.localeCompare(b.e.day)||a.e.at-b.e.at||a.key.localeCompare(b.key));for(const {e} of sorted){if(prev&&e.day<prev.last)continue;let streak=0;if(e.ok)streak=prev?.last===e.day?(prev.ok?prev.streak:1):Math.min(3,(prev?.streak||0)+1);prev={last:e.day,due:shift(e.day,e.ok?intervals[streak]:0),streak,ok:e.ok}}if(prev)state.records[id]=prev;else delete state.records[id]}
 function accept(key,e){if(!key.startsWith(prefix)||events.has(key)||!validEvent(e))return false;events.set(key,e);if(e.kind==="answer")latestAt=Math.max(latestAt,e.at);if(e.kind==="batch"){state.batch=Math.max(state.batch,e.batch)}else{const entries=byId.get(e.id)||[];entries.push({key,e});byId.set(e.id,entries);rebuildId(e.id)}return true}
 function scan(){try{const snapshot=localStorage.getItem(v1),rows=[];for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k?.startsWith(prefix))rows.push([k,parse(localStorage.getItem(k))])}seed.batch=0;seed.records=Object.create(null);state.batch=0;state.records=Object.create(null);events.clear();byId.clear();loadSeed(snapshot);for(const [k,e] of rows)accept(k,e);for(const [k,e] of unsaved)accept(k,e);for(const id of Object.keys(seed.records))rebuildId(id);readOK=true}catch{readOK=false}}
 function status(){return readOK&&unsaved.size===0}
 const banner=document.createElement("aside");banner.id="path-storage-warning";banner.className="notice";banner.setAttribute("role","alert");banner.hidden=true;banner.textContent="İlerleme kalıcı olarak kaydedilemiyor. Bu oturumda çalışabilirsin; sayfayı kapatırsan kaydedilemeyen yanıtlar ve ders ilerlemesi kaybolabilir.";
 const container=document.querySelector("main");container?.prepend(banner);
 function changed(){banner.hidden=status();window.dispatchEvent(new Event("arapca-path-change"))}
 function flush(){for(const [key,e] of unsaved){try{localStorage.setItem(key,JSON.stringify(e));unsaved.delete(key)}catch{break}}}
 function makeKey(){const bytes=new Uint32Array(4);crypto.getRandomValues(bytes);return prefix+Date.now().toString(36)+"-"+[...bytes].map(x=>x.toString(36)).join("-")}
 function append(e){let key;try{key=makeKey()}catch{key=prefix+Date.now().toString(36)+"-"+Math.random().toString(36).slice(2)+"-"+Math.random().toString(36).slice(2)}if(!accept(key,e))return false;unsaved.set(key,e);flush();changed();return !unsaved.has(key)}
 function record(id,ok){if(!active.has(id)||typeof ok!=="boolean")return false;return append({v:2,kind:"answer",id,day:day(),at:Math.max(Date.now(),latestAt+1),ok})}
 function advanceBatch(batch){if(!validBatch(batch)||batch<1)return false;if(batch<=state.batch)return status();return append({v:2,kind:"batch",batch})}
 scan();
 window.ArapcaPath={state,day:calendarDay,record,advanceBatch,get persistent(){return status()},dueCount(){return Object.values(state.records).filter(r=>r.due<=day()).length}};
 changed();
 window.addEventListener("storage",e=>{if(e.key?.startsWith(prefix)&&e.newValue){if(accept(e.key,parse(e.newValue)))changed()}else if(e.key===v1||e.key===null||e.key?.startsWith(prefix)){scan();changed()}});
 window.addEventListener("pageshow",()=>{scan();flush();changed()});
 document.addEventListener("visibilitychange",()=>{if(!document.hidden){scan();flush();changed()}});
 const theme=document.getElementById("theme"),root=document.documentElement;
 if(theme&&!theme.onclick){function set(dark){root.dataset.theme=dark?"dark":"light";theme.setAttribute("aria-pressed",String(dark));theme.textContent=dark?"☀ Açık tema":"☾ Koyu tema";try{localStorage.setItem("arapca-theme",root.dataset.theme)}catch{}}
 let pref;try{pref=localStorage.getItem("arapca-theme")}catch{}set(pref==="dark"||(!pref&&matchMedia("(prefers-color-scheme: dark)").matches));theme.onclick=()=>set(root.dataset.theme!=="dark")}
 if("serviceWorker" in navigator&&location.protocol!=="file:")navigator.serviceWorker.register("./sw.js").catch(()=>{});
})();

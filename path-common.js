"use strict";
(function(){
 const key="arapca-learning-path-v1";
 const day=(delta=0)=>{const d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()+delta);return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
 const validDay=x=>typeof x==="string"&&/^\d{4}-\d{2}-\d{2}$/.test(x);
 const validId=x=>typeof x==="string"&&/^(vocab|verbs|edat|grammar):[a-zA-Z0-9-]+:[a-zA-Z0-9-]+$/.test(x);
 let state={version:1,batch:0,records:Object.create(null)};let persistent=true;
 try{const p=JSON.parse(localStorage.getItem(key)||"null");if(p?.version===1&&Number.isInteger(p.batch)&&p.batch>=0&&p.batch<=1000&&p.records&&typeof p.records==="object"){state.batch=p.batch;for(const [id,r] of Object.entries(p.records).slice(0,1600)){if(validId(id)&&r&&validDay(r.last)&&validDay(r.due)&&Number.isInteger(r.streak)&&r.streak>=0&&r.streak<=3&&typeof r.ok==="boolean")state.records[id]={last:r.last,due:r.due,streak:r.streak,ok:r.ok}}}}catch{persistent=false}
 function save(){try{localStorage.setItem(key,JSON.stringify(state));persistent=true}catch{persistent=false}}
 function record(id,ok){if(!validId(id))return;const prev=state.records[id],today=day();let streak=0;if(ok){streak=prev?.last===today?(prev.ok?prev.streak:1):Math.min(3,(prev?.streak||0)+1)}const interval=ok?[0,1,3,7][streak]:0;state.records[id]={last:today,due:day(interval),streak,ok:!!ok};save()}
 window.ArapcaPath={state,day,record,save,get persistent(){return persistent},dueCount(){return Object.values(state.records).filter(r=>r.due<=day()).length}};
 const theme=document.getElementById("theme"),root=document.documentElement;
 if(theme&&!theme.onclick){function set(dark){root.dataset.theme=dark?"dark":"light";theme.setAttribute("aria-pressed",String(dark));theme.textContent=dark?"☀ Açık tema":"☾ Koyu tema";try{localStorage.setItem("arapca-theme",root.dataset.theme)}catch{}}
 let pref;try{pref=localStorage.getItem("arapca-theme")}catch{}set(pref==="dark"||(!pref&&matchMedia("(prefers-color-scheme: dark)").matches));theme.onclick=()=>set(root.dataset.theme!=="dark")}
 if("serviceWorker" in navigator&&location.protocol!=="file:")navigator.serviceWorker.register("./sw.js").catch(()=>{});
})();
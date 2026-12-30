"use strict";
// One site-wide theme preference. Migrate the former square-card key only
// if the main site's preference is absent; never overwrite a chosen theme.
(function(){
 const root=document.documentElement,key="arapca-theme",legacy="ar-kare-full-theme";
 const valid=t=>t==="light"||t==="dark";
 const system=()=>matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";
 function stored(){try{const t=localStorage.getItem(key);if(valid(t))return t}catch{}return null}
 function save(t){try{localStorage.setItem(key,t)}catch{}}
 let initial=stored();
 if(!initial){try{const t=localStorage.getItem(legacy);if(valid(t))initial=t}catch{}}
 initial=initial||system();
 // The legacy course/app scripts also consult the canonical key during boot.
 save(initial);
 function apply(t){
  root.dataset.theme=t;
  const button=document.getElementById("theme");
  if(button){button.setAttribute("aria-pressed",String(t==="dark"));button.textContent=t==="dark"?"☀ Açık tema":"☾ Koyu tema"}
 }
 apply(initial);
 function refresh(){const choice=stored();if(choice)apply(choice);else apply(valid(root.dataset.theme)?root.dataset.theme:system())}
 document.addEventListener("DOMContentLoaded",()=>{
  refresh();
  const button=document.getElementById("theme");
  if(button)button.onclick=()=>{const t=root.dataset.theme==="dark"?"light":"dark";save(t);apply(t)};
 });
 // History restores may revive a page with its old DOM; another tab may
 // change the site preference while this one is already open.
 window.addEventListener("pageshow",refresh);
 window.addEventListener("storage",e=>{if(e.key===key||e.key===null)refresh()});
})();

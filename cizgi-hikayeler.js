"use strict";
(function(){
 const player=document.getElementById("comic-audio");
 let current=null;
 function clear(){
  if(current){current.setAttribute("aria-pressed","false");current.querySelector(".speaker").textContent="▶"}
  current=null;
 }
 function stop(){player.pause();try{player.currentTime=0}catch{}clear()}
 function fail(btn){if(current!==btn)return;stop();const e=btn.closest(".story-card").querySelector(".audio-error");e.hidden=false;e.textContent="Ses şu anda oynatılamadı. Yeniden dokun."}
 player.addEventListener("ended",clear);
 player.addEventListener("error",()=>{if(current)fail(current)});
 for(const button of document.querySelectorAll(".arabic-audio"))button.addEventListener("click",async()=>{
  if(current===button&&!player.paused){stop();return}
  stop();const err=button.closest(".story-card").querySelector(".audio-error");err.hidden=true;err.textContent="";
  current=button;button.setAttribute("aria-pressed","true");button.querySelector(".speaker").textContent="■";
  player.src=button.dataset.audio;
  try{await player.play()}catch(e){if(current===button)fail(button)}
 });
 const selector=document.getElementById("comic-selector");
 if(selector)selector.addEventListener("change",()=>{stop();location.href=selector.value});
 window.addEventListener("pagehide",stop);
 if("serviceWorker" in navigator&&location.protocol!=="file:")navigator.serviceWorker.register("sw.js").catch(()=>{});
})();

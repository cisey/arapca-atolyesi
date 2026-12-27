"use strict";
for(const menu of document.querySelectorAll(".pdf-menu")){
 const trigger=menu.querySelector("summary");
 document.addEventListener("keydown",e=>{
   if(e.key==="Escape" && menu.open){menu.open=false;trigger.focus();}
 });
 document.addEventListener("pointerdown",e=>{
   if(menu.open && !menu.contains(e.target))menu.open=false;
 });
 menu.addEventListener("click",e=>{
   if(e.target.closest("a")){menu.open=false;trigger.focus();}
 });
}

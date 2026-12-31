"use strict";
const SCENES=Object.freeze([
 {id:"outdoor",name:"Doğa",ids:["p14-215","p14-213","p14-214","p19-317"]},
 {id:"indoor",name:"Ev",ids:["p16-264","p15-244","p17-284","p15-228"]}
]);
function sceneCards(vocab,scene){
 const cards=scene.ids.map(id=>vocab.find(c=>c.id===id));
 if(cards.some(c=>!c||!c.ar||!c.tr||!c.visual)||new Set(cards.map(c=>c.visual)).size!==4||new Set(cards.map(c=>c.tr)).size!==4)throw Error("Sahne kartları eksik veya çakışıyor.");
 return cards;
}
function shuffled(items,rng=Math.random){const a=[...items];for(let i=a.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function newMission(cards,rng=Math.random){return {targets:shuffled(cards,rng),index:0,attempts:0,misses:new Set(),done:false}}
function target(m){return m.targets[m.index]||null}
function guess(m,id){
 if(m.done||!m.targets.some(c=>c.id===id))return "ignored";
 m.attempts++;
 if(target(m).id!==id){m.misses.add(target(m).id);return "wrong"}
 m.index++;m.done=m.index===m.targets.length;return m.done?"complete":"correct";
}
if(typeof module!=="undefined")module.exports={SCENES,sceneCards,shuffled,newMission,target,guess};
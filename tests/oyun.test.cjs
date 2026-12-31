"use strict";
const test=require("node:test"),assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const root=path.join(__dirname,".."),d=fs.readFileSync(path.join(root,"course-data.js"),"utf8"),data=JSON.parse(d.slice(d.indexOf("{"),d.lastIndexOf("}")+1));
const a=fs.readFileSync(path.join(root,"kare-kartlar-ses.js"),"utf8"),audio=JSON.parse(a.slice(a.indexOf("{"),a.lastIndexOf("}")+1));
const M=require("../oyun-model.js");
test("8 unique existing source cards, distinct scene visuals, and existing sound for each",()=>{
 const all=M.SCENES.flatMap(s=>M.sceneCards(data.vocab,s));
 assert.equal(all.length,8);assert.equal(new Set(all.map(c=>c.id)).size,8);
 for(const c of all){assert.equal(c.tr,c.sourceGloss);assert.equal(c.ar,c.sourceAr);assert.ok(audio[c.id]?.length>1000)}
});
test("invalid guesses ignored; mission records miss separately; 300 deterministic complete runs per scene",()=>{
 for(const s of M.SCENES){const cards=M.sceneCards(data.vocab,s);
 for(let seed=1;seed<=300;seed++){let state=seed;const rng=()=>((state=(state*1664525+1013904223)>>>0)/4294967296);
 const m=M.newMission(cards,rng);assert.equal(new Set(m.targets.map(c=>c.id)).size,4);assert.equal(M.guess(m,"unknown"),"ignored");
 const first=M.target(m);assert.equal(M.guess(m,cards.find(c=>c.id!==first.id).id),"wrong");assert.equal(m.index,0);
 for(let k=0;k<4;k++){assert.equal(M.guess(m,M.target(m).id),k===3?"complete":"correct")}
 assert.equal(m.attempts,5);assert.equal(m.misses.size,1);assert.equal(M.guess(m,first.id),"ignored");assert.ok(m.done);
 }}
});
test("offline shell includes pilot files, no network/service dependencies introduced",()=>{
 const sw=fs.readFileSync(path.join(root,"sw.js"),"utf8");
 for(const file of ["oyun.html","oyun.js","oyun.css","oyun-model.js","course-data.js","kare-kartlar-ses.js"])assert.ok(sw.includes("./"+file),file);
 for(const file of ["oyun.html","oyun.js","oyun.css","oyun-model.js"])assert.doesNotMatch(fs.readFileSync(path.join(root,file),"utf8"),/https?:\/\/|\bfetch\(|\bXMLHttpRequest\b/);
});
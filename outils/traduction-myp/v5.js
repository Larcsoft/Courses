const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900}});
const pages=['en/myp1/graphic-design/index.html','en/myp1/graphic-design/conceptual-activity.html','en/myp2/websites/index.html','en/myp2/websites/conceptual-activity.html','en/myp4/database-game/index.html','en/myp4/database-game/conceptual-activity.html','en/myp2/websites/course.html'];
for(const u of pages){const errs=[];p.removeAllListeners('pageerror');p.on('pageerror',e=>errs.push(e.message));
const bad=[];p.removeAllListeners('response');p.on('response',r=>{if(r.status()>=400)bad.push(r.url())});
await p.goto('http://localhost:8765/'+u);await p.waitForTimeout(500);
const t=await p.evaluate(()=>document.body.innerText);
const fr=(t.match(/\b(le|la|les|des|une|pour|avec|dans|Présentation|Activité|Cours|Projet)\b[^\n]{0,30}/g)||[]).slice(0,4);
const menu=await p.evaluate(()=>[...document.querySelectorAll('nav.unite a')].map(a=>a.innerText).join('|'));
console.log(u,'| menu:',menu,'| err:',errs,'| 404:',bad,'| FR?',fr);
await p.screenshot({path:'/mnt/project-files/myp2-interactions/apercus/'+u.replace(/\//g,'_')+'.png',fullPage:false});}
await b.close();})();

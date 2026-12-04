const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
const fs=require('fs');const dir='/home/user/courses/en/myp2/websites/';
for(const f of fs.readdirSync(dir).filter(x=>x.endsWith('.html')&&x!=='index.html')){
 await p.goto('http://localhost:8765/en/myp2/websites/'+f+'?complet');await p.waitForTimeout(1500);
 await p.screenshot({path:'/mnt/project-files/myp2-interactions/apercus/'+f.replace('.html','.png'),fullPage:true});
 const fr=await p.evaluate(()=>{const t=document.body.innerText;return (t.match(/\b(le|la|les|des|une|est|pour|avec|Chargement|Copier|Ma page)\b [A-Za-zéè]+/g)||[]).slice(0,6)});
 console.log(f, fr.length?fr:'ok');}
console.log('errors',errs.slice(0,10));await b.close();})();

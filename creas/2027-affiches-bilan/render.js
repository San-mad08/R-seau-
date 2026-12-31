const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const f of ['affiche-a','affiche-b','affiche-bonne-annee']){const p=await b.newPage({viewport:{width:1080,height:1080}});await p.goto('file://'+__dirname+'/src/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
console.log(f,await p.evaluate(()=>[...document.querySelectorAll('ul,.ph,.cta,.chips,.mer,.title')].map(e=>e.className+e.tagName+' '+Math.round(e.getBoundingClientRect().top)+'-'+Math.round(e.getBoundingClientRect().bottom)).join(' | ')));
await p.screenshot({path:__dirname+'/'+(f=='affiche-bonne-annee'?'bonne-annee-2027-bilan-1x1.png':'bilan-'+f.slice(-1)+'-1x1.png')});}await b.close()})();

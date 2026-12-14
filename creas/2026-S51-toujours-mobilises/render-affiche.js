const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1527},deviceScaleFactor:2480/1080});await p.goto('file://'+__dirname+'/src/affiche.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(await p.evaluate(()=>document.querySelector('.txt').getBoundingClientRect().bottom));
await p.screenshot({path:__dirname+'/affiche-A4.png'});await p.pdf({path:__dirname+'/affiche-A4.pdf',width:'210mm',height:'297mm',printBackground:true,pageRanges:'1'});await b.close();})();

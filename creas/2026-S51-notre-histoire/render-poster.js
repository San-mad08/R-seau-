const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [f,h,out,sc] of [['poster',1350,'affiche-post.png',1],['poster-story',1920,'affiche-story.png',1],['poster-carre',1080,'affiche-carre.png',1],['poster-a4',1527,'affiche-imprimable-A4.png',2480/1080]]){
const p=await b.newPage({viewport:{width:1080,height:h},deviceScaleFactor:sc});await p.goto('file://'+__dirname+'/src/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:__dirname+'/'+out});if(f==='poster-a4')await p.pdf({path:__dirname+'/affiche-imprimable-A4.pdf',width:'210mm',height:'297mm',printBackground:true,pageRanges:'1'});}
await b.close();})();

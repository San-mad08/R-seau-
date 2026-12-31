const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [f,h,o] of [['poster',1350,'bonne-annee-post.png'],['poster-story',1920,'bonne-annee-story.png'],['poster-carre',1080,'bonne-annee-carre.png']]){
const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto('file://'+__dirname+'/src/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(f,await p.evaluate(()=>['.title','.thumbs','.tag','.wk','.foot'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+' '+Math.round(r.top)+'-'+Math.round(r.bottom)+'/'+Math.round(r.right)}).join(' | ')));
await p.screenshot({path:__dirname+'/'+o});}
await b.close();})();

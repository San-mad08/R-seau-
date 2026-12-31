const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [f,h] of [['post',1350],['story',1920],['carre',1080]]){
const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto('file://'+__dirname+'/src/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(f,await p.evaluate(()=>['.title','.vals','.tag','.wk','.foot'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+' '+Math.round(r.top)+'-'+Math.round(r.bottom)}).join(' | ')));
await p.screenshot({path:__dirname+'/voeux-'+f+'.png'});}
await b.close();})();

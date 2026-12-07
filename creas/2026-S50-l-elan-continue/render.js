const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [f,w,h] of [['post',1080,1350],['story',1080,1920]]){const fs=require('fs');if(!fs.existsSync(__dirname+'/src/'+f+'.html'))continue;
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});await p.goto('file://'+__dirname+'/src/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:__dirname+'/'+f+'.png'});const o=await p.evaluate(()=>{const t=document.querySelector('.verbs').getBoundingClientRect();return t.bottom});console.log(f,'txt bottom',o);}
await b.close();})();

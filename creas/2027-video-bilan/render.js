const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1080}});await p.goto('file://'+__dirname+'/src/video.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const T=await p.evaluate(()=>TOTAL),fps=30,dir=__dirname+'/frames';fs.mkdirSync(dir,{recursive:true});
const only=process.argv[2];const list=only?only.split(',').map(Number):[...Array(Math.round(T*fps)).keys()].map(i=>i/fps);
let n=0;for(const t of list){await p.evaluate(t=>seek(t),t);await p.screenshot({path:only?`${dir}/prev_${t}.jpg`:`${dir}/f${String(n).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});n++}
await b.close();console.log('frames',n)})();

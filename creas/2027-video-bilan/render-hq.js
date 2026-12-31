const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/src/video.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const T=await p.evaluate(()=>TOTAL),fps=30,n=Math.round(T*fps);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-c:v','mjpeg','-i','-','-i','music.wav',
'-vf','scale=1080:1080:flags=lanczos','-c:v','libx264','-profile:v','high','-preset','slow','-crf','15','-pix_fmt','yuv420p','-r',''+fps,
'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','video-bonne-annee-2027-1x1-HD-musique.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>seek(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:97});
if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',n)})();

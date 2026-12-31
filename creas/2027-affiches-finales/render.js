const {chromium}=require('playwright');const C=__dirname+'/..';(async()=>{const b=await chromium.launch();
for(const [f,h,o] of [['2027-affiches-bilan/src/affiche-bonne-annee.html',1080,'1-engagement-bonne-annee-2027-1x1.png'],['2027-voeux-jeunesse/src/post.html',1350,'2-voeux-jeunes-2027.png'],['2026-S53-bonne-annee-2027-v1/src/poster.html',1350,'3-bonne-annee-2027-marche.png'],['2026-S53-bonne-annee-2027/src/poster.html',1350,'4-bonne-annee-2027-trophee.png']]){
const p=await b.newPage({viewport:{width:1080,height:h},deviceScaleFactor:2});await p.goto('file://'+C+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.screenshot({path:__dirname+'/'+o});}await b.close()})();

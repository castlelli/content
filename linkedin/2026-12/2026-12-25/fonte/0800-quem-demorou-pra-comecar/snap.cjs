const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file:///home/user/anim/reel.html');await p.evaluate(()=>document.fonts.ready);
const mode=process.argv[2];
if(mode==='still'){for(const t of [2.5,10]){await p.evaluate(t=>setT(t),t);await p.screenshot({path:`/home/user/anim/still_${t}.png`});}}
else{const fps=30,dur=10.5;require('fs').mkdirSync('/home/user/anim/fr',{recursive:true});
for(let i=0;i<fps*dur;i++){await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:`/home/user/anim/fr/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}}
await b.close();})();

// shared harness: instrument an app html (instr2 + layout hook), open it headless, build towns
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const instr2=require('/home/user/proposals/lmground/work/tools/instr2.js');
function instr(src,dst){instr2(src,dst);let h=fs.readFileSync(dst,'utf8');const a="window.__mk=(n,b,O={})=>{";if(h.split(a).length!==2)throw new Error('anchor');
 const r2="if(!reduce.matches)(R3.still?";if(h.split(r2).length===2)h=h.replace(r2,"if(!reduce.matches&&!window.__simHold)(R3.still?");h=h.replace(a,"window.__layOnly=(n,b,lm)=>{const t=makeTown('one',n,b);if(lm)t.A={...t.A,lm:[...LM,...LMX].find(l=>l.k===lm)};t.lay=layout(t);return t};"+a);{const a3='R3.tunAt=tunAt;';if(h.split(a3).length===2)h=h.replace(a3,a3+'window.__R3=R3;window.__TUN=TUN;window.__topY=topY;')}fs.writeFileSync(dst,h)}
async function launch(){return chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']})}
async function open(b,html,vp={width:900,height:620}){const p=await b.newPage({viewport:vp,deviceScaleFactor:1});p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(m.type()==='error')p.errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+html);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:120000});return p}
module.exports={instr,launch,open,SP,T3};

// shared harness: instrument an app html (instr2 + handles), open it headless with local three.js, build towns
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
function instr(src,dst){require(SP+'lg33/q/tools/instr2.js')(path.resolve(src),dst);let h=fs.readFileSync(dst,'utf8');
 const r2="if(!reduce.matches)(R3.still?";if(h.split(r2).length===2)h=h.replace(r2,"if(!reduce.matches&&!window.__simHold)(R3.still?");
 const a="  R3.spin=v=>{controls.autoRotate=v};";if(h.split(a).length!==2)throw new Error('anchor spin');h=h.replace(a,a+"window.__R3=R3;");fs.writeFileSync(dst,h)}
async function launch(){return chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']})}
async function open(b,src,vp={width:900,height:620}){const inst=path.join(SP,'tr','_inst_'+path.basename(src));instr(src,inst);
 const p=await b.newPage({viewport:vp,deviceScaleFactor:1});p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(m.type()==='error')p.errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+inst);await p.waitForFunction(()=>window.__mk&&window.__THREE&&window.__R3,null,{timeout:180000});fs.unlinkSync(inst);return p}
async function town(p,n,bd,o={}){await p.evaluate(([n,bd,o])=>{window.__lms=[];window.__mk(n,bd,Object.assign({lm:'station'},o))},[n,bd,o]);
 await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:180000})}
module.exports={launch,open,town,SP};

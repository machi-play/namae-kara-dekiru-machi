// node probe.js page_i.html name birth time : list the street lamp model parts and each lamp's glow vs the model's lens
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,N,B,TM]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:640,height:480}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+require('path').resolve(SRC));await p.waitForFunction(()=>window.__mk&&window.__draw,null,{timeout:120000});
const info=await p.evaluate(([n,b,t])=>{window.__LAMPS=[];window.__GL=[];return window.__mk(n,b,{time:t})},[N,B,TM]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000});
const r=await p.evaluate(()=>{const T=window.__THREE,M=window.__LMOD,out={parts:[],lamps:[]};if(!M)return out;
 M.parts.forEach(pt=>{pt.g.computeBoundingBox();const bb=pt.g.boundingBox.clone().applyMatrix4(pt.mx);out.parts.push({col:pt.m.color.getHexString(),em:pt.m.emissive?pt.m.emissive.getHexString():'',min:bb.min.toArray().map(v=>+v.toFixed(3)),max:bb.max.toArray().map(v=>+v.toFixed(3))})});
 out.size=M.size.toArray().map(v=>+v.toFixed(3));
 const gl=window.__GL.filter(s=>Math.abs(s.scale.x-.7)<1e-3);
 window.__LAMPS.forEach(([x,y,z,ry,s])=>{const m=new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),ry),new T.Vector3(s,s,s));
   // the head: the lowest-most-outward part (the part farthest from the post axis)
   let best=null;M.parts.forEach(pt=>{const bb=pt.g.boundingBox.clone().applyMatrix4(pt.mx);const c=bb.getCenter(new T.Vector3());const rr=Math.hypot(c.x,c.z);if(!best||rr>best.rr+1e-4||(Math.abs(rr-best.rr)<1e-4&&c.y<best.c.y))best={rr,c,bb}});
   const lens=new T.Vector3(best.c.x,best.bb.min.y,best.c.z).applyMatrix4(m);
   let g=null,dd=1e9;gl.forEach(s=>{const d=s.position.distanceTo(lens);if(d<dd){dd=d;g=s}});
   out.lamps.push({post:[x,y,z].map(v=>+v.toFixed(3)),s:+s.toFixed(3),head:lens.toArray().map(v=>+v.toFixed(3)),glow:g&&g.position.toArray().map(v=>+v.toFixed(3)),off:g&&g.position.clone().sub(lens).toArray().map(v=>+v.toFixed(3)),d:+dd.toFixed(3)})});
 return out});
console.log(JSON.stringify(info));console.log(JSON.stringify(r.parts));console.log('size',r.size);r.lamps.slice(0,6).forEach(l=>console.log(JSON.stringify(l)));console.log('lamps',r.lamps.length,'errs',errs.length,errs.slice(0,2));await b.close()})();

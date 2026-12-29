// usage: node sh.js MODE outdir src::hash::tag ...   MODE=find|shot ; lists/close-ups of canvas-lettered meshes
const {chromium}=require('playwright');const fs=require('fs');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [mode,out,...H0]=process.argv.slice(2);
const prep=(src,tmp)=>{let h=fs.readFileSync(src,'utf8');
const rep=(o,n)=>{if(h.split(o).length!==2)throw 'anchor '+o;h=h.replace(o,n)};
rep("const controls=new OrbitControls(camera,cvs);","const controls=new OrbitControls(camera,cvs);window.__cam=camera;window.__ctl=controls;");
rep("world=new THREE.Group()","world=window.__wd=new THREE.Group()");
rep("/* near and far planes follow the eye's distance","if(window.__CP){camera.position.copy(window.__CP);controls.target.copy(window.__CT);camera.lookAt(window.__CT)}/* near and far planes follow the eye's distance");
fs.writeFileSync(tmp,h)};
const WANT=(process.env.WANT||'花公園').split(',');
const H=H0.map((x,i)=>{const [src,hs,tag]=x.split('::');const tmp=`/tmp/claude-0/s/053378638906/scratchpad/jaf/_s${i}.html`;prep(src,tmp);return {tmp,hs,tag}});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:700},deviceScaleFactor:mode==='shot'?2:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{const f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...a){const c=this.canvas;c.__txt=(c.__txt||'')+t+'|';c.__font=this.font;return f.call(this,t,...a)}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
for(const {tmp,hs,tag} of H){await p.goto('about:blank');await p.goto('file://'+tmp+'#'+encodeURIComponent(hs));
 for(let k=0;k<60;k++){await p.waitForTimeout(1000);const ok=await p.evaluate(()=>!!(window.__wd&&window.__wd.children.length>5));if(ok)break}
 await p.waitForTimeout(mode==='shot'?20000:8000);
 const L=await p.evaluate(()=>{const W=window.__wd;W.updateMatrixWorld(true);const r=[];window.__M=[];
  W.traverse(m=>{if(!m.isMesh)return;(Array.isArray(m.material)?m.material:[m.material]).forEach(mt=>{const c=mt&&mt.map&&mt.map.image;if(c&&c.__txt){window.__M.push(m);r.push([window.__M.length-1,c.__txt.slice(0,40),c.__font,c.width,c.height,m.geometry.type])}})});return r});
 if(mode!=='shot'){console.log(tag,hs,JSON.stringify(L));continue}
 await p.addStyleTag({content:'body *{visibility:hidden!important} #stage canvas{visibility:visible!important}'}).catch(()=>{});
 for(const w of WANT){const [txt,d0,sg]=w.split(':');const e=L.find(q=>q[1].includes(txt));if(!e){console.log('no',txt);continue}
  const info=await p.evaluate(([i,d0,sg])=>{const V=window.__cam.position.constructor;const m=window.__M[i];const W=window.__wd;const sc=W.getWorldScale(new V()).x;
   m.geometry.computeBoundingBox();const bb=m.geometry.boundingBox,s=bb.getSize(new V());const a=bb.getCenter(new V()).applyMatrix4(m.matrixWorld);
   const ax=s.x<s.y&&s.x<s.z?new V(1,0,0):s.y<s.z?new V(0,1,0):new V(0,0,1);const n=ax.transformDirection(m.matrixWorld).multiplyScalar(sg);
   const size=Math.max(s.x,s.y,s.z)*new V().setFromMatrixScale(m.matrixWorld).x;
   window.__CT=a.clone();window.__CP=a.clone().addScaledVector(n,size*d0);window.__CP.y+=size*.08;window.__ctl.autoRotate=false;return {size,a:[a.x,a.y,a.z]}},[e[0],+(d0||1.6),+(sg||1)]);
  await p.waitForTimeout(2500);const cv=await p.$('#stage canvas');await cv.screenshot({path:`${out}/${tag}_${txt}.png`});console.log(tag,txt,JSON.stringify(info))}
}
console.log('errs',errs.slice(0,3));await b.close()})();

// node shot.js OUTDIR TAG app.html 'name|date' ... : per town, the fireworks boats' clearances (JSON) + a top view and a side view (dsf 2)
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const SNIP=fs.readFileSync('/tmp/claude-0/s/053378638906/scratchpad/autogo.html','utf8');
const [OUT,TAG,src,...towns]=process.argv.slice(2);const SHOT=!process.env.NOSHOT;
let h=fs.readFileSync(src,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("const L=T.lay;N=L.N;","const L=T.lay;N=L.N;window.__T=T;");
rep("world=new THREE.Group()","world=window.__wd=new THREE.Group()");
rep("const controls=new OrbitControls(camera,cvs);","const controls=new OrbitControls(camera,cvs);window.__cam=camera;window.__ctl=controls;window.__scn=scene;");
h=h.replace('</body>',SNIP+'</body>');
const tmp=src.replace(/\.html$/,'_s.html');fs.writeFileSync(tmp,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const res={};
for(const tw of towns){const p=await b.newPage({viewport:{width:1200,height:500},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
await p.goto('file://'+tmp+'#'+encodeURIComponent(tw));
await p.waitForFunction(()=>{const W=window.__scn;if(!W)return false;let n=0;W.traverse(o=>{if(o.userData&&o.userData.yakata)n++});return n>0},null,{timeout:150000}).catch(()=>{});
await p.waitForTimeout(12000);await p.addStyleTag({content:'body *{visibility:hidden!important}#stage,#stage canvas{visibility:visible!important}'});
const r=await p.evaluate(()=>{const T=window.__T,L=T.lay,N=L.N,C=L.C,out=[];let W=window.__wd;{let f=null;window.__scn.traverse(o=>{if(!f&&o.userData&&(o.userData.barge||o.userData.yakata))f=o});if(f)W=f.parent;window.__W=W}
 const fpB={x0:-.34,x1:.34,hw:.16};
 const S=window.__scn,par=[];S.traverse(o=>{if(o.userData&&(o.userData.barge||o.userData.yakata))par.push(o)});par.forEach(o=>{let fp=null,k='';if(o.userData.barge){fp=fpB;k='barge'}else if(o.userData.yakata){const s=o.scale.x>.9?1:.7;fp={x0:-.52*s,x1:.52*s,hw:.19*s};k='yakata'+(s<1?'S':'L')}
  if(fp){const wp=o.getWorldPosition(new o.position.constructor());W.worldToLocal(wp);out.push({k,x:wp.x,z:wp.z,r:o.rotation.y,fp,par:o.parent===W?'W':o.parent&&o.parent.type})}});
 const isWt=c=>c&&(c.t==='sea'||c.t==='river'||c.t==='bridge');
 const pts=b=>{const P=[],ca=Math.cos(b.r),sa=Math.sin(b.r);for(let a=0;a<=20;a++)for(let c=0;c<=8;c++){const u=b.fp.x0+(b.fp.x1-b.fp.x0)*a/20,v=-b.fp.hw+2*b.fp.hw*c/8;P.push([b.x+u*ca+v*sa,b.z-u*sa+v*ca])}return P};
 const land=[];for(let i=0;i<N;i++)for(let j=0;j<N;j++){const c=C[i][j];if(!isWt(c))land.push([i-N/2,j-N/2,c.t])}
 out.forEach(b=>{const P=pts(b);let dl=99,lt='',de=99;P.forEach(([x,z])=>{land.forEach(([x0,z0,t])=>{const dx=Math.max(x0-x,0,x-x0-1),dz=Math.max(z0-z,0,z-z0-1),d=Math.hypot(dx,dz);if(d<dl){dl=d;lt=t}});de=Math.min(de,N/2-Math.abs(x),N/2-Math.abs(z))});b.land=+dl.toFixed(3);b.lt=lt;b.edge=+de.toFixed(3);b.P=P;
  const ci=Math.floor(b.x+N/2),cj=Math.floor(b.z+N/2);b.cell=(C[ci]&&C[ci][cj]||{}).t});
 out.forEach((b,i)=>{let dm=99;out.forEach((o,j)=>{if(i!==j)b.P.forEach(([x,z])=>o.P.forEach(([u,w])=>{dm=Math.min(dm,Math.hypot(x-u,z-w))}))});b.boat=+dm.toFixed(3)});
 out.forEach(b=>{delete b.P;b.x=+b.x.toFixed(3);b.z=+b.z.toFixed(3);b.r=+b.r.toFixed(3);delete b.fp});
 const sea=L.all.filter(c=>c.t==='sea');let bb=null;if(sea.length){bb=[Math.min(...sea.map(c=>c.i))-N/2,Math.max(...sea.map(c=>c.i))+1-N/2,Math.min(...sea.map(c=>c.j))-N/2,Math.max(...sea.map(c=>c.j))+1-N/2]}
 return {N,ter:T.ter,time:T.time,season:T.season,cv:[...(T.cv||[])],sea:sea.length,bb,out}});
res[tw]={...r,errs:errs.length};console.log(TAG,tw,JSON.stringify(r),'errs',errs.length,errs.slice(0,2));
if(SHOT&&r.bb){const safe=tw.split('|')[0];
 for(const [v,set] of [['top',(bb,N)=>{const cx=(bb[0]+bb[1])/2,cz=(bb[2]+bb[3])/2,wz=bb[3]-bb[2];const d=wz*.84,ph=28*Math.PI/180;return {t:[cx-.3,.2,cz],c:[cx-.3+d*Math.sin(ph),.2+d*Math.cos(ph),cz]}}],
   ['side',(bb,N)=>{const cx=(bb[0]+bb[1])/2,cz=(bb[2]+bb[3])/2,wz=bb[3]-bb[2];return {t:[bb[0]-.3,.35,cz],c:[bb[1]+4.5,1.0,cz]}}]]){
  const q=set(r.bb,r.N);
  await p.evaluate(q=>{const cam=window.__cam,ctl=window.__ctl;ctl.enableDamping=false;ctl.autoRotate=false;window.__q=q;
    if(!window.__loop){window.__loop=1;const V=cam.position.constructor,f=()=>{const q=window.__q,W=window.__W||window.__wd;W.updateMatrixWorld(true);ctl.minPolarAngle=0;ctl.maxPolarAngle=Math.PI/2;ctl.minDistance=.01;ctl.maxDistance=1e4;
      const t=W.localToWorld(new V(...q.t)),c=W.localToWorld(new V(...q.c));ctl.target.copy(t);cam.position.copy(c);ctl.update();cam.position.copy(c);cam.lookAt(t);requestAnimationFrame(f)};f()}},q);
  await p.waitForTimeout(6000);
  const el=await p.$('#stage canvas');await el.screenshot({path:`${OUT}/${TAG}_${safe}_${v}.png`})}}
await p.close()}
fs.writeFileSync(`${OUT}/${TAG}.json`,JSON.stringify(res));await b.close();fs.unlinkSync(tmp)})();

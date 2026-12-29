// node gate.js app.html N seed : instrument (instr2 + draw/pose hooks), build N towns (random names/months, all four times of day, snow towns included),
// draw each through the app's own frame code at 6 camera poses, count page errors and check the sun/moon/star sprites (finite, inside the far plane, never drawn when hidden)
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,NN,SEED]=process.argv.slice(2);const INST=SRC.replace(/\.html$/,'_gate.html');
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__draw=t=>draw(t);window.__R3g=R3;window.__sky=()=>({sunSpr,estar,moon,N,fitD});window.__pose=(az,pol,z)=>{zoomTo=null;rotLeft=0;fit(true);const o=camera.position.clone().sub(controls.target).applyAxisAngle(up,THREE.MathUtils.degToRad(az||0));if(pol){const sp=new THREE.Spherical().setFromVector3(o);sp.phi=THREE.MathUtils.degToRad(pol);o.setFromSpherical(sp)}if(z)o.setLength(o.length()*Math.pow(controls.minDistance/o.length(),z));camera.position.copy(controls.target).add(o);controls.update()};");
fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p,errs=[],tot=0,fail=0,bad=[],stat={},maxSpr=0;
 const fresh=async()=>{if(p)await p.close();p=await b.newPage({viewport:{width:640,height:480}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST);await p.waitForFunction(()=>window.__mk&&window.__draw,null,{timeout:120000})};
 const K='一壱三朔斗彗月星陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直美奈子太郎滝湖鯨凪珠井雪冬虹七雨山川海花';let s=+SEED||7;const R=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};
 const TIMES=['夕方','夜','朝','昼'];
 for(let t=0;t<+NN;t++){if(t%5===0)await fresh();const two=R()<.25,n=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],m=1+Math.floor(R()*12),bd=`2000-${String(m).padStart(2,'0')}-01`,n2=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],time=TIMES[t%4];const e0=errs.length;
  try{const info=await p.evaluate(([n,bd,two,n2,time])=>{const o=two?{mode:'two',n2,b2:'2000-07-01'}:{};o.time=time;if(time==='夜')o.fx=['nocloud'];return window.__mk(n,bd,o)},[n,bd,two,n2,time]);
   await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:600000});
   const r=await p.evaluate(()=>{const out=[];const C=window.__cam;for(const [az,pol,z] of [[0,0,0],[90,0,0],[110,80,0],[110,80,1],[200,80,.5],[290,30,1]]){window.__pose(az,pol,z);window.__draw(performance.now());const S=window.__sky();
      for(const k of ['sunSpr','estar','moon']){const o=S[k];if(!o)continue;const P=o.position,d=P.distanceTo(C.position);out.push([k,az,pol,z,isFinite(P.x+P.y+P.z+o.scale.x)?1:0,d<C.far?1:0,+o.material.opacity.toFixed(2),o.material.depthTest?1:0])}}out.push(['nSpr',window.__scene.children.filter(o=>o.isSprite).length]);return out});
   tot++;const key=info.time+(info.season==='冬'?'冬':'');stat[key]=(stat[key]||0)+1;
   for(const q of r){if(q[0]==='nSpr'){maxSpr=Math.max(maxSpr,q[1]);continue}if(!q[4]||(!q[5]&&q[6]>0))bad.push([n,info.time,...q])}
   if(errs.length>e0)console.log('ERR',t,n,bd,info.time,errs.slice(e0).join('|').slice(0,300))}
  catch(e){fail++;console.log('FAIL',t,n,e.message.slice(0,300));await fresh()}}
 console.log(JSON.stringify({src:SRC,maxSceneSprites:maxSpr,towns:tot,fail,errors:errs.length,bad:bad.length,stat}),bad.slice(0,5).map(x=>x.join(',')).join(' | '),errs.slice(0,3).join(' | '));await b.close()})();

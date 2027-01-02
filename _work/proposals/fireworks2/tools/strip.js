// rise_Gn.png frames: one shell (shell 0) alone from launch to fade, seen from beside the barge
const L=require('./lib2.js');const fs=require('fs');
const [F,Gs,town,season]=[+(process.argv[2]||6),(process.argv[3]||'0,1,2,3,4').split(',').map(Number),({r:'炎川',s:'炎海'})[process.argv[4]||'r'],({su:'夏',wi:'冬'})[process.argv[5]||'su']];
(async()=>{const b=await L.launch();const p=await L.open(b,`F${F}G${Gs[0]}`,{width:1000,height:760});const meta={};
for(const G of Gs){await L.set(p,{F,G,town,season,cam:'side'});await p.evaluate(()=>{window.__fwSolo=0});
 const T=await p.evaluate(()=>window.__fw2.T),r=T.r,B=T.r+T.p,lb=T.lb;
 const ts=G?[.08*r,.35*r,.65*r,.92*r,r+T.p*.5,B+.04,B+.35,B+1.0,B+lb*.55,B+lb*.85]:[.08*r,.35*r,.65*r,.92*r,B+.04,B+.15,B+.35,B+1.0,B+lb*.55,B+lb*.85];meta[G]={T,ts,frames:[]};
 for(let i=0;i<ts.length;i++){await L.at(p,0,ts[i]);await p.waitForTimeout(250);const f=L.SP+`fw2/strip_G${G}_${i}.png`;await L.shot(p,f);
  const box=await p.evaluate(()=>{const {THREE,world,camera,renderer}=window.__R3.dbg(),s=window.__fw2.sh[0],cv=renderer.domElement,pr=v=>{const w=world.localToWorld(new THREE.Vector3(...v)).project(camera);return [(w.x+1)/2*cv.clientWidth,(1-w.y)/2*cv.clientHeight]};
   return {l:pr(s.l),top:pr([s.c[0],s.c[1]+s.R*1.05,s.c[2]]),bot:pr([s.c[0],s.c[1]-s.R*1.9,s.c[2]]),side:pr([s.c[0]+s.R*1.1,s.c[1],s.c[2]]),c:pr(s.c),W:cv.clientWidth,H:cv.clientHeight}});
  meta[G].frames.push({f,box,t:ts[i]})}
 console.log('G',G,p.errs.slice(0,2))}
const mf=L.SP+`fw2/strip_meta_F${F}.json`;let old={};try{old=JSON.parse(fs.readFileSync(mf,'utf8'))}catch(e){}fs.writeFileSync(mf,JSON.stringify(Object.assign(old,meta)));await b.close()})();

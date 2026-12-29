  {
  /* ===== 演出テスト：落とすアニメーションの比較（このコピーだけ）。0 は本番そのまま、1〜5 は案。どれも最後は land() で建てたとおりに戻る ===== */
  const cl=p=>p<0?0:p>1?1:p,oq=p=>1-(1-p)*(1-p),oc=p=>1-Math.pow(1-p,3),o4=p=>1-Math.pow(1-p,4);
  const VQ=new URLSearchParams(location.search);
  const RVC=window.__RVC=window.__RVC||{v:Math.max(0,Math.min(5,parseInt(VQ.get('v')||'0',10)||0)),speed:parseFloat(VQ.get('s')||'1')||1,sh:VQ.get('sh')||'',manual:false,log:null,last:null};
  /* the variants: D = each object's own time, S = spread of start times, tick = how time runs, lean = touch only objects in flight, shadow = 'live' | 'freeze' */
  const VAR=[
    {n:'現在',D:.7,S:1.05,o:.05,dur:1.85,order:'center',tick:'orig',lean:false,shadow:'live'},
    {n:'なめらか',D:.8,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'freeze'},
    {n:'ふわっと',D:.85,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'live'},
    {n:'ぽよん',D:.95,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'live'},
    {n:'波のように',D:.8,S:1.5,o:0,order:'wave',tick:'smooth',lean:true,shadow:'freeze'},
    {n:'地面から',D:.75,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'live'}];
  window.__RVVAR=VAR;
  const cur=()=>VAR[RVC.v]||VAR[0];
  const durOf=V=>V.dur||V.o+V.S+V.D+.03;
  /* the pose of one object at its own progress p (0..1): lift y, and scale about its foot (sx = sz). p>=1 is always exactly the built pose */
  const Q={y:0,sx:1,sy:1};
  const POSE=[
    /* 0 現在: fall .8 with oq over the first 80%, scale .75→1 with oq over the first 50%, a 3.5% squash from p=.72 (sin, starts abruptly) */
    p=>{const y=.8*(1-oq(cl(p/.8))),s=.75+.25*oq(cl(p/.5)),k=Math.sin(Math.PI*cl((p-.72)/.28))*.035;Q.y=y;Q.sx=s*(1+k*.4);Q.sy=s*(1-k);return Q},
    /* 1 なめらか: one easeOutCubic for the fall (velocity ends at 0), scale tied to the same curve, a grow-in from 0 (no pop), and a damped give (squash then a hint of stretch) whose rate starts and ends at 0 */
    p=>{const e=oc(cl(p/.72)),a=oc(cl(p/.28)),q=cl((p-.5)/.5),k=.055*Math.sin(2*Math.PI*q)*Math.sin(Math.PI*q)*Math.pow(1-q,1.5),s=a*(.75+.25*e);Q.y=.8*(1-e);Q.sx=s*(1+k*.35);Q.sy=s*(1-k);return Q},
    /* 2 ふわっと: a short drop (.3) on easeOutQuart, scale-in .9→1 after a soft grow-in, no squash */
    p=>{const e=o4(p),a=oc(cl(p/.35)),s=a*(.9+.1*e);Q.y=.3*(1-e);Q.sx=s;Q.sy=s;return Q},
    /* 3 ぽよん: falls like a ball (accelerating), lands with a squash, one small hop (.11) and a little second squash, then rests */
    p=>{const a=oc(cl(p/.22));let y=0,k=0;
      if(p<.42){const f=p/.42;y=.8*(1-f*f)}
      else if(p<.54){k=.085*Math.sin(Math.PI*(p-.42)/.12)}
      else if(p<.76){const f=(p-.54)/.22;y=.11*4*f*(1-f);k=-.03*Math.sin(Math.PI*f)}
      else if(p<.88){k=.03*Math.sin(Math.PI*(p-.76)/.12)}
      const s=a;Q.y=y;Q.sx=s*(1+k*.3);Q.sy=s*(1-k);return Q},
    null,
    /* 5 地面から: no drop: grows up from the ground (height 0→1 on easeOutCubic, width .8→1) */
    p=>{const e=oc(p);Q.y=0;Q.sx=.8+.2*e;Q.sy=Math.max(.002,e);return Q}];
  POSE[4]=POSE[1];
  window.__rvPose=(v,p)=>{const r=POSE[v](p);return {y:r.y,sx:r.sx,sy:r.sy}};
  /* the ground height of a cell, as the town is built (water .2, land e*.3) */
  const gAt=(i,j)=>{const c=rvL&&rvL.C[i]&&rvL.C[i][j];return c?(isW(c)?.2:c.e*.3):.2};
  const gRange=b=>{let lo=1e9,hi=-1e9;const E=.06,i0=Math.max(-1,Math.floor(b.min.x-E+N/2)),i1=Math.min(N,Math.floor(b.max.x+E+N/2)),j0=Math.max(-1,Math.floor(b.min.z-E+N/2)),j1=Math.min(N,Math.floor(b.max.z+E+N/2));
    for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const g=gAt(i,j);if(g<lo)lo=g;if(g>hi)hi=g}return lo>hi?[.2,.2]:[lo,hi]};
  const pieces=o=>{const g=o.geometry,pos=g.attributes.position;if(!pos||pos.isInterleavedBufferAttribute||pos.itemSize!==3||Array.isArray(o.material)||g.morphAttributes.position)return null;
    if(Object.values(g.attributes).some(a=>a.isInterleavedBufferAttribute))return null;
    const n=pos.count,ix=g.index?g.index.array:null,tc=((ix?ix.length:n)/3)|0,par=new Int32Array(n);for(let i=0;i<n;i++)par[i]=i;
    const f=i=>{while(par[i]!==i){par[i]=par[par[i]];i=par[i]}return i},u=(a,b)=>{a=f(a);b=f(b);if(a!==b)par[b]=a};
    const pa=pos.array,key=new Map();for(let i=0;i<n;i++){const k=Math.round(pa[i*3]*2e3)+'_'+Math.round(pa[i*3+1]*2e3)+'_'+Math.round(pa[i*3+2]*2e3),e=key.get(k);if(e===undefined)key.set(k,i);else u(e,i)}
    const V=t=>ix?ix[t]:t;for(let t=0;t<tc;t++){u(V(t*3),V(t*3+1));u(V(t*3),V(t*3+2))}
    const cm=new Map(),v=new THREE.Vector3(),id=o.matrix.equals(new THREE.Matrix4());
    for(let t=0;t<tc;t++){const r=f(V(t*3));let c=cm.get(r);if(!c){c={tris:[],bb:new THREE.Box3()};cm.set(r,c)}c.tris.push(t);for(let q=0;q<3;q++){v.fromBufferAttribute(pos,V(t*3+q));if(!id)v.applyMatrix4(o.matrix);c.bb.expandByPoint(v)}}
    return [...cm.values()]};
  const subGeo=(g,tris)=>{const ix=g.index?g.index.array:null,out=new THREE.BufferGeometry(),n=tris.length*3;
    Object.entries(g.attributes).forEach(([k,a])=>{const s=a.itemSize,src=a.array,dst=new src.constructor(n*s);let w=0;
      tris.forEach(t=>{for(let q=0;q<3;q++){const vi=ix?ix[t*3+q]:t*3+q;for(let c=0;c<s;c++)dst[w++]=src[vi*s+c]}});out.setAttribute(k,new THREE.BufferAttribute(dst,s,a.normalized))});
    out.computeBoundingSphere();return out};
  const twin=(o,geo)=>{const m=new THREE.Mesh(geo,o.material);m.matrixAutoUpdate=false;m.matrix.copy(o.matrix);m.castShadow=o.castShadow;m.receiveShadow=o.receiveShadow;m.renderOrder=o.renderOrder;m.frustumCulled=o.frustumCulled;return m};
  function lift(V){const W=world;W.updateMatrixWorld(true);
    const kids=[...W.children],items=[],splits=[],insts=[],hid=[],IN=N/2+.6;
    kids.forEach(o=>{if(!o.visible)return;
      if(o.isSprite||o.isPoints){const p=o.position;if(Math.abs(p.x)<IN&&Math.abs(p.z)<IN&&p.y<3.2){hid.push(o);o.visible=false}return}
      if(o.isInstancedMesh){insts.push(o);return}
      if(o.isMesh&&!o.children.length){const g=o.geometry;if(!g.boundingBox)g.computeBoundingBox();const bb=g.boundingBox.clone().applyMatrix4(o.matrix);
        if(bb.max.x-bb.min.x>1.3||bb.max.z-bb.min.z>1.3){const cs=pieces(o);if(cs){const rec={o,cs};splits.push(rec);cs.forEach(c=>items.push({o,kind:'p',bb:c.bb,c,rec}))}return}
        items.push({o,kind:'w',bb});return}
      const bb=new THREE.Box3().setFromObject(o);if(!bb.isEmpty())items.push({o,kind:'w',bb})});
    items.forEach(it=>{const b=it.bb,[g0,g1]=gRange(b),wx=b.max.x-b.min.x,wz=b.max.z-b.min.z;
      it.st=b.max.y<=g1+.07||b.min.y<g0-(it.kind==='p'?.12:.6)||b.min.y>g1+2.6||wx>(it.kind==='p'?3:4.2)||wz>(it.kind==='p'?3:4.2)||Math.abs(b.min.x+b.max.x)/2>N/2+3||Math.abs(b.min.z+b.max.z)/2>N/2+3});
    const A=items.filter(it=>!it.st),n=A.length,par=new Int32Array(n),box=A.map(it=>it.bb.clone());for(let i=0;i<n;i++)par[i]=i;
    const f=i=>{while(par[i]!==i){par[i]=par[par[i]];i=par[i]}return i},CAPW=2.1,grid=new Map();
    A.forEach((it,k)=>{const b=it.bb;for(let i=Math.floor(b.min.x-.02);i<=Math.floor(b.max.x+.02);i++)for(let j=Math.floor(b.min.z-.02);j<=Math.floor(b.max.z+.02);j++){const q=i+'_'+j;let l=grid.get(q);if(!l)grid.set(q,l=[]);l.push(k)}});
    const ex=new THREE.Box3(),vol=b=>Math.max(1e-6,(b.max.x-b.min.x)*(b.max.y-b.min.y)*(b.max.z-b.min.z));
    grid.forEach(l=>{for(let x=0;x<l.length;x++)for(let y=x+1;y<l.length;y++){const a=l[x],b=l[y];let ra=f(a),rb=f(b);if(ra===rb)continue;
      ex.copy(A[a].bb).expandByScalar(.02);if(!ex.intersectsBox(A[b].bb))continue;const ba=box[ra],bb2=box[rb];
      const inside=vol(ex.copy(A[a].bb).intersect(A[b].bb))>=.3*Math.min(vol(A[a].bb),vol(A[b].bb));ex.copy(ba).union(bb2);
      const cw=ex.max.x-ex.min.x,cd=ex.max.z-ex.min.z;
      if(!(inside&&cw<=4.2&&cd<=4.2)&&(cw>Math.max(CAPW,ba.max.x-ba.min.x,bb2.max.x-bb2.min.x)+.05||cd>Math.max(CAPW,ba.max.z-ba.min.z,bb2.max.z-bb2.min.z)+.05))continue;
      par[rb]=ra;box[ra].copy(ex)}});
    const cls=new Map();A.forEach((it,k)=>{const r=f(k);let c=cls.get(r);if(!c)cls.set(r,c={its:[],bb:box[r]});c.its.push(it)});
    const units=[],temps=[],wholes=new Set(),foot=bb=>new THREE.Vector3((bb.min.x+bb.max.x)/2,bb.min.y,(bb.min.z+bb.max.z)/2);
    cls.forEach(c=>{const P=foot(c.bb),pv=new THREE.Group();pv.matrixAutoUpdate=false;pv.name='rvPivot';
      const bySrc=new Map();c.its.forEach(it=>{if(it.kind==='w'){wholes.add(it.o);pv.add(it.o)}else{let l=bySrc.get(it.rec);if(!l)bySrc.set(it.rec,l=[]);l.push(it)}});
      bySrc.forEach((l,rec)=>{const tris=[];l.forEach(it=>{it.c.moved=1;for(const t of it.c.tris)tris.push(t)});pv.add(twin(rec.o,subGeo(rec.o.geometry,tris)))});
      W.add(pv);temps.push(pv);units.push({P,pv,bb:c.bb,st:-1})});
    const srcs=[];splits.forEach(rec=>{const keep=[];let mv=0;rec.cs.forEach(c=>{if(c.moved)mv=1;else for(const t of c.tris)keep.push(t)});if(!mv)return;const o=rec.o;srcs.push([o,o.visible]);o.visible=false;
      if(keep.length){const m=twin(o,subGeo(o.geometry,keep));W.add(m);temps.push(m)}});
    /* instanced plants: each instance moves about its own foot; the blossoms of a flower field share one timing and one pose per touching patch (cells joined side by side) */
    const iu=[],isave=[],fl=[];insts.forEach(im=>{const g=im.geometry;if(!g.boundingBox)g.computeBoundingBox();const mo=im.matrix,inv=mo.clone().invert(),bb=new THREE.Box3(),m=new THREE.Matrix4();let any=0;
      for(let i=0;i<im.count;i++){im.getMatrixAt(i,m);const wm=mo.clone().multiply(m);bb.copy(g.boundingBox).applyMatrix4(wm);const[g0,g1]=gRange(bb);
        if(bb.max.y<=g1+.07||bb.min.y<g0-.3||bb.min.y>g1+2.6)continue;any=1;const u={P:foot(bb),im,i,wm,inv,m0:m.clone(),st:-1};iu.push(u);if(im.userData.fl)fl.push(u)}
      if(any){isave.push([im,im.instanceMatrix.array.slice(),im.frustumCulled]);im.frustumCulled=false}});
    const patches=[];if(fl.length){const cell=new Map(),ck=(i,j)=>i*1000+j;fl.forEach(u=>{const i=Math.floor(u.P.x+N/2),j=Math.floor(u.P.z+N/2),k=ck(i,j);u.ci=k;let c=cell.get(k);if(!c)cell.set(k,c={i,j,us:[]});c.us.push(u)});
      const seen=new Set();cell.forEach((c,k)=>{if(seen.has(k))return;const pt={us:[],P:new THREE.Vector3(),miny:1e9};const st=[k];seen.add(k);
        while(st.length){const q=cell.get(st.pop());q.us.forEach(u=>{pt.us.push(u);u.pt=pt;pt.P.x+=u.P.x;pt.P.z+=u.P.z;if(u.P.y<pt.miny)pt.miny=u.P.y});
          [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const k2=ck(q.i+a,q.j+b);if(cell.has(k2)&&!seen.has(k2)){seen.add(k2);st.push(k2)}})}
        pt.P.x/=pt.us.length;pt.P.z/=pt.us.length;pt.P.y=pt.miny;patches.push(pt)})}
    /* the order: 'center' = from the middle outward (as now); 'wave' = from the landmark outward, by 2×2-cell blocks, so a front sweeps the town */
    const all=units.concat(iu);
    if(V.order==='wave'){let O=new THREE.Vector3(),best=-1;units.forEach(u=>{const b=u.bb,s=(b.max.x-b.min.x)*(b.max.z-b.min.z)*(b.max.y-b.min.y);if(s>best){best=s;O.set((b.min.x+b.max.x)/2,0,(b.min.z+b.max.z)/2)}});
      const blk=P=>{const bi=Math.floor((P.x+N/2)/2),bj=Math.floor((P.z+N/2)/2);return [bi*2+1-N/2,bj*2+1-N/2]};
      let mr=1;all.forEach(u=>{const Q=u.pt?u.pt.P:u.P,[cx,cz]=blk(Q);u.d=Math.hypot(cx-O.x,cz-O.z);if(u.d>mr)mr=u.d});all.forEach(u=>{u.k=u.d/mr});RVC.origin=[O.x,O.z]}
    else{let mr=1;all.forEach(u=>{const Q=u.pt?u.pt.P:u.P;u.d=Math.hypot(Q.x,Q.z);if(u.d>mr)mr=u.d});all.forEach(u=>{u.k=u.d/mr})}
    return {W,kids,wholes,temps,srcs,hid,isave,units,iu,patches,V,PO:POSE[RVC.v]||POSE[0],m:new THREE.Matrix4(),a:new THREE.Matrix4(),b:new THREE.Matrix4(),z:new THREE.Matrix4().makeScale(0,0,0)}}
  /* the matrix of one object at time t about its foot P; false = not shown yet; 2 = landed (built pose) */
  const pose=(M,u,t,o)=>{const V=M.V,P=u.P,p=cl((t-V.o-u.k*V.S)/V.D);if(p<=0)return false;if(p>=1&&V.lean)return 2;const r=M.PO(p);
    o.makeTranslation(P.x,P.y+r.y,P.z).multiply(M.a.makeScale(r.sx,r.sy,r.sx)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));return true};
  const ID=new THREE.Matrix4();
  const move=t=>{const M=RV.M,o=M.m,V=M.V,c0=performance.now();let fly=0,touched=0;
    M.units.forEach(u=>{if(V.lean&&u.st===2)return;const v=pose(M,u,t,o);
      if(v===2){u.pv.visible=true;u.pv.matrix.copy(ID);u.pv.matrixWorldNeedsUpdate=true;u.st=2;touched++;return}
      if(V.lean&&!v&&u.st===0)return;u.st=v?1:0;u.pv.visible=!!v;if(v){fly++;touched++;u.pv.matrix.copy(o);u.pv.matrixWorldNeedsUpdate=true}});
    const dirty=new Set();M.iu.forEach(u=>{if(V.lean&&u.st===2)return;const v=pose(M,u,t,o);
      if(v===2){u.im.setMatrixAt(u.i,u.m0);u.st=2;dirty.add(u.im);touched++;return}
      if(V.lean&&!v&&u.st===0)return;u.st=v?1:0;if(v){fly++;touched++;o.premultiply(u.inv).multiply(u.wm)}u.im.setMatrixAt(u.i,v?o:M.z);dirty.add(u.im)});
    dirty.forEach(im=>im.instanceMatrix.needsUpdate=true);
    if(RVC.log)RVC.log.push({t,ms:performance.now()-c0,fly,touched,up:dirty.size})};
  const land=M=>{const W=M.W;
    M.units.forEach(u=>{[...u.pv.children].forEach(c=>{u.pv.remove(c);if(!M.wholes.has(c))c.geometry.dispose()})});
    M.temps.forEach(o=>{if(o.parent)o.parent.remove(o);if(o.isMesh)o.geometry.dispose()});
    const cur=new Set(W.children),list=M.kids.filter(o=>M.wholes.has(o)||cur.has(o));W.children.forEach(o=>{if(!M.kids.includes(o))list.push(o)});
    W.children.length=0;list.forEach(o=>{o.parent=W;W.children.push(o)});
    M.wholes.forEach(o=>o.updateMatrixWorld(true));M.srcs.forEach(([o,v])=>{o.visible=v});M.hid.forEach(o=>{o.visible=true});
    M.isave.forEach(([im,arr,fc])=>{im.instanceMatrix.array.set(arr);im.instanceMatrix.needsUpdate=true;im.frustumCulled=fc});
    renderer.shadowMap.autoUpdate=true;renderer.shadowMap.needsUpdate=true};
  R3.rvStop=()=>{if(!RV)return;const r=RV;RV=null;land(r.M)};
  /* done() runs once the town is fully there (at once with reduced motion) */
  R3.reveal=done=>{R3.rvStop();if(!world||reduce.matches){RVC.doneAt=performance.now();done&&done();return}
    const V=cur(),c0=performance.now();
    /* freeze: the shadow map keeps the built town's shadows (drawn in the frames before) until everything has landed */
    const sh=RVC.sh||V.shadow;if(sh==='freeze')renderer.shadowMap.autoUpdate=false;
    RV={M:lift(V),t:0,t0:performance.now(),done,sd:1/60,first:true,V};RVC.liftMs=performance.now()-c0;RVC.units=RV.M.units.length;RVC.inst=RV.M.iu.length;RVC.patches=RV.M.patches.length;RVC.running=true;RVC.doneAt=null;move(0)};
  const finish=()=>{const r=RV;RV=null;land(r.M);RVC.running=false;RVC.doneAt=performance.now();r.done&&r.done()};
  window.__rvSet=t=>{if(!RV)return false;move(t);return true};
  window.__rvFinish=()=>{if(RV)finish()};
  window.__rvDur=()=>durOf(cur());
  /* test: the lowest foot of anything in the air relative to where it stands when built (must never be < 0), and the units in flight */
  window.__rvChk=()=>{if(!RV)return null;const M=RV.M,v=new THREE.Vector3(),m=new THREE.Matrix4();let lo=1e9,fly=0;
    M.units.forEach(u=>{if(!u.pv.visible)return;v.copy(u.P).applyMatrix4(u.pv.matrix);if(v.y-u.P.y<lo)lo=v.y-u.P.y});
    M.iu.forEach(u=>{u.im.getMatrixAt(u.i,m);if(m.elements[0]===0&&m.elements[5]===0)return;m.premultiply(u.im.matrix);const w=u.wm.clone().invert();m.multiply(w);v.copy(u.P).applyMatrix4(m);if(v.y-u.P.y<lo)lo=v.y-u.P.y});
    return {lo,units:M.units.length,inst:M.iu.length,patches:M.patches.length}};
  R3.rvTick=()=>{if(!RV||RVC.manual)return;const now=performance.now(),V=RV.V,raw=(now-RV.t0)/1000;RV.t0=now;
    if(V.tick==='orig')RV.t+=Math.min(.1,raw)*RVC.speed;
    else{/* smooth: the frame of the build itself does not count; after that each step is the recent frame time (eased), at most 1/20 s, so a slow or hitching frame slows the show a little instead of jumping it */
      if(RV.first){RV.first=false}else{RV.sd+=(Math.min(raw,1/20)-RV.sd)*.35;RV.t+=RV.sd*RVC.speed}}
    if(RVC.tlog)RVC.tlog.push([now,RV.t]);
    if(RV.t<durOf(V)){move(RV.t);return}finish()};
  }

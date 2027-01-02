  /* ==== [wintertrees] the winter look of the broadleaf trees: WT.v 0 = the app as it is, 1-5 = proposals ====
     Every look is a handful of templates (4 per kind), built once and registered like the app's own models, so a street tree is one more instance
     (inst → one InstancedMesh per part) and a landmark's tree is a clone (cloneM) sharing the template's geometry. Templates stand on y=0 at the trunk,
     are about .64 tall and at most .25 across from the trunk at s=1 (the footprint of the app's winter tree), and are scaled to each spot's own height
     and crown width, so no crown reaches further than the tree it replaces. */
  const WT=window.WT=window.WT||{v:0,st:null,yc:0};/* the test panel may set the variant before the scene code runs */
  {const V3=THREE.Vector3,UP=new V3(0,1,0);
    const SNOWC='#eef3f7',SNOWO={roughness:.95};
    /* a tapered branch from a to b (open ends: the joins are hidden inside the parent) */
    const seg=(a,b,r0,r1,n)=>{const d=new V3().subVectors(b,a),L=d.length(),g=new THREE.CylinderGeometry(r1,r0,L,n,1,true).translate(0,L/2,0);
      g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UP,d.clone().normalize()));return g.translate(a.x,a.y,a.z)};
    /* a direction az round the trunk, el away from the vertical */
    const dir=(az,el)=>new V3(Math.sin(el)*Math.cos(az),Math.cos(el),Math.sin(el)*Math.sin(az));
    /* a thin line of snow lying along the top of a branch */
    const ridge=(a,b,r)=>{const d=new V3().subVectors(b,a),L=d.length();d.normalize();const sd=new V3().crossVectors(d,UP);if(sd.lengthSq()<1e-6)return null;sd.normalize();const nr=new V3().crossVectors(sd,d).normalize();
      const g=new THREE.BoxGeometry(r*1.7,L*.78,r*.85);g.applyMatrix4(new THREE.Matrix4().makeBasis(sd,d,nr));const m=a.clone().add(b).multiplyScalar(.5).addScaledVector(nr,r*.95);return g.translate(m.x,m.y,m.z)};
    /* a lumpy faceted crown (the app's own icosahedral crowns, jittered per corner so the faces stay closed) */
    const lump=(r,sx,sy,sz,x,y,z,q)=>{const g=new THREE.IcosahedronGeometry(r,1),p=g.attributes.position,J=new Map();
      for(let k=0;k<p.count;k++){const key=[p.getX(k),p.getY(k),p.getZ(k)].map(v=>Math.round(v*1e4)).join(',');if(!J.has(key))J.set(key,.9+q()*.2);const f=J.get(key);p.setXYZ(k,p.getX(k)*sx*f,p.getY(k)*sy*f*(p.getY(k)<0?.8:1),p.getZ(k)*sz*f)}
      return g.translate(x,y,z)};
    /* register a template as a model: parts grouped by colour, one merged geometry each */
    const regT=(key,build)=>{if(MODELS[key])return MODELS[key];const by=new Map(),add=(c,o,gs)=>{gs=[].concat(gs).filter(Boolean);if(!gs.length)return;const k=c+JSON.stringify(o||{});if(!by.has(k))by.set(k,{c,o:o||{},gs:[]});
        gs.forEach(g=>{g=g.index?g.toNonIndexed():g;Object.keys(g.attributes).forEach(a=>{if(a!=='position')g.deleteAttribute(a)});g.computeVertexNormals();by.get(k).gs.push(g)})};
      build(add);const parts=[...by.values()].map(b=>({g:BGU.mergeGeometries(b.gs),m:mat(b.c,b.o),mx:new THREE.Matrix4(),tint:false}));
      const box=new THREE.Box3();parts.forEach(p=>{p.g.computeBoundingBox();box.union(p.g.boundingBox)});let R=0;parts.forEach(p=>{const a=p.g.attributes.position;for(let i=0;i<a.count;i++)R=Math.max(R,Math.hypot(a.getX(i),a.getZ(i)))});
      const sc=new THREE.Group();parts.forEach(p=>sc.add(new THREE.Mesh(p.g,p.m)));
      return MODELS[key]={parts,size:box.getSize(new V3()),scene:sc,off:new THREE.Matrix4(),R,H:box.max.y,tris:parts.reduce((n,p)=>n+p.g.attributes.position.count/3,0)}};

    /* ---- the kinds ---- */
    /* 落葉樹 (after a winter zelkova / keyaki): a straight trunk, primaries fanning up and out like a broom, secondaries, then fans of fine twig tips;
       warm grey-brown bark, the twigs a shade lighter; snow only as thin lines along the tops of the primaries. o.cher: the cherry's lower, wider-spreading form with banded bark */
    const bare=(add,q,o={})=>{const B=[],Tw=[],S=[],ch=!!o.cher,th=(ch?.2:.25)+q()*.03,lean=dir(q()*6.3,.05),top=lean.clone().multiplyScalar(th/lean.y),r0=ch?.054:.05;
      B.push(seg(new V3(),top,r0,r0*.72,6));const nP=ch?4:5,a0=q()*6.3;
      const fan=(p,az,el,n,L)=>{for(let j=0;j<n;j++){const t1=p.clone().addScaledVector(dir(az+(j-(n-1)/2)*.6+(q()-.5)*.2,Math.max(.15,el+(q()-.5)*.4)),L*(.8+q()*.4));Tw.push(seg(p,t1,.006,.0022,3))}};
      for(let k=0;k<nP;k++){const az=a0+k*6.283/nP+(q()-.5)*.6,el=(ch?.92:.5)+(q()-.5)*.24,L=(ch?.19:.23)*(.86+q()*.24),st=top.clone().multiplyScalar(ch?.94:.8+q()*.2),en=st.clone().addScaledVector(dir(az,el),L);
        B.push(seg(st,en,ch?.032:.03,ch?.016:.015,5));S.push(ridge(st,en,ch?.018:.016));
        /* the leader carries on up from the primary's end, ending in a fan of twigs */const ex=en.clone().addScaledVector(dir(az+(q()-.5)*.5,ch?.6:.3),ch?.09:.1);B.push(seg(en,ex,ch?.016:.015,.007,4));fan(ex,az,ch?.55:.3,3,.06);
        /* secondaries off the primary (three; the cherry's two turn upward), each ending in a fan of twigs */
        (ch?[[-1,.45],[1,.75]]:[[-1,.3],[1,.55],[-1,.8]]).forEach(([sg,t])=>{const s0=st.clone().lerp(en,t),az2=az+sg*(.55+q()*.35),el2=ch?.7+q()*.2:Math.min(1.1,el+.2+q()*.2),s1=s0.clone().addScaledVector(dir(az2,el2),.1+q()*.04);
          B.push(seg(s0,s1,.014,.007,4));fan(s1,az2,el2-.15,3,.06)})}
      if(ch)/* the cherry's bark: pale bands of lenticels across the dark trunk */for(let k=0;k<3;k++){const y=.04+k*.045;add('#a8968a',{},new THREE.CylinderGeometry(r0*1.03-y*.06,r0*1.03-y*.06,.008,6,1,true).translate(top.x*y/th,y+.004,top.z*y/th))}
      if(o.komo)komo(add,r0,th);
      add(o.bark,{},B);add(o.twig,{},Tw);add(SNOWC,SNOWO,S)};
    /* こも巻き: a straw band round the trunk, tied top and bottom with dark rope */
    const komo=(add,r,th)=>{const R=r*1.32,y0=th*.2,h=th*.42;add('#c8a465',{},new THREE.CylinderGeometry(R*.96,R,h,8,1,true).translate(0,y0+h/2,0));
      add('#5e4630',{},[y0+.012,y0+h-.012].map(y=>new THREE.CylinderGeometry(R*1.03,R*1.03,.008,8,1,true).translate(0,y,0)))};
    /* 低ポリの梢: the round crown kept, as an open shell of small dark facets over twigs radiating from the trunk (the twig mass seen from afar); trunk and limbs show through */
    const lacy=(add,q,o={})=>{const B=[],F=[],Tw=[],cy=.42,R=.21;B.push(seg(new V3(),new V3(0,.3,0),.046,.034,6));const hub=new V3(0,.3,0);
      /* twigs radiating from the top of the trunk out to the crown's surface: the dark mass inside */
      const ico=new THREE.IcosahedronGeometry(1,1),ip=ico.attributes.position,seen=new Set();
      for(let i=0;i<ip.count;i++){const v=new V3().fromBufferAttribute(ip,i),key=v.toArray().map(x=>x.toFixed(3)).join();if(seen.has(key)||v.y<-.55)continue;seen.add(key);
        const e=new V3(v.x*R*.92,cy+v.y*R*(v.y<0?.75:1)*.92,v.z*R*.92);(v.y>.3?B:Tw).push(seg(hub,e,v.y>.3?.012:.007,.003,3))}
      /* the crown's outline: an open shell of small facets (the summer crown's own shape, broken into lace); the app's snow settles on the facets that face up */
      const g=new THREE.IcosahedronGeometry(R,1).rotateY(q()*6).toNonIndexed(),p=g.attributes.position,c=new V3(),v=new V3();
      for(let i=0;i<p.count;i+=3){c.set(0,0,0);for(let j=0;j<3;j++)c.add(v.fromBufferAttribute(p,i+j));c.multiplyScalar(1/3);const jit=.92+q()*.16;
        for(let j=0;j<3;j++){v.fromBufferAttribute(p,i+j).lerp(c,.56).multiplyScalar(jit);p.setXYZ(i+j,v.x,v.y*(v.y<0?.78:1.05),v.z)}}
      F.push(g.translate(0,cy,0));
      add(o.bark,{},B);add(o.inner,{},Tw);add(o.twig,{side:THREE.DoubleSide},F)};
    /* 常緑広葉樹 (クスノキ・シイ): a dark, lumpy evergreen crown of three clumps on a short trunk; the app's snow settles on the tops of the clumps, the sides stay green */
    const ever=(add,q,o={})=>{const B=[seg(new V3(),new V3(0,.24,0),.042,.032,6)],L=[],a=q()*6.3;
      L.push(lump(.19,1,.95,1,0,.43,0,q));L.push(lump(.14,1,.9,1,Math.cos(a)*.075,.36,Math.sin(a)*.075,q));L.push(lump(.13,1,.9,1,Math.cos(a+2.4)*.075,.38,Math.sin(a+2.4)*.075,q));
      if(o.komo)komo(add,.042,.24);
      add(o.bark||'#6b5446',{},B);add(o.leaf,{},L)};
    /* ツバキ: a smaller, egg-shaped, glossy dark crown close to the ground with red flowers dotted over it (the flowers keep their red under the snow) */
    const camellia=(add,q)=>{const L=[lump(.16,1,1.2,1,0,.29,0,q),lump(.11,1,1,1,.06,.45,-.02,q)],Fl=[],Fc=[];
      for(let k=0;k<16;k++){const a=k*2.4+q()*.4,y=.18+q()*.33,rr=y<.4?.15:.1,cx=y<.4?0:.06,x=cx+Math.cos(a)*rr*.97,z=Math.sin(a)*rr*.97;
        Fl.push(new THREE.IcosahedronGeometry(.021,0).scale(1,.8,1).translate(x,y,z));Fc.push(new THREE.IcosahedronGeometry(.008,0).translate(x+Math.cos(a)*.016,y,z+Math.sin(a)*.016))}
      add('#5b4636',{},seg(new V3(),new V3(0,.16,0),.03,.024,5));add('#2a5536',{roughness:.5},L);
      add('#c4243a',{emissive:'#5a0a14',emissiveIntensity:.35,roughness:.5},Fl);add('#f2c94c',{emissive:'#5a4a10',emissiveIntensity:.3},Fc)};
    /* 雪吊り (after 兼六園's りんご吊り): an evergreen crown under a tall centre pole, straw ropes drawn from its top down to the crown's rim, a straw topknot; こも巻き on the trunk */
    const tsuri=(add,q)=>{ever(add,q,{leaf:'#2f5a3a',komo:true});const top=new V3(0,.84,0),R=.235,yr=.36,n=18,Rp=[];
      add('#a8834f',{},seg(new V3(0,.3,0),top,.008,.006,5));add('#d8be80',{},new THREE.ConeGeometry(.026,.06,6,1,true).translate(0,top.y-.01,0));
      for(let k=0;k<n;k++){const a=k/n*6.283;Rp.push(seg(top.clone().setY(top.y-.03),new V3(Math.cos(a)*R,yr,Math.sin(a)*R),.0042,.0042,3))}add('#e3cc92',{},Rp)};

    const BARK='#6e5a4b',TWIG='#86705f';
    const KIND={
      D:(add,q)=>bare(add,q,{bark:BARK,twig:TWIG}),
      Dk:(add,q)=>bare(add,q,{bark:BARK,twig:TWIG,komo:true}),
      S:(add,q)=>bare(add,q,{bark:'#584640',twig:'#735a4c',cher:true}),
      L:(add,q)=>lacy(add,q,{bark:BARK,twig:'#7b6658',inner:'#5c4a3f'}),
      Ls:(add,q)=>lacy(add,q,{bark:'#584640',twig:'#7a5f55',inner:'#5a453e'}),
      E:(add,q)=>ever(add,q,{leaf:q()<.5?'#3e6b45':'#33593a'}),
      T:camellia,Y:tsuri};
    const key=(k,sd)=>'wt:'+k+':'+(((sd|0)%4+4)%4),tmpl=(k,sd)=>{const i=((sd|0)%4+4)%4;return regT(key(k,sd),add=>KIND[k](add,rng(i*7919+k.charCodeAt(0)*31+(k[1]||' ').charCodeAt(0))))};
    /* which kind stands where: ctx is 'cell' (a town plot), 'lm' (a landmark's tree), 'park' (a park or library's round tree), 'small' (the stadium's little trees) */
    const h3=sd=>{const x=Math.sin((sd+1)*127.1)*43758.5453;return x-Math.floor(x)};
    /* 6 and 6b (案1＋案4, no camellias): bare and evergreen mixed tree by tree; the share is the bare one */
    const MIX={6:.6,7:.45};
    WT.kind=(ctx,sd,cher,u0)=>{const v=WT.v,u=u0??h3(sd);
      if(MIX[v]){if(cher)return 'S';
        /* landmark and park trees take turns (bare, evergreen, ...), so no two neighbours in one landmark are alike; the stadium's little trees are all evergreen */
        if(ctx==='small')return 'E';if(ctx!=='cell')return WT.yc++%2?'E':'D';
        return u<MIX[v]?'D':'E'}
      if(v===1)return cher?'S':'D';
      if(v===2)return cher?'Ls':'L';
      if(v===3){if(cher)return 'S';if(ctx==='cell'||ctx==='small')return 'D';return WT.yc++%2===0?'Y':'Dk'}
      if(v===4){if(cher)return 'S';if(ctx==='small')return 'T';if(ctx!=='cell')return 'E';return u<.45?'E':u<.65?'T':'D'}
      /* 5: by kind — most deciduous and bare, a share of evergreen broadleaf, a camellia here and there, one 雪吊り in a landmark's grounds as an accent */
      if(cher)return 'S';if(ctx==='small')return u<.5?'T':'E';if(ctx==='park'){const k=WT.yc++;return k===0?'Y':k%2?'E':'Dk'}if(ctx==='lm')return u<.5?'E':'D';return u<.6?'D':u<.85?'E':'T'};
    WT.models=()=>MODELS;
    /* the current look, counted the same way: c0(context, triangles, the object it stands in (or none: the town), its base there) */
    WT.c0=(ctx,tris,o,p)=>{const st=WT.st;if(!st)return;st.n++;st.tri+=tris;st.ctx[ctx]=(st.ctx[ctx]||0)+1;st.z.push({ctx,o,p})};
    WT.gt=g=>(g.index?g.index.count:g.attributes.position.count)/3;
    const note=(k,M,kind)=>{const st=WT.st;if(!st)return;st.n++;st.tri+=M.tris;st.k[kind]=(st.k[kind]||0)+1;st.ctx[k]=(st.ctx[k]||0)+1};
    /* a town plot's tree: same spot, height about .64*s, crown at most .25*s from the trunk (the app's winter tree reaches .27*s) */
    /* a plot tree's draw for the mixes: a low-discrepancy (R2) value over the town's plan, a little jittered, so trees side by side land far apart in it and the kinds interleave instead of clumping */
    const r2=(x,z,sd)=>{const t=x*.7548777+z*.5698403+(h3(sd)-.5)*.18;return t-Math.floor(t)};
    WT.cell=(s,x,y,z,sd)=>{const kind=WT.kind('cell',sd,false,MIX[WT.v]?r2(x,z,sd):undefined),M=tmpl(kind,sd),sc=Math.min(.66*s/M.H,.25*s/M.R);if(!inst(key(kind,sd),x,y,z,sd*2.3,sc))return false;
      note('cell',M,kind);WT.st&&WT.st.at.push({x,y,z,sd,R:M.R*sc,Rmax:.27*s,ctx:'cell',kind});return true};
    /* a landmark's tree: a group standing at its origin, H tall, its crown within rr*H of the trunk */
    WT.grp=(col,sd,H,rr,ctx='lm')=>{const cher=col==='#f38db3',kind=WT.kind(ctx,sd|0,cher),M=tmpl(kind,sd|0),sy=H/M.H,sc=Math.min(sy,rr*H/M.R),g=cloneM(key(kind,sd));
      /* full height; the crown drawn in a little if it would reach past the spot's own */g.scale.set(sc,sy,sc);g.rotation.y=(sd|0)*1.7;g.userData.tree=1;g.userData.wt={R:M.R*sc,Rmax:rr*H,ctx,kind};note(ctx,M,kind);WT.st&&WT.st.grp.push(g);return g}}

    /* [tunnel] ---- proposal only: tunnel portals, variants 1-4 (window.__TV; 0 = the app's portal, unchanged) ----
       Every portal is built in its own frame: u across the road, y up from the road top, o out from the hill face toward the road (the face is o = 0).
       The structure stands in front of the face (the hill is solid, so the bore's first stretch is built inside the portal itself, like the cut-and-cover
       length behind a real headwall): concrete or stone mass with an arched notch, a lined bore (baked vertex colours: lit at the mouth, dark at the back),
       a dark end cap a little in front of the face, a darkening film over the road inside, and lamps along the crown. */
    window.__tunFree=(x,z,y)=>{const c=C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)];return !!c&&topY(c)<y-.12&&!(c.o&&(c.o.k==='b'||c.o.k==='lm'||c.o.k==='t'))};
    const tScan=(g,k)=>{if(window.__SCAN)(window.__tunScan=window.__tunScan||[]).push({k,p:Array.from(g.attributes.position.array),ix:g.index?Array.from(g.index.array):null})};
    const TV=window.__TV|0,TUNP=[],TUNX=new Map(),TUNU={uInvW:{value:new THREE.Matrix4()}};let tunK=0;window.__tunP=TUNP;
    const tunName=k=>{let s=String(T.name||'').replace(/\s/g,'').replace(/[町村市]$/,'');s=[...s].slice(0,4).join('')||'まち';return (k?['','第二','第三','第四','第五'][Math.min(k,4)]:'')+s+'トンネル'};
    const tCol=h=>new THREE.Color(h),tLerp=(a,b,t)=>a.clone().lerp(b,Math.max(0,Math.min(1,t)));
    const archP=(r,hs,y0,n=12)=>{const p=[[-r,y0],[-r,hs]];for(let k=1;k<n;k++){const a=Math.PI-Math.PI*k/n;p.push([r*Math.cos(a),hs+r*Math.sin(a)])}p.push([r,hs],[r,y0]);return p};
    /* a wall with an arched notch (open at the bottom), outline across (u, y); top: points from the right top corner to the left one */
    const notchShape=(W,r,hs,y0,top)=>{const s=new THREE.Shape();s.moveTo(-W,y0);archP(r,hs,y0).forEach(([u,y])=>s.lineTo(u,y));s.lineTo(W,y0);top.forEach(([u,y])=>s.lineTo(u,y));s.closePath();return s};
    /* an arch ring (U shape): outer radius ro, inner ri */
    const ringShape=(ri,ro,hs,y0)=>{const s=new THREE.Shape(),O=archP(ro,hs,y0),I=archP(ri,hs,y0).reverse();s.moveTo(O[0][0],O[0][1]);O.slice(1).forEach(([u,y])=>s.lineTo(u,y));I.forEach(([u,y])=>s.lineTo(u,y));s.closePath();return s};
    const ext=(sh,o0,o1,steps=1)=>new THREE.ExtrudeGeometry(sh,{depth:o1-o0,bevelEnabled:false,steps,curveSegments:1}).translate(0,0,o0);
    /* a profile across (o, y), extruded across the road from u0 to u1 */
    const extU=(pts,u0,u1)=>{const s=new THREE.Shape();s.moveTo(pts[0][0],pts[0][1]);pts.slice(1).forEach(([o,y])=>s.lineTo(o,y));s.closePath();return new THREE.ExtrudeGeometry(s,{depth:u1-u0,bevelEnabled:false,curveSegments:1}).rotateY(-Math.PI/2).translate(u1,0,0)};
    const bx=(u0,u1,y0,y1,o0,o1)=>new THREE.BoxGeometry(u1-u0,y1-y0,o1-o0).translate((u0+u1)/2,(y0+y1)/2,(o0+o1)/2);
    /* the bore's lining: the arch profile lofted from oB to oF, normals inward, a colour per vertex */
    const lining=(r,hs,oB,oF,colF,M=8)=>{const P=archP(r,hs,-.004),n=P.length,pos=[],nor=[],col=[],idx=[];
      const NP=P.map(([u,y],k)=>{if(k<=1)return [1,0];if(k>=n-2)return [-1,0];const l=Math.hypot(u,y-hs);return [-u/l,-(y-hs)/l]});
      for(let j=0;j<=M;j++){const o=oB+(oF-oB)*j/M;P.forEach(([u,y],k)=>{pos.push(u,y,o);nor.push(NP[k][0],NP[k][1],0);const c=colF(o,u,y);col.push(c.r,c.g,c.b)})}
      for(let j=0;j<M;j++)for(let k=0;k<n-1;k++){const a=j*n+k,b=a+1,c=a+n,d=c+1;idx.push(a,b,c,b,d,c)}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(idx);return g.toNonIndexed()};
    /* the film over the road inside: clear at the mouth, dark at the back (rgba per vertex) */
    const film=(w,oB,oF,y,aF,rgb,M=8)=>{const pos=[],col=[],idx=[];for(let j=0;j<=M;j++){const o=oB+(oF-oB)*j/M,a=aF(o);[-w,w].forEach(u=>{pos.push(u,y,o);col.push(rgb[0],rgb[1],rgb[2],a)})}
      for(let j=0;j<M;j++){const a=j*2;idx.push(a,a+2,a+1,a+1,a+2,a+3)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(new Array(pos.length).fill(0).map((_,i)=>i%3===1?1:0),3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,4));g.setIndex(idx);return g.toNonIndexed()};
    /* the far end: not a flat black: a fan from a small, darkest centre (low, where the bore would vanish) out to the rim, which matches the lining's darkest tone; it reads as the bore going on */
    const capGeo=(r,hs,o,rim,mid)=>{const P=archP(r,hs,-.004,16),cx=0,cy=hs*.55,pos=[],col=[];for(let k=0;k<P.length-1;k++){[[cx,cy,mid],[P[k][0],P[k][1],rim],[P[k+1][0],P[k+1][1],rim]].forEach(([u,y,c])=>{pos.push(u,y,o);col.push(c.r,c.g,c.b)})}
      [[cx,cy,mid],[P[P.length-1][0],P[P.length-1][1],rim],[P[0][0],P[0][1],rim]].forEach(([u,y,c])=>{pos.push(u,y,o);col.push(c.r,c.g,c.b)});
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(pos.map((_,i)=>i%3===2?1:0),3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));return g};
    const plaqueTex=(txt,bg,fg,fr)=>{const c=document.createElement('canvas');c.width=320;c.height=80;const t=c.getContext('2d');t.fillStyle=fr;t.fillRect(0,0,320,80);t.fillStyle=bg;t.fillRect(6,6,308,68);t.fillStyle=fg;let fs=50;t.font=`bold ${fs}px "Noto Sans JP","IPAGothic","IPAPGothic",sans-serif`;while(fs>10&&t.measureText(txt).width>290){fs--;t.font=`bold ${fs}px "Noto Sans JP","IPAGothic","IPAPGothic",sans-serif`}t.textAlign='center';t.textBaseline='middle';t.fillText(txt,160,43);
      const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;x.anisotropy=4;return x};
    /* the materials the merged parts use: lining and cap are unlit (their light is baked), lamps glow, the film darkens */
    const TMAT={lin:new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide}),
      lamp:new THREE.MeshBasicMaterial({color:night?'#ffc27a':'#ffb15c',toneMapped:false}),lampI:new THREE.MeshBasicMaterial({color:'#ffffff',toneMapped:false}),film:new THREE.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2})};
    const tAdd=(k,g)=>{(TUNX.get(k)||TUNX.set(k,[]).get(k)).push(g)};
    /* the darkening every vehicle's materials get near a portal: per fragment, by its depth into the bore (uniforms per vehicle) */
    const tDark=(m,U)=>{m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,U,{uInvW:TUNU.uInvW});
        sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform mat4 uInvW;varying vec3 vTW;').replace('#include <project_vertex>','#include <project_vertex>\nvTW=(uInvW*modelMatrix*vec4(transformed,1.)).xyz;');
        sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uTO,uTD;uniform float uTa,uTb,uTn;varying vec3 vTW;').replace('#include <opaque_fragment>',
          `{float dd=dot(vTW-uTO,uTD),k=uTn*smoothstep(-uTa,-uTb,dd);outgoingLight*=mix(vec3(1.),vec3(1.,.78,.5),min(1.,k*1.4)*.55)*(1.-.94*k);}\n#include <opaque_fragment>`)};
      m.customProgramCacheKey=()=>'tdark';m.needsUpdate=true;return m};
    const tUni=()=>({uTO:{value:new THREE.Vector3()},uTD:{value:new THREE.Vector3(1,0,0)},uTa:{value:.2},uTb:{value:.03},uTn:{value:0}});
    /* one portal. F: frame (geometry from portal space to the target space); emit(kind, geo, colour); dh: the hill's height above the road; rail: a railway portal */
    /* the road bore's radius: a car in its lane (outer corner .287 off the axis) keeps .06 clear of the lining and the arch */const TRR=.35;
    const tunBuild=(V,F,emit,dh,k,rail,grassC,bore)=>{
      const r=rail?.215:TRR,hs=rail?.3:.12,crown=hs+r,stoneC=V===2?'#a65a3e':'#cfc9bd',trimC=V===2?'#cbbd9f':'#bdb6aa';
      const D=V===4?.3:V===2?.12:.14,oB=bore?-bore.L:.025,W=.48,y0=-.02;
      let Hw=Math.max(crown+.1,Math.min(V===2?crown+.11:crown+.12,dh-.075));/* never level with the hill's soil top (dh-.08) or its turf lip (dh-.11): no shared planes */[dh-.08,dh-.11,dh-.08+.03,dh-.11+.03].forEach(h=>{if(Math.abs(Hw-h)<.005)Hw-=.009});const Ytop=Math.max(Hw+.01,Math.min(dh-.045,Hw+.15));
      /* the bore: lining colours. Day: the concrete at the mouth fades into the dark; warm light pools under each lamp. Night: dim, the lamps warm; variant 3 floods the mouth warm */
      const oF=V===4?D-.17:D+.008,thru=!!(bore&&bore.thru),lEnd=thru?oB+.035:oB+.03,lN=Math.max(2,Math.round((oF-.05-lEnd)/.09)+1),lampA=[...Array(lN)].map((_,i)=>oF-.05-i*(oF-.05-lEnd)/(lN-1)),
        /* how far each lamp has faded into the dark (0 at the mouth); a dead end fades out before its end wall, a through bore stays lit */lampK=lampA.map(o=>{const t=(oF-o)/(oF-oB);return thru?.2*t:THREE.MathUtils.smoothstep(t,.45,1.02)*.85}),lampO=lampA.slice(0,3);
      const front=tCol(V===2?'#7d5240':'#a9a398'),back=tCol('#121115'),warm=tCol('#ff9a3c'),nf=tCol(V===3?'#7a5a3c':'#3c3833');
      const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,THREE.MathUtils.smoothstep(t,night?0:.12,1.02)**(night?.9:1.15));let w=0;lampA.forEach((L,i)=>{w+=Math.exp(-(((o-L)/.03)**2))*(1-lampK[i])*.6});const cf=Math.max(0,Math.min(1,(y-hs)/r))**2;
        return base.add(warm.clone().multiplyScalar(w*cf*(night?(V===3?.55:.2):.2)*(1-t*.4)))};
      emit('lin',lining(r-.006,hs,oB,oF,colF,bore?26:10));if(!(bore&&bore.thru)){emit('lin',capGeo(r-.003,hs,oB+.004,colF(oB,0,hs),tCol(night?'#050407':'#070609')));
}
      /* the lamps: one row of small fittings on the real crown of the lining, evenly spaced to the end, so true perspective carries them to the vanishing point from any eye;
         one instanced mesh, each lamp's colour fading into the dark toward a dead end (no lamps painted on the end wall) */
      const lh=Math.min(.011,(oF-.05-lEnd)/(lN-1)*.25);emit('lampI',{g:bx(-.011,.011,-.013,.007,-lh,lh),at:lampA.map((o,i)=>[0,crown-.006-.004,o,lampK[i]])});
      emit('film',film(r-.01,oB,(V===4?D-.1:D)+.0,rail?.066:.0065,o=>{const t=((V===4?D-.1:D)-o)/((V===4?D-.1:D)-oB);return Math.min(.92,Math.max(0,t)**.7*.95)},night&&V===3?[.12,.06,.02]:[.02,.02,.025]));
      /* markings: white edge lines and a yellow centre line run in from a little outside (sunk a hair into the road so no face lies on it) */
      if(!rail){const o1=D+.14;[-1,1].forEach(s=>emit('#ece8dd',bx(s*.272-.0045,s*.272+.0045,-.003,.004,oB+.012,o1)));emit('#f2c84b',bx(-.006,.006,-.003,.004,oB+.012,D+.2))}
      if(V===1||V===3||V===2){
        /* the mass: a wall with an arched notch from the face (sunk a hair into the hill) to the headwall front */
        emit(stoneC,ext(notchShape(W,r,hs,y0,[[W,Hw],[-W,Hw]]),-.012,D));
        if(V!==2){/* 面壁型: an arch trim standing proud of the headwall, a coping along the top */
          emit(trimC,ext(ringShape(r-.003,r+.034,hs,y0-.004),D-.004,D+.01));emit(trimC,bx(-.495,.495,Hw-.006,Hw+.028,D-.075,D+.014))}
        else{/* 石積み: stone voussoirs with a keystone, quoins at the jambs, a cornice, a parapet with its cope, brick pilasters, flared wing walls */
          const nv=13;for(let q=0;q<nv;q++){const a=Math.PI*(q+.5)/nv,ks=q===(nv-1)/2,ri=r-.003,ro=r+(ks?.08:.056),aw=Math.PI/nv*.46;
            const s=new THREE.Shape(),P=(rr,aa)=>[rr*Math.cos(aa),hs+rr*Math.sin(aa)];[[ri,a-aw],[ro,a-aw*(ks?1.25:1)],[ro,a+aw*(ks?1.25:1)],[ri,a+aw]].forEach(([rr,aa],i)=>{const [u,y]=P(rr,aa);i?s.lineTo(u,y):s.moveTo(u,y)});s.closePath();
            emit(q%2?'#c9b995':'#d8cbab',ext(s,D-(ks?.007:.004),D+(ks?.02:.013)))}
          [-1,1].forEach(sd=>{for(let q=0;q<3;q++){const yb=y0+q*(hs-y0)/3,yt=yb+(hs-y0)/3-.006,wq=q%2?.05:.07;emit(q%2?'#c9b995':'#d8cbab',bx(sd>0?r-.003:-r-wq,sd>0?r+wq:-r+.003,yb+(q?0:-.004),yt,D-.004,D+.011))}
            emit('#8e4a33',bx(sd>0?.43:-.49,sd>0?.49:-.43,y0-.004,Hw-.04,D-.004,D+.016));
            /* wing wall: from the pilaster forward, its top falling to the road, flared out a little */
            const wg=extU([[D-.02,y0-.008],[D+.26,y0-.008],[D+.26,.07],[D-.02,Hw-.07]],-.02,.02).rotateY(sd*.1).translate(sd*.445,0,0);emit('#b3a68e',wg);
            emit('#9d917b',extU([[D-.02,Hw-.07],[D+.26,.07],[D+.26,.09],[D-.02,Hw-.05]],-.026,.026).rotateY(sd*.1).translate(sd*.445,0,0))});
          emit('#cbbd9f',bx(-.497,.497,Hw-.045,Hw-.005,D-.06,D+.025));emit('#9b513a',bx(-.47,.47,Hw-.01,Hw+.05,D-.07,D-.008));emit('#c4b597',bx(-.485,.485,Hw+.041,Hw+.064,D-.078,D+.002));/* its underside clear of a neighbouring wall's cope (whose underside sits at the hill top - .03 = Hw+.045) */
          /* moss and grass tufts along the parapet and on the wing walls */
          [[-.36,Hw+.064,D-.04,.03],[-.05,Hw+.064,D-.05,.024],[.27,Hw+.064,D-.035,.032],[.43,Hw+.06,D-.03,.022],[-.44,.2,D+.12,.022],[.45,.16,D+.15,.02]].forEach(([u,y,o,s],i)=>emit(i%2?'#6f9a4a':'#5f8a3e',new THREE.IcosahedronGeometry(s,0).scale(1.3,.55,1).translate(u,y,o)));}
        /* the slope behind the headwall: turf rising from behind the coping to just under the hill's edge */
        emit(grassC,extU([[-.016,Hw-.037],[D-.07,Hw-.037],[D-.07,Hw+(V===2?.07:.02)],[-.016,Ytop]],-.47,.47))}
      if(V===4){/* 突出型ベルマウス: a thick hood stands out of a grassy bank, its mouth flared and cut back at a slant; low wing walls; bushes on the bank */
        const th=.05,sl=.16,yT=crown+th,fl=.035,def=(u,y,o)=>{const f=THREE.MathUtils.smoothstep(o,D-.13,D)*fl;
            if(y>hs){const l=Math.hypot(u,y-hs);u=u*(l+f)/l;y=hs+(y-hs)*(l+f)/l}else u+=Math.sign(u)*f;return [u,y,o-sl*Math.max(0,y/yT)*((o+.012)/(D+.012))]};
        /* the hood's walls (the extrusion's sides only), bent into the bell; its front rim built from the same bent points, so no cap triangles fold over each other */
        const hx=ext(ringShape(r,r+th,hs,y0),-.012,D,6),gS=hx.groups.find(q=>q.materialIndex===1),HP=hx.attributes.position,hp=[];
        for(let i=gS.start;i<gS.start+gS.count;i++)hp.push(...def(HP.getX(i),HP.getY(i),HP.getZ(i)));
        const PO=archP(r+th,hs,y0),PI=archP(r,hs,y0);for(let k=0;k<PO.length-1;k++){const A=def(...PO[k],D),B=def(...PO[k+1],D),C2=def(...PI[k+1],D),E=def(...PI[k],D);hp.push(...A,...E,...B,...B,...E,...C2)}
        const hood=new THREE.BufferGeometry();hood.setAttribute('position',new THREE.Float32BufferAttribute(hp,3));hood.computeVertexNormals();emit('#d9d3c6',hood);
        const Dm=D-.14,Hm=Math.max(yT+.06,Math.min(dh-.04,yT+.1)),bank=ext(notchShape(.49,r+th+.004,hs,y0,[[.49,Hm-.13],[.38,Hm-.04],[.18,Hm],[-.18,Hm],[-.38,Hm-.04],[-.49,Hm-.13]]),-.012,Dm),BP=bank.attributes.position;
        for(let i=0;i<BP.count;i++){const o=BP.getZ(i);if(o>Dm-1e-4)BP.setZ(i,o-.13*Math.max(0,BP.getY(i))/Hm)}bank.deleteAttribute('normal');bank.computeVertexNormals();emit(grassC,bank);
        [-1,1].forEach(sd=>{emit('#cfc9bd',extU([[Dm-.06,y0-.008],[D+.2,y0-.008],[D+.2,.06],[Dm-.06,.34]],-.022,.022).rotateY(sd*.12).translate(sd*.465,0,0))});
        [[-.3,Hm-.03,Dm-.12,.07],[.26,Hm-.025,Dm-.16,.06],[.05,Hm+.0,Dm-.24,.05]].forEach(([u,y,o,s])=>emit('#5aa35a',new THREE.IcosahedronGeometry(s,0).scale(1,.75,1).translate(u,y,o)));
        /* the plaque on the hood's crown, following its slanted face */
        const yc=crown+fl+th/2,oc=D-sl*(yc/yT);emit('plaque',{w:.17,h:.038,u:0,y:yc,o:oc+.006,tilt:Math.atan2(sl,1)})}
      else{let py=V===2?(crown+.08+Hw-.045)/2:(crown+.034+Hw-.006)/2+.002;const ph=V===2?.05:.048;/* the backing board's top and bottom never level with a band of the headwall */for(let it=0;it<3;it++)if([Hw,Hw-.005,Hw-.01,Hw-.045,Hw-.006,crown,crown+.034,crown+.08].some(h=>Math.abs(py+ph/2+.008-h)<.004||Math.abs(py-ph/2-.008-h)<.004))py-=.006;emit('plaque',{w:.2,h:ph,u:0,y:py,o:D+(V===2?.0:.0)+.006,back:V===2?'#c8b89a':'#8a8378'});}
      /* a hill lower than the portal (a railway line under a low rise): the cover is heaped up over the bore as an embankment of turf, so the portal does not stand up alone */
      if(!bore&&dh<Hw+.02){const top=V===4?crown+.1:Hw;emit(grassC,extU([[-.008,dh-.03],[-.008,top+(V===4?-.02:.01)],[-.34,top-.02],[-.7,dh+.05],[-.94,dh-.03]],-.464,.464))}/* narrower than the turf wedge behind the headwall: their side faces never share a plane */
      return {D,oF,oB,lampO,lampA,crown,Hw,r,hs}};
    /* frame: rotate so portal +o points along (ox,oz) in the target space, then move to (px,py,pz) */
    const tFrame=(ry,px,py,pz)=>g=>g.rotateY(ry).translate(px,py,pz);
    const tMesh=(parts,parent,V,k,F)=>{/* merge the parts by kind: colours go to the app's batcher for the world, or to meshes of their own in a landmark group */
      const by=new Map();parts.forEach(([kd,g])=>{if(kd==='plaque'||kd==='lampI')return;(by.get(kd)||by.set(kd,[]).get(kd)).push(g)});
      by.forEach((gs,kd)=>{gs=gs.map(g=>{g=F(g.index?g.toNonIndexed():g);if(g.attributes.uv)g.deleteAttribute('uv');return g});
        gs.forEach(g=>{if(parent===world)tScan(g,kd);else{parent.updateMatrix();tScan(g.clone().applyMatrix4(parent.matrix),kd+'@rail')}});if(kd[0]==='#'){if(parent===world){gs.forEach(g=>put(g,kd))}else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),mat(kd));m.castShadow=m.receiveShadow=true;parent.add(m)}}
        else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);m.userData.nosnow=1;if(kd==='film')m.renderOrder=1;parent.add(m)}});
      parts.filter(p=>p[0]==='lampI').forEach(([,q])=>{/* the lamp row: one InstancedMesh; the frame F recovered as a matrix from four transformed points */
        const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,1,0,0,0,1,0,0,0,1],3));F(pg);const A=pg.attributes.position,p0=new THREE.Vector3().fromBufferAttribute(A,0),ax=[1,2,3].map(i=>new THREE.Vector3().fromBufferAttribute(A,i).sub(p0));
        const MF=new THREE.Matrix4().makeBasis(...ax).setPosition(p0),im=new THREE.InstancedMesh(q.g,TMAT.lampI,q.at.length),c0=new THREE.Color(night?'#ffc27a':'#ffb15c'),c1=new THREE.Color('#0a0908'),M=new THREE.Matrix4();
        q.at.forEach(([u,y,o,kf],i)=>{M.makeTranslation(u,y,o).premultiply(MF);im.setMatrixAt(i,M);im.setColorAt(i,c0.clone().lerp(c1,kf));const gi=q.g.clone().applyMatrix4(M);if(parent===world)tScan(gi,'lamp');else{parent.updateMatrix();tScan(gi.applyMatrix4(parent.matrix),'lamp@rail')}});
        im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true;im.userData.nosnow=1;im.computeBoundingSphere();parent.add(im)});
      parts.filter(p=>p[0]==='plaque').forEach(([,q])=>{const tx=plaqueTex(tunName(k),V===2?'#e9e1cc':'#f2ede0',V===2?'#3a2a20':'#26303a',V===2?'#6f5a44':'#59616b'),
        lit3=night&&V===3,pm=new THREE.MeshStandardMaterial({map:tx,roughness:.6,emissive:lit3?'#ffffff':'#000000',emissiveMap:lit3?tx:null,emissiveIntensity:lit3?.9:0});
        const g=new THREE.PlaneGeometry(q.w,q.h);if(q.tilt)g.rotateX(-q.tilt);g.translate(q.u,q.y,q.o+.0015);const m=new THREE.Mesh(F(g),pm);m.userData.nosnow=1;parent.add(m);if(parent===world)tScan(m.geometry,'plaque');
        if(q.back){const b=bx(-q.w/2-.008,q.w/2+.008,q.y-q.h/2-.008,q.y+q.h/2+.008,q.o-.012,q.o);if(parent===world){const fb=F(b);tScan(fb,'plqback');put(fb,q.back)}else{const mm=new THREE.Mesh(F(b),mat(q.back));parent.add(mm)}}})};
    /* the lights at night: a glow at each lamp, and for variant 3 a warm pool on the road at the mouth and a lamp over the plaque */
    const tNight=(V,toW,info,dh)=>{if(!lit)return;if(V===3)info.lampO.forEach((o,i)=>{if(i<3){const p=toW(0,info.crown-.03,o);glow(p.x,p.y,p.z,.12)}});
      if(V===3){const p=toW(0,0,info.D+.12);pool(p.x,p.y-.02,p.z,.62);const q=toW(0,info.crown-.06,info.D-.02);pool(q.x,p.y-.02,q.z,.38);const L=toW(0,info.Hw+.0,info.D+.03);glow(L.x,L.y,L.z,.16)}};
    /* a road portal: called from the road-ends pass in place of the app's portal */
    const tunRoad=(c,n,a,b,x0,z0,ty)=>{const fx=x0+a*.5,fz=z0+b*.5,ry=Math.atan2(-a,-b),F=tFrame(ry,fx,ty,fz),dh=topY(n)-ty,parts=[],k=(()=>{let q=TUNP.findIndex(p=>p.n===n);return q<0?tunK++:TUNP[q].k})();
      const bore=tunBoreOf(n,a,b),info=tunBuild(TV,F,(kd,g)=>parts.push([kd,g]),dh,k,false,capC(n),bore);tMesh(parts,world,TV,k,F);
      const toW=(u,y,o)=>new THREE.Vector3(u,y,o).applyAxisAngle(new THREE.Vector3(0,1,0),ry).add(new THREE.Vector3(fx,ty,fz));tNight(TV,toW,info,dh);
      TUNP.push(Object.assign({c,n,k,a,b,x:fx,z:fz,ty,ry,thru:!!(bore&&bore.thru)},info))};
    /* a railway portal inside the station's group (its local +x runs along the line; the face is at x = xe, the line on z = TZ) */
    const tunRail=(g,xe,sg,TZ,dh,gc,hl)=>{const ry=-sg*Math.PI/2,F=tFrame(ry,xe,0,TZ),parts=[];const R=hl&&tunBore(hl),bore=R&&R.S.find(q=>q.rail)?R:null;const info=tunBuild(TV,F,(kd,gg)=>parts.push([kd,gg]),dh,0,true,gc,bore);tMesh(parts,g,TV,0,F);
      g.updateMatrixWorld(true);const toW=(u,y,o)=>g.localToWorld(new THREE.Vector3(u,y,o).applyAxisAngle(new THREE.Vector3(0,1,0),ry).add(new THREE.Vector3(xe,0,TZ)));if(lit)info.lampO.slice(0,2).forEach(o=>{const p=world.worldToLocal(toW(0,info.crown-.03,o));glow(p.x,p.y,p.z,.1)});
      const fw=world.worldToLocal(toW(0,0,0)),fo=world.worldToLocal(toW(0,0,-1)).sub(fw).normalize();window.__tunRail={x:fw.x,z:fw.z,y:fw.y,dx:fo.x,dz:fo.z,info,dh};return info};
    /* the hill a tunnel enters is bored for real: its soil block is rebuilt with an arched hole along the tunnel axis (through the cell when portals at the same level face
       each other on both sides, else a dead-end bore of .62), a road (or ballast and rails) on the bore's floor flush with the road outside, and the lining, lamps and
       darkening run on inside. Portals: every road (or railway) that enters this hill, with the road top it enters at */
    const tunSides=n=>{if(!n||isW(n))return [];const S=[];[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const c=C[n.i-a]?.[n.j-b];if(!c)return;
        if(c.t==='road'&&(c.dir==='x'||(c.dir==='i')===(a!==0))&&topY(n)>topY(c)+.3&&tunAt(c,a,b))S.push({c,a,b,yR:topY(c),rail:false});
        else if(c.rail&&n.e>1){const q=C[c.i-a]?.[c.j-b];if(q&&(q.rail||q.o?.k==='lm'))S.push({c,a,b,yR:topY(c),rail:true})}});return S};
    const tunBore=n=>{if(!TV)return null;if(n._tb!==undefined)return n._tb;const S=tunSides(n);let R=null;
      if(S.length&&S.length<=2){const thru=S.length===2&&S[0].a===-S[1].a&&S[0].b===-S[1].b&&Math.abs(S[0].yR-S[1].yR)<.01&&S[0].rail===S[1].rail;
        const ok=S.every(q=>topY(n)-.08-q.yR>=(q.rail?.515:.12+TRR)+.03)&&!(()=>{try{return notchOf(n)}catch(e){return null}})();if(ok&&(S.length===1||thru))R={S,thru,L:thru?.5:.62}}
      n._tb=R;return R};
    const tunBoreOf=(n,a,b)=>{const R=tunBore(n);return R&&R.S.some(q=>q.a===a&&q.b===b)?R:null};
    const tunCarve=(n,yT,col)=>{const R=tunBore(n);if(!R)return false;const x0=WX(n.i)+.5,z0=WX(n.j)+.5;
      const fr=q=>{const fx=x0-q.a*.5,fz=z0-q.b*.5;return tFrame(Math.atan2(-q.a,-q.b),fx,q.yR,fz)};
      const holed=(q,o0,o1,f0)=>{const r=(q.rail?.215:TRR)+.004,hs=q.rail?.3:.12,s=new THREE.Shape(),y1=yT-q.yR,yb=-.3-q.yR;s.moveTo(-.5,yb);s.lineTo(.5,yb);s.lineTo(.5,y1);s.lineTo(-.5,y1);s.closePath();
        const h=new THREE.Path(),P=archP(r,hs,-.014);h.moveTo(P[0][0],P[0][1]);P.slice(1).forEach(([u,y])=>h.lineTo(u,y));h.closePath();s.holes.push(h);
        const g=fr(q)(ext(s,o0-(f0||0),o1));tScan(g,'soil');put(g,col);
        /* the floor: the road (asphalt, flush with the road outside) or the ballast and the rails */
        if(!q.rail){const gr=fr(q)(bx(-r,r,-.013,0,o0,o1));tScan(gr,'floor');put(gr,capC(q.c))}else{put(fr(q)(bx(-r,r,-.013,.04,o0,o1)),'#9c968c');[-1,1].forEach(e=>put(fr(q)(bx(e*.07-.006,e*.07+.006,.05,.062,o0,o1)),'#c3c7cd'))}};
      const A=R.S[0];if(R.thru){holed(A,-1,0);return true}
      holed(A,-R.L,0);const y1=yT-A.yR,yb=-.3-A.yR,gb=fr(A)(bx(-.5,.5,yb,y1,-1,-R.L));tScan(gb,'soil');put(gb,col);return true};

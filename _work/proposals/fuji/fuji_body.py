# [fuji] the JavaScript of the proposal, assembled per variant by fix_fuji.py (page=True: every variant in one file, chosen by window.__FJV)

# raceme colours [top, tip]: the open flowers at the top deepest, paling toward the buds at the tip
PURPLE = "[['#6c46bd','#b39be6'],['#8361d0','#c7b4ef']]"   # ノダフジ (Wisteria floribunda), 足利フラワーパーク・亀戸天神
WHITE = "[['#ece6f0','#fbfaf0']]"                       # シロバナフジ (白藤)
PINK = "[['#d1709f','#f2c6dc']]"                        # 紅藤・アケボノフジ (うす紅)
PURPLE8 = "[['#5f30c8','#a382ee'],['#7444d8','#b598f4']]"  # v8: the same two purples a little deeper, so they read from afar


def fjk(v):
    """the per-town settings: grp = the colour groups a plot standard draws from, pick(cc) = the colour group of the trellis plant over field cell cc
    (a plant is one colour; a trellis cell is one plant). 1: all purple. 3: each trellis plant drawn on its own, purple half the time, white or
    pink a quarter each. 4: a natural 藤棚: the town's field cells ranked by a hash of their place, one in five (rounded, from four cells up)
    white, as many pink, the rest purple, so purple is always the most and the white and pink plants stand scattered among them."""
    M = "M:{vertexColors:true,flatShading:true,roughness:.62}"
    one = "cc=>G[Math.floor(rng(cc.i*73+cc.j*151+T.seed)()*G.length)]"
    rank = ("(()=>{const L=T.lay.all.filter(c=>c.fld).map(c=>[rng(c.i*73+c.j*151+T.seed)(),c]).sort((a,b)=>a[0]-b[0]),k=Math.floor((L.length+1)/5),"
            "m=new Map(L.map(([,c],i)=>[c,i<k?W:i<2*k?K:P]));return cc=>m.get(cc)})()")
    pre = "    var FJ_;function FJk(){return FJ_||(FJ_=(()=>{const P=" + (PURPLE8 if v == 8 else PURPLE)
    body = {1: ";return {grp:[P],pick:()=>P,",
            2: ";return {grp:[P],",
            3: ",G=[P,P," + WHITE + "," + PINK + "];return {grp:G,pick:" + one + ",",
            4: ",W=" + WHITE + ",K=" + PINK + ";return {pick:" + rank + ",",
            5: ",W=" + WHITE + ",K=" + PINK + ";return {pick:" + rank + ",",
            6: ",W=" + WHITE + ",K=" + PINK + ";return {pick:" + rank + ",",
            7: ",W=" + WHITE + ",K=" + PINK + ";return {pick:" + rank + ",",
            8: ",W=" + WHITE + ",K=" + PINK + ";return {pick:" + rank + ",",
            'page': ",W=" + WHITE + ",K=" + PINK + ",V=window.__FJV|0,G=V===3?[P,P,W,K]:[P];return {V,grp:G,pick:V>3?" + rank + ":" + one + ","}
    if v == 'page':  # v8's deeper purples
        pre = pre[:-len(PURPLE)] + "window.__FJV===8?" + PURPLE8 + ":" + PURPLE
    return pre + body[v] + M + "}})())}\n"


RAC = r"""    /* [fuji] one raceme (花房) of wisteria, hanging from its top (the origin) down -y, L long, R across at the top: a four-sided spindle and ten
       pea flowers (small faceted octahedra, each turned its own way) spiralling round it, smaller toward the tip; vertex colour from c0 at the top to c1 at the tip */
    function FJrac(L,R,c0,c1,q){const P=[],K=[],A=new THREE.Color(c0),Bc=new THREE.Color(c1),k=new THREE.Color(),tri=(a,b,c)=>{P.push(...a,...b,...c);for(let i=0;i<3;i++)K.push(k.r,k.g,k.b)};
      const top=[0,0,0],tip=[0,-L*.82,0],ring=[0,1,2,3].map(i=>[Math.cos(i*1.5708+.4)*R*.5,-L*.2,Math.sin(i*1.5708+.4)*R*.5]);k.copy(A).lerp(Bc,.35);
      for(let i=0;i<4;i++){const a=ring[i],b=ring[(i+1)%4];tri(top,b,a);tri(a,b,tip)}
      const FC=[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]];
      for(let i=0;i<10;i++){const t=(i+.5)/10,r=R*(.95-t*.75)*.62,an=i*2.4+q()*.5,fx=Math.cos(an)*r,fz=Math.sin(an)*r,fy=-t*L*.9,f=R*(.72-.4*t),ca=Math.cos(an*1.7),sa=Math.sin(an*1.7);k.copy(A).lerp(Bc,Math.pow(t,1.2));
        const V=[[f,0,0],[-f,0,0],[0,f*.7,0],[0,-f*.7,0],[0,0,f],[0,0,-f]].map(([x,y,z])=>[x*ca-z*sa+fx,y+fy,x*sa+z*ca+fz]);FC.forEach(([a,b,c])=>tri(V[a],V[b],V[c]))}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.computeVertexNormals();return g}
"""

SPRAY = r"""    /* [fuji] a spray of three pinnate leaves (each four pairs of leaflets and one at the tip) radiating from a point, drooping a little toward their ends */
    function FJspray(){const P=[],lf=(cx,cy,cz,a,L,W)=>{const ux=Math.cos(a),uz=Math.sin(a),vx=-uz,vz=ux;
        P.push(cx,cy,cz,cx+ux*L*.5+vx*W,cy+.0008,cz+uz*L*.5+vz*W,cx+ux*L,cy-.0016,cz+uz*L,cx,cy,cz,cx+ux*L,cy-.0016,cz+uz*L,cx+ux*L*.5-vx*W,cy+.0008,cz+uz*L*.5-vz*W)};
      for(let m=0;m<3;m++){const a=m*2.094+.3,ux=Math.cos(a),uz=Math.sin(a);for(let p=0;p<4;p++){const d=.016+p*.015,cx=ux*d,cz=uz*d,cy=-d*d*1.6;lf(cx,cy,cz,a+1.05,.024,.0055);lf(cx,cy,cz,a-1.05,.024,.0055)}
        lf(ux*.073,-.0085,uz*.073,a,.026,.006)}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();return g}
"""

# the 藤棚 (v1, v3, v4): one cell of the trellis over a field plot
TRELLIS = r"""    /* [fuji] 藤棚 (after 足利フラワーパークの大藤棚 and 亀戸天神の藤棚): over each field plot a wooden trellis .3 high. Square posts (柱) at ±.3 carry beams along z (梁),
       beams along x (桁) sit on those, and a bamboo lattice (竹, every .2, both ways) lies on top; each layer sinks .004 into the one below, so no two faces share a plane.
       Where the field runs on into a plot at the same level the beams and lattice run on to the plot's edge and meet the next plot's; elsewhere they stop .38 out.
       One twisted trunk per plot rises through the middle hole of the lattice and spreads four branches over it. Racemes hang through the holes of the lattice
       (one plant, one colour) and sprays of fresh leaves lie on top; both are flower instances (FLI), the wood is merged with the town.
       A flight of steps climbing along the plot's edge (stairAt / lsAt of the higher neighbour) takes a strip .27 deep: on that side the trellis stops .16 out,
       its posts and beam .06 inside that */
    function fjSt(cc,a,b){const n=C[cc.i+a]?.[cc.j+b];return !!n&&!!(stairAt(n,-a,-b)||lsAt(n,-a,-b))}
    function fjField(x0,ty,z0,sd,cc){const F=FJk(),q=rng(sd*7+11),lv=topY(cc),on=(a,b)=>{const n=C[cc.i+a]?.[cc.j+b];return !!n&&!!n.fld&&topY(n)===lv},st=(a,b)=>fjSt(cc,a,b),
        xl=on(-1,0)?-.5:st(-1,0)?-.16:-.38,xh=on(1,0)?.5:st(1,0)?.16:.38,zl=on(0,-1)?-.5:st(0,-1)?-.16:-.38,zh=on(0,1)?.5:st(0,1)?.16:.38,
        PX=[xl<-.3?-.3:xl+.06,xh>.3?.3:xh-.06],PZ=[zl<-.3?-.3:zl+.06,zh>.3?.3:zh-.06],H=.3,wood='#7a5c40',bam='#8f7a55',bark='#6e6258',
        bx=(w,h,d,x,y,z,c)=>put(new THREE.BoxGeometry(w,h,d).translate(x0+x,ty+y+h/2,z0+z),c,{roughness:.9}),
        rod=(a,b,r0,r1,yw=0)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),L=A.distanceTo(Bv),g=new THREE.CylinderGeometry(r1,r0,L,6,1,true).rotateY(yw).translate(0,L/2,0);
          g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),Bv.clone().sub(A).normalize()));put(g.translate(x0+A.x,ty+A.y,z0+A.z),bark,{roughness:.95})},
        /* a branch lying on the lattice: a square section rolled so its upper faces lean 24 and 66 deg, clear of the leaflets (15-17) and the pea flowers (31-58) */
        brod=(a,b,r0,r1)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),d=Bv.clone().sub(A).normalize(),w=new THREE.Vector3(0,1,0).addScaledVector(d,-d.y).normalize(),
          sw=new THREE.Vector3().crossVectors(d,w),O=new THREE.Vector3(x0,ty,z0),ring=(C,r)=>[0,1,2,3].map(k=>{const f=-.3665+k*1.5708;return C.clone().add(O).addScaledVector(w,Math.cos(f)*r).addScaledVector(sw,Math.sin(f)*r)}),
          R0=ring(A,r0),R1=ring(Bv,r1),P=[];for(let k=0;k<4;k++){const a0=R0[k],a1=R0[(k+1)%4],b0=R1[k],b1=R1[(k+1)%4];P.push(...a0.toArray(),...a1.toArray(),...b1.toArray(),...a0.toArray(),...b1.toArray(),...b0.toArray())}
          const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();put(g,bark,{roughness:.95})};
      PX.forEach(u=>PZ.forEach(v=>bx(.026,H-.025,.026,u,-.005,v,wood)));
      PX.forEach(u=>bx(.02,.022,zh-zl,u,H-.04,(zl+zh)/2,wood));PZ.forEach(v=>bx(xh-xl,.022,.018,(xl+xh)/2,H-.022,v,wood));
      /* the lattice at ±.1, ±.3 and, toward a same-level neighbour on the -x / -z side, on the shared edge (-.5): that neighbour leaves its +.5 out, so no slat is laid twice; that one stops 35 mm short at each end, clear of a diagonal neighbour's edge lip */
      for(let m=-1;m<4;m++){const u=-.3+m*.2,e=m<0?.07:0;if((m>=0||xl===-.5)&&u>=xl&&u<=xh)bx(.01,.012,zh-zl-e,u,H-.004,(zl+zh)/2,bam);if((m>=0||zl===-.5)&&u>=zl&&u<=zh)bx(xh-xl-e,.008,.008,(xl+xh)/2,H+.004,u,bam)}
      /* the trunk: a flared foot, five twisting lengths up through the middle hole, then four branches lying on the lattice */
      put(new THREE.CylinderGeometry(.019,.032,.03,6,1,true).translate(x0,ty+.011,z0),bark,{roughness:.95});
      {let p=[0,-.004,0];for(let k=1;k<=5;k++){const n=[(q()-.5)*.024,-.004+(H+.022)*k/5,(q()-.5)*.024];rod(p,n,.019-k*.001,.018-k*.001,k*.5236);p=n}
        /* each branch curls one way, .08-.14 rad a length, from the trunk's top: so no two lengths of it run parallel (their faces would share a plane) */
        for(let m=0;m<4;m++){let a=m*1.5708+.785+(q()-.5)*.5,b=[p[0]+Math.cos(a)*.012,p[1],p[2]+Math.sin(a)*.012];const sg=q()<.5?-1:1;for(let k=1;k<=3;k++){if(k>1)a+=sg*(.08+q()*.06);const r=.1*k,n=[p[0]+Math.cos(a)*r,H+.02,p[2]+Math.sin(a)*r];if(n[0]<xl+.04||n[0]>xh-.04||n[2]<zl+.04||n[2]>zh-.04)break;brod(b,n,.009-k*.0012,.008-k*.0012);b=n}}}
      /* four racemes through each hole of the lattice (none in the trunk's), their tops just above the leaves; leaves on top, level
         (leaflets lean 15-17 deg, the pea flowers 31 deg and more, so the two never share a plane), turned on a lattice of yaws (2.6173, 2.2442 per
         leaf across the whole town) chosen so no two overlapping sprays have a leaflet parallel within 3.7 deg; kept .12 in from edges without a field
         neighbour, so they never reach over a terrace or a lip */
      const G=F.pick(cc),ent=(key,mk)=>{let e=FLI.get(key);if(!e){e={parts:mk(),list:[]};FLI.set(key,e)}return e},o=new THREE.Object3D();
      for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let d=0;d<4;d++){const u=-.4+a*.2+(d&1?.045:-.045),v=-.4+b*.2+(d&2?.045:-.045);if(u<xl+.025||u>xh-.025||v<zl+.025||v>zh-.025||(a===2&&b===2)||q()>.95)continue;
        const c=G[Math.floor(q()*G.length)],sh=q()<.5?0:1,e=ent('fjRac|'+c+'|'+sh,()=>[{g:FJrac(sh?.16:.13,.024,c[0],c[1],rng(sh*31+7)),m:mat('#ffffff',F.M)}]),s=.85+q()*.3;
        o.position.set(x0+u,ty+H+.032,z0+v);o.rotation.set((q()-.5)*.16,q()*6.28,(q()-.5)*.16);o.scale.set(s,s*(.8+q()*.45),s);o.updateMatrix();e.list.push(o.matrix.clone())}
      for(let a=0;a<8;a++)for(let b=0;b<8;b++){const ly=(a+2*b)%4,u=-.44+a*.125+(q()-.5)*.07,v=-.44+b*.125+(q()-.5)*.07;if(u<xl+(xl<-.4?.02:.12)||u>xh-(xh>.4?.02:.12)||v<zl+(zl<-.4?.02:.12)||v>zh-(zh>.4?.02:.12))continue;
        const c=q()<.55?'#6fa843':'#8cc05a',e=ent('fjLeaf|'+c,()=>[{g:FJspray(),m:mat(c,{side:THREE.DoubleSide,roughness:.8})}]);
        o.position.set(x0+u,ty+H+.017+ly*.004,z0+v);o.rotation.set(0,(cc.i*8+a)*2.6173+(cc.j*8+b)*2.2442,0);o.scale.setScalar(1.25+q()*.3);o.updateMatrix();e.list.push(o.matrix.clone())}}
"""

# v8: the trellis reads purple from afar (足利フラワーパークの大藤・河内藤園 from above: a roof of lilac and leaf over the beams)
MOUND = r"""    /* [fuji] v8 one mound of the canopy: six beads round its foot (the origin), each a flat faceted octahedron .021-.027 across its middle (petal or
       leaf), four in the plant's colours (top to tip, as its racemes) and two leaf green; each bead leans a tilt of its own (18.5-21.5 and 26.5-29.5 deg:
       clear of the leaflets 15-17, the branches 24 and 66 and the racemes' flowers 31-58, so no two parts share a plane) and turns its own way;
       the lowest point is the foot */
    function FJmound(c,q){const P=[],K=[],A=new THREE.Color(c[0]),Bc=new THREE.Color(c[1]),k=new THREE.Color(),TL=[18.5,26.5,20,28,21.5,29.5],
        FC=[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]];
      for(let i=0;i<6;i++){const an=i*2.39996+q()*.6,r=i?.02+q()*.03:0,f=.021+q()*.006,h=Math.tan(TL[i]*Math.PI/180)/Math.SQRT2,
          cx=Math.cos(an)*r,cz=Math.sin(an)*r,cy=h*f+(1-r/.05)*.01,ya=q()*6.283,ca=Math.cos(ya),sa=Math.sin(ya);
        if(i%3===2)k.set(i>3?'#8cc05a':'#6fa843');else k.copy(A).lerp(Bc,q()*.7);
        const V=[[f,0,0],[-f,0,0],[0,h*f,0],[0,-h*f,0],[0,0,f],[0,0,-f]].map(([x,y,z])=>[x*ca-z*sa+cx,y+cy,x*sa+z*ca+cz]);
        FC.forEach(([a,b,d])=>{P.push(...V[a],...V[b],...V[d]);for(let j=0;j<3;j++)K.push(k.r,k.g,k.b)})}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.computeVertexNormals();return g}
"""
A_RAC = "sh=q()<.5?0:1,e=ent('fjRac|'+c+'|'+sh,()=>[{g:FJrac(sh?.16:.13,"
RAC8 = "sh=(q()<.5?0:1)+({G}ed(u,v)?2:0),e=ent('fjRac|'+c+'|'+sh,()=>[{{g:FJrac([.13,.16,.17,.2][sh],"
A_ED = "st=(a,b)=>fjSt(cc,a,b),"
ED8 = "st=(a,b)=>fjSt(cc,a,b),ed=(u,v)=>xl>-.5&&u<xl+.2||xh<.5&&u>xh-.2||zl>-.5&&v<zl+.2||zh<.5&&v>zh-.2/* [fuji] v8 a hole by an open side: its racemes hang longer */,"
A_CAN = "e.list.push(o.matrix.clone())}}\n"
CAN8 = r"""e.list.push(o.matrix.clone())}}
      /* [fuji] v8 the canopy: a mound on an 8 x 8 grid (.125, jittered) over the lattice, its foot 2 mm over the lattice's top (H+.012); kept .085 in from
         a side without a same-level field neighbour, so it never reaches past the lattice; the racemes by the open sides hang longer ([.17, .2]) */
      {C0}for(let a=0;a<8;a++)for(let b=0;b<8;b++){{const u=-.4375+a*.125+(q()-.5)*.03,v=-.4375+b*.125+(q()-.5)*.03;if(u<xl+(xl<-.4?.02:.085)||u>xh-(xh>.4?.02:.085)||v<zl+(zl<-.4?.02:.085)||v>zh-(zh>.4?.02:.085))continue;
        const c=G[Math.floor(q()*G.length)],n=Math.floor(q()*3),e=ent('fjCan|'+c+'|'+n,()=>[{{g:FJmound(c,rng(n*17+5)),m:mat('#ffffff',F.M)}}]);
        o.position.set(x0+u,ty+H+.014,z0+v);o.rotation.set(0,q()*6.283,0);o.scale.setScalar(.9+q()*.2);o.updateMatrix();e.list.push(o.matrix.clone())}}{C1}}}
"""


def trellis(mode):
    """the trellis fragment: 'v4' as v4-v7 draw it, 'v8' with v8's canopy and longer racemes by the open sides, 'page' both, v8's parts under FJk().V===8"""
    if mode == 'v4':
        return TRELLIS
    t = TRELLIS
    for a, b in ((A_ED, ED8), (A_RAC, RAC8.format(G="F.V===8&&" if mode == 'page' else "")),
                 (A_CAN, CAN8.format(C0="if(F.V===8){" if mode == 'page' else "", C1="}" if mode == 'page' else ""))):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    return MOUND + t


# v2: a field of standards
STDFIELD = r"""    /* [fuji] スタンダード仕立ての藤 (after the standard-trained wisteria of 足利フラワーパーク and garden standards): each field plot grows four standards in a square */
    function fjSt(cc,a,b){const n=C[cc.i+a]?.[cc.j+b];return !!n&&!!(stairAt(n,-a,-b)||lsAt(n,-a,-b))}
    function fjField(x0,ty,z0,sd,cc){/* none on the side of a flight of steps climbing along the plot's edge */
      [[-.19,-.19],[.19,-.19],[-.19,.19],[.19,.19]].forEach(([u,v],m)=>{if(fjSt(cc,Math.sign(u),0)||fjSt(cc,0,Math.sign(v)))return;flower(x0+u,ty,z0+v,'#ffffff',(sd*4+m)*7,'fuji')})}
"""

STANDARD = r"""      if(k==='fuji'){/* [fuji] 藤のスタンダード仕立て: a twisted grey-brown trunk .27 high, an umbrella of seven arms, a crown of fresh pinnate leaves (four pairs and a tip leaflet
           each) following the arms, and twenty-two racemes of pea flowers hanging from under it, deepest at the top and paling toward the tip; one plant, one colour */
        const F=FJk(),G=F.grp[Math.floor(q()*F.grp.length)],h=.27*s,R=.15*s,bark='#6e6258',LO={s:'point',nu:2,nv:1,fold:.1,curl:0,c0:'#4c8a35',c1:'#86c056',cv:'#a8d47e'},armY=r=>h-.012*s*r/R;
        home();let tx=0,tz=0;for(let i=0;i<5;i++){const nx=(q()-.5)*.02,nz=(q()-.5)*.02,A=new THREE.Vector3(tx,i*h/5,tz),Bv=new THREE.Vector3(nx,(i+1)*h/5+.003,nz),L=A.distanceTo(Bv),r=.017-i*.0017,
          g=new THREE.CylinderGeometry(r*.8,r,L,4,1,true).rotateY(i*.7854).translate(0,L/2,0);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UP,Bv.sub(A).normalize()));put(W(g,tx,A.y,tz),bark,{flatShading:false,roughness:.7},false);tx=nx;tz=nz}
        for(let i=0;i<7;i++){const a=rot+i*.8976+(q()-.5)*.3;rodL(tx,h,tz,tx+Math.cos(a)*R*.94,armY(R*.94),tz+Math.sin(a)*R*.94,.0045,bark)}
        for(let i=0;i<26;i++){const a=rot+i*2.39996,r=R*.92*Math.sqrt((i+.5)/26),px=tx+Math.cos(a)*r,pz=tz+Math.sin(a)*r,py=armY(r)+.007*s;
          for(let m=0;m<4;m++){const d=(.008+m*.014)*s,lx=px+Math.cos(a)*d,lz=pz+Math.sin(a)*d,ly=py-d*.2;[1,-1].forEach(sg=>leaf(.029*s,.012*s,-(a+sg*1.05),.1+q()*.15,lx,ly,lz,LO))}
          leaf(.031*s,.013*s,-a,.12,px+Math.cos(a)*.064*s,py-.013*s,pz+Math.sin(a)*.062*s,LO)}
        for(let i=0;i<22;i++){const a=rot+i*2.39996+.3,r=R*(.25+.72*Math.sqrt((i+.5)/22)),c=G[Math.floor(q()*G.length)],g=FJrac((.11+q()*.05)*s,.022*s,c[0],c[1],q);
          g.rotateY(q()*6.28);g.rotateX((q()-.5)*.12);g.translate(x+tx+Math.cos(a)*r,y+armY(r)+.004*s,z+tz+Math.sin(a)*r);put(g,'#ffffff',F.M,false)}
        home();return}
"""

# a plot grows one standard near its middle (the first of its plants), none where a tree stands
PLOT = "if(fk==='fuji'&&!fd{G}){{/* [fuji] a flower plot grows one wisteria standard near its middle, from its first plant; none where something already stands on the plot */const i=Math.floor(x+N/2),j=Math.floor(z+N/2),c=C[i]?.[j];if(!c||c.o||sd!==i*31+j*17)return;const cx=WX(i)+.5,cz=WX(j)+.5;flower(cx+(x-cx)*.25,y,cz+(z-cz)*.25,col,sd-sd%7,'fuji');return}}"
FIELD = "if(fk==='fuji'{G}){{fjField(x0,ty,z0,sd,cc);return}}"

# v4: the wisteria grows only as the 藤棚 over the field; a 藤 town's plots get the flower main plants beside any other 一面 field (flKind -> mkFLS().one)
FLK = "    /* a 藤 town's wisteria grows only as its 藤棚 over the 一面 field: its plots get the flower planted beside any other field, thinned as the wisteria was */\n    function flKind(x,z){if(T.flk&&T.flk!=='fuji'"
FLK_PAGE = "    /* [fuji] v4: a 藤 town's wisteria grows only as its 藤棚 over the 一面 field: its plots get the flower planted beside any other field, thinned as the wisteria was */\n    function flKind(x,z){if(T.flk&&!(T.flk==='fuji'&&FJk().V===4)"

# v5, v7: a flower plot of a 藤 town grows clipped azalea mounds (つつじの刈り込み, the town's own round hedge bushes, green, no flowers) at the spots main's
# wisteria saplings stood (flower() keeps them: the same seeds, the same thinning), one mound each
SHRUB = r"""    /* [fuji] つつじの刈り込み (after the gardens round a 藤棚, 亀戸天神 / 足利: the clipped azaleas are green when the wisteria flowers, so the wisteria is
       the only colour): a low round clipped mound, .1-.15 across, turned its own way, standing where the plot's plant stood; none on the side of a flight
       of steps climbing along the plot's edge (it would reach into the steps) */
    function fjShrub(x,y,z,sd){const i=Math.floor(x+N/2),j=Math.floor(z+N/2),c=C[i]?.[j],u=x-WX(i)-.5,v=z-WX(j)-.5;
      if(c&&[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>fjSt(c,a,b)&&a*u+b*v>.16))return;
      const q=rng(sd*7+3),L=.1+Math.floor(q()*3)*.025,g=hedgeM(L,.06+L*.15,L*.9,false,'round').geometry.clone();g.rotateY(q()*6.283);put(g.translate(x,y,z),'#ffffff',{vertexColors:true,flatShading:true,roughness:.9})}
"""
A_SHRUB = "sd%7>2)return;"
SHRUB_CALL = "if(fk==='fuji'&&!fd{G}){{fjShrub(x,y,z,sd);return}}"

# v6: a 藤 town's flower plots are lawn like any other open grass plot (two tufts)
A_PLOTB = "      else if(c.flw&&!T.wfield){"
PLOTB = "      else if(c.flw&&!T.wfield&&{G}){{"

# v7: also no tree in blossom: when the wisteria flowers (late April - May) the cherries are 葉桜, so in a 藤 town the spring trees that would be pink are in
# leaf: the town's own trees (tree(): LEAF.春's two pinks become its two greens) and the landmarks' trees (treeM: any pink crown becomes the landmarks' green; the two parks' own crowns: their green)
A_SEAS0 = "  let WINTER=false,SEASON='春';"
SEAS0 = "  let WINTER=false,SEASON='春',FJHZ=false/* [fuji] a 藤 town: its trees are 葉桜 */;"
A_SEAS1 = "WINTER=winter;SEASON=T.season;"
SEAS1 = "WINTER=winter;SEASON=T.season;FJHZ=T.flk==='fuji'{G};"
A_TREEM = "  const treeM=(...a)=>{const t=treeM0(...a);"
TREEM = "  const treeM=(...a)=>{if(FJHZ&&a[0]){const c=new THREE.Color(a[0]);if(c.r>c.g+.12&&c.b>c.g)a[0]='#5aa35a'}const t=treeM0(...a);"
A_TREE = "    function tree(t,x,y,z,sd){"
TREE = "    function tree(t,x,y,z,sd){if(FJHZ&&(t.col===LEAF.春[0]||t.col===LEAF.春[1]))t={...t,col:LEAF.春[t.col===LEAF.春[0]?2:3]};"
# and the two park landmarks that draw their own crowns (not by treeM): their spring pink falls through to their green
A_PCROWN = "PC.crown=T.season==='秋'?'#e39a3e':T.season==='春'?PC.crownSp:"
PCROWN = "PC.crown=T.season==='秋'?'#e39a3e':T.season==='春'&&!FJHZ?PC.crownSp:"
A_CROWN = "const crown=T.season==='秋'?'#e39a3e':T.season==='春'?'#f39fbe':"
CROWN = "const crown=T.season==='秋'?'#e39a3e':T.season==='春'&&!FJHZ?'#f39fbe':"

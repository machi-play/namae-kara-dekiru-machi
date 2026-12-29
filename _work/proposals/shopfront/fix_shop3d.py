#!/usr/bin/env python3
"""Shop rooms you can see into (b_shop, the shops on the ground floor of the flats), layered on fix_shopnight.py's variant B
(the user's 「どれも画像で2次元で貼っただけのように見える。作り直しだね」 about variants A, D, E, F, G: their goods stood in a strip a few hundredths deep behind the glass).
Opening is variant B's: by day and at dusk the shop is open; at night a grey ribbed roll shutter is down and no light is left on; the awning stays; the blank sign board is gone.
What is new: the building's ground floor is hollowed out behind the shop front (a room about two thirds of a storey deep), and the room is built in 3D:
floor, back wall, side walls and ceiling; shelves, tables and a counter as boxes with thickness standing at different depths; goods as small meshes;
pendant lamps whose light is baked into the vertex colours (bright near the lamps and toward the front, darker at the back and near the floor).
All of a town's rooms are one batch with one material that shows only its baked light (dusk full, day dimmer); no real lights are added.
The glass is the open front's clear pane at dusk and the day glass made half see-through by day.
  H  雑貨屋さん  shelves of jars, boxes and little pots along the back wall, a low table of goods in front, a counter at the back
  I  パン屋さん  a wooden rack of baskets and loaves at the back, a table of trays of bread in front, a counter at the back
  J  花屋さん    stands stepping up toward the back with zinc and plastic buckets of cut flowers (roses, tulips, gerberas, summer sunflowers, baby's breath on green stems and leaves),
               a row of buckets and potted plants on the floor in front, an open lit flower cooler at the back
  K  本屋さん    bookcases along the back and side walls full of spines, a flat table (平台) of books in piles in front, a counter at the back
  L  いろいろ    each shop is one of H, I, J, K by its seed
usage: fix_shop3d.py --variant H|I|J|K|L --src IN -o OUT  |  --check --src IN"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
KINDS={'H':"'zakka'",'I':"'pan'",'J':"'hana'",'K':"'hon'",'L':"['zakka','pan','hana','hon'][Math.floor(q()*4)]"}

# 1. the room builder, before building()
A0="    function building(o,c,x0,ty,z0){"
ROOM=r"""    /* [shop3d] a ground-floor shop's room behind its glass (b_shop; open by day and at dusk, its shutter down at night when no room is built).
       building() hollows the ground floor behind the shop front; this lines the hollow (floor, back wall, side walls, ceiling, all facing in) and fills it with the kind's fittings and goods,
       in the shop's own frame: x across, y up from the floor, z out of the front (the front is z=0, the back wall z=-D, the ceiling y=H). Everything stays inside that box.
       No real light: each vertex carries its colour already lit by the room's pendant lamps (brighter near a lamp and toward the front, darker at the back and low down; tops brighter than fronts, fronts than sides),
       and the material shows only that (emissive x E: full at dusk, dimmer by day), so the street's sun, lamps and shadows never reach inside. One batch and one material for all of a town's rooms */
    function SHOPSH(sh){sh.fragmentShader=sh.fragmentShader.replace('#include <opaque_fragment>','outgoingLight=totalEmissiveRadiance*vColor.rgb;\n#include <opaque_fragment>')}
    function shopRoom(kind,q,fx,fz,th,y0,hx,D,H,E){
      const P=[],CL=[],K={zakka:['#a77c55','#efe4d2','#ffe9c8','#7a5434'],pan:['#b98a5e','#f3e3c6','#ffdcae','#7a5434'],hana:['#9a9f9c','#e4ece6','#f4f7ff','#cfc3ae'],hon:['#7e5f42','#eadcc0','#ffe2bc','#5a3a26']}[kind],
        LC=new THREE.Color(K[2]),zb=-D,WD=K[3],pick=A=>A[Math.floor(q()*A.length)],
        LS=[[-(hx+.09)/2,H-.075,-D*.5],[(hx+.09)/2,H-.075,-D*.5]].concat(kind==='hana'?[]:[[0,H-.075,zb+.075]]),
        lv=(x,y,z,n)=>{let v=.16+.18*(1+z/D);LS.forEach(([a,b,c])=>{v+=.8*Math.exp(-((x-a)**2+(y-b)**2+(z-c)**2)/.02)});v*=.62+.38*Math.min(1,y/.1);
          return Math.min(1.35,v*(n[1]>.5?1:n[1]<-.5?.58:n[2]>.5?.84:n[2]<-.5?.6:.7))},
        vx=(p,n,c,s)=>{P.push(p[0],p[1],p[2]);const k=s||lv(p[0],p[1],p[2],n);CL.push(c.r*(s?1:LC.r)*k,c.g*(s?1:LC.g)*k,c.b*(s?1:LC.b)*k)},
        quad=(a,b,c,d,n,col,s)=>[a,b,c,a,c,d].forEach(p=>vx(p,n,col,s)),
        /* a flat face split into nu x nv quads (o its corner, U and V its edges, counter-clockwise seen from n) */
        gq=(o,U,V,nu,nv,n,hex)=>{const col=new THREE.Color(hex),pt=(i,j)=>[0,1,2].map(k=>o[k]+U[k]*i/nu+V[k]*j/nv);
          for(let i=0;i<nu;i++)for(let j=0;j<nv;j++)quad(pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),n,col)},
        /* a box; f: the faces drawn (t top, b bottom, f front, k back, l left, r right) */
        bx=(x0,x1,y0,y1,z0,z1,hex,f='tflr',s=0)=>{const c=new THREE.Color(hex);
          if(f.includes('t'))quad([x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[x0,y1,z0],[0,1,0],c,s);if(f.includes('b'))quad([x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1],[0,-1,0],c,s);
          if(f.includes('f'))quad([x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1],[0,0,1],c,s);if(f.includes('k'))quad([x1,y0,z0],[x0,y0,z0],[x0,y1,z0],[x1,y1,z0],[0,0,-1],c,s);
          if(f.includes('l'))quad([x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0],[-1,0,0],c,s);if(f.includes('r'))quad([x1,y0,z1],[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[1,0,0],c,s)},
        /* a small mesh (sphere, cylinder, icosahedron) placed at x,y,z */
        gm=(g,hex,x,y,z,s=0)=>{g=g.index?g.toNonIndexed():g;g.translate(x,y,z);const c=new THREE.Color(hex),p=g.attributes.position.array,nm=g.attributes.normal.array;
          for(let i=0;i<p.length;i+=3)vx([p[i],p[i+1],p[i+2]],[nm[i],nm[i+1],nm[i+2]],c,s)},
        cy=(rt,rb,h,x,y,z,hex)=>gm(new THREE.CylinderGeometry(rt,rb,h,8),hex,x,y+h/2,z),
        ico=(r,sy,x,y,z,hex)=>gm(new THREE.IcosahedronGeometry(r,0).scale(1,sy,1),hex,x,y,z),
        /* a loaf: a squashed sphere resting on y (sunk a quarter of its height so it sits, never floats) */
        bun=(x,y,z,r,sx,sz,hex)=>gm(new THREE.SphereGeometry(r,7,4).scale(sx,.62,sz),hex,x,y+r*.62*.75,z),
        /* goods along a run [a,b] across (put(u,w) draws one of width w at u and returns false when it does not fit) */
        run=(a,b,gap,put)=>{for(let u=a+gap*q();;){const w=put(u);if(!w||u+w>b)break;u+=w+gap*(.4+q())}};
      /* the room */
      gq([-hx,.003,0],[2*hx,0,0],[0,0,zb],8,3,[0,1,0],K[0]);gq([-hx,.003,zb],[2*hx,0,0],[0,H-.003,0],8,4,[0,0,1],K[1]);gq([-hx,H,zb],[2*hx,0,0],[0,0,-zb],6,2,[0,-1,0],mix(K[1],'#ffffff',.4));
      gq([-hx,.003,0],[0,0,zb],[0,H-.003,0],3,4,[1,0,0],K[1]);gq([hx,.003,zb],[0,0,-zb],[0,H-.003,0],3,4,[-1,0,0],K[1]);
      bx(-hx,hx,.003,.012,zb,zb+.002,mix(K[1],'#000000',.35),'tf');/* the skirting along the back */
      /* the pendant lamps: a cord, a shade and a bulb that glows */
      LS.forEach(([a,b,c])=>{bx(a-.0012,a+.0012,b+.01,H,c-.0012,c+.0012,'#2b2b2b','flrk');gm(new THREE.CylinderGeometry(.008,.02,.018,8),kind==='hana'?'#e9edf0':'#c99a4e',a,b+.009,c);gm(new THREE.SphereGeometry(.008,6,4),'#fff6e0',a,b-.002,c,1.7)});
      /* a bucket of cut flowers (花屋, after the buckets on a street florist's ひな壇 and the town's own florist): a zinc or dark plastic bucket, the cut stems packed in its mouth,
         green stems flaring a little out of it, a few leaves at the rim, and small heads of one kind and colour at different heights (k: its size).
         Kinds: roses, tulips (winter and spring), gerberas, sunflowers (summer), baby's breath; ks: the kinds it may be */
      const V3=(x,y,z)=>new THREE.Vector3(x,y,z),UPV=V3(0,1,0),SG='#4f7f3a',LF=['#4f8a3e','#3f7a3a','#5f9a4a'],
        rod=(A,Bv,r,hex)=>{const d=Bv.clone().sub(A),g=new THREE.CylinderGeometry(r,r,d.length(),3,1,true);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UPV,d.normalize()));gm(g,hex,(A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)},
        /* a leaf from x,y,z out along angle an, rising at tilt */
        leaf=(x,y,z,an,len,wd,tilt,hex)=>gm(new THREE.SphereGeometry(1,5,3).scale(len/2,wd*.22,wd/2).translate(len/2,0,0).rotateZ(tilt).rotateY(-an),hex,x,y,z),
        FK={rose:['#c41e3a','#f2a0b4','#f8f1e4','#f4a882','#e0506a'],tulip:['#f48fb1','#f7d038','#d8283c','#fbf6ea','#ff8a3d'],gerb:['#ff7a2a','#f6c431','#f06a8a','#e8343c'],sun:['#f7c82c'],kasu:['#f6f6f0']},
        KS=SEASON==='夏'?['rose','gerb','sun','kasu','rose']:SEASON==='冬'||SEASON==='春'?['rose','tulip','gerb','kasu','tulip']:['rose','gerb','kasu','rose','tulip'],
        bunch=(x,y,z,k,bk,ks=KS)=>{const f=pick(ks),cl=pick(FK[f]),hb=.026*k,rim=y+hb,n={rose:10,tulip:9,gerb:7,sun:4,kasu:20}[f],sp=(f==='kasu'?.016:f==='sun'?.013:.0115)*k,top=y+(f==='sun'?.072:f==='tulip'?.06:.054)*k;
          cy(.0125*k,.0105*k,hb,x,y,z,bk);cy(.0108*k,.0108*k,.0012,x,rim-.0008,z,'#33452c');
          for(let i=0;i<5;i++){const an=i*2.5+q();leaf(x+Math.cos(an)*.004*k,rim+(i%2)*.008*k,z+Math.sin(an)*.004*k,an,.013*k,.006*k,.5+q()*.4,pick(LF))}
          for(let i=0;i<n;i++){const an=i*2.4+q()*.6,t=Math.sqrt((i+.5)/n),rr=sp*t,px=x+Math.cos(an)*rr,pz=z+Math.sin(an)*rr,py=top-.012*k*t*t-q()*.006*k,H0=V3(px,py,pz),c=i%3===1?mix(cl,'#ffffff',.18):cl;
            rod(V3(x+Math.cos(an)*rr*.3,rim,z+Math.sin(an)*rr*.3),H0,f==='kasu'?.0005:.0007,SG);
            if(f==='rose')gm(new THREE.SphereGeometry(.0042*k,5,3).scale(1,.85,1),c,px,py+.0033*k,pz);
            else if(f==='tulip')gm(new THREE.SphereGeometry(.0036*k,5,3).scale(.85,1.35,.85),c,px,py+.0048*k,pz);
            else if(f==='kasu')gm(new THREE.OctahedronGeometry(.0019*k),c,px,py+.0015*k,pz);
            else{/* a gerbera or sunflower: a flat disc of petals turned up and a little out toward the street, a dark eye */
              const R=(f==='sun'?.0072:.0052)*k,d=V3(px-x,0,pz-z).multiplyScalar(18/k).add(V3(0,1,.55)).normalize(),Q=new THREE.Quaternion().setFromUnitVectors(UPV,d),e=H0.clone().addScaledVector(d,.0013);
              gm(new THREE.CylinderGeometry(R,R*.8,.0012,9).applyQuaternion(Q),c,px,py,pz);gm(new THREE.SphereGeometry(R*.38,5,3).scale(1,.5,1).applyQuaternion(Q),f==='sun'?'#6b3f1f':'#5a4a2a',e.x,e.y,e.z)}}
          if(f==='tulip')[0,1].forEach(i=>leaf(x,rim,z,i*3.14+q(),.03*k,.006*k,1.1,pick(LF)))},
        /* a potted plant (花屋 floor): a clay pot of leaves */
        plant=(x,y,z)=>{cy(.012,.0092,.02,x,y,z,'#c0623a');cy(.0105,.0105,.0012,x,y+.0192,z,'#5a4030');for(let i=0;i<7;i++)leaf(x,y+.021+i*.003,z,i*2.4+q()*.4,.02,.008,.25+i*.09,pick(LF))};
      /* the flower cooler at the back (花屋), open at the front and lit from inside, small buckets on its shelves */
      if(kind==='hana'){const W='#f2f2f0';[-1,1].forEach(e=>bx(e<0?-.07:.064,e<0?-.064:.07,.003,.235,zb+.001,zb+.05,W));bx(-.07,.07,.225,.235,zb+.001,zb+.05,W,'tfb');bx(-.064,.064,.003,.03,zb+.001,zb+.05,W,'tf');
        bx(-.064,.064,.03,.225,zb+.001,zb+.002,'#eaf6ff','f',1.05);[.1,.165].forEach(y=>bx(-.064,.064,y-.004,y,zb+.002,zb+.048,'#dfe6ea','tfb'));[.03,.1,.165].forEach(y=>[-.04,0,.04].forEach(x=>bunch(x,y,zb+.026,.7,'#aab3b8',['rose','rose','kasu','gerb'])))}
      /* the counter at the back, seen through the door */
      if(kind!=='hana'){bx(-.075,.075,.003,.094,zb+.001,zb+.046,WD);bx(-.08,.08,.094,.1,zb+.001,zb+.05,mix(WD,'#ffffff',.2));bx(-.02,.018,.1,.118,zb+.012,zb+.034,'#3a3d42');bx(.03,.06,.1,.112,zb+.01,zb+.032,kind==='pan'?'#d8b07a':'#e9e2d2')}
      [-1,1].forEach(s=>{const a=.095,b=hx-.006,X=(u0,u1)=>s<0?[-u1,-u0]:[u0,u1],B=(u0,u1,y0,y1,z0,z1,c,f)=>{const [p,r]=X(u0,u1);bx(p,r,y0,y1,z0,z1,c,f)},
        /* shelving against the back wall: end boards, a kick at the floor, boards at ys; returns the board tops */
        shelves=(dp,ys,top)=>{B(a,a+.006,.003,top,zb+.001,zb+dp,WD);B(b-.006,b,.003,top,zb+.001,zb+dp,WD);B(a+.006,b-.006,.003,.012,zb+.001,zb+dp,WD,'tf');
          ys.forEach(y=>B(a+.006,b-.006,y-.005,y,zb+.001,zb+dp,WD,'tfb'));return [.012,...ys]},
        /* a low table in front: top and four legs */
        table=(u0,u1,z0,z1,y,c)=>{B(u0,u1,y-.006,y,z0,z1,c,'tflrb');[[u0+.004,z0+.004],[u1-.009,z0+.004],[u0+.004,z1-.009],[u1-.009,z1-.009]].forEach(([u,z])=>B(u,u+.005,.003,y-.006,z,z+.005,c,'fklr'))},
        xu=u=>s*u;
      if(kind==='zakka'){const ys=shelves(.034,[.056,.1,.144,.188],.226),G=['#c9e3e0','#f1d27a','#e8a3a0','#a9c7e8','#d8e8b0','#f4efe4','#c7a0c9'];
        B(a+.006,b-.006,.22,.226,zb+.001,zb+.034,WD,'tfb');
        ys.slice(0,4).forEach((y,i)=>{const hm=.034;run(a+.008,b-.008,.004,u=>{const t=q(),z=zb+.017;
          if(t<.4){const r=.006+q()*.003,h=.012+q()*Math.min(.014,hm-.012);if(u+2*r>b-.008)return 0;cy(r,r,h,xu(u+r),y,z,pick(G));cy(r*.8,r*.8,.003,xu(u+r),y+h,z,'#b08a5a');return 2*r}
          if(t<.75){const w=.01+q()*.008,h=.01+q()*Math.min(.018,hm-.01),d=.014+q()*.01;if(u+w>b-.008)return 0;B(u,u+w,y,y+h,z-d/2,z+d/2,pick(G));return w}
          if(u+.02>b-.008)return 0;cy(.007,.006,.011,xu(u+.01),y,z,'#c0704a');ico(.01,.9,xu(u+.01),y+.018,z,pick(['#5f9a4a','#3f7a3a']));return .02})});
        const z0=-D*.58,z1=-D*.27;table(a+.012,b-.03,z0,z1,.072,'#8a6440');
        run(a+.02,b-.04,.008,u=>{const t=q(),z=(z0+z1)/2+(q()-.5)*.01;if(t<.4){if(u+.024>b-.04)return 0;cy(.012,.007,.008,xu(u+.012),.072,z,pick(G));return .024}
          if(t<.7){const w=.018+q()*.01;if(u+w>b-.04)return 0;for(let k=0,n=1+Math.floor(q()*3);k<n;k++)B(u+k*.001,u+w-k*.001,.072+k*.005,.072+k*.005+.005,z-.009,z+.009,pick(G));return w}
          if(u+.012>b-.04)return 0;cy(.006,.006,.022,xu(u+.006),.072,z,pick(G));return .012})}
      else if(kind==='pan'){const ys=shelves(.04,[.064,.116,.168],.21),BR=['#c07a32','#9a5a26','#d89a48','#e0b060','#b8692a'],WK='#c99a5a';
        B(a+.006,b-.006,.204,.21,zb+.001,zb+.04,WD,'tfb');
        ys.forEach((y,i)=>{const z=zb+.02;run(a+.008,b-.008,.004,u=>{if(i===0||q()<.55){const w=.03+q()*.014;if(u+w>b-.008)return 0;B(u,u+w,y,y+.01,z-.015,z+.015,WK,'tflr');
            for(let k=0,n=w>.038?3:2;k<n;k++)bun(xu(u+w*(k+.5)/n),y+.006,z+(k%2?.004:-.003),.008+q()*.002,1+q()*.25,1,pick(BR));return w}
          const r=.007+q()*.002,sx=2.2+q()*.6;if(u+2*r*sx>b-.008)return 0;bun(xu(u+r*sx),y,z,r,sx,1,pick(BR));return 2*r*sx})});
        const z0=-D*.6,z1=-D*.24;table(a+.012,b-.03,z0,z1,.084,'#8a6440');B(a+.03,b-.05,.084,.1,z0+.004,z0+.034,'#8a6440','tflr');
        [[.084,z1-.034,z1-.004,a+.02,b-.042],[.1,z0+.006,z0+.032,a+.032,b-.052]].forEach(([y,za,zc,u0,u1])=>run(u0,u1,.006,u=>{const w=.036+q()*.012;if(u+w>u1)return 0;B(u,u+w,y,y+.003,za,zc,pick(['#6b6f75','#efe3cf']),'tflr');
          const n=w>.042?3:2,r=.008+q()*.002,c=pick(BR);for(let k=0;k<n;k++)bun(xu(u+w*(k+.5)/n),y+.003,(za+zc)/2,r,1+q()*.2,1,c);B(u+w/2-.005,u+w/2+.005,y+.003,y+.01,zc-.001,zc,'#ffffff','f');return w}))}
      else if(kind==='hana'){const ST=WD;
        [[.09,zb+.001,zb+.23*D],[.055,zb+.23*D,zb+.46*D],[.02,zb+.46*D,zb+.69*D]].forEach(([ht,z0,z1],ti)=>{B(a,b,.003,ht,z0,z1,ST,'tflr');const n=Math.max(2,Math.floor((b-a)/.034)),sp=(b-a)/n;
          for(let i=0;i<n;i++)bunch(xu(a+sp*(i+.5)+(q()-.5)*.004),ht,(z0+z1)/2,1,ti%2?'#2f3438':'#aab3b8')});
        /* a front row on the floor: buckets and a few potted plants */
        {const n=Math.max(2,Math.floor((b-a-.02)/.036)),sp=(b-a-.02)/n;for(let i=0;i<n;i++){const u=xu(a+.01+sp*(i+.5));q()<.3?plant(u,.003,-.03):bunch(u,.003,-.03,1,'#aab3b8')}}}
      else{const ys=shelves(.032,[.058,.104,.15,.196],.24),BK=['#8e2f2c','#2f5d40','#c49a3a','#e2d6bb','#7b4a2b','#a8503a','#3e6b6b','#d9b45a','#5b3a2e','#b9c4a8','#2e3f6e'];
        B(a+.006,b-.006,.234,.24,zb+.001,zb+.032,WD,'tfb');
        const spines=(y,g,u0,u1,put)=>run(u0,u1,.0004,u=>{if(q()<.05)return .006;const w=.0035+q()*.004,h=Math.min(g-.004,.026+q()*.014);if(u+w>u1)return 0;put(u,w,h,pick(BK));return w});
        ys.forEach((y,i)=>{if(i<4)spines(y,ys[i+1]-.005-y,a+.007,b-.007,(u,w,h,c)=>B(u,u+w,y,y+h,zb+.004,zb+.004+.022+q()*.004,c,'tflr'))});
        /* a bookcase along the side wall, its books facing into the room */
        {const x1=hx,x0=hx-.03,z0=zb+.034,z1=-.03,S=(u0,u1,y0,y1,za,zc,c,f)=>bx(s<0?-u1:u0,s<0?-u0:u1,y0,y1,za,zc,c,f),fi=s<0?'r':'l';
          S(x0,x1,.003,.24,z1-.006,z1,WD,'tf'+fi);S(x0,x1,.003,.012,z0,z1-.006,WD,'t'+fi);[...ys.slice(1),.24].forEach(y=>S(x0,x1,y-.005,y,z0,z1-.006,WD,'tb'+fi));
          ys.forEach((y,i)=>{if(i<4)run(z0+.002,z1-.008,.0004,z=>{if(q()<.05)return .006;const w=.0035+q()*.004,h=Math.min(ys[i+1]-.009-y,.026+q()*.014);if(z+w>z1-.008)return 0;S(x1-.026+q()*.003,x1-.001,y,y+h,z,z+w,pick(BK),'tfk'+fi);return w})})}
        const z0=-D*.56,z1=-D*.22;table(a+.012,b-.045,z0,z1,.07,'#8a6440');
        run(a+.018,b-.05,.008,u=>{const w=.024+q()*.01;if(u+w>b-.05)return 0;[z0+.005,(z0+z1)/2+.002].forEach(za=>{for(let k=0,n=1+Math.floor(q()*4);k<n;k++)B(u+(q()-.5)*.002,u+w+(q()-.5)*.002,.07+k*.005,.07+k*.005+.005,za,za+.026,pick(BK))});return w})}});
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(CL,3));
      put(g.rotateY(th).translate(fx,y0,fz),'#000000',{vertexColors:true,emissive:'#ffffff',emissiveIntensity:E,roughness:1,name:'shopIn',onBeforeCompile:SHOPSH},false,false)}
"""

# 2. the ground floor is hollowed behind the shop front (by day and at dusk): the storeys above stand on the back of the ground floor and on two piers at the sides
A1="box(w+.05,.06,d+.05,x0,ty,z0,stone);box(w,h,d,x0,y0,z0,o.wall);\n      const door=doorOf(c),WS=wnHouse(o);"
CARVE="""box(w+.05,.06,d+.05,x0,ty,z0,stone);
      const door=doorOf(c),WS=wnHouse(o);
      /* [shop3d] an open shop (by day and at dusk) has a room behind its front: the ground floor is hollowed RD deep and RW either side of the middle, up to RH; the floors above stand on the rest of it.
         At night the shutter is down and the building is one block, as before */
      const SR=o.shop&&!night?{RH:.275,RD:Math.min(.2,(door[0]?w:d)*.3),RW:Math.min(w*.41+.004,(door[0]?d:w)/2-.03)}:null;
      if(SR){const n=door,hd=n[0]?w/2:d/2,hw=n[0]?d/2:w/2,{RH,RD,RW}=SR,P=(bw,bd,u,out)=>{const px=x0+n[0]*(hd+out)-n[1]*u,pz=z0+n[1]*(hd+out)+n[0]*u;box(n[0]?bd:bw,RH,n[0]?bw:bd,px,y0,pz,o.wall)};
        box(w,h-RH,d,x0,y0+RH,z0,o.wall);P(2*hw,2*hd-RD,0,-(2*hd+RD)/2);[-1,1].forEach(s=>P(hw-RW,RD,s*(hw+RW)/2,-RD/2))}
      else box(w,h,d,x0,y0,z0,o.wall);"""

# 3. the shop front (frame, riser, glass, mullions, door, handles, mat) and 4. the blank sign board over the awning
A2=("""          const SB=(bw,bh,bd,uu,out,yy,c,op={})=>{const [qx,qz]=at(uu,out);box(bw,bh,bd,qx,yy,qz,c,op,ry,false)},mt='#3a3f46',W8=w*.82,gl=lit?winLit:mix(glass,'#ffffff',.25),ge=lit?emis:{roughness:.2};
          SB(W8+.02,.29,.02,0,.008,y0-.005,mt);SB(W8,.045,.024,0,.012,y0,mix(stone,'#000000',.1));
          SB(W8-.02,.21,.022,0,.012,y0+.05,gl,ge);
          const nm=Math.max(2,Math.round(W8/.16));for(let m=1;m<nm;m++){const uu=-W8/2+m*W8/nm;if(Math.abs(uu)<.1)continue;SB(.012,.21,.03,uu,.016,y0+.05,mt)}
          SB(.18,.27,.03,0,.016,y0,mt);SB(.14,.25,.03,0,.02,y0+.005,lit?mix(winLit,'#ffffff',.2):mix(glass,'#ffffff',.4),ge);SB(.008,.25,.034,0,.022,y0+.005,mt);
          [-1,1].forEach(e=>SB(.008,.09,.012,e*.022,.04,y0+.09,'#c9ccd1',{metalness:.7,roughness:.3}));
          SB(.24,.008,.1,0,.05,ty+.055,'#5a4a3e');let [px,pz]=at(0,.012);
""")
A3="          [px,pz]=at(0,.012);box(w*.6,.08,.02,px,y0+.31,pz,mix(o.aw,'#ffffff',.7),{},ry,false)}});"
FRONT="""          const SB=(bw,bh,bd,uu,out,yy,c,op={})=>{const [qx,qz]=at(uu,out);box(bw,bh,bd,qx,yy,qz,c,op,ry,false)},mt='#3a3f46',W8=w*.82,h8=W8/2,rs=mix(stone,'#000000',.1);
          if(night){/* [shopnight] night: the shop has closed. Its grey ribbed roll shutter is down from the box under the awning to the plinth, between two guide rails; no light is left on */
            SB(W8+.004,.258,.004,0,.021,y0+.012,'#b9bdc3');for(let y=.024;y<.265;y+=.02)SB(W8,.005,.002,0,.024,y0+y,'#d3d6da');
            SB(W8+.004,.012,.005,0,.0215,y0,'#8b9096');[-1,1].forEach(s=>SB(.01,.27,.0245,s*(h8+.003),.01225,y0,'#8b9096'));SB(W8+.018,.028,.034,0,.017,y0+.27,'#9aa0a6')}
          else{/* [shop3d] open: the frame is a ring round the glass and the door, the room shows through (clear glass at dusk, half see-through day glass by day) */
            [-1,1].forEach(s=>{SB(.02,.29,.02,s*h8,.008,y0-.005,mt);SB(h8-.08,.045,.024,s*(h8+.08)/2,.012,y0,rs);SB(.02,.27,.03,s*.08,.016,y0,mt)});
            SB(W8-.02,.025,.02,0,.008,y0+.26,mt);SB(.14,.015,.03,0,.016,y0+.255,mt);SB(.14,.005,.03,0,.016,y0,mt);
            {const nm=Math.max(2,Math.round(W8/.16));for(let m=1;m<nm;m++){const uu=-h8+m*W8/nm;if(Math.abs(uu)<.1)continue;SB(.012,.215,.014,uu,.024,y0+.045,mt)}}
            const gc=lit?'#cfe0ee':mix(glass,'#ffffff',.25),gz=lit?{transparent:true,opacity:.14,roughness:.08}:{transparent:true,opacity:.5,roughness:.2};
            [-1,1].forEach(s=>SB(h8-.085,.217,.006,s*(h8+.075)/2,.02,y0+.045,gc,gz));SB(.14,.25,.004,0,.033,y0+.005,gc,gz);SB(.008,.25,.022,0,.028,y0+.005,mt);
            {const q=rng(o.ws^0x5a3e),[fx,fz]=at(0,0);shopRoom(KIND,q,fx,fz,Math.atan2(n[0],n[1]),y0,SR.RW-.004,SR.RD-.004,SR.RH-.004,lit?1.15:.55)}
            [-1,1].forEach(e=>SB(.008,.09,.012,e*.022,.04,y0+.09,'#c9ccd1',{metalness:.7,roughness:.3}));
            SB(.24,.008,.1,0,.05,ty+.055,'#5a4a3e')}
"""
def apply(t,v):
    for a in (A0,A1,A2,A3):
        if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a[:60]))
    t=t.replace(A0,ROOM+A0).replace(A1,CARVE).replace(A2,FRONT.replace('KIND',KINDS[v]))
    return t.replace(A3,"          }});")  # the blank sign board over the awning is dropped (later_list 293)
p=argparse.ArgumentParser();p.add_argument('--variant',default='L',choices=list(KINDS));p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in KINDS];print('check ok');sys.exit()
if not a.o: sys.exit('refusing: give -o')
if os.path.realpath(a.o).startswith('/home/user/name-town'): sys.exit('refusing to write under /home/user/name-town')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

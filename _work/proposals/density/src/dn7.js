/* [density] 7 空き地に中身（作り込み）: what an open lot holds, each item after a real kind of Japanese neighbourhood plot, drawn in the lot's own frame
       (t toward its street or path, toward the house for a yard; s across). Sizes are those of the town's people (16 cm) and doors (33 cm): 1 = 10 m.
       Benches are meshes of their own that keep no snow (benchG); the rest joins the town's colour batches, so snow settles on it
       as on everything else. No plant is drawn. */
let DNTX=null;
const @@NAME@@=(c,x0,ty,z0)=>{const u=c.use;if(!u)return false;if(DNDOOR.has(c)){c.useOff=1;return false}
  const [fa,fb]=u.f,ry=Math.atan2(fa,fb),q=rng(u.sd),
    W=(s,t)=>[x0+fb*s+fa*t,z0-fa*s+fb*t],
    at=(g,s,y,t,r=0)=>{if(r)g.rotateY(r);g.rotateY(ry);const [x,z]=W(s,t);g.translate(x,ty+y,z);return g},
    Bx=(w,h,d,s,y,t,col,cast=true)=>put(at(new THREE.BoxGeometry(w,h,d).translate(0,h/2,0),s,y,t),col,{},cast),
    Cy=(r,h,n,s,y,t,col,cast=true)=>put(at(new THREE.CylinderGeometry(r,r,h,n).translate(0,h/2,0),s,y,t),col,{},cast),
    Sp=(r,s,y,t,col)=>put(at(SPH(r,8,6),s,y,t),col),
    /* a round bar from a to b ([s,y,t] each), turned tw about its own axis (two bars from one point turned apart never share a face) */
    rod=(a,b,r,col,n=5,tw=0)=>{const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),L=d.length(),g=new THREE.CylinderGeometry(r,r,L,n).rotateY(tw);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));put(at(g,(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2),col,{},false)},
    /* a slatted bench on two dark iron ends (seat 42 cm high), facing +t turned by r; a group of its own that keeps no snow */
    bench=(s,t,r=0,y=0)=>{const [x,z]=W(s,t),b=benchG(world,x,ty+y,z,ry+r),M=(w,h,d,col,px,py,pz)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat(col));m.position.set(px,py+h/2,pz);m.castShadow=m.receiveShadow=true;b.add(m)};
      M(.18,.012,.05,'#b5824e',0,.042,0);M(.18,.035,.01,'#b5824e',0,.06,-.022);[-1,1].forEach(e=>{M(.012,.042,.04,'#4a4f57',e*.07,0,0);M(.012,.05,.008,'#4a4f57',e*.07,.054,-.026)})};
  if(u.k==='pk'){/* 月極駐車場 (a small monthly car park on a street lot): asphalt, three stalls in white lines with concrete wheel stops, a 月極 sign on a post at the street;
       two or three of the town's cars backed in, nose to the street, a stall sometimes free */
    Bx(.86,.012,.84,0,0,0,'#6b6f75',false);[-.405,-.135,.135,.405].forEach(s=>Bx(.012,.004,.496,s,.012,-.14,'#f1f0ea',false));Bx(.822,.004,.012,0,.012,-.396,'#f1f0ea',false);
    const free=q()<.5?Math.floor(q()*3):-1,o=Math.floor(q()*3);[-.27,0,.27].forEach((s,k)=>{Bx(.15,.014,.024,s,.012,-.33,'#cfccc4',false);if(k===free)return;/* three different cars (each model has its own colour) */const m=['car_sedan','car_hatchback','car_stationwagon'][(o+k)%3],[x,z]=W(s,-.13);inst(m,x,ty+.012,z,ry,fitS(m,.36))});
    Cy(.006,.2,8,.37,.012,.36,'#8a8f96');Bx(.11,.07,.016,.37,.16,.36,'#f4f4f0');
    if(!DNTX){const cv=document.createElement('canvas');cv.width=220;cv.height=140;const x=cv.getContext('2d');x.fillStyle='#f4f4f0';x.fillRect(0,0,220,140);x.fillStyle='#2f5fa8';x.fillRect(0,0,220,62);
      x.fillStyle='#ffffff';x.font='bold 50px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('月極',110,33);x.fillStyle='#2f5fa8';x.font='bold 34px sans-serif';x.fillText('駐車場',110,100);DNTX=new THREE.CanvasTexture(cv);DNTX.colorSpace=THREE.SRGBColorSpace}
    const [x,z]=W(.37,.371),m=new THREE.Mesh(new THREE.PlaneGeometry(.1,.064),new THREE.MeshStandardMaterial({map:DNTX,roughness:.6}));m.position.set(x,ty+.195,z);m.rotation.y=ry;world.add(m);return true}
  if(u.k==='gnd'){/* 運動場 (a neighbourhood ground for ball games over 2×2 lots: rolled dirt, white lines, a backstop net in the far corner, a low fence open toward the street); drawn from its first lot */
    if(!u.a)return true;const X=x0+.5,Z=z0+.5,G=(g,s,y,t)=>{g.rotateY(ry);g.translate(X+fb*s+fa*t,ty+y,Z-fa*s+fb*t);return g},GB=(w,h,d,s,y,t,col,cast=false)=>put(G(new THREE.BoxGeometry(w,h,d).translate(0,h/2,0),s,y,t),col,{},cast),
      GC=(r,h,s,y,t,col)=>put(G(new THREE.CylinderGeometry(r,r,h,8).translate(0,h/2,0),s,y,t),col);
    GB(1.9,.012,1.9,0,0,0,'#c9a97c');const LN='#f4f2ea',y1=.012;[[1.612,.012,0,-.8],[1.612,.012,0,.8],[.012,1.588,-.8,0],[.012,1.588,.8,0],[1.588,.012,0,0]].forEach(([w,d,s,t])=>GB(w,.004,d,s,y1,t,LN));
    /* the backstop (バックネット): posts in an L in the far corner, the net a lattice of wires (the uprights 8.5 mm inside the rails and the top bar, so they never share a face) */
    const P3=[[-.88,-.56],[-.88,-.88],[-.56,-.88]];P3.forEach(([s,t])=>GC(.009,.47,s,y1,t,'#7d858d'));
    [[[-.88,-.88],[-.88,-.56]],[[-.88,-.88],[-.56,-.88]]].forEach(([a,b],i)=>{const along=a[0]===b[0],L=.32,m=[(a[0]+b[0])/2,(a[1]+b[1])/2];/* the two sides' rails and top bars at different heights, so they never meet in the corner */
      for(let k=0;k<7;k++)GB(along?.003:L,.003,along?L:.003,m[0],y1+.06+k*.06-i*.03,m[1],'#9aa1a8');for(let k=1;k<8;k++){const v=-.16+k*.04;GB(.003,.42,.003,along?m[0]+.0085:m[0]+v,y1+.03,along?m[1]+v:m[1]+.0085,'#9aa1a8')}
      GB(along?.008:L,.008,along?L:.008,m[0],y1+.45-i*.01,m[1],'#7d858d')});
    /* the low fence: posts and one rail round the ground, a 50 cm opening in the middle of the street side */
    const FC='#4c8a5c',FY=y1+.055;GB(1.84,.008,.008,0,FY,-.92,FC);[-1,1].forEach(e=>{GB(.67,.008,.008,e*.585,FY,.92,FC);GB(.008,.008,1.832,e*.92,FY,0,FC)});
    for(let k=-4;k<=4;k++){const v=k*.23;GC(.006,.07,v,y1,-.92,FC);if(Math.abs(k)<4)[-.92,.92].forEach(s=>GC(.006,.07,s,y1,v,FC));if(Math.abs(v)>.25)GC(.006,.07,v,y1,.92,FC)}return true}
  if(u.k==='park'){/* 児童公園 (a 街区公園: a soil ground in a low pipe fence with an entrance between bollards, swings, a slide, a sandbox and a bench on a little paving) */
    Bx(.88,.008,.88,0,0,0,'#d9c7a0',false);const g=.008,FC='#4c8a5c';
    [.035,.065].forEach(y=>{Bx(.868,.008,.008,0,g+y,-.43,FC,false);[-1,1].forEach(e=>{Bx(.31,.008,.008,e*.275,g+y,.43,FC,false);Bx(.008,.008,.852,e*.43,g+y,0,FC,false)})});
    [[-.43,-.43],[0,-.43],[.43,-.43],[-.43,0],[.43,0],[-.43,.43],[.43,.43],[-.12,.43],[.12,.43]].forEach(([s,t])=>Cy(.006,.078,8,s,g,t,FC));
    [-1,1].forEach(e=>{Cy(.011,.07,8,e*.055,g,.43,'#e8e4da');Cy(.013,.008,8,e*.055,g+.07,.43,'#d9442f')});Bx(.24,.006,.12,0,g,.35,'#c9c4b6',false);
    /* swings (ブランコ): an A-frame, two seats on chains */
    {const S=-.2,T=-.25;[-1,1].forEach(e=>[-1,1].forEach(b=>rod([S+e*.13,.21,T],[S+e*.13,g,T+b*.08],.006,'#d9442f',6,b>0?Math.PI/6:0)));rod([S-.145,.21,T],[S+.145,.21,T],.007,'#d9442f',6);
      [-1,1].forEach(e=>{const s=S+e*.055;[-1,1].forEach(b=>rod([s+b*.018,.206,T],[s+b*.018,.06,T],.0015,'#8a8f96',4));Bx(.05,.006,.026,s,.055,T,'#f2c230',false)})}
    /* the slide (すべり台): a platform on four legs with a rail, a ladder at the back, the chute down toward the front */
    {const S=.2,T=-.22;Bx(.07,.01,.07,S,.13,T,'#3f86c9');[-1,1].forEach(a=>[-1,1].forEach(b=>Cy(.005,.125,6,S+a*.026,g,T+b*.026,'#3f86c9',false)));
      [-1,1].forEach(e=>rod([S+e*.032,.14,T-.032],[S+e*.032,.176,T-.032],.004,'#3f86c9',6));rod([S-.036,.18,T-.032],[S+.036,.18,T-.032],.004,'#3f86c9',6);
      [-1,1].forEach(e=>rod([S+e*.025,g,T-.11],[S+e*.025,.14,T-.035],.004,'#3f86c9',6));for(let k=1;k<5;k++){const f=k/5;rod([S-.025,g+(.14-g)*f,T-.11+.075*f],[S+.025,g+(.14-g)*f,T-.11+.075*f],.003,'#f2c230',5)}
      const L=Math.hypot(.125,.22),a=Math.atan2(.125,.22),ch=(w,h,s,y,col)=>put(at(new THREE.BoxGeometry(w,h,L).rotateX(a).translate(0,y,0),S+s,(.13+g)/2,T+.035+.11),col,{},false);
      ch(.06,.008,0,.004,'#f2c230');[-1,1].forEach(e=>ch(.008,.024,e*.034,.014,'#e0402f'))}
    /* the sandbox (砂場): a timber frame round the sand */
    {const S=-.2,T=.17;[-1,1].forEach(e=>{Bx(.24,.03,.02,S,g,T+e*.11,'#b5824e',false);Bx(.02,.028,.2,S+e*.11,g,T,'#a8774a',false)});Bx(.2,.02,.2,S,g,T,'#ecdcb0',false)}
    Bx(.24,.006,.1,.22,g,.23,'#c9c4b6',false);bench(.22,.23,Math.PI,g+.006);return true}
  if(u.k==='shed'){/* a house's yard (t toward the house): a 物干し (two T-shaped posts on concrete feet, two poles) with a little washing out in soft colours (none in winter);
       the rest stays the town's ordinary lawn: its two grass tufts are drawn by the town, kept clear of the posts, feet and poles (the keep-out test returned, in the lot's frame) */
    const e=q()<.5?-1:1,S=-e*.08,T=.02;[-1,1].forEach(k=>{Bx(.045,.02,.045,S+k*.15,0,T,'#b8b2a6',false);Cy(.0055,.17,8,S+k*.15,.02,T,'#c3c8cf');Bx(.014,.012,.08,S+k*.15,.185,T,'#c3c8cf')});
    [-1,1].forEach(b=>rod([S-.165,.2,T+b*.03],[S+.165,.2,T+b*.03],.003,'#9fb3c4',6));
    if(!winter){const L=['#ffffff','#f6e7a8','#bfe0f2','#f7c9d6','#d8ecd0'];[-.1,-.03,.04,.11].forEach((x,k)=>{if(k===3&&q()<.5)return;const col=L[Math.floor(q()*5)];
      if(k%2)Bx(.05,.055,.003,S+x,.143,T+.03,col,false);else{Bx(.05,.04,.003,S+x,.157,T+.03,col,false);Bx(.074,.014,.003,S+x,.183,T+.035,col,false)}})}return (x,z)=>{const dx=x-x0,dz=z-z0;return Math.abs(fb*dx-fa*dz-S)<.21&&Math.abs(fa*dx+fb*dz-T)<.08}}
  if(u.k==='bike'){/* 自転車置き場 beside the flats: a サイクルポート (posts in one row at the back, arms carrying a light roof over the bikes) on a concrete pad, a low rack rail,
       four or five bicycles (two wheels with hubs, a diamond frame, fork, handlebar, saddle; a basket on some) nosed into it */
    Bx(.8,.01,.44,0,0,-.17,'#c9c6bf',false);[-.36,0,.36].forEach(s=>{Cy(.009,.245,8,s,.01,-.37,'#8d949c');Bx(.02,.012,.42,s,.248,-.17,'#8d949c')});Bx(.82,.012,.44,0,.26,-.17,'#a9b4bd');
    Bx(.7,.012,.012,0,.035,-.33,'#8d949c',false);[-1,1].forEach(e=>Cy(.005,.035,8,e*.33,.01,-.33,'#8d949c',false));
    [-.28,-.14,0,.14,.28].forEach(S=>{if(q()<.25)return;const col=['#e0402f','#3f86c9','#2b8a6e','#e8e8e8','#f2c230'][Math.floor(q()*5)],c=-.225,y=.01+.0355,
      RA=[S,y,c+.055],FA=[S,y,c-.055],BB=[S,.04,c+.005],ST=[S,.098,c+.03],HT=[S,.1,c-.035],HB=[S,.075,c-.04];
      [RA,FA].forEach(p=>{put(at(new THREE.TorusGeometry(.032,.0035,5,14).rotateY(Math.PI/2),p[0],p[1],p[2]),'#2b2e36',{},false);put(at(new THREE.CylinderGeometry(.006,.006,.01,6).rotateZ(Math.PI/2),p[0],p[1],p[2]),'#9aa3ab',{},false)});
      rod(BB,ST,.003,col);rod(ST,HT,.003,col);rod(BB,HB,.0035,col);rod(BB,RA,.0025,col);rod(ST,RA,.0025,col);rod(HT,FA,.003,col);rod(HT,[S,.112,c-.04],.003,'#9aa3ab');
      rod([S-.028,.112,c-.042],[S+.028,.112,c-.042],.003,'#2b2e36');Bx(.014,.006,.028,S,.1,c+.032,'#2b2e36',false);if(q()<.5)Bx(.04,.025,.032,S,.086,c-.075,'#c9ccd1',false)});return true}
  if(u.k==='bus'){/* バス停 (a suburban stop on a paved strip along the kerb: the 標識 pole with its round plate and a timetable, a bench under a small shelter) */
    Bx(.96,.018,.2,0,0,.38,'#cfccc4',false);Cy(.022,.016,8,-.33,.018,.44,'#a9a49a');Cy(.006,.266,8,-.33,.034,.44,'#9aa3ab');
    put(at(new THREE.CylinderGeometry(.034,.034,.006,16).rotateX(Math.PI/2).translate(0,.29,0),-.33,0,.44),'#d9442f');put(at(new THREE.CylinderGeometry(.027,.027,.014,16).rotateX(Math.PI/2).translate(0,.29,0),-.33,0,.44),'#ffffff');
    Bx(.04,.06,.006,-.33,.14,.448,'#f4f2ea',false);[-.08,.32].forEach(s=>Cy(.007,.25,8,s,.018,.3,'#8d949c'));Bx(.46,.012,.17,.12,.268,.37,'#8d949c');Bx(.4,.17,.006,.12,.05,.3,'#d5e3ea',false);
    bench(.12,.335,0,.018);return true}
  if(u.k==='hok'){/* 祠 (a wayside shrine: a little wooden shrine with a gable roof on a two-step stone base, a small red torii before it, a 石灯籠 at the side, in a square of gravel, stepping stones to the path) */
    Bx(.5,.008,.5,0,0,-.02,'#d2cdc2',false);Bx(.17,.025,.15,0,.008,-.15,'#a29c91');Bx(.13,.025,.11,0,.033,-.15,'#aaa498');Bx(.08,.075,.065,0,.058,-.155,'#a5764c');Bx(.05,.05,.004,0,.068,-.1205,'#6e4b30',false);
    put(at(prism(.13,.11,.045),0,.133,-.155),'#5a4636');Bx(.14,.008,.01,0,.176,-.155,'#4a3a2c');
    [-1,1].forEach(e=>Cy(.006,.13,8,e*.055,.008,.08,'#d9442f'));Bx(.16,.012,.02,0,.138,.08,'#d9442f');Bx(.17,.006,.022,0,.15,.08,'#2b2e36');Bx(.12,.008,.016,0,.105,.08,'#d9442f');
    Bx(.04,.015,.04,.17,.008,-.08,'#9d978c');Cy(.009,.05,8,.17,.023,-.08,'#a7a195');Bx(.035,.012,.035,.17,.073,-.08,'#9d978c');Bx(.026,.025,.026,.17,.085,-.08,'#b3ada1');
    put(at(new THREE.ConeGeometry(.03,.022,4).rotateY(Math.PI/4).translate(0,.011,0),.17,.11,-.08),'#9d978c');Sp(.006,.17,.134,-.08,'#9d978c');
    Bx(.06,.006,.05,0,.008,.17,'#b8b2a6',false);[.3,.4].forEach(t=>Bx(.06,.008,.05,0,0,t,'#b8b2a6',false));return true}
  return false};

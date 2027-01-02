/* [traincar] the redesigned three-car trains (#v1..#v4). Built on the held train fixes: the line .09 nearer the platform (gap 1 cm), the floor (door sills) level
   with the platform deck (train raised to NTY), wheels on the rails, pantograph shoes touching the contact wire, a longer wait out of sight, head/tail lights by direction.
   Every car is a loft of one cross-section (sides, a curved roof; at a cab the section narrows and the roof drops into a rounded nose) with its livery stripes as
   separate strips (no stripe boxes on the sides). Details sit on fixed layers: skin .085, frames/doors .0875, glass .090 (never wider: platform gap 1 cm);
   on a cab face the same steps of 2.5 mm. All parts of the whole train are merged by material: 8 draw calls. Built in the track's frame (z from the track's centre). */
const NTY=.023,SHOE=.468-.0002-NTY,HW=.085,YB=.10,L1=.0875,L2=.090,LT=[],V=TCVAR[TCV];
const RP=[[HW,.245],[.079,.2575],[.066,.2665],[.045,.2715],[.022,.2732],[0,.2736]];/* the roof arc (z,y) from the eaves to the centre */
const roofY=z=>{z=Math.abs(z);for(let i=0;i<RP.length-1;i++){const [z0,y0]=RP[i],[z1,y1]=RP[i+1];if(z<=z0&&z>=z1)return y0+(y1-y0)*(z0-z)/(z0-z1)}return RP[RP.length-1][1]};
const GE={},RW={};/* per material key: box-like geometries, and raw triangles */
const raw=k=>RW[k]||(RW[k]={p:[],n:[],c:[]});
const pushG=(k,g,col)=>{g=g.index?g.toNonIndexed():g;const n=g.attributes.position.count,c=new THREE.Color(col),a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=c.r;a[i*3+1]=c.g;a[i*3+2]=c.b}
  const o=new THREE.BufferGeometry();o.setAttribute('position',g.attributes.position.clone());o.setAttribute('normal',g.attributes.normal.clone());o.setAttribute('color',new THREE.BufferAttribute(a,3));(GE[k]=GE[k]||[]).push(o)};
const bx=(k,x0,x1,y0,y1,z0,z1,col)=>{const g=new THREE.BoxGeometry(Math.abs(x1-x0),Math.abs(y1-y0),Math.abs(z1-z0));g.translate((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);pushG(k,g,col)};
const bxS=(k,x0,x1,y0,y1,z0,z1,col)=>{bx(k,x0,x1,y0,y1,z0,z1,col);bx(k,x0,x1,y0,y1,-z1,-z0,col)};
const cyl=(k,r,len,seg,ax,x,y,z,col,r2)=>{const g=new THREE.CylinderGeometry(r,r2==null?r:r2,len,seg);if(ax==='x')g.rotateZ(Math.PI/2);else if(ax==='z')g.rotateX(Math.PI/2);g.translate(x,y,z);pushG(k,g,col)};
const rodXY=(k,a,b,z,th,col,tz)=>{const dx=b[0]-a[0],dy=b[1]-a[1],g=new THREE.BoxGeometry(th,Math.hypot(dx,dy),tz||th);g.rotateZ(-Math.atan2(dx,dy));g.translate((a[0]+b[0])/2,(a[1]+b[1])/2,z);pushG(k,g,col)};
const rodZY=(k,x,a,b,th,col)=>{const dz=b[0]-a[0],dy=b[1]-a[1],g=new THREE.BoxGeometry(th,Math.hypot(dz,dy),th);g.rotateX(Math.atan2(dz,dy));g.translate(x,(a[1]+b[1])/2,(a[0]+b[0])/2);pushG(k,g,col)};
const V3_=(x,y,z)=>new THREE.Vector3(x,y,z),tri=(k,a,b,c,col,ref)=>{const R=raw(k),A=V3_(...a),B=V3_(...b),C=V3_(...c),n=new THREE.Vector3().subVectors(B,A).cross(new THREE.Vector3().subVectors(C,A));if(n.lengthSq()<1e-14)return;n.normalize();
  const m=V3_((a[0]+b[0]+c[0])/3,(a[1]+b[1]+c[1])/3,(a[2]+b[2]+c[2])/3);let P=[a,b,c];if(n.dot(m.sub(ref))<0){P=[a,c,b];n.negate()}const cc=new THREE.Color(col);P.forEach(p=>{R.p.push(...p);R.n.push(n.x,n.y,n.z);R.c.push(cc.r,cc.g,cc.b)})};
/* the half section with a colour per edge: underside, the livery stripes up the side, the eaves, the roof */
const HP=[[0,YB],[HW,YB]],HC=[V.under];V.stripes.forEach(s=>{HP.push([HW,s[1]]);HC.push(s[2])});RP.slice(1).forEach((p,i)=>{HP.push(p);HC.push(i?V.roof:V.eaves||V.stripes[V.stripes.length-1][2])});
/* loft one car body through sections {x,w,h} (w: width scale, h: height scale above YB); caps at both ends */
const loft=(S,cxc,capCol)=>{const ref=V3_(cxc,.18,0),pt=(s,z,y)=>[s.x,YB+(y-YB)*s.h,z*s.w];
  for(let i=0;i<S.length-1;i++){const A=S[i],B=S[i+1];[-1,1].forEach(sd=>{for(let k=0;k<HP.length-1;k++){const [z0,y0]=HP[k],[z1,y1]=HP[k+1];if(sd<0&&z0===0&&z1===0)continue;
    const a=pt(A,sd*z0,y0),b=pt(A,sd*z1,y1),c=pt(B,sd*z1,y1),d=pt(B,sd*z0,y0);tri('b',a,b,c,HC[k],ref);tri('b',a,c,d,HC[k],ref)}})}
  [S[0],S[S.length-1]].forEach(s=>{const ring=[];HP.forEach(p=>ring.push(pt(s,p[0],p[1])));for(let k=HP.length-2;k>=1;k--)ring.push(pt(s,-HP[k][0],HP[k][1]));
    const c=[s.x,YB+(.17-YB)*s.h,0],r2=V3_(s.x-(s.x>cxc?1:-1),.17,0);for(let k=0;k<ring.length;k++)tri('b',c,ring[k],ring[(k+1)%ring.length],capCol,r2)})};
/* the side's parts (x relative to the car's centre, both sides) */
const door=(cxc,x,w,o={})=>{const lv=o.single?[[x-w/2,x+w/2]]:[[x-w/2,x-.0005],[x+.0005,x+w/2]];
  /* [doors] a dark ring round the doorway (the gap round the leaves, r wide, in the leaves' layer: no face over another) and a dark seam between two leaves */
  {const r=V.ringW||.0022,RC=V.ring||'#25272b',A=cxc+x-w/2,B=cxc+x+w/2,y0=.117,y1=.233;bxS('b',A-r,A,y0-r,y1+r,.0825,L1,RC);bxS('b',B,B+r,y0-r,y1+r,.0825,L1,RC);bxS('b',A,B,y1,y1+r,.0825,L1,RC);bxS('b',A,B,y0-r,y0,.0825,L1,RC);
   if(!o.single)bxS('b',cxc+x-.0005,cxc+x+.0005,y0,y1,.0825,L1,RC)}
  lv.forEach(([a,b],i)=>{const A=cxc+a,B=cxc+b;
    (V.doorLeaf?[[.117,.233,V.doorLeaf]]:V.doorSplit||[[.117,.233,V.door]]).forEach(([y0,y1,c])=>bxS('b',A,B,y0,y1,.0825,L1,c));
    const ia=o.single?.004:(i?.0025:.0045),ib=o.single?.004:(i?.0045:.0025);bxS('gl',A+ia,B-ib,V.dw[0],V.dw[1],.086,L2,'#fff');
    (V.doorBand||[]).forEach(([y0,y1,c])=>bxS('b',A,B,y0,y1,L1,L2,c))})};
const win=(cxc,x0,x1,n=1,o={})=>{const y0=o.y0||V.wy[0],y1=o.y1||V.wy[1],f=o.f||.003,mu=o.mu||.004;bxS('b',cxc+x0,cxc+x1,y0,y1,.0825,L1,o.fc||V.frame);
  const pw=(x1-x0-2*f-(n-1)*mu)/n;for(let i=0;i<n;i++){const a=cxc+x0+f+i*(pw+mu);if(V.twoTier){const ym=y0+(y1-y0)*.42;bxS('gl',a,a+pw,y0+f,ym-.0015,.086,L2,'#fff');bxS('gl',a,a+pw,ym+.0015,y1-f,.086,L2,'#fff')}else bxS('gl',a,a+pw,y0+f,y1-f,.086,L2,'#fff')}};
const sled=(cxc,x0,x1)=>{bxS('b',cxc+x0,cxc+x1,.2355,.2435,.0825,L1,'#1b1d20');bxS('led',cxc+x0+.002,cxc+x1-.002,.2375,.2415,.086,L2,'#ffb63a')};
/* roof gear */
const acU=(cx,len,wd,ht,col)=>{const y0=roofY(wd/2)-.002;bx('b',cx-len/2,cx+len/2,y0,roofY(0)+ht,-wd/2,wd/2,col||V.ac);bx('b',cx-len/2+.006,cx+len/2-.006,roofY(0)+ht-.0005,roofY(0)+ht+.003,-wd/2+.006,wd/2-.006,'#9aa0a6')};
const PC='#34373c';
const panto=(px,d,kind)=>{/* insulators, a base frame, then a single arm (lower arm pair to the knee, upper arm to the head) or a diamond; the pan's top is SHOE: .2 mm under the wire */
  [-1,1].forEach(a=>[-1,1].forEach(b=>cyl('b',.0035,.016,6,'y',px+a*.022,.276,b*.016,'#b9a98e')));bx('b',px-.032,px+.032,.2835,.2885,-.024,.024,PC);
  const hy=SHOE-.012,hx=px-d*.008;
  if(kind==='diamond'){const yb=.289,m=(yb+hy)/2;[-1,1].forEach(z=>{rodXY('b',[px,yb],[px-.045,m],z*.0145,.0045,PC);rodXY('b',[px-.045,m],[px,hy],z*.0235,.0045,PC);rodXY('b',[px,hy],[px+.045,m],z*.028,.0045,PC);rodXY('b',[px+.045,m],[px,yb],z*.019,.0045,PC)});
    [-1,1].forEach(a=>cyl('b',.0028,.07,6,'z',px+a*.045,m,0,PC));cyl('b',.003,.07,6,'z',px,hy,0,PC);
    [-1,1].forEach(a=>cyl('b',.004,.016,6,'x',px+a*.018,.2905,0,'#55595e'))}
  else{[-1,1].forEach(z=>rodXY('b',[px-d*.028,.2895],[px+d*.04,.362],z*.012,.0055,PC));cyl('b',.004,.04,8,'z',px-d*.028,.2895,0,PC);cyl('b',.0035,.036,8,'z',px+d*.04,.362,0,PC);
    rodXY('b',[px+d*.04,.362],[hx,hy],0,.005,PC);cyl('b',.0045,.03,8,'x',px+d*.005,.292,0,'#55595e');rodXY('b',[px-d*.02,.2895],[px+d*.012,.33],0,.0025,'#55595e')}
  cyl('b',.0028,.07,6,'z',hx,hy,0,PC);[-1,1].forEach(z=>bx('b',hx-.0015,hx+.0015,hy,SHOE-.0045,z*.03-.0015,z*.03+.0015,PC));
  bx('b',hx-.005,hx+.005,SHOE-.005,SHOE,-.045,.045,'#8d9298');[-1,1].forEach(z=>rodZY('b',hx,[z*.044,SHOE-.0025],[z*.054,SHOE-.013],.0035,'#8d9298'))};
/* the cars */
const CX=[-.42,0,.42],ND=V.nose.d,XN=.228-ND;let tris0=0;
CX.forEach((cxc,ci)=>{const cabS=ci===0?-1:ci===2?1:0;
  /* sections: straight body, and at a cab the nose: width by a superellipse in plan, roof dropping towards the face */
  const S=[];const xa=cabS<0?-XN:-.2,xb=cabS>0?XN:.2;
  const nose=sd=>{const o=[],K=9,{wf,p,drop}=V.nose;for(let k=1;k<=K;k++){const u=k/K;o.push({x:cxc+sd*(XN+ND*u),w:wf+(1-wf)*Math.pow(1-Math.pow(u,p),1/p),h:1-drop*u*u})}return o};
  if(cabS<0)S.push(...nose(-1).reverse());S.push({x:cxc+xa,w:1,h:1},{x:cxc+xb,w:1,h:1});if(cabS>0)S.push(...nose(1));
  loft(S,cxc,V.cap||V.stripes[1][2]);
  /* sides */
  V.side(cxc,cabS,{door,win,sled,bxS,bx});
  /* a cab: crew door on each side just behind the nose, then the face */
  if(cabS){const s=cabS,xf=cxc+s*(XN+ND),wf=V.nose.wf*HW,hf=1-V.nose.drop,Y=y=>YB+(y-YB)*hf;
    const cd=V.crew||[.004,.016];{const a=cxc+s*(XN-cd[0]),b=cxc+s*(XN-cd[0]-cd[1]);bxS('b',Math.min(a,b),Math.max(a,b),.117,.236,.0825,L1,V.crewCol||V.door);bxS('cg',Math.min(a,b)+.003,Math.max(a,b)-.003,V.wy[0]+.004,V.wy[1]-.002,.086,L2,'#fff')}
    const F=(k,l0,l1,y0,y1,z0,z1,col)=>{if(l0===-.004)l0=-l1*.9;bx(k,Math.min(xf+s*l0,xf+s*l1),Math.max(xf+s*l0,xf+s*l1),y0,y1,z0,z1,col)};
    V.face({s,xf,wf,Y,F,cyl,bx,e:ci===0?0:1,cxc});
    /* skirt and coupler under the face */
    F('b',-.03,-.006,V.skirtY||.05,.104,-.072,.072,V.skirt||'#3a3d42');F('b',-.024,.006,(V.skirtY||.05)+.016,(V.skirtY||.05)+.028,-.009,.009,'#2a2c30')}
  /* underfloor gear between the bogies (tops 2 mm up into the floor) */
  [[-.075,-.035,.064,.06],[-.028,.02,.07,.065],[.028,.08,.06,.05]].forEach(([a,b,y,zw],i)=>bx('b',cxc+a,cxc+b,y,.102,-zw,zw,i===1?'#4a4e54':'#3b3f45'));
  /* bogies: frame plates outside the wheels, bolster, axle boxes; wheels on the rails (rail top .062 in the plot = .039 here) */
  [-1,1].forEach(b=>{const bxc=cxc+b*.13;[-1,1].forEach(z=>{bx('b',bxc-.036,bxc+.036,.047,.071,z*.0755,z*.0815,'#2b2d31');[-1,1].forEach(a=>{cyl('w',.017,.008,14,'z',bxc+a*.022,.056,z*.07,'#2e3034');bx('b',bxc+a*.022-.007,bxc+a*.022+.007,.05,.063,z*.0815,z*.0855,'#3c3f44')});cyl('b',.0045,.012,8,'y',bxc,.077,z*.06,'#55585d')});
    bx('b',bxc-.012,bxc+.012,.066,.102,-.078,.078,'#2b2d31');[-1,1].forEach(a=>cyl('w',.004,.156,8,'z',bxc+a*.022,.056,0,'#3a3c40'))});
  /* gangway bellows to the next car */
  if(ci<2){const a=cxc+.196,b=cxc+.224;bx('b',a,b,.122,.238,-.056,.056,'#2d2f33');[.205,.215].forEach(x=>bx('b',cxc+x-.0015,cxc+x+.0015,.12,.24,-.059,.059,'#202226'))}
  /* roof */V.roofGear(cxc,ci,{acU,panto,bx,cyl})});
/* materials: body (colour per vertex), wheels, side glass (lit inside at dusk and night), cab glass, LED displays, head and tail lights at each end */
const VC=o=>TM('#ffffff',Object.assign({vertexColors:true},o)),BM=o=>{const m=new THREE.MeshBasicMaterial(Object.assign({vertexColors:true,clippingPlanes:CLP},o));return q?tDark(m,TRU):m};
const MAT={b:VC({roughness:V.rough||.5,metalness:V.metal||0,flatShading:true}),w:VC({roughness:.5,metalness:.4,flatShading:true}),
  gl:TM(lit?'#ffe3a8':(V.glass||'#2f3b47'),lit?{emissive:'#ffbe6a',emissiveIntensity:.95,roughness:.35}:{roughness:.12,metalness:.25}),cg:TM('#1d2731',{roughness:.1,metalness:.3}),led:BM({})};
[0,1].forEach(e=>{const hm=TM('#cfcfc8',{emissive:'#fff2a8',emissiveIntensity:0}),tm=TM('#4a1512',{emissive:'#ff2414',emissiveIntensity:0});MAT['h'+e]=hm;MAT['t'+e]=tm;LT.push({s:e?1:-1,hm,tm})});
let TCtris=0,TCcalls=0;
Object.keys(MAT).forEach(k=>{const L=(GE[k]||[]).slice();const R=RW[k];if(R&&R.p.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(R.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(R.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(R.c,3));L.push(g)}
  if(!L.length)return;const g=BGU.mergeGeometries(L,false);g.translate(0,0,TZ);g.computeBoundingSphere();const m=new THREE.Mesh(g,MAT[k]);m.castShadow=k!=='led';m.receiveShadow=k==='b';m.userData.tc=k;tr.add(m);TCtris+=g.attributes.position.count/3;TCcalls++});
window.__tcInfo={tris:TCtris,calls:TCcalls,shoe:SHOE+NTY,ny:NTY};
tr.position.y=NTY;
/* runs in, waits at the platform, runs on, and stays out of sight a while (the held timing); head lights lead, tail lights trail. Crossings close while the train is near */
const oN=ext?ext.neg.open:true,oP=ext?ext.pos.open:true,aN=xs.neg-(ext&&ext.neg.tinfo?1.35:.8),aP=xs.pos+(ext&&ext.pos.tinfo?1.35:.8);
{const A=4800,S=4000,D=7200,Q=6000,W=4200,PER=A+S+D+Q+W,from=oN?aN:aP,to=oP&&oN?aP:from,still=!oN&&!oP;
  const md=ms=>((ms%PER)+PER)%PER,xAt=ms=>{if(still||window.__tcHold)return 0;ms=md(ms);if(ms<A)return from*(1-Math.sin(ms/16000/.3*Math.PI/2));if(ms<A+S)return 0;if(ms<A+S+D)return to*(1-Math.cos((ms/16000-.55)/.45*Math.PI/2));if(ms<A+S+D+Q)return to;return from};
  const quiet=ms=>{if(window.__tcHold)return true;ms=md(ms);return ms>=A+S+D&&ms<A+S+D+Q};let dir=from<0?1:-1,lt=null;const XS=new Map();
  window.__tcTrain={xAt,PER,from,to};
  anim.push(t=>{const dt=lt==null?16:Math.max(0,Math.min(100,t-lt));lt=t;const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;
    const v=xAt(t+120)-x;if(Math.abs(v)>1e-5)dir=v>0?1:-1;else if(!quiet(t)){for(let k=1;k<=30;k++){const v2=xAt(t+k*200)-x;if(Math.abs(v2)>1e-4){dir=v2>0?1:-1;break}}}
    LT.forEach(o=>{const hd=o.s===dir;o.hm.emissiveIntensity=hd?(lit?1.6:.7):0;o.hm.color.set(hd?'#fff6c8':'#bdbdb6');o.tm.emissiveIntensity=hd?0:(lit?1.5:.8);o.tm.color.set(hd?'#4a1512':'#ff3a2a')});
    const kk=1-Math.pow(.92,dt/16.7);
    xg.forEach(o=>{const lx=o.userData.lx;let X=XS.get(lx);if(!X){X={warn:false,t0:0,tt:-1};XS.set(lx,X)}
      if(X.tt!==t){X.tt=t;let w=false;if(!quiet(t))for(let k=0;k<=21&&!w;k++)if(Math.abs(xAt(t+k*200)-lx)<(k?1.18:1.06))w=true;if(w&&!X.warn)X.t0=t;X.warn=w}
      if(o.isGroup){const cl=X.warn&&t-X.t0>3000;o.rotation.z+=((cl?0:-o.userData.e*1.4)-o.rotation.z)*kk}else o.material.emissiveIntensity=X.warn&&((t/350|0)%2===(o.userData.m>0?0:1))?1.6:0})})}

/* [train165] the station's train: a three-car 国鉄急行形 (after the 165 series: クハ165 + モハ164 + クハ165) in the cream-and-red express livery, built to the scale of the
   app's people and platform (a person .17 x .75 = .1275 tall = 1.7 m, so 1 m = .075 across and up; the cars keep the app's short length).
   Cross-section 2.9 m wide, roof 3.76 m over the rails, floor 1.25 m over the rails (the platform deck 1.04 m): the body and roof are drawn at the traincar page's size
   and scaled by SC about the rail top; the bogies and wheels stay at the track's gauge (not scaled). Two single-leaf doors a side near the car ends, unpainted
   stainless with a door window in a dark frame; two-tier windows; a rounded cab with a gangway door and a roof headlight; the diamond pantograph on the middle car (モハ),
   its pan .2 mm under the contact wire. Every part sits on a fixed layer (skin .085, frames/doors .0875, glass .090 before scaling; 2.5 mm apart, 3 mm after) and the
   whole train is merged by material (8 draw calls). Built in the track's frame. */
const NTY=.023,Y0=.039,SC=1.2,HW=.085,YB=.10,L1=.0875,L2=.090,LT=[];
const SHOE=Y0+(.468-.0002-NTY-Y0)/SC;/* the pan's top before scaling: after it, .2 mm under the contact wire (.468) */
const RED='#b2343d',CRM='#efe3bd',V={stripes:[[.10,.162,RED],[.162,.232,CRM],[.232,.245,RED]],eaves:RED,roof:'#66696d',under:'#2f3135',cap:RED,frame:'#b9bec2',wy:[.168,.226],dw:[.176,.222],
  nose:{d:.045,wf:.72,p:2.4,drop:.022},crew:[.004,.013],crewCol:RED,skirt:'#2f3135',skirtY:.068,doorLeaf:'#b4b9be',doorRing:'#2a2c30'};
const RP=[[HW,.245],[.079,.2575],[.066,.2665],[.045,.2715],[.022,.2732],[0,.2736]];
const roofY=z=>{z=Math.abs(z);for(let i=0;i<RP.length-1;i++){const [z0,y0]=RP[i],[z1,y1]=RP[i+1];if(z<=z0&&z>=z1)return y0+(y1-y0)*(z0-z)/(z0-z1)}return RP[RP.length-1][1]};
const GE={},GN={},RW={};let NS=false;/* NS: the part is not scaled (bogies, wheels) */
const raw=k=>RW[k]||(RW[k]={p:[],n:[],c:[]});
const pushG=(k,g,col)=>{g=g.index?g.toNonIndexed():g;const n=g.attributes.position.count,c=new THREE.Color(col),a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=c.r;a[i*3+1]=c.g;a[i*3+2]=c.b}
  const o=new THREE.BufferGeometry();o.setAttribute('position',g.attributes.position.clone());o.setAttribute('normal',g.attributes.normal.clone());o.setAttribute('color',new THREE.BufferAttribute(a,3));const D=NS?GN:GE;(D[k]=D[k]||[]).push(o)};
const bx=(k,x0,x1,y0,y1,z0,z1,col)=>{const g=new THREE.BoxGeometry(Math.abs(x1-x0),Math.abs(y1-y0),Math.abs(z1-z0));g.translate((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);pushG(k,g,col)};
const bxS=(k,x0,x1,y0,y1,z0,z1,col)=>{bx(k,x0,x1,y0,y1,z0,z1,col);bx(k,x0,x1,y0,y1,-z1,-z0,col)};
const cyl=(k,r,len,seg,ax,x,y,z,col,r2)=>{const g=new THREE.CylinderGeometry(r,r2==null?r:r2,len,seg);if(ax==='x')g.rotateZ(Math.PI/2);else if(ax==='z')g.rotateX(Math.PI/2);g.translate(x,y,z);pushG(k,g,col)};
const rodXY=(k,a,b,z,th,col,tz)=>{const dx=b[0]-a[0],dy=b[1]-a[1],g=new THREE.BoxGeometry(th,Math.hypot(dx,dy),tz||th);g.rotateZ(-Math.atan2(dx,dy));g.translate((a[0]+b[0])/2,(a[1]+b[1])/2,z);pushG(k,g,col)};
const V3_=(x,y,z)=>new THREE.Vector3(x,y,z),tri=(k,a,b,c,col,ref)=>{const R=raw(k),A=V3_(...a),B_=V3_(...b),C_=V3_(...c),n=new THREE.Vector3().subVectors(B_,A).cross(new THREE.Vector3().subVectors(C_,A));if(n.lengthSq()<1e-14)return;n.normalize();
  const m=V3_((a[0]+b[0]+c[0])/3,(a[1]+b[1]+c[1])/3,(a[2]+b[2]+c[2])/3);let P=[a,b,c];if(n.dot(m.sub(ref))<0){P=[a,c,b];n.negate()}const cc=new THREE.Color(col);P.forEach(p=>{R.p.push(...p);R.n.push(n.x,n.y,n.z);R.c.push(cc.r,cc.g,cc.b)})};
const HP=[[0,YB],[HW,YB]],HC=[V.under];V.stripes.forEach(s=>{HP.push([HW,s[1]]);HC.push(s[2])});RP.slice(1).forEach((p,i)=>{HP.push(p);HC.push(i?V.roof:V.eaves)});
const loft=(S,cxc,capCol)=>{const ref=V3_(cxc,.18,0),pt=(s,z,y)=>[s.x,YB+(y-YB)*s.h,z*s.w];
  for(let i=0;i<S.length-1;i++){const A=S[i],B_=S[i+1];[-1,1].forEach(sd=>{for(let k=0;k<HP.length-1;k++){const [z0,y0]=HP[k],[z1,y1]=HP[k+1];if(sd<0&&z0===0&&z1===0)continue;
    const a=pt(A,sd*z0,y0),b=pt(A,sd*z1,y1),c=pt(B_,sd*z1,y1),d=pt(B_,sd*z0,y0);tri('b',a,b,c,HC[k],ref);tri('b',a,c,d,HC[k],ref)}})}
  [S[0],S[S.length-1]].forEach(s=>{const ring=[];HP.forEach(p=>ring.push(pt(s,p[0],p[1])));for(let k=HP.length-2;k>=1;k--)ring.push(pt(s,-HP[k][0],HP[k][1]));
    const c=[s.x,YB+(.17-YB)*s.h,0],r2=V3_(s.x-(s.x>cxc?1:-1),.17,0);for(let k=0;k<ring.length;k++)tri('b',c,ring[k],ring[(k+1)%ring.length],capCol,r2)})};
/* a door, both sides: a dark frame ring (the door's outline, 2.2 mm) round an unpainted stainless leaf, both on the frame layer side by side (never on top of each other),
   and the door window's glass on the glass layer; the step's sill under it */
const door=(cxc,x,w)=>{const A=cxc+x-w/2,B_=cxc+x+w/2,y0=.117,y1=.233,r=.0022;
  bxS('b',A,B_,y0,y1,.0825,L1,V.doorLeaf);
  bxS('b',A-r,A,y0-r,y1+r,.0825,L1,V.doorRing);bxS('b',B_,B_+r,y0-r,y1+r,.0825,L1,V.doorRing);bxS('b',A,B_,y1,y1+r,.0825,L1,V.doorRing);bxS('b',A,B_,y0-r,y0,.0825,L1,V.doorRing);
  bxS('gl',A+.004,B_-.004,V.dw[0],V.dw[1],.086,L2,'#fff')};
const win=(cxc,x0,x1)=>{const y0=V.wy[0],y1=V.wy[1],f=.003;bxS('b',cxc+x0,cxc+x1,y0,y1,.0825,L1,V.frame);const a=cxc+x0+f,pw=x1-x0-2*f,ym=y0+(y1-y0)*.42;
  bxS('gl',a,a+pw,y0+f,ym-.0015,.086,L2,'#fff');bxS('gl',a,a+pw,ym+.0015,y1-f,.086,L2,'#fff')};
const wS=(c,s,a,b)=>s>0?win(c,a,b):win(c,-b,-a);
const acU=(cx,len,wd,ht,col)=>{const y0=roofY(wd/2)-.002;bx('b',cx-len/2,cx+len/2,y0,roofY(0)+ht,-wd/2,wd/2,col);bx('b',cx-len/2+.006,cx+len/2-.006,roofY(0)+ht-.0005,roofY(0)+ht+.003,-wd/2+.006,wd/2-.006,'#9aa0a6')};
const PC='#34373c';
/* the diamond pantograph (PS16-like): insulators, base frame, two rhombi, the pan with its horns; the pan's top at SHOE */
const panto=px=>{[-1,1].forEach(a=>[-1,1].forEach(b=>cyl('b',.0035,.016,6,'y',px+a*.022,.276,b*.016,'#b9a98e')));bx('b',px-.032,px+.032,.2835,.2885,-.024,.024,PC);
  const hy=SHOE-.012,hx=px,yb=.289,m=(yb+hy)/2;[-1,1].forEach(z=>{rodXY('b',[px,yb],[px-.045,m],z*.0145,.0045,PC);rodXY('b',[px-.045,m],[px,hy],z*.0235,.0045,PC);rodXY('b',[px,hy],[px+.045,m],z*.028,.0045,PC);rodXY('b',[px+.045,m],[px,yb],z*.019,.0045,PC)});
  [-1,1].forEach(a=>cyl('b',.0028,.07,6,'z',px+a*.045,m,0,PC));cyl('b',.003,.075,8,'z',px,hy,0,PC);[-1,1].forEach(a=>cyl('b',.004,.016,6,'x',px+a*.018,.2905,0,'#55595e'));
  [-1,1].forEach(z=>bx('b',hx-.0015,hx+.0015,hy,SHOE-.0045,z*.0325-.0015,z*.0325+.0015,PC));
  bx('b',hx-.005,hx+.005,SHOE-.005,SHOE,-.045,.045,'#8d9298');[-1,1].forEach(z=>{const dz=z*.01,dy=-.0105,g=new THREE.BoxGeometry(.0035,Math.hypot(dz,dy),.0035);g.rotateX(Math.atan2(dz,dy));g.translate(hx,SHOE-.0025+dy/2,z*.044+dz/2);pushG('b',g,'#8d9298')})};
const CX=[-.42,0,.42],ND=V.nose.d,XN=.228-ND;
CX.forEach((cxc,ci)=>{const cabS=ci===0?-1:ci===2?1:0;const S=[];const xa=cabS<0?-XN:-.2,xb=cabS>0?XN:.2;
  const nose=sd=>{const o=[],K=9,{wf,p,drop}=V.nose;for(let k=1;k<=K;k++){const u=k/K;o.push({x:cxc+sd*(XN+ND*u),w:wf+(1-wf)*Math.pow(1-Math.pow(u,p),1/p),h:1-drop*u*u})}return o};
  if(cabS<0)S.push(...nose(-1).reverse());S.push({x:cxc+xa,w:1,h:1},{x:cxc+xb,w:1,h:1});if(cabS>0)S.push(...nose(1));loft(S,cxc,V.cap);
  /* sides: a door near each end, seven two-tier windows between, and a small window past each door on the side away from a cab */
  [-.15,.15].forEach(x=>door(cxc,x,.026));for(let i=0;i<7;i++){const a=-.1225+i*.0355;win(cxc,a,a+.0285)}[-1,1].forEach(s=>{if(s!==cabS)wS(cxc,s,.168,.19)});
  if(cabS){const s=cabS,xf=cxc+s*(XN+ND),wf=V.nose.wf*HW,hf=1-V.nose.drop,Y=y=>YB+(y-YB)*hf;
    {const cd=V.crew,a=cxc+s*(XN-cd[0]),b=cxc+s*(XN-cd[0]-cd[1]);bxS('b',Math.min(a,b),Math.max(a,b),.117,.236,.0825,L1,V.crewCol);bxS('cg',Math.min(a,b)+.003,Math.max(a,b)-.003,V.wy[0]+.004,V.wy[1]-.002,.086,L2,'#fff')}
    const F=(k,l0,l1,y0,y1,z0,z1,col)=>{if(l0===-.004)l0=-l1*.9;bx(k,Math.min(xf+s*l0,xf+s*l1),Math.max(xf+s*l0,xf+s*l1),y0,y1,z0,z1,col)};const FS=(k,l0,l1,y0,y1,za,zb,c)=>{F(k,l0,l1,y0,y1,za,zb,c);F(k,l0,l1,y0,y1,-zb,-za,c)};
    const e=ci===0?0:1,zw=wf-.003;F('b',-.004,.0025,Y(.162),Y(.232),-zw,zw,CRM);
    F('b',-.004,.005,Y(.118),Y(.159),-.017,.017,RED);F('b',-.004,.005,Y(.159),Y(.24),-.017,.017,CRM);F('cg',-.004,.0075,Y(.182),Y(.226),-.0115,.0115);F('b',-.004,.0075,Y(.142),Y(.154),-.012,.012,'#f2efe6');
    FS('cg',-.004,.005,Y(.176),Y(.226),.021,.054);FS('t'+e,-.004,.005,Y(.128),Y(.14),.034,.047);
    cyl('b',.0105,.02,16,'x',xf-s*.007,.268,0,RED);cyl('h'+e,.0078,.0085,16,'x',xf+s*.00125,.268,0,'#fff');
    F('b',-.03,-.006,V.skirtY,.104,-.072,.072,V.skirt);F('b',-.024,.006,V.skirtY+.016,V.skirtY+.028,-.009,.009,'#2a2c30')}
  [[-.075,-.035,.064,.06],[-.028,.02,.07,.065],[.028,.08,.06,.05]].forEach(([a,b,y,zw],i)=>bx('b',cxc+a,cxc+b,y,.102,-zw,zw,i===1?'#4a4e54':'#3b3f45'));
  /* bogies at the track's gauge (not scaled); the bolster reaches up into the scaled floor */
  NS=true;const YBs=Y0+(YB-Y0)*SC;[-1,1].forEach(b=>{const bxc=cxc+b*.13;[-1,1].forEach(z=>{bx('b',bxc-.036,bxc+.036,.047,.071,z*.0755,z*.0815,'#2b2d31');[-1,1].forEach(a=>{cyl('w',.017,.008,14,'z',bxc+a*.022,.056,z*.07,'#2e3034');bx('b',bxc+a*.022-.007,bxc+a*.022+.007,.05,.063,z*.0815,z*.0855,'#3c3f44')});cyl('b',.0045,.012,8,'y',bxc,.077,z*.06,'#55585d')});
    bx('b',bxc-.012,bxc+.012,.066,YBs+.002,-.078,.078,'#2b2d31');[-1,1].forEach(a=>cyl('w',.004,.156,8,'z',bxc+a*.022,.056,0,'#3a3c40'))});NS=false;
  if(ci<2){const a=cxc+.196,b=cxc+.224;bx('b',a,b,.122,.238,-.056,.056,'#2d2f33');[.205,.215].forEach(x=>bx('b',cxc+x-.0015,cxc+x+.0015,.12,.24,-.059,.059,'#202226'))}
  /* roof: the pantograph on the middle car (モハ), roof coolers on the others */
  if(ci===1){panto(cxc-.06);[.04,.1,.155].forEach(x=>acU(cxc+x,.026,.04,.012,'#c9ccce'))}else[-.15,-.075,0,.075,.15].forEach(x=>acU(cxc+x,.026,.04,.012,'#c9ccce'))});
const VC=o=>TM('#ffffff',Object.assign({vertexColors:true},o));
const MAT={b:VC({roughness:.5,metalness:0,flatShading:true}),w:VC({roughness:.5,metalness:.4,flatShading:true}),
  gl:TM(lit?'#ffe3a8':'#2f3b47',lit?{emissive:'#ffbe6a',emissiveIntensity:.95,roughness:.35}:{roughness:.12,metalness:.25}),cg:TM('#1d2731',{roughness:.1,metalness:.3})};
[0,1].forEach(e=>{const hm=TM('#cfcfc8',{emissive:'#fff2a8',emissiveIntensity:0}),tm=TM('#4a1512',{emissive:'#ff2414',emissiveIntensity:0});MAT['h'+e]=hm;MAT['t'+e]=tm;LT.push({s:e?1:-1,hm,tm})});
let TCtris=0,TCcalls=0;const scl=g=>g.translate(0,-Y0,0).scale(1,SC,SC).translate(0,Y0,0);
Object.keys(MAT).forEach(k=>{const L=(GE[k]||[]).map(scl);const R=RW[k];if(R&&R.p.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(R.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(R.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(R.c,3));L.push(scl(g))}
  (GN[k]||[]).forEach(g=>L.push(g));if(!L.length)return;const g=BGU.mergeGeometries(L,false);g.translate(0,0,TZ);g.computeBoundingSphere();const m=new THREE.Mesh(g,MAT[k]);m.castShadow=true;m.receiveShadow=k==='b';tr.add(m);TCtris+=g.attributes.position.count/3;TCcalls++});
R3.trainInfo={tris:TCtris,calls:TCcalls,shoe:Y0+(SHOE-Y0)*SC+NTY,roof:Y0+(roofY(0)-Y0)*SC+NTY,floor:Y0+(.117-Y0)*SC+NTY,half:L2*SC};
tr.position.y=NTY;
/* head lights lead, tail lights trail (set from the run's direction in the train's animation) */
const TCL=(t,x,xAt)=>{const v=xAt(t+120)-x;if(Math.abs(v)>1e-5)TCL.dir=v>0?1:-1;const dir=TCL.dir||1;LT.forEach(o=>{const hd=o.s===dir;o.hm.emissiveIntensity=hd?(lit?1.6:.7):0;o.hm.color.set(hd?'#fff6c8':'#bdbdb6');o.tm.emissiveIntensity=hd?0:(lit?1.5:.8);o.tm.color.set(hd?'#4a1512':'#ff3a2a')})};

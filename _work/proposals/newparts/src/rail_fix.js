/* [rail-fix] the line's joins, shared by the comparison page (#C1+) and the app fix: a level-crossing deck at rail-top height (rails run on through the road and the pavements at the
   same gauge and height as on the ballast; crossing panels flush with the rail heads between and beside them, 6 mm flangeways inside the rails; the panels reach .11 from the track; from there one long even grade down to the road, as long as the cell allows (W, to the cell's edge: .41 on the comparison page, .5 in the app),
   and at the same grade down to the pavement until it meets it; the posts stand beyond the pavement's grade);
   the plot's track and wires carried over the 4 cm strip to the next cell; a simple catenary (messenger straight above the contact wire, hung under each mast's bracket, droppers, a steady arm
   from the brace to the contact wire, above the pantograph's shoe); and at a dead end a terminal anchor: the wires end in insulators tied to an end mast beyond the buffer stop, guyed to the ground. */
const RFP=(()=>{if(typeof npAcc==='function')return npAcc();const P={box:(w,h,d,c,x,yy,z)=>{B(w,h,d,c,x,yy,z,{},true);return P},geo:(gg,c)=>{add(gg,c,0,0,0,{},true);return P},mesh(){}};return P})();
const RTOP=.062,RBOT=.05,RWC='#3b3f46',RFX=window.__rfX||(window.__rfX=[]);
const RFrod=(a,b,r,c)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),d=Bv.clone().sub(A),L=d.length(),gg=new THREE.CylinderGeometry(r,r,L,6);
  gg.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));gg.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2);RFP.geo(gg,c)};
/* a ramp: its profile in (distance from the track, height) from ya at wa down to nothing at wb, standing on yl, between x0 and x1 */
const RFwedge=(x0,x1,wa,wb,ya,yl)=>{const s=new THREE.Shape([new THREE.Vector2(wa,yl),new THREE.Vector2(wb,yl),new THREE.Vector2(wa,ya)]),e=new THREE.ExtrudeGeometry(s,{depth:x1-x0,bevelEnabled:false});e.rotateY(-Math.PI/2);e.translate(x1,0,TZ);return e};
/* the crossing deck on a road cell (road surface yr, pavements .37 .. .5 from the road's centre, .035 high) */
const RFdeck=(lx,yr,ts=0,W=.41)=>{/* ts: the side where a tunnel portal stands .072 inside the cell's end: the deck stops at its face (the dark mouth stands 4 mm proud of it) */const yp=yr+.035,xa=lx-.5+(ts<0?.076:0),xb=lx+.5-(ts>0?.076:0),xc=(xa+xb)/2,xw=xb-xa,BASE='#3b3d42',PAN='#8d9096',ASP='#5c6068',PAV='#dcdcd8';
  RFP.box(.74,RBOT-yr,.22,BASE,lx,yr,TZ);[-1,1].forEach(s=>{const a=s<0?xa:lx+.37,b=s<0?lx-.37:xb;RFP.box(b-a,RBOT-yp,.22,BASE,(a+b)/2,yp,TZ)});
  RFP.box(xw,RTOP-RBOT,.116,PAN,xc,RBOT,TZ);[-1,1].forEach(s=>RFP.box(xw,RTOP-RBOT,.034,PAN,xc,RBOT,TZ+s*.093));
  const wp=.11+(W-.11)*(RTOP-yp)/(RTOP-yr);[-1,1].forEach(s=>{/* the road's ramp 1 mm short of each kerb, so its slope never shares a plane with the pavement's */RFP.geo(RFwedge(lx-.369,lx+.369,s*.11,s*W,RTOP,yr),ASP);[-1,1].forEach(k=>RFP.geo(k<0?RFwedge(xa,lx-.37,s*.11,s*wp,RTOP,yp):RFwedge(lx+.37,xb,s*.11,s*wp,RTOP,yp),PAV))});
  g.updateMatrix();RFX.push({p:new THREE.Vector3(lx,yr,TZ).applyMatrix4(g.matrix),hx:Math.cos(face),hz:-Math.sin(face),H:RTOP-yr,W})};
/* cars ride over the deck: pitched along the line through the surface under the axles (.1 ahead and behind the centre), lifted where the grade's crest would rise above that line */
window.__rfH=(x,z,hx,hz)=>{const h=(px,pz)=>{let m=0;for(const d of window.__rfX||[]){const dx=px-d.p.x,dz=pz-d.p.z,al=dx*d.hx+dz*d.hz;if(Math.abs(al)>.5)continue;const n=Math.abs(dz*d.hx-dx*d.hz),v=n<.11?d.H:n<d.W?d.H*(d.W-n)/(d.W-.11):0;if(v>m)m=v}return m};
  const hf=h(x+hx*.1,z+hz*.1),hb=h(x-hx*.1,z-hz*.1);let up=0;for(let k=-4;k<=4;k++){const u=k*.025,v=h(x+hx*u,z+hz*u)-((hf+hb)/2+(hf-hb)*u/.2);if(v>up)up=v}return [(hf+hb)/2+up,Math.atan2(hf-hb,.2)]};
/* the 4 cm strip between the plot's edge (.96) and the next cell (1): bed, ballast and rails */
const RFgap=sg=>{const x=sg*.98;RFP.box(.04,.04,.36,'#9c968c',x,0,TZ);RFP.box(.04,.006,.3,'#8a847a',x,.04,TZ);/* the plot's last sleeper on the + side reaches .965: the rail runs on over it at the same head height */[-1,1].forEach(e=>{if(sg>0){RFP.box(.005,.008,.012,'#c3c7cd',.9625,.054,TZ+e*.07);RFP.box(.035,.012,.012,'#c3c7cd',.9825,RBOT,TZ+e*.07)}else RFP.box(.04,.012,.012,'#c3c7cd',x,RBOT,TZ+e*.07)})};
/* contact wire (.468 .. .472) and messenger (.4865 .. .4895) straight above it, droppers between them about every .12 */
const RFwire=(x0,x1)=>{const L=x1-x0;if(L<1e-4)return;const cx=(x0+x1)/2;RFP.box(L,.004,.004,RWC,cx,.468,TZ);RFP.box(L,.003,.003,RWC,cx,.4865,TZ);
  const n=Math.max(1,Math.round(L/.12));for(let k=0;k<n;k++)RFP.box(.0012,.0145,.0012,RWC,x0+(k+.5)*L/n,.472,TZ)};
/* on each mast: a hanger from the bracket (.494) down to the messenger, and a steady arm from the brace to the top of the contact wire (10 mm above the pantograph's shoe where the shoe passes) */
const RFmast=mx=>{RFP.box(.006,.0045,.006,'#5c636c',mx,.4895,TZ);RFrod([mx,.4888,TZ-.1062],[mx,.4737,TZ-.0005],.0015,'#7d858f')};
/* a dead end (buffer stop .12 before the line's end xe): end mast .055 before xe, the wires end .03 before it in insulators tied to the mast, a guy behind it to a ground anchor */
const RFend=(xe,sg)=>{const xm=xe-sg*.055,xi=xm-sg*.03,mz=TZ-.2,gy=x=>Math.abs(x)<.95?.03:0,y0=gy(xm);
  RFP.geo(new THREE.CylinderGeometry(.012,.014,.53-y0,8).translate(xm,(y0+.53)/2,mz),'#7d858f');
  [.47,.488].forEach(wy=>{RFP.geo(new THREE.CylinderGeometry(.004,.004,.014,8).rotateZ(Math.PI/2).translate(xi+sg*.007,wy,TZ),'#6b4a3a');RFrod([xi+sg*.0155,wy,TZ],[xm,wy,mz+.0125],.0015,'#5c636c')});
  const ax=xm+sg*.04,az=TZ-.34,hx=ax-xm,hz=az-mz,hn=Math.hypot(hx,hz);const ay=gy(ax);RFrod([xm+hx/hn*.0125,.5,mz+hz/hn*.0125],[ax,ay+.0125,az],.0012,'#5c636c');RFP.box(.016,.012,.016,'#9a9690',ax,ay,az);return xi};

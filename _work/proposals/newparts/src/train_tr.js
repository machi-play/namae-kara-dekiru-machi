/* [newparts] the train when fixed: raised so its floor (the door sills) is level with the platform deck, on bogies with wheels on the rails; a single-arm pantograph whose shoe touches the wire;
   white headlights at the leading end and red tail lights at the trailing end */
const TMN=TM,MN=(...a)=>{const o=M(...a);o.userData.np=1;return o},NTY=NPF?.023:-.038,LT=[],dark2=TM('#2a2c31'),WG=new THREE.CylinderGeometry(.017,.017,.008,10).rotateX(Math.PI/2);
const NPseg=(a,b,th,m,dz=0)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy),o=MN(new THREE.BoxGeometry(th,L,th),m,(a[0]+b[0])/2,(a[1]+b[1])/2,TZ+dz);o.rotation.z=-Math.atan2(dx,dy);return o};
const NPpanto=cx=>{/* the base on the roof (roof top .266), a lower arm from the base to the knee, an upper arm from the knee to the shoe; the shoe's top is .2 mm under the wire's underside (.468 in the plot's frame) */
  MN(new THREE.BoxGeometry(.06,.01,.06),dark,cx,.271,TZ);const ht=.468-.0002-NTY,hc=ht-.002;/* the arms meet side by side at the knee (lower arm z +-.00425, upper arm .0045 .. .0085), their ends cut square: no part runs into another */NPseg([cx-.03,.2772],[cx+.035,.36],.0085,dark);NPseg([cx+.035,.36],[cx-.01,hc-.002],.004,dark,.0065);
  MN(new THREE.BoxGeometry(.008,.004,.09),TMN('#9a9ea6',{metalness:.6,roughness:.35}),cx-.01,hc,TZ);[-1,1].forEach(z=>MN(new THREE.BoxGeometry(.004,.012,.004),dark,cx-.01,hc-.008,TZ+z*.04))};
const NPlights=(s,nx)=>{const hm=TMN('#cfcfc8',{emissive:'#fff2a8',emissiveIntensity:0}),tm=TMN('#4a1512',{emissive:'#ff2414',emissiveIntensity:0});
  [-1,1].forEach(z=>{MN(SPH(.01,8,6),hm,nx+s*.028,.13,TZ+z*.055);MN(SPH(.008,8,6),tm,nx+s*.026,.13,TZ+z*.03)});LT.push({s,hm,tm})};
const NPbogie=(cx,s)=>{MN(new THREE.BoxGeometry(.07,.027,.15),dark,cx+s*.13,.0865,TZ);[-1,1].forEach(a=>[-1,1].forEach(zz=>MN(WG,dark2,cx+s*.13+a*.022,.056,TZ+zz*.07)))};
const NPanim=(oN,oP,aN,aP)=>{const A=4800,S=4000,D=7200,Q=6000,W=4200,PER=A+S+D+Q+W,from=oN?aN:aP,to=oP&&oN?aP:from,still=!oN&&!oP;
  const md=ms=>((ms%PER)+PER)%PER,xAt=ms=>{if(still)return 0;ms=md(ms);if(ms<A)return from*(1-Math.sin(ms/16000/.3*Math.PI/2));if(ms<A+S)return 0;if(ms<A+S+D)return to*(1-Math.cos((ms/16000-.55)/.45*Math.PI/2));if(ms<A+S+D+Q)return to;return from};
  const quiet=ms=>{ms=md(ms);return ms>=A+S+D&&ms<A+S+D+Q};let dir=from<0?1:-1,lt=null;
  window.__npTrain={xAt,PER,A,S,D,Q,W,quiet,md,xs:{...xs},from,to,tr,g,XC};
  const f=t=>{const dt=lt==null?16:Math.max(0,Math.min(100,t-lt));lt=t;const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;
    const v=xAt(t+120)-x;if(Math.abs(v)>1e-5)dir=v>0?1:-1;else if(!quiet(t)){for(let k=1;k<=30;k++){const v2=xAt(t+k*200)-x;if(Math.abs(v2)>1e-4){dir=v2>0?1:-1;break}}}
    LT.forEach(o=>{const hd=o.s===dir;o.hm.emissiveIntensity=hd?(lit?1.6:.7):0;o.hm.color.set(hd?'#fff6c8':'#bdbdb6');o.tm.emissiveIntensity=hd?0:(lit?1.5:.8);o.tm.color.set(hd?'#4a1512':'#ff3a2a')});
    const kk=1-Math.pow(.92,dt/16.7);
    XC.forEach(X=>{let w=false;if(!quiet(t))/* on while the train will be within 1.18 of the road in the next 4.2 s, and until its tail (.65 from its centre) has cleared the road (.37 each side of it) by 4 cm */for(let k=0;k<=21&&!w;k++)if(Math.abs(xAt(t+k*200)-X.lx)<(k?1.18:1.06))w=true;
      if(w&&!X.warn)X.t0=t;X.warn=w;const cl=w&&t-X.t0>3000;let up=true,dn=true;
      X.arms.forEach(o=>{const op=-o.userData.e*(o.userData.up||1.4),tg=cl?0:op;o.rotation.z+=(tg-o.rotation.z)*kk;if(Math.abs(o.rotation.z-op)>.03)up=false;if(Math.abs(o.rotation.z)>.03)dn=false});X.up=up;X.down=dn;
      const ph=(t/350|0)%2;X.lamps.forEach(o=>{o.material.emissiveIntensity=w&&ph===(o.userData.m>0?0:1)?1.6:0;o.material.color.set(o.material.emissiveIntensity?'#ff3a2a':'#8a2520')});
      if(X.arrows[0])X.arrows.forEach((m,i)=>{const on=w&&(i===0?dir>0:dir<0);m.emissiveIntensity=on?1.4:0;m.color.set(on?'#ffb030':'#3a3326')})});
    window.__npTrainState={t,x,dir};};
  anim.push(f)};

/* [starsky] night-sky variants for 満天の星 (only when the night has fx 'stars'; v=0 keeps the app's sky).
   window.__starsky(THREE, v, q, T) -> null (v=0) or {css, bg(), points(dot), mwTex(), shader(sh), decorate(dm,anim,camera)}
   - the backdrop (screen-fixed, as in the app) is the photo's indigo-violet, lighter and more lavender toward the bottom, with a faint warm lilac glow at the foot
   - the Milky Way is painted on a strip along its own great circle (galactic longitude x latitude ±BM) and looked up by direction in the dome's shader: one continuous band all round the sky, no seam, nothing squashed at the poles
   - the stars are Points on the world-fixed dome (as in the app), in brightness tiers, a few tinted warm or blue-white, and many more crowded into the band (following its light, so they thin out in the dust lanes) */
window.__starsky=function(THREE,V,q,T){
  if(!V)return null;
  /* the Milky Way only on a moonless night (朔: T.cv 'nomoon'); with a moon up it is washed out: no band, and the stars a little fewer (x.75) and dimmer (x.85) */
  const band=!!(T&&T.cv&&T.cv.has('nomoon')),MS=band?1:.75,MA=band?1:.85;
  /* 1 = 写真に近い (photo-real, after the user's reference photos); 5 = 1旧, the earlier lavender version kept for comparison; 3 = 1 + shooting stars */
  const P={1:{style:'real',gain:.62,mw:1,N:80000,NM:30000,bg:2,meteors:0,shoot:0},
           5:{style:'photo',gain:.82,mw:1,N:16000,NM:3600,bg:1,meteors:2,shoot:0},
           2:{style:'illus',gain:.62,mw:1,N:8000,NM:2600,bg:1,meteors:0,shoot:0},
           3:{style:'real',gain:.62,mw:1,N:80000,NM:30000,bg:2,meteors:0,shoot:1},
           4:{style:'photo',gain:.82,mw:.5,N:9000,NM:2200,bg:.6,meteors:0,shoot:0}}[V];
  const V3=THREE.Vector3,gs=()=>(q()+q()+q()+q()-2)/2,gn=()=>Math.sqrt(-2*Math.log(1-q()))*Math.cos(6.2832*q()),G2=(x,s)=>Math.exp(-(x*x)/(2*s*s)),D2R=Math.PI/180;
  /* the same frame the app uses to turn the dome (ref: the feature's place, low in the upper sky of the starting view); at(x,y): right / down of it */
  const fu=.5,fv=.62,ph=fu*Math.PI*2,th=fv*Math.PI,ref=new V3(-Math.cos(ph)*Math.sin(th),Math.cos(th),Math.sin(ph)*Math.sin(th)),
    rt=new V3().crossVectors(ref,new V3(0,1,0)).normalize(),upv=new V3().crossVectors(rt,ref).normalize(),at=(x,y)=>ref.clone().addScaledVector(rt,x).addScaledVector(upv,-y).normalize();
  /* the galactic circle: through the upper middle of the view, running down to the right at ~50°; longitude 0 (the bright core) lies ~16° down along it */
  const A=at(-.06,-.2),tg=rt.clone().multiplyScalar(Math.cos(50*D2R)).addScaledVector(upv,-Math.sin(50*D2R));tg.addScaledVector(A,-tg.dot(A)).normalize();
  let G=new V3().crossVectors(A,tg).normalize(),lc=(P.style==='real'?24:16)*D2R,L0=A.clone().multiplyScalar(Math.cos(lc)).addScaledVector(tg,Math.sin(lc)).normalize();
  /* 斗: in the real sky the Big Dipper lies ~60° from the Milky Way's plane (toward the galactic north pole), so the two never meet. The band's pole is put 30° above the Dipper: the band then rings it 60° away,
     crossing the horizon diagonally to its left and right (turn the town a quarter to see it), high in the sky behind the starting view; its core sits just below the horizon on the right */
  if(T&&T.cv&&T.cv.has('dipper')){G=ref.clone().multiplyScalar(Math.cos(30*D2R)).addScaledVector(upv,Math.sin(30*D2R)).normalize();const t1=new V3().crossVectors(G,rt).normalize();if(t1.dot(upv)>0)t1.negate();L0=rt.clone().multiplyScalar(Math.cos(8*D2R)).addScaledVector(t1,Math.sin(8*D2R)).normalize()}
  const L1=new V3().crossVectors(G,L0).normalize();
  const BM=16;/* the strip covers latitude ±12° (the view is narrow: 28° high, so the band is a few degrees wide, as in a wide photo) */
  const dirLB=(l,b)=>{const cb=Math.cos(b*D2R);return L0.clone().multiplyScalar(cb*Math.cos(l*D2R)).addScaledVector(L1,cb*Math.sin(l*D2R)).addScaledVector(G,Math.sin(b*D2R))};
  /* the band's shape: brightest and widest at the core, a slow wave in its centre line */
  const E=l=>.36+.64*G2(l,24)+.1*G2(Math.abs(l)-140,25),SB=l=>1.7+2.1*G2(l,26),B0=l=>.5*Math.sin(l*D2R*3)+.3*Math.sin(l*D2R*9+1);
  /* the band is worked out as a field at low resolution (glow x mottling x dust, from wrapped value noise, so it joins up all round), scaled up smoothly into the strip, then the haze of tiny stars is added at full resolution */
  let strip=null,lum=null;const SW=4096,SH=384,kx=SW/360,ky=SH/(2*BM),LW=1024,LH=128,il=P.style==='illus';
  const noise=(seed,nx,ny)=>{const h=(i,j)=>{let a=(((i%nx)+nx)%nx)*374761393+j*668265263+seed*1442695041|0;a=Math.imul(a^a>>>13,1274126177);return((a^a>>>16)>>>0)/4294967296},s=t=>t*t*(3-2*t);
    return (x,y)=>{/* x in 0..1 round the circle, y in cells */const X=x*nx,i=Math.floor(X),j=Math.floor(y),fx=s(X-i),fy=s(y-j);const a=h(i,j),b=h(i+1,j),c=h(i,j+1),d=h(i+1,j+1);return a+(b-a)*fx+(c-a)*fy+(a-b-c+d)*fx*fy}};
  const fbm=(seed,n0,oct)=>{const L=[];for(let o=0;o<oct;o++)L.push(noise(seed+o*101,n0<<o,0));return (l,b)=>{let v=0,w=.5,tw=0;for(let o=0;o<oct;o++){v+=w*L[o]((l+180)/360,(b+40)*(n0<<o)/360);tw+=w;w*=.5}return v/tw}};
  const sst=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
  const paint=()=>{const seed=(q()*1e6)|0,M=fbm(seed,il?60:120,il?2:5),Dn=fbm(seed+7,il?50:150,il?2:5),Pn=fbm(seed+13,90,4);
    const lo=new ImageData(LW,LH),ld=lo.data;lum=new Float32Array(LW*LH);let mx=0;
    const LAV=[118,116,200],PINK=[232,192,208],BEIGE=[236,214,210];
    for(let j=0;j<LH;j++){const b=BM-(j+.5)/LH*2*BM;for(let i=0;i<LW;i++){const l=(i+.5)/LW*360-180,c=B0(l),s=SB(l),e=E(l),d=b-c;
      let glow=e*(.22*G2(d,s*2.4)+.5*G2(d,s*1.15)+.38*e*G2(d,s*.55));
      let m=M(l,b);if(il)m=.5+(sst(.38,.46,m)+sst(.56,.64,m)-1)*.32;/* the illustrated band: two or three soft steps of light instead of fine mottling */
      glow*=il?.8+m*.45:.35+1.3*Math.pow(m,1.4);
      /* dust: a main lane wandering along the middle, broken where the noise is thin; a second lane beside it round the core (the Great Rift); dark patches inside the band */
      const dn=Dn(l,b),lc=.35*Math.sin(l/6)+.15*Math.sin(l/1.7),w=.32+.3*G2(l,24);
      let dust=(il?G2(d-lc,w)*.9:G2(d-lc,w*(.5+dn*1.1))*(.25+.75*sst(.3,.6,dn)))+(il?0:G2(d-lc-1.15,.28+.12*G2(l,12))*sst(.42,.66,Pn(l,b))*G2(l,20)*.9)+(il?0:sst(.62,.8,dn)*G2(d,s*1.1)*.45);
      glow*=(1-Math.min(.85,dust*(il?.7:.72)))*sst(BM,BM-4,Math.abs(b))*P.gain;/* fades out well before the strip's edge */
      const t=Math.min(1,G2(l,20)*G2(d,s*1.3)*1.2),u=il?.5:Pn(l,b);
      const col=[0,1,2].map(k=>LAV[k]+((u<.5?PINK:BEIGE)[k]-LAV[k])*t);
      const o=(j*LW+i)*4,g255=Math.min(1,glow*1.05);ld[o]=col[0]*g255;ld[o+1]=col[1]*g255;ld[o+2]=col[2]*g255;ld[o+3]=255;lum[j*LW+i]=glow;if(glow>mx)mx=glow}}
    for(let k=0;k<lum.length;k++)lum[k]/=mx||1;
    const lc=document.createElement('canvas');lc.width=LW;lc.height=LH;lc.getContext('2d').putImageData(lo,0,0);
    const c=document.createElement('canvas');c.width=SW;c.height=SH;const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(lc,0,0,SW,SH);
    /* the haze of tiny stars in the band, added straight into the pixels (fewer in the dust) */
    if(!il){const im=g.getImageData(0,0,SW,SH),pd=im.data;for(let k=0;k<60000;k++){const l=q()*360-180,b=B0(l)+gn()*SB(l)*.9;if(Math.abs(b)>=BM)continue;const w=lumAt(l,b);if(q()>w*1.3)continue;
        const x=Math.floor((l+180)*kx),y=Math.floor((BM-b)*ky),o=(y*SW+x)*4,a=(30+q()*70)*Math.min(1,w*1.5+.2);pd[o]=Math.min(255,pd[o]+a);pd[o+1]=Math.min(255,pd[o+1]+a*.96);pd[o+2]=Math.min(255,pd[o+2]+a*.92)}g.putImageData(im,0,0)}
    strip=c};
  const lumAt=(l,b)=>{const W=LWr||LW,H=LHr||LH,x=Math.min(W-1,Math.max(0,Math.floor((l+180)/360*W))),y=Math.min(H-1,Math.max(0,Math.floor((BM-b)/(2*BM)*H)));return lum[y*W+x]};
  /* ---- 写真に近い (real): a photo-real band, worked out per pixel from noise ----
     brightness: an fBm of knots and clouds inside an envelope that is brightest, widest and warmest at the core (low over the horizon) and fades and cools along the band;
     dust: ridged, domain-warped fBm gives branching dark filaments plus the long Great Rift; the band's edge is frayed by noise; a faint salmon-pink nebulosity is mixed in;
     the field is computed at 2048x256 (only where the band has any light), scaled up into the 4096x384 strip, then grain and a haze of unresolved stars are added */
  const real=P.style==='real';
  const ER=l=>.13+.87*Math.pow(G2(l,l<0?17:26),1.15)+.05*G2(Math.abs(l)-150,30),SBR=l=>1.15+1.8*G2(l,22);
  const tbl=(seed,nx,ny)=>{const t=new Float32Array(nx*ny);let a=seed|0;for(let i=0;i<t.length;i++){a=a+0x6D2B79F5|0;let x=Math.imul(a^a>>>15,1|a);x=x+Math.imul(x^x>>>7,61|x)^x;t[i]=((x^x>>>14)>>>0)/4294967296}return t};
  /* value noise wrapped round the circle in x (longitude), oct octaves; n0 cells round 360° at the first octave */
  const vn=(seed,n0,oct,ay=1)=>{const T=[];for(let o=0;o<oct;o++){const nx=n0<<o,ny=Math.ceil(2*(BM+2)*nx*ay/360)+3;T.push([tbl(seed+o*977,nx,ny),nx,ny])}
    return (l,b,ridge)=>{let v=0,w=.5,tw=0;for(let o=0;o<oct;o++){const [t,nx,ny]=T[o],X=(l+180)/360*nx,Y=(b+BM+2)*nx*ay/360,i=Math.floor(X),j=Math.min(ny-2,Math.max(0,Math.floor(Y))),fx=X-i,fy=Math.min(1,Math.max(0,Y-j)),sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy),i0=((i%nx)+nx)%nx,i1=(i0+1)%nx;
      const a=t[j*nx+i0],bb=t[j*nx+i1],c=t[(j+1)*nx+i0],d=t[(j+1)*nx+i1];let n=a+(bb-a)*sx+(c-a)*sy+(a-bb-c+d)*sx*sy;if(ridge){n=1-Math.abs(2*n-1);n*=n}v+=w*n;tw+=w;w*=.5}return v/tw}};
  const paintReal=()=>{const sd=(q()*1e6)|0,FW=2048,FH=256,
      CL=vn(sd,80,5,1.6),WX=vn(sd+1,30,3,2),WY=vn(sd+2,30,3,2),RD=vn(sd+3,45,5,2.6),RF=vn(sd+4,26,4,2.2),NB=vn(sd+5,24,3,1.5),ED=vn(sd+6,50,3,1.5);
    const fld=new Float32Array(FW*FH*3);lum=new Float32Array(FW*FH);LWr=FW;LHr=FH;let mx=0;
    const COOL=[118,132,200],WARM=[255,196,128],CORE=[255,214,160],SAL=[240,112,110];
    for(let j=0;j<FH;j++){const b=BM-(j+.5)/FH*2*BM;for(let i=0;i<FW;i++){const l=(i+.5)/FW*360-180,e=ER(l),s=SBR(l),d0=b-B0(l);if(G2(d0,s*2.6)*e<.004)continue;
      /* frayed edges: the band's width wobbles with noise */
      const ed=ED(l,b),d=d0/(1+.45*(ed-.5));
      let glow=e*(.16*G2(d,s*2.1)+.5*G2(d,s*1.0)+.55*e*G2(d,s*.42));
      const cl=CL(l,b);glow*=.12+2.1*Math.pow(cl,2.3);/* knots and star clouds */
      /* dust: warped ridged filaments (branching), the long rift along the middle, and a broad dark patch here and there */
      const wl=l+(WX(l,b)-.5)*3,wb=b+(WY(l,b)-.5)*1.6,rd=RD(wl,wb,true),rf=RF(wl,wb);
      const fil=sst(.56,.86,rd)*G2(d,s*1.25)*(.55+.45*G2(l,35)),rift=G2(d-(.45*Math.sin(l/7)+(WY(l*1.7,b)-.5)*2.4),(.3+.3*G2(l,20))*(.5+rf))*sst(.4,.66,rf),patch=sst(.6,.8,rf)*G2(d,s*.9)*.6;
      const dust=Math.min(.94,fil*.9+rift*.85+patch);glow*=1-dust;
      glow*=sst(BM,BM-4,Math.abs(b))*P.gain;
      /* colour: warm golden-beige at the core, cooler grey-blue out along the band and at its edges; a little salmon nebulosity in places */
      const wt=Math.min(1,Math.pow(G2(l,22),.9)*Math.pow(G2(d,s*1.3),.7)*1.05),hot=G2(l,9)*G2(d,s*.6),nb=sst(.46,.74,NB(l,b))*G2(d,s*1.6)*(.3+.7*G2(l,40))*(1-dust*.6);
      const o=(j*FW+i)*3;for(let k=0;k<3;k++){const c=COOL[k]+(WARM[k]-COOL[k])*wt;fld[o+k]=(c+(CORE[k]-c)*hot)*glow+SAL[k]*nb*.3*P.gain}
      const L=glow+nb*.05;lum[j*FW+i]=L;if(L>mx)mx=L}}
    for(let k=0;k<lum.length;k++)lum[k]/=mx||1;
    const lo=new ImageData(FW,FH),ld=lo.data;for(let k=0;k<FW*FH;k++){const o=k*3,p=k*4;/* a soft shoulder instead of clipping: bright parts roll off */for(let c=0;c<3;c++){const v=fld[o+c]/255;ld[p+c]=255*(1-Math.exp(-v*1.6))/(1-Math.exp(-1.6))}ld[p+3]=255}
    const lc2=document.createElement('canvas');lc2.width=FW;lc2.height=FH;lc2.getContext('2d').putImageData(lo,0,0);
    const c=document.createElement('canvas');c.width=SW;c.height=SH;const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(lc2,0,0,SW,SH);
    const im=g.getImageData(0,0,SW,SH),pd=im.data;
    /* grain where the band has light, and a haze of unresolved stars (denser in the bright clouds, few in the dust) */
    for(let y=0;y<SH;y++){const fy=Math.min(FH-1,(y*FH/SH)|0);for(let x=0;x<SW;x++){const w=lum[fy*FW+((x*FW/SW)|0)];if(w<.02)continue;const o=(y*SW+x)*4,n=(q()-.5)*26*Math.sqrt(w);pd[o]=Math.max(0,Math.min(255,pd[o]+n));pd[o+1]=Math.max(0,Math.min(255,pd[o+1]+n));pd[o+2]=Math.max(0,Math.min(255,pd[o+2]+n))}}
    for(let k=0;k<160000;k++){const l=q()*360-180,b=B0(l)+gn()*SBR(l)*1.1;if(Math.abs(b)>=BM)continue;const w=lumAt(l,b);if(q()>w*1.4)continue;
      const x=Math.floor((l+180)*kx),y=Math.floor((BM-b)*ky),o=(y*SW+x)*4,a=(18+q()*60)*Math.min(1,w*1.6+.15),wr=G2(l,24);pd[o]=Math.min(255,pd[o]+a);pd[o+1]=Math.min(255,pd[o+1]+a*(.95-.05*wr));pd[o+2]=Math.min(255,pd[o+2]+a*(.95-.2*wr))}
    g.putImageData(im,0,0);strip=c};
  let LWr=0,LHr=0;
  if(band)(P.style==='real'?paintReal:paint)();
  const spr=(S,fn)=>{const c=document.createElement('canvas');c.width=c.height=S;fn(c.getContext('2d'),S);const t=new THREE.CanvasTexture(c);return t};
  const crisp=spr(32,(x,S)=>{const g=x.createRadialGradient(S/2,S/2,0,S/2,S/2,S/2);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.42,'rgba(255,255,255,.95)');g.addColorStop(.62,'rgba(255,255,255,.25)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,S,S)});
  /* a four-pointed twinkle with a soft halo (the illustrated bright stars) */
  const twk=spr(64,(x,S)=>{const o=S/2,h=x.createRadialGradient(o,o,0,o,o,o*.5);h.addColorStop(0,'rgba(255,255,255,.55)');h.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=h;x.fillRect(0,0,S,S);
    x.fillStyle='#fff';x.beginPath();for(let k=0;k<4;k++){const a=k*Math.PI/2;x.lineTo(o+Math.cos(a)*o*.98,o+Math.sin(a)*o*.98);x.quadraticCurveTo(o,o,o+Math.cos(a+Math.PI/2)*o*.98,o+Math.sin(a+Math.PI/2)*o*.98)}x.closePath();x.fill();
    const c=x.createRadialGradient(o,o,0,o,o,o*.16);c.addColorStop(0,'#fff');c.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=c;x.beginPath();x.arc(o,o,o*.16,0,7);x.fill()});
  /* a bright star as a camera sees it: a hard core in a soft halo */
  const glo=spr(64,(x,S)=>{const o=S/2,h=x.createRadialGradient(o,o,0,o,o,o);h.addColorStop(0,'rgba(255,255,255,1)');h.addColorStop(.12,'rgba(255,255,255,.95)');h.addColorStop(.22,'rgba(255,255,255,.35)');h.addColorStop(.5,'rgba(255,255,255,.08)');h.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=h;x.fillRect(0,0,S,S)});
  const twinkles=[];
  return {_strip:()=>strip,
    css:P.bg===2?'linear-gradient(#05081a,#0c1434 45%,#17214c 80%,#232a50)':P.bg<1?'linear-gradient(#1a1d55,#3a3d86 60%,#5c5aa0)':'linear-gradient(#1c1f5a,#2a2f7a 30%,#4a4c94 62%,#6865ab 86%,#7a74b6)',
    bg(g,gr,W,H){if(P.bg===2){/* 写真に近い: deep navy to near-black, only a little lighter toward the horizon, with a faint warm skyglow at the foot */
        [[0,'#05081a'],[.45,'#0c1434'],[.8,'#17214c'],[1,'#232a50']].forEach(s=>gr.addColorStop(...s));g.fillStyle=gr;g.fillRect(0,0,W,H);const w=g.createLinearGradient(0,H*.75,0,H);w.addColorStop(0,'rgba(120,96,96,0)');w.addColorStop(1,'rgba(120,96,96,.16)');g.fillStyle=w;g.fillRect(0,H*.75,W,H*.25);return}
      if(P.bg<1){[[0,'#1a1d55'],[.35,'#24286c'],[.7,'#3a3d86'],[1,'#5c5aa0']].forEach(s=>gr.addColorStop(...s))}
      else [[0,'#1c1f5a'],[.3,'#2a2f7a'],[.62,'#4a4c94'],[.86,'#6865ab'],[1,'#7a74b6']].forEach(s=>gr.addColorStop(...s));
      g.fillStyle=gr;g.fillRect(0,0,W,H);
      /* the faint warm lilac glow just above the skyline */const w=g.createLinearGradient(0,H*.7,0,H);w.addColorStop(0,'rgba(214,168,206,0)');w.addColorStop(1,`rgba(214,168,206,${.2*P.bg})`);g.fillStyle=w;g.fillRect(0,H*.7,W,H*.3)},
    mwTex(){if(!band){const t=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1);t.needsUpdate=true;return t}const t=new THREE.CanvasTexture(strip);t.wrapS=THREE.RepeatWrapping;t.wrapT=THREE.ClampToEdgeWrapping;t.minFilter=THREE.LinearFilter;t.generateMipmaps=false;return t},
    shader(sh){Object.assign(sh.uniforms,{uG:{value:G},uL0:{value:L0},uL1:{value:L1},uBm:{value:BM*D2R}});
      sh.fragmentShader=sh.fragmentShader.replace('#include <map_pars_fragment>','#include <map_pars_fragment>\nuniform vec3 uG,uL0,uL1;uniform float uBm;')
        .replace('#include <map_fragment>','#ifdef USE_MAP\n{vec3 n=normalize(vSP);float b=asin(clamp(dot(n,uG),-1.,1.));float l=atan(dot(n,uL1),dot(n,uL0));\nvec4 s=texture2D(map,vec2(l/6.2831853+.5,b/(2.*uBm)+.5));diffuseColor*=s*step(abs(b),uBm);}\n#endif')},
    points(dot){const il=P.style==='illus';
      /* tiers: [share or count, size px, alpha range, texture] */
      const rl=P.style==='real';
      /* real: a power-law of brightness: tens of thousands of faint points, fewer bright ones with a halo and a range of colours */
      const TI=rl?[[.74,1.05,[.16,.48],dot],[.2,1.45,[.32,.75],dot],[.05,2.1,[.55,.95],crisp],[.01,2.9,[.8,1],crisp],[1000,4.4,[.8,1],glo],[220,6.5,[.85,1],glo]]:il?[[.6,1.5,[.3,.7],dot],[.33,2.3,[.55,.95],crisp],[.07,3.2,[.85,1],crisp],[260,10,[.75,1],twk],[200,7,[.65,.95],twk]]
                 :[[.6,1.35,[.3,.75],dot],[.3,1.9,[.5,.9],dot],[.085,2.7,[.75,1],crisp],[.015,3.6,[.9,1],crisp],[200,5.2,[.85,1],dot]];
      const L=TI.map(()=>({p:[],c:[]}));
      const tint=(a,big)=>{const t=q();if(rl){/* colour by temperature: blue-white, white, pale yellow, a few orange */if(t<.3)return [a*.68,a*.82,a];if(t<.3&&big)return [a,a*.72,a*.45];if(t<.45)return [a,a*.95,a*.82];return [a*.94,a*.96,a]}if(big&&t<.28)return [a,a*.8,a*.58];if(big&&t<.55)return [a*.8,a*.88,a];return [a,a*(.94+q()*.06),a*(.86+q()*.14)]};
      const put=(ti,d)=>{const [,,[a0,a1]]=TI[ti],a=(a0+q()*(a1-a0))*MA,big=ti>=TI.length-2||(ti===2&&q()<.25);L[ti].p.push(d.x,d.y,d.z);L[ti].c.push(...tint(a,big))};
      /* spread evenly all round */
      for(let k=0;k<P.N*MS;k++){const u=q()*2-1,t=q()*6.2832,r=Math.sqrt(1-u*u),d=new V3(r*Math.cos(t),u,r*Math.sin(t));let x=q(),ti=0;while(ti<2&&x>TI[ti][0]){x-=TI[ti][0];ti++}if(ti===2&&x>TI[2][0])ti=3;if(TI[ti][0]>=1)ti=2;put(ti,d)}
      for(let ti=0;ti<TI.length;ti++)if(TI[ti][0]>=1)for(let k=0;k<TI[ti][0]*MS;k++){const u=q()*2-1,t=q()*6.2832,r=Math.sqrt(1-u*u);put(ti,new V3(r*Math.cos(t),u,r*Math.sin(t)))}
      /* crowded into the Milky Way, following its light (fewer in the dust lanes) */
      let n=0;if(band)for(let it=0;it<P.NM*12&&n<P.NM;it++){const l=q()*360-180,b=B0(l)+gn()*(rl?SBR(l)*1.1:SB(l)*.9);if(Math.abs(b)>=BM)continue;const w=Math.pow(lumAt(l,b),rl?.8:1.1);if(q()>w*(rl?1.2:1.6))continue;n++;const x=q();put(rl?(x<.8?0:x<.97?1:2):(x<.62?0:x<.93?1:2),dirLB(l,b))}
      const grp=new THREE.Group();L.forEach((s,ti)=>{if(!s.p.length)return;const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(s.p,3));ge.setAttribute('color',new THREE.Float32BufferAttribute(s.c,3));
        const m=new THREE.Points(ge,new THREE.PointsMaterial({size:TI[ti][1],sizeAttenuation:false,map:TI[ti][3],vertexColors:true,blending:THREE.AdditiveBlending,depthWrite:false,depthTest:false,fog:false,toneMapped:false}));m.renderOrder=-10;m.frustumCulled=false;grp.add(m);
        if(TI[ti][3]===twk)twinkles.push([m,TI[ti][1],ti*2.1])});
      return grp},
    decorate(dm,anim,camera){dm.material.color.setScalar(band?P.mw:0);
      /* a thin streak on the dome from direction p0 to p1: a bright head fading along a tail; soft across its width */
      const streak=()=>{const ge=new THREE.BufferGeometry(),pos=new Float32Array(6*3),col=new Float32Array(6*3);ge.setAttribute('position',new THREE.BufferAttribute(pos,3));ge.setAttribute('color',new THREE.BufferAttribute(col,3));
        ge.setIndex([0,1,3,1,4,3,1,2,4,2,5,4]);const m=new THREE.Mesh(ge,new THREE.MeshBasicMaterial({vertexColors:true,blending:THREE.AdditiveBlending,transparent:false,depthWrite:false,depthTest:false,fog:false,toneMapped:false,side:THREE.DoubleSide}));m.renderOrder=-10;m.frustumCulled=false;dm.add(m);
        m.userData.set=(p0,p1,a,w=.0026)=>{const r=.97;[p0,p1].forEach((p,i)=>{const t=new V3().subVectors(p1,p0),s=new V3().crossVectors(p,t).normalize().multiplyScalar(w);[-1,0,1].forEach((k,j)=>{const v=p.clone().normalize().addScaledVector(s,k).normalize().multiplyScalar(r);pos.set([v.x,v.y,v.z],(i*3+j)*3);
          const c=j===1?(i?a:a*.04):0;col.set([c*.95,c*.97,c],(i*3+j)*3)})});ge.attributes.position.needsUpdate=true;ge.attributes.color.needsUpdate=true};return m};
      /* the photo's two faint meteors near the band */
      if(P.meteors){streak().userData.set(dirLB(-7,6),dirLB(-5.4,7.6),.26,.0016);streak().userData.set(dirLB(10,-6.5),dirLB(11.4,-4.8),.2,.0015)}
      /* an occasional slow shooting star in the part of the sky in view: about one in 10 s, 1.6 s long, fading in and out */
      if(P.shoot){const m=streak();m.visible=false;let next=0,st=null;const iq=new THREE.Quaternion();
        const spawn=(t,x,y,ang,sx)=>{const un=(a,b)=>new V3(a,b,.5).unproject(camera).sub(camera.position).normalize();iq.copy(dm.quaternion).invert();
          const p0=un(x,y).applyQuaternion(iq),p1=un(x+sx*Math.cos(ang)*.1,y-Math.sin(ang)*.1).applyQuaternion(iq);return {t0:t,p0,ax:new V3().crossVectors(p0,p1).normalize()}};
        const f=t=>{if(!t){m.visible=false;return}let k;const F=window.__shootFix;/* test shots only: a fixed streak at a given moment */
          if(F){if(!st||st.F!==F){st=spawn(t,F.x,F.y,F.ang,F.sx);st.F=F}k=F.k}
          else{if(!next)next=t+2500;if(!st&&t>next)st=spawn(t,(Math.random()-.5)*1.3,.25+Math.random()*.6,(25+Math.random()*35)*D2R,Math.random()<.5?-1:1);if(!st)return;k=(t-st.t0)/1800;if(k>=1){st=null;m.visible=false;next=t+6000+Math.random()*8000;return}}
          /* the head runs ~10° along a great circle; the tail grows to ~5° behind it; the whole streak fades in and out */
          const e=Math.sin(Math.PI*Math.min(1,k)),h=1.5+10*k,head=st.p0.clone().applyAxisAngle(st.ax,h*D2R),tail=st.p0.clone().applyAxisAngle(st.ax,Math.max(0,h-5*Math.min(1,k*2.5))*D2R);
          m.userData.set(tail,head,.7*e,.002);m.visible=true};anim.push(f)}
      if(twinkles.length)anim.push(t=>{twinkles.forEach(([m,s,o],i)=>{m.material.size=s*(1+.16*Math.sin(t*.0011+o))})})}};
};

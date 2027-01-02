        /* ==== [heart2] the plaza in winter (hv>=1), after snowy formal gardens (兼六園 and Japanese parks after snowfall, European box parterres under snow):
           clipped evergreens (box, Japanese holly, azalea) stay dark green; snow lies only on their tops, as caps; the stone keeps its colour;
           the paving is trodden clear along the walk. Snow is a pale blue-grey, shaded by height so it keeps its form.
           hedgeW is the app's hedgeM0 (the same blocks and bushes from the same random sequence) with winter greens and a snow cap on each block or bush,
           in one vertex-coloured mesh (so the app's snow cover passes over it); the surround calls HDG in place of hedgeM. ==== */
        const SNW='#d3dbe6',HWC=new Map(),hedgeW=(len,h,d,style)=>{len=Math.max(.06,Math.round(len*40)/40);const key=[len,h,d,style].join();
          if(!HWC.has(key)){const r=rng(Math.round(len*1000+h*77+d*31)+(style==='round'?11:0)),parts=[],G=['#3f7a34','#467f39','#3a7231','#4b863c'];
            /* colour by height between y0 and y1, k0 (dark) to k1 (light) */
            const paint=(geo,col,y0,y1,k0,k1)=>{geo.deleteAttribute('uv');geo.deleteAttribute('normal');const c=new THREE.Color(col),p=geo.attributes.position,ca=new Float32Array(p.count*3);
              for(let i=0;i<p.count;i++){const t=Math.min(1,Math.max(0,(p.getY(i)-y0)/(y1-y0))),k=k0+(k1-k0)*t;ca[i*3]=Math.min(1,c.r*k);ca[i*3+1]=Math.min(1,c.g*k);ca[i*3+2]=Math.min(1,c.b*k)}
              geo.setAttribute('color',new THREE.BufferAttribute(ca,3));parts.push(geo.index?geo.toNonIndexed():geo)};
            const nz=(x,y,z)=>{const v=Math.sin(x*91.7+y*47.3+z*13.1)*43758.5453;return v-Math.floor(v)-.5};
            /* snow: shaded by height, and patchy (about a quarter of its points let the green through) */
            const GS=new THREE.Color('#62805a'),snow=(geo,y0,y1)=>{paint(geo,SNW,y0,y1,.8,1);const g2=parts[parts.length-1],p=g2.attributes.position,ca=g2.attributes.color,c=new THREE.Color();
              for(let i=0;i<p.count;i++){const t=nz(p.getX(i)*1.7,p.getY(i)*.3,p.getZ(i)*2.3);if(t>.22){c.fromBufferAttribute(ca,i).lerp(GS,.6);ca.setXYZ(i,c.r,c.g,c.b)}}};
            if(style==='round'){const n=Math.max(1,Math.round(len/(h*1.2)));
              for(let q=0;q<n;q++){const rr=Math.min(h*.62,d*.62)*(.9+r()*.2),ax=len/n*.62,ay=rr*1.05,az=d*.58,cx=-len/2+(q+.5)*len/n,cy=rr*.95;
                const b=new THREE.IcosahedronGeometry(1,2).scale(ax,ay,az).translate(cx,cy,0),P=b.attributes.position;
                for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),e=nz(x,y,z)*.006;P.setXYZ(i,x+e,Math.max(0,y+e),z+e)}paint(b,G[q%G.length],0,h*1.4,.8,1.04);
                /* the cap: the bush's crown down to ~55° from the top, thickest at the crown and thinning to its edge (still clear of the bush's .003 roughness) */
                const TM=.8,c=new THREE.SphereGeometry(1,14,5,0,Math.PI*2,0,TM),C=c.attributes.position;
                for(let i=0;i<C.count;i++){const x=C.getX(i),y=C.getY(i),z=C.getZ(i),f=1.06+.1*(1-Math.acos(Math.min(1,y))/TM)+nz(x+q,y,z)*.02;C.setXYZ(i,cx+x*ax*f,cy+y*ay*f,z*az*f)}
                snow(c,cy+ay*.65,cy+ay*1.15)}}
            else{const n=Math.max(1,Math.round(len/Math.max(.09,h*1.3))),sl=len/n,R=Math.min(.016,h*.25,d*.25);
              for(let q=0;q<n;q++){const w=sl-.006,hh=h*(.96+r()*.06),b=new THREE.BoxGeometry(w,hh,d,5,4,4),P=b.attributes.position,hx=w/2-R,hy=hh/2-R,hz=d/2-R,cx=-len/2+(q+.5)*sl;
                for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),ix=Math.max(-hx,Math.min(hx,x)),iy=Math.max(-hy,Math.min(hy,y)),iz=Math.max(-hz,Math.min(hz,z)),v=new THREE.Vector3(x-ix,y-iy,z-iz);
                  if(v.lengthSq()>1e-9)v.setLength(R);const e=nz(x+q,y,z)*.002;P.setXYZ(i,ix+v.x+e,iy+v.y+e*.6+hh/2,iz+v.z+e)}
                b.translate(cx,0,0);paint(b,G[(q+Math.floor(r()*2))%G.length],0,h,.8,1.04);
                /* the cap: a cushion on the flat top, leaving the rounded shoulders green; its base sits .006 into the block */
                const cw=w-.012,cd=d-.016,c=new THREE.BoxGeometry(cw,1,cd,6,1,6),C=c.attributes.position;
                for(let i=0;i<C.count;i++){const x=C.getX(i),y=C.getY(i),z=C.getZ(i),u=Math.max(Math.abs(x)/(cw/2),Math.abs(z)/(cd/2));
                  C.setXYZ(i,cx+x,y>0?hh-.004+.016*(.3+.7*(1-u**4))+nz(x+q,1,z)*.003:hh-.006,z)}
                snow(c,hh-.006,hh+.012)}}
            const geo=BGU.mergeGeometries(parts);geo.computeVertexNormals();HWC.set(key,geo)}
          const m=new THREE.Mesh(HWC.get(key),mat('#ffffff',{vertexColors:true,flatShading:true,roughness:.9}));m.castShadow=m.receiveShadow=true;return m};
        const HDG=(len,h,d,fl,style)=>winter?hedgeW(len,h,d,style):hedgeM(len,h,d,fl,style);
        /* the surround's stone and paving in winter, set after it is built: the kerb, the planter and its cap read as light warm grey stone; the flagstones and the kerb top
           share one plan texture (their top faces' uv are the heart's own coords): the walk swept, with trodden patches left on it and a shaded bank of snow along the band and the bed,
           the way in and the benches' fronts trodden clear; only a dusting left on the kerb. These meshes are kept out of the app's snow cover (it would whiten them flat). */
        const SURW=sur=>{const HL0=window.__HZ.L,PS=1024,X=u=>(u*.5+.5)*PS,Yc=v=>(.5-v*.5)*PS,cv=()=>{const c=document.createElement('canvas');c.width=c.height=PS;return c};
          const heart=(x,s)=>{x.beginPath();HL0.P0.forEach(([a,b],i)=>i?x.lineTo(X(a*s),Yc(b*s)):x.moveTo(X(a*s),Yc(b*s)));x.closePath()};
          const paths=x=>{heart(x,.97);x.stroke();x.beginPath();x.moveTo(X(0),Yc(-.56));x.lineTo(X(0),Yc(-1.02));x.stroke();
            [[-.525,.29],[.525,.29]].forEach(([bx,by])=>{x.beginPath();x.moveTo(X(bx*1.12),Yc(by));x.lineTo(X(bx*.9),Yc(by-.05));x.stroke()})};
          const base=cv(),b=base.getContext('2d'),q=rng(0x5e0);b.fillStyle='#bfb6a9';b.fillRect(0,0,PS,PS);
          for(let i=0;i<5000;i++){b.fillStyle=q()<.5?'rgba(120,108,95,.10)':'rgba(255,250,240,.12)';b.fillRect(q()*PS,q()*PS,2+q()*3,2+q()*3)}
          b.save();heart(b,1.3);b.clip();const tw=PS/2/1.7;for(let i=-1;i<PS/tw+1;i++)for(let j=-1;j<PS/tw+1;j++)b.drawImage(FT.image,PS/2+i*tw,PS/2+j*tw,tw,tw);
          b.globalCompositeOperation='multiply';b.fillStyle='#c2b19d';b.fillRect(0,0,PS,PS);b.restore();/* the paving darker: damp */
          const sn=cv(),s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,PS,PS);
          for(let i=0;i<900;i++){const r=6+q()*26;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*PS,q()*PS,r,r*.6,q()*3,0,6.2832);s.fill()}
          s.lineCap=s.lineJoin='round';s.globalCompositeOperation='destination-out';s.filter='blur(6px)';s.fillStyle=s.strokeStyle='#000';s.lineWidth=.09*PS/2;paths(s);
          heart(s,1.2);s.fill();/* the walk swept, a bank left along the band */
          s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let i=0;i<420;i++){/* trodden snow left in patches */const p=HL0.P0[Math.floor(q()*HL0.P0.length)],t=.74+q()*.48,r=3+q()*14;
            s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.35+q()*.4})`;s.beginPath();s.ellipse(X(p[0]*t),Yc(p[1]*t),r,r*.6,q()*3,0,6.2832);s.fill()}
          s.filter='blur(5px)';s.fillStyle=SNW;s.beginPath();HL0.P0.forEach(([a,c],i)=>i?s.lineTo(X(a*.775),Yc(c*.775)):s.moveTo(X(a*.775),Yc(c*.775)));s.closePath();s.fill();/* a bank along the bed */
          s.globalCompositeOperation='destination-out';s.filter='blur(5px)';paths(s);
          s.filter='blur(2px)';for(let i=0;i<260;i++){/* footprints at the cleared edges */const a=q()*6.2832,t=.93+q()*.08,p=HL0.P0[Math.floor(q()*HL0.P0.length)];s.fillStyle='rgba(0,0,0,.55)';s.beginPath();s.ellipse(X(p[0]*t),Yc(p[1]*t),5,8,a,0,6.2832);s.fill()}
          s.filter='none';s.fillStyle='rgba(0,0,0,.9)';s.beginPath();s.rect(0,0,PS,PS);HL0.P0.slice().reverse().forEach(([a,c],i)=>i?s.lineTo(X(a*1.43),Yc(c*1.43)):s.moveTo(X(a*1.43),Yc(c*1.43)));s.closePath();s.fill();/* the kerb: a dusting */
          s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.32)';s.lineWidth=16;heart(s,1.2);s.stroke();heart(s,.775);s.stroke();s.filter='none';/* the banks' shaded edges */
          b.drawImage(sn,0,0);const tex=new THREE.CanvasTexture(base);tex.colorSpace=THREE.SRGBColorSpace;tex.repeat.set(.5,.5);tex.offset.set(.5,.5);tex.anisotropy=8;
          const plan=new THREE.MeshStandardMaterial({map:tex,roughness:.92}),stone=c=>new THREE.MeshStandardMaterial({color:c,roughness:.85});
          /* the way in: the same paving, trodden down the middle */
          const e=document.createElement('canvas');e.width=e.height=256;const x=e.getContext('2d');for(let i=0;i<2;i++)for(let j=0;j<2;j++)x.drawImage(FT.image,i*150,j*150,150,150);x.globalCompositeOperation='multiply';x.fillStyle='#c2b19d';x.fillRect(0,0,256,256);x.globalCompositeOperation='source-over';
          const es=document.createElement('canvas');es.width=es.height=256;const y=es.getContext('2d');y.fillStyle=SNW;y.fillRect(0,0,256,256);y.globalCompositeOperation='destination-out';y.filter='blur(5px)';y.fillRect(90,-20,76,300);
          y.globalCompositeOperation='source-atop';y.fillStyle='rgba(112,130,155,.3)';y.fillRect(76,-20,104,300);x.drawImage(es,0,0);
          const et=new THREE.CanvasTexture(e);et.colorSpace=THREE.SRGBColorSpace;const way=new THREE.MeshStandardMaterial({map:et,roughness:.92}),pave=stone('#c2b8ab');
          sur.forEach(o=>{if(!o.isMesh||Array.isArray(o.material)||!o.material.color)return;const c=o.material.color.getHexString(),ex=o.geometry.type==='ExtrudeGeometry';
            const M=c==='f4f1ec'&&ex?[plan,stone('#b9b0a3')]/* kerb: top, sides */:c==='eef0f2'?(ex?[plan,pave]:[pave,pave,way,pave,pave,pave])/* flagstones; the way in (a box: its top is the third face) */
              :c==='ece6dc'?stone('#bcb3a6')/* planter */:c==='f6f2ec'?stone('#c7bfb3')/* planter cap */:null;if(M){o.material=M;o.userData.nosnow=1}})};

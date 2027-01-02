        /* [comet] variants 1..5 (window.__CV). In scope: THREE, dm (the world-fixed night dome, radius 1, scaled each frame), ref (the dome direction that the placement code below turns to ~10° above the horizon
           in the starting view's upper sky), rt / upv (the sky's right / up at ref), dot, q, anim.
           All variants put the comet's head exactly at ref and lay the comet ON the dome as a small curved patch (not a billboard): it turns with the sky and the town, never with the screen,
           and its own texture (or shader) is laid out along the tail, so nothing is stretched by the dome's equirect mapping and there is no seam. */
        {const CV=window.__CV|0,R=.95,Z=1.3,D2R=Math.PI/180,H=ref.clone().addScaledVector(upv,-.1).addScaledVector(rt,.08).normalize();/* the head sits a little below and right of ref, so that the comet as a whole (its tail runs up and to the left) is centred where the app centres its comet picture */
          const rtH=new THREE.Vector3().crossVectors(H,new THREE.Vector3(0,1,0)).normalize(),upH=new THREE.Vector3().crossVectors(rtH,H).normalize();
          /* the sun: below the horizon, down and to the right of the comet (an evening comet). Every tail is derived from it:
             E1 = the anti-sun direction along the sky at the head (the ion tail runs straight along it, a great circle), E2 = across it, toward the horizon side (the dust tail lags and bends that way) */
          const beta=61*D2R,toSun=upH.clone().multiplyScalar(-Math.cos(beta)).addScaledVector(rtH,Math.sin(beta)),SUN=H.clone().multiplyScalar(Math.cos(30*D2R)).addScaledVector(toSun,Math.sin(30*D2R)).normalize();
          const E1=SUN.clone().sub(H.clone().multiplyScalar(H.dot(SUN))).multiplyScalar(-1).normalize(),E2=new THREE.Vector3().crossVectors(H,E1).normalize();
          if(E2.dot(upH)>0)E2.negate();/* E2 toward the horizon */
          /* a patch of the dome given in comet coordinates (s along the tail, w across it, both in radians of sky); uv = the canvas, sw = (s,w) for the shaders */
          const patch=(s0,s1,w0,w1,mat,nx=48,ny=16)=>{const P=[],U=[],S=[],I=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const s=s0+(s1-s0)*i/nx,w=w0+(w1-w0)*j/ny,d=H.clone().addScaledVector(E1,s*Z).addScaledVector(E2,w*Z).normalize().multiplyScalar(R);
              P.push(d.x,d.y,d.z);U.push(i/nx,1-j/ny);S.push(s,w)}
            for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=a+nx+1,e=c+1;I.push(a,c,b,b,c,e)}
            const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('sw',new THREE.Float32BufferAttribute(S,2));g.setIndex(I);
            const m=new THREE.Mesh(g,mat);m.renderOrder=-10;m.frustumCulled=false;dm.add(m);return m};
          const texMat=c=>{const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return new THREE.MeshBasicMaterial({map:t,side:THREE.DoubleSide,transparent:false,blending:THREE.AdditiveBlending,depthWrite:false,depthTest:false,fog:false,toneMapped:false})};
          /* canvas in comet coordinates, filled pixel by pixel from a brightness model f(s,w) -> [r,g,b] (display colours, 0..1, added onto the black sky) */
          const field=(s0,s1,w0,w1,CW,f)=>{const CH=Math.round(CW*(w1-w0)/(s1-s0)/8)*8,c=document.createElement('canvas');c.width=CW;c.height=CH;const g=c.getContext('2d'),im=g.createImageData(CW,CH),d=im.data;
            for(let y=0;y<CH;y++){const w=w0+(w1-w0)*(y+.5)/CH;for(let x=0;x<CW;x++){const s=s0+(s1-s0)*(x+.5)/CW,v=f(s,w),k=(y*CW+x)*4;
              /* soft shoulder instead of clipping, and a tiny dither so the long faint fades do not band */const dz=(((x*7+y*13)%11)/11-.5)/255;
              d[k]=255*(1-Math.exp(-1.6*v[0])+dz);d[k+1]=255*(1-Math.exp(-1.6*v[1])+dz);d[k+2]=255*(1-Math.exp(-1.6*v[2])+dz);d[k+3]=255}}
            g.putImageData(im,0,0);/* the patch's own edges fade to black so no rectangle can ever show */return c};
          const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)},edge=(s,w,s0,s1,w0,w1)=>sm(s0,s0+.006,s)*sm(s1,s1-.04,s)*sm(w0,w0+.008,w)*sm(w1,w1-.008,w);
          const head=(r=5)=>{/* the nucleus as a crisp point of fixed size on screen (sharp on any phone) */const pm=new THREE.Points(new THREE.BufferGeometry().setFromPoints([H.clone().multiplyScalar(R*.999)]),new THREE.PointsMaterial({size:r,sizeAttenuation:false,map:dot,color:'#fffdf6',blending:THREE.AdditiveBlending,depthWrite:false,depthTest:false,fog:false,toneMapped:false}));pm.renderOrder=-9;pm.frustumCulled=false;dm.add(pm);return pm};
          let look=.07;/* where 「彗星を見る」 aims: part-way up the tail, so the whole comet is framed */
          if(CV===1){/* 1 写真のような彗星 (Hale-Bopp): small bright greenish-white coma; a straight narrow blue ion tail exactly anti-sun; a broad creamy dust tail curving away from it */
            const s0=-.014,s1=.225,w0=-.03,w1=.075;
            patch(s0,s1,w0,w1,texMat(field(s0,s1,w0,w1,1280,(s,w)=>{const r=Math.hypot(s,w),on=sm(0,.012,s),e=edge(s,w,s0,s1,w0,w1);
              const coma=Math.exp(-((r/.0032)**2))*1.1+Math.exp(-r/.0075)*.42;
              const si=.0011+.028*Math.max(s,0),ion=on*.68*Math.exp(-Math.max(s,0)/.1)*Math.exp(-((w/si)**2))*(.8+.2*Math.cos(w/si*5.5+s*40));
              const wc=1.25*s*s+.06*s,sd=.0016+.12*Math.max(s,0),t=(w-wc)/sd,dust=on*.95*Math.exp(-Math.max(s,0)/.07)*(t<0?Math.exp(-((t*1.9)**2)):Math.exp(-((t*.9)**2)));
              return [(coma*.86+ion*.5+dust*1.0)*e,(coma*1.0+ion*.72+dust*.9)*e,(coma*.9+ion*1.05+dust*.74)*e]})));
            head(4)}
          else if(CV===2){/* 2 NEOWISE: a long, slim, gently curved golden dust tail with fine striations, and a faint straight blue ion tail diverging from it */
            const s0=-.012,s1=.23,w0=-.024,w1=.06;
            patch(s0,s1,w0,w1,texMat(field(s0,s1,w0,w1,1400,(s,w)=>{const r=Math.hypot(s,w),sp=Math.max(s,0),on=sm(0,.01,s),e=edge(s,w,s0,s1,w0,w1);
              const coma=Math.exp(-((r/.0026)**2))*1.15+Math.exp(-r/.006)*.38;
              const si=.0009+.018*sp,ion=on*.36*Math.exp(-sp/.11)*Math.exp(-((w/si)**2));
              const wc=.75*s*s+.08*s,sd=.0012+.085*sp,t=(w-wc)/sd,body=t<0?Math.exp(-((t*1.6)**2)):Math.exp(-((t*.85)**2)),stri=.66+.34*Math.pow(.5+.5*Math.sin(t*7.5+2.2*Math.sin(t*2.1)+1.3),1.6),dust=on*.95*Math.exp(-sp/.075)*body*stri;
              return [(coma*1+ion*.42+dust*1.0)*e,(coma*.97+ion*.62+dust*.78)*e,(coma*.86+ion*1.0+dust*.46)*e]})));
            head(4);look=.08}
          else if(CV===3){/* 3 絵本風: a round soft head with a four-pointed sparkle, three clean tapering bands for the tail in soft gradients, and a few small sparkles; drawn with vector shapes */
            const s0=-.03,s1=.19,w0=-.04,w1=.07,CW=1280,CH=Math.round(CW*(w1-w0)/(s1-s0)),K=CW/(s1-s0),X=s=>(s-s0)*K,Y=w=>(w-w0)*K,c=document.createElement('canvas');c.width=CW;c.height=CH;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,CW,CH);
            const band=(len,bend,wid,c0,c1,a)=>{const x0=X(0),y0=Y(0),x1=X(len),y1=Y(bend),gr=g.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,c0);gr.addColorStop(.45,c1);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.globalAlpha=a;
              g.beginPath();g.moveTo(x0,y0-wid*.12);g.quadraticCurveTo(X(len*.55),Y(bend*.25)-wid*.5,x1,y1-wid);g.quadraticCurveTo(x1+wid*.35,y1,x1,y1+wid*.2);g.quadraticCurveTo(X(len*.55),Y(bend*.25)+wid*.35,x0,y0+wid*.12);g.closePath();g.fill();g.globalAlpha=1};
            band(.17,.045,K*.026,'rgba(255,233,196,1)','rgba(255,205,150,.55)',.85);/* the broad warm dust band, bending to the horizon side */
            band(.155,.018,K*.014,'rgba(255,246,222,1)','rgba(255,226,180,.6)',.9);
            band(.18,0,K*.007,'rgba(214,240,255,1)','rgba(170,215,245,.55)',.9);/* the slim pale-blue ion band, straight away from the sun */
            const glow=(x,y,r,c)=>{const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,c);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
            glow(X(0),Y(0),K*.016,'rgba(255,244,214,.55)');g.fillStyle='#fffaf0';g.beginPath();g.arc(X(0),Y(0),K*.0045,0,7);g.fill();
            const spark=(x,y,r,a=1)=>{g.save();g.translate(x,y);g.globalAlpha=a;g.fillStyle='#fff8e8';g.beginPath();for(let k=0;k<4;k++){const an=k*Math.PI/2;g.lineTo(Math.cos(an)*r,Math.sin(an)*r);g.lineTo(Math.cos(an+Math.PI/4)*r*.2,Math.sin(an+Math.PI/4)*r*.2)}g.closePath();g.fill();glow(0,0,r*.6,'rgba(255,240,210,.5)');g.restore()};
            spark(X(0),Y(0),K*.0085);[[.045,.016,.004],[.085,.006,.003],[.1,.035,.0035],[.135,.022,.0025],[.06,-.012,.0025]].forEach(([s,w,r])=>spark(X(s),Y(w),K*r,.85));
            /* fade the canvas edges so the patch never shows its rectangle */g.globalCompositeOperation='destination-in';const fx=g.createLinearGradient(0,0,CW,0);fx.addColorStop(0,'rgba(0,0,0,0)');fx.addColorStop(.04,'#000');fx.addColorStop(.85,'#000');fx.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=fx;g.fillRect(0,0,CW,CH);const fy=g.createLinearGradient(0,0,0,CH);fy.addColorStop(0,'rgba(0,0,0,0)');fy.addColorStop(.08,'#000');fy.addColorStop(.92,'#000');fy.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=fy;g.fillRect(0,0,CW,CH);
            g.globalCompositeOperation='destination-over';g.fillStyle='#000';g.fillRect(0,0,CW,CH);
            patch(s0,s1,w0,w1,texMat(c));look=.065}
          else{/* 4 立体の尾 / 5 ゆらめく尾: no texture at all. The tail is worked out in a shader from the sky coordinates (s,w) of each point of the patch, which are measured from the sun's direction:
               the ion tail is the great circle straight away from the sun, the dust tail lags along the orbit and bends toward the horizon. Sharp at any zoom and on any screen; 5 adds a very slow drift and shimmer. */
            const U={uT:{value:0},uA:{value:CV===5?1:0},uM:{value:CV===4?1:0}};
            const mat=new THREE.ShaderMaterial({uniforms:U,side:THREE.DoubleSide,transparent:false,blending:THREE.AdditiveBlending,depthWrite:false,depthTest:false,fog:false,toneMapped:false,
              vertexShader:'attribute vec2 sw;varying vec2 vSW;void main(){vSW=sw;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
              fragmentShader:`uniform float uT,uA,uM;varying vec2 vSW;
                float h1(float x){return fract(sin(x*127.1)*43758.5453);}
                float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
                void main(){float s=vSW.x,w=vSW.y,sp=max(s,0.),r=length(vSW),on=smoothstep(0.,.012,s);
                  float e=smoothstep(-.016,-.008,s)*smoothstep(.235,.18,s)*smoothstep(-.036,-.026,w)*smoothstep(.095,.08,w);
                  float coma,ion,dust;vec3 cc,ci,cd;
                  if(uM<.5){/* Hale-Bopp model, as variant 1, with (5) a very slow drift of knots along the ion tail and a slow breathing of the dust tail's streaks */
                    coma=exp(-pow(r/.0032,2.))*1.1+exp(-r/.0075)*.42;
                    float si=.0011+.026*sp;ion=on*.68*exp(-sp/.1)*exp(-pow(w/si,2.));
                    float kn=n1((s-uT*uA*.0018)*120.+floor(w/si*1.4)*3.1);ion*=.7+.55*kn;
                    float wc=1.25*s*s+.06*s,sd=.0016+.12*sp,t=(w-wc)/sd,body=t<0.?exp(-pow(t*1.9,2.)):exp(-pow(t*.9,2.));
                    float st=.72+.28*pow(.5+.5*sin(t*7.+2.*sin(t*1.7)-uA*uT*.06),1.5);
                    dust=on*.95*exp(-sp/.07)*body*st*(1.+uA*.07*sin(uT*.25-s*35.));
                    cc=vec3(.86,1.,.9);ci=vec3(.5,.72,1.05);cd=vec3(1.,.9,.74);}
                  else{/* McNaught type: a bright head and a great curved fan of dust, combed into striae that all spring from the head (the dust tail lags the comet's motion: the strongly curved side is toward the horizon) */
                    coma=exp(-pow(r/.0036,2.))*1.25+exp(-r/.008)*.45;
                    float si=.001+.016*sp;ion=on*.22*exp(-sp/.09)*exp(-pow(w/si,2.));
                    float wc=2.2*s*s+.04*s,sd=.002+.2*sp,t=(w-wc)/sd,body=t<0.?exp(-pow(t*2.2,2.)):exp(-pow(t*.75,1.6));
                    float a=atan(w-.6*s*s,s),st=.45+.55*pow(.5+.5*sin(a*95.+3.*n1(a*40.)),2.2)*(.6+.4*n1(a*23.+7.));
                    dust=on*1.05*exp(-sp/.075)*body*mix(1.,st,smoothstep(.01,.05,s));
                    cc=vec3(1.,.98,.9);ci=vec3(.5,.7,1.05);cd=vec3(1.,.86,.66);}
                  vec3 c=(coma*cc+ion*ci+dust*cd)*e;
                  c=1.-exp(-1.6*c);gl_FragColor=vec4(pow(c,vec3(2.2)),1.);
                  #include <colorspace_fragment>
                }`});
            patch(-.016,.235,-.036,.095,mat,72,28);head(4);
            if(CV===5){const t0=performance.now(),f=()=>{U.uT.value=(performance.now()-t0)/1000};f.live=true;anim.push(f)}}
          window.__cometDir=H.clone().addScaledVector(E1,look*Z).addScaledVector(E2,look*Z*.15).normalize();window.__cometSun=SUN.clone()}

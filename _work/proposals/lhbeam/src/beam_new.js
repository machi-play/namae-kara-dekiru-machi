/* the lamp's beams: a rotating lens throws two level beams in opposite directions that sweep out over the water, clearly at night and softly at dusk (as the beams of 犬吠埼 and 野島埼 cut across the dark sea).
           A beam is drawn only where it is over the sea or the tower's own foot (a small map of the ground under it, looked up for every pixel), so it never lies over the town's roofs as a sheet,
           and it fades out a little past the island's edge and where it passes close to the eye (no pale wedge across a near view); the lamp room flashes as a beam swings round to face the eye */
        if(lit){const P=__P__,K=night?1:P.dusk,MG=3,W=N+2*MG,md=new Uint8Array(W*W*4);
          /* the map: 1 over the sea, the lamp's own lot and the beach between it and the sea (cells toward the sea, sx,sz), 0 over the rest of the town; past the island's edge the sea's value fades over three cells */
          let sx=0,sz=0;L.all.forEach(c=>{if(c.t!=='sea')return;const dx=WX(c.i)+.5-x,dz=WX(c.j)+.5-z,l=Math.hypot(dx,dz)||1;sx+=dx/l;sz+=dz/l});
          const foot=(dx,dz)=>{const d=Math.hypot(dx,dz);return d<1.1||d<2.4&&dx*sx+dz*sz>.5*d*Math.hypot(sx,sz)};
          for(let a=0;a<W;a++)for(let b=0;b<W;b++){const i=Math.min(N-1,Math.max(0,a-MG)),j=Math.min(N-1,Math.max(0,b-MG)),q=C[i][j],o=Math.max(Math.abs(a-MG-i),Math.abs(b-MG-j));
            md[(b*W+a)*4]=255*(q.t==='sea'?[1,.5,.15,0][o]:o?0:foot(WX(i)+.5-x,WX(j)+.5-z)?1:0)}
          const mt=new THREE.DataTexture(md,W,W);mt.magFilter=mt.minFilter=THREE.LinearFilter;mt.needsUpdate=true;const SU={uSea:{value:mt},uSeaO:{value:new THREE.Vector2(N/2+MG,W)},uInvW:TUNU.uInvW};
          const ac=document.createElement('canvas');ac.width=4;ac.height=256;const ag=ac.getContext('2d'),gr=ag.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#ffffff');gr.addColorStop(.35,'#bfbfbf');gr.addColorStop(.75,'#4d4d4d');gr.addColorStop(1,'#000000');ag.fillStyle=gr;ag.fillRect(0,0,4,256);const am=new THREE.CanvasTexture(ac);
          const pv=new THREE.Group();pv.position.set(x,gy+.21,z);world.add(pv);
          [0,Math.PI].forEach(a0=>[[.5,P.op],[.15,P.core]].forEach(([r,op])=>{if(!op)return;const g=new THREE.ConeGeometry(r,7,24,1,true),m=new THREE.MeshBasicMaterial({color:'#fff3b0',alphaMap:am,transparent:true,opacity:op*K,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false});
            /* a flat, level fan (a real lens throws its light out horizontally, not down onto the ground) */g.translate(0,-3.5,0);g.scale(.45,1,1);g.rotateZ(Math.PI/2);g.rotateZ(.012);
            m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,SU);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform mat4 uInvW;uniform vec2 uSeaO;varying vec2 vSea;varying float vEyeD;').replace('#include <begin_vertex>','#include <begin_vertex>\nvSea=((uInvW*modelMatrix*vec4(transformed,1.)).xz+uSeaO.x)/uSeaO.y;').replace('#include <project_vertex>','#include <project_vertex>\nvEyeD=-mvPosition.z;');
              sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D uSea;varying vec2 vSea;varying float vEyeD;').replace('#include <alphamap_fragment>','#include <alphamap_fragment>\ndiffuseColor.a*=texture2D(uSea,vSea).r*smoothstep(1.,3.,vEyeD);')};m.customProgramCacheKey=()=>'lhbeam';
            const b=new THREE.Mesh(g,m);b.rotation.y=a0;pv.add(b)}));
          /* the flash: a small glow just in front of the lamp room, bright while a beam points at the eye */
          const fl=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:'#fff6d8',transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));fl.visible=false;world.add(fl);const ce=new THREE.Vector3();
          anim.push(t=>{pv.rotation.y=t*P.spd;world.worldToLocal(ce.copy(camera.position));const ex=ce.x-x,ez=ce.z-z,el=Math.hypot(ex,ez)||1,a=pv.rotation.y,f=P.flash*K*Math.pow(Math.abs(Math.cos(a)*ex-Math.sin(a)*ez)/el,P.fp);
            fl.material.opacity=Math.min(1,f);fl.visible=f>.01;fl.position.set(x+ex/el*.3,gy+.21,z+ez/el*.3);fl.scale.setScalar(.45+.9*f)})}

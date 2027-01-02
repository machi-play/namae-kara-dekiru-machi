//@@helpers
/* zooming toward the pointer: while the wheel, a pinch or a double click is zooming, the view scales about the spot under the pointer, so that spot stays
     under it (as on a map); the spot is on the ground and kept on the island, and the reach rule below still holds. ＋/− and the keys zoom on the middle */
  const zRay=new THREE.Raycaster(),zPl=new THREE.Plane(new THREE.Vector3(0,1,0),-.35),zT=new Map(),
    zAim=(cx,cy)=>{if(!(@@ZON world))return;const r=cvs.getBoundingClientRect(),p=new THREE.Vector3(),L=N/2-.5;zRay.setFromCamera(new THREE.Vector2((cx-r.left)/r.width*2-1,-(cy-r.top)/r.height*2+1),camera);
      zf=zRay.ray.intersectPlane(zPl,p)?{x:THREE.MathUtils.clamp(p.x,-L,L),z:THREE.MathUtils.clamp(p.z,-L,L),t:performance.now()}:null};
  cvs.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')zT.set(e.pointerId,e)});['pointerup','pointercancel'].forEach(k=>cvs.addEventListener(k,e=>zT.delete(e.pointerId)));
  cvs.addEventListener('pointermove',e=>{if(!zT.has(e.pointerId))return;zT.set(e.pointerId,e);if(zT.size===2){const [a,b]=[...zT.values()];zAim((a.clientX+b.clientX)/2,(a.clientY+b.clientY)/2)}});
  /* every triangle standing on the town (not the clouds, nor the additive glows and light beams), in world space and filed by the half-unit square it covers;
     built once per town, the first time the eye comes low */
  let surf=null;const sVis=o=>{for(;o;o=o.parent)if(o.visible===false)return false;return true},
    tris=()=>{if(!surf||surf.w!==world){const F=[],O=[],G=new Map(),v=new THREE.Vector3(),m4=new THREE.Matrix4(),w=new THREE.Matrix4();world.updateMatrixWorld(true);
        const add=(o,M)=>{const P=o.geometry.attributes.position,I=o.geometry.index,n=I?I.count:P.count;for(let i=0;i+2<n;i+=3){const q=F.length;
          for(let k=0;k<3;k++){v.fromBufferAttribute(P,I?I.getX(i+k):i+k).applyMatrix4(M);F.push(v.x,v.y,v.z)}const id=O.push(o)-1;
          const x0=Math.floor(Math.min(F[q],F[q+3],F[q+6])*2),x1=Math.floor(Math.max(F[q],F[q+3],F[q+6])*2),z0=Math.floor(Math.min(F[q+2],F[q+5],F[q+8])*2),z1=Math.floor(Math.max(F[q+2],F[q+5],F[q+8])*2);
          for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++){const k=x+','+z;let c=G.get(k);if(!c)G.set(k,c=[]);c.push(id)}}};
        world.traverse(o=>{const mt=o.material;if(!o.isMesh||o.isSprite||!o.geometry.attributes.position||(mt&&(mt.blending===THREE.AdditiveBlending||mt.transparent&&mt.opacity<.6)))return;
          if(new THREE.Box3().setFromObject(o).min.y>=2.2)return;if(o.isInstancedMesh)for(let i=0;i<o.count;i++){o.getMatrixAt(i,m4);add(o,w.multiplyMatrices(o.matrixWorld,m4))}else add(o,o.matrixWorld)});
        surf={w:world,F:new Float32Array(F),O,G}}return surf},
    /* is there a surface above the eye (less .1) at its spot? tested at the spot and four points .05 round it, so a thin crown or a roof edge is never missed */
    under=p=>{const S=tris(),thr=p.y-.1,F=S.F;for(const [dx,dz] of [[0,0],[-.05,-.05],[.05,-.05],[-.05,.05],[.05,.05]]){const x=p.x+dx,z=p.z+dz,c=S.G.get(Math.floor(x*2)+','+Math.floor(z*2));if(!c)continue;
        for(const id of c){const q=id*9;if(F[q+1]<=thr&&F[q+4]<=thr&&F[q+7]<=thr)continue;const d=(F[q+5]-F[q+8])*(F[q]-F[q+6])+(F[q+6]-F[q+3])*(F[q+2]-F[q+8]);if(Math.abs(d)<1e-12)continue;
          const a=((F[q+5]-F[q+8])*(x-F[q+6])+(F[q+6]-F[q+3])*(z-F[q+8]))/d,b=((F[q+8]-F[q+2])*(x-F[q+6])+(F[q]-F[q+6])*(z-F[q+8]))/d,e=1-a-b;
          if(a>=0&&b>=0&&e>=0&&a*F[q+1]+b*F[q+4]+e*F[q+7]>thr&&sVis(S.O[id]))return true}}return false};
//@@floor
  /* a smooth floor for the eye: the top of everything on each .1 square (the buildings' boxes, roofs, trees, the ground, the mountain), one square wider,
     then let down round every top at a slope of 1 (a square is never more than .1, diagonally .14, below its neighbour), so the floor has no steps;
     read between squares (bilinear), it rises and falls as smoothly as the eye moves. Built once per town, the first time the eye comes low */
  let flo=null,flLift=0,flT=0,flW=null;
  const floorAt=(x,z)=>{if(!flo||flo.w!==world){const S=tris(),F=S.F,R=.1,x0=-N/2-2,M=Math.ceil((N+4)/R)+1,H=new Float32Array(M*M).fill(-1e9),ix=x=>(x-x0)/R,
        put=(i,j,y)=>{if(i>=0&&j>=0&&i<M&&j<M&&y>H[i*M+j])H[i*M+j]=y};
      for(let id=0;id<S.O.length;id++){if(!sVis(S.O[id]))continue;const q=id*9,ax=F[q],az=F[q+2],bx=F[q+3],bz=F[q+5],cx=F[q+6],cz=F[q+8];
        for(let k=0;k<3;k++)put(Math.round(ix(F[q+k*3])),Math.round(ix(F[q+k*3+2])),F[q+k*3+1]);
        const d=(bz-cz)*(ax-cx)+(cx-bx)*(az-cz);if(Math.abs(d)<1e-12)continue;
        const i0=Math.max(0,Math.ceil(ix(Math.min(ax,bx,cx)))),i1=Math.min(M-1,Math.floor(ix(Math.max(ax,bx,cx)))),j0=Math.max(0,Math.ceil(ix(Math.min(az,bz,cz)))),j1=Math.min(M-1,Math.floor(ix(Math.max(az,bz,cz))));
        for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const px=x0+i*R,pz=x0+j*R,a=((bz-cz)*(px-cx)+(cx-bx)*(pz-cz))/d,b=((cz-az)*(px-cx)+(ax-cx)*(pz-cz))/d,e=1-a-b;
          if(a>=-1e-6&&b>=-1e-6&&e>=-1e-6)put(i,j,a*F[q+1]+b*F[q+4]+e*F[q+7])}}
      for(const b of COL)for(let i=Math.max(0,Math.floor(ix(b[0])));i<=Math.min(M-1,Math.ceil(ix(b[3])));i++)for(let j=Math.max(0,Math.floor(ix(b[2])));j<=Math.min(M-1,Math.ceil(ix(b[5])));j++)put(i,j,b[4]);
      const W=new Float32Array(M*M);for(let i=0;i<M;i++)for(let j=0;j<M;j++){let m=-1e9;for(let a=Math.max(0,i-1);a<=Math.min(M-1,i+1);a++)for(let b=Math.max(0,j-1);b<=Math.min(M-1,j+1);b++)m=Math.max(m,H[a*M+b]);W[i*M+j]=m}
      const D=R*1.415;for(let i=0;i<M;i++)for(let j=0;j<M;j++){const c=i*M+j;let m=W[c];if(i){m=Math.max(m,W[c-M]-R);if(j)m=Math.max(m,W[c-M-1]-D);if(j<M-1)m=Math.max(m,W[c-M+1]-D)}if(j)m=Math.max(m,W[c-1]-R);W[c]=m}
      for(let i=M-1;i>=0;i--)for(let j=M-1;j>=0;j--){const c=i*M+j;let m=W[c];if(i<M-1){m=Math.max(m,W[c+M]-R);if(j<M-1)m=Math.max(m,W[c+M+1]-D);if(j)m=Math.max(m,W[c+M-1]-D)}if(j<M-1)m=Math.max(m,W[c+1]-R);W[c]=m}
      flo={w:world,x0,M,R,H:W}}
    const g=flo,fx=(x-g.x0)/g.R,fz=(z-g.x0)/g.R,i=Math.floor(fx),j=Math.floor(fz),M=g.M,H=g.H;if(i<0||j<0||i>=M-1||j>=M-1)return -1e9;const u=fx-i,v=fz-j;
    return (H[i*M+j]*(1-u)+H[(i+1)*M+j]*u)*(1-v)+(H[i*M+j+1]*(1-u)+H[(i+1)*M+j+1]*u)*v};
//@@lift
    /* closer than the old closest view, the eye can also sink into a roof, a tree crown or a hillside (the mountain) that has no building box: for this frame only,
       lift it round the target, as a drag upward would, until it is clear of the top surface under it (never while the town is still coming down) */
    if(@@ZON!RV&&keep.distanceTo(controls.target)<edgeD&&under(camera.position)){const bad=p=>inBox(p)||under(p);const o=camera.position.clone().sub(controls.target),sp=new THREE.Spherical().setFromVector3(o);
      for(let i=0;i<24&&bad(camera.position);i++){sp.phi=Math.max(.05,sp.phi-.05);camera.position.copy(controls.target).add(o.setFromSpherical(sp))}
      /* (a spot on the mountain itself: straight above it, step back until clear) */for(let i=0;i<20&&bad(camera.position);i++){o.multiplyScalar(1.15);camera.position.copy(controls.target).add(o)}
      camera.lookAt(controls.target);const lo=THREE.MathUtils.smoothstep(sp.phi,THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}
//@@exact
    /* keep the eye out of the building boxes: back along the view line exactly to where the line leaves the boxes (no 15% steps) */
    if(COL.length&&inBox(camera.position)){const T=controls.target,o=camera.position.clone().sub(T),u=o.clone().normalize(),q=new THREE.Vector3();let s=o.length();
      for(let k=0;k<8;k++){let out=s;q.copy(T).addScaledVector(u,s);for(const b of COL){if(!(q.x>b[0]&&q.y>b[1]&&q.z>b[2]&&q.x<b[3]&&q.y<b[4]&&q.z<b[5]))continue;let te=1e9;
          ['x','y','z'].forEach((c,a)=>{if(Math.abs(u[c])>1e-9)te=Math.min(te,((u[c]>0?b[a+3]:b[a])-T[c])/u[c])});out=Math.max(out,te+.01)}if(out===s)break;s=out}
      camera.position.copy(T).addScaledVector(u,s)}
//@@smooth
    /* keep the eye out of everything without jumps: it never goes below the smooth floor (+.12), lifted straight up and turned to the target again,
       so it rises and sinks as smoothly as it moves@@EASECMT (never while the town is still coming down) */
    if(!RV&&camera.position.y<N*.5){const f=floorAt(camera.position.x,camera.position.z)+.12;let lift=Math.max(0,f-camera.position.y);
      @@EASE if(lift>1e-5){camera.position.y+=lift;camera.lookAt(controls.target);const lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}}

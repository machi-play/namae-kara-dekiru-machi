
  /* ===== camctl comparison: camera control variants, chosen with #v0..#v5 (0 = the app as it is today) =====
     Every moved target obeys one rule: it stays inside the island square, and the further out the zoom, the closer to the centre it is pulled
     (at the default zoom it is exactly the centre). So zooming all the way out is always "home", and the screen centre is always on the island. */
  const CC=window.CC=window.CC||{};CC.v=+((location.hash.match(/v(\d)/)||[])[1]||0);
  const CC_MG=.5,CC_K0=2.2,CC_DRIFT=2.6,CC_GLIDE=500;
  const ccL=()=>N/2-CC_MG,ccG=d=>THREE.MathUtils.clamp((fitD-d)/(fitD-controls.minDistance),0,1),ccA=d=>ccL()*Math.min(1,ccG(d)*CC_K0);
  /* the distance at which a target offset m (largest of |x|,|z|) becomes allowed */
  const ccDfor=m=>{const g=Math.min(1,m/(ccL()*CC_K0));return fitD-g*(fitD-controls.minDistance)};
  const ccRay=new THREE.Raycaster(),ccPl=new THREE.Plane(new THREE.Vector3(0,1,0),-.35);
  const ccNdc=(cx,cy)=>{const r=cvs.getBoundingClientRect();return new THREE.Vector2((cx-r.left)/r.width*2-1,-((cy-r.top)/r.height)*2+1)};
  const ccVis=o=>{for(;o;o=o.parent)if(o.visible===false)return false;return true};
  /* the spot of the town under a screen point (the first surface on the island, else the ground plane), kept inside the island */
  const ccPick=(cx,cy)=>{ccRay.setFromCamera(ccNdc(cx,cy),camera);let p=null;
    if(world){for(const h of ccRay.intersectObject(world,true)){const q=h.point;if(Math.abs(q.x)<N/2&&Math.abs(q.z)<N/2&&q.y<N*.25&&ccVis(h.object)){p=q.clone();break}}}
    if(!p)p=ccRay.ray.intersectPlane(ccPl,new THREE.Vector3());if(!p)return null;const l=ccL();p.x=THREE.MathUtils.clamp(p.x,-l,l);p.z=THREE.MathUtils.clamp(p.z,-l,l);return p};
  const ccShift=(dx,dz)=>{controls.target.x+=dx;controls.target.z+=dz;camera.position.x+=dx;camera.position.z+=dz};
  const ccClamp=d=>{const a=ccA(d),t=controls.target;ccShift(THREE.MathUtils.clamp(t.x,-a,a)-t.x,THREE.MathUtils.clamp(t.z,-a,a)-t.z)};
  let ccLastD=null,ccFocus=null,ccGlide=null,ccTap=null,ccLastTap=null;const ccPtr=new Map();
  const ccEase=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
  /* glide the target to (x,z) in about half a second; zoom in just as far as needed for that spot to be allowed */
  CC.glideTo=(x,z,dz)=>{const t=controls.target,d=camera.position.distanceTo(t),m=Math.max(Math.abs(x),Math.abs(z));let dt=dz??null;
    const need=ccDfor(m);if(dt===null&&need<d-1e-3)dt=need;if(dt!==null)zoomTo=Math.min(controls.maxDistance,Math.max(controls.minDistance,dt));
    ccGlide={fx:t.x,fz:t.z,tx:x,tz:z,t0:performance.now(),dur:reduce.matches?1:CC_GLIDE}};
  CC.home=()=>{CC.glideTo(0,0,fitD)};
  const ccSetFocus=(cx,cy)=>{const p=ccPick(cx,cy);ccFocus=p?{p,t:performance.now(),cx,cy}:null};
  CC.tick=()=>{const v=CC.v,t=controls.target,d=camera.position.distanceTo(t);if(ccLastD===null)ccLastD=d;
    if(v===0){ccGlide=null;ccLastD=d;return}
    if(ccGlide){const g=ccGlide,p=Math.min(1,(performance.now()-g.t0)/g.dur),e=ccEase(p);ccShift(g.fx+(g.tx-g.fx)*e-t.x,g.fz+(g.tz-g.fz)*e-t.z);if(p>=1&&(zoomTo===null||performance.now()-g.t0>3000))ccGlide=null}
    else if(v===5){/* the target rides out toward the rim the camera looks toward (the far side: town in front, the edge and the sky beyond; the near side would fill half the screen with cliff and sea): rotating while zoomed sweeps round the edge, corners included */
      const ox=camera.position.x-t.x,oz=camera.position.z-t.z,h=Math.hypot(ox,oz)||1,sx=ox/h,sz=oz/h,B=ccL()/Math.max(Math.abs(sx),Math.abs(sz),1e-3),s=Math.min(1,ccG(d)*CC_K0);
      const tx=-sx*B*s,tz=-sz*B*s,k=reduce.matches?1:.25;ccShift((tx-t.x)*k,(tz-t.z)*k)}
    else if(d<ccLastD-1e-6&&(v===1||v===3)&&ccFocus&&performance.now()-ccFocus.t<1600){/* zoom in toward the pointed spot: a little more than keeping it under the finger, so it drifts to the middle */
      const k=d/ccLastD,m=Math.min(1,(1-k)*CC_DRIFT),P=ccFocus.p;ccShift((P.x-t.x)*m,(P.z-t.z)*m)}
    if(v!==5)ccClamp(d);ccLastD=camera.position.distanceTo(t);const hb=$('ccHome'),off=Math.max(Math.abs(t.x),Math.abs(t.z))<.3&&ccLastD>fitD*.97;if(hb&&hb.classList.contains('off')!==off)hb.classList.toggle('off',off)};
  /* pointer bookkeeping: taps (variants 2, 3), the pinch midpoint (1, 3) */
  cvs.addEventListener('pointerdown',e=>{ccPtr.set(e.pointerId,{x:e.clientX,y:e.clientY});
    ccTap=ccPtr.size===1?{x:e.clientX,y:e.clientY,t:performance.now(),mv:0,id:e.pointerId,b:e.button}:null;
    if(ccPtr.size===2&&(CC.v===1||CC.v===3)){const [a,b]=[...ccPtr.values()];ccSetFocus((a.x+b.x)/2,(a.y+b.y)/2)}});
  cvs.addEventListener('pointermove',e=>{const q=ccPtr.get(e.pointerId);if(q){q.x=e.clientX;q.y=e.clientY}if(ccTap&&ccTap.id===e.pointerId)ccTap.mv=Math.max(ccTap.mv,Math.hypot(e.clientX-ccTap.x,e.clientY-ccTap.y));
    if(ccPtr.size===2&&(CC.v===1||CC.v===3)&&ccFocus){const [a,b]=[...ccPtr.values()],mx=(a.x+b.x)/2,my=(a.y+b.y)/2;if(Math.hypot(mx-ccFocus.cx,my-ccFocus.cy)>40)ccSetFocus(mx,my);else ccFocus.t=performance.now()}});
  const ccUp=e=>{const had=ccPtr.has(e.pointerId);ccPtr.delete(e.pointerId);const tp=ccTap;if(!had||!tp||tp.id!==e.pointerId||e.type==='pointercancel')return;ccTap=null;
    if(ccPtr.size||tp.mv>10||performance.now()-tp.t>350||tp.b>0||!(CC.v===2||CC.v===3))return;
    const now=performance.now(),dbl=ccLastTap&&now-ccLastTap.t<330&&Math.hypot(tp.x-ccLastTap.x,tp.y-ccLastTap.y)<40;
    if(dbl){/* double tap: zoom in on that spot (at the closest zoom, back out to the whole town, as before) */const P=ccLastTap.p;ccLastTap=null;const d=camera.position.distanceTo(controls.target);
      if(d<=controls.minDistance*1.05)CC.glideTo(0,0,controls.maxDistance);else if(P)CC.glideTo(P.x,P.z,Math.max(controls.minDistance,Math.min(d,ccDfor(Math.max(Math.abs(P.x),Math.abs(P.z))))/2));return}
    const P=ccPick(tp.x,tp.y);ccLastTap={t:now,x:tp.x,y:tp.y,p:P};if(P)CC.glideTo(P.x,P.z)};
  cvs.addEventListener('pointerup',ccUp);cvs.addEventListener('pointercancel',ccUp);
  /* wheel (reaches the canvas only as a trackpad pinch or ctrl/⌘ + wheel; a plain wheel scrolls the page, as before) */
  let ccWT=0;cvs.addEventListener('wheel',e=>{if(!(CC.v===1||CC.v===3))return;const n=performance.now();if(!ccFocus||n-ccWT>250||Math.hypot(e.clientX-ccFocus.cx,e.clientY-ccFocus.cy)>20)ccSetFocus(e.clientX,e.clientY);else ccFocus.t=n;ccWT=n},{passive:true});
  /* double-click: variant 1 zooms toward the clicked spot; 2 and 3 handle double taps/clicks themselves */
  host.addEventListener('dblclick',e=>{if(CC.v===2||CC.v===3){e.stopPropagation();return}if(CC.v===1)ccSetFocus(e.clientX,e.clientY)},{capture:true});
  /* the − / ＋ buttons and keys zoom toward the screen centre */
  ['zIn','zOut'].forEach(id=>$(id).addEventListener('click',()=>{ccFocus=null},{capture:true}));cvs.addEventListener('keydown',()=>{ccFocus=null},{capture:true});
  const CC_TIP=['横ドラッグで回転・縦ドラッグで高さ・2本指やダブルクリックで拡大','指した所へ寄って拡大・横ドラッグで回転・縦ドラッグで高さ','タップした所へ移動・ダブルタップで拡大・横ドラッグで回転','タップで移動・2本指やダブルタップでその場所へ拡大','2本指（右ドラッグ）で移動・横ドラッグで回転・縦で高さ','拡大して回すと、まちの端までぐるっと見られます'];
  CC.set=v=>{CC.v=v;controls.enablePan=v===4;controls.screenSpacePanning=false;$('tip').textContent=CC_TIP[v];const hb=$('ccHome');if(hb)hb.hidden=v===0;ccFocus=null;ccLastTap=null;
    if(world){const t=controls.target;if(Math.abs(t.x)+Math.abs(t.z)>1e-3)CC.glideTo(0,0)}document.dispatchEvent(new CustomEvent('ccvariant',{detail:v}))};
  {const hb=document.createElement('button');hb.type='button';hb.id='ccHome';hb.className='ccHome off';hb.innerHTML='<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M10 2.2 1.6 9.4h2.6V17h4.4v-4.4h2.8V17h4.4V9.4h2.6z"/></svg>まん中に戻る';hb.hidden=true;hb.addEventListener('click',()=>CC.home());$('fig').appendChild(hb);
   const st=document.createElement('style');st.textContent='.ccHome{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:3;display:inline-flex;align-items:center;gap:.35em;font:inherit;font-weight:700;font-size:14px;min-height:44px;padding:0 14px;border:0;border-radius:999px;background:rgba(255,255,255,.94);color:#26231e;cursor:pointer;box-shadow:0 2px 8px rgba(40,30,20,.18);transition:opacity .25s}.ccHome.off{opacity:0;pointer-events:none}.ccHome[hidden]{display:none}.ccHome:focus-visible{outline:3px solid #e9a23b;outline-offset:2px}.fig.pre .ccHome{display:none}';document.head.appendChild(st)}
  /* for the test harness and the page panel */
  CC.state=()=>{const t=controls.target,d=camera.position.distanceTo(t),o=camera.position.clone().sub(t);return {tx:t.x,ty:t.y,tz:t.z,d,fitD,zoom:fitD/d,maxZoom:fitD/controls.minDistance,N,az:Math.atan2(o.x,o.z),polar:controls.getPolarAngle(),auto:controls.autoRotate,glide:!!ccGlide,zoomTo}};
  CC.project=(x,y,z)=>{const p=new THREE.Vector3(x,y,z).project(camera),r=cvs.getBoundingClientRect();return {nx:p.x,ny:p.y,cx:r.left+(p.x+1)/2*r.width,cy:r.top+(1-p.y)/2*r.height,front:p.z<1}};
  CC.groundY=(x,z)=>{ccRay.set(new THREE.Vector3(x,N,z),new THREE.Vector3(0,-1,0));if(world)for(const h of ccRay.intersectObject(world,true)){if(h.point.y<N*.25&&ccVis(h.object))return h.point.y}return .35};
  CC.reset=()=>{resetPose(camera,fitD);controls.target.set(0,-N*.22,0);controls.autoRotate=false;$('rotA').setAttribute('aria-pressed',false);zoomTo=null;rotLeft=0;ccGlide=null;ccFocus=null;ccLastTap=null;ccLastD=null;controls.update()};
  CC.rect=()=>{const r=cvs.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height}};
  CC.set(CC.v);

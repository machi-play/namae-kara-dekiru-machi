/* [ambulance] comparison hook (this page only): the parent page sets the town, scene and camera by this frame's hash, e.g. #n=健一&b=2000-05-01&sc=昼&cam=q34; the town always gets the hospital */
{const P=()=>{const o={};location.hash.slice(1).split('&').forEach(kv=>{const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};let ST=P();
  const f0=$('fig');if(f0)f0.scrollIntoView=function(){};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k==='hospital'),fx=new Set(T.fx);if(e){T.A={...T.A,lm:e};T.lm2=null}
    const sc=ST.sc||'昼';T.time=sc;T.season='夏';fx.delete('rainbow');fx.delete('snow');if(sc==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「夏・${sc}」`;return T};
  /* cameras in the ambulance's own frame (x its left side, z its nose) */
  const CAM={side:{p:[.75,.16,.02],t:[0,.08,.02]},q34:{p:[.5,.34,.62],t:[0,.07,0]},top:{p:[.02,1.1,.25],t:[0,0,0]},wide:{p:[-1.25,1.45,2.0],t:[-.3,0,-.2]}};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();if(ST.cam==='all'){R3.fitAll();return}let amb=null;world.updateMatrixWorld(true);
    world.traverse(o=>{if(o.isGroup&&!amb&&Math.abs(o.position.x-.83)<1e-6&&Math.abs(o.position.z+.08)<1e-6&&Math.abs(o.position.y-.026)<1e-6)amb=o});if(!amb){R3.fitAll();return}
    const C=CAM[ST.cam]||CAM.q34,M=amb.matrixWorld,p=new THREE.Vector3(...C.p).applyMatrix4(M),t=new THREE.Vector3(...C.t).applyMatrix4(M);
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,p.distanceTo(t)*.9);R3.setPose({p,t});window.__lgLock=true};
  const rebuild=()=>{if(!town||!R3.ready)return;$('n1').value=ST.n;$('b1').value=ST.b;syncMD();const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);setTimeout(camTo,300);window.__lgBuilt=(window.__lgBuilt||0)+1};
  addEventListener('hashchange',()=>{const o=P(),same=['n','b','sc'].every(k=>o[k]===ST[k]);ST=o;same?camTo():rebuild()});
  $('n1').value=ST.n||'健一';$('b1').value=ST.b||'2000-05-01';syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

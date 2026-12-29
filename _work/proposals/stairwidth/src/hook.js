/* [stairwidth] comparison hook (from later_ground's) (this page only): the parent page sets the town, landmark, scene and camera by this frame's hash, e.g. #lm=hospital&n=健一&b=2000-05-01&sc=夏&cam=near (or &cell=3,8 to look at a spot) */
{const P=()=>{const o={};location.hash.slice(1).split('&').forEach(kv=>{const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};let ST=P();
  const f0=$('fig');if(f0)f0.scrollIntoView=function(){};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k===ST.lm),fx=new Set(T.fx);if(e){T.A={...T.A,lm:e};T.lm2=null}
    const sc=ST.sc||'夏';T.time=sc==='夜'?'夜':'昼';T.season=sc==='夜'?'夏':sc;if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const CAM={near:{az:.55,el:.6,d:5.2,dy:.2,fwd:.6},front:{az:.0,el:.32,d:4,dy:.1,fwd:.9},side:{az:1.15,el:.42,d:4.6,dy:.1,fwd:.3},side2:{az:-1.15,el:.42,d:4.6,dy:.1,fwd:.3},top:{az:0,el:1.3,d:4.6,dy:0,fwd:.5},cell:{az:.7,el:.62,d:3.2,dy:0,fwd:0}};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();let F=null;
    if(ST.cell){const [i,j]=ST.cell.split(',').map(Number),c=town.lay.C[i]?.[j];if(c)F={x:i-town.lay.N/2+.5,y:c.e*.3,z:j-town.lay.N/2+.5,face:0,S:1.4}}else F=(window.__lgFoc||[]).find(f=>f.k===ST.lm);
    if(ST.cam==='all'||!F){R3.fitAll();return}
    world.updateMatrixWorld(true);const C={...(CAM[ST.cell&&ST.cam!=='top'?'cell':ST.cam]||CAM.near),...(ST.az?{az:+ST.az}:{}),...(ST.el?{el:+ST.el}:{}),...(ST.d?{d:+ST.d}:{})},sc=world.getWorldScale(new THREE.Vector3()).x,d=C.d*(F.S/2),
      dl=new THREE.Vector3(Math.sin(C.az),0,Math.cos(C.az)).applyAxisAngle(new THREE.Vector3(0,1,0),F.face||0),off=dl.multiplyScalar(Math.cos(C.el)).add(new THREE.Vector3(0,Math.sin(C.el),0)).multiplyScalar(d),
      fz=new THREE.Vector3(Math.sin(F.face||0),0,Math.cos(F.face||0)).multiplyScalar(C.fwd*(F.S/2)),tl=new THREE.Vector3(F.x,F.y+C.dy,F.z).add(fz);
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  const rebuild=()=>{if(!town||!R3.ready)return;window.__lgFoc=[];$('n1').value=ST.n;$('b1').value=ST.b;syncMD();const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1};
  addEventListener('hashchange',()=>{const o=P(),same=['lm','n','b','sc'].every(k=>o[k]===ST[k]);ST=o;same?camTo():rebuild()});
  $('n1').value=ST.n||'都子';$('b1').value=ST.b||'2000-05-01';syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

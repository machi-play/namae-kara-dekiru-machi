/* [stationfront] the comparison page (this page only): the app's own form and story are hidden; the 3D town fills a large frame, with the designs as cards and
   the town, the time, the season and the camera as buttons. #v0..#v5 picks the design (#v0 = the app with fix_station A, unchanged) */
{const CFG=window.__SFCFG,$=id=>document.getElementById(id);
  document.querySelectorAll('[inert]').forEach(e=>{e.inert=false});const ow=$('opw');if(ow)ow.remove();/* no demo town in the how-to picture */$('fig').classList.remove('pre');if(R3.onready===introDemo)R3.onready=null;
  const ST={v:0,t:0,time:'昼',season:'夏',cam:'front'};
  const fromHash=()=>{const m=/^#v(\d)$/.exec(location.hash);const v=m&&CFG.cards.some(c=>c[0]===+m[1])?+m[1]:0;const ch=v!==ST.v;ST.v=v;return ch};fromHash();
  const flags=()=>{window.__SF={v:ST.v}};flags();
  /* the town's own time and season are replaced by the page's (before the town is laid out, as the app would have them) */
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.time;T.season=ST.season;if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');if(T.season!=='冬')fx.delete('snow');T.fx=fx;return T};
  const css=document.createElement('style');css.textContent=`
  html{background:#efe9df}body{margin:0;background:#efe9df;color:#26221e;font:15px/1.45 "Zen Maru Gothic","Hiragino Maru Gothic ProN","Noto Sans JP",sans-serif}
  body>.wrap>*:not(.foot),body>*:not(.wrap):not(#sfp):not(script):not(style){display:none!important}
  body>.wrap{display:contents}
  #sfp{box-sizing:border-box;max-width:1500px;margin:0 auto;padding:10px max(1.6vw,10px) 4px;display:grid;grid-template-columns:minmax(0,1fr) 340px;grid-template-areas:"h h" "s c" "s k";gap:8px 14px;align-items:start}
  #sfp *{box-sizing:border-box;min-width:0}
  #sfp h1{grid-area:h;margin:0;font-size:19px;line-height:1.2;font-weight:900;letter-spacing:.02em}
  #sfp h1 i{font-style:normal;color:#c8452b}
  .sfst{grid-area:s;position:relative;height:min(76vh,calc((100vw - 380px) * .7));min-height:380px;border-radius:12px;overflow:hidden;border:1px solid #d9cfc0;background:#e4ddd0}
  .sfst #stage{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;margin:0!important;border-radius:0!important;transform:none!important;aspect-ratio:auto!important}
  .sfst .ld{position:absolute;left:10px;bottom:9px;margin:0;font-size:12.5px;background:rgba(255,253,248,.92);border-radius:999px;padding:2px 10px}
  .sfst .ld[hidden]{display:none}
  .sfch{grid-area:c;display:flex;flex-direction:column;gap:6px}
  .sfg{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .sfg b{font-size:12.5px;color:#6f665c;width:3.2em;flex:none}
  #sfp button{font:inherit;font-size:13.5px;border:1px solid #d3c9b9;background:#fffdf8;color:#26221e;border-radius:999px;padding:3px 11px;min-height:34px;cursor:pointer}
  #sfp button[aria-pressed=true]{background:#26221e;border-color:#26221e;color:#fffdf8}
  #sfp button:focus-visible,#sfp a:focus-visible{outline:3px solid #c8452b;outline-offset:2px}
  .sfk{grid-area:k;display:grid;grid-template-columns:minmax(0,1fr);gap:6px}
  .sfk a{display:block;text-decoration:none;color:inherit;background:#fffdf8;border:1px solid #d9cfc0;border-left:5px solid #d9cfc0;border-radius:9px;padding:6px 9px 7px}
  .sfk a[aria-current=true]{border-color:#26221e;border-left-color:#c8452b;background:#fff}
  .sfk a b{display:block;font-size:14.5px;font-weight:900}.sfk a span{display:block;font-size:12.5px;line-height:1.4;margin-top:1px}.sfk a small{display:block;font-size:11.5px;color:#6f665c;margin-top:2px}
  .sfk a em{font-style:normal;font-size:11px;font-weight:700;color:#fff;background:#c8452b;border-radius:999px;padding:0 7px;margin-left:6px;vertical-align:2px}
  body>.wrap>.foot{display:block!important;max-width:1500px;margin:6px auto 14px;padding:0 max(1.6vw,10px);font-size:12px;color:#6f665c}
  @media (max-width:900px){#sfp{grid-template-columns:minmax(0,1fr);grid-template-areas:"s" "h" "c" "k";padding:0 0 4px}
    .sfst{height:min(68svh,125vw);min-height:300px;border-radius:0;border-left:0;border-right:0;border-top:0}
    #sfp h1{font-size:16px;padding:4px 12px 0}.sfch,.sfk{padding:0 10px}.sfk{grid-template-columns:repeat(2,minmax(0,1fr))}.sfk a:first-child{grid-column:1/-1}}`;
  document.head.appendChild(css);
  const P=document.createElement('section');P.id='sfp';P.setAttribute('aria-label',CFG.title);
  P.innerHTML=`<h1>${CFG.title.replace('（試作）','<i>（試作）</i>')}</h1><div class="sfst" id="sfst"><p class="ld" id="sfld">3Dのまちを準備しています…</p></div>`+
    `<div class="sfch">${[['町','t',CFG.towns.map((x,i)=>[i,x[2]])],['時間','time',CFG.times.map(x=>[x,x])],['季節','season',CFG.seasons.map(x=>[x,x])],['カメラ','cam',CFG.cams.map(x=>[x[0],x[1]])]].map(([lab,k,L])=>
      `<div class="sfg" role="group" aria-label="${lab}"><b>${lab}</b>${L.map(([val,txt])=>`<button type="button" data-k="${k}" data-val="${val}">${txt}</button>`).join('')}</div>`).join('')}</div>`+
    `<nav class="sfk" aria-label="案">${CFG.cards.map(([v,t,d,r,rec])=>`<a href="#v${v}" data-v="${v}"><b>${v} ${t}${rec?'<em>おすすめ</em>':''}</b><span>${d}</span><small>参考：${r}</small></a>`).join('')}</nav>`;
  document.querySelector('.wrap').before(P);$('sfst').prepend($('stage'));R3.reobserve&&R3.reobserve();
  const sync=()=>{P.querySelectorAll('.sfk a').forEach(a=>a.setAttribute('aria-current',String(+a.dataset.v===ST.v)));P.querySelectorAll('button[data-k]').forEach(b=>b.setAttribute('aria-pressed',String(String(ST[b.dataset.k])===b.dataset.val)))};
  /* ---- cameras: framed on the station's own front, from its bounding box and the frame's shape (so the entrance fills the frame on a wide screen and on a phone alike) ---- */
  const V=()=>R3.dbg(),boxOf=(pick)=>{const {THREE}=V(),G=window.__sfG,b=new THREE.Box3(),t=new THREE.Box3(),M=new THREE.Matrix4();if(!G)return null;G.updateMatrixWorld(true);const inv=G.matrixWorld.clone().invert();
      G.children.forEach(m=>{if(!m.isMesh||!m.userData.sfh)return;if(!m.geometry.boundingBox)m.geometry.computeBoundingBox();t.copy(m.geometry.boundingBox).applyMatrix4(M.multiplyMatrices(inv,m.matrixWorld));if(pick(t))b.union(t)});return b.isEmpty()?null:b};
  const fitTo=(box,dir,el,mg)=>{const {THREE,camera,controls}=V(),G=window.__sfG;camera.clearViewOffset();camera.updateProjectionMatrix();
    const cs=[];for(const x of [box.min.x,box.max.x])for(const y of [box.min.y,box.max.y])for(const z of [box.min.z,box.max.z])cs.push(G.localToWorld(new THREE.Vector3(x,y,z)));
    const c=G.localToWorld(box.getCenter(new THREE.Vector3())),h=Math.hypot(dir[0],dir[1]),dl=new THREE.Vector3(dir[0]/h*Math.cos(el),Math.sin(el),dir[1]/h*Math.cos(el)).transformDirection(G.matrixWorld);
    let d=cs[0].distanceTo(cs[7])*1.5;for(let i=0;i<14;i++){camera.position.copy(c).addScaledVector(dl,d);camera.lookAt(c);camera.updateMatrixWorld(true);let mx=0,my=0,beh=false;
      cs.forEach(p=>{const q=p.clone().project(camera);if(q.z>1||q.z<-1)beh=true;mx=Math.max(mx,Math.abs(q.x));my=Math.max(my,Math.abs(q.y))});const k=beh?1.3:Math.max(mx/mg[0],my/mg[1]);d*=1+(k-1)*.85;if(Math.abs(k-1)<.004)break}
    controls.minDistance=Math.min(controls.minDistance,d*.8);controls.maxPolarAngle=Math.max(controls.maxPolarAngle,Math.PI/2-el+.05);window.__npLock=true;R3.setPose({p:camera.position.clone(),t:c})};
  const CAMS={front:()=>{const b=boxOf(t=>(t.min.z+t.max.z)/2>.44&&t.max.y<.62);if(b){b.min.x=Math.max(b.min.x,-.42);b.max.x=Math.min(b.max.x,.42);b.min.y=Math.max(b.min.y,.03)}return [b,[.2,1],.16,[.9,.86]]},
    side:()=>{const b=boxOf(t=>(t.min.z+t.max.z)/2>.44&&t.max.y<.62);if(b){b.min.x=Math.max(b.min.x,-.42);b.max.x=Math.min(b.max.x,.42);b.min.y=Math.max(b.min.y,.03)}return [b,[1,.8],.14,[.9,.86]]},
    cmp:()=>{const {THREE}=V();return [new THREE.Box3(new THREE.Vector3(-.42,.03,.42),new THREE.Vector3(.42,.47,.8)),[.2,1],.16,[.92,.9]]},
    wide:()=>{const b=boxOf(()=>true);if(b){b.min.x=-1;b.max.x=1;b.max.z=Math.max(b.max.z,1.15);b.min.z=-.6;b.min.y=0}return [b,[.42,1],.42,[.94,.9]]}};
  const camTo=()=>{if(!window.__sfG||!R3.dbg)return;const {THREE,camera,controls}=V();if(ST.cam==='app'){/* the app's own nearest view, looking at the entrance from the front at the app's own height of eye */
      window.__npLock=false;R3.fitAll();const t=window.__sfG.localToWorld(new THREE.Vector3(0,.2,.6)),el=Math.PI/2-controls.getPolarAngle(),dir=new THREE.Vector3(.2,0,1).normalize().transformDirection(window.__sfG.matrixWorld);
      dir.y=0;dir.normalize().multiplyScalar(Math.cos(el));dir.y=Math.sin(el);R3.setPose({p:t.clone().addScaledVector(dir,controls.minDistance*1.002),t});window.__npLock=true;return}
    const [b,dir,el,mg]=CAMS[ST.cam]();if(b)fitTo(b,dir,el,mg)};
  window.__sfCam=camTo;
  const rebuild=()=>{if(!R3.ready||!R3.build){setTimeout(rebuild,120);return}flags();window.__sfFit=[];window.__sfG=null;$('sfld').hidden=false;
    setTimeout(()=>{if($('stage').parentNode!==$('sfst')){$('sfst').prepend($('stage'));R3.reobserve&&R3.reobserve()}const T0=CFG.towns[ST.t];town=makeTown('one',T0[0],T0[1],'','');town.lay=layout(town);try{apply(town)}catch(e){}R3.still=false;R3.spin(false);R3.resetView();R3.build(town);
      requestAnimationFrame(()=>{camTo();$('sfld').hidden=true;window.__sfBuilt=(window.__sfBuilt||0)+1})},30)};
  window.__sfSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return}rebuild()};
  window.__sfState=()=>({...ST});
  addEventListener('hashchange',()=>{if(fromHash()){sync();rebuild()}else sync()});
  P.addEventListener('click',e=>{const a=e.target.closest('.sfk a');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('button[data-k]');if(!b)return;const k=b.dataset.k;ST[k]=k==='t'?+b.dataset.val:b.dataset.val;sync();if(k==='cam')camTo();else rebuild()});
  new ResizeObserver(()=>setTimeout(camTo,60)).observe($('sfst'));
  sync();rebuild()}

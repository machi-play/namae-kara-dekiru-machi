/* [walkers] comparison panel (this page only): the card is the chosen summer parasol; the walkers' variant, town, scene and camera are buttons.
   「通り」「人に寄る」 look at one of the walkers (pressed again: the next one); 「横断歩道」「曲がり角」 at the busiest crossing or corner; 「0 現在」 is the app as it is,
   and 「狭い歩道」 picks, for 4 登校, what two do who meet where a pavement is too narrow for both: A one backs off, B they brush past, C one waits short of it. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__ZOCFG;
  const ST={v:CFG.def,w:CFG.wdef,np:CFG.ndef,town:CFG.tdef,scene:'町',cam:'all',who:0};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__WKV=ST.w===4&&ST.np!==CFG.ndef?'4'+ST.np:String(ST.w)};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);fx.delete('small');
    if(['夜','朝','夕方'].includes(ST.scene))T.time=ST.scene;else if(ST.scene!=='町'){T.season=ST.scene;T.time='昼'}
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;if(ST.scene!=='町')T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .zop{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .zop h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .zop h2::before{content:'';width:12px;height:12px;border-radius:50%;background:#e0533c;box-shadow:16px 0 0 #3f8f45;margin-right:16px}
  .zop .fx{margin:0 0 6px;font-size:11.5px;color:#4b473f}
  .zop .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .zop .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .zop .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .zop .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .zop button,.zop a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .zop [aria-pressed=true],.zop a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .zop button:focus-visible,.zop a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .zop a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .zop .vb b{font-weight:900;display:block}.zop .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.zop .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.zop .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.zop .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='zop';bx.className='zop';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><p class="fx">${CFG.fixes}</p><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="歩く人"><span class="gl">歩く人</span>${CFG.walk.map(([w,t])=>`<button type="button" data-wk="${w}">${w} ${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="狭い歩道"><span class="gl">狭い歩道</span>${CFG.narrow.map(([n,t])=>`<button type="button" data-np="${n}">${n} ${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${CFG.scenes.map(t=>`<button type="button" data-sc="${t}">${t==='町'?'町のまま':t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-wk]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.wk===ST.w));bx.querySelectorAll('[data-np]').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.np===ST.np);b.disabled=ST.w!==4});bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* 「通り」: a walker and its street from above and behind; 「人に寄る」: close by it; with nobody walking, the middle of the town */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();if(ST.cam==='all'){R3.fitAll();return}
    world.updateMatrixWorld(true);const P=world.children.filter(o=>o.userData.person&&o.visible),o=P.length?P[ST.who%P.length]:null,
      /* 「横断歩道」「曲がり角」: the crossing (or the corner of pavements) with the most walkers about it now (pressed again: the next busiest of the five), seen from above at one side */
      sp=ST.cam==='cross'||ST.cam==='corner'?(()=>{const W=(window.__WP||[]).filter(w=>w.g.visible),Q=ST.cam==='cross'?(window.__WX||[]).map(s=>({x:(s.p[0]+s.q[0])/2,z:(s.p[1]+s.q[1])/2,y:s.A.y,r:.45})):(window.__WN||[]).filter(n=>n.kd==='corner'||n.kd==='junc').map(n=>({x:n.x,z:n.z,y:n.y,r:.3}));
        if(!Q.length)return null;Q.forEach(q=>q.c=W.filter(w=>Math.hypot(w.x-q.x,w.z-q.z)<q.r).length);Q.sort((a,b)=>b.c-a.c);return Q[ST.who%Math.min(Q.length,5)]})():null,
      C=sp?(ST.cam==='cross'?{el:.95,d:5}:{el:1.05,d:3}):ST.cam==='near'?{el:.32,d:.75}:{el:.55,d:2.4};
    const tl=sp?new THREE.Vector3(sp.x,sp.y+.05,sp.z):o?new THREE.Vector3(o.position.x,o.position.y+.08,o.position.z):new THREE.Vector3(0,.3,0),sc=world.getWorldScale(new THREE.Vector3()).x,
      dir=a=>new THREE.Vector3(Math.sin(a)*Math.cos(C.el),Math.sin(C.el),Math.cos(a)*Math.cos(C.el)),rc=new THREE.Raycaster(),ms=[],
      /* from behind the walker and a little to one side, or round from there to the first side with nothing between its head and the camera */
      seen=a=>{const hd=tl.clone().setY(tl.y+.07),h0=world.localToWorld(hd.clone());rc.set(h0,world.localToWorld(hd.add(dir(a))).sub(h0).normalize());rc.far=C.d*sc;if(!ms.length)world.traverse(m=>{if(m.isMesh)ms.push(m)});return !rc.intersectObjects(ms,false).some(h=>{for(let q=h.object;q;q=q.parent)if(q.userData.person||!q.visible)return false;return true})},
      a0=sp?.6:(o?o.rotation.y:0)+Math.PI+.5,az=[0,1,-1,2,-2,3,-3,4,-4,5,-5,6].map(k=>a0+k*Math.PI/6).find(seen)??a0,off=dir(az).multiplyScalar(C.d);
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);ST.cam='all';sync();camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&!('v' in o||'w' in o||'town' in o||'scene' in o)){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-wk],[data-np],[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.wk){ST.w=+b.dataset.wk;sync();rebuild();return}
    if(b.dataset.np){ST.np=b.dataset.np;sync();rebuild();return}
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}if(ST.cam===b.dataset.cam)ST.who++;ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

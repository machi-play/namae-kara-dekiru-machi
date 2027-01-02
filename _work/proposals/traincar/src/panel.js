/* [traincar] the comparison panel (this page only). #v0..#v4 picks the train; time, town, camera and stop/run are buttons. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__TCCFG;
  const ST={v:CFG.def,town:CFG.towns[0][0],time:CFG.times[0],cam:CFG.camFirst,hold:true};
  const parseHash=()=>{const m=location.hash.match(/v(\d)/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};parseHash();
  const flags=()=>{window.__TC={v:ST.v};window.__tcHold=ST.hold};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.time;if(T.season!=='冬')fx.delete('snow');if(T.time!=='昼')fx.delete('rainbow');fx.delete('fireworks');
    T.fx=fx;T.tWhy=`比較用の「${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .tcp{margin:0 0 10px;background:#f7f3ec;border:1px solid #ddd2c2;border-radius:12px;padding:9px 12px 10px;font:12.5px/1.4 "Hiragino Sans","Noto Sans JP",sans-serif;color:#26231f}
  .tcp h3{margin:0 0 6px;font-size:13.5px;font-weight:700;color:#2d2a26;display:flex;align-items:center;gap:8px}
  .tcp h3::before{content:'';width:22px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,#2b2a28 0 5px,#f1c232 5px 10px)}
  .tcp .vs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}
  .tcp a.vb{display:block;text-align:left;border:1px solid #d9ccb9;background:#fffdf9;color:#26231f;border-radius:10px;padding:6px 8px;text-decoration:none}
  .tcp a.vb b{display:block;font-size:12.5px}.tcp a.vb small{display:block;font-size:11px;opacity:.85;margin-top:1px}.tcp a.vb i{display:block;font-style:normal;font-size:10.5px;opacity:.72;margin-top:2px}
  .tcp a.vb[aria-current=true]{background:#2b2a28;border-color:#2b2a28;color:#fff}
  .tcp .sw{display:inline-block;width:26px;height:9px;border-radius:2px;margin-bottom:3px}
  .tcp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}.tcp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .tcp .gl{font-size:11px;font-weight:700;color:#6b5a44;margin-right:2px}
  .tcp button{font:inherit;border:1px solid #d9ccb9;background:#fffdf9;color:#26231f;border-radius:999px;padding:3px 11px;min-height:32px;cursor:pointer}
  .tcp button[aria-pressed=true]{background:#2b2a28;border-color:#2b2a28;color:#fff}
  .tcp button:focus-visible,.tcp a:focus-visible{outline:3px solid #c8572c;outline-offset:2px}
  .tcp .st{font-size:11.5px;color:#7a6a55}
  @media (max-width:820px){.tcp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='tcp';bx.className='tcp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h3>${CFG.title}</h3><nav class="vs" aria-label="電車の案">${CFG.cards.map(([v,t,d,r,sw])=>`<a class="vb" data-v="${v}" href="#v${v}"><span class="sw" style="background:${sw}"></span><b>${v} ${t}</b><small>${d}</small><i>${r}</i></a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${CFG.times.map(t=>`<button type="button" data-t="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,d])=>`<button type="button" data-n="${n}" title="${d}">${n}（${d}）</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="電車"><span class="gl">電車</span><button type="button" data-h="1">ホームに止める</button><button type="button" data-h="0">走らせる</button></div><span class="st" id="tcst" aria-live="polite"></span></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===ST.time));
    bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===ST.town));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));
    bx.querySelectorAll('[data-h]').forEach(b=>b.setAttribute('aria-pressed',(+b.dataset.h===1)===ST.hold))};
  const note=t=>{$('tcst').textContent=t};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();if(ST.cam==='all'){R3.fitAll();note('');return}
    const C=CFG.camDef[ST.cam],F=(window.__tcFoc||{})[C.f];if(!F){R3.fitAll();note('この町には駅がありません');return}note('');world.updateMatrixWorld(true);
    const sc=world.getWorldScale(new THREE.Vector3()).x,up=new THREE.Vector3(0,1,0),dl=new THREE.Vector3(C.dir[0]*(F.mx?-1:1),C.dir[1],C.dir[2]).normalize().applyAxisAngle(up,F.face||0),tl=F.p.clone();
    let off=dl.clone().multiplyScalar(Math.cos(C.el)).add(new THREE.Vector3(0,Math.sin(C.el),0)).multiplyScalar(C.d);
    if(C.avoid){const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh&&m.visible&&!(m.userData.tc))ms.push(m)});
      for(let k=0;k<12;k++){const a=(k%2?1:-1)*Math.ceil(k/2)*Math.PI/12,o2=dl.clone().applyAxisAngle(up,a).multiplyScalar(Math.cos(C.el)*C.d).add(new THREE.Vector3(0,Math.sin(C.el)*C.d,0)),
        A=world.localToWorld(tl.clone()),B=world.localToWorld(tl.clone().add(o2)),dir=B.clone().sub(A),Ln=dir.length();rc.set(A.clone().addScaledVector(dir.normalize(),.12*sc),dir);rc.far=Math.max(0,Ln-.12*sc);if(!rc.intersectObjects(ms,false).length){off=o2;break}}}
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,C.d*sc*.8);const P0=world.localToWorld(tl.clone().add(off)),T0=world.localToWorld(tl.clone());R3.setPose({p:P0,t:T0});
    window.__npLock=true};
  window.__tcCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);{let n=0;const w=setInterval(()=>{if(++n>600){clearInterval(w);return}if(!R3.busy){clearInterval(w);setTimeout(camTo,300)}},100)}window.__tcBuilt=(window.__tcBuilt||0)+1;return true};
  window.__tcSet=o=>{Object.assign(ST,o);if(o.town)$('n1').value=ST.town;sync();if('hold' in o&&Object.keys(o).length===1){flags();return true}return rebuild()};
  window.__tcState=()=>({...ST});window.__tcSetCam=c=>{ST.cam=c;sync();camTo()};
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-t],[data-n],[data-cam],[data-h]');if(!b)return;
    if(b.dataset.t){ST.time=b.dataset.t;sync();rebuild();return}if(b.dataset.n){ST.town=b.dataset.n;$('n1').value=ST.town;sync();rebuild();return}
    if(b.dataset.h){ST.hold=b.dataset.h==='1';flags();sync();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  $('n1').value=ST.town;$('b1').value=CFG.bday;syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__tcReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

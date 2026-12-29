/* [wheelshadow] comparison panel (this page only): cards pick the variant by #v0..#v2; town and time of day are buttons;
   「観覧車に寄る」 puts the camera close on the Ferris wheel with its shadow on the ground in view, 「全体」 shows the whole island. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__WSCFG;
  const ST={v:CFG.def,town:0,time:'昼',cam:'wheel'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__WSV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.time;if(T.time!=='昼')fx.delete('rainbow');T.fx=fx;T.tWhy=`比較用の「${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .wsp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .wsp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .wsp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .wsp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .wsp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .wsp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .wsp button,.wsp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .wsp [aria-pressed=true],.wsp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .wsp button:focus-visible,.wsp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .wsp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .wsp .vb b{font-weight:900;display:block}.wsp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.wsp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.wsp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.wsp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='wsp';bx.className='wsp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${['昼','朝','夕方'].map(t=>`<button type="button" data-tm="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span><button type="button" data-cam="wheel">観覧車に寄る</button><button type="button" data-cam="all">全体</button></div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-tm]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tm===ST.time));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* close on the wheel: from the side the sun lights, turned off its face so the shadow on the ground shows beside and through it */
  const wheelCam=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return false;const {world,THREE,camera,controls,sun}=R3.dbg();let wh=null;world.traverse(o=>{if(!wh&&o.isGroup&&o.userData&&o.userData.allLit)wh=o});if(!wh)return false;const grp=wh.parent;
    const box=new THREE.Box3().setFromObject(grp),ctr=box.getCenter(new THREE.Vector3()),sz=box.getSize(new THREE.Vector3()),M=Math.max(sz.x,sz.y,sz.z),base=new THREE.Vector3(ctr.x,box.min.y,ctr.z);
    const sd=sun.position.clone().sub(sun.target.position).normalize(),shc=ctr.clone().sub(sd.clone().multiplyScalar((ctr.y-base.y)/Math.max(.15,sd.y)));shc.y=base.y;
    const nW=new THREE.Vector3(0,0,1).applyQuaternion(grp.getWorldQuaternion(new THREE.Quaternion()));nW.y=0;nW.normalize();if(nW.dot(sd)<0)nW.negate();
    const lat=Math.sign(new THREE.Vector3().crossVectors(nW,sd).y)||1,az=Math.atan2(nW.x,nW.z)-lat*.75,el=.5,d=M*2.3,tg=base.clone().lerp(shc,.35).setY(base.y+sz.y*.4);
    controls.target.copy(tg);camera.position.set(tg.x+d*Math.cos(el)*Math.sin(az),tg.y+d*Math.sin(el),tg.z+d*Math.cos(el)*Math.cos(az));camera.lookAt(tg);controls.update();window.__lgLock=true;return true};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {controls}=R3.dbg();controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,.3);if(ST.cam==='all'||!wheelCam())R3.fitAll()};
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);window.__lgBuilt=(window.__lgBuilt||0)+1;{let n=0;const w=setInterval(()=>{if(++n>600||!R3.busy){clearInterval(w);camTo()}},100)}return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&o.v==null&&o.town==null&&!o.time){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-tm],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.tm){ST.time=b.dataset.tm;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

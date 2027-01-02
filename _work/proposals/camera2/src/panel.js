/* [camera2] comparison panel (this page only): cards pick the closest-zoom variant by #v0..#v4 (the page reloads, since the closest distance is set when the
   view is fitted); town and camera are buttons. Every town gets the station as its landmark, so the platform's name board is there to read. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__CACFG;
  const ST={v:window.__CAV|0,town:0,cam:'all'};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k==='station');if(e){T.A={...T.A,lm:e};T.lm2=null}return T};
  const css=document.createElement('style');css.textContent=`
  .cap{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .cap h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .cap .vs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}
  .cap .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .cap .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .cap .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .cap button,.cap a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .cap [aria-pressed=true],.cap a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .cap button:focus-visible,.cap a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .cap a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .cap .vb b{font-weight:900;display:block}.cap .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.cap .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .cap .fx{margin:8px 0 0;font-size:11.5px;color:#4a443a}
  @media (max-width:900px){.cap .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.cap .vb small,.cap .vb i{display:none}.cap .fx{display:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='cap';bx.className='cap';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`+
    `<p class="fx">${CFG.fixes}</p>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* the platform's name board (a .34 x .145 picture board; .28 x .06 before): its middle and the way its front faces */
  const boards=()=>{const C=window.__CAM&&__CAM(),L=[];if(C&&C.world)C.world.traverse(o=>{const p=o.geometry&&o.geometry.parameters;if(o.isMesh&&p&&(p.width===.34&&p.height===.145||p.width===.28&&p.height===.06)&&o.material&&o.material.map)L.push(o)});return L};
  let pick=null;const board=()=>pick||boards()[0]||null;
  /* cameras: 'all' the app's own first view; 'sign' the closest zoom, looking at the front of the name board from a little above */
  /* the board's two faces (front and back): the camera goes to the one it can see best (the fewest things between) */
  /* 'tall': the closest zoom, the eye at half the height of the tallest building and right in its middle, looking in toward the island's middle */
  const camTo=()=>{const C=window.__CAM&&__CAM();if(!C)return;if(ST.cam==='all'){C.home();return}const {THREE,camera,controls,world}=C,ray=new THREE.Raycaster(),ph=THREE.MathUtils.degToRad(56),d=controls.minDistance;
    if(ST.cam==='tall'){const b=[...C.COL].sort((a,b)=>b[4]-a[4])[0];if(!b)return;const cx=(b[0]+b[3])/2,cz=(b[2]+b[5])/2,l=Math.hypot(cx,cz)||1,ux=l>1e-3?cx/l:0,uz=l>1e-3?cz/l:1,
        p=Math.min(controls.maxPolarAngle,Math.acos(THREE.MathUtils.clamp(((b[1]+b[4])/2-.35)/d,-1,1))),h=Math.sin(p)*d;controls.autoRotate=false;
      controls.target.set(cx-ux*h,.35,cz-uz*h);camera.position.set(cx,.35+Math.cos(p)*d,cz);controls.update();return}
    let best=null;controls.autoRotate=false;world.updateMatrixWorld(true);
    for(const m of boards()){const p=m.getWorldPosition(new THREE.Vector3()),n=new THREE.Vector3(0,0,1).transformDirection(m.matrixWorld);n.y=0;n.normalize();const az=Math.atan2(n.x,n.z);
      const e=new THREE.Vector3(p.x+Math.sin(ph)*Math.sin(az)*d,.35+Math.cos(ph)*d,p.z+Math.sin(ph)*Math.cos(az)*d),dir=p.clone().sub(e),L=dir.length();ray.set(e,dir.normalize());ray.far=L-.01;
      const k=ray.intersectObject(world,true).filter(h=>h.object.visible&&!h.object.isSprite&&!h.object.isPoints).length;if(!best||k<best.k)best={k,m,p,e}}
    if(!best)return;pick=best.m;controls.target.set(best.p.x,.35,best.p.z);camera.position.copy(best.e);controls.update()};
  window.__caCam=camTo;window.__caBoard=board;
  const rebuild=()=>{if(!town||!R3.ready)return false;const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);ST.cam='all';sync();return true};
  window.__caSet=o=>{Object.assign(ST,o);sync();if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__caState=()=>({...ST});window.__caMake=(...a)=>makeTown(...a);
  addEventListener('hashchange',()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&+m[1]!==ST.v)location.reload()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();if(+a.dataset.v!==ST.v){location.hash='v'+a.dataset.v}return}
    const b=e.target.closest('[data-tw],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{window.__caReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

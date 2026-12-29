/* [deadend] comparison panel (this page only): cards pick the variant by #v0..#v3 (the page reloads, since the barrier is drawn when the town is built);
   town and camera are buttons. The close cameras look at one dead end of the town (「つぎの行き止まり」 steps through them). */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__DECFG;
  const ST={v:window.__DEV|0,town:0,cam:'near',k:0};
  const css=document.createElement('style');css.textContent=`
  .dep{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .dep h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .dep .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .dep .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .dep .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .dep .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .dep button,.dep a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .dep [aria-pressed=true],.dep a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .dep button:focus-visible,.dep a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .dep a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .dep .vb b{font-weight:900;display:block}.dep .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.dep .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .dep .fx{margin:8px 0 0;font-size:11.5px;color:#4a443a}
  @media (max-width:900px){.dep .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.dep .vb small,.dep .vb i{display:none}.dep .fx{display:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='dep';bx.className='dep';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}<button type="button" data-next="1">つぎの行き止まり</button></div></div>`+
    `<p class="fx">${CFG.fixes}</p>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* the dead ends of the town on show, and a view of one: F the middle of the road's end, I the way into the road, R the right as seen coming up to the end */
  const ends=()=>{const C=window.__DEC&&__DEC();return C?(window.__DEL||[]).filter(d=>d.w===C.world):[]};
  const VIEWS={near:{i:1.3,r:-.12,y:.22,ti:.15,tr:.25,ty:.12,fov:35},foot:{i:.5,r:.42,y:.16,ti:.08,tr:.34,ty:.03,fov:35},front:{i:1.6,r:0,y:.2,ti:.12,tr:0,ty:.17,fov:30},top:{i:1.6,r:0,y:.9,ti:.2,tr:0,ty:0,fov:40}};
  const camTo=()=>{const C=window.__DEC&&__DEC();if(!C)return;if(ST.cam==='all'){C.home();return}const L=ends();if(!L.length){C.home();return}
    const d=L[ST.k%L.length],V=VIEWS[ST.cam],{THREE,world}=C,I=[-d.a,-d.b],R=[-d.b,d.a],at=(i,r,y)=>world.localToWorld(new THREE.Vector3(d.fx+I[0]*i+R[0]*r,d.ty+y,d.fz+I[1]*i+R[1]*r));
    world.updateMatrixWorld(true);window.__deView={e:at(V.i,V.r,V.y),t:at(V.ti,V.tr,V.ty),fov:V.fov}};
  window.__deCam=camTo;window.__deEnds=()=>ends().length;
  const rebuild=()=>{if(!town||!R3.ready)return false;const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    window.__DEL=[];R3.build(town);ST.k=0;sync();camTo();return true};
  window.__deSet=o=>{Object.assign(ST,o);sync();if(!('town' in o)){camTo();return true}return rebuild()};
  window.__deState=()=>({...ST,ends:ends().length});
  addEventListener('hashchange',()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&+m[1]!==ST.v)location.reload()});
  /* the first touch, wheel or key on the picture hands the view back to the app */
  const back=()=>{if(window.__deView){const C=__DEC();C.home();ST.cam='all';sync()}};
  ['pointerdown','wheel','keydown'].forEach(ev=>$('fig').addEventListener(ev,back,{capture:true,passive:true}));
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();if(+a.dataset.v!==ST.v){location.hash='v'+a.dataset.v}return}
    const b=e.target.closest('[data-tw],[data-cam],[data-next]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}if(b.dataset.next){ST.k++;if(ST.cam==='all')ST.cam='near'}else ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay&&!__DEC().rv()){clearInterval(w);camTo();setTimeout(()=>{window.__deReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

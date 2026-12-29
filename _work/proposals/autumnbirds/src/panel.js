/* [autumnbirds] comparison panel (this page only): cards pick the variant by #v0..#v3; town, time and camera are buttons; a strip of frames shows the flight */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__ABCFG;
  const ST={v:CFG.def,town:0,time:'昼',cam:'usual'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__ABV=ST.v};flags();
  const css=document.createElement('style');css.textContent=`
  .crp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .crp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .crp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .crp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .crp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .crp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .crp button,.crp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .crp [aria-pressed=true],.crp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .crp button:focus-visible,.crp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .crp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .crp .vb b{font-weight:900;display:block}.crp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.crp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .crp .fs{margin-top:8px}.crp .fs .gl{display:block;margin-bottom:3px}
  .crp .strip{display:flex;gap:4px;overflow-x:auto;scroll-snap-type:x mandatory}.crp .strip img{flex:none;width:min(31%,220px);height:auto;border-radius:6px;border:1px solid #d9d2c3;scroll-snap-align:start;background:#cfe6f5}
  @media (max-width:900px){.crp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.crp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}.crp .strip img{width:45%}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='crp';bx.className='crp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map((t,i)=>`<button type="button" data-tw="${i}">${t[2]}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${CFG.times.map(k=>`<button type="button" data-tm="${k}">${k}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`+
    `<div class="fs"><span class="gl" id="fsl"></span><div class="strip" id="fstrip"></div></div>`;
  $('fig').before(bx);
  const strip=()=>{const F=CFG.frames[ST.v]||[];$('fsl').textContent=F.length?`コマ送り（${F[0][1]}、0.4秒ごと）`:'';$('fstrip').innerHTML=F.map(([src],i)=>`<img src="${src}" alt="${i+1}コマ目" loading="lazy" width="600" height="420">`).join('')};
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-tm]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tm===ST.time));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));strip()};
  /* cameras: 'usual' the app's own first view; 'flock' and 'bird' follow the birds from the usual side, the whole flock or one bird */
  let follow=0,dir0=null;
  const birds=()=>{const {world}=R3.dbg(),out=[];world.traverse(o=>{if(o.userData&&o.userData.bird&&!o.children.some(c=>c.userData&&c.userData.bird)){let v=true;for(let q=o;q;q=q.parent)if(!q.visible)v=false;if(v)out.push(o)}});return out};
  const track=()=>{if(ST.cam==='usual'){follow=0;return}follow=requestAnimationFrame(track);const R3=window.__R3;if(!R3||!R3.dbg||R3.busy)return;const {THREE,camera,controls}=R3.dbg(),B=birds();if(!B.length)return;
    const bb=new THREE.Box3();if(ST.cam==='bird'){bb.setFromObject(B[Math.min(1,B.length-1)])}else B.forEach(o=>bb.expandByObject(o));
    const c=bb.getCenter(new THREE.Vector3()),sz=bb.getSize(new THREE.Vector3()).length(),d=ST.cam==='bird'?Math.max(sz*2.4,1.2):Math.max(sz*1.25,3);
    if(!dir0)dir0=camera.position.clone().sub(controls.target).normalize();controls.minDistance=Math.min(controls.minDistance,d*.9);
    R3.setPose({p:c.clone().addScaledVector(dir0,d),t:c});window.__lgLock=true};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {controls}=R3.dbg();controls.autoRotate=false;cancelAnimationFrame(follow);follow=0;
    if(ST.cam==='usual'){R3.fitAll();controls.autoRotate=false;dir0=null;return}
    if(!dir0){const {camera}=R3.dbg();dir0=camera.position.clone().sub(controls.target).normalize()}track()};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.ter=tw[3];town.season='秋';town.time=ST.time;town.fx.add('birds');town.lay=layout(town);try{apply(town)}catch(e){}
    cancelAnimationFrame(follow);follow=0;dir0=null;R3.build(town);R3.fitAll();
    {let n=0;const w=setInterval(()=>{if(++n>600||!R3.busy){clearInterval(w);setTimeout(camTo,300)}},100)}window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-tm],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}if(b.dataset.tm){ST.time=b.dataset.tm;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);rebuild();setTimeout(()=>{window.__lgReady=1},1500)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

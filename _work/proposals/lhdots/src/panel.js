/* [lhdots] comparison panel (this page only): cards pick the variant by #v0..#v2 (it takes effect at once: the sky reads window.__LHV every frame); town and camera are buttons */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LHCFG,ST={v:CFG.def,town:-1,cam:'a'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1]))ST.v=+m[1];window.__LHV=ST.v};parseHash();
  const css=document.createElement('style');css.textContent=`
  .lhp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .lhp h2{margin:0 0 6px;font-size:14px;font-weight:900;display:flex;align-items:center;gap:8px}
  .lhp h2::before{content:'';width:12px;height:18px;border-radius:2px;background:repeating-linear-gradient(#e04848 0 4px,#fbfbfb 4px 8px);border:1px solid #9a9488}
  .lhp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .lhp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .lhp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.lhp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .lhp button,.lhp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .lhp [aria-pressed=true],.lhp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .lhp button:focus-visible,.lhp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .lhp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .lhp .vb b{font-weight:900;display:block}.lhp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.lhp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:640px){.lhp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.className='lhp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map((t,i)=>`<button type="button" data-tw="${i}">${t[4]}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras: the closest zoom the app allows, aimed at the lamp room from four sides, low enough that the sky is behind the lamp; 'all' is the app's own first view */
  const AZ={a:.5,b:2.1,c:3.7,d:5.3};
  const camTo=()=>{const D=window.__LHD&&window.__LHD();if(!D)return;const {world,THREE,camera,controls}=D,g=world&&world.userData.glare;
    if(ST.cam==='all'||!g){D.fitAll();return}controls.autoRotate=false;const p=g.getWorldPosition(new THREE.Vector3()),t=p.clone().setY(p.y-.53),d=controls.minDistance,az=AZ[ST.cam],el=.2;
    D.setPose({t,p:t.clone().add(new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d))})};
  let pend=null;const build=i=>{ST.town=i;sync();const [n1,b1,n2,b2]=CFG.towns[i];
    $('m2').click();$('n1').value=n1;$('n2').value=n2;$('b1m').value=b1;$('b2m').value=b2;['n1','n2'].forEach(id=>$(id).dispatchEvent(new Event('input',{bubbles:true})));['b1m','b2m'].forEach(id=>$(id).dispatchEvent(new Event('change',{bubbles:true})));
    const D0=window.__LHD&&window.__LHD(),w0=D0&&D0.world;$('go').click();clearInterval(pend);const t0=performance.now();
    pend=setInterval(()=>{const D=window.__LHD&&window.__LHD();if(!D||D.world===w0||!D.world||!D.world.userData.glare){if(performance.now()-t0>60000)clearInterval(pend);return}clearInterval(pend);setTimeout(camTo,2600)},300)};
  bx.addEventListener('click',e=>{const tw=e.target.closest('[data-tw]'),cm=e.target.closest('[data-cam]');if(tw)build(+tw.dataset.tw);if(cm){ST.cam=cm.dataset.cam;sync();camTo()}});
  addEventListener('hashchange',()=>{parseHash();sync()});sync();
  const start=()=>{if(window.__LHD&&window.__LHD())build(0);else setTimeout(start,300)};start()}

/* [lhbeam] comparison panel (this page only): cards pick the variant by #v0..#vN (the town is built again with it); town and camera are buttons */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LBCFG,ST={v:CFG.def,town:0,cam:'all'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1]))ST.v=+m[1];window.__LBV=ST.v};parseHash();
  const css=document.createElement('style');css.textContent=`
  .lbp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .lbp h2{margin:0 0 6px;font-size:14px;font-weight:900;display:flex;align-items:center;gap:8px}
  .lbp h2::before{content:'';width:12px;height:18px;border-radius:2px;background:repeating-linear-gradient(#e04848 0 4px,#fbfbfb 4px 8px);border:1px solid #9a9488}
  .lbp .vs{display:grid;grid-template-columns:repeat(${CFG.cards.length},minmax(0,1fr));gap:5px}
  .lbp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .lbp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.lbp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .lbp button,.lbp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .lbp [aria-pressed=true],.lbp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .lbp button:focus-visible,.lbp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .lbp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .lbp .vb b{font-weight:900;display:block}.lbp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.lbp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:640px){.lbp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.className='lbp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map((t,i)=>`<button type="button" data-tw="${i}">${t[3]}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  const camTo=()=>{const D=R3.lb;if(!D||!D.world)return;if(ST.cam==='cat'&&D.cat())return;if(ST.cam==='catn'&&D.cat({az:215,el:30,d:9,dy:2}))return;D.home()};
  /* a town from one name and a birth month, at the time of day the button names (as the catalog's 季節/時間 bar does) */
  const build=()=>{if(!R3.lb||!R3.ready){setTimeout(build,200);return}const [n,m,tm]=CFG.towns[ST.town];sync();
    town=makeTown('one',n,'2000-'+String(m).padStart(2,'0')+'-01');town.time=tm;town.lay=layout(town);apply(town);
    $('n1').value=n;$('b1m').value=m;R3.lb.build(town);camTo();window.__LBbuilt=(window.__LBbuilt||0)+1};
  window.__LBR3=R3;window.__LBtown=()=>town;window.__LBgo=(tw,cam,v)=>{if(tw!=null)ST.town=tw;if(cam)ST.cam=cam;if(v!=null){ST.v=v;window.__LBV=v}build()};
  bx.addEventListener('click',e=>{const tw=e.target.closest('[data-tw]'),cm=e.target.closest('[data-cam]');if(tw){ST.town=+tw.dataset.tw;build()}if(cm){ST.cam=cm.dataset.cam;sync();camTo()}});
  addEventListener('hashchange',()=>{parseHash();sync();build()});sync();build()}

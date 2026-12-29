/* [pinch] comparison panel (this page only): cards pick how a trackpad pinch zooms, by #v0..#v2 (window.__PNV, read on each wheel event; nothing is rebuilt) */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__PNCFG;
  const ST={v:CFG.def};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])){ST.v=+m[1];return true}return false};
  parseHash();window.__PNV=ST.v;
  const css=document.createElement('style');css.textContent=`
  .pnp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .pnp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .pnp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .pnp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;cursor:pointer;text-decoration:none;display:block;text-align:left;border-radius:10px;padding:6px 8px}
  .pnp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .pnp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .pnp .vb b{font-weight:900;display:block}.pnp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.pnp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:640px){.pnp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.className='pnp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`;
  $('fig').before(bx);
  const sync=()=>{window.__PNV=ST.v;bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v))};
  window.__pnSet=v=>{ST.v=v;history.replaceState(null,'','#v'+v);sync()};
  addEventListener('hashchange',()=>{parseHash();sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(!a)return;e.preventDefault();window.__pnSet(+a.dataset.v)});
  sync();
  {const tw=CFG.town;$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{window.__pnReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

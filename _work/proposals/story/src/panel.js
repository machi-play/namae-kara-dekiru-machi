/* [story] comparison panel (this page only): #v0..#v4 pick the variant; the buttons fill in a sample town; under the app, the profile of every sample town at the card's own width */
{const CARDS=window.__STCFG.cards,TOWNS=window.__STCFG.towns;
  const css=document.createElement('style');css.textContent=`
  .stp{margin:10px 0;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .stp h2{margin:0 0 6px;font-size:14px;font-weight:900}
  .stp .vs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}
  .stp a.vb{display:block;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:6px 8px;text-decoration:none}
  .stp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .stp .vb b{display:block;font-weight:900}.stp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.stp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .stp .tw{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px}
  .stp .tw button{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer}
  .stp a:focus-visible,.stp button:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .sts{margin:18px 0 30px}.sts h2{font-size:18px}.sts .gl{display:grid;gap:12px;justify-content:center}
  .sts .card h3{margin:0 0 10px;font-size:17px;font-weight:900}.sts .card dl{margin-bottom:10px}.sts .card .story{margin:0}
  @media (max-width:900px){.stp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.stp .vs{grid-template-columns:minmax(0,1fr)}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.className='stp';bx.setAttribute('aria-label','まちのプロフィール 比較');
  bx.innerHTML=`<h2>まちのプロフィール（表と紹介文）</h2><nav class="vs" aria-label="案">${CARDS.map(([v,t,d,r])=>`<a class="vb" href="#v${v}" data-v="${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>${r}</i>`:''}</a>`).join('')}</nav>
    <div class="tw" aria-label="サンプルのまち">${TOWNS.map((t,i)=>`<button type="button" data-i="${i}">${t[2]?t[0]+'と'+t[2]:t[0]}</button>`).join('')}</div>`;
  const wrap=document.querySelector('.wrap');wrap.insertBefore(bx,wrap.firstElementChild.nextSibling);
  const ss=document.createElement('section');ss.className='sts';ss.setAttribute('aria-label','サンプルのまちのプロフィール');ss.innerHTML='<h2>サンプルのまち</h2><div class="gl" id="stgl"></div>';wrap.appendChild(ss);
  const mkT=t=>{const T=makeTown(t[2]?'two':'one',t[0],t[1],t[2]||'',t[3]||'');T.lay=layout(T);return T};
  const samples=()=>{const w=$('pcard').getBoundingClientRect().width,gl=$('stgl');gl.style.gridTemplateColumns=`repeat(auto-fill,${Math.round(w)}px)`;
    const out=TOWNS.map(t=>{const T=mkT(t);apply(T);return `<div class="card"><h3>${esc(T.name)}</h3><dl>${$('prof').innerHTML}</dl><p class="story">${esc($('story').textContent)}</p></div>`});
    gl.innerHTML=out.join('');if(town)apply(town);else{$('story').textContent='まちをつくると、ここにまちのプロフィールが出ます。';$('prof').innerHTML='';$('mean').innerHTML=''}};
  const setV=v=>{window.__STV=v;document.body.className=document.body.className.replace(/\bstv\d\b/g,'').trim()+' stv'+v;
    bx.querySelectorAll('a.vb').forEach(a=>a.setAttribute('aria-current',String(+a.dataset.v===v)));
    if(town){const T2=makeTown(town.two?'two':'one',town.A.n,town.A.b,town.B?town.B.n:'',town.B?town.B.b:'');town.sWhy=T2.sWhy;town.tWhy=T2.tWhy;apply(town)}samples()};
  const fromHash=()=>{const m=location.hash.match(/^#v(\d)$/),v=m&&CARDS.some(c=>c[0]===+m[1])?+m[1]:window.__STCFG.def;if(v!==window.__STV)setV(v)};
  addEventListener('hashchange',fromHash);window.__STV=-1;fromHash();
  let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(samples,200)});
  bx.querySelector('.tw').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const t=TOWNS[+b.dataset.i];
    setMode(t[2]?'two':'one');$('n1').value=t[0];$('b1').value=t[1];$('n2').value=t[2]||'';$('b2').value=t[3]||'';syncMD();update();go()});
  /* the opening is not what this page compares: it is closed at once */{const oc=document.getElementById('octa');if(oc)oc.click();scrollTo(0,0)}
  window.__ST={makeTown,layout,apply,samples};
}

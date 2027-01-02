/* [skyfixed] still pictures under the live town (this page only): the selected card's evening and night, at the first view, zoomed half-way and all the way in, and turned 90° */
{const G=window.__SFCFG.gal,css=document.createElement('style');css.textContent=`
  .sfg{margin:14px 0 6px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .sfg h3{margin:10px 0 6px;font-size:13.5px;font-weight:900}
  .sfg .gg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}
  .sfg figure{margin:0;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:10px;overflow:hidden}
  .sfg img{display:block;width:100%;height:auto}.sfg figcaption{padding:3px 7px 5px;font-size:11px;color:#4a463d}
  @media (max-width:900px){.sfg .gg{grid-template-columns:repeat(2,minmax(0,1fr))}}`;document.head.appendChild(css);
  const box=document.createElement('section');box.className='sfg';box.setAttribute('aria-label','静止画');$('fig').after(box);let cur=-1;
  window.__sfGal=v=>{if(v===cur||!G[v])return;cur=v;box.innerHTML=G[v].map(([h,list])=>`<h3>${h}</h3><div class="gg">${list.map(([f,c])=>`<figure><img loading="lazy" src="${f}" alt="${c}"><figcaption>${c}</figcaption></figure>`).join('')}</div>`).join('')};
  window.__sfGal(window.__SFV|0)}

/* [mountain] comparison panel (this page only). #v0 #v1 #v3 #v4 choose the design (#v2 北アルプス was not adopted; the numbers were kept), a letter after it the option (#v1b = 里山の森 b, #v3c = 富士山型 約2倍), w=1|2 the winter look of 3; s=春|夏|秋|冬, t=昼|夕方, n=town, cam=all|front|oblique|low ride along in the hash (#v2&s=秋&t=夕方). */
{const VS=window.__MVS;
  const TOWNS=window.__MTOWNS;
  const OPTS=window.__MOPTS||{},IDS=VS.map(x=>x[0]);const H=()=>{const h=location.hash.replace(/^#/,''),o={};h.split('&').forEach((kv,i)=>{const m=!i&&/^v(\d)([a-d])?$/.exec(kv);if(m){o.v=+m[1];if(m[2])o.o=m[2];return}const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};
  const st=Object.assign({v:1,s:'夏',t:'昼',n:TOWNS[0][0],cam:'all'},H());if(!IDS.includes(st.v|0))st.v=1;st.v|=0;const okO=()=>{const L=OPTS[st.v];if(!L){st.o='a';return}if(!L.some(x=>x[0]===st.o))st.o='a'};okO();st.w=st.w==='2'||st.w===2?2:1;if(!['春','夏','秋','冬'].includes(st.s))st.s='夏';if(!['昼','夕方'].includes(st.t))st.t='昼';
  if(!['all','front','oblique','low','near'].includes(st.cam))st.cam='all';
  window.__MV=st.v;window.__MO=st.o;window.__MW=st.w;
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.season=st.s;T.time=st.t;fx.delete('snow');if(st.s==='冬')fx.add('snow');if(st.t!=='昼')fx.delete('rainbow');
    T.fx=fx;T.tWhy=T.sWhy=`比較用の「${st.s}・${st.t}」`;return T};
  /* probe for the checks: the layout of a name without drawing it */
  window.__probe=(n,b)=>{const T=mk0('one',n,b||'2000-05-01');T.lay=layout(T);const L=T.lay,C=L.C,isR=q=>q&&q.t==='road';let tun=0;L.all.forEach(c=>{if(!isR(c))return;[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const q=C[c.i+a]?.[c.j+b];if(q&&!isR(q)&&q.t!=='river'&&q.t!=='sea'&&q.t!=='bridge'&&q.e>=3)tun++})});
    return {n,name:T.name,ter:T.ter,N:L.N,two:T.two,lm:T.A.lm.k,lms:L.lms,mt:L.all.filter(c=>c.e>=3).length,maxE:Math.max(...L.all.map(c=>c.e)),tunFaces:tun,river:L.all.some(c=>c.t==='river'),rail:L.all.some(c=>c.rail),fx:[...T.fx],cv:[...T.cv]}};
  const css=document.createElement('style');css.textContent=`
  .mvp{position:absolute;top:clamp(8px,1.6vw,16px);right:clamp(8px,1.6vw,16px);z-index:6;width:min(360px,44%);max-height:calc(100% - 90px);overflow:auto;background:rgba(253,246,236,.96);border:1px solid #ead6bb;border-radius:16px;padding:10px 12px;
    font:13px/1.45 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b2f25;box-shadow:0 6px 18px rgba(80,50,20,.16)}
  .mvp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .mvp summary::-webkit-details-marker{display:none}.mvp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#9a7b5c}.mvp:not([open]) summary::after{content:'ひらく'}
  .mvp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .mvp .gl{width:100%;font-size:11px;font-weight:700;color:#9a7b5c;letter-spacing:.04em}
  .mvp button{font:inherit;border:1px solid #e2c9a6;background:#fffaf3;color:#3b2f25;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .mvp button[aria-pressed=true]{background:#b8572f;border-color:#b8572f;color:#fff}
  .mvp button:focus-visible{outline:3px solid #e0a35a;outline-offset:2px}
  .mvp .vl{display:grid;gap:4px;margin-top:8px}
  .mvp .vl button{border-radius:10px;text-align:left;padding:5px 9px}
  .mvp .vl button small{display:block;font-size:11.5px;line-height:1.35;color:inherit;opacity:.85}
  .mvp .stt{font-size:12px;color:#8a6d50;margin-top:6px}
  @media (max-width:760px){.mvp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='mvp';bx.className='mvp';bx.open=true;bx.setAttribute('aria-label','山の描き方 比較（試作）');
  bx.innerHTML=`<summary>山の描き方 比較（試作）</summary>
    <div class="vl" role="group" aria-label="案">${VS.map(([v,t,d])=>`<button type="button" data-v="${v}"><b>${v} ${t}</b><small>${d}</small></button>`).join('')}</div>
    <div class="gr" role="group" aria-label="描き方" id="mvo"></div>
    <div class="gr" role="group" aria-label="冬の雪" id="mvw"><span class="gl">冬の雪（富士山型）</span><button type="button" data-w="1">冬A 雪の縞</button><button type="button" data-w="2">冬B 厚い雪・雪けむり</button></div>
    <div class="gr" role="group" aria-label="季節"><span class="gl">季節</span>${['春','夏','秋','冬'].map(x=>`<button type="button" data-s="${x}">${x}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${['昼','夕方'].map(x=>`<button type="button" data-t="${x}">${x}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${[['all','全体'],['front','正面'],['oblique','斜め'],['near','近く'],['low','低い目線']].map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="まち"><span class="gl">まち（山あいの町）</span>${TOWNS.map(([x,d])=>`<button type="button" data-n="${x}" title="${d}">${x}</button>`).join('')}</div>
    <p class="stt" id="mvst" aria-live="polite"></p>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{const L=OPTS[st.v],mo=bx.querySelector('#mvo');mo.hidden=!L;if(L)mo.innerHTML=`<span class="gl">${st.v===1?'森の描き方':'山の高さ'}</span>`+L.map(([k,t])=>`<button type="button" data-o="${k}" aria-pressed="${k===st.o}">${st.v}${k} ${t}</button>`).join('');
    bx.querySelector('#mvw').hidden=st.v!==3;bx.querySelectorAll('[data-w]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.w===st.w));
    bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===st.v));bx.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===st.s));
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===st.t));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===st.cam));bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===st.n));
    try{history.replaceState(null,'',`#v${st.v}${OPTS[st.v]?st.o:''}${st.v===3&&st.w===2?'&w=2':''}`)}catch(e){}};sync();
  addEventListener('hashchange',()=>{const h=H();if(h.v===undefined||!IDS.includes(h.v))return;const o=h.o||'a',w=h.w==='2'?2:1;if(h.v!==st.v||o!==st.o||w!==st.w){st.v=h.v;st.o=o;st.w=w;okO();sync();rebuild()}});
  const cam=()=>{R3.mtView(st.cam)};window.__mtCam=cam;
  const rebuild=()=>{if(!town||!R3.ready)return;window.__MV=st.v;window.__MO=st.o;window.__MW=st.w;const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}R3.build(town);cam()};
  window.__rebuild=rebuild;window.__mtSet=(v,o,w)=>{st.v=v;st.o=o||'a';st.w=w||1;okO();sync();rebuild()};
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-v],[data-o],[data-w],[data-s],[data-t],[data-cam],[data-n]');if(!b)return;const d=b.dataset;
    if(d.v!==undefined){st.v=+d.v;okO();sync();rebuild();return}if(d.o){st.o=d.o;sync();rebuild();return}if(d.w){st.w=+d.w;sync();rebuild();return}if(d.s){st.s=d.s;sync();rebuild();return}if(d.t){st.t=d.t;sync();rebuild();return}
    if(d.n){st.n=d.n;const tw=TOWNS.find(x=>x[0]===st.n);$('n1').value=st.n;if(tw&&tw[2]){setMode('two');$('n2').value=tw[2];$('b2').value='2001-09-01';syncMD()}else setMode('one');sync();rebuild();return}if(d.cam){st.cam=d.cam;sync();cam()}});
  {const tw=TOWNS.find(x=>x[0]===st.n);$('n1').value=st.n;$('b1').value='2000-05-01';if(tw&&tw[2]){setMode('two');$('n2').value=tw[2];$('b2').value='2001-09-01'}else setMode('one');syncMD();update();go()}
  setTimeout(()=>{if(st.cam!=='all')cam()},2500);}

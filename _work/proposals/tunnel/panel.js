/* [tunnel] comparison panel (this page only). #v0..#v4 chooses the design; s=春|冬, t=昼|夜, n=town, cam=all|front|oblique|low|car ride along in the hash (#v3&s=冬&t=夜). */
{const VS=[[0,'現在','今のアプリ：丘の面に黒い四角の板＋石の柱と笠石。（変更なし）'],
    [1,'コンクリートの坑門','面壁型の現代の道路トンネル（国道の山岳トンネルの坑口）。アーチの開口、扁額「〇〇トンネル」、内部は入口から奥へ暗くなり天井にナトリウム灯の橙の列、路面の線が中へ続く'],
    [2,'石積みの坑門（れんが・石）','明治・大正の鉄道トンネル（碓氷峠のれんがトンネル群など）。れんがの面壁、石の迫石と要石、隅石、蛇腹と胸壁、袖壁（翼壁）、上に苔と草'],
    [3,'1の昼夜対応','1と同じ形。夜は中の灯が強く光り、坑口の路面に暖かい光だまり、扁額を照らす灯'],
    [4,'ベルマウス＋植栽','突出型（ベルマウス）の坑門：草の土手から丸いフードが突き出し、口が少し広がって斜めに切れる。低い袖壁、土手に植え込み。おもちゃのような柔らかい形']];
  const TOWNS=['滝台','花畑町','峠路'];
  const H=()=>{const h=location.hash.replace(/^#/,''),o={};h.split('&').forEach((kv,i)=>{if(!i&&/^v\d$/.test(kv)){o.v=+kv[1];return}const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};
  const st=Object.assign({v:1,s:'春',t:'昼',n:'滝台',cam:'all'},H());st.v=Math.max(0,Math.min(4,st.v|0));if(!['春','冬'].includes(st.s))st.s='春';if(!['昼','夜'].includes(st.t))st.t='昼';
  window.__TV=st.v;
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.season=st.s;T.time=st.t;fx.delete('snow');if(st.s==='冬')fx.add('snow');if(st.t!=='昼')fx.delete('rainbow');if(st.t==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    T.fx=fx;T.tWhy=T.sWhy=`比較用の「${st.s}・${st.t}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .tvp{position:absolute;top:clamp(8px,1.6vw,16px);right:clamp(8px,1.6vw,16px);z-index:6;width:min(360px,44%);max-height:calc(100% - 90px);overflow:auto;background:rgba(253,246,236,.96);border:1px solid #ead6bb;border-radius:16px;padding:10px 12px;
    font:13px/1.45 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b2f25;box-shadow:0 6px 18px rgba(80,50,20,.16)}
  .tvp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .tvp summary::-webkit-details-marker{display:none}.tvp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#9a7b5c}.tvp:not([open]) summary::after{content:'ひらく'}
  .tvp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .tvp .gl{width:100%;font-size:11px;font-weight:700;color:#9a7b5c;letter-spacing:.04em}
  .tvp button{font:inherit;border:1px solid #e2c9a6;background:#fffaf3;color:#3b2f25;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .tvp button[aria-pressed=true]{background:#b8572f;border-color:#b8572f;color:#fff}
  .tvp button:focus-visible{outline:3px solid #e0a35a;outline-offset:2px}
  .tvp .vl{display:grid;gap:4px;margin-top:8px}
  .tvp .vl button{border-radius:10px;text-align:left;padding:5px 9px}
  .tvp .vl button small{display:block;font-size:11.5px;line-height:1.35;color:inherit;opacity:.85}
  .tvp .stt{font-size:12px;color:#8a6d50;margin-top:6px}
  @media (max-width:760px){.tvp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='tvp';bx.className='tvp';bx.open=true;bx.setAttribute('aria-label','トンネル 比較（試作）');
  bx.innerHTML=`<summary>トンネル 比較（試作）</summary>
    <div class="vl" role="group" aria-label="案">${VS.map(([v,t,d])=>`<button type="button" data-v="${v}"><b>${v} ${t}</b><small>${d}</small></button>`).join('')}</div>
    <div class="gr" role="group" aria-label="季節"><span class="gl">季節</span>${['春','冬'].map(x=>`<button type="button" data-s="${x}">${x}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${['昼','夜'].map(x=>`<button type="button" data-t="${x}">${x}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${[['all','全体'],['front','トンネル正面'],['oblique','斜め'],['low','低い目線'],['car','車が入る']].map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="まち"><span class="gl">まち（トンネルのある町）</span>${TOWNS.map(x=>`<button type="button" data-n="${x}">${x}</button>`).join('')}<button type="button" data-cam="rail">線路のトンネル</button></div>
    <div class="gr" role="group" aria-label="坑口"><span class="gl">坑口</span><button type="button" id="tvnext">次の坑口へ</button><span class="stt" id="tvst" aria-live="polite"></span></div>
    <p class="stt">比較シート：<a href="preview.png" target="_blank" rel="noopener">preview.png</a>（案×昼・夜・冬×正面・斜め、車と電車が入る様子）</p>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  let pi=0;
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===st.v));bx.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===st.s));
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===st.t));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===st.cam));bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===st.n));
    try{history.replaceState(null,'',`#v${st.v}`)}catch(e){}};sync();
  addEventListener('hashchange',()=>{const h=H();if(h.v!==undefined&&h.v!==st.v&&h.v>=0&&h.v<=4){st.v=h.v;sync();rebuild()}});
  const note=t=>{$('tvst').textContent=t};
  const cam=()=>{const P=window.__tunP||[];if(st.cam==='all'){R3.tunView('all');note('');return}
    if(st.cam==='rail'){if(!R3.tunView('railo'))note(st.v?'この町には線路のトンネルがありません（峠路にあります）':'線路のトンネルの寄りは案1〜4で');return}
        if(!P.length){note('この町にはトンネルがありません');return}pi%=P.length;R3.tunView(st.cam,pi);note(`坑口 ${pi+1} / ${P.length}　${P[pi]?'':''}`)};
  window.__tunCam=cam;
  const rebuild=()=>{if(!town||!R3.ready)return;window.__TV=st.v;const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}R3.build(town);cam()};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-v],[data-s],[data-t],[data-cam],[data-n]');if(!b)return;const d=b.dataset;
    if(d.v!==undefined){st.v=+d.v;sync();rebuild();return}if(d.s){st.s=d.s;sync();rebuild();return}if(d.t){st.t=d.t;sync();rebuild();return}
    if(d.n){st.n=d.n;pi=0;$('n1').value=st.n;sync();rebuild();return}if(d.cam){st.cam=d.cam;sync();cam()}});
  $('tvnext').addEventListener('click',()=>{pi++;if(st.cam==='all'||st.cam==='rail')st.cam='front';sync();cam()});
  $('n1').value=st.n;$('b1').value='2000-05-01';syncMD();setMode('one');update();go();
  setTimeout(()=>{if(st.cam!=='all')cam()},2500);}

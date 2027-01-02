/* [windmill] test panel (this page only).
   ?v=0..4 the windmill design (0 = 現在, the app's windmill unchanged), ?c=hiru|yuu|yoru|fuyu, ?n=name (default 颯), ?m=month.
   The name and month still decide the town; the time / season is set over it before the town is drawn. */
{const Q=new URLSearchParams(location.search);
  const CVS=[[0,'現在','参考：今のアプリの風車（変更なし）。塔の壁から長い軸が出ている形'],
    [1,'キャップの胸から','参考：オランダの塔型風車。回るキャップ（帽子）の前が胸（ブレスト）として張り出し、軸はそこから出る。軸は羽根側を少し上げて傾け（実物は5〜15°ほど）、羽根の下端を塔から離す'],
    [2,'舟形キャップ＋尾車','参考：イギリスの塔型風車。舟形の木のキャップの前の妻から軸が出て、後ろの小さな尾車（ファンテイル）がキャップを風上へ回す'],
    [3,'木の頭箱＋舵棒','参考：スペイン・ラ・マンチャ地方の白い塔型風車。円錐の帽子の下から軸が出て、後ろの長い棒（舵棒）を地面まで下ろして帽子ごと向きを変える'],
    [4,'短い羽根＋軸受け','参考：特定の型ではなく、今の形をいちばん少なく直す案。羽根を約2割短くして塔へ寄せ、帽子の下の壁に丸い軸受け台をつけて短い軸だけ見せる']];
  const CONDS=[['hiru','昼',{time:'昼'}],['yuu','夕',{time:'夕方'}],['yoru','夜',{time:'夜'}],['fuyu','冬',{season:'冬',time:'昼',snow:1}]];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__MV=clampI(Q.get('v'),0,CVS.length-1,1);
  window.__COND=CONDS.some(c=>c[0]===Q.get('c'))?Q.get('c'):'hiru';
  const condOf=k=>CONDS.find(c=>c[0]===k)||CONDS[0];
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),[,lab,c]=condOf(window.__COND),fx=new Set(T.fx);
    if(c.season)T.season=c.season;T.time=c.time;fx.delete('snow');if(c.snow)fx.add('snow');if(c.time!=='昼')fx.delete('rainbow');if(c.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    T.fx=fx;T.tWhy=`比較用の「${lab}」`;if(c.season)T.sWhy=T.tWhy;return T};
  /* a floating picker in the top-right corner of the view (the name board is top-left, the zoom / turn buttons bottom-right); below 760px wide it sits under the view instead */
  const css=document.createElement('style');css.textContent=`
  .mvp{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:6;width:min(310px,38%);max-height:calc(100% - 96px);overflow:auto;background:rgba(251,247,240,.95);border:1px solid #e3d8c6;border-radius:16px;padding:10px 12px;
    font:13px/1.4 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b332b;box-shadow:0 6px 18px rgba(59,51,43,.14)}
  .mvp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .mvp summary::-webkit-details-marker{display:none}.mvp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#8a7d6e}.mvp:not([open]) summary::after{content:'ひらく'}
  .mvp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .mvp .gl{width:100%;font-size:11px;font-weight:700;color:#8a7d6e;letter-spacing:.04em}
  .mvp button{font:inherit;border:1px solid #ddd2c1;background:#fff;color:#3b332b;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .mvp button[aria-pressed=true]{background:#3b332b;border-color:#3b332b;color:#fff}
  .mvp button:focus-visible{outline:3px solid #d9a066;outline-offset:2px}
  .mvp button.pri{background:#b8572f;border-color:#b8572f;color:#fff;font-weight:700;border-radius:10px;padding:5px 14px}
  .mvp .ref{margin:6px 0 0;font-size:12px;color:#5f554a;background:#f3ece1;border-radius:10px;padding:6px 8px}
  .mvp .st{font-size:12px;color:#8a7d6e}
  @media (max-width:760px){.mvp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='mvp';bx.className='mvp';bx.open=true;bx.setAttribute('aria-label','風車の羽根の付け方 比較（試作）');
  bx.innerHTML=`<summary>風車の羽根の付け方（試作）</summary>
    <div class="gr" role="group" aria-label="風車の案"><span class="gl">風車の案</span>${CVS.map(([v,t])=>`<button type="button" data-mv="${v}">${v?v+' ':''}${t}</button>`).join('')}</div>
    <p class="ref" id="mvref"></p>
    <div class="gr" role="group" aria-label="時間・季節"><span class="gl">時間・季節</span>${CONDS.map(([k,t])=>`<button type="button" data-c="${k}">${t}</button>`).join('')}</div>
    <div class="gr"><button type="button" class="pri" id="mfocus">風車へ寄る</button><span class="st" id="mst" aria-live="polite"></span></div>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{bx.querySelectorAll('[data-mv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.mv===window.__MV));
    bx.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===window.__COND));
    $('mvref').textContent=CVS[window.__MV][2];Q.set('v',window.__MV);Q.set('c',window.__COND);history.replaceState(null,'','?'+Q)};sync();
  const note=t=>{$('mst').textContent=t};
  const rebuild=()=>{if(!town||!R3.ready)return false;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);R3.setPose(pose);const ok=!!window.__millAt;note(ok?'':'この町には風車がありません');return ok};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-mv],[data-c]');if(!b)return;if(b.dataset.mv!==undefined)window.__MV=+b.dataset.mv;else window.__COND=b.dataset.c;sync();rebuild()});
  $('mfocus').addEventListener('click',()=>{if(!R3.focusMill||!R3.focusMill())note('この町には風車がありません')});
  /* start straight away with the town 颯 (5月) — its landmark is the windmill */
  const nm=Q.get('n')||'颯',mo=clampI(Q.get('m'),1,12,5);
  $('n1').value=nm;$('b1').value=`2000-${String(mo).padStart(2,'0')}-01`;syncMD();setMode('one');update();go();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

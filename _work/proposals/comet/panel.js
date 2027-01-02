/* [comet] test panel (this page only).
   ?v=0..5 the comet drawing (0 = 現在, the app's comet unchanged), ?n=name (default 彗), ?m=month (default 8).
   The name 彗 makes the town a night town with the comet. */
{const Q=new URLSearchParams(location.search);
  const CVS=[[0,'現在','参考：今のアプリのほうき星（変更なし）。空のドームに貼った1枚の絵で、頭と2本の尾'],
    [1,'写真のような彗星','参考：ヘール・ボップ彗星（1997）の写真。小さく明るい緑がかった白い頭（コマ）から、まっすぐ細い青いイオンの尾と、幅広くゆるく曲がるクリーム色のちりの尾が分かれてのびる'],
    [2,'金色の長い尾','参考：ネオワイズ彗星（2020）の夕空の写真。細長くゆるく曲がる金色のちりの尾に細い筋（すじ）が流れ、その横にかすかな青いイオンの尾'],
    [3,'絵本風','参考：絵本や切り絵の夜空。まるい頭とすっきりした3本の帯の尾をやわらかなグラデーションで描き、小さなきらめきを添える（町のローポリの絵柄に合わせた案）'],
    [4,'立体の尾（太陽の向きから計算）','参考：マクノート彗星（2007）など、地平線近くの夕方の彗星。地平線の下の太陽の向きをもとに、イオンの尾は太陽と正反対へまっすぐ、ちりの尾は軌道に沿って遅れて曲がるよう、尾の形を空の球面の上に点と帯で組み立てる。テクスチャを引きのばさないので、寄っても回してもくっきり'],
    [5,'ゆっくりゆらめく尾','参考：1の写真風に、尾の筋がとてもゆっくり外へ流れ、明るさがかすかにゆらぐ動きを加えた案（動きを減らす設定では止まる）']];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__CV=clampI(Q.get('v'),0,CVS.length-1,1);
  /* a floating picker in the top-right corner of the view (the name board is top-left, the zoom / turn buttons bottom-right); below 760px wide it sits under the view instead */
  const css=document.createElement('style');css.textContent=`
  .cvp{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:6;width:min(300px,38%);max-height:calc(100% - 110px);overflow:auto;background:rgba(251,247,240,.95);border:1px solid #e3d8c6;border-radius:16px;padding:10px 12px;
    font:13px/1.4 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b332b;box-shadow:0 6px 18px rgba(59,51,43,.14)}
  .cvp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .cvp summary::-webkit-details-marker{display:none}.cvp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#8a7d6e}.cvp:not([open]) summary::after{content:'ひらく'}
  .cvp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .cvp .gl{width:100%;font-size:11px;font-weight:700;color:#8a7d6e;letter-spacing:.04em}
  .cvp button{font:inherit;border:1px solid #ddd2c1;background:#fff;color:#3b332b;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .cvp button[aria-pressed=true]{background:#3b332b;border-color:#3b332b;color:#fff}
  .cvp button:focus-visible{outline:3px solid #d9a066;outline-offset:2px}
  .cvp button.pri{background:#b8572f;border-color:#b8572f;color:#fff;font-weight:700;border-radius:10px;padding:5px 14px}
  .cvp .ref{margin:6px 0 0;font-size:12px;color:#5f554a;background:#f3ece1;border-radius:10px;padding:6px 8px}
  .cvp .st{font-size:12px;color:#8a7d6e}
  @media (max-width:760px){.cvp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='cvp';bx.className='cvp';bx.open=true;bx.setAttribute('aria-label','ほうき星の描き方 比較（試作）');
  bx.innerHTML=`<summary>ほうき星の描き方（試作）</summary>
    <div class="gr" role="group" aria-label="ほうき星の案"><span class="gl">ほうき星の案</span>${CVS.map(([v,t])=>`<button type="button" data-cv="${v}">${v?v+' ':''}${t}</button>`).join('')}</div>
    <p class="ref" id="cvref"></p>
    <div class="gr"><button type="button" class="pri" id="cfocus">彗星を見る</button><button type="button" id="cback">はじめの眺め</button><span class="st" id="cst" aria-live="polite"></span></div>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{bx.querySelectorAll('[data-cv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.cv===window.__CV));
    $('cvref').textContent=CVS[window.__CV][2];Q.set('v',window.__CV);history.replaceState(null,'','?'+Q)};sync();
  const note=t=>{$('cst').textContent=t};
  const rebuild=()=>{if(!town||!R3.ready)return false;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);R3.setPose(pose);const ok=town.cv.has('comet')&&town.time==='夜';note(ok?'':'この町にはほうき星がありません（名前に「彗」、夜の町）');return ok};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-cv]');if(!b)return;window.__CV=+b.dataset.cv;sync();rebuild()});
  $('cfocus').addEventListener('click',()=>{if(!R3.lookComet||!R3.lookComet())note('この町にはほうき星がありません')});
  $('cback').addEventListener('click',()=>{R3.resetView();window.__rebuild()});
  /* start straight away with the town 彗 (8月): the name gives a night town with the comet */
  const nm=Q.get('n')||'彗',mo=clampI(Q.get('m'),1,12,8);
  $('n1').value=nm;$('b1').value=`2000-${String(mo).padStart(2,'0')}-01`;syncMD();setMode('one');update();go();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

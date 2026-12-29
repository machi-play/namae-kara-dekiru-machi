/* [orchard] test panel (this page only).
   ?v=0..5 the orchard design (0 = 現在, the app's orchard unchanged), ?s=春|夏|秋|冬 (or ?m=month), ?t=昼|夕方|夜, ?n=name (default 果林).
   The name and month still decide the town; the season / time is set over it before the town is drawn. */
{const Q=new URLSearchParams(location.search);
  const CVS=[[0,'現在','参考：今のアプリの果樹園（変更なし）。丸い木が4本ずつ並ぶ'],
    [1,'りんご園','参考：日本のりんご園。低く横に広い開心形の木が列に並び、列の間は草。春は白〜うす桃の花、秋は赤い実と地面の銀色の反射シート、収穫コンテナと三脚はしご'],
    [2,'梨棚','参考：日本の梨園の棚仕立て。柱で支えた頭上の平らな棚に枝を這わせ、春は白い花、夏は実に紙袋をかける。秋は袋を外した茶色の実と収穫コンテナ'],
    [3,'みかんの段々畑','参考：斜面を石垣で段にしたみかん畑。丸く濃い緑の常緑樹で、秋から冬にかけて橙の実がなり、冬も葉が落ちない'],
    [4,'桃園','参考：日本の桃園。低い開心形の木で、春は濃い桃色の花が葉より先に咲く。夏は実に袋をかけ、熟した実と収穫かご'],
    [5,'ぶどう棚','参考：日本のぶどう園の棚仕立て。頭上の棚につるを這わせ、夏は房に白い紙の袋や笠をかけ、秋は紫や黄緑の房が棚の下に下がる']];
  const SEAS=['春','夏','秋','冬'],TIMES=[['昼','昼'],['夕方','夕'],['夜','夜']];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__OV=clampI(Q.get('v'),0,CVS.length-1,1);
  const mo=clampI(Q.get('m'),1,12,10);
  window.__SEA=SEAS.includes(Q.get('s'))?Q.get('s'):SEASONS[mo-1];
  window.__TIME=TIMES.some(t=>t[0]===Q.get('t'))?Q.get('t'):'昼';
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.season=window.__SEA;T.time=window.__TIME;
    fx.delete('snow');if(T.season==='冬')fx.add('snow');if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    fx.add('orchard');T.fx=fx;T.tWhy=T.sWhy=`比較用の「${T.season}・${T.time}」`;return T};
  /* a floating picker in the top-right corner of the view (the name board is top-left, the zoom / turn buttons bottom-right); below 760px wide it sits under the view instead */
  const css=document.createElement('style');css.textContent=`
  .ovp{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:6;width:min(300px,38%);max-height:calc(100% - 96px);overflow:auto;background:rgba(251,247,240,.95);border:1px solid #e3d8c6;border-radius:16px;padding:10px 12px;
    font:13px/1.4 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b332b;box-shadow:0 6px 18px rgba(59,51,43,.14)}
  .ovp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .ovp summary::-webkit-details-marker{display:none}.ovp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#8a7d6e}.ovp:not([open]) summary::after{content:'ひらく'}
  .ovp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .ovp .gl{width:100%;font-size:11px;font-weight:700;color:#8a7d6e;letter-spacing:.04em}
  .ovp button{font:inherit;border:1px solid #ddd2c1;background:#fff;color:#3b332b;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .ovp button[aria-pressed=true]{background:#3b332b;border-color:#3b332b;color:#fff}
  .ovp button:focus-visible{outline:3px solid #d9a066;outline-offset:2px}
  .ovp button.pri{background:#b8572f;border-color:#b8572f;color:#fff;font-weight:700;border-radius:10px;padding:5px 14px}
  .ovp .ref{margin:6px 0 0;font-size:12px;color:#5f554a;background:#f3ece1;border-radius:10px;padding:6px 8px}
  .ovp .st{font-size:12px;color:#8a7d6e}
  @media (max-width:760px){.ovp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='ovp';bx.className='ovp';bx.open=true;bx.setAttribute('aria-label','果樹園の木 比較（試作）');
  bx.innerHTML=`<summary>果樹園の木（試作）</summary>
    <div class="gr" role="group" aria-label="果樹園の案"><span class="gl">果樹園の案</span>${CVS.map(([v,t])=>`<button type="button" data-ov="${v}">${v} ${t}</button>`).join('')}</div>
    <p class="ref" id="ovref"></p>
    <div class="gr" role="group" aria-label="季節"><span class="gl">季節・時間</span>${SEAS.map(s=>`<button type="button" data-s="${s}">${s}</button>`).join('')}<span style="width:6px"></span>${TIMES.map(([k,t])=>`<button type="button" data-t="${k}">${t}</button>`).join('')}</div>
    <div class="gr"><button type="button" class="pri" id="ofocus">果樹園へ寄る</button><span class="st" id="ost" aria-live="polite"></span></div>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{bx.querySelectorAll('[data-ov]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.ov===window.__OV));
    bx.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===window.__SEA));
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===window.__TIME));
    $('ovref').textContent=CVS[window.__OV][2];Q.set('v',window.__OV);Q.set('s',window.__SEA);Q.set('t',window.__TIME);Q.delete('m');history.replaceState(null,'','?'+Q)};sync();
  const note=t=>{$('ost').textContent=t};
  const rebuild=()=>{if(!town||!R3.ready)return false;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);R3.setPose(pose);const ok=!!(window.__orcCells&&window.__orcCells.length);note(ok?'':'この町には果樹園がありません');return ok};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-ov],[data-s],[data-t]');if(!b)return;if(b.dataset.ov!==undefined)window.__OV=+b.dataset.ov;else if(b.dataset.s)window.__SEA=b.dataset.s;else window.__TIME=b.dataset.t;sync();rebuild()});
  $('ofocus').addEventListener('click',()=>{if(!R3.focusOrc||!R3.focusOrc())note('この町には果樹園がありません')});
  /* start straight away with the town 果林 — 果 brings the orchard */
  const nm=Q.get('n')||'果林';
  $('n1').value=nm;$('b1').value=`2000-${String(mo).padStart(2,'0')}-01`;syncMD();setMode('one');update();go();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

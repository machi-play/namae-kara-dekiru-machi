/* [castle] test panel (this page only).
   ?cv=0..5 the castle design (0 = 現在, the app's castle unchanged), ?c=hiru|yuu|yoru|fuyu, ?n=name (default 姫野), ?m=month.
   The name and month still decide the town; the time / season is set over it before the town is drawn. */
{const Q=new URLSearchParams(location.search);
  const CVS=[[0,'現在','参考：今のアプリのお城（変更なし）'],
    [1,'参考画像どおり','参考：いただいた参考画像の構成（四隅の丸い塔・中央の角の天守塔・門楼・左右の垂れ幕）。白い壁に桃色の円錐屋根は、ノイシュヴァンシュタイン城を手本にしたディズニーの「眠れる森の美女の城」の系譜'],
    [2,'すらりと上品に','参考：ノイシュヴァンシュタイン城（高さの違う細い塔）、シャンボール城の屋根に林立する小塔、カルカソンヌの細長い円錐屋根。塔の中ほどに帯（胴蛇腹）、天守の角に小さな見張り塔（ブラティザン）'],
    [3,'まるくかわいく','参考：シントラのペーナ宮殿の丸い塔、積み木やおもちゃのお城。太く低い塔に鐘形の屋根、丸い狭間、大きな丸窓。部品を少なく大きく'],
    [4,'桜色の石・ローズの屋根','参考：ペーナ宮殿のパステルの壁、カリフォルニアのディズニーランドの城の淡いピンクの石。形は案1と同じ'],
    [5,'青灰色のスレート屋根','参考：ノイシュヴァンシュタイン城やロワールの城（シャンボール城）の青灰色のスレート屋根と白い壁。旗と垂れ幕だけピンク。形は案1と同じ']];
  const CONDS=[['hiru','昼',{time:'昼'}],['yuu','夕',{time:'夕方'}],['yoru','夜',{time:'夜'}],['fuyu','冬',{season:'冬',time:'昼',snow:1}]];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__CV=clampI(Q.get('cv'),0,CVS.length-1,1);
  window.__COND=CONDS.some(c=>c[0]===Q.get('c'))?Q.get('c'):'hiru';
  const condOf=k=>CONDS.find(c=>c[0]===k)||CONDS[0];
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),[,lab,c]=condOf(window.__COND),fx=new Set(T.fx);
    if(c.season)T.season=c.season;T.time=c.time;fx.delete('snow');if(c.snow)fx.add('snow');if(c.time!=='昼')fx.delete('rainbow');if(c.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    T.fx=fx;T.tWhy=`比較用の「${lab}」`;if(c.season)T.sWhy=T.tWhy;return T};
  /* a floating picker in the top-right corner of the view (the name board is top-left, the zoom / turn buttons bottom-right); below 760px wide it sits under the view instead */
  const css=document.createElement('style');css.textContent=`
  .cvp{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:6;width:min(330px,40%);max-height:calc(100% - 96px);overflow:auto;background:rgba(251,247,240,.95);border:1px solid #e3d8c6;border-radius:16px;padding:10px 12px;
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
  const bx=document.createElement('details');bx.id='cvp';bx.className='cvp';bx.open=true;bx.setAttribute('aria-label','お城のデザイン比較（試作）');
  bx.innerHTML=`<summary>お城のデザイン（試作）</summary>
    <div class="gr" role="group" aria-label="お城の案"><span class="gl">お城の案</span>${CVS.map(([v,t])=>`<button type="button" data-cv="${v}">${v?v+' ':''}${t}</button>`).join('')}</div>
    <p class="ref" id="cvref"></p>
    <div class="gr" role="group" aria-label="時間・季節"><span class="gl">時間・季節</span>${CONDS.map(([k,t])=>`<button type="button" data-c="${k}">${t}</button>`).join('')}</div>
    <div class="gr"><button type="button" class="pri" id="cfocus">お城へ寄る</button><span class="st" id="cst" aria-live="polite"></span></div>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{bx.querySelectorAll('[data-cv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.cv===window.__CV));
    bx.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===window.__COND));
    $('cvref').textContent=CVS[window.__CV][2];Q.set('cv',window.__CV);Q.set('c',window.__COND);history.replaceState(null,'','?'+Q)};sync();
  const note=t=>{$('cst').textContent=t};
  const rebuild=()=>{if(!town||!R3.ready)return false;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);R3.setPose(pose);const ok=!!window.__castleAt;note(ok?'':'この町にはお城がありません');return ok};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-cv],[data-c]');if(!b)return;if(b.dataset.cv!==undefined)window.__CV=+b.dataset.cv;else window.__COND=b.dataset.c;sync();rebuild()});
  $('cfocus').addEventListener('click',()=>{if(!R3.focusCastle||!R3.focusCastle())note('この町にはお城がありません')});
  /* start straight away with the real town 姫野 (its landmark is the castle) */
  const nm=Q.get('n')||'姫野',mo=clampI(Q.get('m'),1,12,5);
  $('n1').value=nm;$('b1').value=`2000-${String(mo).padStart(2,'0')}-01`;syncMD();setMode('one');update();go();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

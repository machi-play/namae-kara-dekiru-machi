/* [cityhall] test panel (this page only).
   ?hv=0..4 the hall design (0 = 現在, the app's hall unchanged), ?sg=0..4 the lettering, ?c=hiru|yoru|fuyu, ?n=name, ?m=month.
   Conditions are a small override on the town the name builds: the name and month still decide the layout, then the time / season is set before it is drawn. */
{const Q=new URLSearchParams(location.search);
  const HVS=[[0,'現在','参考：今のアプリの市役所（変更なし）'],
    [1,'参考画像どおり','参考：いただいた参考画像の構成（本庁舎＋低層の議会棟・車寄せ・前庭の噴水・駐車場）。地方都市に多い、3階建て本庁舎と低い議会棟を並べた昭和〜平成期の庁舎配置'],
    [2,'入口を強調','参考：名古屋市役所本庁舎・愛知県庁の正面の車寄せ（柱で支えた大庇）、横浜市庁舎のガラス張りのアトリウム入口。国旗・県旗・市旗の3本の旗竿'],
    [3,'緑を増やす','参考：豊島区役所の「豊島の森」（屋上庭園）と緑のパネルの外装、名護市庁舎の緑陰のテラス（パーゴラ）。前庭は芝生と並木に'],
    [4,'高さを出す','参考：京都市役所本庁舎・名古屋市役所の中央の塔、東京都庁のように上へ行くほど段々に細くなる（セットバック）。基壇・中層・塔の3段構成']];
  const SGS=[[0,'今の看板','板に青い字を印刷（今のまま）'],[1,'切り文字・ブロンズ','車寄せの庇に、1字ずつ浮かせた濃いブロンズの切り文字。夜は文字の裏から壁を照らす（ハロー照明）。新しい庁舎に多い方式'],
    [2,'石の銘板','車道の入口に、低い御影石の台座に「市役所」を彫り込み、足元から照らす。庁舎前の石の銘板・記念碑の作り'],
    [3,'門標（縦の名板）','入口脇の壁に、縦長のブロンズ鋳物の名板（縦書き）。官公庁の門柱に掛かる「門標」の形'],
    [4,'石碑＋切り文字','車道脇に縦書きを彫った御影石の石碑（足元から照明）と、庇の切り文字。参考画像の白い柱を石に置き換えた形']];
  const CONDS=[['hiru','昼',{time:'昼'}],['yoru','夜',{time:'夜'}],['fuyu','冬',{season:'冬',time:'昼',snow:1}]];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__HV=clampI(Q.get('hv'),0,HVS.length-1,1);window.__SG=clampI(Q.get('sg'),0,SGS.length-1,4);
  window.__COND=CONDS.some(c=>c[0]===Q.get('c'))?Q.get('c'):'hiru';
  const condOf=k=>CONDS.find(c=>c[0]===k)||CONDS[0];
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),[,lab,c]=condOf(window.__COND),fx=new Set(T.fx);
    if(c.season)T.season=c.season;T.time=c.time;fx.delete('snow');if(c.snow)fx.add('snow');if(c.time!=='昼')fx.delete('rainbow');if(c.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    T.fx=fx;T.tWhy=`比較用の「${lab}」`;if(c.season)T.sWhy=T.tWhy;
    /* this page is for the city hall: whatever name is typed, its town gets the hall */if(T.A.lm?.k!=='hall'){T.A={...T.A,lm:LM.find(l=>l.k==='hall')};if(T.lm2?.k==='hall')T.lm2=null}return T};
  /* a floating picker in the top-right corner of the view (the town's name board is top-left, the zoom / turn buttons bottom-right); below 760px wide it sits under the view instead */
  const css=document.createElement('style');css.textContent=`
  .hvp{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:6;width:min(340px,42%);max-height:calc(100% - 96px);overflow:auto;background:rgba(251,247,240,.95);border:1px solid #e3d8c6;border-radius:16px;padding:10px 12px;
    font:13px/1.4 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b332b;box-shadow:0 6px 18px rgba(59,51,43,.14)}
  .hvp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .hvp summary::-webkit-details-marker{display:none}.hvp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#8a7d6e}.hvp:not([open]) summary::after{content:'ひらく'}
  .hvp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .hvp .gl{width:100%;font-size:11px;font-weight:700;color:#8a7d6e;letter-spacing:.04em}
  .hvp button{font:inherit;border:1px solid #ddd2c1;background:#fff;color:#3b332b;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .hvp button[aria-pressed=true]{background:#3b332b;border-color:#3b332b;color:#fff}
  .hvp button:focus-visible{outline:3px solid #d9a066;outline-offset:2px}
  .hvp button.pri{background:#b8572f;border-color:#b8572f;color:#fff;font-weight:700;border-radius:10px;padding:5px 14px}
  .hvp .ref{margin:6px 0 0;font-size:12px;color:#5f554a;background:#f3ece1;border-radius:10px;padding:6px 8px}
  .hvp .st{font-size:12px;color:#8a7d6e}
  @media (max-width:760px){.hvp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='hvp';bx.className='hvp';bx.open=true;bx.setAttribute('aria-label','市役所のデザイン比較（試作）');
  bx.innerHTML=`<summary>市役所のデザイン（試作）</summary>
    <div class="gr" role="group" aria-label="建物の案"><span class="gl">建物の案</span>${HVS.map(([v,t])=>`<button type="button" data-hv="${v}">${v?v+' ':''}${t}</button>`).join('')}</div>
    <p class="ref" id="hvref"></p>
    <div class="gr" role="group" aria-label="文字・看板"><span class="gl">文字・看板（案1〜4に共通）</span>${SGS.map(([v,t])=>`<button type="button" data-sg="${v}">${t}</button>`).join('')}</div>
    <p class="ref" id="sgref"></p>
    <div class="gr" role="group" aria-label="時間・季節"><span class="gl">時間・季節</span>${CONDS.map(([k,t])=>`<button type="button" data-c="${k}">${t}</button>`).join('')}</div>
    <div class="gr"><button type="button" class="pri" id="hfocus">市役所へ寄る</button><span class="st" id="hst" aria-live="polite"></span></div>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{bx.querySelectorAll('[data-hv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.hv===window.__HV));bx.querySelectorAll('[data-sg]').forEach(b=>{b.setAttribute('aria-pressed',+b.dataset.sg===window.__SG);b.disabled=window.__HV===0});
    bx.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===window.__COND));
    $('hvref').textContent=HVS[window.__HV][2];$('sgref').textContent=window.__HV===0?'現在の市役所は今の看板のままです（案1〜4で切り替え）':SGS[window.__SG][2];
    Q.set('hv',window.__HV);Q.set('sg',window.__SG);Q.set('c',window.__COND);history.replaceState(null,'','?'+Q)};sync();
  const note=t=>{$('hst').textContent=t};
  const rebuild=()=>{if(!town||!R3.ready)return false;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);R3.setPose(pose);const ok=!!window.__hallAt;note(ok?'':'この町には市役所がありません');return ok};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-hv],[data-sg],[data-c]');if(!b)return;if(b.dataset.hv!==undefined)window.__HV=+b.dataset.hv;else if(b.dataset.sg!==undefined)window.__SG=+b.dataset.sg;else window.__COND=b.dataset.c;sync();rebuild()});
  $('hfocus').addEventListener('click',()=>{if(!R3.focusHall||!R3.focusHall())note('この町には市役所がありません')});
  /* start straight away with a town that has the city hall (都, May); the lettering fonts are loaded first so the first build draws them */
  const nm=Q.get('n')||'都',mo=clampI(Q.get('m'),1,12,5);
  const fl=Promise.race([Promise.all(['600 64px "Noto Serif JP"','600 64px "Noto Sans JP"'].map(f=>document.fonts.load(f,'市役所'))),new Promise(r=>setTimeout(r,2500))]).catch(()=>{});
  fl.then(()=>{$('n1').value=nm;$('b1').value=`2000-${String(mo).padStart(2,'0')}-01`;syncMD();setMode('one');update();go();
    setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300)});}

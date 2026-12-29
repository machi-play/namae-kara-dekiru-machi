/* [starsky] test panel (this page only).
   ?v=0..4 the starry-sky design (0 = 現在, the app's sky unchanged), ?n=name (default 星), ?m=month (default 8), ?c=stars|plain.
   The name and month still decide the town; 'stars' makes it a night with 満天の星 (for names like 斗 / 三 that are night without it), 'plain' a night without it. */
{const Q=new URLSearchParams(location.search);
  const SVS=[[0,'現在','参考：今のアプリの満天の星（変更なし）'],/* 1〜4: 天の川は朔（月のない夜）だけ。月のある夜は帯なし、星は少し少なく暗め */
    [1,'写真に近い','参考：ユーザーの天の川の写真2枚。空は紺〜ほぼ黒で地平だけ少し明るい。細かな星が空一面に何万も、明るい星は青白・白・橙。天の川は地平近くの中心部がいちばん明るく金色〜サーモンピンク、上へ行くほど淡く冷たい色。枝分かれする暗い塵の筋で雲や塊に分かれ、縁はほつれる。天の川は朔（新月）の夜だけ'],
    [2,'イラスト風の星','参考：同じ写真の色と天の川を、ローポリの町に合わせて絵本の星空のように。明るい星は四方に光る十字のきらめき（ゆっくり瞬く）、天の川は塊の大きなやわらかい雲'],
    [3,'ときどき流れ星','参考：1の空に、10秒前後に1度、細い流れ星がゆっくり静かに流れる（動きを減らす設定では流れない）'],
    [4,'控えめ','参考：1旧の色づかいのまま、天の川と地平の明るさを弱めて町を主役に。星の数も少し少なめ（スマホ向けの軽さ重視）'],
    [5,'1旧','参考：ひとつ前の「1 写真に近い」（湖の写真をもとにした藍紫〜ラベンダーの空、まだらな天の川）。比較用']];
  const NAMES=[['朔','朔（新月・天の川）'],['朔斗','朔斗（新月＋北斗七星）'],['星','星（月あり）'],['三','三（三日月）'],['斗','斗（北斗七星）'],['彗','彗（彗星）']];
  const CONDS=[['stars','満天の星'],['plain','星なしの夜']];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__SV=clampI(Q.get('v'),0,SVS.length-1,1);
  window.__COND=CONDS.some(c=>c[0]===Q.get('c'))?Q.get('c'):'stars';
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time='夜';fx.delete('rainbow');if(window.__COND==='stars'){fx.add('stars');fx.delete('fireworks')}else fx.delete('stars');T.fx=fx;T.tWhy='比較用の夜';window.__lastT=T;return T};
  /* a floating picker in the top-right corner of the view (the name board is top-left, the zoom / turn buttons bottom-right); below 760px wide it sits under the view instead */
  const css=document.createElement('style');css.textContent=`
  .svp{position:absolute;top:clamp(10px,2vw,20px);right:clamp(10px,2vw,20px);z-index:6;width:min(310px,38%);max-height:calc(100% - 96px);overflow:auto;background:rgba(251,247,240,.95);border:1px solid #e3d8c6;border-radius:16px;padding:10px 12px;
    font:13px/1.4 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3b332b;box-shadow:0 6px 18px rgba(59,51,43,.14)}
  .svp summary{font-weight:700;font-size:14px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px}
  .svp summary::-webkit-details-marker{display:none}.svp summary::after{content:'たたむ';font-size:12px;font-weight:500;color:#8a7d6e}.svp:not([open]) summary::after{content:'ひらく'}
  .svp .gr{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;align-items:center}
  .svp .gl{width:100%;font-size:11px;font-weight:700;color:#8a7d6e;letter-spacing:.04em}
  .svp button{font:inherit;border:1px solid #ddd2c1;background:#fff;color:#3b332b;border-radius:999px;padding:4px 10px;min-height:32px;cursor:pointer}
  .svp button[aria-pressed=true]{background:#3b332b;border-color:#3b332b;color:#fff}
  .svp button:focus-visible{outline:3px solid #d9a066;outline-offset:2px}
  .svp button.pri{background:#b8572f;border-color:#b8572f;color:#fff;font-weight:700;border-radius:10px;padding:5px 14px}
  .svp .ref{margin:6px 0 0;font-size:12px;color:#5f554a;background:#f3ece1;border-radius:10px;padding:6px 8px}
  .svp .st{font-size:12px;color:#8a7d6e}
  @media (max-width:760px){.svp{position:static;width:auto;max-height:none;margin:10px 0 0;box-shadow:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='svp';bx.className='svp';bx.open=true;bx.setAttribute('aria-label','満天の星 比較（試作）');
  bx.innerHTML=`<summary>満天の星（試作）</summary>
    <div class="gr" role="group" aria-label="星空の案"><span class="gl">星空の案</span>${[0,1,5,2,3,4].map(v=>SVS[v]).map(([v,t])=>`<button type="button" data-sv="${v}">${v===5?'':v+' '}${t}</button>`).join('')}</div>
    <p class="ref" id="svref"></p>
    <div class="gr" role="group" aria-label="名前"><span class="gl">名前（月・星座の違い）</span>${NAMES.map(([n,t])=>`<button type="button" data-n="${n}">${t}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="夜の種類"><span class="gl">夜の種類</span>${CONDS.map(([k,t])=>`<button type="button" data-c="${k}">${t}</button>`).join('')}</div>
    <div class="gr"><button type="button" class="pri" id="slow">空を見上げる</button><span class="st" id="sst" aria-live="polite"></span></div>`;
  const narrow=matchMedia('(max-width:760px)');const place=()=>{if(narrow.matches)$('fig').after(bx);else $('fig').appendChild(bx)};place();narrow.addEventListener('change',place);
  const sync=()=>{bx.querySelectorAll('[data-sv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.sv===window.__SV));
    bx.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===window.__COND));
    bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===$('n1').value));
    $('svref').textContent=SVS[window.__SV][2];Q.set('v',window.__SV);Q.set('c',window.__COND);Q.set('n',$('n1').value);history.replaceState(null,'','?'+Q)};
  let low=false;const note=t=>{$('sst').textContent=t};
  const rebuild=(keep=true)=>{if(!town||!R3.ready)return;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);if(keep)R3.setPose(pose)};
  window.__rebuild=rebuild;
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-sv],[data-c],[data-n]');if(!b)return;
    if(b.dataset.sv!==undefined)window.__SV=+b.dataset.sv;else if(b.dataset.c)window.__COND=b.dataset.c;else{$('n1').value=b.dataset.n;update();go();sync();return}
    sync();rebuild()});
  $('slow').addEventListener('click',()=>{low=!low;if(low){R3.lowView();$('slow').textContent='全体にもどす';note('')}else{R3.resetView();rebuild(false);$('slow').textContent='空を見上げる'}});
  const nm=Q.get('n')||'朔',mo=clampI(Q.get('m'),1,12,8);
  $('n1').value=nm;$('b1').value=`2000-${String(mo).padStart(2,'0')}-01`;syncMD();setMode('one');update();go();sync();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

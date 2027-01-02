/* [police] test panel (this page only).
   #v0..#v3 the patrol car (0 = 現在, the app unchanged). 時間 昼/夜 and the camera (全体 / 通り / 近く) are kept in the page.
   The name decides the town; the season (夏) and the time are set over it before the town is drawn.
   The first car on the road is always the patrol car; 通り / 近く pause the traffic and look at it. */
{const Q=new URLSearchParams(location.search);
  const CVS=[[0,'現在','白い車体に黒い帯、青と赤のライト','今のアプリのパトカー（変更なし・アメリカ風）'],
    [1,'白黒パトカー','下が黒・上が白。屋根に低く長い、赤一色の赤色灯','トヨタ・クラウンのパトロールカー（現行の白黒ツートン）'],
    [2,'1＋ドアに「警察」','1の前ドアの黒地に白い「警察」の文字','各県警パトカーの側面表記（県名＋警察）'],
    [3,'1＋丸い回転灯','1の屋根に、丸くて小さな赤い回転灯をひとつ','1970〜80年代の一灯式パトカー（屋根の回転灯）']];
  const TIMES=[['昼','昼'],['夜','夜']],CAMS=[['all','全体'],['street','通り'],['close','近く（前から）'],['back','近く（後ろから）']];
  const hv=()=>{const m=/^#v([0-3])$/.exec(location.hash);return m?+m[1]:null};
  window.__PV=hv()??1;window.__TIME=TIMES.some(t=>t[0]===Q.get('t'))?Q.get('t'):'昼';window.__CAM=CAMS.some(c=>c[0]===Q.get('cam'))?Q.get('cam'):'street';
  window.__pcStop=window.__pcStop||window.__CAM!=='all';
  window.__pcReg&&window.__pcReg(window.__PV);
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.season='夏';T.time=window.__TIME;
    fx.delete('snow');if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    T.fx=fx;T.tWhy=T.sWhy=`比較用の「${T.season}・${T.time}」`;return T};

  const css=document.createElement('style');css.textContent=`
  .pcp{margin:0 0 10px;background:#fbf4ea;border:1px solid #e4cfb2;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Hiragino Sans","Noto Sans JP",sans-serif;color:#2b2622}
  .pcp summary{font-weight:700;font-size:13.5px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px;color:#3a2a1e}
  .pcp summary::-webkit-details-marker{display:none}.pcp summary::after{content:'たたむ';font-size:11.5px;font-weight:500;color:#8a6f55}.pcp:not([open]) summary::after{content:'ひらく'}
  .pcp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;margin-top:6px}
  .pcp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:7px;align-items:center}
  .pcp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .pcp .gl{font-size:11px;font-weight:700;color:#8a5a3a;margin-right:2px}
  .pcp button,.pcp a.vb{font:inherit;border:1px solid #dcc5a5;background:#fffaf3;color:#2b2622;border-radius:999px;padding:3px 10px;min-height:32px;cursor:pointer;text-decoration:none}
  .pcp [aria-pressed=true],.pcp a.vb[aria-current=true]{background:#1f1f22;border-color:#1f1f22;color:#fff}
  .pcp button:focus-visible,.pcp a:focus-visible{outline:3px solid #d0342c;outline-offset:2px}
  .pcp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:5px 8px;min-height:0}
  .pcp .vb b{font-weight:700}.pcp .vb small{display:block;font-size:11px;opacity:.85}.pcp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.7}
  .pcp .vb[aria-current=true] b::before{content:'';display:inline-block;width:.6em;height:.6em;border-radius:2px;background:#e0342c;margin-right:.35em;vertical-align:.05em}
  .pcp .st{font-size:11.5px;color:#8a6f55}
  @media (max-width:760px){.pcp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='pcp';bx.className='pcp';bx.open=true;bx.setAttribute('aria-label','パトカー 比較（試作）');
  bx.innerHTML=`<summary>パトカー 比較（試作）<a href="preview.png" target="_blank" rel="noopener" style="margin-left:auto;margin-right:10px;font-size:11.5px;font-weight:500;color:#9a3a1e">一覧画像 preview.png</a></summary>
    <nav class="vs" aria-label="パトカーの案">${CVS.map(([v,t,d,r])=>`<a class="vb" href="#v${v}" data-pv="${v}"><b>${v} ${t}</b><small>${d}</small><i>参考：${r}</i></a>`).join('')}</nav>
    <div class="row"><div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${TIMES.map(([k,t])=>`<button type="button" data-t="${k}">${t}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CAMS.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="車の動き"><span class="gl">車</span><button type="button" id="pcrun"></button></div><span class="st" id="pcst" aria-live="polite"></span></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-pv]').forEach(b=>b.setAttribute('aria-current',+b.dataset.pv===window.__PV));
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===window.__TIME));
    bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===window.__CAM));
    $('pcrun').textContent=window.__pcStop?'走らせる':'止める';$('pcrun').setAttribute('aria-pressed',!window.__pcStop)};
  const note=t=>{$('pcst').textContent=t};
  /* look at the patrol car: from its front-left (rear-left for 後ろから; at night the headlight glow hides the front), turning until nothing stands between the eye and the car */
  const focusCar=o=>{const R3=window.__R3,car=window.__pcCarObj;if(!R3||!car)return false;const {world,THREE,camera,controls}=R3.dbg();world.updateMatrixWorld(true);
    const p=car.getWorldPosition(new THREE.Vector3()),fw=car.getWorldDirection(new THREE.Vector3()).setY(0).normalize(),sc=world.getWorldScale(new THREE.Vector3()).x;p.y+=(o.h||.06)*sc;
    const d=o.d*sc,el=o.el,a0=Math.atan2(fw.x,fw.z)+(o.az??.75);controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,d*.95);
    const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh){let q=m,own=false;for(;q;q=q.parent)if(q===car)own=true;if(!own)ms.push(m)}});let az=a0;
    for(let k=0;k<12;k++){const a=a0+(k%2?1:-1)*Math.ceil(k/2)*Math.PI/6,c=new THREE.Vector3(p.x+Math.sin(a)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(a)*Math.cos(el)*d),dir=c.clone().sub(p),L=dir.length();
      rc.set(p.clone().addScaledVector(dir.normalize(),.06*sc),dir);rc.far=L;if(!rc.intersectObjects(ms,false).length){az=a;break}}
    R3.setPose({p:new THREE.Vector3(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d),t:p});window.__pcLock=true;return true};
  const cam=()=>{const R3=window.__R3;if(!R3)return;if(window.__CAM==='all'){R3.fitAll();return}
    const C=window.__CAM,ok=C==='close'?focusCar({d:.78,el:.34,az:.75,h:.05}):C==='back'?focusCar({d:.78,el:.36,az:2.35,h:.05}):focusCar({d:3.4,el:.5,az:.6,h:.04});if(!ok)note('この町には道路がありません')};
  window.__cam=cam;
  const rebuild=()=>{if(!town||!R3.ready)return false;window.__pcReg(window.__PV);const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);cam();settle();note(window.__pcCarObj?'':'この町には道路がありません');return true};
  window.__rebuild=rebuild;
  const setV=v=>{if(v===null||v===window.__PV)return;window.__PV=v;sync();rebuild()};
  addEventListener('hashchange',()=>setV(hv()));
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-t],[data-cam],#pcrun');if(!b)return;
    if(b.id==='pcrun'){window.__pcStop=!window.__pcStop;sync();return}
    if(b.dataset.t){window.__TIME=b.dataset.t;sync();rebuild();return}
    window.__CAM=b.dataset.cam;if(window.__CAM!=='all')window.__pcStop=true;sync();cam()});
  sync();
  const nm=Q.get('n')||'花田';
  $('n1').value=nm;$('b1').value=`2000-07-01`;syncMD();setMode('one');update();go();
  /* once the town has risen (the car stops moving with it), look at the patrol car; rebuilds rise again, so every build waits the same way */
  const settle=()=>{window.__pcSettled=false;let n=0,last=null,still=0;const w=setInterval(()=>{if(++n>600){clearInterval(w);return}const c=window.__pcCarObj;if(!(window.__R3&&$('mk').hidden&&c&&!R3.busy))return;
    const y=c.getWorldPosition(new (window.__R3.dbg().THREE.Vector3)()).y;still=last!==null&&Math.abs(y-last)<1e-5?still+1:0;last=y;if(still>=5){clearInterval(w);cam();window.__pcSettled=true}},100)};
  window.__pcSettle=settle;settle();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

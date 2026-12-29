/* [fieldweight] test panel (this page only).
   #v0..#v3 picks the field design (0 = 現在, the app unchanged); an optional -natsu / -aki / -max / -avg picks the town (e.g. #v2-aki).
   A live readout in the corner shows FPS, ms a frame, draw calls and triangles; the summary at the top holds the numbers measured in a test browser. */
{const FWDATA=/*FWDATA*/null;
  const CARDS=[
    {v:0,t:'現在',d:'今のアプリのまま（変更なし）。1マスに480本、近くで77%・遠くで33%を表示',D:1,N:.77,F:.33,H:1,S:0},
    {v:1,t:'密度 75%',d:'花を1マス360本に。表示する割合を少し上げ（89%→38%）、花を1.07倍に',D:.75,N:.889,F:.381,H:1.075,S:0},
    {v:2,t:'密度 50%',d:'花を1マス240本に。表示する割合を上げ（97%→47%）、花を1.19倍に',D:.5,N:.97,F:.467,H:1.19,S:0},
    {v:3,t:'かしこく軽く',d:'花の数も見た目も現在と同じ。カメラから遠くて表示されない花は、はじめから描かない',D:1,N:.77,F:.33,H:1,S:1}];
  const TOWNS=window.__FWTOWNS||[
    {k:'natsu',n1:'陽葵',b1:'2000-08-01',t:'夏の花畑',s:'ひまわり'},
    {k:'aki',n1:'美咲',b1:'2000-11-01',t:'秋の花畑',s:'11月生まれ'},
    {k:'max',n1:'大翔',b1:'2000-05-01',n2:'宏道',b2:'2000-07-01',t:'いちばん重い町',s:'大きな町・車・目印8つ'},
    {k:'avg',n1:'陽翔',b1:'2000-05-01',t:'ふつうの町',s:'アプリの例の名前'}];
  window.__fwU={n:{value:.77},f:{value:.33}};
  let cur={v:0,k:'natsu'};
  const parse=()=>{const m=/^#v([0-3])(?:-([a-z]+))?$/.exec(location.hash||'');return {v:m?+m[1]:0,k:m&&TOWNS.some(t=>t.k===m[2])?m[2]:'natsu'}};
  const setVar=v=>{const c=CARDS[v];window.__FWD=c.D;window.__FWH=c.H;window.__fwU.n.value=c.N;window.__fwU.f.value=c.F;window.__fwSmartOn=!!c.S};

  /* ---- smart: sort the dense blossoms by their hash; each frame draw only those that can show at the field's nearest point ---- */
  let REG=[];window.__fwRegs=()=>REG;
  window.__fwSort=e=>{if(!window.__fwSmartOn)return;const n=e.list.length,ix=[...Array(n).keys()].sort((a,b)=>e.fa[2*a+1]-e.fa[2*b+1]);
    const L=ix.map(i=>e.list[i]),S=ix.map(i=>e.stemL[i]),fa=[],sa=[];ix.forEach(i=>{fa.push(e.fa[2*i],e.fa[2*i+1]);sa.push(e.sa[2*i],e.sa[2*i+1])});e.list=L;e.stemL=S;e.fa=fa;e.sa=sa};
  window.__fwReg=(e,ims)=>{const THREE=window.__R3?.dbg().THREE;if(!THREE)return;const b=new THREE.Box3(),v=new THREE.Vector3();e.list.forEach(m=>b.expandByPoint(v.setFromMatrixPosition(m)));
    b.min.y-=.15;b.max.y+=.05;REG.push({ims,box:b,H:window.__fwSmartOn?Float32Array.from(e.fa.filter((x,i)=>i&1)):null,n:e.list.length,drawn:e.list.length})};
  const ss=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
  let wb=null;
  const smart=cam=>{if(!REG.length)return;const THREE=window.__R3.dbg().THREE;wb=wb||new THREE.Box3();
    REG.forEach(r=>{if(!r.H){r.drawn=r.n;return}wb.copy(r.box).applyMatrix4(r.ims[0].matrixWorld);const d=wb.distanceToPoint(cam.position),sh=window.__fwU.n.value+(window.__fwU.f.value-window.__fwU.n.value)*ss(8.2,14,d)+.021;
      let lo=0,hi=r.H.length;while(lo<hi){const m=(lo+hi)>>1;if(r.H[m]<sh)lo=m+1;else hi=m}r.drawn=lo;r.ims.forEach(im=>{im.count=lo})})};

  /* ---- per-frame counters (draw calls and triangles summed over the whole frame, shadow pass included) ---- */
  let t0=0,last={calls:0,tris:0},M=null,MC=null,lastRaf=0;const ft=[];
  window.__fwPre=(cam,rd)=>{rd.info.autoReset=false;rd.info.reset();smart(cam);t0=performance.now()};
  window.__fwPost=rd=>{last={calls:rd.info.render.calls,tris:rd.info.render.triangles};
    if(MC)MC.push([last.calls,last.tris]);if(M){const gl=rd.getContext(),px=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);M.push(performance.now()-t0)}
    const now=performance.now();if(lastRaf)ft.push(now-lastRaf);lastRaf=now;if(ft.length>60)ft.shift()};
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  window.__fwMeasure=async(secs=3)=>{await sleep(1200);M=[];MC=[];await sleep(secs*1000);const a=M.slice(1),mc=MC;M=null;MC=null;const md=k=>{const v=mc.map(x=>x[k]).sort((x,y)=>x-y);return v[v.length>>1]};a.sort((x,y)=>x-y);const rd=window.__R3.dbg().renderer;
    return {n:a.length,mean:a.reduce((s,x)=>s+x,0)/a.length,median:a[a.length>>1],calls:md(0),tris:md(1),callsMax:Math.max(...mc.map(x=>x[0])),geo:rd.info.memory.geometries,tex:rd.info.memory.textures,build:window.__fwBuildMs,
      inst:REG.reduce((s,r)=>s+r.n,0),drawn:REG.reduce((s,r)=>s+r.drawn,0)}};
  window.__fwLast=()=>last;
  /* a steady bench for the summary: n plain renders in a row, each waited out on the GPU (no animation, no other work between) */
  window.__fwBench=async(n=8,rounds=3)=>{const {renderer:rd,scene,camera}=window.__R3.dbg(),gl=rd.getContext(),px=new Uint8Array(4),out=[];await sleep(800);
    const one=()=>{window.__fwPre(camera,rd);const t=performance.now();rd.render(scene,camera);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const dt=performance.now()-t;window.__fwPost(rd);return dt};
    one();one();for(let r=0;r<rounds;r++){for(let i=0;i<n;i++)out.push(one());await sleep(300)}out.sort((a,b)=>a-b);
    return {n:out.length,median:out[out.length>>1],mean:out.reduce((s,x)=>s+x,0)/out.length,p25:out[out.length>>2],calls:last.calls,tris:last.tris,geo:rd.info.memory.geometries,tex:rd.info.memory.textures,build:window.__fwBuildMs,
      inst:REG.reduce((s,r)=>s+r.n,0),drawn:REG.reduce((s,r)=>s+r.drawn,0)}};


  /* ---- town and camera ---- */
  const townOf=k=>TOWNS.find(t=>t.k===k)||TOWNS[0];
  const setForm=t=>{if(t.n2)madeTwo=true;setMode(t.n2?'two':'one');$('n1').value=t.n1;$('b1').value=t.b1;if(t.n2){$('n2').value=t.n2;$('b2').value=t.b2}syncMD();update()};
  const rebuild=()=>{const R=window.__R3;if(!R||!R.ready||!town)return false;const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R.build(town);R.fitAll();return true};
  window.__fwTown=(n1,b1,n2,b2)=>{setForm({n1,b1,n2,b2});rebuild();const A=town.lay.all;return {name:town.name,season:town.season,time:town.time,fx:[...town.fx],flk:town.flk,N:town.lay.N,fld:A.filter(c=>c.fld).length,lm:A.filter(c=>c.o&&c.o.k==='lm').length,b:A.filter(c=>c.o&&c.o.k==='b').length}};
  window.__fwCam=w=>{const R=window.__R3;if(w!=='near'){R.fitAll();return true}const A=town.lay.all.filter(c=>c.fld);if(!A.length){R.fitAll();return false}const N=town.lay.N;
    let x=0,y=0,z=0;A.forEach(c=>{x+=c.i-N/2+.5;z+=c.j-N/2+.5;y+=c.e*.3});return R.focusAt(x/A.length,y/A.length+.05,z/A.length,{d:4.6,el:.55})};
  window.__fwInfo=()=>({v:cur.v,k:cur.k,name:town&&town.name,season:town&&town.season});

  /* ---- UI ---- */
  const css=document.createElement('style');css.textContent=`
  .fwp,.fws,.fwg{margin:0 0 12px;background:#fbf4e6;border:1px solid #e6cfa8;border-radius:14px;padding:10px 14px 12px;font:13px/1.45 "Hiragino Sans","Noto Sans JP","IPAGothic",sans-serif;color:#3b2c1e}
  .fws h2,.fwg h2{margin:0 0 4px;font-size:18px;line-height:1.2;color:#5a3418}.fws p,.fwg p{margin:4px 0 8px;font-size:12.5px;color:#6b5236}
  .fwp .gl{font-size:11.5px;font-weight:700;color:#8a5a2b;margin-right:4px}
  .fwp .row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:6px}
  .fwp button{font:inherit;border:1px solid #dcc29a;background:#fffaf1;color:#3b2c1e;border-radius:10px;padding:5px 10px;min-height:40px;cursor:pointer;text-align:left}
  .fwp button small{display:block;font-size:11px;opacity:.8}
  .fwp button[aria-pressed=true]{background:#a4471f;border-color:#a4471f;color:#fff}
  .fwp button:focus-visible{outline:3px solid #e0a040;outline-offset:2px}
  .fwp .cd{font-size:12px;color:#6b5236;margin-top:6px}
  .fwt{width:100%;border-collapse:collapse;font-size:12px;font-variant-numeric:tabular-nums}
  .fwt th,.fwt td{padding:4px 6px;border-bottom:1px solid #ead8b8;text-align:right;white-space:nowrap}.fwt th{color:#7a4a22;font-weight:700;background:#f5e6cb}
  .fwt td:first-child,.fwt th:first-child,.fwt td:nth-child(2),.fwt th:nth-child(2){text-align:left}
  .fwt tr.base td{background:#fff6e3}.fwt b{color:#a4471f}
  .fwsc{overflow-x:auto}
  .fwb{display:grid;grid-template-columns:minmax(0,11em) minmax(0,1fr) 4.5em;gap:3px 8px;align-items:center;font-size:12px;margin:6px 0 10px}
  .fwb .bar{height:14px;border-radius:3px;background:#c9672e}.fwb .bar.ref{background:#9a8a70}.fwb .bar.c1{background:#d88a3a}.fwb .bar.c2{background:#e2b04a}.fwb .bar.c3{background:#6f8a3a}
  .fwb .tr{background:#f1e2c6;border-radius:3px}.fwb span:last-child{text-align:right;font-variant-numeric:tabular-nums}
  .fwg .gr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin:4px 0 12px}
  .fwg figure{margin:0}.fwg img{width:100%;display:block;border-radius:8px;border:1px solid #e6cfa8}.fwg figcaption{font-size:11.5px;color:#6b5236;margin-top:2px}
  .fwg h3{margin:10px 0 2px;font-size:14px;color:#5a3418}
  #fwlive{position:fixed;right:10px;bottom:10px;z-index:50;background:rgba(43,30,18,.86);color:#fff4e0;font:12px/1.4 ui-monospace,Menlo,monospace;padding:7px 10px;border-radius:10px;min-width:150px;pointer-events:none}
  #fwlive b{color:#ffc46b;font-weight:700}
  @media (max-width:700px){.fwg .gr{grid-template-columns:repeat(2,minmax(0,1fr))}.fwb{grid-template-columns:minmax(0,8em) minmax(0,1fr) 4em}}`;
  document.head.appendChild(css);
  const f1=x=>x==null?'–':x>=100||Number.isInteger(x)?Math.round(x).toLocaleString('ja-JP'):x.toFixed(1),fx=x=>x==null?'–':'×'+x.toFixed(2);

  /* static summary (numbers measured in the test browser; see the note) */
  const sum=document.createElement('section');sum.className='fws';sum.id='fwsum';
  if(FWDATA){const R=FWDATA.rows,base=R.find(r=>r.k==='avg'&&r.v===0),rel=(r,f)=>f==='mean'&&r.ratio!=null?r.ratio:r[f]/base[f];
    const nameOf=k=>{const t=townOf(k);return `${t.t}（${t.n1}${t.n2?'と'+t.n2:''}）`};
    const rows=R.map(r=>`<tr class="${r.v===0?'base':''}"><td>${nameOf(r.k)}</td><td>${r.k==='natsu'||r.k==='aki'?CARDS[r.v].v+' '+CARDS[r.v].t:'（花畑なし）'}</td><td>${f1(r.calls)}</td><td>${f1(r.tris)}</td><td>${r.inst?f1(r.drawn)+' / '+f1(r.inst):'–'}</td><td>${f1(r.geo)}</td><td>${f1(r.tex)}</td><td>${f1(r.build)}</td><td>${r.mean.toFixed(1)}</td><td><b>${fx(rel(r,'mean'))}</b></td><td>${r.near?r.near.mean.toFixed(1):'–'}</td><td>${r.near?fx(r.near.ratio??r.near.mean/base.mean):'–'}</td></tr>`).join('');
    const bars=(f,lab)=>{const rs=R,mx=Math.max(...rs.map(r=>rel(r,f)));return `<div class="fwb">${rs.map(r=>`<span>${townOf(r.k).t}${r.k==='natsu'||r.k==='aki'?'・'+CARDS[r.v].t:''}</span><span class="tr"><span class="bar ${r.k==='max'||r.k==='avg'?'ref':'c'+r.v}" style="display:block;width:${(rel(r,f)/mx*100).toFixed(1)}%"></span></span><span>${fx(rel(r,f))}</span>`).join('')}</div>`};
    sum.innerHTML=`<h2>花畑の重さ比較</h2><p>${FWDATA.lead}</p>
      <h3 style="font-size:13.5px;margin:8px 0 0;color:#5a3418">1フレームの時間（ふつうの町＝1、全体表示）</h3>${bars('mean')}
      <h3 style="font-size:13.5px;margin:8px 0 0;color:#5a3418">三角形の数（ふつうの町＝1）</h3>${bars('tris')}
      <div class="fwsc"><table class="fwt"><thead><tr><th>町</th><th>案</th><th>描画呼び出し</th><th>三角形</th><th>描いた花 / 全体</th><th>ジオメトリ</th><th>テクスチャ</th><th>構築 ms</th><th>フレーム ms</th><th>倍率</th><th>アップ ms</th><th>アップ倍率</th></tr></thead><tbody>${rows}</tbody></table></div>
      <p>${FWDATA.note}</p>`}
  else sum.innerHTML='<h2>花畑の重さ比較</h2><p>（計測データなし）</p>';

  const bx=document.createElement('div');bx.className='fwp';bx.id='fwp';
  bx.innerHTML=`<div class="row" role="group" aria-label="花畑の案"><span class="gl">案</span>${CARDS.map(c=>`<button type="button" data-v="${c.v}"><b>${c.v} ${c.t}</b></button>`).join('')}</div>
    <div class="cd" id="fwcd"></div>
    <div class="row" role="group" aria-label="町"><span class="gl">町</span>${TOWNS.map(t=>`<button type="button" data-k="${t.k}">${t.t}<small>${t.n1}${t.n2?'と'+t.n2:''}・${t.s}</small></button>`).join('')}</div>
    <div class="row" role="group" aria-label="カメラ"><span class="gl">カメラ</span><button type="button" data-c="all">全体</button><button type="button" data-c="near">花畑アップ</button></div>`;
  const gal=document.createElement('section');gal.className='fwg';gal.id='fwgal';
  if(FWDATA&&FWDATA.shots){gal.innerHTML=`<h2>見た目の比較</h2><p>${FWDATA.shotNote}</p>`+CARDS.map(c=>`<h3>${c.v} ${c.t}</h3><div class="gr">${['natsu','aki'].map(k=>['all','near'].map(w=>{const f=`shots/${k}_v${c.v}_${w}.jpg`;return `<figure><a href="${f}" target="_blank" rel="noopener"><img loading="lazy" src="${f}" alt="${townOf(k).t}・${c.t}・${w==='all'?'全体':'花畑アップ'}"></a><figcaption>${townOf(k).t}・${w==='all'?'全体':'花畑アップ'}</figcaption></figure>`}).join('')).join('')}</div>`).join('')}
  $('fig').before(sum);$('fig').before(bx);$('fig').after(gal);
  const live=document.createElement('div');live.id='fwlive';live.setAttribute('aria-live','off');document.body.appendChild(live);
  setInterval(()=>{if(!ft.length)return;const a=ft.reduce((s,x)=>s+x,0)/ft.length;live.innerHTML=`<b>案${cur.v}</b> ${townOf(cur.k).t}<br>FPS ${(1000/a).toFixed(0)}　${a.toFixed(1)} ms/フレーム<br>描画呼び出し ${last.calls}<br>三角形 ${last.tris.toLocaleString('ja-JP')}`},500);
  let camW='all';
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===cur.v));bx.querySelectorAll('[data-k]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===cur.k));
    bx.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===camW));$('fwcd').textContent=CARDS[cur.v].d};
  const show=()=>{const p=parse(),townChanged=p.k!==cur.k;cur=p;setVar(cur.v);sync();if(!window.__R3||!window.__R3.ready||!town)return;setForm(townOf(cur.k));rebuild();if(camW==='near')window.__fwCam('near')};
  window.__fwShow=show;
  addEventListener('hashchange',show);
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-v],[data-k],[data-c]');if(!b)return;
    if(b.dataset.c){camW=b.dataset.c;sync();window.__fwCam(camW);return}
    const v=b.dataset.v!==undefined?+b.dataset.v:cur.v,k=b.dataset.k||cur.k;const h=`#v${v}${k==='natsu'?'':'-'+k}`;if(location.hash===h)show();else location.hash=h});
  /* start: wait for the 3D to be ready, time every build (only the time spent in the builder, not the pauses between its slices), then make the town */
  cur=parse();setVar(cur.v);sync();
  const start=()=>{if(!R3.ready){setTimeout(start,50);return}
    const bg=R3.buildGen;R3.buildGen=function*(T){REG=[];let ms=0;const g=bg(T);for(;;){const t=performance.now(),r=g.next();ms+=performance.now()-t;if(r.done){window.__fwBuildMs=ms;return r.value}yield r.value}};
    setForm(townOf(cur.k));go();setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300)};
  start();}

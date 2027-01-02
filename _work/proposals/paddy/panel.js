/* [paddy] test panel (this page only).
   ?v=0..5 the paddy design (0 = 現在, the app unchanged), ?s=春|夏|秋|冬, ?t=昼|夜, ?cam=all|near|low, ?n=name (default 花田).
   The name still decides the town; the season and time are set over it before the town is drawn. */
{const Q=new URLSearchParams(location.search);
  window.__REC=Q.get('rec')==='1';
  const CVS=[[0,'現在','うすい水色の板に小さな苗','今のアプリの田んぼ（変更なし）'],
    [1,'あぜ道でくっきり','草の畦で区切り、まっすぐな株の列','越後平野・庄内平野の区画整理された水田'],
    [2,'四季の田んぼ','鏡の水田→青田→黄金の穂とはさがけ→雪と切り株','田植え・青田・稲刈り・はさがけ（新潟・岩室のはさ木）の稲作暦'],
    [3,'棚田','斜面は曲がった畦の段々、平地は1と同じ','白米千枚田（輪島）・星野村の棚田（八女）・大山千枚田（鴨川）'],
    [4,'低ポリのやさしい田んぼ','太い畦とやわらかな一色の田、うすい列','おもちゃの箱庭風。日本の田の配色だけ借りた簡略形'],
    [5,'四季＋小物','2に案山子・用水路・小さな農機小屋','田の案山子、コンクリートの用水路、田んぼの脇の農機小屋']];
  const TOWNS=[['花田','川と花畑のそば'],['山田','山の斜面に棚田'],['池田','池のそば']],SEAS=['春','夏','秋','冬'],TIMES=[['昼','昼'],['夜','夜']],CAMS=[['all','全体'],['near','近く'],['low','低い目線']];
  const clampI=(v,a,b,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d};
  window.__PV=clampI(Q.get('v'),0,CVS.length-1,2);
  window.__SEA=SEAS.includes(Q.get('s'))?Q.get('s'):'春';
  window.__TIME=TIMES.some(t=>t[0]===Q.get('t'))?Q.get('t'):'昼';
  window.__CAM=CAMS.some(c=>c[0]===Q.get('cam'))?Q.get('cam'):'all';
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.season=window.__SEA;T.time=window.__TIME;
    fx.delete('snow');if(T.season==='冬')fx.add('snow');if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    fx.add('fields');T.fx=fx;T.tWhy=T.sWhy=`比較用の「${T.season}・${T.time}」`;return T};

  /* ---- after the merged meshes: instanced rice clumps (one InstancedMesh per kind) and the mirror water of 2 / 5 ---- */
  let skyTex={};const skyMap=(THREE,night)=>{const k=night?'n':'d';if(skyTex[k])return skyTex[k];
    /* a small equirect sky: zenith colour at the top, pale haze at the horizon, the ground below it dark (only the upper half is ever reflected by a level pond) */
    const cv=document.createElement('canvas');cv.width=8;cv.height=64;const g=cv.getContext('2d'),gr=g.createLinearGradient(0,0,0,64);
    if(night){gr.addColorStop(0,'#0c1830');gr.addColorStop(.42,'#2a3f66');gr.addColorStop(.5,'#4a5a7c');gr.addColorStop(.52,'#11161f');gr.addColorStop(1,'#0b0d12')}
    else{gr.addColorStop(0,'#3f8fe6');gr.addColorStop(.2,'#6fb0ee');gr.addColorStop(.27,'#f4f7fb');gr.addColorStop(.31,'#8cc2f0');gr.addColorStop(.49,'#e8f2f6');gr.addColorStop(.52,'#6f7d58');gr.addColorStop(1,'#3e4a32')}
    g.fillStyle=gr;g.fillRect(0,0,8,64);const t=new THREE.CanvasTexture(cv);t.mapping=THREE.EquirectangularReflectionMapping;t.colorSpace=THREE.SRGBColorSpace;return skyTex[k]=t};
  window.__pdFlush=(world,THREE,E)=>{
    const I=window.__pdI;if(I)I.forEach((e,k)=>{if(!e.list.length)return;
      const m=new THREE.MeshStandardMaterial({color:'#ffffff',flatShading:true,roughness:.9,metalness:0,vertexColors:!!e.g.attributes.color});
      const im=new THREE.InstancedMesh(e.g,m,e.list.length);e.list.forEach((M,i)=>{im.setMatrixAt(i,M);im.setColorAt(i,e.cl[i])});
      im.castShadow=!!e.cast;im.receiveShadow=true;im.computeBoundingSphere();im.userData.pd='rice:'+k;world.add(im)});
    (window.__pdM||[]).forEach(e=>{/* e = {g:[geometries], kind:'mirror', col} */
      if(!e.g.length)return;const g=e.g.length>1?E.BGU.mergeGeometries(e.g,false):e.g[0];
      /* the sky's own colour is the base (a level paddy shows the sky overhead), with a glossy sun glint; the env map adds the horizon haze at low angles */
      const m=new THREE.MeshStandardMaterial({color:E.night?'#2c3f63':'#6c9fd0',roughness:E.night?.2:.14,metalness:.1,envMap:skyMap(THREE,E.night),envMapIntensity:E.night?.25:.28,flatShading:false});
      const me=new THREE.Mesh(g,m);me.receiveShadow=true;me.userData.pd='mirror';world.add(me)})};

  const css=document.createElement('style');css.textContent=`
  .pdp{margin:0 0 10px;background:#fdf3e3;border:1px solid #ebcfa6;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Hiragino Sans","Noto Sans JP",sans-serif;color:#3d2f22}
  .pdp summary{font-weight:700;font-size:13.5px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px;color:#5a3a1c}
  .pdp summary::-webkit-details-marker{display:none}.pdp summary::after{content:'たたむ';font-size:11.5px;font-weight:500;color:#9a7a55}.pdp:not([open]) summary::after{content:'ひらく'}
  .pdp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;margin-top:6px}
  .pdp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:7px;align-items:center}
  .pdp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .pdp .gl{font-size:11px;font-weight:700;color:#9a6a3a;letter-spacing:.04em;margin-right:2px}
  .pdp button{font:inherit;border:1px solid #e2c9a3;background:#fffaf2;color:#3d2f22;border-radius:999px;padding:3px 10px;min-height:30px;cursor:pointer}
  .pdp button[aria-pressed=true]{background:#b4562a;border-color:#b4562a;color:#fff}
  .pdp button:focus-visible{outline:3px solid #e2a04a;outline-offset:2px}
  .pdp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:4px 8px;min-height:0}
  .pdp .vb b{font-weight:700}.pdp .vb small{display:block;font-size:11px;opacity:.85}.pdp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.7}
  .pdp .ref{margin:6px 0 0;font-size:11.5px;color:#6a4a2a;background:#f6e3c4;border-radius:9px;padding:5px 8px}
  .pdp .st{font-size:11.5px;color:#9a7a55}
  @media (max-width:760px){.pdp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='pdp';bx.className='pdp';bx.open=true;bx.setAttribute('aria-label','田んぼ 比較（試作）');
  bx.innerHTML=`<summary>田んぼ 比較（試作）<a href="preview.png" target="_blank" rel="noopener" style="margin-left:auto;margin-right:10px;font-size:11.5px;font-weight:500;color:#9a4a1e">一覧画像 preview.png</a></summary>
    <div class="vs" role="group" aria-label="田んぼの案">${CVS.map(([v,t,d,r])=>`<button type="button" class="vb" data-pv="${v}"><b>${v} ${t}</b><small>${d}</small><i>参考：${r}</i></button>`).join('')}</div>
        <div class="row"><div class="gr" role="group" aria-label="季節"><span class="gl">季節</span>${SEAS.map(s=>`<button type="button" data-s="${s}">${s}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${TIMES.map(([k,t])=>`<button type="button" data-t="${k}">${t}</button>`).join('')}</div>
    <div class="gr" role="group" aria-label="町"><span class="gl">町（名前で町が決まります）</span>${TOWNS.map(([k,t])=>`<button type="button" data-n="${k}">${k}<small style="opacity:.75">・${t}</small></button>`).join('')}</div>
    <div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CAMS.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div><span class="st" id="pdst" aria-live="polite"></span></div>`;
  /* the panel sits just above the view, never over it */$('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-pv]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.pv===window.__PV));
    bx.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===window.__SEA));
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===window.__TIME));
    bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===window.__CAM));bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===(Q.get('n')||'花田')));
    Q.set('v',window.__PV);Q.set('s',window.__SEA);Q.set('t',window.__TIME);Q.set('cam',window.__CAM);try{history.replaceState(null,'','?'+Q)}catch(e){}};sync();
  const note=t=>{$('pdst').textContent=t};
  /* 近く: a raised view over the biggest group of paddies (in 3 the terraced ones first); 低い目線: almost at the levees */
  const pref=c=>(window.__PV===3&&window.__pdTer&&window.__pdTer.has(c[3]+','+c[4]))?3:0;
  const cam=()=>{const R3=window.__R3;if(!R3)return;if(window.__CAM==='all'){R3.fitAll();return}
    const ok=window.__CAM==='near'?R3.focusPd({d:4.6,el:.58,pref}):R3.focusPd({d:2.4,el:.2,h:.06,pref});if(!ok)note('この町には田んぼがありません')};
  window.__cam=cam;
  const rebuild=()=>{if(!town||!R3.ready)return false;const pose=R3.pose(),v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);R3.setPose(pose);const ok=!!(window.__pdCells&&window.__pdCells.length);note(ok?'':'この町には田んぼがありません');return ok};
  window.__rebuild=rebuild;
  /* screen points (css px inside #fig) of cell centres by kind, for the colour-distance check */
  window.__cellPts=()=>{const {world,camera,THREE}=window.__R3.dbg(),cv=document.querySelector('#fig canvas'),r=cv.getBoundingClientRect(),f=document.getElementById('fig').getBoundingClientRect(),N=town.lay.N,out={};world.updateMatrixWorld(true);
    town.lay.all.forEach(c=>{const k=c.t==='field'?'paddy':c.pond?'pond':c.fld?'flowerfield':c.t==='river'?'river':c.t==='sea'?'sea':null;if(!k)return;const y=c.t==='river'||c.t==='sea'?.2:c.e*.3;const v=world.localToWorld(new THREE.Vector3(c.i-N/2+.5,y,c.j-N/2+.5)).project(camera);
      (out[k]=out[k]||[]).push([r.left-f.left+(v.x+1)/2*r.width,r.top-f.top+(1-v.y)/2*r.height])});return out};
  window.__townInfo=()=>{const A=town.lay.all;return {ter:town.ter,N:town.lay.N,fields:A.filter(c=>c.t==='field').length,pond:A.filter(c=>c.pond).length,river:A.filter(c=>c.t==='river').length,sea:A.filter(c=>c.t==='sea').length,flw:A.filter(c=>c.flw).length,fld:A.filter(c=>c.fld).length,slopeF:A.filter(c=>c.t==='field'&&[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>{const n=town.lay.C[c.i+a]?.[c.j+b];return n&&n.e>c.e})).length}};
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-pv],[data-s],[data-t],[data-cam],[data-n]');if(!b)return;if(b.dataset.n){/* another town: same page, no reload (the name decides the town) */Q.set('n',b.dataset.n);$('n1').value=b.dataset.n;sync();rebuild();window.__CAM='all';sync();window.__R3.fitAll();return}
    if(b.dataset.pv!==undefined)window.__PV=+b.dataset.pv;else if(b.dataset.s)window.__SEA=b.dataset.s;else if(b.dataset.t)window.__TIME=b.dataset.t;else window.__CAM=b.dataset.cam;
    sync();if(b.dataset.cam)cam();else rebuild()});
  const nm=Q.get('n')||'花田';
  $('n1').value=nm;$('b1').value=`2000-05-01`;syncMD();setMode('one');update();go();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}

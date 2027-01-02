/* [fieldweight] test panel (this page only).
   #v0..#v3 picks the field design (0 = 現在, the app unchanged); an optional -natsu / -aki / -max / -avg picks the town (e.g. #v2-aki).
   A live readout in the corner shows FPS, ms a frame, draw calls and triangles; the summary at the top holds the numbers measured in a test browser. */
{const FWDATA=/*FWDATA*/null,FWDATA1=/*FWDATA1*/null;
  const CARDS=[
    {v:0,t:'現在',d:'今のアプリのまま（変更なし）。1マスに480本、近くで77%・遠くで33%を表示',D:1,N:.77,F:.33,H:1,S:0},
    {v:1,t:'密度 75%',d:'花を1マス360本に。表示する割合を少し上げ（89%→38%）、花を1.07倍に',D:.75,N:.889,F:.381,H:1.075,S:0},
    {v:2,t:'密度 50%',d:'花を1マス240本に。表示する割合を上げ（97%→47%）、花を1.19倍に',D:.5,N:.97,F:.467,H:1.19,S:0},
    {v:3,t:'かしこく軽く',d:'花の数も見た目も現在と同じ。カメラから遠くて表示されない花は、はじめから描かない',D:1,N:.77,F:.33,H:1,S:1},
    {v:4,t:'角度で間引き・弱',d:'花畑を見下ろす角度が18°以上なら花を全部表示（全体・遠め・アップなどふだんの視点は約22〜47°）。18°より低いと少しずつ間引き、8°以下でも間引くのは今の6割まで。表示されない花は描かない（3の方法）。まばらな花（芝生のひまわり・小さな株）はどの角度でも消さない',D:1,N:.77,F:.33,H:1,S:1,A:[8,18,.6]},
    {v:5,t:'全部表示',d:'一面の花畑の花を、どの角度・どの距離でも間引かずに全部表示。まばらな花もどの角度でも消さない',D:1,N:.77,F:.33,H:1,S:0,A:[15,26,0]},
    {v:6,t:'全部表示＋遠くは簡単な花',d:'5と同じく花はすべて表示。花畑がカメラから遠いとき（全体表示など）だけ、花びらの角を減らした簡単な形の花で描く（1本あたり三角形 約80→約30）。近づくと元の花に切りかわる。まばらな花はそのまま',D:1,N:.77,F:.33,H:1,S:0,A:[15,26,0],L:1}];
  const TOWNS=window.__FWTOWNS||[
    {k:'natsu',n1:'陽葵',b1:'2000-08-01',t:'夏の花畑',s:'ひまわり'},
    {k:'aki',n1:'美咲',b1:'2000-11-01',t:'秋の花畑',s:'11月生まれ'},
    {k:'max',n1:'大翔',b1:'2000-05-01',n2:'宏道',b2:'2000-07-01',t:'いちばん重い町',s:'大きな町・車・目印8つ'},
    {k:'avg',n1:'陽翔',b1:'2000-05-01',t:'ふつうの町',s:'アプリの例の名前'}];
  window.__fwU={n:{value:.77},f:{value:.33},a:{value:0},lo:{value:Math.sin(12*Math.PI/180)},hi:{value:Math.sin(22*Math.PI/180)},k:{value:1}};const sd=x=>Math.sin(x*Math.PI/180);const DL=10;
  let cur={v:0,k:'natsu'};
  const parse=()=>{const m=/^#v([0-6])(?:-([a-z]+))?$/.exec(location.hash||'');return {v:m?+m[1]:0,k:m&&TOWNS.some(t=>t.k===m[2])?m[2]:'natsu'}};
  const setVar=v=>{const c=CARDS[v];window.__fwSparseOn=!!c.A;window.__FWD=c.D;window.__FWH=c.H;window.__fwU.n.value=c.N;window.__fwU.f.value=c.F;window.__fwSmartOn=!!c.S;window.__fwU.a.value=c.A?1:0;if(c.A){window.__fwU.lo.value=sd(c.A[0]);window.__fwU.hi.value=sd(c.A[1]);window.__fwU.k.value=c.A[2]}window.__fwLodOn=!!c.L};

  /* ---- smart: sort the dense blossoms by their hash; each frame draw only those that can show at the field's nearest point ---- */
  let REG=[];window.__fwRegs=()=>REG;
  /* ---- the density rule: a flower set is dense when it has at least DENSE stems per cell it occupies (the summer/autumn field has 480, the spring/winter field 120);
     anything sparser (single plants on lawns, small clumps) is never thinned, culled or simplified on cards 4-6, at any angle or distance ---- */
  const DENSE=60;let SEEN=[];window.__fwFL=()=>SEEN;
  window.__fwSeen=(k,e)=>{if(!e.list||!e.list.length)return;const cells=new Set(),P=[];e.list.forEach(m=>{const x=m.elements[12],z=m.elements[14];cells.add(Math.floor(x+.5)+','+Math.floor(z+.5));P.push([x,z])});
    /* nearest-neighbour distance (grid hash, .25 cells) */const G=new Map(),h=(x,z)=>Math.floor(x/.25)+','+Math.floor(z/.25);P.forEach((p,i)=>{const kk=h(p[0],p[1]);if(!G.has(kk))G.set(kk,[]);G.get(kk).push(i)});
    const nn=P.map((p,i)=>{let b=9;const gx=Math.floor(p[0]/.25),gz=Math.floor(p[1]/.25);for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++)(G.get((gx+a)+','+(gz+c))||[]).forEach(j=>{if(j!==i)b=Math.min(b,Math.hypot(P[j][0]-p[0],P[j][1]-p[1]))});return b}).sort((a,b)=>a-b);
    e.__fwDen=e.list.length/cells.size;SEEN.push({e,k,n:e.list.length,cells:cells.size,den:+e.__fwDen.toFixed(1),nn:+nn[nn.length>>1].toFixed(3),fade:!!e.lod,dn:!!e.fa})};
  /* sparse plants drawn right now / all of them (for the check) */
  window.__fwSparse=()=>{const {scene}=window.__R3.dbg(),G=new Map();scene.traverse(o=>{if(o.isInstancedMesh)G.set(o.geometry,o)});let n=0,all=0,tris=0;
    SEEN.filter(x=>x.den<DENSE).forEach(x=>x.e.parts.forEach(pt=>{const im=G.get(pt.g);if(!im||!im.visible)return;const L=pt.stem?(x.e.stemL||x.e.list).length:x.e.list.length,t=(pt.g.index?pt.g.index.count:pt.g.attributes.position.count)/3;all+=L;n+=Math.min(im.count,L);tris+=Math.min(im.count,L)*t}));return {n,all,tris}};
  window.__fwKeep=e=>!!window.__fwSparseOn&&e.__fwDen<DENSE;
  window.__fwSort=e=>{if(!window.__fwSmartOn||e.__fwDen<DENSE)return;const n=e.list.length,ix=[...Array(n).keys()].sort((a,b)=>e.fa[2*a+1]-e.fa[2*b+1]);
    const L=ix.map(i=>e.list[i]),S=ix.map(i=>e.stemL[i]),fa=[],sa=[];ix.forEach(i=>{fa.push(e.fa[2*i],e.fa[2*i+1]);sa.push(e.sa[2*i],e.sa[2*i+1])});e.list=L;e.stemL=S;e.fa=fa;e.sa=sa};
  window.__fwReg=(e,ims)=>{const THREE=window.__R3?.dbg().THREE;if(!THREE||e.__fwDen<DENSE)return;const b=new THREE.Box3(),v=new THREE.Vector3();e.list.forEach(m=>b.expandByPoint(v.setFromMatrixPosition(m)));
    b.min.y-=.15;b.max.y+=.05;const lod=window.__fwLodOn?ims.map((im,i)=>{const pt=e.parts[i],g=lodGeo(THREE,pt.g,pt.stem);g.setAttribute('aF',im.geometry.attributes.aF);const l=new THREE.InstancedMesh(g,im.material,im.count);l.instanceMatrix.array.set(im.instanceMatrix.array);l.receiveShadow=true;l.userData.fl=1;l.computeBoundingSphere();l.visible=false;im.parent.add(l);return l}):null;REG.push({ims,lod,useLod:false,box:b,H:window.__fwSmartOn?Float32Array.from(e.fa.filter((x,i)=>i&1)):null,n:e.list.length,drawn:e.list.length})};
  /* the far flower: the same star of petals with a third of the points (tips and valleys), a smaller centre, a stem without caps */
  const lodGeo=(THREE,g,stem)=>{if(stem)return new THREE.CylinderGeometry(.0021,.0027,1,3,1,true).translate(0,-.5,0);
    if(g.type==='IcosahedronGeometry')return new THREE.OctahedronGeometry(.0115,0).scale(1,.6,1).translate(0,.004,0);
    const np=Math.round((g.attributes.position.count-2)/6),Rr=.034,seg=np*2,pos=[0,0,0],idx=[];for(let k=0;k<=seg;k++){const t=k/seg*Math.PI*2,r=Rr*(k%2?.8:1);/* tips and valleys only; the valleys sit further out than the round petal's waist, so the star covers the same area */pos.push(Math.cos(t)*r,(r/Rr)*(r/Rr)*.012,Math.sin(t)*r);if(k)idx.push(0,k+1,k)}
    const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));pg.setIndex(idx);pg.computeVertexNormals();return pg};
  const ss=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
  let wb=null;
  const smart=cam=>{if(!REG.length)return;const THREE=window.__R3.dbg().THREE;wb=wb||new THREE.Box3();
    REG.forEach(r=>{wb.copy(r.box).applyMatrix4(r.ims[0].matrixWorld);const d=wb.distanceToPoint(cam.position),U=window.__fwU;r.dmin=d;
      if(r.lod){r.useLod=r.useLod?d>DL-.5:d>DL+.5;r.ims.forEach((im,i)=>{const l=r.lod[i];im.visible=!r.useLod;l.visible=r.useLod;l.position.copy(im.position);l.quaternion.copy(im.quaternion);l.scale.copy(im.scale)})}
      if(!r.H){r.drawn=r.n;return}
      /* the largest share any blossom of the field can show: nearest distance, and (with the angle rule) the steepest view onto the field */
      let sh=U.n.value+(U.f.value-U.n.value)*ss(8.2,14,d);if(U.a.value>.5){const se=Math.min(1,(cam.position.y-wb.min.y)/Math.max(d,1e-4));sh=1.03+(sh-1.03)*U.k.value;sh+=(1.03-sh)*ss(U.lo.value,U.hi.value,se)}sh+=.021;
      let lo=0,hi=r.H.length;while(lo<hi){const m=(lo+hi)>>1;if(r.H[m]<sh)lo=m+1;else hi=m}r.drawn=lo;r.ims.forEach(im=>{im.count=lo});if(r.lod)r.lod.forEach(l=>{l.count=lo})})};

  /* ---- per-frame counters (draw calls and triangles summed over the whole frame, shadow pass included) ---- */
  let t0=0,last={calls:0,tris:0},M=null,MC=null,lastRaf=0;const ft=[];
  window.__fwPre=(cam,rd)=>{rd.info.autoReset=false;rd.info.reset();smart(cam);t0=performance.now()};
  window.__fwPost=rd=>{last={calls:rd.info.render.calls,tris:rd.info.render.triangles};
    if(MC)MC.push([last.calls,last.tris]);if(M){const gl=rd.getContext(),px=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);M.push(performance.now()-t0)}
    const now=performance.now();if(lastRaf)ft.push(now-lastRaf);lastRaf=now;if(ft.length>60)ft.shift()};
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  window.__fwMeasure=async(secs=3)=>{await sleep(1200);M=[];MC=[];await sleep(secs*1000);const a=M.slice(1),mc=MC;M=null;MC=null;const md=k=>{const v=mc.map(x=>x[k]).sort((x,y)=>x-y);return v[v.length>>1]};a.sort((x,y)=>x-y);const rd=window.__R3.dbg().renderer;
    return {n:a.length,mean:a.reduce((s,x)=>s+x,0)/a.length,median:a[a.length>>1],calls:md(0),tris:md(1),callsMax:Math.max(...mc.map(x=>x[0])),geo:rd.info.memory.geometries,tex:rd.info.memory.textures,build:window.__fwBuildMs,
      inst:REG.reduce((s,r)=>s+r.n,0),drawn:REG.reduce((s,r)=>s+r.drawn,0),...window.__fwShown()}};
  window.__fwLast=()=>last;
  window.__fwShown=()=>{const {THREE,camera}=window.__R3.dbg(),U=window.__fwU,M=new THREE.Matrix4(),P=new THREE.Vector3();let n=0,all=0;
    REG.forEach(r=>{const im=r.ims[0],aF=im.geometry.attributes.aF;im.updateMatrixWorld();for(let i=0;i<aF.count;i++){all++;if(i>=im.count)continue;im.getMatrixAt(i,M);P.setFromMatrixPosition(M).applyMatrix4(im.matrixWorld);
      const d=P.distanceTo(camera.position);let s=U.n.value+(U.f.value-U.n.value)*ss(8.2,14,d);if(U.a.value>.5){s=1.03+(s-1.03)*U.k.value;s+=(1.03-s)*ss(U.lo.value,U.hi.value,(camera.position.y-P.y)/Math.max(d,1e-4))}if(s+.02>aF.getY(i))n++}});
    return {shown:n,all,dmin:REG.length?+Math.min(...REG.map(r=>r.dmin??99)).toFixed(2):null,lod:REG.some(r=>r.useLod)}};
  /* a steady bench for the summary: n plain renders in a row, each waited out on the GPU (no animation, no other work between) */
  window.__fwBench=async(n=8,rounds=3)=>{const {renderer:rd,scene,camera}=window.__R3.dbg(),gl=rd.getContext(),px=new Uint8Array(4),out=[];await sleep(800);
    const one=()=>{window.__fwPre(camera,rd);const t=performance.now();rd.render(scene,camera);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const dt=performance.now()-t;window.__fwPost(rd);return dt};
    one();one();for(let r=0;r<rounds;r++){for(let i=0;i<n;i++)out.push(one());await sleep(300)}out.sort((a,b)=>a-b);
    return {n:out.length,median:out[out.length>>1],mean:out.reduce((s,x)=>s+x,0)/out.length,p25:out[out.length>>2],calls:last.calls,tris:last.tris,geo:rd.info.memory.geometries,tex:rd.info.memory.textures,build:window.__fwBuildMs,
      inst:REG.reduce((s,r)=>s+r.n,0),drawn:REG.reduce((s,r)=>s+r.drawn,0),...window.__fwShown()}};


  /* ---- town and camera ---- */
  const townOf=k=>TOWNS.find(t=>t.k===k)||TOWNS[0];
  const setForm=t=>{if(t.n2)madeTwo=true;setMode(t.n2?'two':'one');$('n1').value=t.n1;$('b1').value=t.b1;if(t.n2){$('n2').value=t.n2;$('b2').value=t.b2}syncMD();update()};
  const rebuild=()=>{const R=window.__R3;if(!R||!R.ready||!town)return false;const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R.build(town);R.fitAll();return true};
  window.__fwTown=(n1,b1,n2,b2)=>{setForm({n1,b1,n2,b2});rebuild();const A=town.lay.all;return {name:town.name,season:town.season,time:town.time,fx:[...town.fx],flk:town.flk,N:town.lay.N,fld:A.filter(c=>c.fld).length,lm:A.filter(c=>c.o&&c.o.k==='lm').length,b:A.filter(c=>c.o&&c.o.k==='b').length}};
  window.__fwCam=w=>{const R=window.__R3;if(w!=='near'&&w!=='low'&&w!=='far'&&w!=='tlow'){R.fitAll();return true}if(w==='tlow'){R.fitAll();R.tilt(80);return true}const A=town.lay.all.filter(c=>c.fld);if(!A.length){R.fitAll();return false}const N=town.lay.N;
    let x=0,y=0,z=0;A.forEach(c=>{x+=c.i-N/2+.5;z+=c.j-N/2+.5;y+=c.e*.3});return R.focusAt(x/A.length,y/A.length+.05,z/A.length,w==='low'?{d:11,el:.2}:w==='far'?{d:14.5,el:.55}:{d:4.6,el:.55})};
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
  .fwb .bar{height:14px;border-radius:3px;background:#c9672e}.fwb .bar.ref{background:#9a8a70}.fwb .bar.c1{background:#d88a3a}.fwb .bar.c2{background:#e2b04a}.fwb .bar.c3{background:#6f8a3a}.fwb .bar.c4{background:#b8323a}.fwb .bar.c5{background:#8e5a2a}.fwb .bar.c6{background:#4f6e2a}
  .fwb .tr{background:#f1e2c6;border-radius:3px}.fwb span:last-child{text-align:right;font-variant-numeric:tabular-nums}
  .fwg .gr{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:4px 0 12px}
  .fwg figure,.fws figure{margin:0}.fws img,.fwg img{width:100%;display:block;border-radius:8px;border:1px solid #e6cfa8}.fws figcaption,.fwg figcaption{font-size:11.5px;color:#6b5236;margin-top:2px}
  .fwg h3{margin:10px 0 2px;font-size:14px;color:#5a3418}
  #fwlive{position:fixed;right:10px;bottom:10px;z-index:50;background:rgba(43,30,18,.86);color:#fff4e0;font:12px/1.4 ui-monospace,Menlo,monospace;padding:7px 10px;border-radius:10px;min-width:150px;pointer-events:none}
  #fwlive b{color:#ffc46b;font-weight:700}
  @media (max-width:700px){.fwg .gr{grid-template-columns:repeat(2,minmax(0,1fr))}.fwb{grid-template-columns:minmax(0,8em) minmax(0,1fr) 4em}}`;
  document.head.appendChild(css);
  const f1=x=>x==null?'–':x>=100||Number.isInteger(x)?Math.round(x).toLocaleString('ja-JP'):x.toFixed(1),fx=x=>x==null?'–':'×'+x.toFixed(2);

  /* static summary (numbers measured in the test browser; see the note) */
  const sum=document.createElement('section');sum.className='fws';sum.id='fwsum';
  const old=document.createElement('details');old.className='fws';old.id='fwold';
  if(FWDATA1){const FWDATA=FWDATA1,sum=old;const R=FWDATA.rows,base=R.find(r=>r.k==='avg'&&r.v===0),rel=(r,f)=>f==='mean'&&r.ratio!=null?r.ratio:r[f]/base[f];
    const nameOf=k=>{const t=townOf(k);return `${t.t}（${t.n1}${t.n2?'と'+t.n2:''}）`};
    const rows=R.map(r=>`<tr class="${r.v===0?'base':''}"><td>${nameOf(r.k)}</td><td>${r.k==='natsu'||r.k==='aki'?CARDS[r.v].v+' '+CARDS[r.v].t:'（花畑なし）'}</td><td>${f1(r.calls)}</td><td>${f1(r.tris)}</td><td>${r.inst?f1(r.drawn)+' / '+f1(r.inst):'–'}</td><td>${f1(r.geo)}</td><td>${f1(r.tex)}</td><td>${f1(r.build)}</td><td>${r.mean.toFixed(1)}</td><td><b>${fx(rel(r,'mean'))}</b></td><td>${r.near?r.near.mean.toFixed(1):'–'}</td><td>${r.near?fx(r.near.ratio??r.near.mean/base.mean):'–'}</td></tr>`).join('');
    const bars=(f,lab)=>{const rs=R,mx=Math.max(...rs.map(r=>rel(r,f)));return `<div class="fwb">${rs.map(r=>`<span>${townOf(r.k).t}${r.k==='natsu'||r.k==='aki'?'・'+CARDS[r.v].t:''}</span><span class="tr"><span class="bar ${r.k==='max'||r.k==='avg'?'ref':'c'+r.v}" style="display:block;width:${(rel(r,f)/mx*100).toFixed(1)}%"></span></span><span>${fx(rel(r,f))}</span>`).join('')}</div>`};
    sum.innerHTML=`<summary style="cursor:pointer;font-weight:700;color:#5a3418">前回の計測：案0〜3（今と同じ「距離で間引き」のまま）</summary><p>${FWDATA.lead}</p>
      <h3 style="font-size:13.5px;margin:8px 0 0;color:#5a3418">1フレームの時間（ふつうの町＝1、全体表示）</h3>${bars('mean')}
      <h3 style="font-size:13.5px;margin:8px 0 0;color:#5a3418">三角形の数（ふつうの町＝1）</h3>${bars('tris')}
      <div class="fwsc"><table class="fwt"><thead><tr><th>町</th><th>案</th><th>描画呼び出し</th><th>三角形</th><th>描いた花 / 全体</th><th>ジオメトリ</th><th>テクスチャ</th><th>構築 ms</th><th>フレーム ms</th><th>倍率</th><th>アップ ms</th><th>アップ倍率</th></tr></thead><tbody>${rows}</tbody></table></div>
      <p>${FWDATA.note}</p>`}
  const VW=[['all','全体（遠く・高い）'],['far','花畑を遠めから'],['near','花畑アップ'],['low','花畑を低い視点で'],['tlow','町全体を低い視点で']],VC=[0,3,4,5,6];
  if(FWDATA){const R=FWDATA.rows,base=R.find(r=>r.k==='avg'),mx=R.find(r=>r.k==='max'),cn=r=>r.k==='natsu'||r.k==='aki'?CARDS[r.v].v+' '+CARDS[r.v].t:'（花畑なし）';
    const nameOf=k=>{const t=townOf(k);return `${t.t}（${t.n1}${t.n2?'と'+t.n2:''}）`};
    const cell=(r,w)=>{const x=r.views[w];if(!x)return '<td>–</td><td>–</td><td>–</td><td>–</td>';return `<td>${f1(x.tris)}</td><td>${x.all?f1(x.shown)+' / '+f1(x.all):'–'}</td><td>${f1(x.ms)}</td><td><b>${fx(x.ratio)}</b></td>`};
    const rows=R.map(r=>`<tr class="${r.v===0?'base':''}"><td>${nameOf(r.k)}</td><td>${cn(r)}</td><td>${f1(r.views.all.calls)}</td>${VW.map(([w])=>cell(r,w)).join('')}</tr>`).join('');
    const bars=w=>{const rs=R.filter(r=>r.views[w]&&(r.k==='natsu'||r.k==='aki')),m=Math.max(...rs.map(r=>r.views[w].tris));return `<div class="fwb">${rs.map(r=>`<span>${townOf(r.k).t}・${CARDS[r.v].v} ${CARDS[r.v].t}</span><span class="tr"><span class="bar c${r.v}" style="display:block;width:${(r.views[w].tris/m*100).toFixed(1)}%"></span></span><span>${(r.views[w].tris/1e4).toFixed(1)}万</span>`).join('')}</div>`};
    const covT=()=>{const C=FWDATA.cov||[];if(!C.length)return '';const W=[['all','全体'],['low','花畑を低い視点で'],['tlow','町全体を低い視点で']],f=(k,v,w)=>{const x=C.find(c=>c.k===k&&c.v===v&&c.w===w);return x?x.frac.toFixed(2)+'%':'–'};
      return `<h3 style="font-size:13.5px;margin:10px 0 2px;color:#5a3418">花畑の中で芝生が見えている割合（少ないほど一面に見える）</h3><div class="fwsc"><table class="fwt"><thead><tr><th>町</th><th>案</th>${W.map(([w,t])=>`<th>${t}</th>`).join('')}</tr></thead><tbody>${['natsu','aki'].map(k=>VC.map(v=>`<tr class="${v===0?'base':''}"><td>${townOf(k).t}</td><td>${v} ${CARDS[v].t}</td>${W.map(([w])=>`<td>${f(k,v,w)}</td>`).join('')}</tr>`).join('')).join('')}</tbody></table></div>`};
    const spT=()=>{const S=FWDATA.sparse||[];if(!S.length)return '';const W=[['all','全体'],['t70','町を20°で'],['t80','町を10°で'],['low','花畑を低い視点で']];
      return `<h3 style="font-size:13.5px;margin:10px 0 2px;color:#5a3418">まばらな花（芝生のひまわり・ききょうの株）で描かれている数 / 全部</h3><div class="fwsc"><table class="fwt"><thead><tr><th>町</th><th>案</th>${W.map(([w,t])=>`<th>${t}</th>`).join('')}</tr></thead><tbody>${S.map(r=>`<tr class="${r.v===0?'base':''}"><td>${r.t==='陽葵'?'夏の花畑（ひまわり）':'秋の花畑（ききょう）'}</td><td>${r.v} ${CARDS[r.v].t}</td>${W.map(([w])=>`<td>${r.views[w]?r.views[w][0]+' / '+r.views[w][1]:'–'}</td>`).join('')}</tr>`).join('')}</tbody></table></div><p>${FWDATA.sparseNote||''}</p>`};
    sum.innerHTML=`<h2>花畑の重さ比較</h2><p>${FWDATA.lead}</p>
      <h3 style="font-size:13.5px;margin:8px 0 0;color:#5a3418">1フレームの三角形・全体（遠く・高い視点）</h3>${bars('all')}
      <h3 style="font-size:13.5px;margin:8px 0 0;color:#5a3418">1フレームの三角形・低い視点</h3>${bars('low')}
      <div class="fwsc"><table class="fwt"><thead><tr><th rowspan="2">町</th><th rowspan="2">案</th><th rowspan="2">描画呼び出し</th>${VW.map(([w,t])=>`<th colspan="4" style="text-align:center">${t}</th>`).join('')}</tr>
      <tr>${VW.map(()=>'<th>三角形</th><th>見える花 / 全体</th><th>ms</th><th>倍率</th>').join('')}</tr></thead><tbody>${rows}</tbody></table></div><p>${FWDATA.note}</p>${covT()}${spT()}`}
  else sum.innerHTML='<h2>花畑の重さ比較</h2><p>（計測データなし）</p>';

  const bx=document.createElement('div');bx.className='fwp';bx.id='fwp';
  bx.innerHTML=`<div class="row" role="group" aria-label="花畑の案"><span class="gl">案</span>${CARDS.map(c=>`<button type="button" data-v="${c.v}"><b>${c.v} ${c.t}</b></button>`).join('')}</div>
    <div class="cd" id="fwcd"></div>
    <div class="row" role="group" aria-label="町"><span class="gl">町</span>${TOWNS.map(t=>`<button type="button" data-k="${t.k}">${t.t}<small>${t.n1}${t.n2?'と'+t.n2:''}・${t.s}</small></button>`).join('')}</div>
    <div class="row" role="group" aria-label="カメラ"><span class="gl">カメラ</span><button type="button" data-c="all">全体</button><button type="button" data-c="far">花畑を遠めから</button><button type="button" data-c="near">花畑アップ</button><button type="button" data-c="low">花畑を低い視点で</button><button type="button" data-c="tlow">町全体を低い視点で</button></div>`;
  const gal=document.createElement('section');gal.className='fwg';gal.id='fwgal';
  const fig=(src,alt,cap)=>`<figure><a href="${src}" target="_blank" rel="noopener"><img loading="lazy" src="${src}" alt="${alt}"></a><figcaption>${cap}</figcaption></figure>`;
  if(FWDATA&&FWDATA.shotNote)gal.innerHTML=`<h2>見た目の比較：遠くと低い視点を横に並べて</h2><p>${FWDATA.shotNote}</p>`+['natsu','aki'].map(k=>`<h3>${townOf(k).t}（${townOf(k).n1}）</h3>`+VC.map(v=>`<div class="gr">${VW.map(([w,t])=>fig(`shots3/${k}_v${v}_${w}.jpg`,`${townOf(k).t}・${CARDS[v].t}・${t}`,`${v} ${CARDS[v].t}・${t}`)).join('')}</div>`).join('')).join('');
  if(FWDATA1&&FWDATA1.shots)old.insertAdjacentHTML('beforeend',`<h3 style="font-size:14px;color:#5a3418">前回の見た目の比較（案0〜3）</h3><p>${FWDATA1.shotNote}</p>`+CARDS.slice(0,4).map(c=>`<h3 style="font-size:13px">${c.v} ${c.t}</h3><div class="gr" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px">${['natsu','aki'].map(k=>['all','near'].map(w=>fig(`shots/${k}_v${c.v}_${w}.jpg`,`${townOf(k).t}・${c.t}`,`${townOf(k).t}・${w==='all'?'全体':'花畑アップ'}`)).join('')).join('')}</div>`).join(''));
  $('fig').before(sum);$('fig').before(bx);$('fig').after(gal);gal.after(old);
  const live=document.createElement('div');live.id='fwlive';live.setAttribute('aria-live','off');document.body.appendChild(live);
  setInterval(()=>{if(!ft.length)return;const a=ft.reduce((s,x)=>s+x,0)/ft.length;live.innerHTML=`<b>案${cur.v}</b> ${townOf(cur.k).t}<br>FPS ${(1000/a).toFixed(0)}　${a.toFixed(1)} ms/フレーム<br>描画呼び出し ${last.calls}<br>三角形 ${last.tris.toLocaleString('ja-JP')}`},500);
  let camW='all';
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===cur.v));bx.querySelectorAll('[data-k]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===cur.k));
    bx.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===camW));$('fwcd').textContent=CARDS[cur.v].d};
  const show=()=>{const p=parse(),townChanged=p.k!==cur.k;cur=p;setVar(cur.v);sync();if(!window.__R3||!window.__R3.ready||!town)return;setForm(townOf(cur.k));rebuild();if(camW!=='all')window.__fwCam(camW)};
  window.__fwShow=show;
  addEventListener('hashchange',show);
  bx.addEventListener('click',e=>{const b=e.target.closest('[data-v],[data-k],[data-c]');if(!b)return;
    if(b.dataset.c){camW=b.dataset.c;sync();window.__fwCam(camW);return}
    const v=b.dataset.v!==undefined?+b.dataset.v:cur.v,k=b.dataset.k||cur.k;const h=`#v${v}${k==='natsu'?'':'-'+k}`;if(location.hash===h)show();else location.hash=h});
  /* start: wait for the 3D to be ready, time every build (only the time spent in the builder, not the pauses between its slices), then make the town */
  cur=parse();setVar(cur.v);sync();
  const start=()=>{if(!R3.ready){setTimeout(start,50);return}
    const bg=R3.buildGen;R3.buildGen=function*(T){REG=[];SEEN=[];let ms=0;const g=bg(T);for(;;){const t=performance.now(),r=g.next();ms+=performance.now()-t;if(r.done){window.__fwBuildMs=ms;return r.value}yield r.value}};
    setForm(townOf(cur.k));go();setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300)};
  start();}

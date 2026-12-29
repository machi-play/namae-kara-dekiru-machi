/* ==== [heart2] inner-heart variant test harness ==== */window.R3=R3;
{const QS=new URLSearchParams(location.search);window.__HV=Math.max(0,+(QS.get('hv')||0)|0);window.__HW=Math.min(3,Math.max(1,+(QS.get('w')||1)|0));
 const NM=QS.get('name')||'愛浜',MO=+(QS.get('m')||4);
 window.__HT={NM,MO,NI:QS.get('n')==='1',rebuild(m){if(m)this.MO=m;const mm=String(this.MO).padStart(2,'0');town=makeTown('one',NM,`2000-${mm}-01`);/* 夜: the same town at night */if(this.NI)town.time='夜';town.lay=layout(town);apply(town);R3.build(town);return town},
   /* numeric check of the plaza: every registered item (REG) stays inside its zone (signed distance to the heart outlines, lo..hi), stands exactly on its support (y0)
      and on something (a ray straight down from its base finds a surface at that height: nothing floats), items' footprints keep apart, clumps (BL) do not overlap,
      and no two meshes have upward faces at one height overlapping in plan (z-fighting). For the current plaza (hv 0) the trees, benches and people are registered here. */
   check(){const g=R3.lmG&&R3.lmG.heart;if(!g)return {err:'no heart'};const {THREE}=R3;g.updateMatrixWorld(true);
     const H=g.userData.heart||(()=>{/* hv 0: the app's own plaza, measured with the same zones */const Z=window.__HZ,REG=[];let n=0;
       g.children.forEach(o=>{if(o.userData.tree)REG.push({name:'tree'+n++,kind:'tree',obj:o,lo:.0,hi:9,sdF:Z.out,y0:.03});
         else if(o.isGroup&&o.children.some(c=>c.userData.person))o.children.forEach((c,i)=>{if(c.userData.person)REG.push({name:'walker'+i,kind:'person',obj:c,lo:.0,hi:9,sdF:Z.walk,y0:Z.top});
           else if(c.isGroup)REG.push({name:'bench'+i,kind:'bench',obj:c,lo:.0,hi:9,sdF:Z.walk,y0:Z.top})})});
       return {HV:0,REG,BL:[],OZ:.04}})();
     const inv=new THREE.Matrix4().copy(g.matrixWorld).invert(),v=new THREE.Vector3(),OZ=H.OZ,out={hv:H.HV,items:[],fail:[]};
     const verts=o=>{const V=[];o.updateMatrixWorld(true);o.traverse(m=>{if(!m.isMesh||!m.geometry)return;const p=m.geometry.attributes.position,M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld);for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(M);V.push([v.x,v.y,v.z])}});return V};
     const solid=[];g.traverse(m=>{if(m.isMesh&&!(m.material&&m.material.transparent))solid.push(m)});const rc=new THREE.Raycaster(),dn=new THREE.Vector3(0,-1,0);
     const boxes=[];
     for(const e of H.REG){const V=verts(e.obj);let mn=1e9,mx=-1e9,minY=1e9,x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;
       for(const [x,y,z] of V){const s=e.sdF(x,OZ-z);if(s<mn)mn=s;if(s>mx)mx=s;if(y<minY)minY=y;x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
       const it={name:e.name,kind:e.kind,n:V.length,sdMin:+mn.toFixed(4),sdMax:+mx.toFixed(4),lo:e.lo,hi:e.hi,minY:+minY.toFixed(4)};out.items.push(it);
       if(mn<e.lo-1e-4)out.fail.push(`${e.name}: reaches sd ${mn.toFixed(3)} < ${e.lo} (out of its zone)`);if(mx>e.hi+1e-4)out.fail.push(`${e.name}: reaches sd ${mx.toFixed(3)} > ${e.hi}`);
       if(e.y0!==undefined){const d=minY-e.y0;it.dy=+d.toFixed(4);if(Math.abs(d)>.0015)out.fail.push(`${e.name}: base y ${minY.toFixed(4)} ${d>0?'floats above':'sinks below'} its support ${e.y0} by ${Math.abs(d).toFixed(3)}`)}
       /* a ray down from just above the base at the footprint's lowest vertices: the surface it meets must be right under the base */
       if(e.kind!=='bed'){const own=new Set();e.obj.traverse(q=>own.add(q));const low=V.filter(p=>p[1]<minY+.003);const P=low.length?low[Math.floor(low.length/2)]:null;
         if(P){const wp=new THREE.Vector3(P[0],P[1]+.004,P[2]).applyMatrix4(g.matrixWorld);rc.set(wp,dn);rc.far=.3;const hit=rc.intersectObjects(solid.filter(q=>!own.has(q)),false)[0];
           const sy=hit?hit.point.clone().applyMatrix4(inv).y:-9;it.under=+sy.toFixed(4);if(Math.abs(sy-minY)>.0015)out.fail.push(`${e.name}: surface under its base at ${sy.toFixed(4)}, base at ${minY.toFixed(4)} (${sy<minY?'floating':'sunk'})`)}}
       /* people seated on a bench: their feet reach the paving under the bench */
       e.obj.traverse(q=>{if(q.userData.sit){const W=verts(q);const fy=Math.min(...W.map(w=>w[1]));if(Math.abs(fy-(e.y0??fy))>.0015)out.fail.push(`${e.name}: a seated person's feet at ${fy.toFixed(4)}, paving at ${e.y0}`)}});
       if(e.kind!=='bed')boxes.push({name:e.name,x0,x1,z0,z1})}
     for(let i=0;i<boxes.length;i++)for(let j=i+1;j<boxes.length;j++){const a=boxes[i],b=boxes[j],gx=Math.max(a.x0-b.x1,b.x0-a.x1),gz=Math.max(a.z0-b.z1,b.z0-a.z1),gap=Math.max(gx,gz);if(gap<.01)out.fail.push(`${a.name} ~ ${b.name}: footprint gap ${gap.toFixed(3)}`)}
     {let worst=1e9;const B=H.BL;for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){if(B[i].grp!==B[j].grp)continue;const gap=Math.hypot(B[i].x-B[j].x,B[i].y-B[j].y)-B[i].r-B[j].r;if(gap<worst)worst=gap;if(gap<-1e-4)out.fail.push(`${B[i].grp} clumps overlap by ${(-gap).toFixed(4)}`)}out.blobs=B.length;out.blobMinGap=B.length>1?+worst.toFixed(4):null}
     /* z-fighting: upward faces of different meshes at the same height that overlap in plan */
     {const T=new Map();let nt=0;g.traverse(m=>{if(!m.isMesh||!m.geometry||(m.material&&m.material.transparent))return;const geo=m.geometry.index?m.geometry.toNonIndexed():m.geometry,p=geo.attributes.position,M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld),A=new THREE.Vector3(),Bv=new THREE.Vector3(),C=new THREE.Vector3(),n=new THREE.Vector3();
         for(let i=0;i+2<p.count;i+=3){A.fromBufferAttribute(p,i).applyMatrix4(M);Bv.fromBufferAttribute(p,i+1).applyMatrix4(M);C.fromBufferAttribute(p,i+2).applyMatrix4(M);n.subVectors(Bv,A).cross(C.clone().sub(A));const l=n.length();if(l<1e-10)continue;n.divideScalar(l);
           if(n.y<.999)continue;if(Math.abs(A.y-Bv.y)>1e-5||Math.abs(A.y-C.y)>1e-5)continue;const k=Math.round(A.y*2e4);if(!T.has(k))T.set(k,[]);T.get(k).push({m:m.uuid,sur:!!H.sur&&H.sur.has(m),nm:m.name||m.parent?.name||m.geometry.type,t:[[A.x,A.z],[Bv.x,Bv.z],[C.x,C.z]]});nt++}});
       const sep=(P,Q)=>{for(const R of [P,Q])for(let i=0;i<3;i++){const a=R[i],b=R[(i+1)%3],nx=b[1]-a[1],nz=a[0]-b[0];let p0=1e9,p1=-1e9,q0=1e9,q1=-1e9;P.forEach(c=>{const d=c[0]*nx+c[1]*nz;p0=Math.min(p0,d);p1=Math.max(p1,d)});Q.forEach(c=>{const d=c[0]*nx+c[1]*nz;q0=Math.min(q0,d);q1=Math.max(q1,d)});const L=Math.hypot(nx,nz);if(Math.min(p1,q1)-Math.max(p0,q0)<1e-5*L)return true}return false};
       const zf=new Map();T.forEach((L,k)=>{const ms=new Set(L.map(o=>o.m));if(ms.size<2)return;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){if(L[i].m===L[j].m)continue;const key=[L[i].nm,L[j].nm].sort().join(' / ')+' @y='+(k/2e4).toFixed(4);if(zf.has(key))continue;if(!sep(L[i].t,L[j].t))zf.set(key,L[i].sur&&L[j].sur)}});
       /* in a variant, a fault wholly inside the app's own surround (kept as it is) is listed apart */
       out.upFaces=nt;out.known=[];zf.forEach((sur,k)=>(sur?out.known:out.fail).push('coplanar overlap: '+k))}
     let nv=0;g.traverse(m=>{if(m.isMesh)nv+=m.geometry.attributes.position.count});out.verts=nv;
     out.ok=out.fail.length===0;return out},
   focus(dist=3.2,pol=56,az=Math.PI/4){const {THREE,camera,controls}=R3,g=R3.lmG&&R3.lmG.heart;if(!g)return false;const c=g.getWorldPosition(new THREE.Vector3()),P=pol*Math.PI/180;
     controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,dist*.9);controls.target.set(c.x,.35,c.z);camera.position.set(c.x+Math.sin(P)*Math.sin(az)*dist,.35+Math.cos(P)*dist,c.z+Math.sin(P)*Math.cos(az)*dist);controls.update();
     /* then slide eye and target together over the ground until the heart's middle sits in the middle of the picture */
     const hc=g.localToWorld(new THREE.Vector3(0,.07,.11));for(let i=0;i<6;i++){camera.updateMatrixWorld();const p=hc.clone().project(camera),rt=new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld,0).setY(0).normalize(),fw=new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld,1).setY(0).normalize(),
       k=camera.position.distanceTo(controls.target)*Math.tan(camera.fov*Math.PI/360),d=rt.multiplyScalar(p.x*k*camera.aspect).add(fw.multiplyScalar(p.y*k*1.7));camera.position.add(d);controls.target.add(d)}controls.update();return true}};
 const HVI=[
   {n:'現在',t:'現在の中のハート',ref:'現行版（変更なし）',d:'低い生垣の輪の中に小さな花の球（約1500個）を詰めたハート。計測では、桜2本の幹と樹冠が生垣の帯に入り込み（帯の内側の線から最大0.34）、ベンチ2脚は座る人ごと石畳に0.031めり込み、桜の根元も芝生の板に0.03沈んでいる。歩く人は石畳の上にぴったり（ずれ0）。',keep:'ぶどう棚とベンチ：あり（現行のまま）'},
   {n:'案1 毛氈花壇',t:'毛氈花壇の同心ハート',ref:'英国ヴィクトリア朝のカーペット・ベディング（毛氈花壇）／日本の公園の洋風花壇・花時計と同じ植え方。冬は葉ボタンの毛氈花壇',
     d:'低く刈ったツゲの縁の中に、背の低い花を平らに詰めた入れ子のハート：外から白・ピンク・赤、真ん中に小さな白いハート。帯は中央へ少しずつ高くなる。春はアリッサムとビオラ、夏はベゴニア、秋はマリーゴールドとケイトウ、冬は葉ボタン（冬は4通りの見せ方：冬0・A・B・C、下の一覧）。',keep:'ぶどう棚：なし（ハートを遮らない）／ベンチ：2脚'},
   {n:'案2 ツゲ縁取り',t:'ツゲの縁取りと一色の花',ref:'整形式庭園のツゲの縁取り花壇（英国のノット・ガーデン、フランスのパルテール）：刈り込んだツゲの線の中を一色の花で埋める植え方',
     d:'角を立てて刈り込んだ幅広のツゲのハートの線を、一色の低い花で埋める。中央へゆるく盛り上がる。春はピンクのビオラ、夏は赤いベゴニア、秋は朱色のケイトウ、冬は紅の葉ボタンに雪。',keep:'ぶどう棚：なし／ベンチ：2脚'},
   {n:'案3 バラの列植',t:'バラの列植のハート',ref:'旧古河庭園（東京）洋風庭園のバラの整形花壇／英国のローズガーデンの列植',
     d:'バークで覆った土に、ハートの線に沿った列でバラの株を植える：外の列は深紅、次はローズ、中央は淡いピンク。低いツゲの縁。春は満開、夏は花少なめ、秋は秋バラ、冬は剪定した枝だけ。',keep:'ぶどう棚：つるバラのアーチに（左の丸みの外側、近景で手前をふさがない位置）／ベンチ：1脚＋アーチ下'},
   {n:'案4 芝生のハート',t:'芝生のハートと花の縁取り',ref:'英国式の芝生（ストライプ刈り）と縁取り花壇（ボーダー）',
     d:'縞に刈った芝生のハートを少し高くし、土の帯に二色の花株をひと並び、白い石の縁で囲む。春はピンク二色、夏は赤とピンクのベゴニア、秋はオレンジと黄色のマリーゴールド、冬は紅と白の葉ボタン。',keep:'ぶどう棚：あり（つる植物、左の丸みの外側）／ベンチ：1脚＋棚の下'},
   {n:'案5 花株モザイク',t:'花株のモザイク',ref:'ブリュッセル（ベルギー）グラン・プラスの「フラワーカーペット」：ベゴニアの株をすき間なく並べて模様を描く',
     d:'小さな花の株を六角の格子に並べて模様を描く：赤い外枠（2株幅）、白い地、真ん中にピンクのハートとその中の赤いハート。球ではなく一株ずつの丸い株で、数は約190株。冬は葉ボタンの株に雪。',keep:'ぶどう棚：なし／ベンチ：2脚'}];
 const SE=[['春',4],['夏',7],['秋',10],['冬',1]];let focused=false,home=null;
 const frames=n=>new Promise(r=>{const f=()=>--n<=0?r():requestAnimationFrame(f);requestAnimationFrame(f)});
 const sync=()=>{const n=window.__HV,h=HVI[n];[...$('hvVs').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===n));$('hvRef').innerHTML=`<b>${esc(h.n)}</b>　${esc(h.d)}<br>${esc(h.keep)}<br><b>参考</b>：${esc(h.ref)}`;
   const sm=__HT.MO;[...$('hvSe').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.m===sm));$('hvGo').classList.toggle('act',!focused);$('hvAll').classList.toggle('act',focused);
   /* 案1 in winter: the four winter looks and day/night */const wv=n===1&&sm===1;$('hvWi').hidden=!wv;[...$('hvWi').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.w!==undefined?+b.dataset.w===window.__HW:__HT.NI));
   $('hvWr').hidden=!wv;$('hvWr').textContent=wv?HWI[window.__HW]:'';
   history.replaceState(null,'',`?hv=${n}&m=${sm}`+(wv?`&w=${window.__HW}`:'')+(__HT.NI?'&n=1':'')+(NM!=='愛浜'?'&name='+encodeURIComponent(NM):''))};
 const setHV=async n=>{window.__HV=n;/* a built town's layout is used up by the build: make the town afresh */__HT.rebuild();sync();await frames(2);if(focused)__HT.focus(4.2)};
 $('hvVs').innerHTML=HVI.map((h,i)=>`<button type="button" class="b" data-i="${i}">${esc(h.n)}</button>`).join('');
 $('hvVs').addEventListener('click',e=>{const b=e.target.closest('button');if(b)setHV(+b.dataset.i)});
 $('hvSe').innerHTML=SE.map(([s,m])=>`<button type="button" class="b" data-m="${m}">${s}</button>`).join('');
 const HW0='比較：現在の冬。生垣は側面まで淡い雪色の塊、石畳・縁石・プランターも雪で白く、ハート広場全体が白い面になる。';
 /* 案1's winter looks (index = __HW, 1-3) */const HWI=[,
   '冬A 葉ボタンの毛氈：紅紫・ピンク・赤の葉ボタンで同心のハート、真ん中は白。雪は株のふちにうっすら。参考：日比谷公園・新宿御苑など日本の公園の冬の毛氈花壇（葉ボタン）',
   '冬B 雪のパルテール：低く刈ったツゲの線（緑に雪の帽子）で同心のハートを描き、外の帯と真ん中のハートは浅い雪、そのあいだの帯は紅の葉ボタン。参考：ヴェルサイユやシェーンブルンなど欧州の整形庭園のツゲの花壇が雪をかぶった姿',
   '冬C 冬の灯り：冬Aの葉ボタンの毛氈に、各段の足もとに電球色とピンクの小さな電球を連ねる（夜は光る）。参考：日本の公園・庭園の冬のイルミネーション（花壇の縁取りの電飾）'];
 $('hvWi').innerHTML=['冬A','冬B','冬C'].map((t,i)=>`<button type="button" class="b" data-w="${i+1}">${t}</button>`).join('')+'<button type="button" class="b" id="hvNi">夜</button>';
 $('hvWi').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.w!==undefined)window.__HW=+b.dataset.w;else __HT.NI=!__HT.NI;__HT.rebuild();sync();await frames(2);if(focused)__HT.focus(4.2)});
 $('hvSe').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;__HT.rebuild(+b.dataset.m);sync();await frames(2);if(focused)__HT.focus(4.2)});
 $('hvGo').addEventListener('click',()=>{if(!home)home={p:R3.camera.position.clone(),t:R3.controls.target.clone()};focused=__HT.focus(4.2);sync()});
 $('hvAll').addEventListener('click',()=>{if(home){R3.camera.position.copy(home.p);R3.controls.target.copy(home.t);R3.controls.update()}focused=false;sync()});
 $('hvMin').addEventListener('click',()=>{const m=$('hvp').classList.toggle('min');$('hvMin').textContent=m?'＋':'－'});
 $('hvCards').innerHTML=HVI.map((h,i)=>`<article class="card${i?'':' cur'}"><img alt="${esc(h.t)}の近景" src="hv${i}_close.png" data-i="${i}" id="hvImg${i}"><div class="w"><figure><img alt="全体表示" src="hv${i}_over.png" onerror="this.parentNode.remove()" data-i="${i}"><figcaption>全体</figcaption></figure><figure><img alt="冬" src="hv${i}_winter.png" onerror="this.parentNode.remove()" data-i="${i}"><figcaption>冬</figcaption></figure><figure><img alt="秋" src="hv${i}_autumn.png" onerror="this.parentNode.remove()" data-i="${i}"><figcaption>秋</figcaption></figure></div><div class="tx"><h3><span class="tag">${i?'案'+i:'現在'}</span>${esc(h.t)}</h3><p class="rf">参考：${esc(h.ref)}</p><p class="ds">${esc(h.d)}</p><p class="ds">${esc(h.keep)}</p></div></article>`).join('');
 $('hvCards').addEventListener('click',e=>{const im=e.target.closest('img[data-i]');if(!im)return;setHV(+im.dataset.i);if(!focused)$('hvGo').click();scrollTo({top:0,behavior:'smooth'})});
 $('hvWCards').innerHTML=`<article class="card cur"><img alt="現在の冬の近景" src="hv0w_close.png" data-h0="1"><div class="w"><figure><img alt="現在の冬の全体表示" src="hv0w_over.png" data-h0="1"><figcaption>全体</figcaption></figure></div><div class="tx"><p class="ds">${esc(HW0)}</p></div></article>`+[1,2,3].map(w=>`<article class="card"><img alt="${esc(HWI[w].split('：')[0])}の近景" src="hv1w${w}_close.png" data-w="${w}"><div class="w"><figure><img alt="全体表示" src="hv1w${w}_over.png" data-w="${w}"><figcaption>全体</figcaption></figure>${w===3?`<figure><img alt="夜の近景" src="hv1w3_night_close.png" data-w="3" data-n="1"><figcaption>夜</figcaption></figure><figure><img alt="夜の全体表示" src="hv1w3_night_over.png" data-w="3" data-n="1"><figcaption>夜・全体</figcaption></figure>`:''}</div><div class="tx"><p class="ds">${esc(HWI[w])}</p></div></article>`).join('');
 $('hvWCards').addEventListener('click',async e=>{const im=e.target.closest('img[data-w],img[data-h0]');if(!im)return;window.__HV=im.dataset.h0?0:1;window.__HW=+(im.dataset.w||1);__HT.NI=!!im.dataset.n;__HT.rebuild(1);sync();await frames(2);if(!focused)$('hvGo').click();else __HT.focus(4.2);scrollTo({top:0,behavior:'smooth'})});
 /* in-page snapshots: rebuild each variant, frame the heart, render once and read the canvas back straight away */
 __HT.snapAll=async()=>{const keep=window.__HV,wasF=focused;if(!home)home={p:R3.camera.position.clone(),t:R3.controls.target.clone()};
   for(let n=0;n<HVI.length;n++){window.__HV=n;__HT.rebuild();await frames(3);__HT.focus(4.2);await frames(4);R3.renderer.render(R3.scene,R3.camera);$('hvImg'+n).src=R3.renderer.domElement.toDataURL('image/jpeg',.9)}
   window.__HV=keep;__HT.rebuild();await frames(2);if(wasF)__HT.focus(4.2);else{R3.camera.position.copy(home.p);R3.controls.target.copy(home.t);R3.controls.update()}sync()};
 $('hvSnap').addEventListener('click',async()=>{const b=$('hvSnap');b.disabled=true;b.textContent='撮影中…';await __HT.snapAll();b.disabled=false;b.textContent='この画面で撮り直す（いまの季節）'});
 $('n1').value=NM;$('b1').value=`2000-${String(MO).padStart(2,'0')}-01`;syncMD();update();go();
 const w0=setInterval(()=>{if(R3.lmG&&R3.lmG.heart){clearInterval(w0);sync()}},300);}

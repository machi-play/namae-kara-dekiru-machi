/* ==== [wintertrees] test harness: variant picker, towns, camera, day/night, counts and checks ==== */window.R3=R3;window.WT=window.WT||{v:0,st:null,yc:0};
{const QS=new URLSearchParams(location.search),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const VI=[
  {n:'現在',t:'今のアプリのまま',ref:'—',
   d:'区画の広葉樹は細い枝だけの裸木（雪は枝の上に少し）。ランドマークのまわりの区画の木とランドマークの木（桜を含む）は雪をのせた針葉樹に置き換え。公園・図書館・スタジアムの丸い木は白い玉の樹冠。'},
  {n:'案1 裸木のシルエット',t:'落葉樹の裸木',ref:'冬のケヤキ（ほうき状に枝が立ち上がる樹形）。桜は冬のソメイヨシノ（低く横に広がる枝と、横じまの皮目のある暗い幹）',
   d:'まっすぐな幹から太い主枝がほうき状に広がり、二次枝、その先に細い小枝の扇。幹は暖かい灰茶、小枝は少し明るく。雪は主枝の上側に細い線でだけのせる。桜の場所は桜らしい横に張る枝と幹の皮目。'},
  {n:'案2 低ポリの梢の塊',t:'梢の塊（低ポリ）',ref:'遠くから見た冬の雑木林・並木の樹冠：細い梢が重なって、丸い樹形のまま茶色いもやのように見える（例：冬のケヤキ並木を遠望したとき）',
   d:'夏と同じ丸い樹冠の形を残し、中身を小さな面のすき間だらけの殻（外側と内側の二重）にして、透けた暗い梢の塊に。中に幹と枝が見える。上向きの面にだけアプリの雪がうっすら積もる。'},
  {n:'案3 雪吊り・こも巻き',t:'雪吊り＋こも巻き（アクセント）',ref:'金沢・兼六園の雪吊り（りんご吊り：芯柱の先から縄を傘のように張る）と、冬の公園や城の庭のこも巻き',
   d:'区画の木は案1の裸木。公園・ランドマークの木は一本おきに雪吊り（常緑の樹冠の上に芯柱、わら色の縄18本、てっぺんにわらの飾り）と、こも巻きした裸木。桜は案1の桜。'},
  {n:'案4 常緑広葉樹',t:'常緑広葉樹（照葉樹）',ref:'クスノキ・シイ（冬も濃い緑の丸い樹冠）、ヤブツバキ（冬に赤い花）。日本の公園や社寺の照葉樹',
   d:'区画の木の約45％をクスノキ・シイ（濃い緑のこぶ状の樹冠、上面だけ雪）、約20％をツバキ（低い卵形の樹冠に赤い花）、残りを案1の裸木に。ランドマークと公園の木は常緑、スタジアムの小さな木はツバキ、桜は裸の桜。'},
  {n:'案5 樹種でまぜる',t:'樹種ごとのミックス（おすすめ）',ref:'日本の町の冬の植栽：落葉の街路樹（ケヤキ・桜）が多く、常緑のクスノキ・ツバキがまじり、庭園や公園の名木にだけ雪吊り',
   d:'区画の木は約60％が裸木、25％が常緑広葉樹、15％がツバキ。公園の木は最初の1本を雪吊り、ほかは常緑とこも巻きの裸木を交互に。ランドマークの木は常緑と裸木が半々、桜は桜の裸木、スタジアムの小さな木はツバキと常緑。'},
  {n:'案6 案1＋案4',t:'裸木と常緑広葉樹のミックス（裸木60・常緑40）',ref:'案1（冬のケヤキ・ソメイヨシノの裸木）と案4（クスノキ・シイ）。日本の町の植栽：落葉樹と照葉樹がまじる',
   d:'区画の木を1本ずつ、裸木約60％・クスノキ/シイ約40％にまぜる（ツバキなし）。町の平面上で隣どうしが別の種類になりやすい並べ方（低食い違い列）で、同じ種類が固まらない。ランドマークと公園の木は裸木と常緑を交互、桜は案1の桜、スタジアムの小さな木はすべて常緑。雪吊り・こも巻きはなし。'},
  {n:'案6b 案1＋案4（常緑多め）',t:'裸木と常緑広葉樹のミックス（裸木45・常緑55）',ref:'案6と同じ',
   d:'案6と同じ並べ方で、割合を裸木約45％・クスノキ/シイ約55％に（ツバキなし）。緑が多く、白さがより和らぐ。ランドマーク・公園・桜・スタジアムは案6と同じ。'}];
 const TOWNS=[['友樹','公園と並木'],['塔樹','タワーの桜と並木'],['愛','ハート広場の桜'],['悟','お寺の桜'],['栞','図書館']];
 window.WT.v=Math.min(7,Math.max(0,+(QS.get('v')||0)|0));
 const H=window.__WTH={tn:Math.min(TOWNS.length-1,Math.max(0,+(QS.get('t')||0)|0)),NI:QS.get('n')==='1',cam:QS.get('c')||'home',home:null,
   towns:TOWNS,rebuild(){const nm=this.towns[this.tn][0];WT.st={n:0,tri:0,k:{},ctx:{},at:[],grp:[],z:[]};WT.yc=0;town=makeTown('one',nm,'2000-12-01');if(this.NI)town.time='夜';town.lay=layout(town);apply(town);R3.build(town);
     this.T=town;return town},
   /* every tree spot of this build, as a world position (same for every variant) */
   spots(){const {THREE}=R3,out=[],w=R3.world;w.updateMatrixWorld(true);
     WT.st.at.forEach(a=>out.push({p:w.localToWorld(new THREE.Vector3(a.x,a.y,a.z)),ctx:a.ctx}));WT.st.z.forEach(a=>out.push({p:a.o?a.o.localToWorld(a.p.clone()):w.localToWorld(a.p.clone()),ctx:a.ctx}));
     WT.st.grp.forEach(g=>out.push({p:g.getWorldPosition(new THREE.Vector3()),ctx:g.userData.wt.ctx}));return out},
   focus(c){const {THREE,camera,controls}=R3;if(!this.home)this.home={p:camera.position.clone(),t:controls.target.clone(),min:controls.minDistance};this.cam=c;
     if(c==='home'){camera.position.copy(this.home.p);controls.target.copy(this.home.t);controls.update();return}
     const S=this.spots(),cells=S.filter(s=>s.ctx==='cell'),lm=S.filter(s=>s.ctx!=='cell'),dens=(s,L)=>L.filter(o=>o.p.distanceTo(s.p)<1.6).length;
     const az=Math.atan2(this.home.p.x-this.home.t.x,this.home.p.z-this.home.t.z),fw=new THREE.Vector3(Math.sin(az),0,Math.cos(az));
     /* close: the front-most of the landmark's trees (nothing stands between it and the camera), else of the plot trees; street: the thickest clump of plot trees, seen low */
     const pool=c==='close'&&lm.length?lm:cells.length?cells:S;if(!pool.length)return;let best=pool[0],bs=-1e9;pool.forEach(s=>{const d=c==='close'?s.p.dot(fw):dens(s,S);if(d>bs){bs=d;best=s}});
     const near=S.filter(o=>o.p.distanceTo(best.p)<1.6),tg=c==='close'?best.p.clone():near.reduce((a,o)=>a.add(o.p),new THREE.Vector3()).multiplyScalar(1/near.length);
     /* as close as the app lets anyone come (its own minimum distance); the app then holds the eye at its own height */const D=this.home.min*1.02,el=c==='close'?.62:.3;
     controls.target.copy(tg);camera.position.set(tg.x+Math.sin(az)*Math.cos(el)*D,tg.y+Math.sin(el)*D,tg.z+Math.cos(az)*Math.cos(el)*D);controls.update()},
   /* counts: tree spots and triangles per kind, the whole scene's triangles and draw calls */
   stats(){const {renderer,scene,camera}=R3;renderer.info.reset();renderer.render(scene,camera);const i=renderer.info.render;return {v:WT.v,trees:WT.st.n,treeTris:WT.st.tri,kinds:WT.st.k,ctx:WT.st.ctx,sceneTris:i.triangles,calls:i.calls}},
   /* checks: every new tree reaches no further than the tree it replaces, and stands on the ground under its trunk (a ray straight down finds the surface right at its base) */
   check(){const {THREE}=R3,w=R3.world,fail=[],own=new Set();const MS=WT.models();Object.keys(MS).forEach(k=>{if(k.startsWith('wt:'))MS[k].parts.forEach(p=>own.add(p.g))});
     const solid=[];w.traverse(o=>{if(o.isMesh&&!own.has(o.geometry)&&!(o.material&&o.material.transparent)&&o.visible){let t=false;for(let q=o;q;q=q.parent)if(q.userData.tree)t=true;if(!t)solid.push(o)}});
     const rc=new THREE.Raycaster(),dn=new THREE.Vector3(0,-1,0);let worst=0,maxR=0;const chk=(p,R,Rmax,nm)=>{maxR=Math.max(maxR,R/Rmax);if(R>Rmax+1e-4)fail.push(`${nm}: crown ${R.toFixed(3)} > ${Rmax.toFixed(3)}`);
       rc.set(p.clone().add(new THREE.Vector3(0,.05,0)),dn);rc.far=.4;const h=rc.intersectObjects(solid,false)[0];const d=h?p.y-h.point.y:9;worst=Math.max(worst,Math.abs(d));if(Math.abs(d)>.012)fail.push(`${nm}: base ${d>0?'floats':'sinks'} ${d.toFixed(3)} (${p.x.toFixed(2)},${p.z.toFixed(2)})`)};
     w.updateMatrixWorld(true);const s=w.getWorldScale(new THREE.Vector3()).x;
     WT.st.at.forEach((a,i)=>chk(w.localToWorld(new THREE.Vector3(a.x,a.y,a.z)),a.R,a.Rmax,'cell'+i+':'+a.kind));
     WT.st.grp.forEach((g,i)=>{const u=g.userData.wt,ps=g.parent.getWorldScale(new THREE.Vector3()).x/s;chk(g.getWorldPosition(new THREE.Vector3()),u.R*ps,u.Rmax*ps,u.ctx+i+':'+u.kind)});
     /* the current look's own trees, measured the same way (no crown limit): where a new tree's base differs from its surface, the app's tree at that spot does too */
     const now=[];WT.st.z.forEach((a,i)=>{const p=a.o?a.o.localToWorld(a.p.clone()):w.localToWorld(a.p.clone());rc.set(p.clone().add(new THREE.Vector3(0,.05,0)),dn);rc.far=.4;const h=rc.intersectObjects(solid,false)[0],d=h?p.y-h.point.y:9;if(Math.abs(d)>.012)now.push(`${a.ctx}${i}: base ${d.toFixed(3)} (${p.x.toFixed(2)},${p.z.toFixed(2)})`)});
     return {n:WT.st.at.length+WT.st.grp.length,maxCrownRatio:+maxR.toFixed(3),worstBase:+worst.toFixed(4),fail,now}}};
 const frames=n=>new Promise(r=>{const f=()=>--n<=0?r():requestAnimationFrame(f);requestAnimationFrame(f)});
 const $w=id=>document.getElementById(id);let base=null;
 const sync=async()=>{const n=WT.v,h=VI[n];[...$w('wtVs').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===n));$w('wtRef').innerHTML=`<b>${esc(h.n)}</b>　${esc(h.d)}<br><b>参考</b>：${esc(h.ref)}`;
   [...$w('wtTn').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===H.tn));[...$w('wtCam').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===H.cam));[...$w('wtTm').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.n===+H.NI));
   await frames(2);const s=H.stats();const kn={D:'裸木',Dk:'裸木＋こも巻き',S:'桜',L:'梢の塊',Ls:'梢の塊（桜）',E:'常緑',T:'ツバキ',Y:'雪吊り'};
   $w('wtSt').innerHTML=`この町の広葉樹 ${s.trees}本（区画 ${s.ctx.cell||0}・ランドマーク ${(s.ctx.lm||0)}・公園 ${s.ctx.park||0}・小 ${s.ctx.small||0}）<br>木の三角形 ${s.treeTris.toLocaleString()}${base&&n?`（現在 ${base.toLocaleString()}）`:''}<br>`+
     (n?Object.entries(s.kinds).map(([k,c])=>`${kn[k]||k} ${c}`).join('・')+'<br>':'')+`画面全体 ${s.sceneTris.toLocaleString()}三角形・描画 ${s.calls}回`;
   history.replaceState(null,'',`?v=${n}&t=${H.tn}`+(H.NI?'&n=1':'')+(H.cam!=='home'?'&c='+H.cam:''))};
 /* the current look's count, for comparison */
 const measure0=()=>{const v=WT.v;WT.v=0;H.rebuild();base=WT.st.tri;WT.v=v;H.rebuild()};
 const redo=async()=>{H.rebuild();await frames(3);if(H.cam!=='home')H.focus(H.cam);sync()};
 $w('wtVs').innerHTML=VI.map((h,i)=>`<button type="button" class="b" data-i="${i}">${esc(h.n)}</button>`).join('');
 $w('wtVs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;WT.v=+b.dataset.i;redo()});
 $w('wtTn').innerHTML=TOWNS.map(([n,d],i)=>`<button type="button" class="b" data-i="${i}" title="${esc(d)}">${esc(n)}<small style="display:block;font-size:10.5px;opacity:.8">${esc(d)}</small></button>`).join('');
 $w('wtTn').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;H.tn=+b.dataset.i;measure0();await frames(3);if(H.cam!=='home')H.focus(H.cam);sync()});
 $w('wtCam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.focus(b.dataset.c);sync()});
 $w('wtTm').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.NI=b.dataset.n==='1';redo()});
 $w('wtMin').addEventListener('click',()=>{const m=$w('wtp').classList.toggle('min');$w('wtMin').textContent=m?'＋':'－';$w('wtMin').setAttribute('aria-label',m?'パネルをひらく':'パネルをたたむ')});
 $w('wtCards').innerHTML=VI.map((h,i)=>`<article class="card${i?'':' cur'}"><img alt="${esc(h.n)}：木に寄った近景" src="v${i}_close.png" data-i="${i}" data-c="close" data-t="0"><div class="w">${[['v','street','通り'],['v','far','全体'],['v','night','夜（街灯の下）'],['s','close','桜（塔港）']].map(([f,k,l])=>`<figure><img alt="${esc(h.n)}：${l}" src="${f}${i}_${k}.png" data-i="${i}" data-c="${k}" data-t="${f==='s'?1:0}"><figcaption>${l}</figcaption></figure>`).join('')}</div><div class="tx"><h3><span class="tag">${i?(i===7?'案6b':'案'+i):'現在'}</span>${esc(h.t)}</h3><p class="rf">参考：${esc(h.ref)}</p><p class="ds">${esc(h.d)}</p></div></article>`).join('');
 $w('wtCards').addEventListener('click',e=>{const im=e.target.closest('img[data-i]');if(!im)return;WT.v=+im.dataset.i;const c=im.dataset.c;const t=+im.dataset.t;if(H.tn!==t){H.tn=t;measure0()}H.NI=c==='night';H.cam=c==='far'?'home':c==='night'?'close':c;redo();scrollTo({top:0,behavior:'smooth'})});
 {const j=window.__WTC;if(j)$w('wtTab').innerHTML=`<table><caption style="text-align:left;font-weight:700;padding:4px 0">三角形の数（町「${esc(j.town)}」、冬・昼）</caption><tr><th>案</th><th>広葉樹の本数</th><th>木の三角形</th><th>現在比</th><th>1本あたり</th><th>画面全体の三角形</th><th>描画回数</th></tr>`+
   j.rows.map(r=>`<tr><td>${esc(VI[r.v].n)}</td><td>${r.trees}</td><td>${r.treeTris.toLocaleString()}</td><td>${(r.treeTris/j.rows[0].treeTris*100).toFixed(0)}%</td><td>${Math.round(r.treeTris/r.trees)}</td><td>${r.sceneTris.toLocaleString()}</td><td>${r.calls}</td></tr>`).join('')+'</table>'}
 $w('n1').value=TOWNS[H.tn][0];$w('b1').value='2000-12-01';syncMD();update();go();
 /* once the app's own first build (and its little show) is done, build again through the harness */
 const w0=setInterval(()=>{if(R3.ready&&$w('mk').hidden&&R3.world){clearInterval(w0);H.rebuild();setTimeout(()=>{H.home={p:R3.camera.position.clone(),t:R3.controls.target.clone(),min:R3.controls.minDistance};measure0();if(H.cam!=='home')H.focus(H.cam);sync()},400)}},200)}

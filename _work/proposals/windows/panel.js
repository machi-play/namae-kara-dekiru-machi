/* ==== [windows] test harness: style picker, towns, time / season, camera presets, counts and checks ==== */window.R3=R3;window.WIN=window.WIN||{v:0};
{const QS=new URLSearchParams(location.search),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const VI=[
  {n:'現在',ref:'—',d:'今のアプリのまま。壁色を暗くした太い枠（約20cm相当）の上にガラスが前へ飛び出し、奥行き約45cm相当の厚い窓台。枠の色は壁色ごとに別。'},
  {n:'案1 アルミサッシ（銀）',ref:'今の日本の住宅でいちばん多い、シルバーのアルミ引き違い窓。枠は見付け4〜5cmと細く、ガラスは枠の面から少し奥。下に薄い金属の水切り。',
   d:'細い銀の枠（見付け約7cm相当）、ガラスを枠の面より奥に、中央に引き違いの召し合わせ、薄い水切り。全部の家・アパート・ベランダの戸を同じ枠に。枠の色は町で1色。'},
  {n:'案2 窓台＋小庇（ブロンズ）',ref:'昭和〜平成の木造2階建てによくある、ブロンズ（ステンカラー）のサッシの上の小さな霧除け庇と、少し出た窓台。',
   d:'戸建てはブロンズの細い枠と引き違い、少し広い窓台、窓の上に薄い庇（玄関の庇と同じ色）。アパートは庇なしのブロンズのサッシ。'},
  {n:'案3 白い木枠（洋風）',ref:'洋風の戸建て（輸入住宅・神戸北野の異人館など）の白い木の窓枠と上げ下げ窓、下の窓台。',
   d:'戸建ては白い太めの木枠＋上げ下げ窓の横桟＋窓台。アパートと店は案1の銀のサッシ。'},
  {n:'案4 家ごとに使い分け',ref:'日本の住宅地の実際：戸建ては銀とブロンズのサッシが混ざり、浴室・トイレの小窓には面格子。古い家は1階の道側に木の格子と霧除け庇。アパートは銀のサッシ。',
   d:'戸建ての約4割がブロンズ・約4割が銀のサッシ（どちらも横の面の1階の窓1つに銀の面格子）、約2割が1階の道側の窓に木の格子＋庇の和風。アパート・店は銀。'}];
 const TOWNS=[['京','店・アパートも多い','2000-05-01'],['和美','戸建てが多い','2000-05-01'],['翔太','アパートが多い','2000-05-01']];
 const CONDS=[['hiru','昼',{time:'昼'}],['yoru','夜',{time:'夜'}],['fuyu','冬',{season:'冬',time:'昼'}]];
 const CAMS=[['det','家に寄る（戸建）'],['lat','格子の家（案4）'],['apt','家に寄る（アパート）'],['shop','家に寄る（店）'],['street','通り'],['home','全体']];
 const ci=(v,n,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(0,Math.min(n-1,v)):d};
 WIN.v=ci(QS.get('v'),VI.length,0);
 const H=window.__WNH={tn:ci(QS.get('t'),TOWNS.length,0),cd:CONDS.some(c=>c[0]===QS.get('c'))?QS.get('c'):'hiru',cam:CAMS.some(c=>c[0]===QS.get('cam'))?QS.get('cam'):'det',home:null,VI,TOWNS,CONDS,
   /* the town for a name, under the chosen time / season (the name and date still decide the layout) */
   rebuild(){const [nm,,bd]=TOWNS[this.tn],c=CONDS.find(k=>k[0]===this.cd)[2];const T=makeTown('one',nm,bd);if(c.season)T.season=c.season;T.time=c.time;
     const fx=new Set(T.fx);fx.delete('snow');fx.delete('rainbow');if(c.time==='夜')fx.add('nocloud');T.fx=fx;
     town=T;T.lay=layout(T);apply(T);R3.build(T);this.T=T;return T},
   /* another town: the app frames it afresh, and that view is the 全体 preset */
   async town(){R3.noLift=false;R3.resetView();measure0();await frames(3);this.home={p:R3.camera.position.clone(),t:R3.controls.target.clone(),min:R3.controls.minDistance};this.focus(this.cam);await sync()},
   /* the house to look at: of the kind asked, on low ground, its door facing the default view; the eye goes where nothing stands between it and the front (rays against the town) */
   focus(c){const {THREE,camera,controls}=R3,w=R3.world;this.cam=c;R3.noLift=c!=='home';
     if(c==='home'){camera.position.copy(this.home.p);controls.target.copy(this.home.t);controls.minDistance=this.home.min;controls.update();return}
     const kind=c==='street'?'det':c,az=Math.atan2(this.home.p.x-this.home.t.x,this.home.p.z-this.home.t.z),fw=[Math.sin(az),Math.cos(az)];
     const ok=h=>kind==='apt'?h.apt&&!h.shop:kind==='shop'?h.shop:kind==='lat'?h.s==='lat':!h.apt;let L=R3.HS.filter(ok);if(!L.length)L=R3.HS.filter(h=>!h.apt);if(!L.length)L=R3.HS;
     L=L.map(h=>({h,s:h.n[0]*fw[0]+h.n[1]*fw[1]-Math.max(0,h.y-.5)*2+(kind!=='apt'&&kind!=='shop'&&h.fl>1?.3:0)})).sort((a,b)=>b.s-a.s).map(x=>x.h);
     w.updateMatrixWorld(true);const s=w.getWorldScale(new THREE.Vector3()).x,rc=new THREE.Raycaster(),close=c!=='street';
     const tries=close?[[-.55,.22],[.55,.22],[-.3,.3],[.3,.3],[-.8,.3],[.8,.3],[0,.4],[-.55,.5],[.55,.5]]:[[-1.05,.14],[1.05,.14],[-.8,.2],[.8,.2],[-1.2,.25],[1.2,.25]];
     for(const h of L.slice(0,12)){const hy=close?Math.min(h.h,.75)*.36:.2,half=h.n[0]?h.w/2:h.d/2,tg=w.localToWorld(new THREE.Vector3(h.x+h.n[0]*half,h.y+hy,h.z+h.n[1]*half)),D=(close?1.15+Math.min(h.h,1.2)*.9:2.6)*s;
       for(const [da,el] of tries){const a=Math.atan2(h.n[0],h.n[1])+da,cp=new THREE.Vector3(tg.x+Math.sin(a)*Math.cos(el)*D,tg.y+Math.sin(el)*D,tg.z+Math.cos(a)*Math.cos(el)*D);
         /* the line to the eye and four lines beside it (the edges of the close view) must all be clear */
         const side=new THREE.Vector3(-Math.cos(a),0,Math.sin(a)).multiplyScalar(.28*s),up=new THREE.Vector3(0,.2*s,0);
         const out=new THREE.Vector3(h.n[0],0,h.n[1]).transformDirection(w.matrixWorld).multiplyScalar(.26*s);/* rays start just in front of the facade (past its balconies and awning) */
         const clear=[null,side,side.clone().negate(),up,up.clone().negate()].every(o=>{const p0=(o?tg.clone().add(o):tg.clone()).add(out),p1=o?cp.clone().addScaledVector(o,.15):cp,dir=p1.clone().sub(p0),L=dir.length();dir.normalize();
           rc.set(p0.clone().addScaledVector(dir,.04*s),dir);rc.far=L;rc.camera=camera;return !rc.intersectObject(w,true).some(x=>x.object.isMesh&&!(x.object.material&&x.object.material.transparent))});
         if(clear){controls.minDistance=Math.min(this.home.min,D*.9);controls.target.copy(tg);camera.position.copy(cp);controls.update();this.at=h;return}}}
     this.at=null},
   /* counts for the whole town (seen from the 全体 view): draw calls and triangles the renderer reports, and the triangles held by the town's meshes */
   stats(){const {renderer,scene,camera,controls}=R3,keep={p:camera.position.clone(),t:controls.target.clone()};camera.position.copy(this.home.p);controls.target.copy(this.home.t);controls.update();
     renderer.info.autoReset=false;renderer.info.reset();renderer.render(scene,camera);const i={calls:renderer.info.render.calls,tris:renderer.info.render.triangles};renderer.info.autoReset=true;
     let meshes=0,tris=0;R3.world.traverse(o=>{if(o.isMesh&&o.visible){meshes++;const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3;tris+=n*(o.isInstancedMesh?o.count:1)}});
     camera.position.copy(keep.p);controls.target.copy(keep.t);controls.update();
     const k={};R3.HS.forEach(h=>{const t=h.shop?'shop':h.apt?'apt':'det';k[t]=(k[t]||0)+1});return {v:WIN.v,calls:i.calls,rtris:i.tris,meshes,tris,houses:R3.HS.length,kinds:k}}};
 const frames=n=>new Promise(r=>{const f=()=>--n<=0?r():requestAnimationFrame(f);requestAnimationFrame(f)});
 const $w=id=>document.getElementById(id);let base=null;
 const sync=async()=>{const h=VI[WIN.v];[...$w('wnVs').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===WIN.v));$w('wnRef').innerHTML=`<b>${esc(h.n)}</b>　${esc(h.d)}<br><b>参考</b>：${esc(h.ref)}`;
   [...$w('wnTn').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===H.tn));[...$w('wnCd').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===H.cd));[...$w('wnCam').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===H.cam));
   await frames(2);const s=H.stats(),pc=(a,b)=>b?` <small>（現在 ${b.toLocaleString()}、${a>=b?'+':''}${((a/b-1)*100).toFixed(1)}%）</small>`:'';const k=s.kinds;
   $w('wnSt').innerHTML=`この町の建物 ${s.houses}軒（戸建 ${k.det||0}・アパート ${k.apt||0}・店 ${k.shop||0}）<br>描画回数 ${s.calls}${base&&WIN.v?` <small>（現在 ${base.calls}、車などが動くので数回ゆれます）</small>`:''}<br>三角形（町全体）${s.tris.toLocaleString()}${base&&WIN.v?pc(s.tris,base.tris):''}`;
   history.replaceState(null,'',`?v=${WIN.v}&t=${H.tn}&c=${H.cd}&cam=${H.cam}`)};
 /* the current look's counts in the same town and conditions, for comparison */
 const measure0=()=>{const v=WIN.v;WIN.v=0;H.rebuild();base=H.stats();WIN.v=v;H.rebuild()};
 const redo=async(m0)=>{if(m0)measure0();else H.rebuild();await frames(3);H.focus(H.cam);sync()};
 $w('wnVs').innerHTML=VI.map((h,i)=>`<button type="button" class="b" data-i="${i}">${esc(h.n)}</button>`).join('');
 $w('wnVs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;WIN.v=+b.dataset.i;redo()});
 $w('wnTn').innerHTML=TOWNS.map(([n,d],i)=>`<button type="button" class="b" data-i="${i}">${esc(n)}<small style="display:block;font-size:10.5px;opacity:.8">${esc(d)}</small></button>`).join('');
 $w('wnTn').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;H.tn=+b.dataset.i;await H.town()});
 $w('wnCd').innerHTML=CONDS.map(([k,t])=>`<button type="button" class="b" data-c="${k}">${t}</button>`).join('');
 $w('wnCd').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.cd=b.dataset.c;redo(true)});
 $w('wnCam').innerHTML=CAMS.map(([k,t])=>`<button type="button" class="b" data-c="${k}">${t}</button>`).join('');
 $w('wnCam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.focus(b.dataset.c);sync()});
 $w('wnMin').addEventListener('click',()=>{const m=$w('wnp').classList.toggle('min');$w('wnMin').textContent=m?'＋':'－';$w('wnMin').setAttribute('aria-label',m?'パネルをひらく':'パネルをたたむ')});
 /* the cost table measured by shoot.js (counts.json), and the comparison sheet */
 {const j=window.__WNC,sec=document.createElement('section');sec.id='wnTab';
   if(j){const rows=[];j.towns.forEach(t=>t.rows.forEach(r=>rows.push({t,r})));
     sec.innerHTML=`<h2>窓の案ごとの重さ（町全体）</h2><p>描画回数：全体表示で1フレーム描いたときの回数（影を含む。車などの動きを止めて計測）。三角形：町のメッシュが持つ数の合計。昼の条件。窓1つあたりは現在36・案1 36・案2 42（庇つき）・案3 36、ベランダの戸は現在36→各案28。</p><table><tr><th>町</th><th>案</th><th>描画回数</th><th>現在との差</th><th>三角形（町全体）</th><th>現在比</th></tr>`+
       rows.map(({t,r})=>{const b=t.rows[0];return `<tr><td>${esc(t.name)}（${t.houses}軒）</td><td>${esc(VI[r.v].n)}</td><td>${r.calls}</td><td>${r.v?(r.calls-b.calls>=0?'+':'')+(r.calls-b.calls):'—'}</td><td>${r.tris.toLocaleString()}</td><td>${r.v?((r.tris/b.tris-1)*100).toFixed(2)+'%':'—'}</td></tr>`}).join('')+'</table><img src="preview.png" alt="案ごとの比較：行が案（現在・案1〜4）、列が戸建の近景（昼）、近景（夜）、通り、冬">'}
   document.body.appendChild(sec)}
 const [n0,,b0]=TOWNS[H.tn];$w('n1').value=n0;$w('b1').value=b0;syncMD();update();go();
 /* once the app's own first build (and its little show) is done, build again through the harness */
 const w0=setInterval(()=>{if(R3.ready&&$w('mk').hidden&&R3.world){clearInterval(w0);H.rebuild();setTimeout(async()=>{H.home={p:R3.camera.position.clone(),t:R3.controls.target.clone(),min:R3.controls.minDistance};measure0();await frames(3);H.focus(H.cam);sync();H.ready=true},400)}},200)}

/* ==== [wheelglass] test harness: glass variant, time / season, camera presets, wheel stop, counts ==== */window.R3=R3;window.WG=window.WG||{v:0,stop:true,a0:0};
{const QS=new URLSearchParams(location.search),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const VI=[
  {n:'0 現在',d:'今のアプリのまま。腰から上は前後の平らな面も、屋根へ回りこむ曲面も、すべてガラス。夜はガラス全体が灯りの窓になる。',ref:'—'},
  {n:'1 平らな面のガラスなし',d:'観覧車を正面から見たときに見える前後の平らな面（だ円の面）のガラスを外す。窓枠の輪が形を閉じ、中のベンチと手すりが見える。屋根へ回る曲面のガラスは残す。夜は天井の灯りと床の明かり、曲面ガラスの内側が光る。',ref:'片側が開いたかご（屋根つきベンチ）は昔の小型観覧車に多い形。'},
  {n:'2 まわりのガラスなし',d:'屋根へ回りこむ曲面のガラスを外し、前後の平らな面のガラスは残す。横から見ると縦桟と屋根の帯の間が開く。夜は平らな面のガラスが光り、中は天井の灯りと床の明かり。',ref:'—（実物ではあまり見ない形。比較のため）'},
  {n:'3 ガラスなし（窓枠だけ）',d:'ガラスを全部外したオープンなゴンドラ。枠・縦桟・腰の横桟・屋根だけ。夜は天井の灯りと床の明かりで「灯りのともったかご」に見せる。',ref:'アメリカの Eli Bridge 社の小型観覧車（1900年〜）の屋根なし・屋根つきのベンチ席。'},
  {n:'4 平らな面は車体色＋小窓',d:'前後の平らな面を車体と同じ色のパネルにして、角の丸い小窓をひとつ（白い縁つき）。屋根へ回る曲面のガラスは残す。夜は小窓と曲面のガラスが光る。',ref:'ウィーン・プラーターの大観覧車（赤く塗った木の車体に窓が並ぶ）。日本の大型観覧車のゴンドラも車体に窓をはめこみ、換気用の小窓がつく（例：西武園ゆうえんちの通気回転窓）。'},
  {n:'5 車体色を上まで（腰を高く）',d:'車体の色をベンチの背もたれの上まで（今より床から約4.6cm相当、ゴンドラの高さの約半分まで）まわり全部にのばし、その上だけをガラスに（曲面も前後の平らな面も）。腰の横桟も新しい線へ。昼はベンチが壁にかくれ、上からのぞくと中が見える。夜は上の窓の帯が光る。',ref:'密閉式のゴンドラの多くは、座った人のひじ〜肩くらいまでが車体で、その上が窓の帯（例：ウィーン・プラーターの大観覧車の車体と窓）。逆の例が大阪の REDHORSE OSAKA WHEEL のような床まで透明なシースルーゴンドラ。'},
  {n:'6 腰を高く＋平らな面は小窓',d:'案5の高い腰に、案4の前後の平らな面（車体色のパネル＋白い縁の角の丸い小窓）を合わせたもの。窓はガラスの帯の高さに収まるよう少し小さく。曲面のガラスは腰から上に残す。',ref:'案4・案5と同じ。'},
  {n:'7 腰を少し高く',d:'案5より低い線（今と案5の間、ベンチの背もたれが少し見える高さ）まで車体色をのばし、ガラスを多めに残す。',ref:'案5と同じ（比較用）。'}];
 const TOWNS=[['輪','観覧車のある町','2000-05-01']];
 const CONDS=[['hiru','昼',{time:'昼'}],['yoru','夜',{time:'夜'}],['fuyu','冬',{season:'冬',time:'昼'}]];
 const CAMS=[['close','ゴンドラに寄る'],['face','正面'],['q34','斜め3/4'],['graze','かすめ角'],['home','島全体']];
 const ci=(v,n,d)=>{v=parseInt(v,10);return Number.isFinite(v)?Math.max(0,Math.min(n-1,v)):d};
 WG.v=ci(QS.get('v'),VI.length,0);WG.stop=QS.get('spin')!=='1';
 const H=window.__WGH={tn:0,cd:CONDS.some(c=>c[0]===QS.get('c'))?QS.get('c'):'hiru',cam:CAMS.some(c=>c[0]===QS.get('cam'))?QS.get('cam'):'close',home:null,VI,TOWNS,CONDS,CAMS,
   rebuild(){const [nm,,bd]=TOWNS[this.tn],c=CONDS.find(k=>k[0]===this.cd)[2];const T=makeTown('one',nm,bd);if(c.season)T.season=c.season;T.time=c.time;
     const fx=new Set(T.fx);fx.delete('snow');fx.delete('rainbow');if(c.time==='夜')fx.add('nocloud');T.fx=fx;
     town=T;T.lay=layout(T);apply(T);R3.build(T);this.T=T;return T},
   probe(ns){return ns.map(n=>{const T=makeTown('one',n,'2000-05-01');T.lay=layout(T);return [n,T.A.lm.k,T.lm2&&T.lm2.k,JSON.stringify(T.lay.lms||null),T.ter]})},
   async town(){R3.noLift=false;R3.resetView();measure0();await frames(3);this.home={p:R3.camera.position.clone(),t:R3.controls.target.clone(),min:R3.controls.minDistance};this.focus(this.cam);await sync()},
   /* the wheel in world terms: hub, axle direction (toward the default view), the horizontal in its plane, its scale */
   geo(){const {THREE}=R3,W=R3.WH&&R3.WH[0];if(!W)return null;R3.world.updateMatrixWorld(true);const s=W.grp.getWorldScale(new THREE.Vector3()).x,hub=W.grp.getWorldPosition(new THREE.Vector3()),
       ax=new THREE.Vector3(0,0,1).transformDirection(W.grp.matrixWorld);ax.y=0;ax.normalize();if(this.home&&ax.dot(this.home.p.clone().sub(hub))<0)ax.negate();
       const up=new THREE.Vector3(0,1,0),side=new THREE.Vector3().crossVectors(up,ax).normalize();return {W,s,hub,ax,up,side}},
   /* the cabin to look at: the lowest one well off to the side (clear of the legs) */
   cabin(g){const {THREE}=R3;let best=null;g.W.gond.forEach(pv=>{const p=pv.localToWorld(new THREE.Vector3(0,-.13,0)),off=p.clone().sub(g.hub).dot(g.side);if(Math.abs(off)<.45*g.W.Rp*g.s)return;if(!best||p.y<best.p.y)best={pv,p,off}});return best},
   focus(c){const {THREE,camera,controls}=R3;this.cam=c;R3.noLift=c!=='home';
     const g=c==='home'?null:this.geo();
     if(!g){camera.position.copy(this.home.p);controls.target.copy(this.home.t);controls.minDistance=this.home.min;controls.update();return}
     const {s,hub,ax,up,side,W}=g,V=(...a)=>a.reduce((o,[v,k])=>o.addScaledVector(v,k),new THREE.Vector3());let tg,pos;
     if(c==='face'){tg=hub.clone().addScaledVector(up,-.3*W.Rp*s);pos=V([tg,1],[ax,W.Rp*4.4*s],[up,W.Rp*1.7*s])}
     else if(c==='q34'){tg=hub.clone().addScaledVector(up,-.15*s);pos=V([hub,1],[ax,W.Rp*2.7*s],[side,W.Rp*2.7*s],[up,W.Rp*1.1*s])}
     else{const cb=this.cabin(g),sg=Math.sign(cb.off)||1;tg=cb.p.clone();
       pos=c==='close'?V([tg,1],[ax,.95*s],[side,.5*s*sg],[up,.24*s]):V([tg,1],[ax,1.15*s],[side,.1*s*sg],[up,.085*s])}
     controls.minDistance=Math.min(this.home.min,tg.distanceTo(pos)*.8);controls.target.copy(tg);camera.position.copy(pos);controls.update()},
   /* draw calls and triangles the renderer reports for one frame of the current view, and the triangles held by the wheel's meshes / the whole town */
   stats(){const {renderer,scene,camera}=R3;renderer.info.autoReset=false;renderer.info.reset();renderer.render(scene,camera);const i={calls:renderer.info.render.calls,tris:renderer.info.render.triangles};renderer.info.autoReset=true;
     const cnt=o=>{let m=0,t=0;o.traverse(q=>{if(q.isMesh&&q.visible){m++;const g=q.geometry;t+=(g.index?g.index.count:g.attributes.position.count)/3*(q.isInstancedMesh?q.count:1)}});return {m,t}};
     const w=R3.WH&&R3.WH[0]?cnt(R3.WH[0].grp):{m:0,t:0},a=cnt(R3.world);return {v:WG.v,calls:i.calls,rtris:i.tris,wMeshes:w.m,wTris:w.t,meshes:a.m,tris:a.t}}};
 const frames=n=>new Promise(r=>{const f=()=>--n<=0?r():requestAnimationFrame(f);requestAnimationFrame(f)});
 const $w=id=>document.getElementById(id);let base=null;
 const sync=async()=>{const h=VI[WG.v];[...$w('wgVs').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===WG.v));$w('wgRef').innerHTML=`<b>${esc(h.n)}</b>　${esc(h.d)}<br><b>参考</b>：${esc(h.ref)}`;
   [...$w('wgCd').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===H.cd));[...$w('wgCam').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===H.cam));
   $w('wgSpin').setAttribute('aria-pressed',!WG.stop);$w('wgSpin').textContent=WG.stop?'止まっています（押すと回す）':'回っています（押すと止める）';
   await frames(2);const s=H.stats(),pc=(a,b)=>b!=null&&WG.v?` <small>（現在 ${b.toLocaleString()}、${a>=b?'+':''}${(a-b).toLocaleString()}）</small>`:'';
   $w('wgSt').innerHTML=`町「${esc(TOWNS[H.tn][0])}」 ${H.T&&H.T.lay&&R3.WH&&R3.WH.length?'観覧車あり':'<b>観覧車なし</b>'}<br>観覧車のメッシュ ${s.wMeshes}${pc(s.wMeshes,base&&base.wMeshes)}<br>観覧車の三角形 ${s.wTris.toLocaleString()}${pc(s.wTris,base&&base.wTris)}`;
   history.replaceState(null,'',`?v=${WG.v}&c=${H.cd}&cam=${H.cam}${WG.stop?'':'&spin=1'}`)};
 /* the current look's counts in the same conditions, for comparison */
 const measure0=()=>{const v=WG.v;WG.v=0;H.rebuild();base=H.stats();WG.v=v;H.rebuild()};
 const redo=async(m0)=>{if(m0)measure0();else H.rebuild();await frames(3);H.focus(H.cam);sync()};
 $w('wgVs').innerHTML=VI.map((h,i)=>`<button type="button" class="b" data-i="${i}">${esc(h.n)}</button>`).join('');
 $w('wgVs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;WG.v=+b.dataset.i;redo()});
 $w('wgCd').innerHTML=CONDS.map(([k,t])=>`<button type="button" class="b" data-c="${k}">${t}</button>`).join('');
 $w('wgCd').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.cd=b.dataset.c;redo(true)});
 $w('wgCam').innerHTML=CAMS.map(([k,t])=>`<button type="button" class="b" data-c="${k}">${t}</button>`).join('');
 $w('wgCam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.focus(b.dataset.c);sync()});
 $w('wgSpin').addEventListener('click',()=>{WG.stop=!WG.stop;if(WG.stop){WG.a0=0;H.focus(H.cam)}sync()});
 $w('wgMin').addEventListener('click',()=>{const m=$w('wgp').classList.toggle('min');$w('wgMin').textContent=m?'＋':'－';$w('wgMin').setAttribute('aria-label',m?'パネルをひらく':'パネルをたたむ')});
 /* the cost table measured by counts.js (counts.json), and the comparison sheet */
 {const j=window.__WGC,sec=document.createElement('section');sec.id='wgTab';
   if(j){sec.innerHTML=`<h2>案ごとの重さ</h2><p>観覧車（14台のゴンドラ）のメッシュ数と三角形、町全体の描画回数（島全体の表示で1フレーム、影を含む。動きを止めて計測）。描画回数の差はほぼ観覧車のメッシュの差（＋影）です。</p><table><tr><th>条件</th><th>案</th><th>描画回数</th><th>現在との差</th><th>観覧車のメッシュ</th><th>観覧車の三角形</th><th>現在との差</th></tr>`+
       j.rows.map(r=>{const b=j.rows.find(q=>q.cd===r.cd&&q.v===0);return `<tr><td>${esc(r.cdn)}</td><td>${esc(VI[r.v].n)}</td><td>${r.calls}</td><td>${r.v?(r.calls-b.calls>=0?'+':'')+(r.calls-b.calls):'—'}</td><td>${r.wMeshes}</td><td>${r.wTris.toLocaleString()}</td><td>${r.v?(r.wTris-b.wTris>=0?'+':'')+(r.wTris-b.wTris).toLocaleString():'—'}</td></tr>`}).join('')+'</table><img src="preview.png" alt="案ごとの比較：行が案（現在・案1〜7）、列がゴンドラの近景（昼）、近景（夜）、正面（昼）、正面（夜）、冬、島全体">'}
   document.body.appendChild(sec)}
 const [n0,,b0]=TOWNS[H.tn];$w('n1').value=n0;$w('b1').value=b0;syncMD();update();go();
 /* once the app's own first build (and its little show) is done, build again through the harness */
 const w0=setInterval(()=>{if(R3.ready&&$w('mk').hidden&&R3.world){clearInterval(w0);H.rebuild();setTimeout(async()=>{H.home={p:R3.camera.position.clone(),t:R3.controls.target.clone(),min:R3.controls.minDistance};measure0();await frames(3);H.focus(H.cam);sync();H.ready=true},400)}},200)}

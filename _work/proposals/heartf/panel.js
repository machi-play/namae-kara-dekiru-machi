/* ==== [heartf] heart plaza winter furniture comparison: one switch (URL f), season (m), day or night (n), camera (v) ==== */
{const QS=new URLSearchParams(location.search),NM='愛',$$=id=>document.getElementById(id);
 const SW=[['__F','f','冬の家具',['0 現在','1 一年中同じ家具'],['今のまま。冬だけ家具を替える：ぶどう棚と生垣の帯の桜はなし、石畳の上に丸い街灯3本とベンチ2脚、桜2本は縁石の外の芝生（雪）へ。真ん中は葉ボタンの毛氈（少し大きめ）。','冬も春〜秋と同じ家具（ぶどう棚は葉が落ちて骨組みだけ、生垣の帯の桜、今の街灯・ベンチ・人）に雪。真ん中の葉ボタンの毛氈は今の花壇と同じ大きさ（.62）。']]];
 SW.forEach(([v,k])=>{window[v]=QS.get(k)==='1'?1:0});
 /* [label, azimuth from the heart's front, distance, height over distance, F out along the front axis, X across it] */
 const CAM={all:['広場全体',0,3.2,.5,.2,0],close:['ハート近景',.45,2.1,.8,-.05,0],fore:['前庭',.35,2.3,.9,1.55,0]};
 const H={m:QS.get('m')==='1'?1:4,n:QS.get('n')==='1',v:CAM[QS.get('v')]?QS.get('v'):'all'};
 const frames=n=>new Promise(r=>{const f=()=>--n<=0?r():requestAnimationFrame(f);requestAnimationFrame(f)});
 const view=k=>{const g=R3.lmG&&R3.lmG.heart;if(!g)return false;const [,A,D,Hh,F,X]=CAM[k],{camera,controls}=R3,f=g.rotation.y,p=g.position,tx=p.x+Math.sin(f)*F+Math.cos(f)*X,tz=p.z+Math.cos(f)*F-Math.sin(f)*X,ty=p.y+.12;
   controls.autoRotate=false;controls.minDistance=0;controls.target.set(tx,ty,tz);camera.position.set(tx+Math.sin(f+A)*D,ty+D*Hh,tz+Math.cos(f+A)*D);controls.update();return true};
 const rebuild=async()=>{town=makeTown('one',NM,`2000-${String(H.m).padStart(2,'0')}-01`);if(H.n)town.time='夜';town.lay=layout(town);apply(town);R3.build(town);await frames(3);view(H.v);sync()};
 const sync=()=>{SW.forEach(([v,k],i)=>{[...$$('hfS'+i).children].forEach((b,j)=>b.setAttribute('aria-pressed',j===window[v]));$$('hfN'+i).textContent=SW[i][4][window[v]]});
   [...$$('hfSe').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.m===H.m));[...$$('hfTi').children].forEach(b=>b.setAttribute('aria-pressed',(b.dataset.n==='1')===H.n));
   [...$$('hfCam').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===H.v));
   history.replaceState(null,'','?'+SW.map(([v,k])=>`${k}=${window[v]}`).join('&')+`&m=${H.m}&n=${H.n?1:0}&v=${H.v}`)};
 $$('hfSw').innerHTML=SW.map(([,,t,o],i)=>`<h4>${t}</h4><div class="row" id="hfS${i}">${o.map((x,j)=>`<button type="button" class="b" data-j="${j}">${x}</button>`).join('')}</div><p class="nt" id="hfN${i}"></p>`).join('');
 SW.forEach(([v],i)=>$$('hfS'+i).addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;window[v]=+b.dataset.j;rebuild()}));
 $$('hfSe').innerHTML='<button type="button" class="b" data-m="4">春</button><button type="button" class="b" data-m="1">冬</button>';
 $$('hfSe').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.m=+b.dataset.m;rebuild()});
 $$('hfTi').innerHTML='<button type="button" class="b" data-n="0">昼</button><button type="button" class="b" data-n="1">夜</button>';
 $$('hfTi').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.n=b.dataset.n==='1';rebuild()});
 $$('hfCam').innerHTML=Object.entries(CAM).map(([k,[t]])=>`<button type="button" class="b" data-v="${k}">${t}</button>`).join('');
 $$('hfCam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.v=b.dataset.v;view(H.v);sync()});
 $$('hfMin').addEventListener('click',()=>{const m=$$('hfp').classList.toggle('min');$$('hfMin').textContent=m?'＋':'－'});
 /* for scripted screenshots */window.__HF={ready:()=>!!(R3.lmG&&R3.lmG.heart),R3:()=>R3,set:o=>{SW.forEach(([v,k])=>{if(k in o)window[v]=o[k]});if('m' in o)H.m=o.m;if('n' in o)H.n=!!o.n;if('v' in o)H.v=o.v;return rebuild()}};
 $$('n1').value=NM;$$('b1').value=`2000-${String(H.m).padStart(2,'0')}-01`;syncMD();update();go();
 const w0=setInterval(()=>{if(R3.lmG&&R3.lmG.heart){clearInterval(w0);rebuild()}},300)}

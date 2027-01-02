/* ==== [heart3] heart plaza comparison: four switches (URL f, p, e, g), season (m), day or night (n), camera (v) ==== */
{const QS=new URLSearchParams(location.search),NM='愛',$$=id=>document.getElementById(id);
 const SW=[['__F','f','冬の家具',['冬だけ変える','一年中同じ'],['冬は案1の家具：ぶどう棚なし、石畳の上に街灯3本とベンチ2脚、桜2本は縁石の外の芝生へ。春〜秋は今のまま。','冬も春〜秋と同じ家具（ぶどう棚、生垣の帯の桜、今の街灯・ベンチ・人）に雪。真ん中の花壇だけが葉ボタンの毛氈（今の花壇と同じ大きさ）。']],
   ['__P','p','白い柱',['春〜秋はある','一年中なし'],['生垣の帯に0.42おきに立つ白い角柱と笠石。冬だけ取り除く（今のまま）。','白い角柱と笠石を季節を問わず取り除く。']],
   ['__E','e','ハートのくぼみの折れ',['今のまま','折れを直す'],['ハートの上のくぼみで、帯のプランターと笠石の内側が曲がりきれずに折り返し、上面が裏返った三角形が重なる。','くぼみの中心線で内側の角をそろえて留める（額縁の留めつぎのように）。上面の裏返りはなくなる。']],
   ['__G','g','前庭の石畳',['前庭全部','階段の幅の道だけ'],['階段から歩道まで、前庭のマス全体を石畳に（冬は湿った石畳、中ほどを掃いて両脇に雪）。','階段と同じ幅のまっすぐな石畳の道だけを歩道まで。前庭の残りは広場の芝生がそのまま歩道まで続く（冬は雪）、道は冬に中ほどを掃く。']]];
 SW.forEach(([v,k])=>{window[v]=QS.get(k)==='1'?1:0});
 const CAM={front:['正面',0,3.2,.5,.2,0],door:['入口に寄る',.55,1.1,.4,1,0],fore:['前庭',.35,2.3,.9,1.55,0],top:['上から',.25,1.3,2.4,.45,0],cleft:['くぼみに寄る',3.1416,.4,1.3,-.36,0]};
 const H={m:QS.get('m')==='1'?1:4,n:QS.get('n')==='1',v:CAM[QS.get('v')]?QS.get('v'):'front'};
 const frames=n=>new Promise(r=>{const f=()=>--n<=0?r():requestAnimationFrame(f);requestAnimationFrame(f)});
 /* the camera: azimuth from the heart's front, distance, height over distance, and the point it looks at (F out along the front axis, X across it) */
 const view=k=>{const g=R3.lmG&&R3.lmG.heart;if(!g)return false;const [,A,D,Hh,F,X]=CAM[k],{camera,controls}=R3,f=g.rotation.y,p=g.position,tx=p.x+Math.sin(f)*F+Math.cos(f)*X,tz=p.z+Math.cos(f)*F-Math.sin(f)*X,ty=p.y+.12;
   controls.autoRotate=false;controls.minDistance=0;controls.target.set(tx,ty,tz);camera.position.set(tx+Math.sin(f+A)*D,ty+D*Hh,tz+Math.cos(f+A)*D);controls.update();return true};
 const rebuild=async()=>{town=makeTown('one',NM,`2000-${String(H.m).padStart(2,'0')}-01`);if(H.n)town.time='夜';town.lay=layout(town);apply(town);R3.build(town);await frames(3);view(H.v);sync()};
 const sync=()=>{SW.forEach(([v,k],i)=>{[...$$('h3S'+i).children].forEach((b,j)=>b.setAttribute('aria-pressed',j===window[v]));$$('h3N'+i).textContent=SW[i][4][window[v]]});
   [...$$('h3Se').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.m===H.m));[...$$('h3Ti').children].forEach(b=>b.setAttribute('aria-pressed',(b.dataset.n==='1')===H.n));
   [...$$('h3Cam').children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===H.v));
   history.replaceState(null,'','?'+SW.map(([v,k])=>`${k}=${window[v]}`).join('&')+`&m=${H.m}&n=${H.n?1:0}&v=${H.v}`)};
 $$('h3Sw').innerHTML=SW.map(([,,t,o],i)=>`<h4>${t}</h4><div class="row" id="h3S${i}">${o.map((x,j)=>`<button type="button" class="b" data-j="${j}">${x}</button>`).join('')}</div><p class="nt" id="h3N${i}"></p>`).join('');
 SW.forEach(([v],i)=>$$('h3S'+i).addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;window[v]=+b.dataset.j;rebuild()}));
 $$('h3Se').innerHTML='<button type="button" class="b" data-m="4">春</button><button type="button" class="b" data-m="1">冬</button>';
 $$('h3Se').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.m=+b.dataset.m;rebuild()});
 $$('h3Ti').innerHTML='<button type="button" class="b" data-n="0">昼</button><button type="button" class="b" data-n="1">夜</button>';
 $$('h3Ti').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.n=b.dataset.n==='1';rebuild()});
 $$('h3Cam').innerHTML=Object.entries(CAM).map(([k,[t]])=>`<button type="button" class="b" data-v="${k}" style="flex:1 0 30%">${t}</button>`).join('');
 $$('h3Cam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;H.v=b.dataset.v;view(H.v);sync()});
 $$('h3Min').addEventListener('click',()=>{const m=$$('h3p').classList.toggle('min');$$('h3Min').textContent=m?'＋':'－'});
 /* for scripted screenshots */window.__H3={ready:()=>!!(R3.lmG&&R3.lmG.heart),set:o=>{SW.forEach(([v,k])=>{if(k in o)window[v]=o[k]});if('m' in o)H.m=o.m;if('n' in o)H.n=!!o.n;if('v' in o)H.v=o.v;return rebuild()}};
 $$('n1').value=NM;$$('b1').value=`2000-${String(H.m).padStart(2,'0')}-01`;syncMD();update();go();
 const w0=setInterval(()=>{if(R3.lmG&&R3.lmG.heart){clearInterval(w0);rebuild()}},300)}

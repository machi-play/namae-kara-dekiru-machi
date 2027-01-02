/* ===== 川の照り返し 比較（このコピーだけの追加。本番には入れない） ===== */
{
/* r: roughness, m: metalness, o: opacity, s: scale on the river's specular (sun/moon + fill), g: 1 = specular only at grazing view angles */
const RV=[
  {n:'現在',r:.25,m:.05,o:.74,s:1,g:0,d:'いまの本番そのまま。roughness .25・metalness .05・不透明度 .74。'},
  {n:'少し抑える',r:.32,m:0,o:.80,s:.55,g:0,d:'照り返しの強さを約半分に。roughness .32・metalness 0・不透明度 .80・照り返し ×0.55。'},
  {n:'もう少し抑える（水の色が見える）',r:.40,m:0,o:.86,s:.30,g:0,d:'照り返しは薄いつやだけ。水のターコイズが見える。roughness .40・metalness 0・不透明度 .86・照り返し ×0.30。'},
  {n:'照り返しほぼなし（流れの筋は残す）',r:.55,m:0,o:.90,s:.08,g:0,d:'照り返しはほとんど出ない。流れの筋（白い線）はそのまま。roughness .55・metalness 0・不透明度 .90・照り返し ×0.08。'},
  {n:'低い角度のときだけ照り返す',r:.32,m:0,o:.86,s:1,g:1,d:'見下ろすと照り返しはほぼ出ず、視点を低くして水面をすべるように見たときだけ光る（フレネル）。roughness .32・metalness 0・不透明度 .86・照り返し ×min(1, 1.6×(1−N·V)^3)。'}];
const qs=new URLSearchParams(location.search),cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const hv=/^#v(\d)$/.exec(location.hash);let V=cl(parseInt(hv?hv[1]:(qs.get('v')??'0'),10)||0,0,RV.length-1),TM=['昼','夕方','夜'].includes(qs.get('t'))?qs.get('t'):'昼',SE=qs.get('s')==='冬'?'冬':'夏',CAM=qs.get('c')==='all'?'all':'river';
let cur=null;
const setU=()=>{if(!cur)return;const P=RV[V];cur.roughness=P.r;cur.metalness=P.m;cur.opacity=P.o;const u=cur.userData.rgu;if(u){u.uRS.value=P.s;u.uGZ.value=P.g}};
window.__RGmat=m=>{cur=m;m.onBeforeCompile=sd=>{sd.uniforms.uRS={value:RV[V].s};sd.uniforms.uGZ={value:RV[V].g};sd.uniforms.uMK={value:0};m.userData.rgu=sd.uniforms;
    sd.fragmentShader='uniform float uRS,uGZ,uMK;\n'+sd.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\nif(uMK>.5)gl_FragColor=vec4(1.,0.,1.,1.);').replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
{float nvR=saturate(dot(geometryNormal,geometryViewDir));float gwR=mix(1.,clamp(pow(1.-nvR,3.)*1.6,0.,1.),uGZ);reflectedLight.directSpecular*=uRS*gwR;reflectedLight.indirectSpecular*=uRS*gwR;}`)};
  m.customProgramCacheKey=()=>'rivRG';setU();return m};
window.__RGinfo=()=>({v:V,t:TM,s:SE,c:CAM,P:RV[V],mat:cur&&{r:cur.roughness,m:cur.metalness,o:cur.opacity,u:cur.userData.rgu&&[cur.userData.rgu.uRS.value,cur.userData.rgu.uGZ.value]}});
/* every town built on this page: the comparison town, with the chosen season and time */
const NAME=qs.get('n')||'川田';
const _mk=makeTown;makeTown=function(...a){const T=_mk.apply(this,a);T.time=TM;T.season=SE;return T};
const css=document.createElement('style');css.textContent=`
#mk,#done{display:none!important}
#rgp{position:fixed;left:10px;top:10px;z-index:60;width:282px;max-height:calc(100vh - 20px);overflow:auto;background:#fbf7f0;color:#3a322a;border:1px solid #e3d8c6;border-radius:14px;box-shadow:0 6px 22px rgba(60,40,20,.18);font:500 13px/1.5 "Hiragino Maru Gothic ProN","Hiragino Sans","Noto Sans JP",sans-serif}
#rgp summary{cursor:pointer;padding:9px 13px;font-weight:800;font-size:15px;list-style:none}#rgp summary::-webkit-details-marker{display:none}#rgp summary::after{content:'▾';float:right;color:#9a8a76}
#rgp .in{padding:0 11px 11px}#rgp h3{font-size:12px;margin:9px 0 4px;color:#8a6f55;font-weight:700}
#rgp .row{display:flex;flex-wrap:wrap;gap:4px}#rgp button{font:inherit;font-weight:700;border:1px solid #e0d3bf;background:#fff;color:#3a322a;border-radius:9px;padding:5px 9px;cursor:pointer;min-height:32px}
#rgp .bl button{display:block;width:100%;text-align:left;margin:0 0 3px}#rgp button[aria-pressed=true]{background:#6b4f3a;border-color:#6b4f3a;color:#fff}
#rgp button:focus-visible{outline:2px solid #c0623a;outline-offset:1px}#rgp .ref{margin:8px 0 0;padding:8px 10px;background:#f3ece0;border-radius:9px;color:#5a4c3d;font-size:12px}
#rgp b.k{display:inline-block;width:1.3em;color:#b06a3c}#rgp button[aria-pressed=true] b.k{color:#ffd9b8}
body.shot #rgp{display:none}`;document.head.appendChild(css);
const el=document.createElement('details');el.id='rgp';el.open=innerWidth>700;
el.innerHTML=`<summary>川の照り返し 比較</summary><div class="in">
<h3>照り返し</h3><div class="bl">${RV.map((o,i)=>`<button type="button" data-v="${i}"><b class="k">${i}</b>${o.n}</button>`).join('')}</div>
<h3>時間</h3><div class="row"><button type="button" data-t="昼">昼</button><button type="button" data-t="夕方">夕方</button><button type="button" data-t="夜">夜</button></div>
<h3>季節</h3><div class="row"><button type="button" data-s="夏">夏</button><button type="button" data-s="冬">冬</button></div>
<h3>カメラ</h3><div class="row"><button type="button" data-c="river">川と橋（見下ろし）</button><button type="button" data-c="all">島全体</button></div>
<p class="ref" id="rgRef"></p><p class="ref"><a href="preview.png" target="_blank" rel="noopener" style="color:#8a4a24;font-weight:700">比較シート（全案×昼・夕方・夜）を開く</a></p><p class="ref">ドラッグで回転・視点の高さ、ホイールやピンチで拡大縮小。流れの筋はどの案でも残します。</p></div>`;document.body.appendChild(el);
const sync=()=>{el.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===V));el.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===TM));
  el.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===SE));el.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===CAM));
  $('rgRef').textContent=V+' '+RV[V].n+'：'+RV[V].d;
  try{history.replaceState(null,'','#v'+V)}catch(e){}};
/* the river view: the bridge nearest the middle of the island, seen from the starting direction at mid zoom; or the whole island */
const aim=()=>{const ctl=window.__ctl,cam=window.__cam;if(!ctl||!town||!town.lay)return;const L=town.lay,N=L.N,need=ctl.maxDistance/1.08;
  if(CAM==='all'){const POL=THREE_POLAR,az=Math.PI/4,t={x:0,y:-N*.22,z:0};ctl.target.set(t.x,t.y,t.z);cam.position.set(Math.sin(POL)*Math.sin(az)*need+t.x,Math.cos(POL)*need+t.y,Math.sin(POL)*Math.cos(az)*need+t.z);ctl.update();return}
  const pool=L.all.filter(c=>c.t==='bridge'),pl=pool.length?pool:L.all.filter(c=>c.t==='river');if(!pl.length)return;
  const c=pl.reduce((a,b)=>Math.hypot(b.i-N/2,b.j-N/2)<Math.hypot(a.i-N/2,a.j-N/2)?b:a),x=c.i-N/2+.5,z=c.j-N/2+.5,d=Math.max(ctl.minDistance*1.02,need*.42),POL=THREE_POLAR,az=Math.PI/4;
  ctl.target.set(x,.2,z);cam.position.set(x+Math.sin(POL)*Math.sin(az)*d,.2+Math.cos(POL)*d,z+Math.sin(POL)*Math.cos(az)*d);ctl.update()};
const THREE_POLAR=56*Math.PI/180;
window.__RGaim=aim;/* test hook: paints the river surface flat magenta, to find its pixels */window.__RGmask=on=>{const u=cur&&cur.userData.rgu;if(u)u.uMK.value=on?1:0};window.__RGscan=(n,b)=>{const T=_mk('one',n,b);T.season=SE;T.time=TM;const L=layout(T);return {n,ter:T.ter,name:T.name,N:L.N,riv:L.all.filter(c=>c.t==='river').length,br:L.all.filter(c=>c.t==='bridge').length,fall:T.cv.has('fall')}};
const rebuild=()=>{build();sync();setTimeout(aim,2600)};
el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
  if(b.dataset.v!==undefined){V=+b.dataset.v;setU();sync()}
  else if(b.dataset.t){if(TM!==b.dataset.t){TM=b.dataset.t;rebuild()}}
  else if(b.dataset.s){if(SE!==b.dataset.s){SE=b.dataset.s;rebuild()}}
  else if(b.dataset.c){CAM=b.dataset.c;aim();sync()}});
/* start straight away with the comparison town */
setMode('one');$('n1').value=NAME;$('b1').value='2000-08-01';syncMD();update();go();sync();setTimeout(aim,2600);
}

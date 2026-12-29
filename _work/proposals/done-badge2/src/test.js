/* ===================== TEST LAYER (done-badge2) =====================
   The app below is an unchanged snapshot of name-town/index.html except for five one-line hooks (marked "DB hook"):
   reduced-motion switch, the badge call, the 新しく発見 count, separate storage keys, and window.__app.
   Variant 0 is the app's own #done badge; 1–6 are drawn into #dbl, the same place and z-index. */
(()=>{
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const fdTxt=k=>k?`<span class="fd">新しく${k}つ発見</span>`:'';
const V=[
 {name:'現在',fx:''},
 {name:'しおりカード',fx:'fubuki',html:(n,k)=>`<div class="b v1"><span class="nm">「${esc(n)}」</span><span class="sub">ができました！</span>${fdTxt(k)}</div>`},
 {name:'朱印',fx:'',html:(n,k)=>`<div class="b v2w"><div class="v2"><div class="tx"><span class="nm">「${esc(n)}」</span><span class="sub">ができました</span>${fdTxt(k)}</div><div class="seal"><div class="ink"><span>でき</span><span>ました</span></div>${[0,45,90,135,180,225,270,315].map(a=>`<i style="--a:${a}deg"></i>`).join('')}</div></div></div>`},
 {name:'リボン',fx:'kirari',html:(n,k)=>`<div class="b v3"><span class="tail l"></span><span class="tail r"></span><div class="rb"><span class="nm">「${esc(n)}」</span><span class="sub">ができました！</span></div>${fdTxt(k)}</div>`},
 {name:'荷札',fx:'',html:(n,k)=>`<div class="b v4"><span class="str"></span><div class="shadowfix"><div class="tg"><span class="nm">「${esc(n)}」</span><span class="ln"></span><span class="sub">ができました</span>${fdTxt(k)}</div></div></div>`},
 {name:'ひかり文字',fx:'kirari',html:(n,k)=>`<div class="b v5"><span class="nm">${Array.from(`「${n}」`).map((c,i)=>`<span class="ch" style="--i:${i}">${esc(c)}</span>`).join('')}</span><span class="sub">ができました</span>${fdTxt(k)}</div>`},
 {name:'暖簾',fx:'sakura',html:(n,k)=>`<div class="b v6"><span class="rod"></span><div class="cl"><div class="pns">${[0,1,2].map(i=>`<span class="pn" style="--i:${i}"></span>`).join('')}</div><div class="tx"><span class="nm">「${esc(n)}」</span><span class="sub">ができました</span>${fdTxt(k)}</div></div></div>`}
];
const FX={
 fubuki:()=>{const r=rng(7),C=['#ff8a7a','#ffd36b','#7cc0f5','#86d08a','#ff5a3c','#ffffff','#ffb3c4'];let h='';for(let i=0;i<34;i++){const w=6+r()*5;h+=`<i class="fb" style="--x:${(3+r()*94).toFixed(1)}%;--w:${w.toFixed(1)}px;--h:${(w*(1.3+r()*.5)).toFixed(1)}px;--c:${C[i%C.length]};--d:${(r()*.55).toFixed(2)}s;--t:${(1.6+r()*.5).toFixed(2)}s;--sx:${((r()-.5)*70).toFixed(0)}px;--r0:${(r()*360).toFixed(0)}deg"></i>`}return h},
 sakura:()=>{const r=rng(11);let h='';for(let i=0;i<16;i++){h+=`<i class="sk" style="--y:${(-6+r()*60).toFixed(1)}%;--w:${(9+r()*6).toFixed(1)}px;--d:${(r()*.7).toFixed(2)}s;--t:${(1.7+r()*.3).toFixed(2)}s;--dy:${(18+r()*30).toFixed(0)}cqh"></i>`}return h},
 kirari:()=>{const P=[[30,38,18,.35],[71,34,14,.55],[64,66,20,.8],[34,63,12,1.05],[50,28,10,1.3],[77,55,12,1.5]];return P.map(([x,y,w,d],i)=>`<i class="kr${i%2?' y':''}" style="--x:${x}%;--y:${y}%;--w:${w}px;--d:${d}s"></i>`).join('')}
};
const PRESETS=['美咲','ひだまり','陽翔','さくらんぼ坂ひだまり','美咲＋海翔','陽翔＋七海'];
const q=new URLSearchParams(location.search);
const S={v:1,b:0,n:'美咲',k:'3',rm:null,embed:q.get('embed')==='1'};
if(q.has('v'))S.v=Math.max(0,Math.min(6,+q.get('v')||0));if(q.has('b'))S.b=Math.max(0,Math.min(6,+q.get('b')||0));if(q.get('n'))S.n=q.get('n').slice(0,30);
if(q.has('k')&&['3','real','0'].includes(q.get('k')))S.k=q.get('k');if(q.has('rm'))S.rm=q.get('rm')==='1';
if(S.embed)document.documentElement.classList.add('embed');
/* reduced motion: the OS setting, or the panel's switch; the app reads it through this object (DB hook) */
const mq=matchMedia('(prefers-reduced-motion: reduce)');
window.__rmq={get matches(){return S.rm??mq.matches},addEventListener(){}};
const setRM=()=>document.documentElement.classList.toggle('rm',window.__rmq.matches);setRM();mq.addEventListener('change',setRM);
/* timeline marks (ms after 「つくる」), shown in the panel and read by the QA script */
let t0=0,marks={},hideT=0;
const mark=k=>{if(!(k in marks))marks[k]=Math.round(performance.now()-t0);showTL()};
const showTL=()=>{const e=$('dbtl');if(!e||!t0)return;const m=marks,f=x=>(x/1000).toFixed(1)+'秒',P=[];
  if('out' in m)P.push(`つくる演出 <b>${f(m.out)}</b>`);if('mkgone' in m)P.push(`幕が消える <b>${f(m.mkgone)}</b>`);if('badge' in m)P.push(`バッジ <b>${f(m.badge)}</b>`);if('gone' in m)P.push(`バッジが消える <b>${f(m.gone)}</b>`);
  e.innerHTML=P.length?`案${S.v}「${V[S.v].name}」：`+P.join(' → '):'つくっています…'};
const DB=window.DB={V,S,marks:()=>marks,
  k:nn=>S.k==='real'?nn:+S.k,
  clear(){const l=$('dbl');if(l){l.hidden=true;l.innerHTML=''}clearTimeout(hideT)},
  /* called by the app at the moment its own badge would appear; returns true when a new variant took over */
  show(name,nn,alive){mark('badge');const qa=window.__qa||{};
    if(S.v===0){if(qa.freezeBadge)queueMicrotask(()=>freeze($('done')));return false}
    const l=$('dbl'),v=V[S.v];l.innerHTML='';void l.offsetWidth;
    const L=Array.from(`「${name}」`).length;
    l.innerHTML=v.html(name,nn)+`<div class="fx" aria-hidden="true">${v.fx&&!window.__rmq.matches?FX[v.fx]():''}</div>`;
    l.querySelectorAll('.nm').forEach(e=>e.style.setProperty('--L',L));l.hidden=false;
    if(qa.freezeBadge)freeze(l);
    clearTimeout(hideT);hideT=setTimeout(function hide(){if(window.__qa&&window.__qa.hold){hideT=setTimeout(hide,200);return}if(alive()){l.hidden=true;l.innerHTML='';mark('gone')}},2700);return true}};
function freeze(root){root.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=0});window.__qa.frozen=true}
/* the whole sequence for the current name: the same as typing it into the form and pressing 「まちをつくる」 */
function names(){const p=S.n.split(/[＋+]/).map(s=>s.trim()).filter(Boolean);return p.length?p.slice(0,2):['美咲']}
function replay(){const A=window.__app;if(!A||(!A.R3.ready&&performance.now()<20000)){setTimeout(replay,200);return}
  DB.clear();marks={};t0=performance.now();showTL();const [a,b]=names(),two=!!b;
  $(two?'m2':'m1').click();
  $('n1').value=a;$('b1').value='2000-05-01';$('b1m').value='5';
  if(two){$('n2').value=b;$('b2').value='2000-08-01';$('b2m').value='8'}
  $('n1').dispatchEvent(new Event('input'));
  if(!S.embed){const f=$('fig').getBoundingClientRect();if(f.top<0||f.bottom>innerHeight)$('fig').scrollIntoView({block:'nearest'})}
  t0=performance.now();A.go();save()}
window.__replay=replay;
/* watch the curtain (#mk) and the app's own badge (#done) to fill in the timeline */
function watch(){const mk=$('mk'),dn=$('done');
  new MutationObserver(()=>{if(!t0)return;if(mk.classList.contains('out'))mark('out');if(mk.hidden&&'out' in marks)mark('mkgone')}).observe(mk,{attributes:true,attributeFilter:['class','hidden']});
  new MutationObserver(()=>{if(dn.hidden&&'badge' in marks&&S.v===0)mark('gone')}).observe(dn,{attributes:true,attributeFilter:['hidden']})}
function save(){if(S.embed)return;const p=new URLSearchParams({v:S.v,b:S.b,n:S.n,k:S.k});if(S.rm!==null)p.set('rm',S.rm?1:0);history.replaceState(null,'','?'+p);
  const c=$('dbcmp');if(c)c.href='compare.html?'+new URLSearchParams({a:S.b,b:S.v,n:S.n,k:S.k})}
function ui(){const bv=$('dbv');if(!bv)return;
  bv.innerHTML=V.map((v,i)=>`<button type="button" data-v="${i}" aria-pressed="${i===S.v}"${i===S.b&&i!==S.v?' class="ab"':''}><em>${i}</em>${v.name}</button>`).join('');
  $('dbb').innerHTML=V.map((v,i)=>`<option value="${i}"${i===S.b?' selected':''}>${i} ${v.name}</option>`).join('');
  $('dbn').value=S.n;$('dbk').value=S.k;$('dbrm').checked=window.__rmq.matches;save()}
function init(){watch();
  if(!S.embed){
    $('dbpre').innerHTML=PRESETS.map(t=>`<button type="button">${t}</button>`).join('');
    $('dbv').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;S.v=+b.dataset.v;ui();replay()});
    $('dbpre').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;S.n=b.textContent;ui();replay()});
    $('dbn').addEventListener('change',e=>{S.n=e.target.value.trim()||'美咲';ui()});
    $('dbn').addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.isComposing&&e.keyCode!==229){e.preventDefault();S.n=e.target.value.trim()||'美咲';ui();replay()}});
    $('dbk').addEventListener('change',e=>{S.k=e.target.value;save()});
    $('dbrm').addEventListener('change',e=>{S.rm=e.target.checked;setRM();save()});
    $('dbb').addEventListener('change',e=>{S.b=+e.target.value;ui()});
    $('dbab').addEventListener('click',()=>{[S.v,S.b]=[S.b,S.v];ui();replay()});
    $('dbgo').addEventListener('click',replay);ui()}
  /* 並べて見る: the parent page drives both copies */
  addEventListener('message',e=>{const d=e.data;if(!d||d.type!=='db')return;if('v' in d)S.v=d.v;if('n' in d)S.n=d.n;if('k' in d)S.k=d.k;if('rm' in d){S.rm=d.rm;setRM()}if(d.play)replay()});
  if(q.get('auto')==='1'){const go=()=>{const A=window.__app;if(!A||!A.R3.ready){setTimeout(go,150);return}replay()};go()}
  if(S.embed&&parent!==window){(function rd(){const A=window.__app;if(!A||!A.R3.ready){setTimeout(rd,150);return}parent.postMessage({type:'db-ready'},'*')})();new ResizeObserver(()=>parent.postMessage({type:'db-h',h:Math.ceil($('fig').getBoundingClientRect().height)},'*')).observe($('fig'))}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();

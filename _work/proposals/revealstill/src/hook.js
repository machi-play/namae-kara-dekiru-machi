/* [revealstill] comparison hook (this page only): the parent page picks the town and the view by this frame's hash,
   e.g. #n=蓮夏&b=1993-02-19&tm=夜&f=-4.5,0.4,-3,0.8,0.55,2.2&o=10000 (f: look at x,y,z of the town from bearing az, elevation el, distance d; f=lm,az,el,d: at the landmark; none = whole town),
   and plays the reveal by message: {rv:'play',spd} (spd 1 = as in the app), {rv:'hold',t} (stopped at t seconds), {rv:'end'} (the finished town) */
{const P=()=>{const o={};location.hash.slice(1).split('&').forEach(kv=>{const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};let ST=P();
  /* o=10110: the optional parts on the live card (lmground, lmbase, mtforest, signals, barricade), applied when the town is built; only the live page has them */
  const setO=()=>{const R=window.__RVS=window.__RVS||{};['lmground','lmbase','mtforest','signals','barricade'].forEach((k,i)=>R[k]=(ST.o||'')[i]==='1'?1:0)};setO();
  const f0=$('fig');if(f0)f0.scrollIntoView=function(){};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k===ST.lm);if(e){T.A={...T.A,lm:e};T.lm2=null}if(ST.sc){T.season=ST.sc}if(ST.tm){T.time=ST.tm}return T};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();
    if(!ST.f){R3.fitAll();return}let F=ST.f.split(',');if(F[0]==='lm'){/* the landmark's middle */const L=town.lay,cs=L.all.filter(c=>c.o&&c.o.k==='lm'),m=cs.reduce((a,c)=>[a[0]+c.i,a[1]+c.e,a[2]+c.j],[0,0,0]).map(v=>v/cs.length);F=[m[0]-L.N/2+.5,m[1]*.3,m[2]-L.N/2+.5,...F.slice(1)]}const [x,y,z,az,el,d]=F.map(Number);world.updateMatrixWorld(true);
    const t=new THREE.Vector3(x,y,z),p=t.clone().add(new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d)),sc=world.getWorldScale(new THREE.Vector3()).x;
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,d*sc*.9);R3.setPose({p:world.localToWorld(p),t:world.localToWorld(t)});window.__rsLock=true};
  const rebuild=()=>{$('n1').value=ST.n;$('b1').value=ST.b||'2000-05-01';syncMD();go();wait()};
  const wait=()=>{let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay&&!R3.dbg().RV()){clearInterval(w);camTo();window.__rsReady=1}},100)};
  addEventListener('hashchange',()=>{const o=P(),same=['lm','n','b','sc','tm','o'].every(k=>o[k]===ST[k]);ST=o;setO();same?camTo():rebuild()});
  addEventListener('message',e=>{const m=e.data;if(!m||!m.rv||!window.__R3||R3.busy)return;
    if(m.rv==='play')R3.replay(null,m.spd||1);else if(m.rv==='hold')R3.replay(m.t,1);else if(m.rv==='end'){window.__rvHold=null;R3.rvStop()}});
  $('n1').value=ST.n||'蓮夏';$('b1').value=ST.b||'2000-05-01';syncMD();setMode('one');update();go();wait()}

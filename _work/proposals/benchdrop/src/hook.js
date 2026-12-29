/* [benchdrop] comparison hook (this page only): the parent page picks the town and the view by this frame's hash,
   e.g. #n=郎悠&b=2000-10-01&lm=park&f=2.9,0.31,-4.9,0.6,0.6,2.5 (f: look at x,y,z from bearing, elevation, distance; f=lm,az,el,d: at the landmark),
   and replays the reveal by message {rv:'play'}. The opening screen is left out */
{const P=()=>{const o={};location.hash.slice(1).split('&').forEach(kv=>{const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};let ST=P();
  const op=$('opw');if(op){op.remove();document.querySelectorAll('[inert]').forEach(e=>e.inert=false)}
  const f0=$('fig');if(f0)f0.scrollIntoView=function(){};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k===ST.lm);if(e){T.A={...T.A,lm:e};T.lm2=null}return T};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.bdPose)return;if(!ST.f){R3.bdPose(null);return}let F=ST.f.split(',');
    if(F[0]==='lm'){const L=town.lay,cs=L.all.filter(c=>c.o&&c.o.k==='lm'),m=cs.reduce((a,c)=>[a[0]+c.i,a[1]+c.e,a[2]+c.j],[0,0,0]).map(v=>v/cs.length);F=[m[0]-L.N/2+.5,m[1]*.3,m[2]-L.N/2+.5,...F.slice(1)]}
    R3.bdPose(F.map(Number))};
  const ready=()=>window.__R3&&!R3.busy&&town&&town.lay;
  const wait=()=>{let n=0;const w=setInterval(()=>{if(++n>1200){clearInterval(w);return}if(ready()){clearInterval(w);camTo()}},50)};
  const rebuild=()=>{$('n1').value=ST.n||'郎悠';$('b1').value=ST.b||'2000-10-01';syncMD();setMode('one');update();go();wait()};
  addEventListener('hashchange',()=>{const o=P(),same=['lm','n','b'].every(k=>o[k]===ST[k]);ST=o;same?camTo():rebuild()});
  addEventListener('message',e=>{const m=e.data;if(m&&m.rv==='play'&&ready()){camTo();R3.bdReplay()}});
  rebuild()}

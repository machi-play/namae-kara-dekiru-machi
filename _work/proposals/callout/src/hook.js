/* [callout] comparison hook (this test page only): the parent page picks the town by this frame's hash, e.g. #n=悠太&b=2000-04-01 (two people: &n2=..&b2=..);
   the opening is closed and the town is made through the app's own button, with its show, reveal and 「できました」 */
{const P=()=>{const o={};location.hash.slice(1).split('&').forEach(kv=>{const [k,v]=kv.split('=');if(k)o[k]=decodeURIComponent(v||'')});return o};
  window.__R3=R3;window.__tw=()=>town;window.__lb=()=>window.__lab;window.__mkT=(n,b,n2,b2)=>{const T=makeTown(n2?'two':'one',n,b,n2,b2);T.lay=layout(T);const lab=labFor(T);return {name:T.name,ter:T.ter,time:T.time,season:T.season,hits:T.hits.filter(h=>lab(h)!==null).map(h=>h.src+'→'+lab(h))}};
  const f0=$('fig');if(f0)f0.scrollIntoView=function(){};
  const run=()=>{const o=P();if(!R3.ready||!R3.reveal){setTimeout(run,100);return}
    if(!R3.__w){R3.__w=1;const rv=R3.reveal;R3.reveal=d=>{const f=()=>rv(()=>{window.__coT=performance.now();d&&d()});/* a capture may hold the reveal until its clock is set (&hold=1) */if(window.__hold){window.__held=f}else f()}}
    window.__rvSpd=+o.rv||1;window.__hold=o.hold==='1';window.__held=null;window.__coT=0;$('octa')&&$('octa').click();setMode(o.n2?'two':'one');$('n1').value=o.n||'悠太';$('b1').value=o.b||'2000-04-01';$('n2').value=o.n2||'';$('b2').value=o.b2||'';syncMD();update();go()};
  addEventListener('hashchange',run);run()}

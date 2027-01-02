const {chromium}=require('playwright'),fs=require('fs');const d=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///tmp/claude-0/s/639608065090/scratchpad/tunepage/index.html');await p.waitForFunction(()=>window.__ready&&TOWNS.every(T=>T.im.complete));
await p.evaluate(()=>{window.px=async u=>{const im=new Image();im.src=u;await im.decode();const v=document.createElement('canvas');v.width=1080;v.height=1350;const g=v.getContext('2d');g.drawImage(im,0,0);return g.getImageData(0,0,1080,1350).data};
 window.st=(A,B,y0,y1)=>{let mx=0,sum=0,n=0,big=0;for(let y=y0;y<y1;y++)for(let x=0;x<1080;x++){const i=(y*1080+x)*4;const d=Math.max(Math.abs(A[i]-B[i]),Math.abs(A[i+1]-B[i+1]),Math.abs(A[i+2]-B[i+2]));if(d>mx)mx=d;sum+=d;n++;if(d>8)big++}return `max ${mx} mean ${(sum/n).toFixed(3)} >8: ${(100*big/n).toFixed(3)}%`}});
const tags=await p.evaluate(()=>TOWNS.map(T=>T.tag));
for(let ti=0;ti<tags.length;ti++){const t=tags[ti];if(!fs.existsSync(`tu_${t}_full.png`)){console.log('missing',t);continue}
 const r=await p.evaluate(async({ti,full,pre,low,birds})=>{const T=TOWNS[ti];T.im=new Image();T.im.src=low;await T.im.decode();T.birds=T.birds&&birds;ST[1].sky=.96;ST[1].mk=.57;__tune.set(1,ti);const F=await px(full),P=await px(pre);
  await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));__tune.draw();const A=cx.getImageData(0,0,1080,1350).data;const out=document.getElementById('out').textContent;
  skyBack(cx,1080,1350,T,ST[1],KONST[1]);title(cx,1080,T,ST[1],KONST[1]);const A2=cx.getImageData(0,0,1080,1350).data;
  return {out,full:'title[0-430] '+st(A,F,0,430)+' | whole '+st(A,F,0,1350),pre:'sky+title, whole canvas '+st(A2,P,0,1350)}},{ti,full:d(`tu_${t}_full.png`),pre:d(`tu_${t}_pre.png`),low:d(`tu_${t}_low.png`),birds:JSON.parse(fs.readFileSync(`tu_${t}.json`)).birds});
 if(!ti)console.log('page readout:',r.out);console.log(t,'app vs page:',r.full,'||',r.pre)}
for(const t of ['asa','yuu','yoru','yuki']){if(!fs.existsSync(`tu_${t}_pre.png`)||!fs.existsSync(`tb_${t}_pre.png`)){console.log('missing',t);continue}
 const j=JSON.parse(fs.readFileSync(`tu_${t}.json`)).info;console.log(t,j.name,j.time,j.season,j.fx.join(','),'patched vs unpatched:',await p.evaluate(async({a,b,c,e})=>{const A=await px(a),B=await px(b),C=await px(c),E=await px(e);return 'sky+title (before the island) '+st(A,B,0,1350)+' | finished picture y<400 '+st(C,E,0,400)+' | whole '+st(C,E,0,1350)},{a:d(`tu_${t}_pre.png`),b:d(`tb_${t}_pre.png`),c:d(`tu_${t}_full.png`),e:d(`tb_${t}_full.png`)}))}
console.log('errors',errs.length);await b.close()})();

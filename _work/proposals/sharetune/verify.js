const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
const reqs=[];p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url()))reqs.push(r.url())});
await p.goto('file:///tmp/claude-0/s/639608065090/scratchpad/tunepage/index.html');await p.waitForFunction(()=>window.__ready&&TOWNS.every(T=>T.im.complete));
const tags=await p.evaluate(()=>TOWNS.map(T=>T.tag));
for(let ti=0;ti<tags.length;ti++)for(const s of [1,2]){for(const kind of ['full','pre']){const f=`t${s}_${tags[ti]}_${kind}.png`;if(!fs.existsSync(f)){console.log('missing',f);continue}
 const ref='data:image/png;base64,'+fs.readFileSync(f).toString('base64');
 const own=process.env.OWN&&fs.existsSync(`t${s}_${tags[ti]}_low.png`)?'data:image/png;base64,'+fs.readFileSync(`t${s}_${tags[ti]}_low.png`).toString('base64'):null;
 const ob=own?JSON.parse(fs.readFileSync(`t${s}_${tags[ti]}.json`)).birds:null;
 const r=await p.evaluate(async({s,ti,ref,kind,own,ob})=>{if(own){const T=TOWNS[ti];T.birds0=T.birds0||T.birds;T.birds=T.birds&&ob;T.im0=T.im0||T.im;T.im=new Image();T.im.src=own;await T.im.decode()}else if(TOWNS[ti].im0){TOWNS[ti].im=TOWNS[ti].im0;TOWNS[ti].birds=TOWNS[ti].birds0}__tune.set(s,ti);
  const im=new Image();im.src=ref;await im.decode();const v=document.createElement('canvas');v.width=1080;v.height=1350;const g=v.getContext('2d');g.drawImage(im,0,0);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));__tune.draw();if(kind==='pre'){const T=TOWNS[ti];skyBack(cx,1080,1350,T,ST[s],KONST[s]);title(cx,1080,T,ST[s],KONST[s])}
  const A=cx.getImageData(0,0,1080,1350).data,B=g.getImageData(0,0,1080,1350).data;const st=(y0,y1)=>{let mx=0,sum=0,n=0,big=0;for(let y=y0;y<y1;y++)for(let x=0;x<1080;x++){const i=(y*1080+x)*4;const d=Math.max(Math.abs(A[i]-B[i]),Math.abs(A[i+1]-B[i+1]),Math.abs(A[i+2]-B[i+2]));if(d>mx)mx=d;sum+=d;n++;if(d>8)big++}return `max ${mx} mean ${(sum/n).toFixed(3)} >8: ${(100*big/n).toFixed(3)}%`};
  return {title:st(0,430),all:st(0,1350)}},{s,ti,ref,kind,own,ob});
 console.log(`形${s} ${tags[ti]} ${kind}: title[0-430] ${r.title} | whole ${r.all}`);
 if(kind==='full')fs.writeFileSync(`page_${s}_${tags[ti]}.png`,Buffer.from((await p.evaluate(()=>cv.toDataURL())).split(',')[1],'base64'))}}
console.log('errors',errs.length,errs.slice(0,5),'outside requests',reqs.length,reqs.slice(0,3));await b.close()})();

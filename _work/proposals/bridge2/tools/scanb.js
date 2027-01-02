// node scanb.js app.html out.json : layouts only; list towns with road bridges (runs, lengths, terrain)
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,OUT]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__scanT,null,{timeout:90000});
 const res=await p.evaluate(()=>{const K='川動大山海空花月星雪風光美優香奈太郎一二小明陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直';const out=[];
  const names=['川','大川','動','小川','川口','動物'];for(const a of K)names.push(a+'川');for(const a of K)names.push('川'+a);for(const a of K)names.push(a+'動');
  for(const n of names)for(const bd of ['2000-01-15','1990-05-10','1985-08-20','2010-12-05']){try{const T=window.__scanT(n,bd);const L=T.lay;const br=L.all.filter(c=>c.t==='bridge');if(!br.length)continue;
    const runs=new Set();br.forEach(c=>{const s=[];let a=c;const d=c.dir==='i'?[1,0]:[0,1];while(L.C[a.i-d[0]]?.[a.j-d[1]]?.t==='bridge')a=L.C[a.i-d[0]][a.j-d[1]];let k=0;for(let q=a;q&&q.t==='bridge';q=L.C[q.i+d[0]]?.[q.j+d[1]])k++;runs.add(a.i+','+a.j+','+c.dir+','+k)});
    out.push({n,bd,ter:T.ter,season:T.season,time:T.time,runs:[...runs],lamps:L.all.filter(c=>c.o?.k==='lamp').length})}catch(e){out.push({n,bd,err:e.message})}}
  return out});
 fs.writeFileSync(OUT,JSON.stringify(res));console.log(res.length);await b.close()})();

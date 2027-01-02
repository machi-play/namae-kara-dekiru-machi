// node nlay.js app.html out.json towns.txt : the app's layout() without a browser (the module's generator part, cut before the 3D renderer; DOM stubbed)
const fs=require('fs');const [SRC,OUT,TF]=process.argv.slice(2);const h=fs.readFileSync(SRC,'utf8');
const a=h.indexOf('<script type="module">')+22,b=h.indexOf('</script>',a);let m=h.slice(a,b);const cut=m.indexOf('/* ---------- 3D renderer');if(cut<0)throw 'cut';
const P=()=>new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':k==='length'?0:k===Symbol.iterator?function*(){}:P(),apply:()=>P(),construct:()=>P(),set:()=>true});
for(const k of ['document','window','localStorage','sessionStorage','navigator','matchMedia','requestAnimationFrame','addEventListener','location','history','getComputedStyle','innerWidth','innerHeight','devicePixelRatio','Image','FontFace','performance0'])globalThis[k]=P();
globalThis.fetch=()=>new Promise(()=>{});
const MAP=`const __L=(n,b)=>{const t=makeTown('one',n,b);const L=layout(t);const g=[];for(let j=0;j<L.N;j++){let r='';for(let i=0;i<L.N;i++){const c=L.C[i][j];let ch='.';if(c.t==='road'||c.t==='bridge')ch=c.lane?'l':'#';else if(isW(c))ch='~';else if(c.o?.k==='lm')ch='M';else if(c.o?.k==='b')ch=c.o.apt?'A':'H';else if(c.use)ch={pk:'P',park:'K',bike:'b',bus:'s',hok:'h',shed:'d',gnd:'G',veg:'v'}[c.use.k]||'u';else if(c.t==='field')ch='f';else if(c.grv)ch='g';else if(c.o?.k==='t')ch='t';else if(c.flw||c.fld)ch='*';else if(c.pond)ch='o';else if(c.t!=='grass')ch='x';else if(c.clear)ch=',';else if(c.fore||c.fst||c.lkp||c.tana||c.sandFore||c.fallc||c.wet||c.bsn||c.railCut||c.rail)ch=';';else if(c.e>=3)ch='^';r+=ch}g.push(r)}return {name:n,b,ter:t.ter,season:t.season,lm:t.A.lm.k,lm2:t.lm2&&t.lm2.k,fx:[...t.fx],N:L.N,g,e:L.C[0].map((_,j)=>L.C.map(r=>Math.min(9,r[j].e)).join(''))}};globalThis.__L=__L;`;
const code=m.slice(0,cut)+'\n'+MAP+'\n}';
try{new Function(code)()}catch(e){console.log('module part threw:',e.message)}
const TW=fs.readFileSync(TF,'utf8').split('\n').filter(Boolean);const out=[];
for(const t of TW){const [n,d]=t.split('|');try{out.push(globalThis.__L(n,d))}catch(e){out.push({name:n,b:d,err:e.message})}}
fs.writeFileSync(OUT,JSON.stringify(out));console.log('ok',out.length,out.filter(o=>o.err).length);

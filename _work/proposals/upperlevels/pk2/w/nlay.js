// node nlay.js app.html jobs.json out.json : run makeTown+layout in node (lines of the first module up to `const R3=`), DOM stubbed
const fs=require('fs'),vm=require('vm');const [SRC,JOBS,OUT]=process.argv.slice(2);
const L=fs.readFileSync(SRC,'utf8').split('\n');const s0=L.findIndex(l=>l.startsWith('<script type="module">'));const s1=L.findIndex((l,i)=>i>s0&&l.startsWith('const R3={'));
let code=L.slice(s0+1,s1).join('\n');
const stub=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':k==='then'?undefined:stub,apply:()=>stub,construct:()=>stub,set:()=>true});
const ctx={console,Math,JSON,Date,Set,Map,Array,Object,String,Number,Error,Promise,Symbol,Intl,document:stub,window:stub,localStorage:{getItem:()=>null,setItem(){}},navigator:{userAgent:''},location:{hash:'',search:''},matchMedia:()=>({matches:false,addEventListener(){}}),addEventListener(){},setTimeout(){},requestAnimationFrame(){},performance:{now:()=>0},innerWidth:1000,innerHeight:800,devicePixelRatio:1};
vm.createContext(ctx);
code+=`\n;globalThis.__lay=(n,b,O={})=>{const town=makeTown(O.mode||'one',n,b,O.n2,O.b2);if(O.ter)town.ter=O.ter;if(O.time)town.time=O.time;(O.fx||[]).forEach(f=>town.fx.add(f));const L=layout(town);
 return {name:town.name,ter:town.ter,N:L.N,cells:L.all.map(c=>[c.i,c.j,c.e,c.t,c.o?c.o.k:'',c.o&&c.o.k==='b'?(c.o.apt?'a':'h'):'',c.clear?1:0,c.rail?1:0,c.pond||c.bsn?1:0,c.flw?1:0])}};
}`;
vm.runInContext(code,ctx,{filename:'app.js'});
const res={};for(const j of JSON.parse(fs.readFileSync(JOBS,'utf8')))res[j.tag]=ctx.__lay(j.n,j.b,j.o||{});res.__errs=[];fs.writeFileSync(OUT,JSON.stringify(res));console.log('ok',Object.keys(res).length)

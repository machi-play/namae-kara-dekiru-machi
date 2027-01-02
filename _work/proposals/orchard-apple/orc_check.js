// node orc_check.js [names...] : numeric checks for every variant x season on the orchard cells
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const names=process.argv.slice(2).length?process.argv.slice(2):['果林'];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:800,height:500}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const nm of names)for(const v of (process.env.VS||'0,1,2,3,4,5,6').split(',').map(Number))for(const s of ['春','夏','秋','冬']){
await p.goto(`file:///home/user/proposals/orchard-apple/index.html?v=${v}&s=${encodeURIComponent(s)}&n=${encodeURIComponent(nm)}`);
await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__orcCells,null,{timeout:90000});await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const {THREE}=window.__R3.dbg(),R=window.__orcRec,out={parts:R.length,tris:0,verts:0,bounds:0,gnd:0,gndMax:0,float:0,zf:0,ex:[]};
  const P=R.map(o=>{o.g.computeBoundingBox();return {...o,bb:o.g.boundingBox}});P.forEach(o=>{out.verts+=o.g.attributes.position.count;out.tris+=(o.g.index?o.g.index.count:o.g.attributes.position.count)/3});
  const turf=P.filter(o=>o.base==='terr'&&o.g.parameters&&o.g.parameters.height===.012);
  const surf=(x,z,cell)=>{let y=cell[2];turf.forEach(t=>{if(t.cell===cell&&x>=t.bb.min.x-1e-6&&x<=t.bb.max.x+1e-6&&z>=t.bb.min.z-1e-6&&z<=t.bb.max.z+1e-6)y=Math.max(y,t.bb.max.y)});return y};
  P.forEach(o=>{const [x0,z0]=o.cell;if(o.bb.min.x<x0-.5-1e-4||o.bb.max.x>x0+.5+1e-4||o.bb.min.z<z0-.5-1e-4||o.bb.max.z>z0+.5+1e-4){out.bounds++;if(out.ex.length<6)out.ex.push(['bnd',o.c,o.bb.min.toArray().map(v=>+v.toFixed(3)),o.bb.max.toArray().map(v=>+v.toFixed(3)),x0,z0])}
    if(typeof o.base==='number'){const cx=(o.bb.min.x+o.bb.max.x)/2,cz=(o.bb.min.z+o.bb.max.z)/2,sy=surf(cx,cz,o.cell),d=o.bb.min.y-sy;
      /* a stacked crate stands on the crate below: its support is that crate's top */const st=P.find(q=>q!==o&&q.c===o.c&&Math.abs(q.bb.max.y-o.bb.min.y)<1e-4&&Math.abs((q.bb.min.x+q.bb.max.x)/2-cx)<.01);
      const dd=st?0:d;out.gndMax=Math.max(out.gndMax,Math.abs(dd));if(Math.abs(dd)>.006){out.gnd++;if(out.ex.length<10)out.ex.push(['gnd',o.c,+o.bb.min.y.toFixed(4),+sy.toFixed(4)])}}});
  /* every part that is not on the ground touches another part */
  const ix=(a,b,e)=>a.min.x<=b.max.x+e&&a.max.x>=b.min.x-e&&a.min.y<=b.max.y+e&&a.max.y>=b.min.y-e&&a.min.z<=b.max.z+e&&a.max.z>=b.min.z-e;
  P.forEach((o,i)=>{if(o.base!==null&&o.base!==undefined)return;if((window.__OV|0)===0)return;if(!P.some((q,j)=>j!==i&&ix(o.bb,q.bb,.002))){out.float++;if(out.ex.length<12)out.ex.push(['float',o.c,o.bb.min.toArray().map(v=>+v.toFixed(3))])}});
  /* coplanar same-facing overlapping faces of axis-aligned boxes with different colours */
  const F=[];P.forEach(o=>{if(o.g.type!=='BoxGeometry')return;const pr=o.g.parameters,d=[o.bb.max.x-o.bb.min.x,o.bb.max.y-o.bb.min.y,o.bb.max.z-o.bb.min.z].sort(),e=[pr.width,pr.height,pr.depth].sort();if(d.some((v,k)=>Math.abs(v-e[k])>1e-5))return;
    [['x',-1],['x',1],['y',-1],['y',1],['z',-1],['z',1]].forEach(([ax,sg])=>{const o2=['x','y','z'].filter(a=>a!==ax);F.push({o,ax,sg,v:sg>0?o.bb.max[ax]:o.bb.min[ax],a0:o.bb.min[o2[0]],a1:o.bb.max[o2[0]],b0:o.bb.min[o2[1]],b1:o.bb.max[o2[1]]})})});
  for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){const A=F[i],B=F[j];if(A.o===B.o||A.o.c===B.o.c||A.ax!==B.ax||A.sg!==B.sg||Math.abs(A.v-B.v)>2e-4)continue;
    if(Math.min(A.a1,B.a1)-Math.max(A.a0,B.a0)>1e-4&&Math.min(A.b1,B.b1)-Math.max(A.b0,B.b0)>1e-4){out.zf++;if(out.ex.length<14)out.ex.push(['zf',A.ax+A.sg,+A.v.toFixed(4),A.o.c,B.o.c])}}
  /* against the cell's own ground plate (top at ty): a part's upward face lying on it */
  P.forEach(o=>{if(Math.abs(o.bb.max.y-o.cell[2])<2e-4&&o.g.type==='BoxGeometry'){out.zf++;out.ex.push(['zfg',o.c])}});
  /* 7..9: a visitor's head / hat inside a leaf mass, and any tree part inside the farm stand, sign or banners */
  out.poke=0;out.stand=0;const isLump=o=>(o.c==='#ffffff'&&o.g.attributes.position.count===240)||o.c==='inst-leaf';
  const heads=P.filter(o=>['#f1c9a5','#e3c98a','#f0c23a','#f4f1ea'].includes(o.c)&&o.bb.min.y>o.cell[2]+.1),lumps=P.filter(isLump);
  heads.forEach(h=>{if(lumps.some(l=>ix(h.bb,l.bb,0)&&l.g.attributes.position.array.some((v,i,a)=>i%3===0&&a[i]>=h.bb.min.x&&a[i]<=h.bb.max.x&&a[i+1]>=h.bb.min.y&&a[i+1]<=h.bb.max.y&&a[i+2]>=h.bb.min.z&&a[i+2]<=h.bb.max.z))){out.poke++;if(out.ex.length<16)out.ex.push(['poke',h.c])}});
  const ST=P.filter(o=>['#a9784a','#8a4b3a','#c99a62','#9a9387','#f4ead8','#7a5a3a','#e9e4da'].includes(o.c)||(['#d9412b','#e8a33a'].includes(o.c)&&o.g.type==='BoxGeometry')),TR=P.filter(o=>isLump(o)||o.c==='#7a5236'||o.c==='#6b5446'||o.c==='#b8a27a');
  TR.forEach(t=>{if(ST.some(s=>s.cell===t.cell&&ix(t.bb,s.bb,0)&&t.g.attributes.position.array.some((v,i,a)=>i%3===0&&a[i]>=s.bb.min.x&&a[i]<=s.bb.max.x&&a[i+1]>=s.bb.min.y&&a[i+1]<=s.bb.max.y&&a[i+2]>=s.bb.min.z&&a[i+2]<=s.bb.max.z))){out.stand++;if(out.ex.length<18)out.ex.push(['stand',t.c])}});
  out.cells=window.__orcCells.length;out.parts=P.length;return out});
console.log(nm,v,s,JSON.stringify(r))}
console.log('errs',errs.slice(0,5).join('\n'));await b.close()})();

// node coplanar.js base lines(comma) -> prints JSON list of coplanar part pairs touching parts whose stack includes any of lines
const G=require('/tmp/claude-0/s/053378638906/scratchpad/pen_all/tools/geo.js');const fs=require('fs');
function run(base,lines){const {J,F}=G.load(base);const TD=G.triData(F),N=TD.N;const LS=new Set(lines);
 const P=J.meta.map((m,i)=>{const p={...m,id:i};G.partInfo(p,F,TD);const st=m.ist||m.st;p.siteC=G.siteC(st);p.sl=G.fr(st).map(f=>f.l);p.hot=p.sl.some(l=>LS.has(l));p.skip=m.nt===0||(m.tr&&m.op<0.99);return p});
 const COS=Math.cos(0.5*Math.PI/180),e=0.002;const out=[];
 const hot=P.filter(p=>p.hot&&!p.skip);
 for(const a of hot)for(const b of P){if(b===a||b.skip||(b.hot&&b.id<a.id))continue;if(b.bb[0]>a.bb[3]+e||a.bb[0]>b.bb[3]+e||b.bb[1]>a.bb[4]+e||a.bb[1]>b.bb[4]+e||b.bb[2]>a.bb[5]+e||a.bb[2]>b.bb[5]+e)continue;
  let area=0;for(let x=a.t0;x<a.t0+a.nt;x++){for(let y=b.t0;y<b.t0+b.nt;y++){const dt=N[x*4]*N[y*4]+N[x*4+1]*N[y*4+1]+N[x*4+2]*N[y*4+2];if(dt<COS)continue;
    // distance of y's vertices to x's plane
    let ok=true;for(let k=0;k<3;k++){const s=N[x*4]*F[y*9+k*3]+N[x*4+1]*F[y*9+k*3+1]+N[x*4+2]*F[y*9+k*3+2]-N[x*4+3];if(Math.abs(s)>=0.002){ok=false;break}}if(!ok)continue;
    // overlap area via clip of x by prism over y
    const poly=G.clipPrism(F,N,x,y);if(poly.length<3)continue;let ax=0,ay=0,az=0;for(let i=1;i+1<poly.length;i++){const u=[poly[i][0]-poly[0][0],poly[i][1]-poly[0][1],poly[i][2]-poly[0][2]],v=[poly[i+1][0]-poly[0][0],poly[i+1][1]-poly[0][1],poly[i+1][2]-poly[0][2]];ax+=u[1]*v[2]-u[2]*v[1];ay+=u[2]*v[0]-u[0]*v[2];az+=u[0]*v[1]-u[1]*v[0]}area+=Math.hypot(ax,ay,az)/2;if(!a.ex)a.ex=[poly[0].map(v=>+v.toFixed(4)),[N[x*4],N[x*4+1],N[x*4+2]].map(v=>+v.toFixed(3))]}}
  if(area>1e-7)out.push({ca:a.c,cb:b.c,ga:a.gt,nta:a.nt,ntb:b.nt,a:a.siteC,b:b.siteC,area:+area.toExponential(2),bb:a.bb.map(v=>+v.toFixed(3)),ex:a.ex});a.ex=null}
 return out}
module.exports=run;if(require.main===module)console.log(JSON.stringify(run(process.argv[2],process.argv[3].split(',').map(Number))));

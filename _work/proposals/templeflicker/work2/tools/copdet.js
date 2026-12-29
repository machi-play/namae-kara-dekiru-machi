// node copdet.js base out.json : every same-facing coplanar triangle overlap (all parts), with its normal, overlap polygon bbox and the two parts' source sites
const G=require('/tmp/claude-0/s/053378638906/scratchpad/pen_all/tools/geo.js');const fs=require('fs');
const [base,out]=process.argv.slice(2);const {J,F}=G.load(base);const TD=G.triData(F),N=TD.N;
const P=J.meta.map((m,i)=>{const p={...m,id:i};G.partInfo(p,F,TD);const st=m.ist||m.st;p.siteC=G.siteC(st);p.skip=m.nt===0||(m.tr&&m.op<0.99);return p});
const COS=Math.cos(0.5*Math.PI/180),e=0.002;const R=[];
for(const a of P){if(a.skip)continue;for(const b of P){if(b.id<=a.id||b.skip)continue;if(b.bb[0]>a.bb[3]+e||a.bb[0]>b.bb[3]+e||b.bb[1]>a.bb[4]+e||a.bb[1]>b.bb[4]+e||b.bb[2]>a.bb[5]+e||a.bb[2]>b.bb[5]+e)continue;
 for(let x=a.t0;x<a.t0+a.nt;x++){const B=TD.BB;for(let y=b.t0;y<b.t0+b.nt;y++){if(B[y*6]>B[x*6+3]+e||B[x*6]>B[y*6+3]+e||B[y*6+1]>B[x*6+4]+e||B[x*6+1]>B[y*6+4]+e||B[y*6+2]>B[x*6+5]+e||B[x*6+2]>B[y*6+5]+e)continue;
  const dt=N[x*4]*N[y*4]+N[x*4+1]*N[y*4+1]+N[x*4+2]*N[y*4+2];if(dt<COS)continue;
  let ok=true;for(let k=0;k<3;k++){const s=N[x*4]*F[y*9+k*3]+N[x*4+1]*F[y*9+k*3+1]+N[x*4+2]*F[y*9+k*3+2]-N[x*4+3];if(Math.abs(s)>=0.002){ok=false;break}}if(!ok)continue;
  const poly=G.clipPrism(F,N,x,y);if(poly.length<3)continue;let ax=0,ay=0,az=0;for(let i=1;i+1<poly.length;i++){const u=[poly[i][0]-poly[0][0],poly[i][1]-poly[0][1],poly[i][2]-poly[0][2]],v=[poly[i+1][0]-poly[0][0],poly[i+1][1]-poly[0][1],poly[i+1][2]-poly[0][2]];ax+=u[1]*v[2]-u[2]*v[1];ay+=u[2]*v[0]-u[0]*v[2];az+=u[0]*v[1]-u[1]*v[0]}
  const ar=Math.hypot(ax,ay,az)/2;if(ar<1e-7)continue;const bb=[0,1,2].map(k=>Math.min(...poly.map(p=>p[k]))).concat([0,1,2].map(k=>Math.max(...poly.map(p=>p[k]))));
  R.push({a:a.siteC,b:b.siteC,ma:a.mi,mb:b.mi,n:[N[x*4],N[x*4+1],N[x*4+2]].map(v=>+v.toFixed(3)),ar:+ar.toExponential(2),bb:bb.map(v=>+v.toFixed(4))})}}}}
fs.writeFileSync(out,JSON.stringify(R));console.log(R.length);

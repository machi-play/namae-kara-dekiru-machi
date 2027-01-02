/* [heart2] heart geometry for the inner-heart variants and the check: the app's heart HS(s) (same four cubics) as a polygon, exact inward offsets, signed distance */
const HLIB=(S)=>{
  const bz=(p0,p1,p2,p3,t)=>{const u=1-t;return [u*u*u*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p3[0],u*u*u*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p3[1]]};
  const seg=(P,n)=>{/* arc-length spaced points of one cubic */const raw=[];for(let i=0;i<=2000;i++)raw.push(bz(...P,i/2000));const cum=[0];for(let i=1;i<raw.length;i++)cum.push(cum[i-1]+Math.hypot(raw[i][0]-raw[i-1][0],raw[i][1]-raw[i-1][1]));
    const L=cum[cum.length-1],out=[];let j=0;for(let k=0;k<=n;k++){const s=L*k/n;while(j<cum.length-2&&cum[j+1]<s)j++;const t=(s-cum[j])/Math.max(1e-12,cum[j+1]-cum[j]);out.push([raw[j][0]+(raw[j+1][0]-raw[j][0])*t,raw[j][1]+(raw[j+1][1]-raw[j][1])*t])}return out};
  const s=S,H=[...seg([[0,-.6*s],[-.15*s,-.45*s],[-.75*s,-.1*s],[-.6*s,.25*s]],220),...seg([[-.6*s,.25*s],[-.5*s,.55*s],[-.1*s,.6*s],[0,.3*s]],160).slice(1)];
  const mirror=L=>L.concat(L.slice(1,-1).reverse().map(p=>[-p[0],p[1]]));
  const cache=new Map();
  /* the base heart offset inward by d (exact for d below the lobes' radius): sharp tip clipped where the two sides meet, round join at the cleft */
  const off=d=>{const key=Math.round(d*1e5);if(cache.has(key))return cache.get(key);let R;
    if(d<=1e-7)R=mirror(H.map(p=>p.slice()));
    else{const n=H.length,Q=[];for(let i=0;i<n;i++){const a=H[Math.max(0,i-1)],b=H[Math.min(n-1,i+1)];let tx=b[0]-a[0],ty=b[1]-a[1];const l=Math.hypot(tx,ty);tx/=l;ty/=l;Q.push([H[i][0]+ty*d,H[i][1]-tx*d])}
      let k=Q.findIndex(p=>p[0]<0);const A=Q[k-1],B=Q[k],t=A[0]/(A[0]-B[0]),start=[0,A[1]+(B[1]-A[1])*t];
      const L=[start,...Q.slice(k)];const C=H[n-1],e=Q[n-1],a0=Math.atan2(e[1]-C[1],e[0]-C[0]),a1=-Math.PI/2;for(let q=1;q<=12;q++){const a=a0+(a1-a0)*q/12;L.push([C[0]+Math.cos(a)*d,C[1]+Math.sin(a)*d])}
      L[L.length-1][0]=0;R=mirror(L)}
    cache.set(key,R);return R};
  /* a heart scaled by k about (0,cy), offset inward by d */
  const poly=(d=0,k=1,cy=0)=>off(d/k).map(p=>[p[0]*k,cy+(p[1]-cy)*k]);
  const P0=off(0);
  const sd0=(x,y)=>{let m=1e9,c=false;for(let a=0,b=P0.length-1;a<P0.length;b=a++){const p=P0[a],q=P0[b];if((p[1]>y)!==(q[1]>y)&&x<(q[0]-p[0])*(y-p[1])/(q[1]-p[1])+p[0])c=!c;
      const ex=q[0]-p[0],ey=q[1]-p[1],t=Math.max(0,Math.min(1,((x-p[0])*ex+(y-p[1])*ey)/(ex*ex+ey*ey))),dx=x-p[0]-ex*t,dy=y-p[1]-ey*t,dd=dx*dx+dy*dy;if(dd<m)m=dd}
    return (c?1:-1)*Math.sqrt(m)};
  /* evenly spaced points (and tangents) along a closed polygon */
  const along=(P,step,phase=.5)=>{const cum=[0];for(let i=1;i<=P.length;i++){const a=P[i-1],b=P[i%P.length];cum.push(cum[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]))}const L=cum[P.length],n=Math.max(3,Math.round(L/step)),out=[];let j=0;
    for(let k=0;k<n;k++){const s=(k+phase)*L/n;while(cum[j+1]<s)j++;const a=P[j],b=P[(j+1)%P.length],t=(s-cum[j])/(cum[j+1]-cum[j]),l=Math.hypot(b[0]-a[0],b[1]-a[1]);out.push({x:a[0]+(b[0]-a[0])*t,y:a[1]+(b[1]-a[1])*t,tx:(b[0]-a[0])/l,ty:(b[1]-a[1])/l})}return {pts:out,L,sp:L/n}};
  return {poly,sd0,along,P0}};
/* the zones of the app's surround (shape coords x, y; local z = .04 - y): signed distance > 0 inside the zone */
window.__HZ=(()=>{const L=HLIB(1),sdS=s=>(x,y)=>s*L.sd0(x/s,y/s),flag=sdS(1.24),band=sdS(1.39),kerb=sdS(1.54);
  return {L,sdS,top:.104,/* flagstone top */
    walk:(x,y)=>Math.min(flag(x,y),band(x,y)-.079),/* on the flagstones and clear of the hedge band's planter (.15 wide, cap .158) */
    out:(x,y)=>Math.min(-kerb(x,y),.96-Math.abs(x),.96-Math.abs(.04-y))/* on the grass between the kerb and the lot's edge */}})();

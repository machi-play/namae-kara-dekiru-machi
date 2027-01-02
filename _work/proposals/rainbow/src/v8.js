      /* 水しぶきの小さな虹 (fixed): a small bow standing in the spray over the town's water (the sea or the river): the widest round clearing centred over water that holds only water,
         bare sand or bare low ground (a river's banks) and no building box, inside the island (nearer the first view's side when equal). It stands on the water, or on the bank
         when a foot lands on one (the higher), so its feet fade into the water or the bank and never sink under ground. A town with no such water gets 6 */
      const wet=c=>c.t==='sea'||c.t==='river',bare=c=>/^(sand|grass|field|plaza)$/.test(c.t)&&!c.o&&!MSET.has(c)&&topY(c)<WY+.35,dR=(x,z,d)=>Math.hypot(Math.max(WX(d.i)-x,0,x-WX(d.i)-1),Math.max(WX(d.j)-z,0,z-WX(d.j)-1));
      let P=null;L.all.forEach(c=>{if(!wet(c))return;const x=WX(c.i)+.5,z=WX(c.j)+.5;let r=Math.min(2.2,N/2-Math.abs(x),N/2-Math.abs(z));
        L.all.forEach(d=>{if(!wet(d)&&!bare(d))r=Math.min(r,dR(x,z,d)-.15)});COL.forEach(q=>{r=Math.min(r,Math.hypot(Math.max(q[0]-x,0,x-q[3]),Math.max(q[2]-z,0,z-q[5]))-.15)});
        const s=r+.05*(x+z)/N;if(r>=.5&&(!P||s>P.s))P={x,z,r,s}});
      if(P){const F=P.r*.95,f=F*Math.SQRT1_2;let y=WY;L.all.forEach(d=>{if(bare(d)&&Math.min(dR(P.x+f,P.z-f,d),dR(P.x-f,P.z+f,d))<.1)y=Math.max(y,topY(d))});const m=arc(F,F,Math.max(.1,F*.065),0,Math.PI,(x,y)=>ss(y,0,F*.3));m.renderOrder=2;fixd(m,P.x,y+.01,P.z)}else span()}

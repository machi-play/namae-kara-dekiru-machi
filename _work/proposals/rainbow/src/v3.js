      /* 水しぶきの小さな虹: a small bow standing in the spray over the town's water (the sea or the river): the widest round clearing over water whose ground holds only water or bare sand
         and no building box, inside the island (nearer the first view's side when equal); its feet fade into the water. A town with no such water has it over the widest bare ground (sand, plaza, field or lawn with nothing on it, off the mountain) */
      const wet=c=>c.t==='sea'||c.t==='river',dry=c=>(c.t==='sand'||c.t==='plaza'||c.t==='field'||c.t==='grass')&&!c.o&&!MSET.has(c),dR=(x,z,x0,z0,x1,z1)=>Math.hypot(Math.max(x0-x,0,x-x1),Math.max(z0-z,0,z-z1));
      const pick=w=>{let best=null;L.all.forEach(c=>{if(!(w?wet(c):dry(c)))return;const x=WX(c.i)+.5,z=WX(c.j)+.5;let r=Math.min(2.2,N/2-Math.abs(x),N/2-Math.abs(z));
          L.all.forEach(d=>{if(!(wet(d)||(d.t==='sand'&&!d.o)||(!w&&dry(d))))r=Math.min(r,dR(x,z,WX(d.i),WX(d.j),WX(d.i)+1,WX(d.j)+1)-.15)});COL.forEach(q=>{r=Math.min(r,dR(x,z,q[0],q[2],q[3],q[5])-.15)});
          const s=r+.05*(x+z)/N;if(r>=.5&&(!best||s>best.s))best={x,z,r,s,y:topY(c)}});return best};
      const P=pick(true)||pick(false);if(P){const F=P.r*.95,b=Math.max(.1,F*.065);
        const m=arc(F,F,b,0,Math.PI,(x,y)=>ss(y,0,F*.3));m.renderOrder=2;m.onBeforeRender=(r,s,cam)=>{const e=eye(cam);m.position.set(P.x,P.y+.01,P.z);m.rotation.set(0,Math.atan2(e.x-P.x,e.z-P.z),0);m.updateMatrixWorld()}}}

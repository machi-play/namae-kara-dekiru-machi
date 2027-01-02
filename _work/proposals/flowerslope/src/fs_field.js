    const moved=[];if(best){const own=c=>!!c&&(!!c.flw||c.t==='field'||c.t==='grass'&&!c.clear&&c.o?.k==='t'),
      /* the field grows from a plot s (taking plots on the levels lv only, when given) */grow=(s,lv)=>{const in3=c=>own(c)&&(!lv||lv.includes(c.e)),G=[s],seen=new Set(G),D=c=>Math.max(Math.abs(c.i-s.i),Math.abs(c.j-s.j))+Math.hypot(c.i-s.i,c.j-s.j)*.01;
        let n0=0;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(in3(C[s.i+a]?.[s.j+b]))n0++;
        while(G.length<n0){let nx=null;G.forEach(g=>[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const c=C[g.i+a]?.[g.j+b];if(in3(c)&&!seen.has(c)&&(!nx||D(c)<D(nx)))nx=c}));if(!nx)break;seen.add(nx);G.push(nx)}return G};
      let G=grow(best);
      /* [flowerslope] a field lies on one level, or across one step at most (two levels side by side); never on a 山あい town's mountain (level 3 and up), and in a 丘の上 town
         on the base level wherever it fits. A field that breaks this is laid out again: from the flower plot that gives the best field on the levels it may take
         (its full size first, then fewest plots on the hill, the most plots, fewest levels, nearest the old place)@@V@@. A field that keeps the rule stays as it was.
         Only the field's own random stream changes, and only in a town whose field moves */
      {const hi=e=>T.ter==='山あい'&&e>=3,up=H=>T.ter==='丘の上'?H.filter(c=>c.e>1).length:0,nlv=H=>new Set(H.map(c=>c.e)).size,fine=H=>{const E=H.map(c=>c.e);return Math.max(...E)-Math.min(...E)<=1&&!E.some(hi)},
        N0=G.length,b0=best,d0=c=>Math.hypot(c.i-b0.i,c.j-b0.j),cmp=(p,q)=>{for(let k=0;k<p.length;k++)if(p[k]!==q[k])return p[k]-q[k];return 0};
        if(/*@pg*/!fine(G)||up(G)){let pk=null;
          fc.forEach(c=>{if(hi(c.e))return;[[c.e],[c.e,c.e+1],[c.e-1,c.e]].forEach(lv=>{if(lv.some(e=>e<1||hi(e)))return;const H=grow(c,lv),k=[H.length>=N0?0:1,up(H),-H.length,nlv(H),d0(c)];if(!pk||cmp(k,pk.k)<0)pk={k,H,c}})});
          /*@2*/if(!pk||pk.k[0]||pk.k[1]){/* the field keeps its size and shape: it moves whole to the nearest open flat lawn (else lawn across one step) */const S=G.map(c=>[c.i-b0.i,c.j-b0.j]);let bq=null;
            all.forEach(p=>{if(!own(p)||hi(p.e))return;const H=S.map(([a,b])=>C[p.i+a]?.[p.j+b]);if(!H.every(c=>own(c)&&!hi(c.e)&&(c.e===p.e||c.e===p.e+1)))return;const k=[0,up(H),-H.length,nlv(H),d0(p)];if(!bq||cmp(k,bq.k)<0)bq={k,H,c:p}});
            if(bq&&(!pk||cmp(bq.k,pk.k)<0))pk=bq}/*@end*/
          /* a field on the hill that keeps the rule moves only to fewer hill plots at its full size; one that breaks it always moves (no flower plot left off the mountain: no field) */
          if(!fine(G)||pk&&!pk.k[0]&&pk.k[1]<up(G)){G=pk?pk.H:[];best=pk?pk.c:null}}}

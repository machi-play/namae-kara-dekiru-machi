    /* [rose walks] the way in to the rose garden: where no lot of the garden meets a street, the town's footpath (ZPATH, laid as the zoo's: the park paths'
       真砂土 with its edging, on 4 cm into the pavement) runs from the edge of a garden lot over open lawn on the garden's level to a street running past it,
       by the fewest plots and then the fewest turns (at most six plots), so the garden's own walks join the street's pavement */
    if(T.gk==='rose'){const G=gdnSpots(),D4=[[1,0],[-1,0],[0,1],[0,-1]],lv=(c,n)=>Math.abs(topY(c)-topY(n))<.01,
        ok=c=>!!c&&c.t==='grass'&&!c.o&&!c.use&&!c.uw&&!c.pond&&!c.fallc&&!c.rail&&!c.wet&&!c.bsn&&!c.grv&&!c.fore&&!c.fst&&!c.tana&&!c.fld&&!c.gdA&&!G.has(c)&&!STAIRS.has(c)&&!MSET.has(c)&&!FOOT.has(c)&&!DNDOOR.has(c)&&!ZPATH.some(z=>z.c===c)&&!LSTAIR.some(({c:u,a,b})=>u===c||u.i+a===c.i&&u.j+b===c.j),
        /* a street alongside (running across the way out), level with the plot */
        road=(c,[a,b])=>{const n=C[c.i+a]?.[c.j+b];return !!n&&n.t==='road'&&!n.rail&&!!(n.dir==='i'?b:n.dir==='j'?a:0)&&lv(c,n)};
      if(G.size&&![...G.keys()].some(c=>D4.some(d=>road(c,d)))){const Q=[],done=new Set();let best=null;
        /* [cost, plot, the way it was entered, the entry it came from] */
        G.forEach((s,c)=>D4.forEach(d=>{const n=C[c.i+d[0]]?.[c.j+d[1]];if(ok(n)&&lv(c,n))Q.push([1,n,d,null])}));
        while(Q.length){let bi=0;Q.forEach((q,i)=>{if(q[0]<Q[bi][0])bi=i});const E=Q.splice(bi,1)[0],[co,c,d]=E,k=c.i+','+c.j+','+d;if(done.has(k)||best&&co>=best.co)continue;done.add(k);
          D4.forEach(x=>{if(x[0]===-d[0]&&x[1]===-d[1])return;const tc=co+(x===d?0:.3);if(road(c,x)){if(!best||tc<best.co)best={co:tc,E,x};return}
            const n=C[c.i+x[0]]?.[c.j+x[1]];if(tc+1<=6&&ok(n)&&lv(c,n))Q.push([tc+1,n,x,E])})}
        if(best){const P=[];let E0=best.E;for(let E=best.E;E;E=E[3]){P.unshift(E[1]);E0=E}const d0=E0[2];
          P.forEach((c,t)=>{const p=P[t-1],q=P[t+1];ZPATH.push({c,e:p?[p.i-c.i,p.j-c.j]:[-d0[0],-d0[1]],x:q?[q.i-c.i,q.j-c.j]:best.x,fin:false,fout:false,gate:false,end:q?null:0});c.clear=true;delete c.flw})}}}

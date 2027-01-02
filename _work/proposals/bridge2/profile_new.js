    /* [bridge2] a road bridge's deck profile over its run of bridge cells (BP): 0 the raised-cosine bump (it dips at both ends and bulges in the middle, steep: πH/L, 16 to 25 %);
       1 one gentle convex crest, a vertical curve as on a road (道路構造令): the grade rises from level to 8 % over a short transition (.1) at each end, then turns over the crest at a constant rate;
       2 the same at 3 %, nearly flat (a slight camber); 3 the crest at 7 % (.15 transitions) begins on the approach roads: the bank road climbs over the third of its cell (.34) next to the bridge
       (only on a plain straight stretch with nothing on it but a street lamp, and no landmark, higher ground or tunnel beside it; a lamp post there stands on the raised pavement), so the bridge itself is the top of one smooth crest.
       brRun: the run's start along its axis, its length, rise and approaches (A0, A1, shared by every cell of the run; an approach cell q gets q._ap); brH: the deck's rise at a point;
       rampH: the approach road's rise (never under .0025 on its ramp, so the ramp's face stands clear of the street's) */
    const brRun=c=>{if(c._br)return c._br;const al=c.dir==='i',d=al?[1,0]:[0,1],same=q=>q&&q.t==='bridge'&&q.dir===c.dir;let a=c,n=1;while(same(C[a.i-d[0]]?.[a.j-d[1]]))a=C[a.i-d[0]][a.j-d[1]];for(let q=C[a.i+d[0]]?.[a.j+d[1]];same(q);q=C[q.i+d[0]]?.[q.j+d[1]])n++;
      const r={al,s0:WX(al?a.i:a.j),L:n,H:Math.min(.12,.08+.02*(n-1)),A0:0,A1:0,g:[0,.08,.03,.07][BP],e:BP===3?.15:.1};
      if(BP===3){const ok=q=>q&&q.t==='road'&&q.dir===c.dir&&(!q.o||q.o.k==='lamp')&&!q.rail&&!q._ap&&Math.abs(topY(q)-STEP)<1e-3&&![[1,0],[-1,0],[0,1],[0,-1]].some(([x,y])=>tunAt(q,x,y))
          &&(al?[[0,1],[0,-1]]:[[1,0],[-1,0]]).every(([x,y])=>{const m=C[q.i+x]?.[q.j+y];return !m||isW(m)||m.o?.k!=='lm'&&topY(m)<=topY(q)+.05});
        [[C[a.i-d[0]]?.[a.j-d[1]],'A0'],[C[a.i+d[0]*n]?.[a.j+d[1]*n],'A1']].forEach(([q,k])=>{if(ok(q)){r[k]=.34;q._ap=r}})}
      for(let k=0,q=a;k<n;k++,q=C[q.i+d[0]][q.j+d[1]])q._br=r;return r};
    const brP=(r,S)=>{if(!BP)return r.H*(1-Math.cos(2*Math.PI/r.L*S))/2;const Lt=r.L+r.A0+r.A1,t=S+r.A0,g=r.g,e=r.e,m=Lt-2*e;if(t<=0||t>=Lt)return 0;
      return t<e?g*t*t/(2*e):t>Lt-e?g*(Lt-t)**2/(2*e):g*e/2+g*(t-e)-g*(t-e)**2/m};
    const brH=(c,x,z)=>{const r=brRun(c);return brP(r,(r.al?x:z)-r.s0)};
    const rampH=(q,x,z)=>{const r=q._ap,S=(r.al?x:z)-r.s0;return S>-r.A0&&S<r.L+r.A1?Math.max(brP(r,S),.0025):0};

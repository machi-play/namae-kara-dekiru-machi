      /* [roseedge] the paving of a plot of the rose garden (a lot of the garden, or a plot of the way in to it from the street), worked out for the whole garden at once,
         so it is the same on both sides of every lot's edge: the paved plan R is every plot level with this one within one plot of it that is paved (a lot of the garden
         or a street, whole; the way in, a strip .22 either side of its middle line); the walk is what lies M in from the plan's outline (a square of half M round the point
         inside R), so the garden keeps a strip of lawn M wide all round, follows its inner corners and has no edge at a lot's seam, and the way in is .36 wide.
         @EDGE_DOC@
         BD: the beds (the walk tucks 2 mm under their kerbs), HO: lawn left where a bed could not be laid (a tree crown, a flight of steps) */
      pave(c,BD=[],HO=[]){const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),M=.04,E=@E@,HT=[-.002,@HW@,@HE@],R=[],V=[[],[],[]],
          inR=(r,u,v)=>u>r[0]&&u<r[1]&&v>r[2]&&v<r[3];
        for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const n=C[c.i+a]?.[c.j+b];if(!n||Math.abs(topY(n)-ty)>=.01)continue;
          if(gdnSpots().has(n)||n.t==='road')R.push([a-.5,a+.5,b-.5,b+.5]);
          else{const z=ZPATH.find(z=>z.c===n&&z.rose);if(z)[z.e,z.x].forEach(([p,r])=>R.push(p?[a+(p>0?-.22:-.5),a+(p>0?.5:.22),b-.22,b+.22]:[a-.22,a+.22,b+(r>0?-.22:-.5),b+(r>0?.5:.22)]))}}
        /* is the square of half m round (u,v) wholly paved in the plan */
        const cov=(u,v,m)=>{const U=[u-m,u+m],W=[v-m,v+m];R.forEach(r=>{[r[0],r[1]].forEach(w=>{if(w>u-m&&w<u+m)U.push(w)});[r[2],r[3]].forEach(w=>{if(w>v-m&&w<v+m)W.push(w)})});
            U.sort((p,q)=>p-q);W.sort((p,q)=>p-q);
            for(let i=1;i<U.length;i++)for(let j=1;j<W.length;j++){if(U[i]-U[i-1]<1e-9||W[j]-W[j-1]<1e-9)continue;const pu=(U[i-1]+U[i])/2,pv=(W[j-1]+W[j])/2;if(!R.some(r=>inR(r,pu,pv)))return false}return true},
          /* a point's kind: -1 a bed, 0 lawn, 1 walk, 2 edging; none on a flight of steps */
          kind=(u,v)=>{if(BD.some(r=>inR(r,u,v)))return -1;if(!cov(u,v,M)||HO.some(r=>inR(r,u,v)))return 0;
            if([[-1,-1],[-1,1],[1,-1],[1,1],[0,0]].some(([a,b])=>onSteps(x0+u+a*.004,z0+v+b*.004,.001)))return 0;
            return @KIND@},
          cut=A=>[...new Set(A.filter(w=>w>-.5&&w<.5).concat([-.5,.5]))].sort((p,q)=>p-q),
          us=cut([...R.flatMap(r=>[r[0],r[1]].flatMap(w=>[w-M-E,w-M,w+M,w+M+E])),...BD.flatMap(r=>[r[0],r[1]]),...HO.flatMap(r=>[r[0]-E,r[0],r[1],r[1]+E])]),
          vs=cut([...R.flatMap(r=>[r[2],r[3]].flatMap(w=>[w-M-E,w-M,w+M,w+M+E])),...BD.flatMap(r=>[r[2],r[3]]),...HO.flatMap(r=>[r[2]-E,r[2],r[3],r[3]+E])]),
          KD=us.slice(1).map((u,i)=>vs.slice(1).map((v,j)=>kind((us[i]+u)/2,(vs[j]+v)/2))),
          /* across the lot's edge: what the next plot lays there if it is paved by pave() too (the same plan, so the same answer), else nothing known */
          paves=n=>!!n&&Math.abs(topY(n)-ty)<.01&&(gdnSpots().has(n)||ZPATH.some(z=>z.c===n&&z.rose)),
          nb=[[-1,0],[1,0],[0,-1],[0,1]].map(([a,b])=>paves(C[c.i+a]?.[c.j+b])),
          quad=(k,a,b,p,d)=>V[k].push(...a,...b,...p,...a,...p,...d);
        KD.forEach((col,i)=>col.forEach((k,j)=>{if(k<1)return;const u0=us[i],u1=us[i+1],v0=vs[j],v1=vs[j+1],y=ty+HT[k],um=(u0+u1)/2,vm=(v0+v1)/2,
            /* the next cell on each side (left, right, near, far); at the lot's edge what the next plot lays there if pave() lays it, else undefined */
            NB=[[KD[i-1]?.[j],-.5,vm],[KD[i+1]?.[j],.5,vm],[col[j-1],um,-.5],[col[j+1],um,.5]].map(([n,pu,pv],s)=>n!==undefined?[n,0]:[nb[s]?kind(pu+(s===0?-.001:s===1?.001:0),pv+(s===2?-.001:s===3?.001:0)):undefined,1]),
            /* at a lot's edge where the next plot lays the same, the top runs 1 mm on under the next plot's (the same colour, so no seam shows where the two lots' cells do not meet corner to corner) */
            X=NB.map(([n,e])=>e&&n===k?.001:0);
          quad(k,[x0+u0-X[0],y,z0+v0-X[2]],[x0+u0-X[0],y,z0+v1+X[3]],[x0+u1+X[1],y,z0+v1+X[3]],[x0+u1+X[1],y,z0+v0-X[2]]);
          /* a face down on each side where the next cell is lower (the lawn, 2 mm into it); at the lot's edge, half a millimetre inside it, where the next plot is lower there
             or is not paved by pave() */
          const I=.0005;NB.forEach(([n,edge],s)=>{if(!edge&&n<0||n!==undefined&&n>=k)return;
            const o=edge?I:0,y0=ty+HT[Math.max(0,n??0)],[A,B]=[[[u0+o,v1],[u0+o,v0]],[[u1-o,v0],[u1-o,v1]],[[u0,v0+o],[u1,v0+o]],[[u1,v1-o],[u0,v1-o]]][s];
            quad(k,[x0+A[0],y0,z0+A[1]],[x0+A[0],y,z0+A[1]],[x0+B[0],y,z0+B[1]],[x0+B[0],y0,z0+B[1]])})}));
        [1,2].forEach(k=>{if(!V[k].length)return;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(V[k],3));g.computeVertexNormals();put(g,k===1?'#dbc69e':'#a58262')})},

      /* [rosearch] a rose arch (バラのアーチ) over a walk, as the iron garden arches climbing roses are trained on: n arches in a row along the walk (@N@: @ARCH_DOC@),
         each two round-topped hoops of thin dark-green steel 4 cm apart, tied by rungs, its posts W out from the walk's middle line, the top 2.9 m over the walk
         (a grown visitor's head is about 1.7 m), so the visitors walk through it upright. Climbing roses (P: the garden's colours) are trained up the posts and over the
         tops: loose clusters of small leaves along the frame, never filling it, more blooms the higher up; in winter only their pruned canes tied to the frame.
         (x,z): the middle of the row on the ground at y, ry: the walk's direction turned from +z */
      arch(x,y,z,ry,q,P){const W=.09,H=.2,n=@N@,S=.09,cr=Math.cos(ry),sr=Math.sin(ry),at=(u,w)=>[x+cr*u+sr*w,z-sr*u+cr*w],F='#2f4a3c',S0=T.season,
          /* a point of hoop w at t (0: the foot of the left post, 1: up to the top of the post, 2: the top of the arch, 3: down the other post's top, 4: its foot), with its way out */
          pt=(t,w)=>{let u,h,nu,nh;if(t<=1||t>=3){const e=t<=1?-1:1,f=t<=1?t:4-t;u=e*W;h=H*f;nu=e;nh=0}else{const a=Math.PI*(3-t)/2;u=Math.cos(a)*W;h=H+Math.sin(a)*W;nu=Math.cos(a);nh=Math.sin(a)}
            const [px,pz]=at(u,w);return {p:[px,y+h,pz],o:[cr*nu,nh,-sr*nu]}},
          WS=[...Array(n)].map((_,k)=>(k-(n-1)/2)*S);
        WS.forEach(w0=>[-1,1].forEach(f=>{const w=w0+f*.02;[-1,1].forEach(e=>{const [px,pz]=at(e*W,w);gRod([px,y-.01,pz],[px,y+H,pz],.0035,F,6)});
          const [px,pz]=at(0,w);put(new THREE.TorusGeometry(W,.0035,6,24,Math.PI).rotateY(ry).translate(px,y+H,pz),F,{flatShading:false})}));
        /* the rungs between the two hoops of each arch, and (more than one arch) a rail along the top and one along each shoulder from the first arch to the last */
        WS.forEach(w0=>{for(let t=.15;t<3.9;t+=t<1||t>3?.25:.2){const a=pt(t,w0-.02).p,b=pt(t,w0+.02).p;gRod(a,b,.0022,F,5)}});
        if(n>1)[1.5,2,2.5].forEach(t=>gRod(pt(t,WS[0]-.02).p,pt(t,WS[n-1]+.02).p,.0028,F,6));
        /* the canes: two from the foot of each post winding up it and over the top to the middle, tied to the frame (in winter, pruned, these are all there is) */
        WS.forEach(w0=>[-1,1].forEach(f=>{let p0=null;for(let k=0;k<=12;k++){const t=k/12*2*(f<0?1:-1)+(f<0?0:4),g=pt(t,w0+.016*Math.sin(k*1.7+f)),p=[g.p[0]+g.o[0]*.006,g.p[1]+g.o[1]*.006,g.p[2]+g.o[2]*.006];
          if(p0)gRod(p0,p,.0022,S0==='冬'?'#6e4f37':'#4f5a30',5);p0=p}}));
        if(S0==='冬'){/* the snow on the top of each arch, a thin cap along the hoops' top */WS.forEach(w0=>{const [px,pz]=at(0,w0);put(new THREE.TorusGeometry(W+.001,.0045,5,16,Math.PI*.5).rotateZ(Math.PI*.25).scale(1,1,4).rotateY(ry).translate(px,y+H+.004,pz),'#f4f7fa',{flatShading:false})});return}
        /* the leaves: small clusters at random along each arch's frame, between and a little outside its two hoops, more near the foot; the blooms on their outer face */
        const G=['#3d6e34','#35632f','#47793a','#2f5a2a'],nb=S0==='夏'?.12:S0==='秋'?.5:.75;
        WS.forEach((w0,a)=>{for(let k=0;k<40;k++){const t=(k+q())/40*4,up=t>.6&&t<3.4;if(!up&&q()<.3)continue;const w=w0+(q()-.5)*.05,g=pt(t,w),r=.009+.005*q(),o=.002+.006*q(),
            p=[g.p[0]+g.o[0]*o,Math.max(y+r*.8,g.p[1]+g.o[1]*o),g.p[2]+g.o[2]*o];gBall(r,p[0],p[1],p[2],G[k%4],.8,1);
            if(q()<.5)gBall(r*.75,p[0]+g.o[0]*.006+(q()-.5)*.01,p[1]+(q()-.5)*.012,p[2]+g.o[2]*.006+(q()-.5)*.01,G[(k+1)%4],.8,1);
            if(q()<nb*(up?1:.4)){const d=[g.o[0]+(q()-.5)*.6,g.o[1]+.35,g.o[2]+(q()-.5)*.6],m=Math.hypot(...d),dn=d.map(v=>v/m);
              this.bloom(p[0]+dn[0]*r*.8,p[1]+dn[1]*r*.8,p[2]+dn[2]*r*.8,dn,P[(a+k)%2?1:0],.85,.3)}}})},

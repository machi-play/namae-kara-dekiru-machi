{at:'@AT@',n:@N@,
      /* an ume (梅) tree as in a 梅林 (after 偕楽園, 熱海梅園): a gnarled dark trunk leaning a little, sharp zig-zag branches, and in late winter and early spring small single flowers
         dotted close along the bare twigs (white 白梅, pale pink, deep pink 紅梅), sparse, not a fluffy cloud like the cherry; in the snow they stay coloured (雪中梅).
         Summer: light green leaves and small green fruit (青梅); autumn: yellowing leaves. col: the flower colour */
      tree(x,y,z,col,q){const S=T.season,bl=S==='冬'||S==='春',lean=q()*6.28,lx=Math.cos(lean)*.03,lz=Math.sin(lean)*.03,K0=[x+lx,y+.16,z+lz],W='#4a3a30',tips=[];
        gRod([x,y-.012,z],[x-lx*.4,y+.08,z-lz*.4],.014,W,6);gRod([x-lx*.34,y+.066,z-lz*.34],K0,.012,W,6);/* the upper trunk starts inside the lower one */
        for(let k=0;k<6;k++){const a=lean+k*1.05+.3*q(),m=[K0[0]+Math.cos(a)*.07,K0[1]+.07+.04*q(),K0[2]+Math.sin(a)*.07],e=[m[0]+Math.cos(a+.6)*.07,m[1]+.1+.05*q(),m[2]+Math.sin(a+.6)*.07],f=[e[0]+Math.cos(a-.5)*.04,e[1]+.05,e[2]+Math.sin(a-.5)*.04];
          gRod(K0,m,.007,W,5);gRod(m,e,.0045,W,4);gRod(e,f,.003,W,4);tips.push([K0,m],[m,e],[e,f])}
        /* the flowers sit one by one along a twig, on alternate sides, never two in one place */
        if(bl)tips.forEach(([a,b],k)=>{const dx=b[0]-a[0],dz=b[2]-a[2],l=Math.hypot(dx,dz)||1;for(let m=0;m<3;m++){const t=(m+.35+.3*q())/3,sd=(m%2?1:-1)*.007;gBall(.0085,a[0]+dx*t-dz/l*sd,a[1]+(b[1]-a[1])*t+.005,a[2]+dz*t+dx/l*sd,m===2&&k%2?mix(col,'#ffffff',.3):col,1,0,1)}});
        else tips.forEach(([a,b],k)=>{if(k%3)gBall(.035,b[0],b[1],b[2],S==='秋'?'#b8b04a':'#7fae4a',.8,0);if(S==='夏'&&k%3===2)gBall(.008,b[0],b[1]-.03,b[2],'#a6c63a',1,0)})},
      draw(s,x0,ty,z0,q){const K=this,P=['#ffffff','#ffffff','#f7b8c8','#d8336b'];@DRAW@}}

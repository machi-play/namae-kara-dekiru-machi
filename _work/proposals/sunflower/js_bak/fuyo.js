{at:'@AT@',n:@N@,
      /* a cotton rose (芙蓉) as planted by a house or a temple wall: a loose shrub a little taller than a person from several stems, big pale leaves, and large open
         pale-pink or white flowers, each lasting a day, from late summer into autumn; spring: the leafy shrub only, smaller; winter: cut back to a few bare stems */
      bush(x,y,z,q){const S=T.season,a0=q()*6.28,sp=S==='春',h=sp?.16:.25;
        if(S==='冬'){for(let k=0;k<5;k++){const a=a0+k*1.26;gRod([x,y-.01,z],[x+Math.cos(a)*.03,y+.07+.03*q(),z+Math.sin(a)*.03],.004,'#8c7a62',4)}return}
        for(let k=0;k<4;k++){const a=a0+k*1.57;gRod([x,y-.01,z],[x+Math.cos(a)*.045,y+h*.55,z+Math.sin(a)*.045],.0045,'#7d7a52',4)}
        const B=[[0,h*.78,0,.085],[.05,h*.6,.03,.07],[-.05,h*.62,.02,.07],[.01,h*.6,-.055,.07]];B.forEach(([u,hh,v,r])=>gBall(r*(sp?.8:1),x+u,y+hh,z+v,'#5f9a45',.85,0));
        if(sp)return;for(let k=0;k<7;k++){const b=B[k%4],a=q()*6.28,e=q()*.9;gBall(.03,x+b[0]+Math.cos(a)*Math.cos(e)*b[3],y+b[1]+Math.sin(e)*b[3]*.85,z+b[2]+Math.sin(a)*Math.cos(e)*b[3],['#ffc4d4','#fff4f6','#ff9ec0'][k%3],.45,1)}},
      draw(s,x0,ty,z0,q){const K=this;@DRAW@}}

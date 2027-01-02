{at:'@AT@',n:@N@,
      /* a hydrangea bush as along a Japanese temple path or garden fence (after 鎌倉・箱根のあじさいの道): a rounded green bush a little lower than a person, with big ball-shaped
         flower heads (手まり咲き) on its top and sides, blue, purple or pink, the colour changing along the row. Spring: the green bush only, smaller; autumn: the heads faded
         to dusky pink-brown (秋色あじさい); winter: bare twigs with a few dry heads. col: this bush's flower colour */
      bush(x,y,z,col,q){const S=T.season,w=S==='冬',sp=S==='春',r=sp?.05:.062,a0=q()*6.28;
        if(w){for(let k=0;k<6;k++){const a=a0+k*1.05,l=.09+.03*q();gRod([x,y-.01,z],[x+Math.cos(a)*.05,y+l,z+Math.sin(a)*.05],.004,'#8a6a50',4)}
          for(let k=0;k<2;k++){const a=a0+k*3.1;gBall(.016,x+Math.cos(a)*.05,y+.1+.02*q(),z+Math.sin(a)*.05,'#a8927a',1,0)}return}
        [[0,0],[.035,.6],[.035,2.7],[.035,4.8]].forEach(([d,a])=>gBall(r,x+Math.cos(a0+a)*d,y+r*.72,z+Math.sin(a0+a)*d,S==='秋'?'#557a3c':'#3f7a3a',.85,1));
        if(sp)return;
        const fc=S==='秋'?mix(col,'#8a6a5a',.55):col;for(let k=0;k<6;k++){const a=a0+k*1.05+.3*q(),e=k<2?1.2:.45+.2*q(),R=r+.012;
          gBall(.03,x+Math.cos(a)*Math.cos(e)*R*.95,y+r*.72+Math.sin(e)*R*.8,z+Math.sin(a)*Math.cos(e)*R*.95,k%3===2?mix(fc,'#ffffff',.25):fc,.9,1)}},
      draw(s,x0,ty,z0,q){const K=this,P=['#4f78d8','#8a62d0','#5f9ae0','#d27ab8','#9a6fd8'];@DRAW@}}

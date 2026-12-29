{at:'@AT@',n:@N@,
      /* 紫蘭 (Bletilla), the orchid Japanese gardens grow outdoors: clumps of pleated sword-like leaves along the house, with sprays of small magenta flowers
         in late spring; leaves only in summer and autumn; nothing to see in winter */
      clump(x,y,z,q){const S=T.season;if(S==='冬')return;const a0=q()*6.28,lc=S==='秋'?'#8a9a4a':'#4f8a3e';
        for(let k=0;k<5;k++){const a=a0+k*1.26;put(new THREE.ConeGeometry(.008,.09,3).translate(0,.045,0).rotateZ(.35).rotateY(a).translate(x,y-.004,z),lc)}
        if(S!=='春')return;for(let k=0;k<2;k++){const a=a0+k*3.1,tx=x+Math.cos(a)*.012,tz=z+Math.sin(a)*.012;gRod([x,y-.004,z],[tx,y+.11,tz],.0022,'#5a8a3c',3);
          for(let m=0;m<3;m++)gBall(.009,tx+Math.cos(a+m)*.006,y+.085+m*.012,tz+Math.sin(a+m)*.006,'#c2338f',.8,0)}},
      draw(s,x0,ty,z0,q){const K=this;@DRAW@}}

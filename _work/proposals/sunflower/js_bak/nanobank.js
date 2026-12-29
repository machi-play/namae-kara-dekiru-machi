{at:'@AT@',n:@N@,
      /* 菜の花 along a river bank (after the 河川敷 of 千葉・横浜): a strip of plants about chest high on a person, slender stems with bright lemon-yellow
         clusters on top over blue-green leaves; in summer only green seed stalks, none in autumn and winter */
      draw(s,x0,ty,z0,q){const S=T.season;if(S==='秋'||S==='冬')return;const P=[.1,.18,.26].flatMap(i=>gdnRow(s,x0,z0,i,9,.8,.03));
        P.forEach(([x,z])=>{for(let m=0;m<2;m++){const u=x+(q()-.5)*.07,v=z+(q()-.5)*.07,h=.1+.035*q();
          gBall(.022,u,ty+.03,v,'#6f9a8a',.8,0);gRod([u,ty-.005,v],[u,ty+h,v],.0025,'#5f8f3e',3);if(S==='春')gBall(.013,u,ty+h+.006,v,'#f4e23c',1.6,0)}})}}

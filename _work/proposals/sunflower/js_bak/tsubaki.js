{at:'@AT@',n:@N@,
      /* a camellia (椿) as in the photo the user sent: a small tree with several crooked grey-brown trunks and a dense rounded crown of glossy dark leaves, many single red or pink
         flowers scattered over it, and a carpet of fallen flowers under it. In bloom in winter and spring (in the snow the flowers stay red, 雪椿); summer and autumn: leaves only.
         col: the flower colour */
      tree(x,y,z,col,q){const S=T.season,bl=S==='冬'||S==='春',a0=q()*6.28,V=THREE.Vector3;
        for(let k=0;k<3;k++){const a=a0+k*2.1,m=[x+Math.cos(a)*.03,y+.1,z+Math.sin(a)*.03],e=[x+Math.cos(a+.5)*.06,y+.2,z+Math.sin(a+.5)*.06];gRod([x+Math.cos(a)*.008,y-.01,z+Math.sin(a)*.008],m,.009,'#7d6c5c',5);gRod(m,e,.007,'#7d6c5c',5)}
        const B=[[0,.3,0,.13],[.08,.24,.05,.1],[-.07,.25,.06,.1],[.02,.25,-.09,.1],[-.03,.38,-.01,.09]];B.forEach(([u,h,v,r])=>gBall(r,x+u,y+h,z+v,'#2c5a33',.9,1));
        if(!bl)return;for(let k=0;k<22;k++){const b=B[k%5],th=q()*6.28,ph=(q()*.9-.15)*Math.PI/2,d=new V(Math.cos(th)*Math.cos(ph),Math.sin(ph)*.9,Math.sin(th)*Math.cos(ph)).multiplyScalar(b[3]*.98);
          gBall(.013,x+b[0]+d.x,y+b[1]+d.y,z+b[2]+d.z,k%4===3?mix(col,'#ffffff',.25):col,.7,0,1)}
        /* the fallen flowers: a flat ragged patch 4 mm over the lawn, and a few whole flowers round its edge */
        const sh=new THREE.Shape();for(let k=0;k<14;k++){const a=k/14*6.283,r=.15*(.75+.3*q());sh[k?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}
        gVC(new THREE.ShapeGeometry(sh).rotateX(-Math.PI/2).translate(x,y+.004,z),mix(col,'#7a9a50',.12));
        for(let k=0;k<6;k++){const a=q()*6.28,r=.15+.03*q();gVC(new THREE.CylinderGeometry(.011,.011,.006,6).translate(x+Math.cos(a)*r,y+.005+k*.0007,z+Math.sin(a)*r),col)}},
      /* a clipped camellia hedge (椿の生け垣) along the garden's edge, with flowers on it and a few fallen below */
      hedge(s,x0,ty,z0,q,col){const P=gdnRow(s,x0,z0,.09,6,.6,.06),bl=T.season==='冬'||T.season==='春';if(P.length<6)return;
        P.forEach(([x,z])=>gBall(.07,x,ty+.08,z,'#2c5a33',1.25,1));if(!bl)return;
        P.forEach(([x,z],k)=>{for(let m=0;m<3;m++){const a=q()*6.28,h=.03+.1*q();gBall(.012,x+Math.cos(a)*.066,ty+.08+h-.05,z+Math.sin(a)*.066,col,.7,0,1)}
          const a=q()*6.28;gVC(new THREE.CylinderGeometry(.011,.011,.006,6).translate(x+(s.a?-s.a*.1:Math.cos(a)*.04),ty+.005,z+(s.b?-s.b*.1:Math.sin(a)*.04)),col)})},
      draw(s,x0,ty,z0,q){const K=this,col=['#d7263d','#e8467a','#c81e3a'][Math.floor(q()*3)];@DRAW@}}

{at:'@AT@',n:@N@,
      /* a tree peony (牡丹) as in a temple's 牡丹園 (after 長谷寺, 須賀川): a woody bush about waist high with divided light-green leaves and a few huge many-petalled blooms
         (deep pink, red, white, pale pink), in spring under a small paper parasol (when um); summer green, autumn yellowing leaves;
         in winter each bush sits under a straw hood (わら囲い) with a winter bloom (寒牡丹) peeping out in front. col: the bloom colour, fa: the way the hood opens */
      bush(x,y,z,col,q,um,fa){const S=T.season,a0=q()*6.28;
        if(S==='冬'){gRod([x,y-.01,z],[x,y+.17,z],.004,'#8a6a40',4);put(new THREE.ConeGeometry(.065,.13,9,1,true).translate(0,.075,-.022).rotateY(fa).translate(x,y,z),'#c9a45c',{side:THREE.DoubleSide});
          put(new THREE.CylinderGeometry(.008,.02,.03,6).translate(0,.15,-.022).rotateY(fa).translate(x,y,z),'#b8924c');
          gBall(.04,x,y+.02,z,'#3f6e38',.6,0);gBall(.022,Math.sin(fa)*.025+x,y+.045,Math.cos(fa)*.025+z,col,.6,1,1);return}
        const LC=S==='秋'?'#a8a04a':'#6a9a48';[[0,0],[.03,1],[.03,3.1],[.03,5.2]].forEach(([d,a])=>gBall(.042,x+Math.cos(a0+a)*d,y+.045,z+Math.sin(a0+a)*d,LC,.75,0));
        if(S==='春'){for(let k=0;k<3;k++){const a=a0+k*2.1,u=x+Math.cos(a)*.035,v=z+Math.sin(a)*.035,h=y+.075+.01*q();gBall(.026,u,h,v,col,.6,1);gBall(.015,u,h+.01,v,mix(col,k%2?'#ffffff':'#8a1030',.3),.7,1)}
          if(um){gRod([x+.05,y-.01,z+.05],[x+.05,y+.2,z+.05],.0035,'#8a6a40',4);put(new THREE.ConeGeometry(.085,.035,10).translate(x+.05,y+.205,z+.05),'#e8dcc0')}}},
      draw(s,x0,ty,z0,q){const K=this,P=['#e5527a','#c8203c','#fbf3f5','#ffb3c6'];@DRAW@}}

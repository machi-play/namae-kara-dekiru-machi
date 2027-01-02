{at:'@AT@',n:@N@,
      /* a sunflower as grown in a Japanese garden (after 夏の庭先のヒマワリ): a thick green stalk taller than a person, two or three pairs of broad leaves, and at the top a big head
         of golden petals round a dark brown disc, nodding a little, turned to the south-east like its neighbours (toward the town's first view). Late in the year (秋) the heads hang down, brown and bare;
         in spring only young leafy plants; none in winter. h: the stalk's height, fa: the way the head faces (0 = +z) */
      plant(x,y,z,h,fa,q){const S=T.season;if(S==='冬')return;const sp=S==='春',au=S==='秋',H=sp?h*.4:h,fx=Math.sin(fa),fz=Math.cos(fa),top=[x+fx*.012,y+H,z+fz*.012],
          ST=au?'#7d8a3c':'#5d8f34',LF=au?'#8f8a3e':'#4f8a3a';
        gRod([x,y-.012,z],top,sp?.005:.0075,ST);
        for(let k=0;k<(sp?2:3);k++){const yy=y+H*(sp?.35+.3*k:.22+.2*k),l=(sp?.05:.075)*(1-.14*k),yw=-fa+Math.PI/2*(k%2)+.3;[0,Math.PI].forEach(e=>gLeaf(x+fx*.012*(yy-y)/H,yy,z+fz*.012*(yy-y)/H,l,l*.78,yw+e,sp?.15:.4,LF))}
        if(sp)return;
        /* the head: one petal ring (a star of 18 petals) round the disc, a green back; nodding by nd */
        const nd=au?1.15:.18+.1*q(),R=au?0:.052,hc=[top[0]+fx*.008,top[1]+.006,top[2]+fz*.008],
          O=g=>g.rotateX(nd).rotateY(fa).translate(hc[0],hc[1],hc[2]);
        if(R){const s=new THREE.Shape();for(let k=0;k<36;k++){const a=k/36*Math.PI*2,r=k%2?R*.6:R;s[k?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}
          put(O(new THREE.ExtrudeGeometry(s,{depth:.003,bevelEnabled:false,curveSegments:1}).translate(0,0,-.0015)),'#ffc31f')}
        put(O(new THREE.CylinderGeometry(.028,.028,.011,12).rotateX(Math.PI/2).translate(0,0,.001)),au?'#4a3420':'#5a3318');
        put(O(new THREE.CylinderGeometry(.026,.013,.01,8).rotateX(Math.PI/2).translate(0,0,-.009)),au?'#6d6a34':'#4c8a36')},
      draw(s,x0,ty,z0,q){const fa=.45+.2*q(),K=this;@DRAW@}}
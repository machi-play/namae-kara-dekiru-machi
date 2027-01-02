      /* 島をまたぐ虹: a bow over the whole island, its feet just past the island's corners at the height of its ground, standing upright through the island's middle
         and turned to face the eye. It is raised until it clears every building and landmark box, every land cell with a tree's height, and the summit */
      const yb=WY,F=N*.78,b=F*.065;let H=N*.26;const need=(top,rho)=>{H=Math.max(H,(top-yb+.25+.6*b)/Math.sqrt(Math.max(.01,1-(rho/F)**2)))},far=(a,c)=>Math.max(Math.abs(a),Math.abs(c));
      COL.forEach(c=>need(c[4],Math.hypot(far(c[0],c[3]),far(c[2],c[5]))));L.all.forEach(c=>need(topY(c)+(isW(c)?.1:1.3),Math.hypot(far(WX(c.i),WX(c.i)+1),far(WX(c.j),WX(c.j)+1))));
      const pk=world.userData.peak;if(pk)need(pk[1],Math.hypot(pk[0],pk[2]));
      const m=arc(F,H,b,0,Math.PI,(x,y)=>ss(y,0,.9));m.renderOrder=2;m.onBeforeRender=(r,s,cam)=>{const e=eye(cam);m.position.set(0,yb,0);m.rotation.set(0,Math.atan2(e.x,e.z),0);m.updateMatrixWorld()}}

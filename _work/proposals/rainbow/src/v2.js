      /* 島のうしろの空: a large bow standing behind the island (beyond its far corner, opposite the eye), its feet going down past the island's sides and fading into the haze below it */
      const F=N*.56,b=F*.065,y0=WY-N*.36,Db=N*.76;
      const m=arc(F,F,b,0,Math.PI,(x,y)=>ss(y,N*.06,N*.3));m.renderOrder=-1;m.onBeforeRender=(r,s,cam)=>{const e=eye(cam),h=Math.hypot(e.x,e.z)||1;m.position.set(-e.x/h*Db,y0,-e.z/h*Db);m.rotation.set(0,Math.atan2(e.x,e.z),0);m.updateMatrixWorld()}}

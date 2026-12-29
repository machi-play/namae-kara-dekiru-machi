      /* 島をかこむ丸い虹: seen from above (as from a plane or a mountaintop) a rainbow is a whole circle: a ring behind the floating island, facing the eye, its middle a little below
         the island's, so its lower half hangs in the sky under the island and its sides and top show round it */
      const F=N*.95,b=F*.065,C0=new THREE.Vector3(0,WY-N*.2,0),Db=N*.8,W=new THREE.Vector3();
      const m=arc(F,F,b,0,Math.PI*2);m.renderOrder=-1;m.onBeforeRender=(r,s,cam)=>{const e=eye(cam);m.position.copy(C0).addScaledVector(C0.clone().sub(e).normalize(),Db);m.lookAt(W.setFromMatrixPosition(cam.matrixWorld));m.updateMatrixWorld()}}

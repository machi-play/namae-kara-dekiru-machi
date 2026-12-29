      /* 空の虹（物理どおり）: a circle of 42° round the point opposite the sun, only its part above the horizon, fixed in the sky far out round the eye: it stays opposite the sun whichever way
         the town is turned, and from the first view (looking down) it is out of the picture */
      const A=sd.clone().negate(),R=N*1.5,u=new THREE.Vector3().crossVectors(new THREE.Vector3(0,1,0),A).normalize(),v=new THREE.Vector3().crossVectors(A,u),r0=42*Math.PI/180,F=R*Math.sin(r0),
        f0=Math.asin(Math.min(1,-A.y*Math.cos(r0)/(v.y*Math.sin(r0)))),off=A.clone().multiplyScalar(R*Math.cos(r0));
      const m=arc(F,F,F*.065,f0,Math.PI-f0);m.renderOrder=-1;m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(u,v,A));m.onBeforeRender=(r,s,cam)=>{m.position.copy(eye(cam)).add(off);m.updateMatrixWorld()}}

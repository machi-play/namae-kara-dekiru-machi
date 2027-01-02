      /* [rainbow] a rainbow fixed in the town (6–8): it is set down once, like a building, and turns with the island when the town is turned; it faces the first view
         (the island's diagonal toward the starting eye) and is never moved or turned again. Only its strength follows the eye: a flat bow seen edge-on (from the side, or from
         straight above) would be a thin line, so it fades out there; back: also fade it out when seen from behind */
      const NF=new THREE.Vector3(1,0,1).normalize(),VD=new THREE.Vector3(),fixd=(m,x,y,z,back)=>{m.position.set(x,y,z);m.rotation.set(0,Math.PI/4,0);
        m.onBeforeRender=(r,s,cam)=>{const k=VD.subVectors(eye(cam),m.position).normalize().dot(NF);m.material.opacity=ss(back?k:Math.abs(k),.12,.4)}};

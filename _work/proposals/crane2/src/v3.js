          /* [3] luffing jib (ラッフィング): a slewing deck with the machinery house, counterweight slabs standing at its back and an A-frame; the lattice jib is pinned at its foot
             and raised or lowered by the luffing rope from the A-frame's top to the jib's head, so the hook hangs straight from the jib's head and the jib's angle sets the radius */
          const Yc='#f2b230',AP=[-.03,.3,0];mast(.035,'#f5b82e');slew();
          put([bxg(.335,.03,.1,-.0975,.051,0),bxg(.03,.049,.008,.057,.0755,.036),bxg(.03,.049,.008,.057,.0755,-.036),bxg(.03,.02,.07,...AP)],Yc);
          put([bxg(.15,.064,.09,-.125,.098,0)],'#e3e6ea');put([0,1,2,3].map(q=>bxg(.013,.084,.08,-.2575+q*.0165,.108,0)),'#b9b5ad');
          put([.036,-.036].flatMap(z=>{const s=Math.sign(z);return [rg([.03,.061,z],[-.03,.3,s*.025],.005),rg([-.11,.125,z],[-.03,.3,s*.025],.005),rg([-.0049,.2,s*.0296],[-.0757,.2,s*.0313],.003)]}),Yc);
          put([new THREE.CylinderGeometry(.006,.006,.086,8).rotateX(Math.PI/2).translate(.055,.09,0)],'#41464e');
          const lj=new THREE.Group();lj.position.set(.055,.09,0);jib.add(lj);put([bxg(.03,.04,.06,.005,0,0),bxg(.035,.026,.036,.62,0,0)],Yc,lj);
          truss({x0:.008,x1:.62,n:12,C0:[[.012,.022],[.012,-.022],[-.012,-.022],[-.012,.022]],C1:[[.007,.011],[.007,-.011],[-.007,-.011],[-.007,.011]],F:[[0,1],[1,2],[2,3],[3,0]],par:lj,col:Yc});
          cabin(.03,.045,.065,.045,.055,.04);
          const lr=put([new THREE.CylinderGeometry(.0018,.0018,1,4)],'#555'),A=new THREE.Vector3(...AP),T=new THREE.Vector3();
          return {pose:r=>{const a=Math.acos(Math.min(1,Math.max(0,(r-.055)/.62))),c=Math.cos(a),s=Math.sin(a);lj.rotation.z=a;
            T.set(.055+.615*c-.008*s,.09+.615*s+.008*c,0);lr.position.copy(A).add(T).multiplyScalar(.5);lr.quaternion.setFromUnitVectors(CQ,T.clone().sub(A).normalize());lr.scale.y=A.distanceTo(T);return .09+.62*s},lt:[-.03,.322,0]};

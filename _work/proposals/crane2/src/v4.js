          /* [4] JCC type (国内の高層ビル工事のクライミングクレーン): white throughout; a climbing frame round the mast's top, a boxy machinery house with a red band and the counterweight at its back,
             a tall gantry (A-frame), the cab at the front left, and a luffing lattice jib with red-and-white bands at its head, raised by the luffing rope from the gantry's top */
          const Wc='#f3f4f5',Rc='#d93a2b',AP=[-.11,.38,0];mast(.035,'#eef0f2');slew();
          collar(Y+mh-.19);
          put([bxg(.3,.03,.12,-.08,.051,0),bxg(.03,.05,.008,.065,.075,.036),bxg(.03,.05,.008,.065,.075,-.036),bxg(.19,.094,.116,-.135,.113,0),bxg(.03,.022,.084,...AP)],Wc);
          put([bxg(.196,.014,.122,-.135,.112,0)],Rc);put([bxg(.03,.114,.1,-.245,.093,0)],'#8d9299');
          put([.05,-.05].flatMap(z=>{const s=Math.sign(z);return [rg([-.2,.155,z],[-.11,.38,s*.03],.0055),rg([-.05,.155,z],[-.11,.38,s*.03],.0055),rg([-.154,.27,s*.0398],[-.0807,.27,s*.0398],.0035)]}),Wc);
          put([new THREE.CylinderGeometry(.006,.006,.086,8).rotateX(Math.PI/2).translate(.065,.09,0)],'#41464e');
          const lj=new THREE.Group();lj.position.set(.065,.09,0);jib.add(lj);put([bxg(.03,.04,.06,.005,0,0)],Wc,lj);put([bxg(.035,.028,.036,.6,0,0)],Rc,lj);
          truss({x0:.008,x1:.6,n:12,C0:[[.013,.022],[.013,-.022],[-.013,-.022],[-.013,.022]],C1:[[.008,.012],[.008,-.012],[-.008,-.012],[-.008,.012]],F:[[0,1],[1,2],[2,3],[3,0]],par:lj,col:Wc,bands:[[.008,.42,Wc],[.42,.48,Rc],[.48,.54,Wc],[.54,.6,Rc]]});
          cabin(.03,.045,-.065,.05,.06,.045);
          const lr=put([new THREE.CylinderGeometry(.0018,.0018,1,4)],'#555'),A=new THREE.Vector3(...AP),T=new THREE.Vector3();
          return {pose:r=>{const a=Math.acos(Math.min(1,Math.max(0,(r-.065)/.6))),c=Math.cos(a),s=Math.sin(a);lj.rotation.z=a;
            T.set(.065+.595*c-.009*s,.09+.595*s+.009*c,0);lr.position.copy(A).add(T).multiplyScalar(.5);lr.quaternion.setFromUnitVectors(CQ,T.clone().sub(A).normalize());lr.scale.y=A.distanceTo(T);return .09+.6*s},lt:[-.11,.403,0]};

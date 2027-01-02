          /* [2] flat-top (トップレス): no tower head and no pendants; a deep triangular lattice jib and a counter-jib of the same depth meet over the platform at one level,
             the counterweight slabs hang under the counter-jib's end, the winch between, the cab at the jib's root */
          const Yc='#f2b230';mast(.035,'#f5b82e');slew();
          put([bxg(.09,.064,.09,0,.068,0),bxg(.08,.076,.07,0,.138,0),bxg(.03,.082,.06,.059,.129,0),bxg(.03,.082,.072,-.059,.129,0),bxg(.02,.052,.06,.915,.114,0),bxg(.02,.082,.072,-.345,.129,0)],Yc);
          truss({x0:.07,x1:.915,n:15,C0:[[.095,.024],[.095,-.024],[.16,0]],C1:[[.095,.024],[.095,-.024],[.13,0]],F:[[0,1],[1,2],[2,0]],col:Yc});
          truss({x0:-.07,x1:-.345,n:5,C0:[[.095,.03],[.095,-.03],[.16,0]],C1:[[.095,.03],[.095,-.03],[.16,0]],F:[[0,1],[1,2],[2,0]],col:Yc});
          put([0,1,2,3].map(q=>bxg(.014,.066,.08,-.326+q*.017,.06,0)),'#b9b5ad');put([bxg(.03,.006,.064,-.16,.098,0)],'#6b7078');put([new THREE.CylinderGeometry(.009,.009,.02,12).rotateX(Math.PI/2).translate(-.16,.11,0)],'#41464e');
          cabin(.06,.0335,.063,.05,.06,.04);
          const tro=put([bxg(.05,.016,.044,0,.08,0)],'#3b404b');
          return {pose:r=>{tro.position.x=r;return .072},lt:[0,.19,0]};

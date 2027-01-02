          /* [1] hammerhead (ハンマーヘッド): a lattice tower head (cat head) on the slewing platform, pendant bars from its tip to the jib and to the counter-jib,
             a triangular lattice jib with the trolley running under it, concrete counterweight slabs hung at the counter-jib's end with the hoist winch before them, the cab at the jib's root */
          const Yc='#f2b230';mast(.035,'#f5b82e');slew();
          put([bxg(.09,.064,.09,0,.068,0),bxg(.032,.062,.052,.059,.119,0),bxg(.032,.042,.072,-.059,.109,0),bxg(.02,.032,.05,.915,.104,0)],Yc);
          truss({x0:.06,x1:.915,n:16,C0:[[.095,.02],[.095,-.02],[.143,0]],C1:[[.095,.02],[.095,-.02],[.112,0]],F:[[0,1],[1,2],[2,0]],col:Yc});
          /* counter-jib: two chords with cross bracing, closed by an end beam; four counterweight slabs hung on the chords; the winch on a frame across them */
          truss({x0:-.06,x1:-.37,n:8,C0:[[.1,.03],[.1,-.03]],C1:[[.1,.03],[.1,-.03]],F:[[0,1]],col:Yc});put([bxg(.012,.012,.072,-.37,.1,0)],Yc);
          put([0,1,2,3].map(q=>bxg(.014,.078,.08,-.351+q*.017,.059,0)),'#b9b5ad');put([bxg(.05,.01,.072,-.15,.109,0)],'#6b7078');put([new THREE.CylinderGeometry(.018,.018,.05,12).rotateX(Math.PI/2).translate(-.15,.132,0)],'#41464e');
          /* the tower head: four legs from the platform's corners to a cap, two rings of ties; pendant bars from the cap to the jib's top chord and to the counter-jib's end */
          const AP=[0,.36,0],th=[put([bxg(.03,.03,.03,...AP)],Yc)];
          put([...[[-1,-1],[1,-1],[1,1],[-1,1]].flatMap(([u,v],e,A)=>{const [c,d]=A[(e+1)%4],L=(k,y)=>[k[0]*.035*(1-(y-.095)/.265),y,k[1]*.035*(1-(y-.095)/.265)];
            return [rg([u*.035,.095,v*.035],[0,.36,0],.005),rg(L([u,v],.18),L([c,d],.18),.003),rg(L([u,v],.26),L([c,d],.26),.003)]})],Yc);
          put([[.5,.1273],[.86,.1144]].map(([x,y])=>rg(AP,[x,y,0],.002)).concat([.03,-.03].map(z=>rg(AP,[-.37,.1,z],.002))),'#555');
          cabin(.06,.05,.062,.05,.06,.04);
          const tro=put([bxg(.05,.016,.04,0,.08,0)],'#3b404b');
          return {pose:r=>{tro.position.x=r;return .072},lt:[0,.385,0]};

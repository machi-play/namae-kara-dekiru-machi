        /* [pitch] goals after the white steel school goals (学校の校庭のサッカーゴール): round posts and crossbar, a short top bar and a rear stay down to a ground frame on each side, a ground bar across the back,
           the net hung from the crossbar over the top bars and down the stays to the ground frame (a white mesh, see-through), two sandbags laid on the back bar (転倒防止の砂袋); the mouth faces the middle of the yard */
        {const NT=.012,R=.0055,YB=.02,YT=.14,DT=.03,DG=.075,YG=YB+R*.7,Z0=.3,Z1=.54,up=new THREE.Vector3(0,1,0);
          const nc=document.createElement('canvas');nc.width=nc.height=64;{const t=nc.getContext('2d');t.fillStyle='rgba(255,255,255,.1)';t.fillRect(0,0,64,64);t.fillStyle='#ffffff';t.fillRect(0,0,64,5);t.fillRect(0,0,5,64)}
          const ntx=new THREE.CanvasTexture(nc);ntx.wrapS=ntx.wrapT=THREE.RepeatWrapping;ntx.colorSpace=THREE.SRGBColorSpace;ntx.anisotropy=4;
          const netM=new THREE.MeshStandardMaterial({map:ntx,transparent:true,depthWrite:false,side:THREE.DoubleSide,roughness:.9});
          const rod=(a,b,n=8)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),m=add(new THREE.CylinderGeometry(R,R,A.distanceTo(Bv),n),'#f4f5f2',(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,{flatShading:false});m.quaternion.setFromUnitVectors(up,Bv.sub(A).normalize())},
            knot=p=>add(new THREE.SphereGeometry(R,8,6),'#f4f5f2',...p,{flatShading:false});
          [-1,1].forEach(sx=>{const gx=sx*.62,xt=gx+sx*DT,xg=gx+sx*DG,pos=[],uv=[];
            const quad=(P,U)=>[0,1,2,0,2,3].forEach(i=>{pos.push(...P[i]);uv.push(...U[i])}),
              sl=Math.hypot(DG-DT,YT-YB);
            [Z0,Z1].forEach(z=>{rod([gx,YB-.005,z],[gx,YT-.0035,z])/* the post's top ends inside the crossbar, below the net's top */;rod([gx,YT,z],[xt,YT,z]);rod([xt,YT,z],[xg,YG,z]);rod([gx,YG,z],[xg,YG,z]);knot([xt,YT,z]);knot([xg,YG,z]);
              quad([[gx,YB,z],[gx,YT,z],[xt,YT,z],[xg,YB,z]],[[0,0],[0,(YT-YB)/NT],[DT/NT,(YT-YB)/NT],[DG/NT,0]])});
            rod([gx,YT,Z0-R],[gx,YT,Z1+R],12);rod([xg,YG,Z0+.003],[xg,YG,Z1-.003],12)/* its ends inside the corner knots, off the side nets */;/* the bars across (12 sides) never share a face's plane with the bars front to back (8) */
            quad([[gx,YT,Z0],[gx,YT,Z1],[xt,YT,Z1],[xt,YT,Z0]],[[0,0],[(Z1-Z0)/NT,0],[(Z1-Z0)/NT,DT/NT],[0,DT/NT]]);
            quad([[xt,YT,Z0],[xt,YT,Z1],[xg,YB,Z1],[xg,YB,Z0]],[[0,0],[(Z1-Z0)/NT,0],[(Z1-Z0)/NT,sl/NT],[0,sl/NT]]);
            const ng=new THREE.BufferGeometry();ng.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));ng.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));ng.computeVertexNormals();
            const nm=new THREE.Mesh(ng,netM);nm.receiveShadow=true;g.add(nm);
            [Z0+.035,Z1-.035].forEach(z=>add(new THREE.SphereGeometry(1,10,6).scale(.014,.011,.026),'#b9a67c',xg,YB+.004,z,{flatShading:false}))})}
        /* bars, cherry tree */

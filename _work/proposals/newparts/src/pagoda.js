/* [newparts] the pagoda at night (#A1..#A3; #A0 is the app unchanged). The storeys' panels no longer glow in any variant (a pagoda has no lights inside).
   #A1 two ground floodlights on the paving in front of the pagoda wash it in warm light from below (ライトアップ), each a low fixture on a base with its lens towards the pagoda; one warm spot light each.
   #A2 #A1 plus a soft strip of light under each storey's eaves, on the underside of the bracket block.
   #A3 nothing added: the pagoda stands dark. */
if(NPA===1||NPA===2){const A=npAcc(),tg=new THREE.Object3D();tg.position.set(px-.1,T6+.4,pz);g.add(tg);const LMm=new THREE.MeshStandardMaterial({color:lit?'#fff1d6':'#d8d4cc',emissive:'#ffd59a',emissiveIntensity:lit?1.4:0,roughness:.4}),lens=[];
  /* both on the paving well out in front of the pagoda's podium (a long throw, so one beam takes in the whole tower evenly), clear of the main hall's podium corner (the right lamp used to stand 1 cm off it and lit its edge from 5 cm), the lanterns and the pine */[[px-.1,pz+.6],[px+.1,pz+.6]].forEach(([fx,fz])=>{const ry=Math.atan2(px-fx,pz-fz);A.box(.06,.018,.045,'#3a3d42',fx,T6,fz,ry);
    /* the lamp head on two short yokes, tilted up along the beam */const hg=new THREE.BoxGeometry(.05,.034,.03).rotateX(-.6).translate(0,.035,0).rotateY(ry).translate(fx,T6+.018,fz);A.geo(hg,'#4a4d52');
    [-1,1].forEach(s=>A.geo(new THREE.BoxGeometry(.006,.03,.006).translate(s*.0255,.015,0).rotateY(ry).translate(fx,T6+.018,fz),'#3a3d42'));
    const lg=new THREE.BoxGeometry(.042,.026,.0025).translate(0,0,.01625).rotateX(-.6).translate(0,.035,0).rotateY(ry).translate(fx,T6+.018,fz);lens.push(lg);
    if(lit){const at=new THREE.Vector3(0,.035,.02).applyAxisAngle(new THREE.Vector3(1,0,0),-.6).applyAxisAngle(new THREE.Vector3(0,1,0),ry).add(new THREE.Vector3(fx,T6+.018,fz));
      /* a wide soft beam (half-angle .6, penumbra .6) aimed at the tower's lower middle (~29 deg up), a little to the side away from the main hall, with no fall-off (decay 0), so the storeys come out about even from the first to the fifth; its lower edge only grazes the podium top, and nothing upright in front (steps, hall podium and wall, lanterns) sits in it; the lens glow is lens-sized */
      const sl=new THREE.SpotLight('#ffcf8f',night?3:1.3,2.2,.6,.6,0);sl.position.copy(at);sl.target=tg;g.add(sl);
      /* at night the beam casts a shadow, but only of the tower's core (an unseen stack of boxes just inside the walls, and roof-wide screens just behind it, below): what stands behind the tower (the hall's wall, the trees) is not lit through it, while the roofs do not throw the walls above them into shadow, so the storeys stay even. (The sun casts no shadows at night, so nothing else in the precinct needs to cast.) At dusk the beam is weak beside the daylight and casts none */
      if(night){sl.castShadow=true;sl.shadow.mapSize.set(256,256);sl.shadow.camera.near=.05;sl.shadow.bias=-.002}const sp=new THREE.Sprite(glowMat);sp.position.copy(at);sp.scale.setScalar(night?.055:.045);g.add(sp)}});
  A.mesh(g);{const m=new THREE.Mesh(BGU.mergeGeometries(lens,false),LMm);m.userData.np=1;g.add(m)}
  if(lit&&night){const O=[];NPst.forEach(([w,yt],k)=>{const w2=Math.min(w,(NPst[k+1]||[w])[0])-.024;O.push(new THREE.BoxGeometry(w2,k<NPst.length-1?.168:.1,w2).translate(px,yt-.1+(k<NPst.length-1?.084:.05),pz));
      /* and a screen as wide as the storey's roof just behind its back wall, standing in for the roofs, which stop the light that slips past the tower's sides */O.push(new THREE.BoxGeometry(w+.2,k<NPst.length-1?.168:.1,.008).translate(px,yt-.1+(k<NPst.length-1?.084:.05),pz-w/2-.025))});
    const oc=new THREE.Mesh(BGU.mergeGeometries(O,false),new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}));oc.castShadow=true;oc.receiveShadow=false;oc.userData.npOcc=1;g.add(oc);
    /* only the core casts into the floodlights' shadow maps: everything else in the precinct is set not to cast (each frame, so parts merged in later are caught too) */
    oc.onBeforeRender=()=>{g.traverse(m=>{if(m.isMesh&&m!==oc&&m.castShadow)m.castShadow=false})}}
  if(NPA===2){const S=[],EM=new THREE.MeshStandardMaterial({color:lit?'#fff3dc':'#8a6a4a',emissive:'#ffcf8a',emissiveIntensity:lit?1.1:0,roughness:.5});
    NPst.forEach(([w,yt])=>{const o=w/2+.01;/* along x: spanning the corners; along z: between them */[-1,1].forEach(s=>{S.push(new THREE.BoxGeometry(w+.032,.006,.012).translate(px,yt-.003,pz+s*o));S.push(new THREE.BoxGeometry(.012,.006,w).translate(px+s*o,yt-.003,pz))})});
    const m=new THREE.Mesh(BGU.mergeGeometries(S,false),EM);m.userData.np=1;g.add(m)}}
window.__npFoc.pagoda={p:new THREE.Vector3(px,T6+.55,pz).applyMatrix4((g.updateMatrix(),g.matrix)),face:g.rotation.y};

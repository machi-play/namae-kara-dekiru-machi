    /* [police test] the patrol car per variant (this page only). 0 = the app's current car, unchanged.
       1-3 are the Japanese 白黒 patrol car: black lower body, white upper body (belt line at y .16), white cabin with dark window panes set into it
       (white pillars), white roof / hood / trunk lid, black bumpers. Every part either stacks on another (only opposite-facing faces meet)
       or stands proud of it by a few mm: no two faces facing the same way share a plane. */
    window.__pcReg=v=>{
      if(!v){car('car_police','#f4f4f4',[[bx(.43,.07,.4,0,.1,-.02),'#22252b'],[bx(.08,.04,.06,-.05,.34,-.04),'#2b6fff',{emissive:'#2b6fff',emissiveIntensity:.6}],[bx(.08,.04,.06,.05,.34,-.04),'#e0342c',{emissive:'#e0342c',emissiveIntensity:.6}]],'#22252b');return}
      const K='#1a1b1e',W='#f5f5f2',BMP='#2a2c31',G='#2f3d4d',GL={roughness:.25},RED='#e0342c',EM={emissive:RED,emissiveIntensity:.6};
      const L=[[bx(.42,.09,.92,0,.07,0),K],[bx(.42,.06,.92,0,.16,0),W],/* lower body black, upper body white: two stacked boxes */
        [bx(.43,.045,.04,0,.075,.45),BMP],[bx(.43,.045,.04,0,.075,-.45),BMP],/* front and rear bumpers, their undersides .005 above the body's (no side band: the black door stays one surface) */
        [bx(.38,.1,.5,0,.22,-.04),W],/* the cabin: white pillars */
        [bx(.386,.072,.4,0,.235,-.045),G,GL],/* side windows: one pane box through the cabin, standing .003 proud on each side */
        [bx(.33,.072,.012,0,.235,.21),G,GL],[bx(.33,.066,.012,0,.238,-.29),G,GL],/* windscreen and rear window, half set into the cabin's ends */
        [bx(.36,.04,.46,0,.32,-.04),W],[bx(.4,.03,.2,0,.2,.29),W],[bx(.4,.03,.16,0,.2,-.36),W]];/* roof, hood, trunk lid */
      /* wheels as on every car, but the hub stands .001 further out, so its inner disc is not in the tyre's inner disc's plane */
      [[-1,1],[1,1],[-1,-1],[1,-1]].forEach(([a,b])=>{L.push([cy(.085,.085,.05,10,0,-.025,0).rotateZ(Math.PI/2).translate(a*.2,.085,b*.29),'#24262b']);L.push([cy(.045,.045,.052,8,0,-.026,0).rotateZ(Math.PI/2).translate(a*.202,.085,b*.29),'#c9ccd1'])});
      [-.13,.13].forEach(x=>{L.push([bx(.08,.04,.012,x,.15,.462),'#fff3c4',{emissive:'#fff3c4',emissiveIntensity:.3}]);L.push([bx(.08,.035,.012,x,.15,-.462),'#d8322c'])});
      if(v===3){/* older style: one round red rotating beacon (回転灯) on a short dark base */
        L.push([bx(.1,.012,.1,0,.36,0),'#3a3d42'],[new THREE.LatheGeometry([[.044,0],[.04,.03],[.024,.048],[0,.054]].map(([r,y])=>new THREE.Vector2(r,y)),9).translate(0,.372,0),RED,EM])}/* a domed red lens (lathe, open at the bottom where it stands on the base) */
      else{/* modern: a long, low, all-red light bar on a thin dark base */
        L.push([bx(.31,.008,.08,0,.36,0),'#3a3d42'],[bx(.29,.03,.066,0,.368,0),RED,EM])}
      const box=new THREE.Box3();L.forEach(([g])=>{g.computeBoundingBox();box.union(g.boundingBox)});const ctr=box.getCenter(new THREE.Vector3()),off=new THREE.Vector3(-ctr.x,-box.min.y,-ctr.z);
      reg('car_police',L);
      if(v===2){/* 「警察」 in white on the black front doors: a thin decal .0035 off the door, readable from outside on both sides */
        if(!window.__pcTex){const cv=document.createElement('canvas');cv.width=256;cv.height=128;const x=cv.getContext('2d');x.fillStyle='#ffffff';x.textAlign='center';x.textBaseline='middle';
          x.font='bold 104px "Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic","Noto Sans JP","IPAGothic",sans-serif';x.fillText('警察',128,68);
          const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;window.__pcTex=t}
        const dm=new THREE.MeshStandardMaterial({map:window.__pcTex,alphaTest:.5,roughness:.6,metalness:0,clippingPlanes:CLIP});
        [-1,1].forEach(s=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(.15,.075).rotateY(s*Math.PI/2).translate(s*(.21+.0035)+off.x,.115+off.y,.07+off.z),dm);m.userData.pcDecal=1;MODELS.car_police.scene.add(m)})}};
    window.__pcModels=MODELS;window.__pcReg(window.__PV|0);

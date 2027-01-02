    /* [nanohana] the 菜の花 field as it really looks (after 菜の花畑 and the river banks of 千葉・横浜): plants about chest high on a person, packed close, with a narrow
       earth path through the middle of the field. Summer: green seed stalks only; autumn: the field tilled to bare rows. Own random stream per plot */
    function nanoField(x0,ty,z0,xl,xh,zl,zh,q,cc){const S=T.season,F=T.lay.all.filter(c=>c.fld),pz=F.reduce((s,c)=>s+WX(c.j)+.5,0)/F.length,P=Math.abs(z0-pz)<.5;
      if(P)box(xh-xl,.006,.07,x0+(xl+xh)/2,ty-.002,pz,'#b89a72',{},0,false);
      if(S==='秋'){for(let v=zl+.06;v<zh-.03;v+=.1)if(!P||Math.abs(z0+v-pz)>.06)box(xh-xl-.02,.008,.05,x0+(xl+xh)/2,ty-.002,z0+v,'#8a6a4a',{},0,false);return}
      const sp=.046;for(let u=xl+sp/2;u<xh;u+=sp)for(let v=zl+sp/2;v<zh;v+=sp){const x=x0+u+(q()-.5)*sp*.9,z=z0+v+(q()-.5)*sp*.9;
        if(P&&Math.abs(z-pz)<.05||onSteps(x,z,.02))continue;nanoPlant(x,ty,z,q)}}
    /* one 菜の花 plant (Brassica), an instance of one of two templates (FLI), each made once per season: an upright stem, two bluish-green leaves clasping it low down,
       and on top a rounded raceme of small four-petalled bright yellow flowers, open round the sides with green-yellow buds at the tip; leaves smaller up the stem;
       the second template has a side shoot with a smaller raceme. Summer: the racemes are green seed pods. Heights vary by template, scale and a slight lean;
       the stem goes 5 mm into the ground. Each template: stem, leaves (two-sided), flowers, buds — about 100 triangles a plant */
    function nanoPlant(x,ty,z,q){const S=T.season;if(S==='秋'||S==='冬')return;const t=q()<.35?1:0,k='nano|'+S+'|'+t;let e=FLI.get(k);
      if(!e){const bl=S==='春',ni=g=>{g=g.index?g.toNonIndexed():g;g.deleteAttribute('uv');return g},G=[[],[],[],[]],
          /* a leaf: a narrow blade from the stem out along +x, its base wrapped round the stem, the tip drooping */
          leaf=(y,yaw,L)=>{const g=new THREE.BufferGeometry(),p=[[0,0,-.004],[L*.45,.006,-.008],[L*.45,.006,.008],[0,0,.004],[L,-.004,0]],ix=[0,1,2,0,2,3,1,4,2];
            g.setAttribute('position',new THREE.Float32BufferAttribute(ix.flatMap(i=>p[i]),3));g.computeVertexNormals();return g.rotateZ(.5).rotateY(yaw).translate(0,y,0)},
          /* a raceme at (cx,cy,cz) of size s: open flowers (flat four-pointed octahedra, so a cross of petals from above) round a dome, buds on top */
          rac=(cx,cy,cz,s)=>{for(let i=0;i<9;i++){const a=i*2.4,o=i<5,h=o?0:.0055,r=(o?.013:.0082)*s;G[2].push(ni(new THREE.OctahedronGeometry(.0072*s,0).scale(1,bl?.42:1.6,1).rotateY(a).translate(cx+Math.cos(a)*r,cy+h*s,cz+Math.sin(a)*r)))}
            [0,2.1].forEach(a=>G[3].push(ni(new THREE.OctahedronGeometry(.0042*s,0).scale(1,1.3,1).translate(cx+Math.cos(a)*.003*s,cy+.011*s,cz+Math.sin(a)*.003*s))))};
        G[0].push(ni(new THREE.CylinderGeometry(.0016,.0024,.125,3).translate(0,.0575,0)));G[1].push(leaf(.012,0,.04),leaf(.026,2.4,.036),leaf(.042,4.6,.028),leaf(.07,1.2,.018));rac(0,.118,0,1);
        if(t){G[0].push(ni(new THREE.CylinderGeometry(.0012,.0016,.045,3).translate(0,.022,0).rotateZ(-.45).translate(0,.07,0)));rac(.0195,.1095,0,.75)}
        e={parts:[{g:BGU.mergeGeometries(G[0]),m:mat('#5f8f3e')},{g:BGU.mergeGeometries(G[1]),m:mat('#6f9a8a',{side:THREE.DoubleSide})},{g:BGU.mergeGeometries(G[2]),m:mat(bl?'#f8da1a':'#8fae4a')},{g:BGU.mergeGeometries(G[3]),m:mat(bl?'#c9cf3c':'#7f9f42')}],list:[]};FLI.set(k,e)}
      const s=.85+.3*q();e.list.push(new THREE.Matrix4().compose(new THREE.Vector3(x,ty-.005*s,z),new THREE.Quaternion().setFromEuler(new THREE.Euler((q()-.5)*.16,q()*6.28,(q()-.5)*.16)),new THREE.Vector3(s,s,s)))}

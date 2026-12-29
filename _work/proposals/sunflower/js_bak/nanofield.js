    /* [nanohana] the 菜の花 field as it really looks (after 菜の花畑 and the river banks of 千葉・横浜): plants about chest high on a person, packed close, each a slender stem
       with a bright lemon-yellow cluster on top over blue-green leaves, an airy mass rather than dots on the lawn, and a narrow earth path through the middle of the field.
       Summer: green seed stalks only; autumn: the field tilled to bare rows. Every plant is an instance of one template (FLI); own random stream per plot */
    function nanoField(x0,ty,z0,xl,xh,zl,zh,q,cc){const S=T.season,F=T.lay.all.filter(c=>c.fld),pz=F.reduce((s,c)=>s+WX(c.j)+.5,0)/F.length,P=Math.abs(z0-pz)<.5;
      if(P)box(xh-xl,.006,.07,x0+(xl+xh)/2,ty-.002,pz,'#b89a72',{},0,false);
      if(S==='秋'){for(let v=zl+.06;v<zh-.03;v+=.1)if(!P||Math.abs(z0+v-pz)>.06)box(xh-xl-.02,.008,.05,x0+(xl+xh)/2,ty-.002,z0+v,'#8a6a4a',{},0,false);return}
      const k='nano|'+S;let e=FLI.get(k);if(!e){const bl=S==='春',g=[];
        e={parts:[{g:new THREE.CylinderGeometry(.0018,.0024,.11,3).translate(0,.05,0),m:mat('#5f8f3e')},{g:new THREE.IcosahedronGeometry(.02,0).scale(1,.45,1).translate(0,.022,0),m:mat('#6f9a8a')},
          {g:new THREE.IcosahedronGeometry(bl?.012:.008,0).scale(1,1.7,1).translate(0,.11,0),m:mat(bl?'#f4e23c':'#7fa84a')}],list:[]};FLI.set(k,e)}
      const sp=.046;for(let u=xl+sp/2;u<xh;u+=sp)for(let v=zl+sp/2;v<zh;v+=sp){const x=x0+u+(q()-.5)*sp*.9,z=z0+v+(q()-.5)*sp*.9,s=.85+.3*q();
        if(P&&Math.abs(z-pz)<.05||onSteps(x,z,.02))continue;e.list.push(new THREE.Matrix4().compose(new THREE.Vector3(x,ty,z),new THREE.Quaternion().setFromEuler(new THREE.Euler((q()-.5)*.2,q()*6.28,(q()-.5)*.2)),new THREE.Vector3(s,s,s)))}}

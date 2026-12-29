    /* [garden] a flower that grows as single plants, not as a field (the name's 向日葵, 紫陽花, 薔薇 ...): a few plants where such a plant really grows in a town.
       Only on open lawn: never on a road, water, a house, a lot use, a flight of steps, the mountain, or the lawn a door opens onto; clear of tree crowns.
       gdnKinds(): the kinds, each {at: where, n: how many lots, draw(spot,x0,ty,z0,q)}. at: 'side' a strip along the side wall of a house, 'road' a strip along a street,
       'bank' a strip along the water or the island's edge, 'open' the middle of a lot with open lawn round it, 'area' the plots the field would have had.
       A spot is {c,a,b}: its lot and the side (a,b) the house, street or bank is on */
    var GDS_,GCR_;function gdnSpots(){if(GDS_)return GDS_;GDS_=new Map();const K=T.gk&&gdnKinds()[T.gk];if(!K)return GDS_;
      const q=rng(T.seed^0x6a7d1),D4=[[1,0],[-1,0],[0,1],[0,-1]],lv=(c,n)=>Math.abs(topY(c)-topY(n))<.01,
        ok=c=>!!c&&c.t==='grass'&&!c.o&&!c.use&&!c.uw&&!c.pond&&!c.fallc&&!c.rail&&!c.clear&&!c.wet&&!c.bsn&&!c.grv&&!c.fore&&!c.fst&&!c.tana&&!c.fld&&!MSET.has(c)&&!FOOT.has(c)&&!DNDOOR.has(c)&&!ZPATH.some(z=>z.c===c)&&!LSTAIR.some(({c:u,a,b})=>u===c||u.i+a===c.i&&u.j+b===c.j),
        EDGE={side:(c,n,a,b)=>n?.o?.k==='b'&&lv(c,n)&&doorOf(n).join()!==[-a,-b].join(),road:(c,n)=>n?.t==='road'&&lv(c,n),bank:(c,n)=>!n||isW(n)},cand=[],
        open=c=>{let n=0;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if((a||b)&&ok(C[c.i+a]?.[c.j+b]))n++;return n};
      /* where the kind's own place is missing (no street beside open lawn, no field), the side of a house, else open lawn */
      for(const at of [K.at,'side','open']){const edge=EDGE[at];
        if(at==='area'){if(L.all.some(c=>c.gdA&&ok(c)))L.all.forEach(c=>{if(c.gdA&&ok(c))cand.push({c,a:0,b:0,all:1})})}
        else if(edge)L.all.forEach(c=>{if(ok(c))D4.forEach(([a,b])=>{if(edge(c,C[c.i+a]?.[c.j+b],a,b))cand.push({c,a,b})})});
        else L.all.forEach(c=>{const n=ok(c)?open(c):0;if(n>=3)cand.push({c,a:0,b:0,n})});
        if(cand.length)break}
      /* the lots nearest the middle of the town first (where they are seen), shuffled a little; one spot a lot, and no two picked lots side by side */
      cand.forEach(s=>s.sc=Math.hypot(WX(s.c.i)+.5,WX(s.c.j)+.5)*(.7+.6*q())-(s.n||0)*.15);cand.sort((u,v)=>u.sc-v.sc);
      for(const s of cand){if(!s.all&&GDS_.size>=K.n)break;if(GDS_.has(s.c)||!s.all&&[...GDS_.keys()].some(c=>Math.abs(c.i-s.c.i)+Math.abs(c.j-s.c.j)<2))continue;GDS_.set(s.c,s)}
      return GDS_}
    /* is a plant of radius r at (x,z) clear of every tree crown (about .42 of a tree's size out from its trunk) and of every flight of steps */
    function gdnFree(x,z,r){if(!GCR_){GCR_=[];L.all.forEach(c=>{if(c.o?.k==='t')c.o.tr.forEach(t=>GCR_.push([WX(c.i)+t.u,WX(c.j)+t.v,.42*t.s+.05]))})}
      return !onSteps(x,z,r)&&!GCR_.some(([cx,cz,cr])=>Math.hypot(x-cx,z-cz)<cr+r)}
    /* n points along a spot's strip, from -len/2 to len/2 along its side and inn in from it (a spot with no side: across the lot's middle), each kept only where gdnFree(r) */
    function gdnRow(s,x0,z0,inn,n,len,r){const P=[];for(let k=0;k<n;k++){const t=n>1?-len/2+len*k/(n-1):0,p=s.a?[x0+s.a*(.5-inn),z0+t]:s.b?[x0+t,z0+s.b*(.5-inn)]:[x0+t,z0];if(gdnFree(p[0],p[1],r))P.push(p)}return P}
    function gdnDraw(c,x0,ty,z0){c.gdn=1;gdnKinds()[T.gk].draw(GDS_.get(c),x0,ty,z0,rng(c.i*977+c.j*131+7))}
    /* the parts plants are made of, added to the town's merged meshes: a round stem from a to b, turned on its own axis by an angle from where it ends (stems from one root never share a face); a leaf (a thin ellipsoid) from its base out along yaw, tipped down by dip;
       gVC: a part in vertex colours (the town's snow never whitens it: a bloom in the snow stays red) */
    function gRod(a,b,r,col,n=5){const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),l=d.length(),g=new THREE.CylinderGeometry(r*.75,r,l,n).rotateY(Math.abs(Math.sin(b[0]*12.99+b[1]*37.72+b[2]*78.23)*43758.55)%1*6.28);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));put(g.translate((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2),col)}
    /* gBall: a squashed ball, turned by an angle from where it stands, so no two balls ever lie face to face; vc: in vertex colours (gVC) */
    function gBall(r,x,y,z,col,sy=1,d=0,vc){const h=Math.abs(Math.sin(x*12.99+y*37.72+z*78.23+r*311.7)*43758.55)%1,g=new THREE.IcosahedronGeometry(r,d).rotateX(h*6.28).rotateY(h*39.5).scale(1,sy,1).translate(x,y,z);if(vc)gVC(g,col);else put(g,col)}
    function gLeaf(x,y,z,len,w,yaw,dip,col){put(new THREE.IcosahedronGeometry(.5,0).scale(len,w*.18,w).translate(len/2,0,0).rotateZ(-dip).rotateY(yaw).translate(x,y,z),col)}
    function gVC(g,col){const n=g.attributes.position.count,cl=new THREE.Color(col),a=new Float32Array(n*3);for(let i=0;i<n;i++)cl.toArray(a,i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));put(g,'#ffffff',{vertexColors:true})}
    function gdnKinds(){return {/*[garden kinds]*/}}

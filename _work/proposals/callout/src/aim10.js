    /* 10: where a card points: on the thing it names, at its top. A thing that moves (a person, a car, an animal, a boat, the train): the top of its box, in its own frame.
       A landmark's own card: its main thing (the largest solid part, with what stands on it: the fountain, the building), the top over its middle; a part told apart
       (the towers, the shops, the hall's fountain, the ambulance, the crane's mast): that part, the top over the tap. A building or a tree of the town: the top over the tap.
       Flat ground (a street, a lawn, the sea): the tap itself. pt.bb gives the thing's box, so a card can be set clear of it */
    const AFLAT=new Set(['road','traffic','lawn','sea','river','field','fields','earth','rock','whale','fall','lake','bridge','water','plaza','rail','beach','snow','flowers','mountain','hill','calm']);
    const ADR=new THREE.Raycaster(),AIM=new THREE.Matrix4(),AV=new THREE.Vector3(),lw=v=>world.localToWorld(v),wbox=b=>b.clone().applyMatrix4(world.matrixWorld);
    const AMBP=new THREE.Vector3(.83,.023,-.054),APART={nt_tower:l=>l.z<-.26&&l.x<.2&&!(Math.abs(l.x-.54)<.1&&Math.abs(l.z+.74)<.1),nt_shops:l=>l.z>.04,hall_fountain:l=>Math.abs(l.x+.6)<.17&&Math.abs(l.z-.3)<.17,
      car_ambulance:l=>Math.hypot(l.x-AMBP.x,l.z-AMBP.z)<.09,crane:l=>Math.abs(l.x-.54)<.1&&Math.abs(l.z+.74)<.1};
    /* a landmark's meshes, each with its box (in the world's own frame) and its middle in the landmark's frame; mov: part of a person, a car, an animal or a tree */
    function lmMeshes(top){if(top.userData.aimM)return top.userData.aimM;const L=[];world.updateMatrixWorld(true);AIM.copy(world.matrixWorld).invert();
      top.traverse(m=>{if(!m.isMesh)return;let mov=false;for(let q=m;q&&q!==top;q=q.parent){if(q.visible===false)return;if(q.userData.person||q.userData.rvCar||q.userData.sp||q.userData.tree||q.userData.bird)mov=true}
        if(m.material&&m.material.transparent&&m.material.opacity<.3)return;const b=new THREE.Box3().setFromObject(m).applyMatrix4(AIM);if(b.isEmpty())return;
        const c=b.getCenter(new THREE.Vector3());L.push({m,b,c,s:b.getSize(new THREE.Vector3()),l:top.worldToLocal(lw(c.clone())),mov})});
      return top.userData.aimM=L}
    /* the top of a set of meshes over a point (x, z of the world's frame), or over their middle; with their box */
    function aimOn(sel,x,z){if(!sel.length)return null;const B=new THREE.Box3();sel.forEach(e=>B.union(e.b));const c=B.getCenter(new THREE.Vector3());if(x===undefined){x=c.x;z=c.z}
      const O=lw(new THREE.Vector3(x,B.max.y+.5,z)),D=lw(new THREE.Vector3(x,B.max.y-.5,z)).sub(O).normalize();ADR.set(O,D);ADR.far=50;ADR.camera=camera;
      const h=ADR.intersectObjects(sel.map(e=>e.m),false)[0];let p;if(h)p=world.worldToLocal(h.point.clone());else{const t=sel.reduce((a,e)=>e.b.max.y>a.b.max.y?e:a);p=new THREE.Vector3(t.c.x,t.b.max.y,t.c.z)}
      const f=()=>lw(W.copy(p));f.bb=()=>wbox(B);return f}
    const inXZ=(e,x,z,m=0)=>x>e.b.min.x-m&&x<e.b.max.x+m&&z>e.b.min.z-m&&z<e.b.max.z+m;
    /* a landmark's main thing: the largest solid part (not the ground of its plot, not a lamp or a bench), with all that stands within it */
    function aimMain(top){const L=lmMeshes(top),A=new THREE.Box3();L.forEach(e=>A.union(e.b));const S=A.getSize(new THREE.Vector3());let best=null,bv=0;
      const st=L.filter(e=>!e.mov&&!(e.s.x>.7*S.x&&e.s.z>.7*S.z));st.forEach(e=>{if(e.s.y<.03)return;const v=e.s.x*e.s.y*e.s.z;if(v>bv){bv=v;best=e}});if(!best)return null;
      const bx=best.b,sel=st.filter(e=>e.b.min.x>bx.min.x-.03&&e.b.max.x<bx.max.x+.03&&e.b.min.z>bx.min.z-.03&&e.b.max.z<bx.max.z+.03);return aimOn(sel)}
    /* the landmark group a cell of the layout belongs to (the one nearest its plot's middle) */
    function lmGroup(c){const r=c.o.ref,S=r.S||2,N=TT?TT.lay.N:town.lay.N,x=r.gi-1-N/2+S/2,z=r.gj-1-N/2+S/2;let g=null,d=S*.75;
      world.children.forEach(o=>{if(!o.userData.rvLm)return;const p=o.position,e=Math.hypot(p.x-x,p.z-z);if(e<d){d=e;g=o}});return g}
    function aimHit(T,i,k,fo,lp){const up=[];for(let q=i.object;q&&q!==world;q=q.parent)up.push(q);const top=up[up.length-1];let f=null;
      if(fo){fo.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(fo),c=b.getCenter(new THREE.Vector3()),off=fo.worldToLocal(new THREE.Vector3(c.x,b.max.y,c.z));
        f=()=>fo.localToWorld(W.copy(off));f.bb=()=>new THREE.Box3().setFromObject(fo);return {k,pt:f}}
      if(top&&top.userData.rvLm){const L=lmMeshes(top),pr=APART[k];
        if(pr){const sel=L.filter(e=>pr(e.l)),sub=sel.filter(e=>inXZ(e,lp.x,lp.z,.005));f=sub.length?aimOn(sub,lp.x,lp.z):aimOn(sel)}
        else if(!AFLAT.has(k)&&!/^(tree|snow|forest|bench|lamp|person|flowers)$/.test(k))f=aimMain(top);
        if(f)return {k,pt:f}}
      if(!AFLAT.has(k)){/* the column over the tap (a hair into the thing, along the view) */const d=lp.clone().sub(world.worldToLocal(camera.position.clone())).setY(0).normalize().multiplyScalar(.012),x=lp.x+d.x,z=lp.z+d.z;
        world.updateMatrixWorld(true);ADR.set(lw(new THREE.Vector3(x,lp.y+2.5,z)),new THREE.Vector3(0,-1,0).transformDirection(world.matrixWorld));ADR.far=50;ADR.camera=camera;
        const h=ADR.intersectObject(world,true).find(h=>{const o=h.object;if(!o.isMesh||puff(o)||o.isInstancedMesh&&o.material.transparent)return false;for(let q=o;q;q=q.parent)if(q.visible===false||q.userData.bird)return false;return !(o.material&&o.material.transparent&&o.material.opacity<.3)});
        if(h){const p=world.worldToLocal(h.point.clone());if(p.y>=lp.y-.02&&p.y<lp.y+2){const y0=Math.min(lp.y,p.y-.1);f=()=>lw(W.copy(p));
          f.bb=()=>wbox(new THREE.Box3(new THREE.Vector3(x-.07,y0,z-.07),new THREE.Vector3(x+.07,p.y,z+.07)));return {k,pt:f}}}}
      f=()=>lw(W.copy(lp));return {k,pt:f}}
    /* a box on the stage: its screen rectangle */
    function scrRect(b){let l=1e9,r=-1e9,t=1e9,bt=-1e9,n=0;for(let a=0;a<8;a++){const q=proj(AV.set(a&1?b.max.x:b.min.x,a&2?b.max.y:b.min.y,a&4?b.max.z:b.min.z),0);if(!q)continue;n++;l=Math.min(l,q.x);r=Math.max(r,q.x);t=Math.min(t,q.y);bt=Math.max(bt,q.y)}return n?{l,r,t,b:bt}:null}

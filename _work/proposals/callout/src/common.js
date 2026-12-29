  /* [callout] once the town stands: which character of the name became what, shown at the thing itself (a cream speech bubble, the character in red as in the
     opening's chips). Anchors are found on the finished town: a landmark's top, a cell of the sea, river, field, grove or pond, the summit, a flying bird, the sun,
     the moon or the first star; a thing of the whole sky (a clear sky, the stars) is shown in the sky at the top of the view. Nothing here draws from the town's
     random stream or changes the town */
  R3.co=(()=>{
    const fig=$('fig'),L=document.createElement('div'),SV='http://www.w3.org/2000/svg',svg=document.createElementNS(SV,'svg');L.className='co';L.setAttribute('aria-hidden','true');L.appendChild(svg);fig.insertBefore(L,$('home'));
    const ray=new THREE.Raycaster(),DN=new THREE.Vector3(0,-1,0),V=new THREE.Vector3(),W=new THREE.Vector3(),F=new THREE.Vector3();
    let items=[],tm=[],live=()=>false;
    const later=(f,ms)=>tm.push(setTimeout(()=>{if(live())f()},ms)),clear=()=>{tm.forEach(clearTimeout);tm=[]};
    /* the ground or roof right under a point: the first solid surface (no bird, no cloud puff, no sprite, no hidden part) */
    const puff=o=>o.geometry&&o.geometry.type==='SphereGeometry'&&o.material&&o.material.roughness===1&&o.material.emissiveIntensity>0&&o.parent&&o.parent.parent===world;
    const solid=o=>{if(!o.isMesh||puff(o))return false;for(let q=o;q;q=q.parent)if(q.visible===false||q.userData.bird)return false;return true};
    const topAt=(x,z,y0)=>{world.updateMatrixWorld(true);ray.set(world.localToWorld(V.set(x,60,z)),DN);ray.far=200;ray.camera=camera;/* sprites (the lamps' glows) need it */const h=ray.intersectObject(world,true).find(i=>solid(i.object));return h?world.worldToLocal(h.point.clone()).y:y0};
    /* the one cell of a set that stands for it: the one nearest the set's middle, a little toward the starting view's side */
    const rep=cs=>{if(!cs.length)return null;const m=cs.reduce((a,c)=>[a[0]+c.i/cs.length,a[1]+c.j/cs.length],[0,0]);let b=null,bs=1e9;cs.forEach(c=>{const s=Math.hypot(c.i-m[0],c.j-m[1])-.12*(c.i+c.j);if(s<bs){bs=s;b=c}});return b};
    const cellPt=(c,water)=>{const n=town.lay.N,x=c.i-n/2+.5,z=c.j-n/2+.5;return [x,water?.2:topAt(x,z,c.e*.3)+.08,z]};
    const fixed=p=>{const q=new THREE.Vector3(...p);return ()=>world.localToWorld(W.copy(q))};
    /* where each character's thing is: a function giving its point in the world (null: not there now), or 'sky' */
    function where(T,h,lab){const Lay=T.lay,all=Lay.all,e=h.e[4],f=e.fx||[],cells=q=>all.filter(q),at=(cs,water)=>{const c=rep(cs);return c?fixed(cellPt(c,water)):null};
      const mv=f=>{f.mv=1;return f},spr=s=>s?mv(()=>s.material.opacity>.25?W.copy(s.position):null):null;
      const bird=()=>{const b=[];world.traverse(o=>{if(o.userData.bird)b.push(o)});return b.length?mv(()=>world.localToWorld(W.copy(b[0].position))):null};
      const summit=()=>{const mx=Math.max(...all.map(c=>c.e));return at(cells(c=>c.e===mx&&!isW(c)))};
      const mid=()=>at(cells(c=>!isW(c)&&Math.abs(c.i-Lay.N/2)<3&&Math.abs(c.j-Lay.N/2)<3))||summit();
      /* single characters with their own picture (as their label says): the first star, the crescent, the new moon's stars, the Dipper, the comet, the calm sea, the whale, the fall, the lake */
      const CV={'一':['estar','star'],'壱':['estar','star'],'三':['crescent','moon'],'朔':['nomoon','sky'],'斗':['dipper','sky'],'彗':['comet','sky'],'凪':['calm','sea'],'鯨':['whale','sea'],'滝':['fall','hill'],'湖':['lake','lake'],'雲':[null,'sky']}[h.src];
      if(CV&&(!CV[0]||T.cv.has(CV[0]))){const k=CV[1];if(k==='star')return spr(estar)||'sky';if(k==='moon')return spr(moon)||'sky';if(k==='sea')return at(cells(c=>c.t==='sea'),1)||'sky';if(k==='hill')return summit();if(k==='lake')return at(cells(c=>c.pond))||summit();return 'sky'}
      if(e.lm){const cs=cells(c=>c.o&&c.o.k==='lm'&&c.o.ref&&c.o.ref.lm===e.lm);if(cs.length){const r=cs[0].o.ref,S=r.S||2,x0=r.gi-1-Lay.N/2,z0=r.gj-1-Lay.N/2;let y=-9;
          for(let a=.2;a<S;a+=(S-.4)/4)for(let b=.2;b<S;b+=(S-.4)/4)y=Math.max(y,topAt(x0+a,z0+b,-9));return fixed([x0+S/2,Math.max(y,cs[0].e*.3)+.03,z0+S/2])}}
      if(f.includes('birds'))return bird()||'sky';
      if(f.includes('boats'))return at(cells(c=>c.o&&c.o.k==='boat'),1)||at(cells(c=>c.t==='sea'),1);
      if(f.includes('flowers')||e.sflk)return at(cells(c=>c.fld))||at(cells(c=>c.flw))||at(cells(c=>c.pond))||mid();
      if(f.includes('fields'))return at(cells(c=>c.t==='field'))||mid();
      if(f.includes('orchard'))return at(cells(c=>c.o&&c.o.k==='orc'))||mid();
      if(f.includes('bamboo'))return at(cells(c=>c.o&&c.o.k==='bam'))||mid();
      if(f.includes('forest'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();
      if(f.includes('lake'))return at(cells(c=>c.pond))||mid();
      if(f.includes('traffic'))return at(cells(c=>c.t==='road'))||mid();
      if(f.includes('lights')||e.pal!==undefined)return at(cells(c=>c.o&&c.o.k==='b'))||mid();
      if(e.ter==='海辺')return at(cells(c=>c.t==='sea'),1)||mid();
      if(e.ter==='川沿い')return at(cells(c=>c.t==='river'),1)||mid();
      if(e.ter==='山あい'||e.ter==='丘の上')return summit();
      /* the rainbow: the top of its bow, where it is drawn (round the eye); out of view it shows no bubble */
      if(f.includes('rainbow')){const g=world.children.find(o=>o.isGroup&&o.children.length&&o.children.every(m=>m.geometry&&m.geometry.type==='TorusGeometry'));if(g){const r=g.children[0].geometry.parameters.radius;return mv(()=>g.localToWorld(W.set(0,r,0)))}return 'sky'}
      if(f.includes('stars')||f.includes('fireworks')||f.includes('clear')||f.includes('nocloud'))return 'sky';
      if(e.time==='夕方'||e.time==='朝')return spr(sunSpr)||'sky';
      if(e.time==='夜')return spr(moon)||'sky';
      if(e.season||f.includes('snow'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();
      return f.includes('big')||f.includes('small')?mid():'sky'}
    /* the list for this town: the characters the making-of show named (each once), each with its thing */
    function list(T,hits,lab){return hits.map(h=>{let w;try{w=where(T,h,lab)}catch(err){w='sky'}return {src:h.src,lab:lab(h),pt:w==='sky'?null:w,sky:w==='sky',mv:!!(w&&w.mv)}})}
    /* a point on screen: x, y in the stage's pixels, in = inside the stage (with a margin), or null behind the eye */
    const proj=(p,m=10)=>{const w=cvs.clientWidth,h=cvs.clientHeight;camera.getWorldDirection(F);if(V.copy(p).sub(camera.position).dot(F)<=0)return null;V.copy(p).project(camera);const x=(V.x+1)/2*w,y=(1-V.y)/2*h;return {x,y,in:x>m&&x<w-m&&y>m&&y<h-m,w,h}};
    /* the parts of the stage a bubble keeps off: the town's name card, the view buttons, 「まん中に戻る」 */
    const keepOff=()=>{const r0=L.getBoundingClientRect();return ['.sign','.rot','#home:not(.off)'].map(s=>fig.querySelector(s)).filter(e=>e&&e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [r.left-r0.left-4,r.top-r0.top-4,r.right-r0.left+4,r.bottom-r0.top+4]})};
    const hit=(a,b)=>a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];
    /* a bubble: the character in its red disc, then what it became */
    const bubble=it=>{const d=document.createElement('div');d.className='cob';d.innerHTML=`<b>${esc(it.src)}</b><span>${esc(it.lab)}</span>`;L.appendChild(d);return d};
    /* lays out bubbles over their things: each above its point (below it near the top edge; a thing of the whole sky at the top of the view, its tail up),
       kept inside the stage and off the cards and the other bubbles; a bubble pushed off its point keeps a thin leader line to it. A thing out of view (or gone) shows no bubble */
    function lay(list){const S=keepOff(),out=[],ln=[],w=cvs.clientWidth,h=cvs.clientHeight,ph=w<600,ns=list.filter(o=>o.sky&&o.show).length;let skyX=0;
      list.forEach(it=>{const d=it.el;if(!d)return;let q=null;
        if(it.show&&it.scr)q=it.scr;else if(it.show&&it.sky){const k=skyX++;q={x:w*(k+1)/(ns+1),y:Math.max(ph?60:56,h*.1),sky:1}}else if(it.show){const p=it.pt&&it.pt();q=p&&proj(p);if(q&&!q.in)q=null}
        if(!q){d.style.visibility='hidden';it.vis=0;return}
        const bw=d.offsetWidth,bh=d.offsetHeight,G=ph?10:12;let x=Math.min(w-6-bw,Math.max(6,q.x-bw/2)),y=q.sky?q.y:q.y-G-bh,dn=!!q.sky;
        if(!q.sky&&y<6){y=q.y+(q.bh||0)+G;dn=true}
        for(let k=0;k<24;k++){const r=[x,y,x+bw,y+bh],o=S.concat(out).find(b=>hit(r,b));if(!o)break;const up=y-(r[3]-o[1])-4,dw=o[3]+4;
          if(!dn&&up>6)y=up;else if(dw+bh<h-6){y=dw;dn=true}else x=o[2]+4>w-6-bw?Math.max(6,o[0]-4-bw):o[2]+4}
        out.push([x,y,x+bw,y+bh]);d.style.visibility='visible';it.vis=1;it.at=q;d.style.translate=`${x.toFixed(1)}px ${y.toFixed(1)}px`;
        const tx=Math.min(bw-16,Math.max(16,q.x-x));d.style.setProperty('--tx',tx.toFixed(1)+'px');d.classList.toggle('dn',dn);
        if(!q.sky&&!it.scr){const ty=dn?y-G+2:y+bh+G-2,far=Math.hypot(q.x-(x+tx),q.y-ty)>3;ln.push(`<circle cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="${ph?3.5:4}"/>`+(far?`<line x1="${q.x.toFixed(1)}" y1="${q.y.toFixed(1)}" x2="${(x+tx).toFixed(1)}" y2="${(dn?y:y+bh).toFixed(1)}"/>`:''))}});
      svg.innerHTML=ln.join('')}

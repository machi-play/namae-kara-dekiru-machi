      /* [newparts] launch sites for the comparison (#B1..#B3; #B0 is the app unchanged).
         #B1 a flat steel launch barge (台船) on the water, racks of mortar tubes on its deck; one yakatabune moored at least two cells away, watching.
         #B2 a launch rack on a concrete pad on the bank (河川敷・岸壁) next to the water; the yakatabune on the water, watching.
         #B3 as #B1 plus two smaller spectator boats. In winter there is no yakatabune at all (no boats, no lanterns); the fireworks stay. */
      /* E: how a burst opens. #E0 the app's flat disc turned to the camera; #E1 a sphere of streaks in the world (立体の菊); #E2 as E1, the second shell a peony (牡丹).
         NPfwT marks the burst animations so the page can time them; NPfp records every launch / spectator boat's plan footprint for the clearance check. */
      const NPE=(window.__NP||{}).E|0,NPfwT=f=>{f.fw=1;return f},NPfp=(k,x,z,r,fp)=>{(window.__npInfo.fp=window.__npInfo.fp||[]).push({k,x,z,r,fp})};window.__npInfo.sails=(L.sails||[]).map(a=>a.slice());window.__npL={N,cells:L.all.filter(c=>isW(c)).map(c=>[c.i,c.j,c.t,c.rail?1:0])};
      const NPpads=new Map(),NPw=T.season==='冬',NPland=c=>c&&!isW(c)&&(c.t==='grass'||c.t==='sand')&&!c.o&&!c.fld&&!c.rail&&!c.wet&&!c.pond&&!c.grv&&!c.bsn;
      const NPdirs=c=>[[1,0,0],[-1,0,Math.PI],[0,1,-Math.PI/2],[0,-1,Math.PI/2]].filter(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return n&&isW(n)});
      const NPbob=(grp,base,amp,ph)=>anim.push(t=>{grp.position.y=base+Math.sin(t*.0013+ph)*amp});
      const NPtubes=(A,x0,y0,z0,nx,nz,col='#3b4a3f')=>{for(let a=0;a<nx;a++)for(let b=0;b<nz;b++)A.geo(new THREE.CylinderGeometry(.013,.013,.05,10).translate(x0+(a-(nx-1)/2)*.032,y0+.025,z0+(b-(nz-1)/2)*.034),col)};
      const NPbarge=site=>{const FPb=FWsel.get(site),grp=new THREE.Group(),cx=FPb?FPb.x:WX(site.i)+.5,cz=FPb?FPb.z:WX(site.j)+.5,wd=NPdirs(site);grp.position.set(cx,WY,cz);grp.rotation.y=FPb?FPb.r:wd.length?wd[(site.i+site.j)%wd.length][2]:0;NPfp('barge',cx,cz,grp.rotation.y,FWbar);
        const A=npAcc();A.box(.66,.07,.3,'#6b3a2e',0,-.035,0);A.box(.64,.006,.28,'#8b8d90',0,.035,0);/* hull and deck plate */
        A.box(.04,.012,.3,'#2f3134',-.31,.041,0);A.box(.59,.012,.016,'#2f3134',.005,.041,.137);A.box(.59,.012,.016,'#2f3134',.005,.041,-.137);/* a low coaming round the deck edge (the side strips butt against the end strip) */
        const slots=[];[-.21,-.01,.19].forEach(x=>{A.box(.14,.012,.2,'#8a6a44',x,.041,0);NPtubes(A,x,.053,0,4,2);slots.push({local:new THREE.Vector3(x,.103,0)})});
        A.box(.05,.07,.08,'#d9d4c8',.294,.041,.07);A.box(.06,.01,.09,'#5b5f66',.294,.111,.07);/* the crew's small cabin at the far end */
        A.mesh(grp);world.add(grp);NPbob(grp,WY,.003,site.i+site.j);window.__npFoc['launch'+NPpads.size]={p:new THREE.Vector3(cx,WY+.1,cz),face:grp.rotation.y};return {grp,slots,n:0,cells:[site]}};
      const NPbank=site=>{for(let r=1;r<=2;r++){const L2=[];for(let a=-r;a<=r;a++)for(let b=-r;b<=r;b++){if(Math.max(Math.abs(a),Math.abs(b))!==r)continue;const c=C[site.i+a]?.[site.j+b];if(NPland(c)&&[[1,0],[-1,0],[0,1],[0,-1]].some(([u,v])=>{const n=C[c.i+u]?.[c.j+v];return n&&isW(n)}))L2.push(c)}
          L2.sort((p,q)=>(Math.abs(p.i-site.i)+Math.abs(p.j-site.j))-(Math.abs(q.i-site.i)+Math.abs(q.j-site.j))||p.i-q.i||p.j-q.j);if(L2.length)return L2[0]}return null};
      const NPrack=(land,site)=>{const grp=new THREE.Group(),cx=WX(land.i)+.5,cz=WX(land.j)+.5,ty=topY(land);
        /* face the water: the nearest water neighbour */const wv=[[1,0],[-1,0],[0,1],[0,-1]].find(([u,v])=>{const n=C[land.i+u]?.[land.j+v];return n&&isW(n)})||[0,1];
        grp.position.set(cx+wv[0]*.22,ty,cz+wv[1]*.22);grp.rotation.y=Math.atan2(wv[0],wv[1]);
        const A=npAcc();A.box(.46,.02,.24,'#b9b4aa',0,0,0);const slots=[];[-.15,0,.15].forEach(x=>{A.box(.12,.012,.18,'#8a6a44',x,.02,0);NPtubes(A,x,.032,0,3,2);slots.push({local:new THREE.Vector3(x,.082,0)})});
        A.box(.46,.05,.01,'#c9c3b4',0,.02,-.115);/* a low blast screen on the land side */
        A.mesh(grp);world.add(grp);grp.updateMatrix();/* the grass tufts and flowers on the pad's footprint are cleared once the town's buffers are built */NPclr.push({M:grp.matrix.clone(),hx:.23+.05,hz:.12+.05});window.__npFoc['launch'+NPpads.size]={p:new THREE.Vector3(grp.position.x,ty+.1,grp.position.z),face:grp.rotation.y};return {grp,slots,n:0,cells:[land]}};
      const NPlaunch=(site,b)=>{let land=null;if(NPB===2&&isW(site))land=NPbank(site);if(!isW(site))land=site;
        const key=land?'L'+land.i+','+land.j:'W'+site.i+','+site.j;let P=NPpads.get(key);if(!P){P=land?NPrack(land,site):NPbarge(site);NPpads.set(key,P)}
        const k=P.n++%P.slots.length,sl=P.slots[k],fl=new THREE.Sprite(new THREE.SpriteMaterial({map:FGT,color:'#ffd99a',transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false,opacity:0}));
        fl.position.copy(sl.local);fl.position.y+=.05;fl.scale.setScalar(.4);P.grp.add(fl);P.grp.updateMatrix();const wp=sl.local.clone().applyMatrix4(P.grp.matrix);
        return {x:wp.x,z:wp.z,y:wp.y,pad:{userData:{f:fl,w:false},position:new THREE.Vector3()}}};
      /* spectator boats: water cells with water on both sides along one axis (the boat lies along it, inside its own cell), 2 or more cells from every launch site and from each other */
      const NPspect=()=>{if(NPw)return;const used=[...NPpads.values()].flatMap(P=>P.cells),n=NPB===3?3:1,boats=[],dist=(c,l)=>Math.min(9,...l.map(o=>Math.max(Math.abs(o.i-c.i),Math.abs(o.j-c.j))));
        const ld=c=>{let d=9;L.all.forEach(o=>{if(!isW(o)){const e=Math.max(Math.abs(o.i-c.i),Math.abs(o.j-c.j));if(e<d)d=e}});return d};
        const cand=L.all.filter(c=>isW(c)&&c.t!=='bridge'&&!c.rail).map(c=>{const ax=[[1,0],[0,1]].find(([a,b])=>{const p=C[c.i+a]?.[c.j+b],q=C[c.i-a]?.[c.j-b];return p&&q&&isW(p)&&isW(q)});return ax?{c,ax}:null}).filter(Boolean);
        for(let k=0;k<n;k++){const sc0=k?.7:1,fpS={x0:-.52*sc0,x1:.52*sc0,hw:.19*sc0},ok=cand.filter(({c,ax})=>dist(c,used)>=2&&(!boats.length||dist(c,boats.map(o=>o.c))>=2)&&FWok(WX(c.i)+.5,WX(c.j)+.5,ax[0]?0:Math.PI/2,fpS)).sort((p,q)=>(Math.abs(dist(p.c,used)-3)-Math.abs(dist(q.c,used)-3))||(ld(p.c)-ld(q.c))||((p.c.i*31+p.c.j*17)%7-(q.c.i*31+q.c.j*17)%7));
          const o=ok[0];if(!o)break;boats.push(o);const sc=k?.7:1,yb=mkYB(!k,true);yb.scale.setScalar(sc);const grp=npMerge(yb);grp.position.set(WX(o.c.i)+.5,WY,WX(o.c.j)+.5);grp.rotation.y=o.ax[0]?0:Math.PI/2;world.add(grp);FWocc.push({x:grp.position.x,z:grp.position.z,r:grp.rotation.y,fp:fpS});NPfp('spect',grp.position.x,grp.position.z,grp.rotation.y,fpS);NPbob(grp,WY,.004,k*2.1);
          window.__npFoc['boat'+k]={p:new THREE.Vector3(grp.position.x,WY+.15,grp.position.z),face:grp.rotation.y}}
        window.__npInfo.boats=boats.length;window.__npInfo.pads=NPpads.size};

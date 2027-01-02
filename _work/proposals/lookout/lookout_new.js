      else if(k==='lookout'){/* [lookout] 展望台・見晴らし公園: a hilltop park on the town's top level. The site is paved; its gate is on the street side (+z), where the footpath comes up,
           at u = R.lgu; the view is the side with the most open drop round the site (R.lv, never the gate's side). Everything that looks out stands in the view's frame (vg: +z toward the view, x across it),
           and nothing stands in the way in from the gate. Variants (LKOPT.v): 1 a wooden lookout deck with a rest house (東屋), 2 an open terrace with a stone parapet and an orientation table (方位盤),
           3 a slim octagonal timber lookout tower with a gallery (回廊) */
        const R=curRef,gu=R.lgu,[vx,vz]=R.lv,V=LKOPT.v,vg=new THREE.Group();vg.rotation.y=Math.atan2(vx,vz);g.add(vg);
        const inV=f=>{const n=g.children.length;f();g.children.slice(n).forEach(o=>{if(o!==vg){g.remove(o);vg.add(o)}})},
          /* the way in from the gate, in the view's frame: the strip .26 either side of the gate's line, from the gate to .25 in from the front edge */
          toV=(u,v)=>[u*vz-v*vx,u*vx+v*vz],cr=[toV(gu-.26,.25),toV(gu+.26,1.1)],X0=Math.min(cr[0][0],cr[1][0]),X1=Math.max(cr[0][0],cr[1][0]),Z0=Math.min(cr[0][1],cr[1][1]),Z1=Math.max(cr[0][1],cr[1][1]),
          clear=(x,z,r)=>x+r<=X0||x-r>=X1||z+r<=Z0||z-r>=Z1,pick=(sl,r)=>sl.filter(([x,z])=>clear(x,z,r)),
          wood='#b9865a',woodD='#8a5f3c',iron='#3d4a45',stone='#d9d2c4',pave=winter?'#ebe8e2':V===2?'#dcd3c4':'#e3d4b4'/* 2: stone flags; 1 and 3: the warm decomposed-granite gravel (真砂土) of Japanese park paths */,soil=winter?'#eef2f6':'#7a5a40',
          cherry=()=>winter?'#f38db3':undefined/* the landmark tree helper by season: blossom, green, autumn leaves, bare in winter */,maple=()=>T.season==='秋'?'#d8452c':T.season==='春'?'#8cc85a':undefined;
        /* the paving: one slab over the plot, a stone kerb round it a hair lower; both are let a little into the ground, so their undersides stay off the feet of what stands on them */
        B(1.9,.022,1.9,stone,0,-.006,0,{},false);B(1.86,.029,1.86,pave,0,-.009,0,{},false);
        /* the gate: two stone posts either side of the way in, the park's name on a board on the one further from the plot's middle */
        {const sd=gu>0?1:-1;[-1,1].forEach(e=>B(.05,.2,.05,stone,gu+e*.23,.02,.9));const bx=gu+sd*.23;B(.012,.1,.012,woodD,bx+sd*.06,.02,.91,{},false);B(.012,.1,.012,woodD,bx+sd*.16,.02,.91,{},false);
          B(.13,.06,.012,'#f3eee2',bx+sd*.11,.12,.91,{},false);sign('見晴らし公園','#3f5d3a','#ffffff',.12,.05,bx+sd*.11,.15,.921)}
        /* a bench of slats on two iron ends, its back to py's -z, facing +z */
        const bench=(px,pz,ry,py=.02)=>{const b=new THREE.Group();b.position.set(px,py,pz);b.rotation.y=ry;vg.add(b);const M=(w,h,d,c,x2,y2,z2)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat(c));m.position.set(x2,y2+h/2,z2);m.castShadow=true;b.add(m)};
          M(.2,.014,.055,wood,0,.05,0);M(.2,.04,.012,wood,0,.07,-.026);[-1,1].forEach(e=>M(.014,.05,.05,iron,e*.08,0,0))};
        /* a railing: posts and two rails between two points of the view's frame, at height y; a run that meets another at a corner leaves that post to it (first/last: false),
           and the rails stop inside the end posts, so where runs meet nothing lies on anything else */
        const rail=(x0,z0,x1,z1,y,h=.12,col=iron,first=true,last=true)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.max(1,Math.round(L/.18)),ry=Math.atan2(x1-x0,z1-z0);
          for(let q=first?0:1;q<=(last?n:n-1);q++){const t=q/n;inV(()=>CY(.009,.009,h,6,col,x0+(x1-x0)*t,y,z0+(z1-z0)*t))}
          [[h,.01],[h*.5,.006]].forEach(([yy,s])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(s,s,L-.012),mat(col));m.position.set((x0+x1)/2,y+yy,(z0+z1)/2);m.rotation.y=ry;m.castShadow=true;vg.add(m)})};
        /* the coin telescope: a post, a head tilted up toward the view, a yellow coin box */
        const scope=(px,pz,py)=>{inV(()=>{CY(.012,.018,.13,8,'#5d8a6a',px,py,pz);B(.03,.03,.022,'#f2c12e',px,py+.07,pz-.022,{},false)});const h=new THREE.Mesh(new THREE.CylinderGeometry(.016,.022,.09,10).rotateX(Math.PI/2-.25),mat('#5d8a6a'));h.position.set(px,py+.15,pz+.01);h.castShadow=true;vg.add(h)};
        /* a park lamp (lit at night) and a low tree, in the view's frame */
        const lampV=(x,z)=>inV(()=>lamp(x,z)),treeV=(x,z,h,c)=>inV(()=>tree(x,z,h,c));
        /* trees and lamps go only where the way in is clear */
        const side=pick([[.52,-.52],[-.52,-.52]],.3)[0]||null,far=([x,z])=>!side||Math.hypot(x-side[0],z-side[1])>.5,corner=pick([[-.8,.8],[.8,.8],[-.8,-.8],[.8,-.8]],.16).filter(far),
          /* more trees along the edges away from the view, where the way in and the rest house leave room */
          edge=pick([[-.82,-.25],[.82,-.25],[0,-.82]],.16).filter(far);
        if(V===1){/* after the wooden lookout decks of hilltop parks (e.g. 卯辰山公園 見晴らし台, Kanazawa): a timber deck raised on posts at the edge, railed on three sides, two steps up at the front; benches and a coin telescope on it; a small square rest house (東屋) with a pyramid roof behind */
          /* the deck spans x dl..dr; where the way in from a gate near the view's corner would cross it, it stops short of the way */
          const dy=.14,dz0=.3,dz1=.92;let dl=-.56,dr=.56;if(Z1>dz0&&Z0<dz1&&X1>dl&&X0<dr){if(X0+X1<0)dl=X1+.04;else dr=X0-.04}
          const cx=(dl+dr)/2,wide=dr-dl>.9,sx0=Math.max(dl+.03,cx-.17),sx1=Math.min(dr-.03,cx+.17);
          inV(()=>{B(dr-dl,.03,dz1-dz0,wood,cx,dy-.03,(dz0+dz1)/2);for(let x=cx-Math.floor((dr-cx-.03)/.24)*.24;x<dr-.03;x+=.24)B(.004,.006,dz1-dz0-.02,woodD,x,dy-.0028,(dz0+dz1)/2,{},false);
            [dl+.04,cx,dr-.04].forEach(x=>[dz0+.04,dz1-.04].forEach(z=>CY(.022,.022,dy-.03-.02,6,woodD,x,.02,z)));
            [[.06,.2],[.1,.255]].forEach(([h,z])=>B(.3,h-.02,.055,wood,cx,.02,z))});
          rail(dl+.01,dz1-.01,dr-.01,dz1-.01,dy,.12,woodD);[[dl+.01,sx0],[dr-.01,sx1]].forEach(([e,f])=>{rail(e,dz0+.01,e,dz1-.01,dy,.12,woodD,true,false);rail(e,dz0+.01,f,dz0+.01,dy,.12,woodD,false)});
          (wide?[cx-.27,cx+.27]:[cx]).forEach(x=>bench(x,.5,0,dy));scope(cx,.8,dy);
          if(side){const [sx,sz]=side;/* the rest house: four posts, a pyramid roof, a bench along its back and a low table */
            inV(()=>{B(.48,.012,.48,stone,sx,.02,sz,{},false);[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b])=>CY(.014,.014,.26,6,woodD,sx+a*.2,.032,sz+b*.2));
              B(.44,.014,.44,woodD,sx,.29,sz,{},false);const rf=CY(0,.34,.15,4,'#5f6e6a',sx,.304,sz);rf.rotation.y=Math.PI/4;
              /* the hips (隅棟) and the finial (宝珠) in dark tile; in winter, as after a light snowfall on a park azumaya, the snow lies on the slopes and thins to nothing
                 4 cm short of the eaves (its edge rests on the roof, its top 12 mm deep under the finial), so the dark eaves, hips and finial still draw the roof against the white ground */
              [[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b])=>rod(sx+a*.2404,.31,sz+b*.2404,sx,.46,sz,.008,'#3e4643'));CY(.01,.017,.032,8,'#3e4643',sx,.448,sz);
              if(winter){rf.userData.nosnow=1;CY(0,.2*Math.SQRT2,.137,4,'#f1f4f7',sx,.329,sz,{},false).rotation.y=Math.PI/4}
              B(.3,.02,.08,wood,sx,.08,sz-.12);[-1,1].forEach(e=>B(.02,.048,.06,woodD,sx+e*.12,.032,sz-.12));CY(.06,.06,.012,10,wood,sx,.1,sz+.04);CY(.014,.018,.07,6,woodD,sx,.032,sz+.04)});
            if(lit)inV(()=>{B(.03,.04,.03,winLit,sx,.24,sz,lampE,false);const sp=new THREE.Sprite(glowMat);sp.position.set(sx,.26,sz);sp.scale.setScalar(.35);g.add(sp)})}
          corner.forEach(([x,z],q)=>treeV(x,z,.46,q%2?maple():cherry()));edge.forEach(([x,z],q)=>treeV(x,z,.42,q%2?cherry():maple()));pick([[-.82,.1],[.82,.1]],.06).forEach(([x,z])=>lampV(x,z))}
        else if(V===2){/* after the terraces of hilltop parks with a view over the harbour (港の見える丘公園 展望台, Yokohama): pale stone paving, a low stone parapet with an iron railing along the edge,
             benches facing out over it, an orientation table (方位盤) in the middle, rose beds and a pergola behind, cherries and maples at the corners */
          let pa=-.92,pb=.92;{const sd=gu>0?1:-1,G=[gu-.27,gu+.27,gu+sd*.42].flatMap(u=>[.86,.95].map(v=>toV(u,v))),gx0=Math.min(...G.map(p=>p[0]))-.03,gx1=Math.max(...G.map(p=>p[0]))+.03;
            if(Math.max(...G.map(p=>p[1]))>.83&&gx1>pa&&gx0<pb){if(gx0-pa>pb-gx1)pb=gx0;else pa=gx1}}/* a gate at the view's corner: the parapet stops short of it */
          inV(()=>{B(pb-pa,.1,.07,stone,(pa+pb)/2,.02,.885);B(pb-pa+.04,.018,.09,'#cfc7b8',(pa+pb)/2,.12,.885)});rail(pa+.02,.885,pb-.02,.885,.138,.09);
          pick([[-.45,.68],[.45,.68]],.12).forEach(([x,z])=>bench(x,z,0));
          /* the orientation table: a round stone pedestal with a bronze disc, an arrow to the north */
          inV(()=>{CY(.06,.08,.12,8,stone,0,.02,.32);CY(.1,.1,.014,24,'#a67c3d',0,.14,.32);B(.012,.007,.12,'#5a4325',0,.151,.32,{},false);CY(0,.012,.02,4,'#5a4325',0,.154,.39)});
          /* rose beds: kerbed soil with round bushes, pink and red in spring and autumn, green in summer, under snow in winter */
          const rose=T.season==='春'||T.season==='秋';pick([[-.62,.15],[.62,.15]],.2).forEach(([x,z])=>inV(()=>{B(.34,.05,.16,'#cfc7b8',x,.02,z);B(.31,.06,.13,soil,x,.015,z,{},false);
            for(let q=0;q<4;q++){const bx=x-.12+q*.08;add(SPH(.035,8,6),winter?'#e8eef0':'#3f7a3a',bx,.085,z,{flatShading:true});if(rose&&!winter)add(SPH(.012,6,5),q%2?'#e0466a':'#f39ab4',bx+.01,.115,z+.01)}}));
          if(side){const [sx,sz]=side;/* the pergola: four posts, beams and slats, a green roof of leaves in summer, blossom in spring, thin in autumn, bare in winter */
            inV(()=>{[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b])=>B(.024,.27,.024,'#f2efe8',sx+a*.2,.02,sz+b*.2));[-1,1].forEach(b=>B(.47,.02,.02,'#f2efe8',sx,.29,sz+b*.2));
              for(let q=-2;q<=2;q++)B(.014,.012,.47,'#f2efe8',sx+q*.1,.31,sz,{},false);if(T.season==='春'||T.season==='夏')B(.44,.024,.44,T.season==='春'?'#c7a6dd':'#5f9a45',sx,.322,sz,{flatShading:true})/* wisteria: in flower in spring, in leaf in summer, bare slats in autumn and winter */;
              B(.3,.02,.07,wood,sx,.08,sz);[-1,1].forEach(e=>B(.02,.06,.05,iron,sx+e*.12,.02,sz))})}
          corner.forEach(([x,z],q)=>treeV(x,z,.46,q%2?maple():cherry()));edge.forEach(([x,z],q)=>treeV(x,z,.42,q%2?cherry():maple()));pick([[-.85,.5],[.85,.5],[-.25,-.8],[.25,-.8]],.06).slice(0,2).forEach(([x,z])=>lampV(x,z))}
        else{/* after slim timber lookout towers on hilltops (日本平夢テラス, Shizuoka): an octagonal tower in two storeys, clad in upright timber louvres, a railed gallery (回廊) round the upper floor,
             a low pyramid roof; its door toward the gate; benches facing the view and trees round the paving */
          const tx=0,tz=.25,o8=(r,h,y,c,op)=>{const m=CY(r,r,h,8,c,tx,y,tz,op);m.rotation.y=Math.PI/8;return m},[gx,gz]=toV(gu,1),da=Math.atan2(gx-tx,gz-tz);
          inV(()=>{o8(.3,.02,.02,stone);o8(.26,.3,.04,'#ead8bb');o8(.255,.12,.12,lit?winLit:'#6b8fa3',lit?emis:{roughness:.4});
            for(let q=0;q<16;q++){const a=q/16*Math.PI*2+Math.PI/16,m=B(.012,.3,.02,wood,tx+Math.sin(a)*.263,.04,tz+Math.cos(a)*.263,{},false);m.rotation.y=a}
            o8(.38,.025,.34,'#d7c3a0');o8(.2,.245,.365,'#ead8bb');o8(.195,.1,.44,lit?winLit:'#6b8fa3',lit?emis:{roughness:.4});
            for(let q=0;q<12;q++){const a=q/12*Math.PI*2+Math.PI/12,m=B(.012,.255,.02,wood,tx+Math.sin(a)*.203,.365,tz+Math.cos(a)*.203,{},false);m.rotation.y=a}
            const rf=CY(0,.3,.14,8,winter?'#9a9c98':'#6d6a63',tx,.625,tz);rf.rotation.y=Math.PI/8;o8(.3,.016,.61,'#d7c3a0');CY(.012,.012,.08,6,'#6d6a63',tx,.765,tz);
            /* the door, on the side toward the gate */const dm=B(.09,.153,.02,woodD,tx+Math.sin(da)*.262,.037,tz+Math.cos(da)*.262,{},false);dm.rotation.y=da});
          /* the gallery's railing round the upper floor */for(let q=0;q<8;q++){const a0=q/8*Math.PI*2,a1=(q+1)/8*Math.PI*2,r=.365;rail(tx+Math.sin(a0)*r,tz+Math.cos(a0)*r,tx+Math.sin(a1)*r,tz+Math.cos(a1)*r,.365,.08,woodD,true,false)}
          pick([[-.45,.78],[.45,.78]],.12).forEach(([x,z])=>bench(x,z,0));pick([[.72,.62],[-.72,.62]],.06).slice(0,1).forEach(([x,z])=>scope(x,z,.02));
          corner.forEach(([x,z],q)=>treeV(x,z,.46,q%2?maple():cherry()));edge.forEach(([x,z],q)=>treeV(x,z,.42,q%2?cherry():maple()));pick([[-.82,.1],[.82,.1],[-.82,-.3],[.82,-.3]],.06).slice(0,2).forEach(([x,z])=>lampV(x,z))}
        person(gu*.6,.45,'#e07a5f',.8).position.y=-.008/* soles on the paving (.02) */}

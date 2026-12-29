/* ==== [wheelglass] the cabin's glass by variant (WG.v): 0 as now, 1 no glass on the flat end faces, 2 no glass on the curved band, 3 no glass at all, 4 body-coloured end panels with a small window ==== */
            const WV=window.WG.v,GV=WV===5||WV===7?0:WV===6?4:WV;/* 5 and 7 glaze like 現在, 6 like 4, above the raised waist */
            /* one part of the glass extrusion: group 0 = the two flat end caps, group 1 = the curved band; the band's flat underside (1.5 mm above the floor) is left out, so where the cabin is open there is no glass sheet lying over the floor */
            const gsub=(g,gi,noFloor)=>{const G=g.groups[gi],ps=g.attributes.position,nm=g.attributes.normal,P3=[],N3=[];
              for(let i=G.start;i<G.start+G.count;i+=3){if(noFloor&&ps.getY(i)<yw+.002&&ps.getY(i+1)<yw+.002&&ps.getY(i+2)<yw+.002)continue;for(let j=0;j<3;j++){P3.push(ps.getX(i+j),ps.getY(i+j),ps.getZ(i+j));N3.push(nm.getX(i+j),nm.getY(i+j),nm.getZ(i+j))}}
              const o=new THREE.BufferGeometry();o.setAttribute('position',new THREE.Float32BufferAttribute(P3,3));o.setAttribute('normal',new THREE.Float32BufferAttribute(N3,3));return o};
            const glx=()=>new THREE.ExtrudeGeometry(shp(gl),{depth:D,bevelEnabled:false,curveSegments:1}).translate(0,0,-D/2);
            /* where the cabin is open, the lit glass at night is seen from inside too */
            const gLit=lit?mat(winLit,Object.assign({},emis,{side:THREE.DoubleSide})):null;
            const band=m=>P(gsub(glx(),1,true),m),caps=m=>P(gsub(glx(),0,false),m);
            if(GV===0){ext(gl,gOut);if(!lit)ext(gl,gIn)}
            else if(GV===1){band(lit?gLit:gOut);if(!lit)band(gIn)}
            else if(GV===2){caps(lit?gLit:gOut);if(!lit)caps(gIn)}
            else if(GV===4){band(gOut);if(!lit)band(gIn);
              /* the end panel: the upper part of the outline 3 mm inside the shell, 1.8 mm thick, its outer face in the plane of the lower body's end (they meet at the waist, no overlap); its rim is hidden inside the end frame.
                 A rounded window in it (a superellipse, n=4), glazed 0.9 mm in, with a white trim set 1 mm into the panel and standing 2 mm proud; the trim's lip reaches 2 mm over the opening, so its inner wall does not lie on the panel's */
              const aw=a*.56,bw=Math.min(.034,(top-.038-(yw+.012))/2),wc=top-.038-bw,/* the window keeps 12 mm above the waist: its trim stays clear of the waist bar */wn=4,win=SUPER(aw,bw,wn,wc,28),pu=clipY(SUPER(a-.003,b-.003,n,cy),yw,true);
              const pane=shp(pu);pane.holes.push(new THREE.Path(win.map(([x,y])=>new THREE.Vector2(x,y))));
              const trim=shp(SUPER(aw+.005,bw+.005,wn,wc,28));trim.holes.push(new THREE.Path(SUPER(aw-.002,bw-.002,wn,wc,28).map(([x,y])=>new THREE.Vector2(x,y))));
              [-1,1].forEach(s=>{const fl=g=>s>0?g:g.rotateY(Math.PI);
                P(fl(new THREE.ExtrudeGeometry(pane,{depth:.0018,bevelEnabled:false,curveSegments:1}).translate(0,0,D/2-.0018)),red);
                P(fl(new THREE.ExtrudeGeometry(trim,{depth:.003,bevelEnabled:false,curveSegments:1}).translate(0,0,D/2-.001)),wht);
                const wg=()=>fl(new THREE.ShapeGeometry(shp(win)).translate(0,0,D/2-.0009));P(wg(),gOut);if(!lit)P(wg(),gIn)})}
            /* WV===3: no glass */

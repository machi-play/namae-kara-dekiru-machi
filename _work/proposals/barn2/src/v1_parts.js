            /* front: the sliding doors shut, the hayloft door and the hoist over it; back: the doors slid open onto the path, a louvred vent above; three windows a side */
            sdoor(1,0,.24,.27,0);fdoor(1,0,.385,.12,.125,0);OP[1].push([-.068,.068,.38,.516]);hoist(.59);sdoor(0,0,.24,.27,1);louv(0,0,.43,.08,.08);
            [2,3].forEach(f=>[-.21,0,.21].forEach(u=>win(f,u,.17,.07,.07)));
            /* a louvred cupola astride the ridge (its foot 4 mm under the roof where the roof is lowest beneath it), a pyramid cap, and a weathervane into the town's wind */
            {const a=.036,T2=off(pf,rt),yb=hp(T2,a)-.004,yt=hp(T2,0)+.05,[wx,wz]=windIn(g);WL.push(Bx(2*a,yt-yb,2*a,0,(yb+yt)/2,0));
              [-1,1].forEach(sx=>[-1,1].forEach(sz=>TR.push(Bx(.008,yt-yb,.008,sx*a,(yb+yt)/2,sz*a))));TR.push(Bx(2*a+.014,.007,2*a+.014,0,yt+.0035,0));
              RF.push(new THREE.ConeGeometry((a+.016)*Math.SQRT2,.05,4).rotateY(Math.PI/4).translate(0,yt+.032,0));
              [0,1,2,3].forEach(k=>{DK.push(Bx(1.3*a,.034,.002,0,yt-.025,-a-.0005).rotateY(k*Math.PI/2));for(let y=yt-.037;y<yt-.01;y+=.008)TR.push(new THREE.BoxGeometry(1.3*a,.003,.006).rotateX(-.5).translate(0,y,-a-.0025).rotateY(k*Math.PI/2))});
              const th=Math.atan2(wz,-wx);MT.push(new THREE.CylinderGeometry(.0016,.0016,.06,5).translate(0,yt+.077,0),...[Bx(.05,.0025,.0025,0,yt+.088,0),new THREE.ConeGeometry(.005,.012,4).rotateZ(-Math.PI/2).translate(.03,yt+.088,0),
                Bx(.012,.009,.0015,-.022,yt+.088,0)].map(q=>q.rotateY(th)))}

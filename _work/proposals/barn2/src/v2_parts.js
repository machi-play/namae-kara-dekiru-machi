            /* front: the sliding doors shut, the hayloft door and the hoist over it; back: the doors slid open onto the path, a louvred vent above; west: three windows */
            sdoor(1,0,.18,.26,0);fdoor(1,0,.37,.1,.105,0);OP[1].push([-.058,.058,.365,.48]);hoist(.507);sdoor(0,0,.18,.26,1);louv(0,0,.36,.07,.07);[-.2,0,.2].forEach(u=>win(3,u,.17,.065,.065));
            /* a ventilating monitor (越屋根) astride the ridge, its foot 6 mm under the roof: louvred sides under a little roof of its own */
            {const a=.055,Lz=.3,T2=off(pf,rt),ye=hp(T2,0)+.03,mp=[[-a,ye],[0,ye+a],[a,ye]];
              WL.push(X([[-a,hp(T2,-a)-.006],...mp,[a,hp(T2,a)-.006],[0,hp(T2,0)-.006]],-Lz/2,Lz/2));RF.push(X(band(ext(mp,.022),-.001,.009),-Lz/2-.018,Lz/2+.018));seams(ext(mp,.022),.009,-Lz/2-.018,Lz/2+.018);
              [-1,1].forEach(e=>{TR.push(X(band(mp,-.008,.002),e<0?-Lz/2-.007:Lz/2-.002,e<0?-Lz/2+.002:Lz/2+.007));const y0=hp(T2,a)+.006,y1=ye-.006;DK.push(Bx(.002,y1-y0,Lz-.03,e*(a+.0005),(y0+y1)/2,0));
                for(let y=y0+.006;y<y1-.003;y+=.011)TR.push(new THREE.BoxGeometry(.008,.003,Lz-.03).rotateZ(-e*.5).translate(e*(a+.003),y,0))})}
            /* the lean-to (下屋) on the east side, open to the pasture: a roof from under the eaves on a beam and three posts on stone pads, with knee braces;
               under it straw on the ground, a door into the barn and a manger of hay */
            {const ld=.13,y0=.285,y1=.232,z0=-.32,z1=.25,s=(y0-y1)/ld,L=[[W/2-.004,y0+s*.004],[W/2+ld+.022,y1-s*.022]],xp=W/2+ld-.008,yu=y0-s*(xp-W/2)-.0011*Math.hypot(1,s),yb=yu+.005-.018,HY=[];
              RF.push(X(band(L,-.001,.01),z0-.015,z1+.015));seams(L,.01,z0-.015,z1+.015);WD.push(Bx(.016,.018,z1-z0,xp,yb+.009,(z0+z1)/2));
              [z0+.008,(z0+z1)/2,z1-.008].forEach(zp=>{CN.push(Bx(.026,.012,.026,xp,.004,zp));WD.push(Bx(.016,yb+.002-.009,.016,xp,(yb+.002+.009)/2,zp));
                [-1,1].forEach(e=>{if(Math.abs(zp+e*.03-(z0+z1)/2)<(z1-z0)/2)WD.push(new THREE.BoxGeometry(.008,.008,.046).rotateX(-e*Math.PI/4).translate(xp,yb-.015,zp+e*.015))})});
              HY.push(Bx(ld-.004,.0035,z1-z0-.01,W/2+ld/2,.0055,(z0+z1)/2));fdoor(2,.13,hf,.085,.2,0);OP[2].push([.083,.177,0,hf+.2]);
              WD.push(Bx(.034,.05,.22,W/2+.017,.029,-.15));HY.push(Bx(.026,.012,.21,W/2+.017,.054,-.15));put(HY,'#c9b25c')}

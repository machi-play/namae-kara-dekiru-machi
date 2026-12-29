            /* 新しい高規格救急車 (after recent Japanese high-spec ambulances): the high roof and short nose of the HIMEDIC with a slim LED light bar, red flashers in the bumper, a wide red band, the star of life (red: the red cross is not for ambulances in Japan) on the sides and the roof, 救急 on the sides, red-and-white reflective chevrons on the rear doors */
            const w=.136,x=w/2,h=.176;
            body([[-.128,.034],[-.104,.034],[-.104,.054],[-.044,.054],[-.044,.034],[.074,.034],[.074,.054],[.134,.054],[.134,.034],[.162,.034],[.162,.078],[.13,.086],[.1,.152],[.094,h],[-.128,h]],w,W);
            AM(.096,.022,.262,'#3a3d42',0,.012,.016);/* chassis */wheels([-.074,.104],.048,.024,.022);rake(.13,.086,.1,.152,.124,dk,{roughness:.15});
            const star=(R,a)=>{/* the six-armed star of life as one outline */const P=[];for(let k=0;k<6;k++){const f=Math.PI/2+k*Math.PI/3,c=Math.cos(f),s=Math.sin(f);P.push(new THREE.Vector2(R*c+a/2*s,R*s-a/2*c),new THREE.Vector2(R*c-a/2*s,R*s+a/2*c),new THREE.Vector2(a*Math.cos(f+Math.PI/6),a*Math.sin(f+Math.PI/6)))}
              return new THREE.ExtrudeGeometry(new THREE.Shape(P),{depth:.002,bevelEnabled:false})};
            [-1,1].forEach(e=>{sd(e,x,.104,.146,.046,.092,dk,{roughness:.15});/* cab door window */sd(e,x,.06,.078,-.124,.12,red);/* band */
              sd(e,x,.134,.16,-.112,-.05,fro,{roughness:.3});sd(e,x,.118,.16,-.026,.026,fro,{roughness:.3});/* frosted windows */stxt(e,x,'救急',.046,.022,.106,-.065);
              const s=AG(star(.013,.0075).rotateY(e*Math.PI/2),red);s.position.set(e*x,.106,-.105);/* star of life */
              AM(.012,.014,.006,dk,e*(x+.006),.104,.1);/* mirror */fd(.162,e*.039,e*.061,.058,.068,'#fff6d8',hl);/* headlight */lens(fd(.162,e*.038,e*.05,.047,.054,red,fr));/* bumper flasher */bk(-.128,e*.06,e*.066,.05,.1,red,fr);/* tail lamp */
              bk(-.128,e*.006,e*.056,.124,.162,fro,{roughness:.3})/* rear door window */});
            [[.036,.058],[.08,.168]].forEach(([y0,y1])=>[-.034,.034].forEach(z=>sd(1,x,y0,y1,z-.001,z+.001,'#c9cdd2',{},.0015)));/* the sliding door's seams, broken at the band */
            AM(.132,.016,.008,gy,0,.026,.166);fd(.162,-.03,.03,.048,.066,dk);/* bumper, grille */AM(.132,.014,.006,gy,0,.028,-.131);/* rear bumper */bk(-.128,-.0008,.0008,.046,.168,'#c9cdd2',{},.0015);/* the double doors' seam */
            {/* chevrons: red bands at 45° on each door, meeting in a ∧ over the seam, clipped to the door */const clip=(P,x0,x1,y0,y1)=>[[1,0,-x0],[-1,0,x1],[0,1,-y0],[0,-1,y1]].reduce((Q,[a,b,c])=>{const o=[];Q.forEach((p,i)=>{const q=Q[(i+1)%Q.length],dp=a*p[0]+b*p[1]+c,dq=a*q[0]+b*q[1]+c;if(dp>=0)o.push(p);if(dp*dq<0){const u=dp/(dp-dq);o.push([p[0]+u*(q[0]-p[0]),p[1]+u*(q[1]-p[1])])}});return o},P),S=[];
              [-1,1].forEach(e=>{for(let c=.03;c<.19;c+=.02){const P=clip([[-.2,.2*e+c],[.2,-.2*e+c],[.2,-.2*e+c+.01],[-.2,.2*e+c+.01]],e<0?-.058:.003,e<0?-.003:.058,.046,.114);if(P.length>2&&Math.abs(THREE.ShapeUtils.area(P.map(p=>new THREE.Vector2(...p))))>2e-6)S.push(new THREE.Shape(P.map(p=>new THREE.Vector2(...p))))}});
              AG(new THREE.ExtrudeGeometry(S,{depth:.002,bevelEnabled:false}).translate(0,0,-.13),red)}
            [-1,1].forEach(e=>lens(AM(.05,.01,.02,red,e*.03,h,.078,fr)));AM(.006,.008,.016,'#f4f4f4',0,h,.078);/* slim LED light bar */[-1,1].forEach(e=>lens(AM(.012,.008,.01,red,e*.056,h,-.119,fr)));/* rear roof lamps */
            {const s=AG(star(.03,.017).rotateX(-Math.PI/2),red);s.position.set(0,h,-.05)}/* the star on the roof, seen from the air */

            /* 2B型救急車 (after the 1990s standard-roof Toyota HiAce ambulances of town fire departments): a lower van roof over cab and back, two red rotating beacons with a siren between on the roof front, one red waist band, 救急 in red on the frosted back windows, a sliding door on the left (+x), a lift-up tailgate */
            const w=.132,x=w/2,h=.142;
            body([[-.126,.034],[-.1,.034],[-.1,.05],[-.044,.05],[-.044,.034],[.072,.034],[.072,.05],[.128,.05],[.128,.034],[.158,.034],[.158,.07],[.13,.08],[.102,.136],[.096,h],[-.126,h]],w,W);
            AM(.092,.022,.25,'#3a3d42',0,.012,.016);/* chassis */wheels([-.072,.1],.046,.022,.022);rake(.13,.08,.102,.136,.12,dk,{roughness:.15});
            [-1,1].forEach(e=>{sd(e,x,.094,.13,.046,.096,dk,{roughness:.15});/* cab door window */sd(e,x,.066,.08,-.122,.12,red);/* waist band */
              sd(e,x,.1,.13,-.11,-.04,fro,{roughness:.3});stxt(e,x+.0025,'救急',.062,.022,.115,-.075);sd(e,x,.1,.13,-.03,.03,fro,{roughness:.3});/* frosted windows, 救急 on the back one */
              AM(.012,.012,.006,'#3a3d42',e*(x+.006),.094,.102);/* mirror */fd(.158,e*.039,e*.061,.046,.058,'#fff6d8',hl);/* headlight */bk(-.126,e*.055,e*.063,.05,.084,red,fr);/* tail lamp */
              const b=AG(new THREE.CylinderGeometry(.011,.011,.004,12),'#3a3d42');b.position.set(e*.036,h+.002,.074);const l=lens(AG(new THREE.CylinderGeometry(.009,.009,.016,12),red,fr));l.position.set(e*.036,h+.012,.074)/* beacon on its base */});
            [[.036,.064],[.082,.138]].forEach(([y0,y1])=>[-.034,.034].forEach(z=>sd(1,x,y0,y1,z-.001,z+.001,'#c9cdd2',{},.0015)));/* the sliding door's seams, broken at the band */
            AM(.03,.01,.016,'#cfd3d8',0,h,.074);/* siren */AM(.128,.016,.008,gy,0,.026,.162);fd(.158,-.033,.033,.046,.06,dk);/* bumper, grille */AM(.128,.014,.006,gy,0,.028,-.129);/* rear bumper */
            bk(-.126,-.054,.054,.096,.132,fro,{roughness:.3});/* tailgate window */{const m=txt('救急',red,.05,.018);m.position.set(0,.081,-.129);m.rotation.y=Math.PI}

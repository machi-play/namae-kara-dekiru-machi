            /* 昭和の救急車 (after the 1960s-70s Toyota Crown and Nissan Cedric ambulances, kept on in country towns): a low station-wagon body with a long bonnet, one red rotating beacon and a chrome siren on the roof, fender mirrors, round headlamps, chrome bumpers, a thin red line, 救急 in red on the frosted back windows and the tailgate */
            const w=.124,x=w/2,h=.122,ch='#cfd3d8';
            body([[-.126,.032],[-.102,.032],[-.102,.05],[-.046,.05],[-.046,.032],[.072,.032],[.072,.05],[.128,.05],[.128,.032],[.162,.032],[.162,.07],[.074,.08],[.046,h],[-.126,h]],w,'#f7f5ee');
            AM(.088,.02,.25,'#3a3d42',0,.012,.016);/* chassis */wheels([-.074,.1],.044,.022,.02);rake(.074,.08,.046,h,.112,dk,{roughness:.15});
            [-1,1].forEach(e=>{sd(e,x,.084,.116,.004,.044,dk,{roughness:.15});/* cab door window */sd(e,x,.062,.07,-.122,.14,red);/* red line */sd(e,x,.086,.116,-.114,-.01,fro,{roughness:.3});stxt(e,x+.0025,'救急',.06,.022,.101,-.062);/* frosted back windows */
              AM(.003,.014,.003,ch,e*.05,.075,.118);AM(.008,.008,.004,dk,e*.05,.089,.118);/* fender mirror on the bonnet */
              const hd=AG(new THREE.CylinderGeometry(.007,.007,.003,10).rotateX(Math.PI/2),'#fff6d8',hl);hd.position.set(e*.047,.054,.1635);/* round headlamp */bk(-.126,e*.049,e*.059,.05,.064,red,fr)/* tail lamp */});
            AM(.13,.012,.008,ch,0,.028,.166);fd(.162,-.035,.035,.046,.062,'#9aa0a6');/* chrome bumper, grille */AM(.13,.012,.006,ch,0,.028,-.129);/* rear bumper */
            bk(-.126,-.05,.05,.088,.116,fro,{roughness:.3});{const m=txt('救急',red,.05,.02);m.position.set(0,.102,-.1315);m.rotation.y=Math.PI}/* tailgate window and 救急 on it */
            {const b=AG(new THREE.CylinderGeometry(.012,.012,.004,12),'#3a3d42');b.position.set(0,h+.002,.02);const l=lens(AG(new THREE.CylinderGeometry(.007,.01,.018,12),red,fr));l.position.set(0,h+.013,.02)}/* the rotating beacon on its base */AM(.016,.008,.014,ch,.03,h,.02);/* siren */

            /* 高規格救急車 (after the Toyota HIMEDIC): one high roof over the cab and the box, a short nose under a raked windscreen, a red light bar across the roof front, a red waist band with an orange line, 救急 on the sides and the back, a sliding door on the left (+x), rear double doors */
            const w=.136,x=w/2,h=.174;
            body([[-.128,.034],[-.104,.034],[-.104,.054],[-.044,.054],[-.044,.034],[.072,.034],[.072,.054],[.132,.054],[.132,.034],[.16,.034],[.16,.074],[.126,.084],[.098,.15],[.092,h],[-.128,h]],w,W);
            AM(.096,.022,.26,'#3a3d42',0,.012,.015);/* chassis */wheels([-.074,.102],.048,.024,.022);rake(.126,.084,.098,.15,.124,dk,{roughness:.15});
            [-1,1].forEach(e=>{sd(e,x,.1,.142,.044,.094,dk,{roughness:.15});/* cab door window */sd(e,x,.068,.084,-.124,.116,red);/* waist band */sd(e,x,.088,.092,-.124,.106,'#f08a24');/* orange line */
              sd(e,x,.13,.158,-.112,-.042,fro,{roughness:.3});sd(e,x,.13,.158,-.026,.026,fro,{roughness:.3});/* frosted windows of the patient room */stxt(e,x,'救急',.072,.026,.109,-.077);
              AM(.012,.014,.006,'#3a3d42',e*(x+.006),.1,.1);/* mirror */fd(.16,e*.041,e*.061,.05,.062,'#fff6d8',hl);/* headlight */bk(-.128,e*.057,e*.065,.05,.09,red,fr);/* tail lamp */bk(-.128,e*.006,e*.056,.118,.158,fro,{roughness:.3})/* rear door window */});
            [[.038,.066],[.094,.166]].forEach(([y0,y1])=>[-.034,.034].forEach(z=>sd(1,x,y0,y1,z-.001,z+.001,'#c9cdd2',{},.0015)));/* the sliding door's seams, broken at the stripes */
            AM(.132,.016,.008,gy,0,.026,.164);fd(.16,-.035,.035,.048,.064,dk);/* bumper, grille */AM(.132,.014,.006,gy,0,.028,-.131);/* rear bumper */
            [[.044,.078],[.108,.17]].forEach(([y0,y1])=>bk(-.128,-.0008,.0008,y0,y1,'#c9cdd2',{},.0015));/* the double doors' seam, broken at the lettering */{const m=txt('救急',red,.07,.022);m.position.set(0,.093,-.131);m.rotation.y=Math.PI}
            [-1,1].forEach(e=>lens(AM(.046,.014,.026,red,e*.029,h,.076,fr)));AM(.008,.01,.02,'#f4f4f4',0,h,.076);/* light bar: two red halves and the siren between, all apart */
            [-1,1].forEach(e=>lens(AM(.012,.01,.012,red,e*.056,h,-.118,fr)));/* red lamps at the roof's back corners */AM(.06,.012,.05,'#e6e8ea',0,h,-.06);/* roof air conditioner */

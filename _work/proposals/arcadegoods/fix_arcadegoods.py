#!/usr/bin/env python3
"""arcadegoods: the goods out in front of the shops of the shopping arcade (商店街), and its shops' entrances and windows.

  --goods N   0 as now; 1 tidy: each shop's own display drawn cleaner, in front of its window only (never its door),
              nothing in front of the bookshop, the corner shops やまだや (和菓子屋: a glass showcase) and ひかり堂 (電器店:
              a washing machine, a fridge, a battery rack, a fan / an oil heater) given their own displays;
              2 the same, richer (bare bulbs at the greengrocer, a potted olive at the café, shop flags at the corner shops ...)
  --front N   0 as now; 1 by trade (greengrocer and fishmonger open to the lane, the florist open with its glass doors pushed
              aside, glass doors and display windows for the rest, a wooden door at the café, a noren at やまだや);
              2 Showa: wooden sliding doors (引き戸) on two tracks under a frosted transom (欄間); 3 modern aluminium with
              automatic doors and a rolled-up shutter over the open fronts
  --variant N same as --goods N
  --check     only verify that every anchor occurs exactly once (nothing written)
  -o DST      write here (default: in place)
  --param     (test pages only) read the two choices from window.__AGV / window.__AFV, and leave the parts unmerged
              when window.__AGNOMERGE is set (for the geometry checks)

usage: python3 fix_arcadegoods.py [--goods N] [--front N] [--check] [--param] [-o DST] SRC
Every replacement must match exactly once or nothing is written. With --goods 0 --front 0 the file is left unchanged.
"""
import sys

AGJS = r'''
        /* ---- [arcadegoods] the goods out in front of the shops and the shops' entrances and windows, redrawn after real 商店街 fronts.
           AGV, the goods: 0 as before; 1 tidy (each shop's own display, drawn cleaner, and nothing in front of the bookshop); 2 the same, richer (bare bulbs, a sandwich board, a shop flag ...).
           AFV, the entrances and windows: 0 as before; 1 by trade (greengrocer and fishmonger open to the lane, glass doors for the rest); 2 Showa wooden sliding doors with transoms; 3 modern aluminium with automatic doors.
           Each shop's goods stand in front of its display window only, never in front of its door, and come no further than .12 out from the shopfront, so the middle of the lane stays clear.
           The old goods are still worked through (and thrown away) so the arcade's random stream stays exactly the same; the new ones draw from their own stream.
           Everything new is built in local frames (the origin on the slab at the shopfront line, +z out of the wall, +x toward the door) and merged per material at the end, so it costs only a few draw calls ---- */
        const AGV=__AGV__,AFV=__AFV__,AGR=new THREE.Group(),AGS=new THREE.Group(),gq=rng(T.seed^0xa4e);g.add(AGR,AGS);/* AGR: what stands under the arcade's glass roof takes no snow; AGS: the shop bodies and the corner shops' street fronts do */AGR.userData.nosnow=1;
        const LF=(px,py,pz,ry,out)=>{const q=new THREE.Group();q.position.set(px,py,pz);q.rotation.y=ry;(out?AGS:AGR).add(q);return q};
        const PM=(p,geo,c,x,y,z,o,r,sh=true)=>{const m=new THREE.Mesh(geo,c&&c.isMaterial?c:mat(c,o));m.position.set(x,y,z);if(r)m.rotation.set(r[0],r[1],r[2]);m.castShadow=sh;m.receiveShadow=true;p.add(m);return m};
        /* a box by its extents, a cylinder standing on y, a low-poly ball (optionally squashed) centred at y */
        const PX=(p,x0,x1,y0,y1,z0,z1,c,o,sh)=>PM(p,new THREE.BoxGeometry(x1-x0,y1-y0,z1-z0),c,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,o,null,sh);
        const PC=(p,rt,rb,h,n,c,x,y,z,o,sh)=>PM(p,new THREE.CylinderGeometry(rt,rb,h,n),c,x,y+h/2,z,o,null,sh);
        const PI=(p,r,c,x,y,z,s,d=1,o={flatShading:false},ry)=>{const ge=new THREE.IcosahedronGeometry(r,d);if(s)ge.scale(s[0],s[1],s[2]);return PM(p,ge,c,x,y,z,o,[0,ry===undefined?gq()*6.283:ry,0])};/* turned about y at random, so no two neighbours share a face plane */
        /* a solid with a sloping top: the side profile (z0..z1, from yb up to yBack at the back and yFront at the front) run along x */
        const wedge=(p,x0,x1,z0,z1,yb,y0,y1,c)=>{const s=new THREE.Shape();s.moveTo(z0,yb);s.lineTo(z1,yb);s.lineTo(z1,y1);s.lineTo(z0,y0);s.closePath();const ge=new THREE.ExtrudeGeometry(s,{depth:x1-x0,bevelEnabled:false});ge.rotateY(-Math.PI/2);return PM(p,ge,c,x1,0,0)};
        /* a frame lying on a slope from (yb at z0) down toward +z: its +z runs down the slope and its +y is the slope's normal */
        const slope=(p,z0,z1,y0,y1)=>{const q=new THREE.Group();q.position.set(0,y0,z0);q.rotation.x=Math.atan2(y0-y1,z1-z0);p.add(q);return [q,Math.hypot(z1-z0,y0-y1)]};
        /* one canvas for every small printed thing: price cards (numerals only), chalk drawings on the sandwich boards, the two shop flags */
        const ATL=(()=>{const W=512,H=256,c=document.createElement('canvas');c.width=W;c.height=H;const t=c.getContext('2d');t.textAlign='center';t.textBaseline='middle';
          ['100','150','198','250','298','380','500','80'].forEach((s,i)=>{const x=i*64;t.fillStyle='#fffdf6';t.fillRect(x+2,2,60,40);t.fillStyle='#e0453c';t.fillRect(x+2,2,60,8);t.fillStyle='#1f1d1a';t.font='bold 22px sans-serif';t.fillText(s,x+32,27)});
          for(let i=0;i<4;i++){const x=i*80,y=48;t.fillStyle='#2f3d33';t.fillRect(x+2,y,76,110);t.strokeStyle='#f4f1e6';t.fillStyle='#f4f1e6';t.lineWidth=3;t.lineCap='round';const cx=x+40,cy=y+48;
            if(i===0){/* a flower */for(let k=0;k<6;k++){const a=k/6*6.283;t.strokeStyle=['#f49ab8','#ffd43b','#f4f1e6'][k%3];t.beginPath();t.arc(cx+Math.cos(a)*11,cy-8+Math.sin(a)*11,7,0,6.283);t.stroke()}t.strokeStyle='#8fd18a';t.beginPath();t.moveTo(cx,cy+3);t.lineTo(cx,cy+40);t.moveTo(cx,cy+24);t.quadraticCurveTo(cx+14,cy+16,cx+18,cy+24);t.stroke()}
            if(i===1){/* a cup of coffee */t.beginPath();t.moveTo(cx-17,cy);t.lineTo(cx-13,cy+26);t.lineTo(cx+13,cy+26);t.lineTo(cx+17,cy);t.closePath();t.stroke();t.beginPath();t.arc(cx+20,cy+10,6,-1.4,1.4);t.stroke();t.beginPath();t.moveTo(cx-24,cy+32);t.lineTo(cx+24,cy+32);t.stroke();for(let k=-1;k<=1;k++){t.beginPath();t.moveTo(cx+k*8,cy-6);t.quadraticCurveTo(cx+k*8+6,cy-14,cx+k*8,cy-22);t.stroke()}}
            if(i===2){/* a loaf */t.beginPath();t.ellipse(cx,cy+10,24,13,0,0,6.283);t.stroke();for(let k=-1;k<=1;k++){t.beginPath();t.moveTo(cx+k*12-5,cy+4);t.lineTo(cx+k*12+5,cy+16);t.stroke()}}
            if(i===3){/* three dumplings on a stick */t.beginPath();t.moveTo(cx-26,cy+30);t.lineTo(cx+26,cy-26);t.stroke();['#f49ab8','#f4f1e6','#8fd18a'].forEach((cl,k)=>{t.fillStyle=cl;t.beginPath();t.arc(cx-14+k*14,cy+16-k*14,9,0,6.283);t.fill()})}
            t.fillStyle='#f4f1e6';t.fillRect(x+14,y+96,52,3)}
          [['#c8323a','#ffffff','だんご'],['#f2c230','#c8323a','でんき']].forEach(([bg,fg,s],i)=>{const x=336+i*72,y=48;t.fillStyle=bg;t.fillRect(x,y,56,204);t.fillStyle=fg;t.fillRect(x,y,56,8);t.font='bold 38px sans-serif';[...s].forEach((ch,k)=>t.fillText(ch,x+28,y+44+k*50))});
          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=4;return {m:new THREE.MeshStandardMaterial({map:tx,roughness:.75}),W,H}})();
        /* a rod between two points of a frame */
        const PR=(p,ax,ay,az,bx,by,bz,r,c)=>{const A=new THREE.Vector3(ax,ay,az),Bv=new THREE.Vector3(bx,by,bz),m=PM(p,new THREE.CylinderGeometry(r,r,A.distanceTo(Bv),6),c,(ax+bx)/2,(ay+by)/2,(az+bz)/2,{flatShading:false});m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),Bv.clone().sub(A).normalize());return m};
        const cell=(ge,x,y,w,h)=>{const uv=ge.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,(x+uv.getX(i)*w)/ATL.W,1-(y+(1-uv.getY(i))*h)/ATL.H);return ge};
        const slab=(w,h,cx,cy,cw,ch)=>{const ge=new THREE.BoxGeometry(w,h,.0022),uv=ge.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,(cx+uv.getX(i)*cw)/ATL.W,1-(cy+(1-uv.getY(i))*ch)/ATL.H);return ge};
        /* a price card: a 2.2 mm slab whose back face (z) rests on what holds it */
        const card=(p,i,w,h,x,y,z,r)=>PM(p,slab(w,h,i*64+2,2,60,40),ATL.m,x,y,z+.0011,null,r,false);
        /* a sandwich board standing on yb, its faces turned along ry: two leaves hinged at the top, a chalk drawing on each */
        const aboard=(p,x,z,ry,art,yb=.006,wd='#8a5a3a')=>{const a=new THREE.Group();a.position.set(x,yb,z);a.rotation.y=ry;p.add(a);const L=.075,th=.16,t2=.002;
          [-1,1].forEach(s=>{const l=new THREE.Group();l.position.set(0,L*Math.cos(th)+t2*Math.sin(th),s*.003);l.rotation.x=-s*th;a.add(l);PX(l,-.022,.022,-L,0,-t2,t2,wd);
            PM(l,slab(.036,.058,i2x(art),48,76,110),ATL.m,0,-L/2+.004,s*(t2+.0011),null,[0,s<0?Math.PI:0,0],false)})};
        const i2x=i=>i*80+2;
        /* a shop flag (のぼり) on a pole in a weighted base, facing +z */
        const nobori=(p,x,z,i,yb=0)=>{PC(p,.012,.013,.012,10,'#3b3f46',x,yb,z);PC(p,.0028,.0028,.172,6,'#e9ecef',x,yb+.012,z);PX(p,x-.046,x-.0026,yb+.176,yb+.18,z-.002,z+.002,'#e9ecef');
          PM(p,slab(.04,.14,336+i*72,48,56,204),ATL.m,x-.025,yb+.106,z,null,null,false)};
        /* a bucket of cut flowers standing on y: blooms of one kind in a dome over a bundle of stems, a few leaves */
        const bunch=(p,x,y,z,cl,kind,bk)=>{PC(p,.0135,.011,.03,10,bk,x,y,z,{flatShading:false});const top=y+.03,RR=kind==='sun'?.0152:kind==='tulip'?.0115:.012,rT=RR/.9+.001,sr=.006+(rT-.006)*.5;PC(p,rT,.006,.02,7,'#4f7f3a',x,top-.002,z);
          for(let k=0;k<2;k++){const a=k*Math.PI+(gq()-.5)*.5;PI(p,.007,'#5f9e4a',x+Math.cos(a)*(sr*.96+.0072),top+.008,z+Math.sin(a)*(sr*.96+.0072),[1.2,.45,.7],0,{},-a)}/* two leaves, along the row */const st=top+.018;
          const n=kind==='sun'?3:7;for(let k=0;k<n;k++){const a=k/(n-1)*6.283+gq()*0,rr=k===n-1?0:RR,bx=x+Math.cos(a)*rr,bz=z+Math.sin(a)*rr,ey=.8507*(kind==='sun'?.0072*.42:kind==='tulip'?.0062*1.35:.0057),by=st+ey+.0001,ry=k*.9,c2=k%3===1?mix(cl,'#ffffff',.22):cl;
            if(kind==='sun'){PI(p,.0072,'#f7c82c',bx,by,bz,[1,.42,1],0,{},ry);PI(p,.0032,'#6b3f1f',bx,by+.0026,bz,[1,.6,1],0,{},ry)}else if(kind==='tulip')PI(p,.0062,c2,bx,by,bz,[.85,1.35,.85],0,{},ry);else PI(p,.0057,c2,bx,by,bz,null,0,{},ry)}};
        const pot=(p,x,y,z,r,h,kind)=>{PC(p,r,r*.75,h,10,'#c0623a',x,y,z,{flatShading:false});PC(p,r-.0035,r-.0035,.0025,9,'#5a4030',x,y+h,z,{},false);const t=y+h+.0025;
          if(kind==='fol'){PC(p,.002,.0025,.055,8,'#6b5a3a',x,t,z);for(let k=0;k<7;k++){const a=k*2.4,hh=t+.014+k*.0065;PI(p,.011,k%2?'#3f8a3a':'#4f9a45',x+Math.cos(a)*.0158,hh,z+Math.sin(a)*.0158,[1.5,.32,1],0,{},-a)}}
          else{for(let k=0;k<5;k++){const a=k*1.26;PI(p,.009,'#4f9a45',x+Math.cos(a)*.006,t+.006,z+Math.sin(a)*.006,[1.2,.6,1.2],0,{},a)}for(let k=0;k<5;k++){const a=k*1.26+.6;PI(p,.0052,kind,x+Math.cos(a)*.008,t+.0135+(k%2)*.0015,z+Math.sin(a)*.008,null,0,{},a)}}};
        const FLW={春:[['#f48fb1','tulip'],['#ffffff',''],['#f7d038','tulip'],['#d8283c','tulip'],['#c9a6e8',''],['#ff8a3d','']],夏:[['#f7d038','sun'],['#d8283c',''],['#ffffff',''],['#5d7fd6',''],['#f48fb1',''],['#ff8a3d','']],
          秋:[['#f48fb1',''],['#f7d038',''],['#ffffff',''],['#c8323a',''],['#9c6ad0',''],['#ff8a3d','']],冬:[['#c8202c',''],['#ffffff',''],['#f48fb1',''],['#d8283c',''],['#fbfbf6','tulip'],['#9c6ad0','']]};

        /* ---- the goods, in a shop's local frame (y 0 is the slab top, the lane's paving is at .006) ---- */
        const agGoods=(p,type)=>{const rich=AGV>1,Y=.006;
          if(type==='veg'){/* 八百屋 (after the produce stalls of Togoshi Ginza and Sunamachi Ginza): a slanted wooden stand (平台) carrying two rows of crates, each crate one kind laid in neat rows, a price card clipped inside each; bare bulbs hanging under the awning */
            const x0=-.232,x1=.084,z0=.014,z1=.112;wedge(p,x0,x1,z0,z1,Y,.076,.046,'#8a6a4a');
            const [tp,Ls]=slope(p,z0,z1,.076,.046),cw=.1,cd=(Ls-.008)/2,PR=[['#e0453c',.0085],['#f29b38',.0088],['egg'],['#9ccc65',.0155,.85],['#c9a066',.0085,.8],['cuc'],['#c8323a',.0095],['#4f9a3a',.0078]];
            const kinds=[0,1,2,3,4,5,6,7].sort(()=>gq()-.5).slice(0,6);
            for(let r=0;r<2;r++)for(let c=0;c<3;c++){const cx=x0+.008+cw/2+c*(cw+.004),cz=.004+cd/2+r*(cd+.002),cr=new THREE.Group();cr.position.set(cx,0,cz);tp.add(cr);const wd='#b0814f',h=.02,t=.003;
              PX(cr,-cw/2,cw/2,0,t,-cd/2,cd/2,wd);PX(cr,-cw/2,cw/2,t,h,cd/2-t,cd/2,wd);PX(cr,-cw/2,cw/2,t,h,-cd/2,-cd/2+t,wd);PX(cr,-cw/2,-cw/2+t,t,h,-cd/2+t,cd/2-t,wd);PX(cr,cw/2-t,cw/2,t,h,-cd/2+t,cd/2-t,wd);
              const k=PR[kinds[r*3+c]],zi=-cd/2+t+.0045,zj=cd/2-t-.0005,xi=-cw/2+t+.0005,xj=cw/2-t-.0005;
              if(k[0]==='egg'){for(let a=0;a<3;a++)for(let b=0;b<2;b++)PI(cr,.0075,'#5b2a6e',xi+.016+a*.031,t+.0068,zi+.0075+b*.017,[1.9,.9,.95])}
              else if(k[0]==='cuc'){const nb=Math.floor((zj-zi-.0004)/.0086);for(let b=0;b<nb;b++)PM(cr,new THREE.CylinderGeometry(.0042,.0042,.088,7).rotateZ(Math.PI/2),'#3f7a2f',0,t+.0042,zi+.0045+b*.0086,{flatShading:false})}
              else{const [cl,rr,sy=1]=k,nx=Math.floor((xj-xi)/(2*rr+.0008)),nz=Math.floor((zj-zi)/(2*rr+.0008)),gx=(xj-xi)/nx,gz=(zj-zi)/nz;for(let a=0;a<nx;a++)for(let b=0;b<nz;b++)PI(cr,rr,cl,xi+gx*(a+.5),t+rr*sy,zi+gz*(b+.5),sy!==1?[1,sy,1]:null)}
              card(cr,(r*3+c+kinds[0])%8,.026,.017,-cw/2+.02,h+.004,-cd/2+t+.0003)}
            if(rich){/* bare bulbs on cords from the awning, and two cartons of oranges stacked by the stand */[-.16,-.02].forEach(x=>{PC(p,.0012,.0012,(AFV?.2476:.2526)-.204,4,'#2b2b2b',x,.204,.05,{},false)/* up into the awning (a little lower over the new fronts) */;PC(p,.0035,.0035,.006,6,'#3b3b3b',x,.198,.05);PI(p,.007,'#fff6d0',x,.192,.05,[1,1.15,1],1,lit?{emissive:'#ffd27a',emissiveIntensity:1.6,name:'lamp',flatShading:false}:{emissive:'#fff0c0',emissiveIntensity:.25,flatShading:false})});
              PX(p,-.266,-.238,Y,Y+.03,.03,.088,'#c49a6c');PX(p,-.2635,-.2405,Y+.03,Y+.056,.0335,.0845,'#caa274')}}
          else if(type==='flower'){/* 花屋 (after neighbourhood florists' fronts): a three-step stand (ひな壇) with buckets of cut flowers, a kind and a colour to each, potted plants on the paving by it and a small sandwich board */
            const x0=-.222,x1=.058,P=FLW[T.season]||FLW.夏,wd='#b08a5e',T3=[[.014,.046,.09],[.046,.078,.062],[.078,.11,.034]];
            T3.forEach(([a,b,h])=>PX(p,x0,x1,Y,h,a,b,wd));T3.forEach(([a,b,h])=>PX(p,x0,x1,h-.006,h,b,b+.0025,'#8a6a46'));
            let n=gq()*6|0;T3.forEach(([a,b,h],ti)=>{for(let k=0;k<5;k++){const [cl,kd]=P[(n++)%P.length];bunch(p,x0+.028+k*.056,h,(a+b)/2+.0012,cl,kd,ti%2?'#2f3438':'#a7b1b8')}});
            pot(p,.08,Y,.03,.016,.026,'fol');pot(p,.088,Y,.085,.013,.02,winter?'#c8202c':'#e0453c');aboard(p,-.252,.07,Math.PI/2,0);
            if(rich){pot(p,-.25,Y,.022,.011,.018,'#f7d038')}}
          else if(type==='fish'){/* 魚屋 (after the fishmongers of Tsukishima and Ameyoko): a wooden stand with a white tray of crushed ice sloping to the lane, whole fish laid head to tail, a red snapper, price cards on sticks; white polystyrene boxes stacked by it */
            const x0=-.212,x1=.052,z0=.02,z1=.112;wedge(p,x0,x1,z0,z1,Y,.094,.068,'#6d5a48');const [tr,Ls]=slope(p,z0,z1,.094,.068),xc=(x0+x1)/2,TW=x1-x0-.006;
            PX(tr,xc-TW/2,xc+TW/2,0,.008,.002,Ls-.002,'#f6f8fa');PX(tr,xc-TW/2,xc+TW/2,.008,.016,Ls-.006,Ls-.002,'#e9eef2');PX(tr,xc-TW/2,xc+TW/2,.008,.016,.002,.006,'#e9eef2');PX(tr,xc-TW/2,xc-TW/2+.004,.008,.016,.006,Ls-.006,'#e9eef2');PX(tr,xc+TW/2-.004,xc+TW/2,.008,.016,.006,Ls-.006,'#e9eef2');
            for(let k=0;k<32;k++)PM(tr,new THREE.IcosahedronGeometry(.0035+gq()*.002,0),'#e3f2fb',xc-(TW-.03)/2+((k>>1)+.5)*(TW-.03)/16+(gq()-.5)*.003,.009,[.039,.069][k%2]+(gq()-.5)*.004,{},[gq()*3,gq()*3,gq()*3]);/* in two rows, a few mm apart */
            const fish=(x,z,len,c,belly)=>{const f=new THREE.Group();f.position.set(x,.008+len*.13,z);tr.add(f);PI(f,.5,c,0,0,0,[len,len*.27,len*.17],1,{flatShading:false},0);
              PM(f,new THREE.ConeGeometry(len*.15,len*.22,4).rotateZ(Math.PI/2).scale(1,1,.25),c,-len*.58,0,0);PI(f,len*.035,'#1a1a1a',len*.36,len*.04,len*.075,null,0,{},0)};
            for(let r=0;r<3;r++)for(let k=0;k<3;k++){const x=xc-.075+k*.075+(r%2)*.008-.004,z=.024+r*.03;if(r===1&&k===1)fish(x,z,.064,'#e0614f','#f4c2b4');else fish(x,z,.058,['#8d9aa8','#6f8296','#a7b3bf'][r],'#eef1f4')}
            [-.09,0,.09].forEach((dx,i)=>{PX(tr,xc+dx-.001,xc+dx+.001,.016,.05,.0035,.0055,'#3b3b3b',null,false);card(tr,i+2,.026,.017,xc+dx,.046,.0058)});
            PX(p,-.264,-.224,Y,Y+.034,.03,.092,'#f4f6f6');PX(p,-.262,-.226,Y+.034,Y+.064,.033,.089,'#f4f6f6');PX(p,-.2625,-.2255,Y+.064,Y+.068,.0325,.0895,'#dfe7ec');
            if(rich)PX(p,-.2625,-.2255,Y+.068,Y+.0705,.0325,.0895,'#2f6fae',null,false)}
          else if(type==='bread'){/* パン屋 (after Tokyo bakeries' pavement tables): a small table under a red-and-white checked cloth, three wicker baskets of loaves, buns and croissants, a tall basket of baguettes by the wall */
            const ck=(()=>{const cv=document.createElement('canvas');cv.width=cv.height=32;const t=cv.getContext('2d');for(let i=0;i<4;i++)for(let j=0;j<4;j++){t.fillStyle=(i+j)%2?'#ffffff':'#e0453c';t.fillRect(i*8,j*8,8,8)}const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.magFilter=THREE.NearestFilter;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(3,1);return new THREE.MeshStandardMaterial({map:tx,roughness:.85})})();
            const x0=-.2,x1=.075,z0=.03,z1=.106,ty=.078;[[x0+.006,z0+.006],[x1-.006,z0+.006],[x0+.006,z1-.006],[x1-.006,z1-.006]].forEach(([x,z])=>PX(p,x-.003,x+.003,Y,ty-.026,z-.003,z+.003,'#8a5a3a'));
            PX(p,x0-.004,x1+.004,ty-.026,ty,z0-.004,z1+.004,ck);
            const bowl=new THREE.LatheGeometry([[0,0],[.021,0],[.03,.02],[.031,.023],[.0285,.0235],[.0195,.0055],[0,.0055]].map(([a,b])=>new THREE.Vector2(a,b)),14);
            [[x0+.045,0],[(x0+x1)/2,2],[x1-.045,1]].forEach(([x,kind])=>{const z=(z0+z1)/2;PM(p,bowl,'#c9964f',x,ty,z);const fl=ty+.0055;
              if(kind===0)[[-.008,0],[.008,.002]].forEach(([dx,dz])=>PI(p,.0132,'#c98a45',x+dx,fl+.0092,z+dz,[1,.7,1.1]));
              else if(kind===1)for(let k=0;k<5;k++){const a=k/5*6.283;PI(p,.0085,'#d9a05a',x+Math.cos(a)*.009*(k<4),fl+.0064,z+Math.sin(a)*.009*(k<4),[1,.75,1])}
              else for(let k=0;k<3;k++){const a=k/3*6.283+.4,cr=PM(p,new THREE.TorusGeometry(.006,.004,6,10,Math.PI*1.25),'#e0a04e',x+Math.cos(a)*.0118,fl+.0042,z+Math.sin(a)*.0118,{flatShading:false});cr.rotation.set(-Math.PI/2,0,a)}
              if(rich)card(p,kind+1,.02,.013,x,ty+.0065,z1-.0052)});
            {const bx=-.236,bz=.052;PC(p,.019,.015,.058,10,'#b5823f',bx,Y,bz,{flatShading:false});for(let k=0;k<5;k++){const a=k/5*6.283,dx=Math.cos(a)*.008,dz=Math.sin(a)*.008;PR(p,bx+dx,Y+.04,bz+dz,bx+dx*1.7,Y+.15+k%2*.014,bz+dz*1.7,.0055,'#d39a52')}}}
          else if(type==='cafe'){/* 喫茶 (after old kissaten fronts): two small bistro tables with chairs on the paving by the window and a sandwich board with the menu */
            [-.17,-.045].forEach(x=>{const z=.066;PC(p,.014,.015,.004,10,'#3b404b',x,Y,z,{flatShading:false});PC(p,.003,.003,.064,6,'#3b404b',x,Y+.004,z);PC(p,.026,.026,.004,14,'#f4f1ea',x,Y+.068,z,{flatShading:false});
              [-1,1].forEach(s=>{const cz=z+s*.042;PX(p,x-.011,x+.011,Y+.04,Y+.044,cz-.011,cz+.011,'#7a4a2e');[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>PX(p,x+a*.0085-.0013,x+a*.0085+.0013,Y,Y+.04,cz+b*.0085-.0013,cz+b*.0085+.0013,'#3b404b'));PX(p,x-.0098,x+.0098,Y+.04,Y+.074,s>0?cz+.011:cz-.0135,s>0?cz+.0135:cz-.011,'#7a4a2e')})});
            aboard(p,-.252,.07,Math.PI/2,1);
            if(rich){const x=.094,z=.03;PC(p,.014,.011,.024,10,'#e9e4da',x,Y,z,{flatShading:false});PC(p,.0018,.0022,.058,6,'#6b5a3a',x,Y+.024,z);PI(p,.021,'#8aa37a',x,Y+.082+.021*.8+.0002,z,[1,.8,1],1,{},.3)}}
          /* 本屋: nothing out in front (the notebooks are gone) */};
        /* ---- the corner shops' goods, in the street front's frame (ground at 0; only .07 of the plot lies in front of the shop) ---- */
        const agCorner=(p,kind)=>{const rich=AGV>1;
          if(kind==='wagashi'){/* やまだや, a Japanese confectioner (after old 和菓子屋 such as 山田屋まんじゅう): a glass showcase out front on a wooden cabinet, dumplings on skewers, daifuku and kashiwa-mochi on two steps */
            const x0=-.205,x1=.045,z0=.012,z1=.064;PX(p,x0,x1,0,.04,z0,z1,'#7a4e33');PX(p,x0+.006,x1-.006,.04,.05,z0+.006,z0+.024,'#efe6d4');
            const gl=new THREE.MeshStandardMaterial({color:'#e8f4fa',transparent:true,opacity:.28,roughness:.05,metalness:.1,depthWrite:false});PX(p,x0+.002,x1-.002,.04,.088,z0+.002,z1-.002,gl,null,false);
            [[x0,z0],[x1,z0],[x0,z1],[x1,z1]].forEach(([x,z])=>PX(p,x-Math.sign(x-(x0+x1)/2)*.002-.002,x-Math.sign(x-(x0+x1)/2)*.002+.002,.04,.088,z-Math.sign(z-(z0+z1)/2)*.002-.002,z-Math.sign(z-(z0+z1)/2)*.002+.002,'#c9a86a'));
            PX(p,x0,x1,.088,.092,z0,z1,'#c9a86a');
            for(let k=0;k<5;k++){const x=x0+.026+k*.045,y=.05;[['#f49ab8'],['#fbf6ec'],['#8fc46a']].forEach(([c],j)=>PI(p,.0048,c,x-.01+j*.01,y+.0048,z0+.014,null,1));PX(p,x+.0146,x+.022,y+.0042,y+.0054,z0+.0134,z0+.0146,'#d9c08a',null,false)}
            for(let k=0;k<9;k++){const x=x0+.016+k*.027;PI(p,.0072,['#fbf6ec','#f6c8d4','#a9cf7a'][k%3],x,.04+.0045,z1-.02,[1,.62,1])}
            if(rich)nobori(p,-.226,.03,0)}
          else if(kind==='denki'){/* ひかり堂, the town's electrical shop (街の電器屋さん): a washing machine and a small fridge on show, a rack of batteries and bulbs, a fan in summer and an oil heater in winter */
            const wh='#f4f5f2';PX(p,-.215,-.153,0,.074,.012,.064,wh);PM(p,new THREE.CylinderGeometry(.0215,.0215,.004,16).rotateX(Math.PI/2),'#c9ced4',-.184,.034,.066,{flatShading:false});PM(p,new THREE.CylinderGeometry(.0155,.0155,.004,16).rotateX(Math.PI/2),'#5d7f99',-.184,.034,.0685,{flatShading:false,roughness:.2});
            PX(p,-.21,-.158,.062,.07,.064,.067,'#c9ced4');PX(p,-.17,-.162,.064,.068,.067,.0695,'#3b404b',null,false);
            PX(p,-.145,-.087,0,.108,.012,.062,wh);PX(p,-.143,-.089,.072,.106,.062,.065,'#e9ebe8');PX(p,-.143,-.089,.003,.07,.062,.065,'#e9ebe8');PX(p,-.096,-.093,.076,.1,.065,.069,'#b8bec4');PX(p,-.096,-.093,.04,.066,.065,.069,'#b8bec4');
            {const x0=-.078,x1=-.02,z0=.016,z1=.05;[[x0,z0],[x1,z0],[x0,z1],[x1,z1]].forEach(([x,z])=>PX(p,x-.0015,x+.0015,0,.128,z-.0015,z+.0015,'#8d949c'));
              [.004,.044,.084,.124].forEach(y=>PX(p,x0+.0017,x1-.0017,y,y+.003,z0+.0005,z1-.0005,'#e9ecef'));
              [.007,.047,.087].forEach((y,r)=>{for(let k=0;k<5;k++){const x=x0+.004+k*.0105,h=.022+((k+r)%2)*.006;PX(p,x,x+.009,y,y+h,z0+.004,z1-.004,['#e0453c','#2f6fae','#f2c230','#3f8f45','#f4f5f2'][(k+r*2)%5])}})}
            if(winter){PC(p,.021,.021,.064,14,'#9aa7b4',.025,0,.038,{flatShading:false});PC(p,.022,.022,.006,14,'#3b404b',.025,.064,.038,{flatShading:false});PX(p,.017,.033,.024,.04,.0585,.0605,'#ff8a3d',lit?{emissive:'#ff6a2a',emissiveIntensity:1.2,name:'lamp'}:{emissive:'#ff7a3a',emissiveIntensity:.35},false)}
            else{const x=.025,z=.038;PC(p,.017,.018,.005,12,'#e9ecef',x,0,z,{flatShading:false});PC(p,.0028,.0028,.074,6,'#e9ecef',x,.005,z);PI(p,.008,'#e9ecef',x,.087,z-.004,[1,1,1.2]);
              const rg=PM(p,new THREE.TorusGeometry(.0175,.0012,4,20),'#c9ced4',x,.087,z+.0052);for(let k=0;k<3;k++){const b=PI(p,.0068,'#9fd0e8',x+Math.cos(k*2.094)*.0098,.087+Math.sin(k*2.094)*.0098,z+.0052,[1,.55,.18],0,{},0);b.rotation.z=k*2.094}PI(p,.0035,'#e9ecef',x,.087,z+.0072,null,0,{},0)}
            if(rich)nobori(p,-.236,.03,1)}
          else{/* the other corner shops: a planter by the window with low shrubs (flowering when it is not winter) */
            PX(p,-.16,.0,0,.04,.012,.06,'#f1ece2');PX(p,-.156,-.004,.04,.0425,.016,.056,'#6b4a30',null,false);
            for(let k=0;k<4;k++)PI(p,.016,winter?'#4f7f4a':'#5fae4a',-.14+k*.04,.0527,.036,[1.1,.75,.9],0,{},k*.9);if(!winter)for(let k=0;k<5;k++)PI(p,.0045,pick(gq,['#f49ab8','#ffffff','#f4c542']),-.148+k*.031,.0466,.0168,null,0,{},k*.9)}};

        /* ---- the shop bodies: the box with the shopfront recesses cut out below the fascia (y .03 to .26), so an open front shows an interior ---- */
        const agBody=(w,H,d,wc,cx,pz,recs)=>{const X0=cx-w/2,X1=cx+w/2,Z0=pz-d/2,Z1=pz+d/2,rd=v=>Math.round(v*1e6)/1e6;PX(AGS,X0,X1,.26,.03+H,Z0,Z1,wc);
          const xs=[...new Set([X0,X1,...recs.flatMap(r=>[r[0],r[1]])].map(rd))].sort((a,b)=>a-b),zs=[...new Set([Z0,Z1,...recs.flatMap(r=>[r[2],r[3]])].map(rd))].sort((a,b)=>a-b);
          /* in strips across the shop (x), so the only seams are across it */for(let j=0;j+1<zs.length;j++){let s=null;for(let i=0;i+1<xs.length;i++){const mx=(xs[i]+xs[i+1])/2,mz=(zs[j]+zs[j+1])/2,on=!recs.some(r=>mx>r[0]&&mx<r[1]&&mz>r[2]&&mz<r[3]);
            if(on&&s===null)s=xs[i];if(s!==null&&(!on||i+2===xs.length)){const e2=on?xs[i+1]:xs[i];PX(AGS,s,e2,.06,.26,zs[j],zs[j+1],wc);s=null}}}};
        /* how deep each front is set back: open fronts deepest, glass fronts enough to show a shop inside */
        const RD=(type)=>({veg:.14,fish:.14,flower:.12}[type]||.075);
        const OPEN=type=>type==='veg'||type==='fish'||type==='flower';

        /* ---- a shopfront, in its frame (y 0 the slab top; the opening runs from the plinth top .03 to .23, half-width OW, set back R) ---- */
        const agFront=(px,py,pz,ry,W,nm,sc,type,R)=>{const p=LF(px,py,pz,ry,ry===0),OW=W/2-.018,h=new THREE.Group();h.position.set(px,py,pz);h.rotation.y=ry;g.add(h);
          /* fascia, name board and awning as before */PX(p,-(W-.02)/2,(W-.02)/2,.27,.34,.0003,.022,sc);sign(nm,sc,'#ffffff',W-.08,.055,px+Math.sin(ry)*.027,py+.305,pz+Math.cos(ry)*.027,ry);awning(p,W-.04,.25,mix(sc,'#ffffff',.08));{const az=OPEN(type)&&AFV===3?.0163:.0028;[-1,1].forEach(s=>PR(p,s*(W/2-.05),.2,az,s*(W/2-.05),.2315,.085,.0018,'#5d6066'))}
          /* inside: a floor, a back wall lit at night, two ceiling lights (the only lit panes the night pass may switch off, two to a front as before) */
          const zb=-R+.003;PX(p,-OW,OW,.03,.23,-R,zb,'#f3ebdc',lit?{emissive:'#ffd39a',emissiveIntensity:.95}:{});PX(p,-OW+.0003,OW-.0003,.03,.033,zb,-.021,'#d6cfc2',lit?{emissive:'#ffd39a',emissiveIntensity:.35}:null,false);
          [-1,1].forEach(s=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.07,.006,.012),mat(lit?winLit:'#f6f4ee',lit?emis:{}));m.position.set(s*OW/2,.227,-R/2);h.add(m)});
          agInside(p,type,OW,zb,R);
          const ST=AFV===2?{fc:'#6b4a2f',t:.009,kick:'#7a5536'}:AFV===3?{fc:'#c3c8cc',t:.005,kick:'#c3c8cc'}:{fc:type==='cafe'||type==='wagashi'?'#5b3a24':type==='book'||type==='denki'?'#b9bfc4':'#4a4038',t:type==='cafe'||type==='wagashi'?.009:.006,kick:type==='cafe'||type==='wagashi'?'#6b4a2f':'#c9b8a0'};
          const fc=ST.fc,ft=ST.t,FZ0=-.01,FZ1=.0025/* the frame stands 2.5 mm proud of the wall */,GZ0=-.0068,GZ1=-.0052,glM=new THREE.MeshStandardMaterial({color:'#d4ebf5',transparent:true,opacity:lit?.12:.26,roughness:.05,metalness:.1,depthWrite:false});
          const fr=(x0,x1,y0,y1,c=fc,z0=FZ0,z1=FZ1)=>PX(p,Math.max(x0,-OW+.0003),Math.min(x1,OW-.0003),y0,Math.min(y1,.2297),z0,z1,c)/* clear of the opening's sides and head by .3 mm */,gl=(x0,x1,y0,y1,z0=GZ0,z1=GZ1)=>PX(p,x0,x1,y0,y1,z0,z1,glM,null,false);
          if(OPEN(type)&&AFV!==2){/* open to the lane all day: posts and a head (a rolled-up shutter in its box under the fascia for the modern front) */
            if(AFV===3){fr(-OW,-OW+.008,.03,.196,'#c3c8cc',-.012,.0025);fr(OW-.008,OW,.03,.196,'#c3c8cc',-.012,.0025);PX(p,-OW+.0003,OW-.0003,.196,.2297,-.012,.016,'#d3d7da');PX(p,-OW+.0085,OW-.0085,.1935,.196,.002,.014,'#aab1b7',null,false)}
            else{fr(-OW,-OW+.012,.03,.212,'#5b4636',-.012,.0025);fr(OW-.012,OW,.03,.212,'#5b4636',-.012,.0025);fr(-OW,OW,.212,.23,'#5b4636',-.012,.0025)}
            if(type==='flower'){/* the flower shop's glass sliding doors stand pushed back to both sides */[-1,1].forEach(s=>[0,1].forEach(k=>{const xa=s*(OW-.004-k*.012),xb=xa-s*.062,z0=-.0158-k*.0047,z1=z0+.0035,lo=Math.min(xa,xb),hi=Math.max(xa,xb);
              PX(p,lo,hi,.03,.036,z0,z1,'#c3c8cc');PX(p,lo,hi,.19,.196,z0,z1,'#c3c8cc');PX(p,lo,lo+.005,.036,.19,z0,z1,'#c3c8cc');PX(p,hi-.005,hi,.036,.19,z0,z1,'#c3c8cc');gl(lo+.005,hi-.005,.036,.19,z0+.0015,z1-.0015)}))}
            return}
          /* the frame round the opening */fr(-OW,-OW+ft,.03,.23);fr(OW-ft,OW,.03,.23);fr(-OW+ft,OW-ft,.23-ft,.23);
          const TY=AFV===2?.185:.2,DX=AFV===2?-OW:(type==='cafe'||type==='bread'||type==='zakka'?.11:type==='wagashi'?.1:.09);
          if(AFV===2){/* Showa: four wooden sliding leaves on two tracks under a transom of frosted glass with upright bars (欄間); the door leaf stands a little open; an open-fronted shop has them all pushed to the sides */
            fr(-OW+ft,OW-ft,TY-.005,TY+.005);gl(-OW+ft,OW-ft,TY+.005,.23-ft);for(let k=1;k<8;k++)fr(-OW+k*(2*OW)/8-.002,-OW+k*(2*OW)/8+.002,TY+.005,.23-ft,fc,-.008,-.002);PX(p,-OW+ft+.0003,OW-ft-.0003,.03,.034,-.02,0,'#5a3c24');
            const LW2=(2*OW-2*ft)/4+.008,leaf=(xa,tr)=>{const z0=tr?-.0185:-.0095,z1=z0+.007,x1=xa+LW2;PX(p,xa,xa+.008,.034,TY-.005,z0,z1,fc);PX(p,x1-.008,x1,.034,TY-.005,z0,z1,fc);PX(p,xa+.008,x1-.008,.034,.074,z0,z1,ST.kick);PX(p,xa+.008,x1-.008,.074,.08,z0,z1,fc);PX(p,xa+.008,x1-.008,.124,.128,z0+.001,z1-.001,fc);PX(p,xa+.008,x1-.008,TY-.011,TY-.005,z0,z1,fc);
              PX(p,xa+.008,x1-.008,.08,TY-.011,z0+.0025,z1-.0025,glM,null,false)};
            const x0=-OW+ft;if(OPEN(type)){leaf(x0,0);leaf(x0+.012,1);leaf(OW-ft-LW2,0);leaf(OW-ft-LW2-.012,1)}else{leaf(x0,0);leaf(x0+LW2-.008,1);leaf(x0+2*(LW2-.008),0);leaf(x0+3*(LW2-.008)-.045,1)}
            if(type==='wagashi')noren(p,OW-ft-LW2-.03,OW-ft,TY);return}
          /* a transom bar over the whole opening, glass above it */fr(-OW+ft,OW-ft,TY-ft/2,TY+ft/2);gl(-OW+ft,OW-ft,TY+ft/2,.23-ft);
          /* the display window: a low wall (kick) under the glass, upright bars between panes */
          const kh=AFV===3?.036:type==='cafe'||type==='wagashi'?.075:type==='bread'?.07:.045;fr(-OW+ft,DX-ft/2,.03,kh,ST.kick,-.01,-.001);fr(-OW+ft,DX-ft/2,kh,kh+ft);gl(-OW+ft,DX-ft/2,kh+ft,TY-ft/2);fr(DX-ft/2,DX+ft/2,.03,TY-ft/2);
          const np=AFV===3?2:type==='cafe'||type==='wagashi'?3:2;for(let k=1;k<np;k++){const x=-OW+ft+k*(DX-ft/2+OW-ft)/np;fr(x-ft/2,x+ft/2,kh+ft,TY-ft/2,fc,-.009,-.001)}
          if(type==='cafe'&&AFV===1){/* a café curtain on a rod across the lower panes, inside */PX(p,-OW+ft+.0003,DX-ft/2-.0003,kh+ft+.0003,kh+ft+.05,-.0127,-.0103,'#f3ead2',lit?{emissive:'#ffd39a',emissiveIntensity:.25}:{})}
          /* the door */const d0=DX+ft/2,d1=OW-ft,dm=(d0+d1)/2,auto=AFV===3||type==='book'||type==='denki';
          if(auto){/* an automatic sliding door: two framed glass leaves meeting in the middle, the sensor over them */[[d0,dm],[dm,d1]].forEach(([a,b])=>{PX(p,a,b,.03,.036,-.009,-.003,fc);PX(p,a,b,TY-ft/2-.006,TY-ft/2,-.009,-.003,fc);PX(p,a,a+.005,.036,TY-ft/2-.006,-.009,-.003,fc);PX(p,b-.005,b,.036,TY-ft/2-.006,-.009,-.003,fc);gl(a+.005,b-.005,.036,TY-ft/2-.006,-.0068,-.0052)});
            PX(p,dm-.014,dm+.014,TY+ft/2+.0003,TY+ft/2+.012,.0028,.008,'#2b2e33')}
          else if(type==='cafe'||type==='wagashi'&&AFV===1){/* a wooden door: panelled below, a small window above, a brass knob (the confectioner's a sliding pair under its noren) */
            if(type==='wagashi'){const LW2=(d1-d0)/2+.004;[[d0,0],[d1-LW2,1]].forEach(([xa,tr])=>{const z0=tr?-.0185:-.0095,z1=z0+.007,x1=xa+LW2;PX(p,xa,xa+.008,.03,TY-ft/2,z0,z1,fc);PX(p,x1-.008,x1,.03,TY-ft/2,z0,z1,fc);PX(p,xa+.008,x1-.008,.03,.074,z0,z1,ST.kick);PX(p,xa+.008,x1-.008,TY-ft/2-.008,TY-ft/2,z0,z1,fc);for(let k=1;k<4;k++)PX(p,xa+.008,x1-.008,.074+k*(TY-.082-.074)/4-.0015,.074+k*(TY-.082-.074)/4+.0015,z0+.001,z1-.001,fc);PX(p,xa+.008,x1-.008,.074,TY-ft/2-.008,z0+.0025,z1-.0025,glM,null,false)});noren(p,d0,d1,TY)}
            else{PX(p,d0,d1,.03,TY-ft/2,-.009,-.003,'#7a4a2e');PX(p,d0+.012,d1-.012,.05,.1,-.003,-.0005,'#8a5a3a');PX(p,d0+.012,d1-.012,.11,TY-ft/2-.014,-.003,-.0005,'#5b3a24');PX(p,d0+.016,d1-.016,.114,TY-ft/2-.018,-.0005,.002,lit?winLit:'#9fc3d4',lit?{emissive:'#ffd39a',emissiveIntensity:.6,name:'lamp'}:{roughness:.2},false);PI(p,.0035,'#c9a227',d0+.01,.105,.001,null,1,{flatShading:false,metalness:.6,roughness:.3})}}
          else{/* a framed glass door with a push bar */PX(p,d0,d1,.03,.04,-.009,-.003,fc);PX(p,d0,d1,TY-ft/2-.008,TY-ft/2,-.009,-.003,fc);PX(p,d0,d0+.008,.04,TY-ft/2-.008,-.009,-.003,fc);PX(p,d1-.008,d1,.04,TY-ft/2-.008,-.009,-.003,fc);gl(d0+.008,d1-.008,.04,TY-ft/2-.008,-.0068,-.0052);
            PX(p,d0+.002,d1-.002,.112,.116,.003,.007,'#c9ced4');PX(p,d0+.002,d0+.006,.112,.116,-.003,.003,'#c9ced4');PX(p,d1-.006,d1-.002,.112,.116,-.003,.003,'#c9ced4')}
          if(type==='wagashi'&&AFV===3)noren(p,d0,d1,TY)};
        /* a shop curtain (暖簾) in front of a door: three indigo panels on a rod held off the frame, a white mark on the middle one */
        const noren=(p,x0,x1,ty)=>{PX(p,x0+.003,x0+.009,ty-.0135,ty-.001,.0028,.0115,'#3b2a1e');PX(p,x1-.009,x1-.003,ty-.0135,ty-.001,.0028,.0115,'#3b2a1e');PM(p,new THREE.CylinderGeometry(.0022,.0022,x1-x0-.012,6).rotateZ(Math.PI/2),'#3b2a1e',(x0+x1)/2,ty-.009,.0093);
          const n=3,wd=(x1-x0-.012)/n;for(let k=0;k<n;k++)PX(p,x0+.006+k*wd+.001,x0+.006+(k+1)*wd-.001,ty-.07,ty-.0085,.0116,.0136,'#26365e',{},false);PM(p,new THREE.CylinderGeometry(.009,.009,.002,14).rotateX(Math.PI/2),'#f4f1ea',(x0+x1)/2,ty-.038,.0147,{},null,false)};
        /* what can be seen inside, against the back wall (zb) and on the floor (.033) */
        const agInside=(p,type,OW,zb,R)=>{const F=.033,sh=(y,a=-OW+.012,b=OW-.012,dz=.024,c='#a8794e')=>PX(p,a,b,y,y+.004,zb,zb+dz,c,null,false);
          if(type==='veg'){PX(p,-OW+.012,OW-.07,F,F+.03,zb,zb+.05,'#8a6a4a');PX(p,-OW+.012,OW-.07,F+.03,F+.06,zb,zb+.025,'#8a6a4a');let k=0;for(let x=-OW+.022;x<OW-.08;x+=.021,k++){PI(p,.008,['#e0453c','#f29b38','#9ccc65','#c9a066','#f2d13c'][(k/3|0)%5],x,F+.03+.0065,zb+.038,[1,.8,1],0,{});PI(p,.008,['#3f7a2f','#e0453c','#d9a35a','#f4f1ea'][(k/3|0)%4],x,F+.06+.0065,zb+.013,[1,.8,1],0,{})}
            PX(p,OW-.06,OW-.022,F,F+.03,zb+.02,zb+.07,'#c49a6c');PX(p,OW-.058,OW-.024,F+.03,F+.056,zb+.024,zb+.066,'#caa274')}
          else if(type==='fish'){PX(p,-OW+.012,OW-.07,F,F+.05,zb,zb+.05,'#f4f6f6');PX(p,-OW+.016,OW-.074,F+.05,F+.054,zb+.004,zb+.046,'#e3f2fb');for(let k=0;k<7;k++)PI(p,.5,['#8d9aa8','#e0614f','#6f8296'][k%3],-OW+.05+k*.045,F+.054+.004,zb+.025,[.05,.013,.01],1);PX(p,-OW+.012,OW-.07,F+.1,F+.104,zb,zb+.02,'#dfe7ec',null,false)}
          else if(type==='flower'){for(let k=0;k<6;k++){const [cl,kd]=(FLW[T.season]||FLW.夏)[(k+3)%6];bunch(p,-OW+.03+k*.05,F,zb+.02,cl,kd,'#2f3438')}sh(.13);for(let k=0;k<5;k++)pot(p,-OW+.04+k*.06,.134,zb+.012,.009,.014,['#f49ab8','#ffffff','#f4c542'][k%3])}
          else if(type==='bread'){PX(p,-OW+.012,OW-.012,F,F+.04,zb,zb+.03,'#8a5a3a');[.09,.135].forEach(y=>sh(y,-OW+.012,OW-.012,.022));let k=0;for(let x=-OW+.03;x<OW-.03;x+=.03,k++){PI(p,.011,k%2?'#c98a45':'#e0a04e',x,F+.04+.007,zb+.015,[1.1,.6,.9],0,{});PI(p,.009,'#d9a05a',x+.01,.094+.005,zb+.011,[1.2,.6,.9],0,{});PI(p,.009,k%2?'#b97a3a':'#d9a05a',x,.139+.005,zb+.011,[1.2,.6,.9],0,{})}}
          else if(type==='book'){[F,.075,.125].forEach((y,r)=>{sh(y,-OW+.012,OW-.012,.024,'#7a4e33');let x=-OW+.017;while(x<OW-.019){const t=.004+gq()*.004,hh=.026+gq()*.008;PX(p,x,x+t,y+.004,y+.004+hh,zb+.003,zb+.02,pick(gq,['#e0453c','#3d78b0','#f2d13c','#3f8f45','#f4f1ea','#e8803a','#7a4a9e','#2b2b2b','#5fb0d8']),null,false);x+=t+.001}});sh(.175,-OW+.012,OW-.012,.024,'#7a4e33')}
          else if(type==='cafe'){PX(p,-OW+.012,OW-.09,F,F+.055,zb,zb+.03,'#6b4a2f');PX(p,-OW+.01,OW-.088,F+.055,F+.059,zb,zb+.033,'#3b2a1e');PX(p,-.06,-.03,F+.059,F+.085,zb+.004,zb+.022,'#c9ced4');
            [-.045,.035].forEach(x=>{PC(p,.0012,.0012,.06,4,'#2b2b2b',x,.17,-R*.5,{},false);PM(p,new THREE.ConeGeometry(.016,.014,10,1,true),'#e8d6a8',x,.163,-R*.5,lit?{emissive:'#ffd27a',emissiveIntensity:1.2,name:'lamp',side:THREE.DoubleSide}:{side:THREE.DoubleSide},null,false)})}
          else if(type==='wagashi'){PX(p,-OW+.012,OW-.012,F,F+.04,zb,zb+.025,'#7a4e33');for(let k=0;k<6;k++)PX(p,-OW+.02+k*.04,-OW+.05+k*.04,F+.04,F+.058,zb+.005,zb+.02,['#f6efe2','#c8323a','#f6efe2'][k%3])}
          else if(type==='denki'){sh(.08,-OW+.012,OW-.07,.024,'#e9ecef');[[-OW+.06,0],[-OW+.16,1]].forEach(([x,i])=>{PX(p,x-.04,x+.04,.084,.134,zb+.008,zb+.014,'#22262b');PX(p,x-.036,x+.036,.088,.13,zb+.014,zb+.0165,lit?'#7fb3e0':'#2f3a46',lit?{emissive:'#6aa8e0',emissiveIntensity:.7,name:'lamp'}:{roughness:.15},false)});PX(p,OW-.06,OW-.016,F,F+.14,zb+.0003,zb+.035,'#f4f5f2')}
          else{sh(.09);sh(.14);for(let k=0;k<8;k++){PX(p,-OW+.02+k*.055,-OW+.05+k*.055,F,F+.02+(k%3)*.008,zb+.004,zb+.024,['#e0453c','#3d78b0','#f2c230','#f4f1ea'][k%4]);PX(p,-OW+.02+k*.055,-OW+.045+k*.055,.094,.114,zb+.004,zb+.02,['#3f8f45','#e8803a','#f4f1ea'][k%3])}}};
        /* merge what was built per material, a single mesh each */
        const agBake=__AGBAKE__;
'''

BAKE = r"""()=>{if(__NOMERGE__)return;/* under the roof (no snow) parts of one finish share a material, their colours carried per vertex; the rest merge per material */
          const VC=new Map();[AGR,AGS].forEach(GR=>{GR.updateMatrixWorld(true);const inv=GR.matrixWorld.clone().invert(),BK=new Map(),L=[],vc=GR===AGR;GR.traverse(o=>{if(o.isMesh)L.push(o)});
          L.forEach(o=>{const mt=o.material,f=vc&&!mt.map,pk=f?JSON.stringify([mt.flatShading,mt.roughness,mt.metalness,mt.side,mt.transparent,mt.opacity,mt.depthWrite,mt.emissive.getHex(),mt.emissiveIntensity,mt.name]):mt.uuid,k=pk+'|'+(o.castShadow?1:0);
            let b=BK.get(k);if(!b){let m2=mt;if(f){m2=VC.get(pk);if(!m2){m2=mt.clone();m2.color.set('#ffffff');m2.vertexColors=true;VC.set(pk,m2)}}BK.set(k,b={m:m2,c:o.castShadow,g:[],f})}
            const ge=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();Object.keys(ge.attributes).forEach(a=>{if(a!=='position'&&a!=='normal'&&!(a==='uv'&&mt.map))ge.deleteAttribute(a)});
            if(f){const n=ge.attributes.position.count,ca=new Float32Array(n*3);for(let i=0;i<n;i++){ca[i*3]=mt.color.r;ca[i*3+1]=mt.color.g;ca[i*3+2]=mt.color.b}ge.setAttribute('color',new THREE.BufferAttribute(ca,3))}
            ge.applyMatrix4(inv.clone().multiply(o.matrixWorld));b.g.push(ge)});
          L.forEach(o=>o.geometry.dispose());GR.clear();BK.forEach(b=>{const m=new THREE.Mesh(BGU.mergeGeometries(b.g,false),b.m);m.castShadow=b.c;m.receiveShadow=true;GR.add(m)})})}"""

def edits(gv, fv, param=False):
    js = AGJS.replace('__AGV__', 'window.__AGV|0' if param else str(gv)).replace('__AFV__', 'window.__AFV|0' if param else str(fv))
    js = js.replace('__AGBAKE__', BAKE.replace('__NOMERGE__', '!!window.__AGNOMERGE' if param else 'false'))
    E = []
    # 1. the new helpers, after the old goods (which stay: they are still run, unseen, to keep the random stream)
    a = "const ab=B(.006,.09,.06,'#2b2b2b',fx,.03,pz);ab.rotation.z=e*.15}};"
    E.append((a, a + js.rstrip('\n')))
    # 2. the shop body, with its shopfront recesses cut out under a new front
    a = "/* the building and its plinth */B(w,H,d,wc,cx,.03,pz);"
    E.append((a, "/* the building and its plinth (under a new front, the box has the shopfront recesses cut out below the fascia) */"
                 "if(AFV){const R=Math.min(RD(type),q===NS-1?.1:1),ow=(d-.04)/2-.018,rs=[e>0?[x0,x0+R,pz-ow,pz+ow]:[x0-R,x0,pz-ow,pz+ow]];"
                 "if(q===NS-1){const cc=cx+e*.04,oc=(w-.14)/2-.018;rs.push([cc-oc,cc+oc,pz+d/2-.06,pz+d/2])}agBody(w,H,d,wc,cx,pz,rs)}else B(w,H,d,wc,cx,.03,pz);"))
    # 3. the shopfront and the goods out in front of it
    a = "front(x0-e*.0,.03,pz,-e*Math.PI/2,d-.04,nm,sc);goods(type,x0-e*.04,pz,e);"
    E.append((a, "if(AFV)agFront(x0,.03,pz,-e*Math.PI/2,d-.04,nm,sc,type,Math.min(RD(type),q===NS-1?.1:1));else front(x0-e*.0,.03,pz,-e*Math.PI/2,d-.04,nm,sc);"
                 "if(AGV){/* the old goods are worked through unseen so the random stream stays the same */const _a=g.add;g.add=function(){return this};try{goods(type,x0-e*.04,pz,e)}finally{g.add=_a}agGoods(LF(x0-(AFV?0:e*.013),.03,pz,-e*Math.PI/2),type)/* clear of the old front's sills when it is kept */}else goods(type,x0-e*.04,pz,e);"))
    # 4. the corner shop's street front: what kind of shop it is goes by its name
    a = "front(cx+e*.04,.03,fz,0,w-.14,SN[(si+T.seed)%6],'#3d7cc9');"
    E.append((a, "const cn=SN[(si+T.seed)%6],ck=cn==='やまだや'?'wagashi':cn==='ひかり堂'?'denki':'zakka';/* やまだや a Japanese confectioner, ひかり堂 the electrical shop, the rest general shops */"
                 "if(AFV)agFront(cx+e*.04,.03,fz,0,w-.14,cn,'#3d7cc9',ck,.06);else front(cx+e*.04,.03,fz,0,w-.14,cn,'#3d7cc9');"))
    # 5. its goods (the planter's three random colours are still drawn from the old stream)
    a = "B(.16,.05,.06,'#f1ece2',cx+e*.16,.03,fz+.08);if(!winter)for(let f=0;f<6;f++)add(SPH(.018,8,6),f%2?'#5fae4a':pick(zq,['#f49ab8','#ffffff','#f4c542']),cx+e*.16-.06+f*.024,.095,fz+.08+(f%2?.01:-.01),{flatShading:false},false)}"
    E.append((a, "if(AGV){if(!winter)for(let f=0;f<6;f+=2)zq();agCorner(LF(cx+e*.04,.03,fz+(AFV?0:.011),0,1),ck)}else{" + a + "}"))
    # 6. merge the new parts per material once the shops are built
    a = "/* the roof: a clear barrel vault between the shop rows"
    E.append((a, "agBake();" + a))
    return E

def main(argv):
    gv = fv = 0; check = param = False; src = dst = None; i = 0
    while i < len(argv):
        x = argv[i]
        if x in ('--goods', '--variant'): gv = int(argv[i + 1]); i += 2; continue
        if x == '--front': fv = int(argv[i + 1]); i += 2; continue
        if x == '-o': dst = argv[i + 1]; i += 2; continue
        if x in ('-h', '--help'): print(__doc__); return
        if x == '--check': check = True
        elif x == '--param': param = True
        elif src is None: src = x
        elif dst is None: dst = x
        else: sys.exit('too many arguments')
        i += 1
    if src is None: sys.exit(__doc__)
    if gv not in (0, 1, 2) or fv not in (0, 1, 2, 3): sys.exit('--goods 0..2, --front 0..3')
    dst = dst or src
    t = open(src, encoding='utf-8').read()
    E = edits(gv, fv, param)
    bad = [(a[:70], t.count(a)) for a, b in E if t.count(a) != 1]
    if bad:
        for a, n in bad: print('anchor x%d: %s' % (n, a))
        sys.exit(1)
    if check:
        print('ok: %d anchors, each exactly once' % len(E)); return
    if gv == 0 and fv == 0 and not param:
        open(dst, 'w', encoding='utf-8').write(t); print('goods 0, front 0: unchanged'); return
    for a, b in E: t = t.replace(a, b, 1)
    open(dst, 'w', encoding='utf-8').write(t)
    print('written %s (goods %d, front %d%s)' % (dst, gv, fv, ', param' if param else ''))

if __name__ == '__main__':
    main(sys.argv[1:])

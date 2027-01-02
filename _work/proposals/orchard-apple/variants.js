        /* [orchard-apple test] variants 1..6 of the 果樹園 cell, all apple orchards. Everything stays inside this cell (x0±.5, z0±.5) and stands on its ground.
           1 今のりんご園   (unchanged from the first orchard test) low open-centre trees, grass alley, autumn sheet / crates / ladder
           2 わい化・高密植  slender spindle trees on stakes along a post-and-wire row, tight rows, mown alleys
           3 丸葉の大木     one big old round-canopy tree per cell, heavy limbs held up by wooden props (支柱), tall ladders, wooden apple boxes
           4 袋かけ         open-centre rows; spring: mason-bee boxes, summer: paper bags on the fruit, autumn: unbagged fruit colouring on the silver sheet
           5 観光りんご園   rows with a farm stand, a sign and banners, visitors with baskets; red and yellow varieties
           6 枝吊りと雪の剪定  a centre pole in each tree with ropes to the limbs; winter: pruning on ladders in the snow, cut-branch piles
           Rows run along the long side of the whole orchard plot (u along the rows, v across them). */
        {const OV=window.__OV|0,S=T.season,W=winter,q=rng(o.sd+OV*101),GB=v=>{window.__orcBase=v},
          isO=(a,b)=>{const m=C[c.i+a]?.[c.j+b];return !!(m&&m.o&&m.o.k==='orc'&&m.e===c.e)},
          BARK=W?'#6b5446':'#7a5236',cc=capC(c),
          ico=(r,d=0)=>new THREE.IcosahedronGeometry(r,d),
          /* a clump of foliage / blossom: a flattened icosahedron */
          clump=(x,y,z,r,sy,col,d=0)=>put(ico(r,d).scale(1,sy,1).rotateY(q()*6.28).translate(x,y,z),col),
          ball=(x,y,z,r,col)=>put(ico(r,0).rotateY(q()*6.28).translate(x,y,z),col),
          rod=(ax,ay,az,bx,by,bz,r0,r1,col)=>put(limb(ax,ay,az,bx,by,bz,r0,r1),col),
          /* upright trunk / post standing exactly on the ground at y0 */
          post=(x,y0,z,h,r0,r1,col,seg=6)=>{GB(y0);put(new THREE.CylinderGeometry(r1,r0,h,seg).translate(x,y0+h/2,z),col);GB(null)},
          /* a yellow plastic harvest crate (コンテナ) with fruit heaped in it */
          crate=(x,y0,z,ry,fc,n=1)=>{for(let k=0;k<n;k++){GB(y0+k*.042);box(.085,.042,.06,x,y0+k*.042,z,'#f0c23a',{},ry);GB(null)}
            if(fc){const yt=y0+n*.042;for(let a=0;a<2;a++)for(let b=0;b<2;b++){const lx=(a-.5)*.03,lz=(b-.5)*.026,cs=Math.cos(ry),sn=Math.sin(ry);ball(x+lx*cs+lz*sn,yt-.004,z-lx*sn+lz*cs,.016,fc)}}},
          /* a shallow round basket (かご) of fruit */
          basket=(x,y0,z,fc)=>{GB(y0);put(new THREE.CylinderGeometry(.05,.038,.035,8).translate(x,y0+.0175,z),'#b9884c');GB(null);for(let k=0;k<5;k++){const a=k*1.26;ball(x+Math.cos(a)*.024*(k?1:0),y0+.036,z+Math.sin(a)*.024*(k?1:0),.017,fc)}},
          /* the three-legged orchard ladder (三脚): two rails with rungs and a third leg, all meeting at the top */
          ladder=(x,y0,z,ry,h=.26)=>{const cs=Math.cos(ry),sn=Math.sin(ry),P=(u,v,y)=>[x+u*cs+v*sn,y,z-u*sn+v*cs],A=P(0,0,y0+h),Lf=P(-.045,.075,y0),Rf=P(.045,.075,y0),Bf=P(0,-.1,y0),AL='#c8ccca';
            GB(y0);[Lf,Rf,Bf].forEach(f=>rod(f[0],f[1]+.003,f[2],A[0],A[1],A[2],.006,.005,AL));GB(null);
            for(let k=1;k<=4;k++){const t=k/5.2,l=[Lf[0]+(A[0]-Lf[0])*t,Lf[1]+(A[1]-Lf[1])*t,Lf[2]+(A[2]-Lf[2])*t],r=[Rf[0]+(A[0]-Rf[0])*t,Rf[1]+(A[1]-Rf[1])*t,Rf[2]+(A[2]-Rf[2])*t];rod(l[0],l[1],l[2],r[0],r[1],r[2],.004,.004,AL)}},
          tuft=(y0,n=5)=>{if(W)return;for(let k=0;k<n;k++){const px=x0-.42+q()*.84,pz=z0-.42+q()*.84;GB(y0);cone(.022,.05,4,px,y0,pz,'#6aa04a');GB(null)}};

          /* ---------- 1 りんご / 4 桃: an open-centre tree (開心形): a short trunk, 3-4 scaffold limbs leaning out, foliage on the limbs and none in the middle ---------- */
          const openTree=(px,pz,y0,kind,k)=>{const peach=kind==='peach',nS=peach?3:4,TH=peach?.085:.1,R1=peach?.14:.13,RY=peach?.1:.085,a0=q()*6.28;
            post(px,y0,pz,TH,.03,.024,BARK);
            const ends=[];for(let s=0;s<nS;s++){const a=a0+s*6.283/nS+(q()-.5)*.35,ex=px+Math.cos(a)*R1,ez=pz+Math.sin(a)*R1,ey=y0+TH+RY;
              rod(px,y0+TH-.012,pz,ex,ey,ez,.018,.011,BARK);ends.push([ex,ey,ez,a]);
              /* thin side shoots off each scaffold */const m=.55,mx=px+(ex-px)*m,my=y0+TH+(ey-y0-TH)*m,mz=pz+(ez-pz)*m;rod(mx,my,mz,mx+Math.cos(a+.9)*.05,my+.05,mz+Math.sin(a+.9)*.05,.007,.004,BARK);
              if(W){/* pruned in winter: a few short upright spurs along the limb, the cut ends left blunt */rod(ex,ey-.004,ez,ex+Math.cos(a)*.03,ey+.05,ez+Math.sin(a)*.03,.008,.005,BARK);rod(mx,my,mz,mx-Math.cos(a+.9)*.03,my+.045,mz-Math.sin(a+.9)*.03,.006,.004,BARK)}}
            if(W)return;
            const spring=S==='春',G1=S==='秋'?(peach?'#7fa443':'#5f9440'):peach?'#5fa34a':'#4f9a45',G2=S==='秋'?(peach?'#97ab46':'#6f9a3e'):peach?'#6aad52':'#5aa64c';
            const BL=peach?['#ea5d98','#f27aa8']:['#fbf3f0','#f8dfe6'];
            const CL=[];ends.forEach(([ex,ey,ez,a],s)=>{const r=peach?(spring?.06:.075):.085,sy=peach?.6:.62,cy=ey+.02;
              if(spring&&peach){/* peach blossom comes before the leaves: tight pink clusters strung along bare limbs */for(let t=0;t<3;t++){const f=.45+t*.28,bx=px+(ex-px)*f,by=y0+TH+(ey-y0-TH)*f+.012,bz=pz+(ez-pz)*f;clump(bx,by,bz,.04+t*.006,.75,BL[t%2])}clump(ex,cy,ez,.055,.7,BL[s%2]);CL.push([ex,cy,ez,.055,.7]);return}
              clump(ex,cy,ez,r,sy,spring?BL[s%2]:s%2?G2:G1,1);CL.push([ex,cy,ez,r,sy]);
              /* a smaller clump between this limb and the next, still clear of the open centre */const a2=a+3.14/nS,rx=px+Math.cos(a2)*R1*.8,rz=pz+Math.sin(a2)*R1*.8;rod(px,y0+TH-.01,pz,rx,cy+.02,rz,.009,.006,BARK);clump(rx,cy+.03,rz,r*.66,sy,spring?BL[(s+1)%2]:s%2?G1:G2);CL.push([rx,cy+.03,rz,r*.66,sy]);
              if(spring&&!peach){/* apple blossom opens with the young leaves: a little fresh green under the white */clump(ex,cy-.03,ez,r*.6,.5,'#8cc45a')}});
            /* fruit sits on the outside of the crown, where it shows from afar */
            const onC=(cl,el0,el1)=>{const [cx,cy,cz,r,sy]=cl,a=q()*6.28,el=el0+q()*(el1-el0);return [cx+Math.cos(a)*Math.cos(el)*r*.92,cy+Math.sin(el)*r*sy*.92,cz+Math.sin(a)*Math.cos(el)*r*.92]};
            if(spring&&!peach){CL.forEach(cl=>{for(let f=0;f<2;f++){const [fx,fy,fz]=onC(cl,-.2,.8);ball(fx,fy,fz,.016,'#f1a2bb')}})}
            if(!peach&&S==='夏')CL.forEach((cl,i)=>{if(i%2)return;for(let f=0;f<2;f++){const [fx,fy,fz]=onC(cl,-.5,.4);ball(fx,fy,fz,.022,'#a8c94a')}});
            if(!peach&&S==='秋'){CL.forEach((cl,i)=>{for(let f=0;f<(i%2?0:3);f++){const [fx,fy,fz]=onC(cl,-.6,.5);ball(fx,fy,fz,.029,f%3?'#d62f2a':'#e8503a')}});
              /* a prop under one heavy limb */{const [ex,ey,ez]=ends[k%nS];GB(y0);rod(ex,y0,ez,ex,ey-.01,ez,.006,.006,'#b08a5a');GB(null)}}
            if(peach&&S==='夏'){CL.forEach((cl,i)=>{const [cx,cy,cz,r,sy]=cl;for(let f=0;f<(i%2?1:3);f++){const a=q()*6.28,d=r*(.55+q()*.25),bx=cx+Math.cos(a)*d,bz=cz+Math.sin(a)*d,top=cy-r*sy*.45;
                if(f===2){ball(bx,top-.02,bz,.03,'#f59a8c')}else{box(.032,.045,.032,bx,top-.045,bz,'#f2e9cf',{},a)}}})}
            if(peach&&S==='秋'){CL.forEach((cl,i)=>{if(i%2)return;for(let f=0;f<3;f++){const [fx,fy,fz]=onC(cl,-.7,.3);ball(fx,fy,fz,.03,f%2?'#f7a531':'#f28f3b')}})}};


          /* ---------- shared for 2..6: the row frame of the whole plot ---------- */
          const G0=L.all.filter(m=>m.o&&m.o.k==='orc'&&m.e===c.e);let i0=1e9,i1=-1e9,j0=1e9,j1=-1e9;G0.forEach(m=>{i0=Math.min(i0,m.i);i1=Math.max(i1,m.i);j0=Math.min(j0,m.j);j1=Math.max(j1,m.j)});
          const AX=(i1-i0)>=(j1-j0)?0:1,/* 0: rows run along x */
            P=(u,v)=>AX?[x0-.5+v,z0-.5+u]:[x0-.5+u,z0-.5+v],DW=(du,dv)=>AX?[dv,du]:[du,dv],RYA=AX?Math.PI/2:0,
            nA=d=>AX?isO(0,d):isO(d,0),ord=AX?c.j-j0:c.i-i0,crs=AX?c.i-i0:c.j-j0,
            /* the direction (as a y rotation) that looks along +v, across the rows */
            ryV=(()=>{const [dx,dz]=DW(0,1);return Math.atan2(dx,dz)})();
          const spring=S==='春',summer=S==='夏',autumn=S==='秋';
          const RED=['#d62f2a','#e8503a','#c8262b'],YEL=['#e6cf45','#d4c23a','#efd95a'],GRN='#a8c94a',BAG=['#efe4c2','#e4d3a2','#f4ecd4'];
          const onC2=(cl,el0,el1)=>{const [cx,cy,cz,r,sy]=cl,a=q()*6.28,el=el0+q()*(el1-el0);return [cx+Math.cos(a)*Math.cos(el)*r*.92,cy+Math.sin(el)*r*sy*.92,cz+Math.sin(a)*Math.cos(el)*r*.92]};
          /* fruit sits on the outside of a crown clump, kept inside the cell */const inX=(v,r)=>Math.min(x0+.5-r*1.05,Math.max(x0-.5+r*1.05,v)),inZ=(v,r)=>Math.min(z0+.5-r*1.05,Math.max(z0-.5+r*1.05,v));
          const fruitOn=(CL,n,cols,r,el0=-.6,el1=.5)=>{for(let f=0;f<n;f++){const [fx,fy,fz]=onC2(CL[f%CL.length],el0,el1);ball(inX(fx,r),fy,inZ(fz,r),r,cols[f%cols.length])}};
          /* a paper bag (果実袋) hanging from the underside of the crown: a little tapered four-sided sack */
          const bagOn=(CL,n,r0=.011)=>{for(let f=0;f<n;f++){const [fx,fy,fz]=onC2(CL[f%CL.length],-.75,.15);put(new THREE.CylinderGeometry(r0,r0*1.35,r0*3.2,4).rotateY(q()*1.5).translate(inX(fx,r0*1.4),fy-r0*1.2,inZ(fz,r0*1.4)),BAG[f%3])}};
          /* ground bands across the rows: under-row strip, alleys, and in autumn the silver reflective sheet (反射シート) either side of each row.
             They tile v from 0 to 1 edge to edge, so everything in a row orchard stands on GY. */
          const bands=(rows,sheet,skip=-1)=>{if(W)return;const B=[],add=(a,b,col)=>{if(b-a>1e-4)B.push([a,b,col])},AL=mix(cc,'#fff6d8',.14),RW=mix(cc,'#6f6244',.28),SH='#dfe3e4';
            let v=0;rows.forEach((rv,ri)=>{const r0=rv-.06,r1=rv+.06;if(sheet&&ri!==skip){add(v,r0-.12,AL);add(r0-.12,r0,SH);add(r0,r1,RW);add(r1,r1+.13,SH);v=r1+.13}else{add(v,r0,AL);add(r0,r1,RW);v=r1}});add(v,1,AL);
            B.forEach(([a,b,col])=>{const [x,z]=P(.5,(a+b)/2);GB(ty);box(1,.003,b-a,x,ty,z,col,{},RYA,false);GB(null)})};
          const GY=W?ty:ty+.003;
          /* a few grass tufts down the middle of the alley */
          const tuftA=(v0,v1,n)=>{if(W||autumn)return;for(let k=0;k<n;k++){const [x,z]=P(.05+q()*.9,v0+q()*(v1-v0));GB(GY);cone(.02,.045,4,x,GY,z,'#6aa04a');GB(null)}};
          /* the classic wooden apple box (りんご箱) */
          const woodbox=(x,y0,z,ry,fc,n=1)=>{for(let k=0;k<n;k++){GB(y0+k*.046);box(.09,.046,.062,x,y0+k*.046,z,'#b88a55',{},ry);GB(null)}
            if(fc){const yt=y0+n*.046,cs=Math.cos(ry),sn=Math.sin(ry);for(let a=0;a<3;a++)for(let b=0;b<2;b++){const lx=(a-1)*.026,lz=(b-.5)*.026;ball(x+lx*cs+lz*sn,yt-.004,z-lx*sn+lz*cs,.015,fc[(a+b)%fc.length])}}};
          /* a cut-branch pile (剪定枝) lying on the ground */
          const twigs=(x,z,y0)=>{const a0=q()*3;GB(y0);for(let k=0;k<5;k++){const a=a0+(q()-.5)*.7,l=.05+q()*.04,cx=x+(q()-.5)*.03,cz=z+(q()-.5)*.03;rod(cx-Math.cos(a)*l,y0+.0045,cz-Math.sin(a)*l,cx+Math.cos(a)*l,y0+.0045,cz+Math.sin(a)*l,.0045,.003,BARK)}GB(null)};
          /* a farm worker / visitor: legs, body, head and a hat; arms up when picking or pruning */
          const person=(x,y0,z,ry,col,opt={})=>{const cs=Math.cos(ry),sn=Math.sin(ry),R=(a,b)=>[x+a*cs+b*sn,z-a*sn+b*cs];
            if(opt.gb!==false)GB(y0);[-1,1].forEach(e=>{const [lx,lz]=R(e*.011,0);put(new THREE.CylinderGeometry(.008,.009,.052,5).translate(lx,y0+.026,lz),opt.leg||'#4a4540')});GB(null);
            put(new THREE.CylinderGeometry(.019,.024,.066,6).translate(x,y0+.05+.031,z),col);
            put(ico(.022,1).translate(x,y0+.137,z),'#f1c9a5');
            if(opt.hat==='straw')cone(.036,.022,7,x,y0+.148,z,'#e3c98a');else if(opt.hat==='cap')put(ico(.022,0).scale(1,.55,1).translate(x,y0+.152,z),opt.hc||'#c8402c');else if(opt.hat==='towel')put(ico(.024,0).scale(1,.7,1).translate(x,y0+.146,z),'#f4f1ea');
            [-1,1].forEach(e=>{const [sx,sz]=R(e*.021,0);let t;if(opt.reach)t=R(e*.03,.035),rod(sx,y0+.105,sz,t[0],y0+.185,t[1],.0065,.005,col);else{t=R(e*.03,.012);rod(sx,y0+.105,sz,t[0],y0+.062,t[1],.0065,.005,col)}});
            if(opt.bk){const [bx,bz]=R(.036,.016);put(new THREE.CylinderGeometry(.022,.016,.022,7).translate(bx,y0+.055,bz),'#b9884c');if(opt.bk!==true){ball(bx-.006,y0+.07,bz,.011,opt.bk);ball(bx+.007,y0+.069,bz+.004,.011,opt.bk)}}};
          /* a worker standing on a three-legged ladder (made by ladder(): apex over (x,z), front legs .075 out along the ladder's +v) */
          const onLadder=(x,y0,z,ry,h,col)=>{const t=.42,cs=Math.cos(ry),sn=Math.sin(ry),fv=.075*(1-t)+.02;person(x+fv*sn,y0+h*t,z+fv*cs,ry+Math.PI,col,{gb:false,reach:true,hat:'towel'})};

          /* ---------- the open-centre apple tree, without fruit (returns its crown clumps and limb ends) ---------- */
          const oc=(px,pz,y0,s=1,nS=4)=>{const TH=.1*s,R1=.13*s,RYv=.085*s,a0=q()*6.28;post(px,y0,pz,TH,.03*s,.024*s,BARK);
            const ends=[];for(let k=0;k<nS;k++){const a=a0+k*6.283/nS+(q()-.5)*.35,ex=px+Math.cos(a)*R1,ez=pz+Math.sin(a)*R1,ey=y0+TH+RYv;rod(px,y0+TH-.012,pz,ex,ey,ez,.018*s,.011*s,BARK);ends.push([ex,ey,ez,a]);
              const m=.55,mx=px+(ex-px)*m,my=y0+TH+(ey-y0-TH)*m,mz=pz+(ez-pz)*m;rod(mx,my,mz,mx+Math.cos(a+.9)*.05*s,my+.05*s,mz+Math.sin(a+.9)*.05*s,.007,.004,BARK);
              if(W){rod(ex,ey-.004,ez,ex+Math.cos(a)*.03*s,ey+.05*s,ez+Math.sin(a)*.03*s,.008,.005,BARK);rod(mx,my,mz,mx-Math.cos(a+.9)*.03*s,my+.045*s,mz-Math.sin(a+.9)*.03*s,.006,.004,BARK)}}
            const CL=[];if(W)return {CL,ends,TH};
            const G1=autumn?'#5f9440':'#4f9a45',G2=autumn?'#6f9a3e':'#5aa64c',BL=['#fbf3f0','#f8e0e7'];
            ends.forEach(([ex,ey,ez,a],k)=>{const r=.085*s,cy=ey+.02*s;clump(ex,cy,ez,r,.62,spring?BL[k%2]:k%2?G2:G1,1);CL.push([ex,cy,ez,r,.62]);if(spring)clump(ex,cy-.03*s,ez,r*.6,.5,'#8cc45a')});
            /* apple blossom: the king bud still deep pink while the rest have opened white */
            if(spring)CL.forEach(cl=>{for(let f=0;f<2;f++){const [fx,fy,fz]=onC2(cl,-.1,.9);ball(fx,fy,fz,.013*s,'#ec8fae')}});
            return {CL,ends,TH}};

          /* ---------- 2 わい化・高密植: slender spindles (細型紡錘形) on stakes along a post-and-wire row ---------- */
          const dwarf=()=>{const rows=[.25,.75];bands(rows,autumn);
            const spindle=(px,y0,pz,k)=>{const H=.28+q()*.03;post(px,y0,pz,H,.013,.006,BARK,5);
              {const [sx,sz]=DW(0,.017);post(px+sx,y0,pz+sz,H+.05,.0035,.0035,'#cdbf96',4)}
              const CL=[];[[.09,.055,.058],[.155,.045,.048],[.215,.034,.038]].forEach(([h,l,r],t)=>{for(let e=0;e<2;e++){const th=e*Math.PI+(q()-.5)*.8,[dx,dz]=DW(Math.cos(th)*l,Math.sin(th)*l*.6);
                rod(px,y0+h,pz,px+dx,y0+h+.012,pz+dz,.0055,.003,BARK);if(W)rod(px+dx*.6,y0+h+.007,pz+dz*.6,px+dx*.65,y0+h+.035,pz+dz*.65,.003,.002,BARK)}
                if(!W){const [gx,gz]=DW(1.12,.85),g=ico(r,0).rotateY(q()*6.28).scale(gx,.78,gz).translate(px,y0+h+.012,pz);put(g,spring?(t%2?'#f8e0e7':'#fbf3f0'):autumn?(t%2?'#6f9a3e':'#5f9440'):(t%2?'#5aa64c':'#4f9a45'));CL.push([px,y0+h+.012,pz,r*.88,.78])}});
              if(W)return;clump(px,y0+H,pz,.026,.9,spring?'#9ccc65':autumn?'#6f9a3e':'#5aa64c');
              if(spring){fruitOn(CL,4,['#ec8fae'],.011,-.2,.7);fruitOn(CL,2,['#8cc45a'],.014,-.6,0)}
              if(summer){fruitOn(CL,5,[GRN],.014,-.6,.3);if(k%3===0)bagOn(CL,4,.01)}
              if(autumn)fruitOn(CL,8,RED,.016,-.6,.4)};
            rows.forEach((v,ri)=>{const ua=nA(-1)?0:.015,ub=nA(1)?1:.985;
              [.5,...(nA(-1)?[]:[.015]),...(nA(1)?[]:[.985])].forEach(u=>{const [x,z]=P(u,v);post(x,GY,z,.37,.0075,.0075,'#9fa4a4',5)});
              [.12,.22,.32].forEach(h=>{const [x,z]=P((ua+ub)/2,v);box(ub-ua,.003,.003,x,GY+h,z,'#b9bdbd',{},RYA,false)});
              for(let k=0;k<8;k++){const [x,z]=P(.07+k*.86/7+(k>0&&k<7?(q()-.5)*.012:0),v);spindle(x,GY,z,k+ri)}});
            tuftA(.36,.64,4);
            if(autumn){/* plastic crates down the alley, and a small crawler carrier (運搬車) in some cells */
              [[.22,1],[.62,2]].forEach(([u,n],k)=>{const [x,z]=P(u,.5);crate(x,GY,z,RYA+(q()-.5)*.2,RED[k],n)});
              if((ord+crs)%2===0){const [x,z]=P(.84,.5),[tx,tz]=DW(0,.03);[-1,1].forEach(e=>{GB(GY);box(.13,.022,.018,x+tx*e,GY,z+tz*e,'#3b3d3a',{},RYA);GB(null)});box(.12,.018,.08,x,GY+.022,z,'#c8402c',{},RYA);
                const [cx2,cz2]=DW(-.03,0);box(.085,.042,.06,x+cx2,GY+.04,z+cz2,'#f0c23a',{},RYA);ball(x+cx2,GY+.08,z+cz2,.016,RED[0])}}
            if(W&&ord%2===0){const [x,z]=P(.3,.5);twigs(x,z,GY);const [x2,z2]=P(.7,.47);person(x2,GY,z2,ryV,'#5b6b4a',{hat:'towel'})}};

          /* ---------- 3 丸葉の大木: one big old round tree per cell, limbs held up by props ---------- */
          const bigTree=()=>{const [px,pz]=P(.5+(q()-.5)*.04,.5+(q()-.5)*.04),y0=ty,TH=.13,a0=q()*6.28,nL=5,PROP='#a88a5e';
            post(px,y0,pz,TH,.055,.042,BARK,7);
            const CL=[],ends=[];
            for(let k=0;k<nL;k++){const a=a0+k*6.283/nL+(q()-.5)*.3,m1=[px+Math.cos(a)*.16,y0+TH+.065,pz+Math.sin(a)*.16],a2=a+(q()-.5)*.3,e=[px+Math.cos(a2)*.3,y0+TH+.12,pz+Math.sin(a2)*.3];
              rod(px,y0+TH-.025,pz,m1[0],m1[1],m1[2],.032,.022,BARK);rod(m1[0],m1[1]-.004,m1[2],e[0],e[1],e[2],.022,.012,BARK);
              const sa=a-.7,sh=[m1[0]+Math.cos(sa)*.09,m1[1]+.08,m1[2]+Math.sin(sa)*.09];rod(m1[0],m1[1],m1[2],sh[0],sh[1],sh[2],.013,.007,BARK);ends.push({a,m1,e});
              if(W){[[e,.05],[m1,.06],[sh,.04]].forEach(([p,h])=>{for(let s=0;s<2;s++){const b=q()*6.28;rod(p[0],p[1]-.004,p[2],p[0]+Math.cos(b)*.015,p[1]+h,p[2]+Math.sin(b)*.015,.005,.003,BARK)}})}
              /* a prop (支柱): a wooden pole from the ground up under the heavy limb, with a short fork at the top */
              {const t=.62,pp=[m1[0]+(e[0]-m1[0])*t,m1[1]+(e[1]-m1[1])*t,m1[2]+(e[2]-m1[2])*t],gx=pp[0]+Math.cos(a)*.03,gz=pp[2]+Math.sin(a)*.03,top=pp[1]-.02;
                GB(y0);rod(gx,y0,gz,pp[0],top,pp[2],.007,.006,PROP);GB(null);
                const [fx,fz]=[-Math.sin(a)*.014,Math.cos(a)*.014];[-1,1].forEach(s=>rod(pp[0],top-.003,pp[2],pp[0]+fx*s,top+.016,pp[2]+fz*s,.0045,.004,PROP))}
              if(!W){const G1=autumn?'#5c8f3e':'#47913f',G2=autumn?'#6c973c':'#52a046',BL=['#fbf3f0','#f6dde5'];
                clump(e[0],e[1]+.04,e[2],.15,.55,spring?BL[k%2]:G1,1);CL.push([e[0],e[1]+.04,e[2],.15,.55]);
                clump(sh[0],sh[1]+.035,sh[2],.14,.62,spring?BL[(k+1)%2]:G2,1);CL.push([sh[0],sh[1]+.035,sh[2],.14,.62]);
                if(spring)clump(e[0],e[1]+.005,e[2],.08,.5,'#8cc45a')}}
            if(!W){clump(px,y0+TH+.25,pz,.21,.5,spring?'#fbf3f0':autumn?'#6c973c':'#52a046',1);CL.push([px,y0+TH+.25,pz,.21,.5])}
            if(spring)fruitOn(CL,14,['#ec8fae'],.014,-.1,.9);
            if(summer){fruitOn(CL,8,[GRN],.017,-.7,.3);bagOn(CL,24,.012)}
            if(autumn)fruitOn(CL,34,RED,.022,-.8,.5);
            /* tall ladder at the crown's edge in autumn (picking) and winter (pruning); wooden boxes in autumn */
            const la=a0+.63,lx=px+Math.cos(la)*.33,lz=pz+Math.sin(la)*.33,lr=Math.atan2(Math.cos(la),Math.sin(la));
            if(autumn||W){ladder(lx,y0+.005,lz,lr,.4);if(W&&(c.i+c.j)%2===0)onLadder(lx,y0,lz,lr,.4,'#6a5a48')}
            if(autumn){const [bx,bz]=P(.1,.88);woodbox(bx,y0,bz,RYA,RED,(c.i+c.j)%2?2:1);const [b2x,b2z]=P(.21,.9);woodbox(b2x,y0,b2z,RYA+.1,RED,1)}
            if(W){const [tx,tz]=P(.86,.12);twigs(tx,tz,y0)}
            if(!W&&!autumn){for(let k=0;k<5;k++){const a=q()*6.28,r=.36+q()*.08;GB(y0);cone(.02,.045,4,px+Math.cos(a)*r,y0,pz+Math.sin(a)*r,'#6aa04a');GB(null)}}};

          /* ---------- 4 袋かけ: open-centre rows; bee boxes in spring, paper bags in summer, unbagged fruit on the sheet in autumn ---------- */
          const bagged=()=>{const rows=[.25,.75];bands(rows,autumn);
            rows.forEach((v,ri)=>[.2,.5,.8].forEach((u,k)=>{const [x,z]=P(u+(q()-.5)*.02,v+(q()-.5)*.02),{CL}=oc(x,z,GY,.82);
              if(summer){bagOn(CL,14,.012);fruitOn(CL,2,[GRN],.014,-.5,.2)}
              if(autumn){const late=(k+ri+ord)%5===0;if(late){bagOn(CL,8,.011);fruitOn(CL,3,RED,.019)}else fruitOn(CL,10,['#e23b3b','#ef6a62','#d9302e'],.019,-.6,.5)}}));
            /* マメコバチ (mason bee) nest box on a stake, in the alley, for pollination */
            if(spring){const [x,z]=P(.5,.5);post(x,GY,z,.11,.005,.005,'#8a6a45',4);box(.05,.04,.036,x,GY+.11,z,'#c9a46c',{},ryV);box(.064,.008,.05,x,GY+.15,z,'#7d6a55',{},ryV);
              const [fx,fz]=DW(0,-.0185);box(.038,.026,.004,x+fx,GY+.116,z+fz,'#5a4632',{},ryV)}
            if(autumn){const [x,z]=P(.3,.5);crate(x,GY,z,RYA,RED[0],2);const [x2,z2]=P(.42,.5);crate(x2,GY,z2,RYA+.15,null,1)}
            if(W&&(ord+crs)%2===0){const [x,z]=P(.5,.5);twigs(x,z,GY)}
            tuftA(.36,.64,3)};

          /* ---------- 7..9 開心形のふじ: an open-centre apple tree modelled on real trees in 青森・長野 tourist orchards ----------
             a short thick trunk (about 70 cm) that splits low into 3-4 scaffold limbs (主枝) rising at about 40° and then running outward, side branches (側枝) off each,
             no leaves over the open centre; the leaves sit in several irregular masses at the ends of the limbs, darker underneath; the fruit hangs on the outside and the underside of those masses and under the outer limbs.
             md 'a': the tree only (seasons as in 5)   'b': + the real season states (blossom clusters, small green fruit, 支柱 + 反射シート, pruned spurs under snow)   'c': 'b' made lighter, leaf masses and fruit drawn as InstancedMesh */
          const hs=(a,b,c2,d)=>{const n=Math.sin(a*12.9898+b*78.233+c2*37.719+d*4.581)*43758.5453;return n-Math.floor(n)};
          /* leaf-mass templates: an icosahedron whose corners are pushed in or out by a hash of the corner itself (so faces that share it stay closed), flattened underneath;
             each face carries a shade: darker low and underneath, lighter on top, with a little dappling */
          const LT=window.__orcLT||(window.__orcLT=[0,1,2].map(sd=>{const g=new THREE.IcosahedronGeometry(1,1),p=g.attributes.position;
            for(let k=0;k<p.count;k++){let x=p.getX(k),y=p.getY(k),z=p.getZ(k);const f=.8+.38*hs(Math.round(x*500),Math.round(y*500),Math.round(z*500),sd+1);p.setXYZ(k,x*f,y*f*(y<0?.6:.95),z*f)}
            g.deleteAttribute('uv');g.deleteAttribute('normal');g.computeVertexNormals();
            const n=g.attributes.normal,sh=new Float32Array(p.count);let y0=1e9,y1=-1e9;for(let k=0;k<p.count;k++){y0=Math.min(y0,p.getY(k));y1=Math.max(y1,p.getY(k))}
            for(let f=0;f<p.count;f+=3){const cy=(p.getY(f)+p.getY(f+1)+p.getY(f+2))/3,ny=n.getY(f),v=(.56+.44*(cy-y0)/(y1-y0))*(.86+.18*ny)*(.86+.24*hs(f,sd,3,7))*(ny<-.35?.8:1);sh[f]=sh[f+1]=sh[f+2]=v}
            const cn=[];for(let k=0;k<p.count;k++){const v=[p.getX(k),p.getY(k),p.getZ(k)];if(!cn.some(w=>Math.abs(w[0]-v[0])+Math.abs(w[1]-v[1])+Math.abs(w[2]-v[2])<1e-4))cn.push(v)}
            return {g,sh,cn}}));
          const shade=(g,sh,col)=>{const C=new THREE.Color(col),a=new Float32Array(sh.length*3);for(let k=0;k<sh.length;k++){a[k*3]=C.r*sh[k];a[k*3+1]=C.g*sh[k];a[k*3+2]=C.b*sh[k]}g.setAttribute('color',new THREE.BufferAttribute(a,3));return g};
          /* round small things (fruit, blossom, buds, dandelions): a low icosahedron, shaded by facing, all in the one vertex-coloured foliage material = no extra draw call */
          const RT=window.__orcRT||(window.__orcRT=(()=>{const g=new THREE.IcosahedronGeometry(1,0);g.deleteAttribute('uv');const n=g.attributes.normal,sh=new Float32Array(n.count);for(let k=0;k<n.count;k+=3){const v=.8+.26*n.getY(k);sh[k]=sh[k+1]=sh[k+2]=v}return {g,sh}})()),
            RO=window.__orcRO||(window.__orcRO=(()=>{const g=new THREE.OctahedronGeometry(1,0);g.deleteAttribute('uv');const n=g.attributes.normal,sh=new Float32Array(n.count);for(let k=0;k<n.count;k+=3){const v=.86+.18*n.getY(k);sh[k]=sh[k+1]=sh[k+2]=v}return {g,sh}})());
          /* 'c': one InstancedMesh for every leaf mass of the orchard and one for every fruit / flower, shared by all the orchard cells of this build */
          const IMH=(()=>{let H=window.__orcIM;if(!H||H.w!==world){H={w:world,m:{}};window.__orcIM=H}return H})();
          const imAdd=(key,tg,M4,col)=>{let e=IMH.m[key];if(!e){const g=tg.col?tg.g.clone():shade(tg.g.clone(),tg.sh,'#ffffff');if(tg.col)g.setAttribute('color',new THREE.BufferAttribute(tg.col,3));const im=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.85,metalness:0}),3000);
              im.count=0;im.castShadow=true;im.receiveShadow=true;im.frustumCulled=false;im.userData.orcInst=1;world.add(im);e=IMH.m[key]={im,g}}
            const im=e.im;im.setMatrixAt(im.count,M4);im.setColorAt(im.count,new THREE.Color(col));im.count++;im.instanceMatrix.needsUpdate=true;im.instanceColor.needsUpdate=true;
            if(window.__orcOn)window.__orcRec.push({g:e.g.clone().applyMatrix4(M4),c:'inst-'+key,base:window.__orcBase,cell:window.__orcCell})};
          const M4=(x,y,z,ry,sx,sy,sz)=>new THREE.Matrix4().compose(new THREE.Vector3(x,y,z),new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),ry),new THREE.Vector3(sx,sy,sz));
          /* a leaf mass: r = radius, sy = height / width */
          /* full bloom (5月上旬): the flower clusters open on the outside of the young leaf masses — drawn as white / pale pink faces of the mass itself, so they cost no triangles */
          const speck=(t,col,qq)=>{const n=t.g.attributes.normal,a=new Float32Array(t.sh.length*3),C=new THREE.Color(col),B=[new THREE.Color('#fbf1f3'),new THREE.Color('#f4d6e0'),new THREE.Color('#eebccc')];
            for(let f=0;f<t.sh.length;f+=3){const ny=n.getY(f),fl=ny>-.3&&qq()<.4,r=qq(),c2=fl?B[r<.5?0:r<.85?1:2]:C,v=fl?.88+.1*ny:t.sh[f];for(let k=0;k<3;k++){a[(f+k)*3]=c2.r*v;a[(f+k)*3+1]=c2.g*v;a[(f+k)*3+2]=c2.b*v}}return a};
          const LTSf=()=>window.__orcLTS||(window.__orcLTS={g:LT[0].g,sh:LT[0].sh,cn:LT[0].cn,col:speck(LT[0],'#93c058',rng(77))});
          const lump=(x,y,z,r,sy,col,lite,bloom)=>{const LTS=bloom&&lite?LTSf():null,t=LTS||LT[(q()*3)|0],ry=q()*6.28;
            if(lite)imAdd(bloom?'leafS':'leaf',bloom?LTS:LT[0],M4(x,y,z,ry,r,r*sy,r),bloom?(q()<.5?'#ffffff':'#eef3e6'):col);
            else{const g=t.g.clone().scale(r,r*sy,r).rotateY(ry).translate(x,y,z);if(bloom)g.setAttribute('color',new THREE.BufferAttribute(speck(t,col,q),3));else shade(g,t.sh,col);put(g,'#ffffff',LEAFF)}
            return {x,y,z,r,sy,ry,t:lite?LT[0]:t,used:new Set()}};
          /* a point on a leaf mass: one of its outer corners (which always stand proud of the faces around them) between two elevations, drawn in by `inset` */
          const lumpPt=(L,el0,el1,inset)=>{let ids=[];L.t.cn.forEach((v,i)=>{const e=Math.atan2(v[1],Math.hypot(v[0],v[2]));if(e>=el0&&e<=el1&&!L.used.has(i))ids.push(i)});if(!ids.length)return null;
            const i=ids[(q()*ids.length)|0];L.used.add(i);const v=L.t.cn[i],cs=Math.cos(L.ry),sn=Math.sin(L.ry),X=v[0]*L.r,Y=v[1]*L.r*L.sy,Z=v[2]*L.r,wx=X*cs+Z*sn,wz=-X*sn+Z*cs,d=Math.hypot(wx,Y,wz)||1;
            return [L.x+wx-wx/d*inset,L.y+Y-Y/d*inset,L.z+wz-wz/d*inset]};
          const rnd=(p,r,col,lite,sy=.92,tg=RT)=>{if(!p)return;if(lite)imAdd(tg===RT?'fruit':'flower',tg,M4(p[0],p[1],p[2],q()*6.28,r,r*sy,r),col);else put(shade(tg.g.clone().scale(r,r*sy,r).rotateY(q()*6.28).translate(p[0],p[1],p[2]),tg.sh,col),'#ffffff',LEAFF)};
          const lerp3=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
          const PROP='#b8a27a',LEAFC={spr:['#8cbc55','#9dc862','#84b44f'],sum:['#3b7834','#447f37','#356f30'],aut:['#4d7a37','#5a833a','#466f36']},
            FUJI=['#c62a2c','#d63d34','#b32329'],KIIRO=['#dcc947','#e6d35a','#cfbd3c'],BLOOM=['#fbf6f3','#f7e6ea'],BUD='#e7839f';
          const kaishin=(px,pz,y0,md,FC,k)=>{const s=.92,lite=md==='c',real=md!=='a',nS=q()<.45?3:4,a0=q()*6.28;
            /* trunk: short and thick, leaning a little, split at about 70 cm */
            const T=[px+(q()-.5)*.01,y0+(.066+q()*.01)*s,pz+(q()-.5)*.01];const kn=(p,r)=>put(new THREE.OctahedronGeometry(r,0).translate(p[0],p[1],p[2]),BARK);
            const seg=(a,b,r0,r1)=>{if(W){rod(a[0],a[1],a[2],b[0],b[1],b[2],r0,r1,BARK);return}const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),L=d.length(),g=new THREE.CylinderGeometry(r1,r0,L*1.04,5,1,true).translate(0,L/2,0);
              g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));put(g.translate(a[0],a[1],a[2]),BARK)};
            GB(y0);seg([px,y0,pz],T,.027,.022);GB(null);kn([T[0],T[1]+.002,T[2]],.024);
            const SC=[];for(let i=0;i<nS;i++){const a=a0+i*6.283/nS+(q()-.5)*.45,ca=Math.cos(a),sa=Math.sin(a),
                M1=[T[0]+ca*.06*s,T[1]+(.046+q()*.014)*s,T[2]+sa*.06*s],a2=a+(q()-.5)*.25,E=[T[0]+Math.cos(a2)*.14*s,M1[1]+(.035+q()*.02)*s,T[2]+Math.sin(a2)*.14*s];
              /* the scaffold: up at about 40°, then out, with a knot at the bend */
              seg([T[0],T[1]-.01,T[2]],M1,.017,.013);kn(M1,.0145);seg(M1,E,.013,.0075);
              const F=[];[[-1,.08],[1,.5]].forEach(([e,t],j)=>{if(lite&&j===0)return;const b=lerp3(M1,E,t),sa2=a+e*(.78+q()*.3),L=(.068+q()*.014)*s,f=[b[0]+Math.cos(sa2)*L,b[1]+(.034+q()*.024)*s,b[2]+Math.sin(sa2)*L];seg(b,f,.0075,.0042);F.push(f)});
              /* an upright shoot on every other scaffold carries the top of the crown */
              let up=null;if(i%2===0&&!lite){const b=lerp3(M1,E,.32);up=[b[0]+ca*.016,b[1]+.072*s,b[2]+sa*.016];seg(b,up,.007,.0042)}
              SC.push({a,ca,sa,M1,E,F,up})}
            if(W){if(real)/* pruned for winter (冬の剪定): only short fruiting spurs stand on the limbs; snow settles on their tops by itself */
              SC.forEach(({M1,E,F})=>{[.35,.72].forEach(t=>{const b=lerp3(M1,E,t),l=(.02+q()*.012)*s,dx=(q()-.5)*.008,dz=(q()-.5)*.008;seg([b[0],b[1]+.004,b[2]],[b[0]+dx,b[1]+l,b[2]+dz],.0036,.0022)});
                if(!lite)F.forEach(f=>{const l=.018*s;seg([f[0],f[1]-.003,f[2]],[f[0]+(q()-.5)*.006,f[1]+l,f[2]+(q()-.5)*.006],.003,.0018)})});
              return}
            /* the leaf masses: one at each limb end, one on each side branch, one on each upright shoot; none over the open centre */
            const sp=spring&&real,CL=[],LC=spring?LEAFC.spr:autumn?LEAFC.aut:LEAFC.sum,sc=sp?.8:1;
            SC.forEach(({M1,E,F,up},i)=>{const add=(p,r,sy)=>{const R=r*sc,col=spring&&!real?BLOOM[CL.length%2]:LC[(CL.length+i+k)%LC.length];CL.push(lump(p[0],p[1]+R*.3,p[2],R,sy,col,lite,sp))};
              add(E,lite?.079:.072,.66);F.forEach(f=>add(f,lite?.07:.06,.7));if(up)add(up,.056,.74);
              /* and one over the middle of the scaffold, so the masses join into a ring round the open centre */if(!lite){const m=lerp3(M1,E,.55);add([m[0],m[1]+.03,m[2]],.052,.7)}});
            const AR=.0105,fruitN=lite?12:26,limbN=lite?2:5;
            if(spring){if(real)/* the king flower of a cluster still in deep pink bud */CL.forEach((L,i)=>{for(let f=0;f<(lite?1:2);f++)rnd(lumpPt(L,0,1.4,.003),.0068,BUD,lite,.92,RO)});
              else CL.forEach(L=>{for(let f=0;f<2;f++)rnd(lumpPt(L,-.2,.9,.005),.012,BUD,lite,.92,RO)})}
            if(summer){/* small green fruit after the June drop, hanging under the leaves */for(let f=0;f<(lite?6:11);f++)rnd(lumpPt(CL[f%CL.length],-1,.1,.005),.0095,'#9dbd47',lite)}
            if(autumn){for(let f=0;f<fruitN;f++)rnd(lumpPt(CL[f%CL.length],-1,f%3?.3:.9,AR*.55),AR,FC[f%FC.length],lite);
              /* and some hanging right under the outer limbs */for(let f=0;f<limbN;f++){const sc2=SC[f%SC.length],t=.6+q()*.28,p=lerp3(sc2.M1,sc2.E,t),rr=.013+(.0075-.013)*t;rnd([p[0],p[1]-rr-AR*.75,p[2]],AR,FC[(f+1)%FC.length],lite)}}
            /* 支柱: a pole from the ground up under a laden limb, forked at the top (summer: one, autumn: two) */
            if(real&&(summer||autumn))SC.slice(0,autumn?2:1).forEach(({M1,E,ca,sa})=>{const t=.4,p=lerp3(M1,E,t),rr=.013+(.0075-.013)*t,top=p[1]-rr,gx=p[0]+ca*.018,gz=p[2]+sa*.018;
              GB(y0);rod(gx,y0,gz,p[0],top,p[2],.0048,.0042,PROP);GB(null);[-1,1].forEach(e=>rod(p[0],top-.002,p[2],p[0]-sa*.011*e,top+.012,p[2]+ca*.011*e,.0032,.0028,PROP))});
            return CL};

          /* ---------- 5 観光りんご園: rows, with a farm stand, sign and banners at the end of the plot, and visitors ---------- */
          const tourist=md=>{const rows=[.25,.75],nw=!!md;
            const first=G0.reduce((b,m)=>{const oa=AX?m.j-j0:m.i-i0,ob=AX?m.i-i0:m.j-j0,k=oa*100+ob;return k<b[0]?[k,m]:b},[1e9,null])[1]===c;
            /* 7..9: in autumn the silver reflective sheet (反射シート) lies either side of each row, not under the stand */bands(rows,nw&&md!=='a'&&autumn,first?1:-1);
            const yellow=(ord+crs)%2===1,FC=nw?(yellow?KIIRO:FUJI):yellow?YEL:RED,CLs=[];
            rows.forEach((v,ri)=>{if(first&&ri===1)return;[.25,.75].forEach((u,k)=>{if(nw){const [x,z]=P(u+(q()-.5)*.014,v+(q()-.5)*.014);kaishin(x,z,GY,md,FC,k+ri+ord);CLs.push([x,z]);return}
              const [x,z]=P(u+(q()-.5)*.02,v+(q()-.5)*.02),{CL}=oc(x,z,GY,1);CLs.push([x,z]);
              if(summer){fruitOn(CL,6,[GRN],.015,-.5,.3);bagOn(CL,3,.011)}if(autumn)fruitOn(CL,13,FC,.02,-.6,.5)})});
            if(first){/* the stand (直売所): a timber shed with a tin roof, a counter of apples, a sign and banners */
              const [hx,hz]=P(.38,.8),[ox,oz]=DW(0,-.13),ry=ryV;
              GB(GY);box(.34,.15,.2,hx,GY,hz,'#a9784a',{},RYA);GB(null);
              put(new THREE.BoxGeometry(.4,.014,.3).rotateX(-.16).rotateY(RYA).translate(hx+ox*.15,GY+.165,hz+oz*.15),'#8a4b3a');
              const [cx,cz]=[hx+ox*.125/.13,hz+oz*.125/.13];GB(GY);box(.3,.05,.05,cx,GY,cz,W?'#9a9387':'#c99a62',{},RYA);GB(null);
              if(W){const [sx,sz]=DW(0,-.1005);box(.3,.095,.002,hx+sx,GY+.052,hz+sz,'#a7a59c',{},RYA)}
              else for(let k=0;k<3;k++){const [dx,dz]=DW(-.09+k*.09,0),fc=autumn?(k===1?YEL:RED):summer?[GRN]:null;box(.07,.024,.04,cx+dx,GY+.05,cz+dz,'#f0c23a',{},RYA);if(fc){ball(cx+dx-.012,GY+.08,cz+dz,.014,fc[0]);ball(cx+dx+.012,GY+.08,cz+dz,.014,fc[1%fc.length])}}
              /* the sign on two posts, with lettering that changes with the season */
              const [gx,gz]=P(.78,.62);[-1,1].forEach(e=>{const [dx,dz]=DW(e*.07,0);post(gx+dx,GY,gz+dz,.2,.006,.006,'#7a5a3a',5)});box(.17,.07,.012,gx,GY+.13,gz,'#f4ead8',{},RYA);
              {const cv=document.createElement('canvas');cv.width=256;cv.height=106;const g=cv.getContext('2d');g.fillStyle='#f4ead8';g.fillRect(0,0,256,106);g.fillStyle=W?'#5f554a':'#b8322a';g.font='bold 46px "Noto Sans JP","Hiragino Sans",sans-serif';g.textAlign='center';g.textBaseline='middle';
                g.fillText(spring?'花の季節':summer?'りんご園':autumn?'りんご狩り':'冬期休業',128,56);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;
                const m=new THREE.Mesh(new THREE.PlaneGeometry(.16,.064),new THREE.MeshBasicMaterial({map:tx,toneMapped:false}));const [fx,fz]=DW(0,-.0075);m.position.set(gx+fx,GY+.165,gz+fz);m.rotation.y=ry+Math.PI;m.userData.nosnow=1;world.add(m)}
              /* banners (のぼり) */
              if(!W)[.08,.16].forEach((u,k)=>{const [bx,bz]=P(u,.6);post(bx,GY,bz,.26,.004,.004,'#e9e4da',4);const [fx,fz]=DW(.022,0);box(.04,.12,.003,bx+fx,GY+.13,bz+fz,k?'#d9412b':'#e8a33a',{},RYA)})}
            /* visitors: picking with baskets in autumn, looking at the blossom in spring */
            const VC=['#d9534f','#e8a33a','#5b8c5a','#c47a5a','#8a6d4e','#e07a5f'],nV=autumn?3:spring?(nw?2:1):summer?1:0;
            /* 7..9: the visitors stand in the alley at the edge of the crowns (the crowns come down to head height), reaching up into the outer fruit */
            if(nw){for(let k=0;k<nV;k++){const side=first?0:(k+ord)%2,uu=[.22,.78,.52][(k+crs)%3],[vx,vz]=P(uu,side?.502:.498),[tx,tz]=P(uu+(k%2?-.03:.03),side?.75:.25),ry=Math.atan2(tx-vx,tz-vz);
                person(vx,GY,vz,ry,VC[(k+ord*2+crs)%VC.length],{reach:autumn&&k!==1,bk:autumn?FC[0]:false,hat:k%2?'cap':'straw',hc:'#f0c23a'})}
              if(autumn&&!first){const [x,z]=P(.37,.52);basket(x,GY,z,FC[0])}
              if(spring&&md!=='a')/* dandelions (タンポポ) in the grass alley */for(let k=0;k<7;k++){const [x,z]=P(.06+q()*.88,.37+q()*.26);GB(GY);rnd([x,GY+.0045,z],.0068,'#f0c63a',md==='c',.66,RO);GB(null)}
              tuftA(.36,.64,3);return}
            for(let k=0;k<nV&&CLs.length;k++){const [tx,tz]=CLs[(k*2+ord)%CLs.length],[dx,dz]=DW((q()-.5)*.1,k%2?.17:-.17),vx=tx+dx,vz=tz+dz,ry=Math.atan2(tx-vx,tz-vz);
              person(vx,GY,vz,ry,VC[(k+ord*2+crs)%VC.length],{reach:autumn&&k!==1,bk:autumn?(yellow?YEL[0]:RED[0]):false,hat:k%2?'cap':'straw',hc:'#f0c23a'})}
            if(autumn&&!first){const [x,z]=P(.5,.5);basket(x,GY,z,FC[0])}
            tuftA(.36,.64,3)};

          /* ---------- 6 枝吊り: a centre pole in each tree with ropes to the limbs; pruning on ladders in the snow ---------- */
          const ropes=()=>{const rows=[.25,.75];bands(rows,autumn);
            rows.forEach((v,ri)=>[.25,.75].forEach((u,k)=>{const [x,z]=P(u+(q()-.5)*.02,v+(q()-.5)*.02),{CL,ends,TH}=oc(x,z,GY,1.05,5);
              /* the pole (枝吊り柱) stands beside the trunk and rises through the open centre */
              const [ax,az]=DW(.03,.02),PH=.47;post(x+ax,GY,z+az,PH,.0075,.0055,'#b49a6a',5);
              ends.forEach(([ex,ey,ez])=>{rod(x+ax,GY+PH-.012,z+az,ex,ey+.004,ez,.0022,.0022,'#e6dcc2')});
              if(summer){fruitOn(CL,6,[GRN],.016,-.6,.3);if((k+ri)%2)bagOn(CL,5,.011)}
              if(autumn)fruitOn(CL,14,RED,.02,-.6,.5);
              if(W&&(k+ri+ord)%2===0){/* a three-legged ladder in the alley side of the tree, a pruner on it */const sv=ri?-1:1,[lx2,lz2]=DW((q()-.5)*.04,.15*sv),lr=Math.atan2(...DW(0,sv));ladder(x+lx2,GY,z+lz2,lr,.3);onLadder(x+lx2,GY,z+lz2,lr,.3,k?'#4f5d48':'#7a4a3a')}}));
            if(W){const [x,z]=P(.5,.5);twigs(x,z,GY);if((ord+crs)%2){const [x2,z2]=P(.12,.5);twigs(x2,z2,GY)}}
            if(autumn){const [x,z]=P(.5,.5);crate(x,GY,z,RYA,RED[0],2);if(ord%2===0){const [px2,pz2]=P(.62,.47);person(px2,GY,pz2,ryV,'#7a4a3a',{bk:RED[1],hat:'towel'})}}
            tuftA(.36,.64,3)};

          if(OV===2)dwarf();else if(OV===3)bigTree();else if(OV===4)bagged();else if(OV===5)tourist();else if(OV===7)tourist('a');else if(OV===8)tourist('b');else if(OV===9)tourist('c');else if(OV===6)ropes();
          if(OV===1){const peach=false;
            /* grass alleys between the rows (mown a shade lighter); under the apple rows in autumn the silver reflective sheet */
            if(!W){GB(ty);box(.9,.003,.14,x0,ty,z0,mix(cc,'#fff6d8',.12),{},0,false);GB(null)}
            if(!peach&&S==='秋')[-.23,.23].forEach(dv=>{GB(ty);box(.9,.003,.2,x0,ty,z0+dv,'#dfe3e4',{},0,false);GB(null)});
            [[.27,.27],[.73,.27],[.27,.73],[.73,.73]].forEach(([u,v],k)=>openTree(x0-.5+u+(q()-.5)*.02,z0-.5+v+(q()-.5)*.02,ty,peach?'peach':'apple',k));
            if(!peach&&S==='秋'){crate(x0-.07,ty,z0+.01,.15,'#d62f2a',2);crate(x0+.05,ty,z0-.01,-.1,'#e8503a',1);if((c.i*3+c.j)%2===0)ladder(x0+.32,ty,z0-.02,Math.PI/2)}
            if(peach&&S==='夏'){basket(x0-.05,ty,z0,'#f59a8c');if((c.i+c.j)%2)basket(x0+.08,ty,z0+.02,'#f59a8c')}
            if(peach&&S==='秋'){basket(x0,ty,z0,'#f4b23e')}
            tuft(ty,4)}
        }

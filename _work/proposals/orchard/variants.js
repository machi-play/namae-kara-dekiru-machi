        /* [orchard test] variants 1..5 of the 果樹園 cell. Everything stays inside this cell (x0±.5, z0±.5) and stands on its ground (ty, or the terrace top in 3).
           1 りんご園  low, wide open-centre trees in rows, grass alleys; autumn: red apples, silver reflective sheet, harvest crates, a three-legged ladder, props
           2 梨棚      a flat overhead trellis on posts, the tree trained along it; summer: paper bags; autumn: russet pears, crates
           3 みかん    stone-walled terraces stepping up the slope, round evergreen trees with orange fruit (autumn and winter)
           4 桃園      open-centre trees, vivid pink blossom before the leaves; summer: bagged and ripe peaches, baskets; autumn: late golden peaches
           5 ぶどう棚  the same overhead trellis with a vine; summer: white paper bags on the bunches; autumn: purple and green bunches */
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

          /* ---------- 2 梨棚 / 5 ぶどう棚: a flat overhead trellis (棚) on posts, running on into a neighbouring trellis cell ---------- */
          const trellis=(kind)=>{const H=.21,grape=kind==='grape',lo=[isO(-1,0)?0:.05,isO(0,-1)?0:.05],hi=[isO(1,0)?1:.95,isO(0,1)?1:.95],U=u=>x0-.5+u,V=v=>z0-.5+v,PC='#a09a90';
            /* posts: a 3×3 grid of steel pipes, clear of the trunks */
            [.08,.5,.92].forEach(u=>[.08,.5,.92].forEach(v=>{if(u===.5&&v===.5&&!grape)return;if(grape&&u===.5&&v===.5)return;post(U(u),ty,V(v),H+.004,.009,.009,PC,5)}));
            /* the wire grid at canopy height, and a stiffer frame along any open edge */
            for(let k=0;k<=6;k++){const v=lo[1]+(hi[1]-lo[1])*k/6,u=lo[0]+(hi[0]-lo[0])*k/6;
              box(hi[0]-lo[0]-.006,.004,.004,U((lo[0]+hi[0])/2),ty+H+.002,V(Math.min(hi[1]-.009,Math.max(lo[1]+.009,v))),'#9a958c',{},0,false);
              box(.004,.005,hi[1]-lo[1]-.006,U(Math.min(hi[0]-.009,Math.max(lo[0]+.009,u))),ty+H+.0015,V((lo[1]+hi[1])/2),'#9a958c',{},0,false)}
            [[-1,0],[1,0],[0,-1],[0,1]].forEach(([a,b])=>{if(isO(a,b))return;const ax=a!==0,e=ax?(a<0?lo[0]:hi[0]):(b<0?lo[1]:hi[1]);
              if(ax)box(.012,.012,hi[1]-lo[1],U(e+(a<0?.006:-.006)),ty+H-.004,V((lo[1]+hi[1])/2),PC);else box(hi[0]-lo[0]-.024,.012,.012,U((lo[0]+hi[0])/2),ty+H-.0045,V(e+(b<0?.006:-.006)),PC)});
            /* the tree / vine: trunk to just under the wires, then limbs trained flat along them */
            const roots=grape?[[.5,.5]]:[[.3,.3],[.7,.7]],LB=[];
            roots.forEach(([u,v],ri)=>{const px=U(u),pz=V(v),hy=ty+H-.016;
              if(grape){/* a gnarled vine stem */GB(ty);rod(px,ty,pz,px+.012,ty+H*.5,pz-.01,.016,.012,BARK);GB(null);rod(px+.012,ty+H*.5,pz-.01,px,hy,pz,.012,.01,BARK)}else post(px,ty,pz,H-.014,.028,.022,BARK);
              const dirs=grape?[[1,0],[-1,0]]:[[1,0],[-1,0],[0,1],[0,-1]];
              dirs.forEach(([a,b])=>{const L=grape?.42:.25,ex=px+a*L,ez=pz+b*L,cl=(t,ax)=>Math.min(hi[ax]-.02,Math.max(lo[ax]+.02,t));const exc=U(cl(u+a*L,0)),ezc=V(cl(v+b*L,1));
                rod(px,hy,pz,exc,hy+.004,ezc,grape?.009:.013,grape?.006:.008,BARK);LB.push([px,pz,exc,ezc,hy+.004]);
                /* laterals off the limb, square to it */const n=grape?6:3;for(let s=1;s<=n;s++){const t=s/(n+1),lx=px+(exc-px)*t,lz=pz+(ezc-pz)*t,sg=s%2?1:-1,ll=grape?.17:.11,tx=Math.min(x0+.5-.03,Math.max(x0-.5+.03,lx+b*sg*ll)),tz=Math.min(z0+.5-.03,Math.max(z0-.5+.03,lz+a*sg*ll));
                  const txc=Math.min(U(hi[0])-.02,Math.max(U(lo[0])+.02,tx)),tzc=Math.min(V(hi[1])-.02,Math.max(V(lo[1])+.02,tz));rod(lx,hy+.003,lz,txc,hy+.006,tzc,.006,.004,BARK);LB.push([lx,lz,txc,tzc,hy+.006])}})});
            if(W)return;
            const spring=S==='春',G=grape?(spring?['#a8d46a','#b6dc78']:S==='秋'?['#7fa944','#9aae48']:['#5d9e45','#6aa84f']):(spring?['#fbfaf3','#a9d36a']:S==='秋'?['#79a043','#8aa84a']:['#4f9a45','#5aa64c']);
            /* leaves lie in a thin layer on top of the trellis, with gaps where the fruit underneath shows through */
            const CL=[];LB.forEach(([ax,az,bx,bz,y],i)=>{for(let s=0;s<2;s++){const t=s?1:.5;if(!grape&&S==='秋'&&(i+s)%4===3)continue;const cx=ax+(bx-ax)*t,cz=az+(bz-az)*t,r=(grape?.072:.07)*(spring&&grape?(s?.6:.45):1);
              const cxc=Math.min(x0+.5-r,Math.max(x0-.5+r,cx)),czc=Math.min(z0+.5-r,Math.max(z0-.5+r,cz));clump(cxc,y+.012,czc,r,.32,G[(i+s)%2]);CL.push([cxc,y+.012,czc,r])}});
            /* fruit hangs under the wires, mostly between the leaf clumps so it shows from above */
            const hang=(n,f)=>{for(let k=0;k<n;k++){const u=lo[0]+.07+q()*(hi[0]-lo[0]-.14),v=lo[1]+.07+q()*(hi[1]-lo[1]-.14);f(U(u),V(v),ty+H)}};
            if(!grape&&S==='夏')hang(18,(x,z,y)=>{box(.03,.042,.03,x,y-.044,z,'#efe4c4',{},q()*1.5);rod(x,y-.003,z,x,y+.004,z,.003,.003,'#efe4c4')});
            if(!grape&&S==='秋')hang(16,(x,z,y)=>{ball(x,y-.034,z,.034,q()<.5?'#c98a2e':'#d9a23a');rod(x,y-.004,z,x,y+.004,z,.004,.003,BARK)});
            if(grape&&S==='夏')hang(16,(x,z,y)=>{box(.034,.055,.018,x,y-.058,z,'#f2ecd8',{},q()*1.5);rod(x,y-.004,z,x,y+.004,z,.003,.003,'#f2ecd8')});
            if(grape&&S==='秋')hang(18,(x,z,y)=>{const col=q()<.7?(q()<.5?'#5b2a66':'#47264f'):'#b6cf5c';put(new THREE.ConeGeometry(.024,.065,6).rotateX(Math.PI).rotateY(q()*3).translate(x,y-.004-.0325,z),col);rod(x,y-.004,z,x,y+.004,z,.003,.003,'#6b5a3a')});
            if(S==='秋'){crate(U(.5),ty,V(.17),.2,grape?'#5b2a66':'#c98a2e',2);crate(U(.62),ty,V(.17),-.1,grape?'#b6cf5c':'#d9a23a',1)}};

          /* ---------- 3 みかん: stone-walled terraces stepping up the slope ---------- */
          const mikan=()=>{const P=L.all.filter(m=>m.o&&m.o.k==='orc'&&m.e===c.e);
            /* the slope rises towards the higher ground round the orchard (the orchard is laid on low ground); no steps where a flight of stairs or a front door meets it */
            const nearStair=m=>STAIRS.has(m)||LSTAIR.some(({c:u,a,b})=>u===m||(u.i+a===m.i&&u.j+b===m.j)),inP=m=>P.includes(m);
            const doorIn=P.some(m=>[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>{const n=C[m.i+a]?.[m.j+b];if(!n||n.o?.k!=='b')return false;const d=doorOf(n);return d&&n.i+d[0]===m.i&&n.j+d[1]===m.j}));
            let best=[1,0],bs=-1e9;[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{let s=0,n=0;P.forEach(m=>{const nb=C[m.i+a]?.[m.j+b];if(nb&&!inP(nb)){s+=(isW(nb)?-1:topY(nb)-topY(m));n++}});const v=n?s/n:-9;if(v>bs+1e-6){bs=v;best=[a,b]}});
            const [da,db]=best,idx=m=>m.i*da+m.j*db,i0=Math.min(...P.map(idx)),nR=2*(Math.max(...P.map(idx))-i0+1),flat=doorIn||P.some(nearStair),
              step=flat?0:Math.min(.055,.2/Math.max(1,nR-1),Math.max(.035,bs>.05?bs/(nR+1):.05)),lvl=k=>k*step,me=idx(c)-i0;
            const alongU=da!==0,sg=alongU?da:db,CC=cc,SW='#958d80',TOP=W?cc:mix(cc,'#3f6b35',.08);
            const lvAt=(m,half)=>lvl(2*(idx(m)-i0)+half);
            for(let half=0;half<2;half++){const h=lvl(2*me+half);/* the half towards higher ground is the upper one */
              const t0=sg>0?(half?.5:0):(half?0:.5),t1=t0+.5,inL=[isO(-1,0)?0:.004,isO(0,-1)?0:.004],inH=[isO(1,0)?1:.996,isO(0,1)?1:.996];
              const u0=alongU?Math.max(t0,inL[0]):inL[0],u1=alongU?Math.min(t1,inH[0]):inH[0],v0=alongU?inL[1]:Math.max(t0,inL[1]),v1=alongU?inH[1]:Math.min(t1,inH[1]);
              const cx=x0-.5+(u0+u1)/2,cz=z0-.5+(v0+v1)/2,wx=u1-u0,wz=v1-v0;
              if(h>0){GB('terr');box(wx,h-.012+.003,wz,cx,ty-.003,cz,SW);box(wx,.012,wz,cx,ty+h-.012,cz,TOP);GB(null)}
              /* one row of two trees on each terrace, a little back from its wall */
              [.28,.72].forEach((p,k)=>{const along=(t0+t1)/2+(sg>0?.02:-.02),u=alongU?along:p,v=alongU?p:along,px=x0-.5+u,pz=z0-.5+v,y0=ty+h;
                post(px,y0,pz,.075,.026,.02,BARK);
                const G=['#2f6e34','#357239','#2c6832'],cr=[[0,.165,0,.15,.82],[.06,.2,.04,.1,.85],[-.06,.19,-.05,.1,.85]];const CL=[];
                cr.forEach(([dx,dy,dz,r,sy],i)=>{clump(px+dx,y0+dy,pz+dz,r,sy,G[i],1);CL.push([px+dx,y0+dy,pz+dz,r,sy])});
                const n=S==='春'?10:S==='夏'?6:12,fc=S==='春'?'#fffdf4':S==='夏'?'#8db84a':S==='秋'?(q()<.6?'#f7901c':'#f5a623'):'#f57f17',fr=S==='春'?.016:S==='夏'?.022:.03;
                for(let f=0;f<n;f++){const [ccx,ccy,ccz,r,sy]=CL[f%3],a=q()*6.28,el=-.5+q()*1.1;ball(ccx+Math.cos(a)*Math.cos(el)*r,ccy+Math.sin(el)*r*sy,ccz+Math.sin(a)*Math.cos(el)*r,fr,fc)}});
              if((S==='秋'||S==='冬')&&half===((c.i+c.j)%2)){/* harvest crates at the foot of the row */const along=sg>0?t0+.06:t1-.06,u=alongU?along:.5,v=alongU?.5:along;crate(x0-.5+u,ty+h,z0-.5+v,alongU?Math.PI/2:0,'#f57f17',(c.i+c.j)%3?1:2)}}};

          if(OV===1||OV===4){const peach=OV===4;
            /* grass alleys between the rows (mown a shade lighter); under the apple rows in autumn the silver reflective sheet */
            if(!W){GB(ty);box(.9,.003,.14,x0,ty,z0,mix(cc,'#fff6d8',.12),{},0,false);GB(null)}
            if(!peach&&S==='秋')[-.23,.23].forEach(dv=>{GB(ty);box(.9,.003,.2,x0,ty,z0+dv,'#dfe3e4',{},0,false);GB(null)});
            [[.27,.27],[.73,.27],[.27,.73],[.73,.73]].forEach(([u,v],k)=>openTree(x0-.5+u+(q()-.5)*.02,z0-.5+v+(q()-.5)*.02,ty,peach?'peach':'apple',k));
            if(!peach&&S==='秋'){crate(x0-.07,ty,z0+.01,.15,'#d62f2a',2);crate(x0+.05,ty,z0-.01,-.1,'#e8503a',1);if((c.i*3+c.j)%2===0)ladder(x0+.32,ty,z0-.02,Math.PI/2)}
            if(peach&&S==='夏'){basket(x0-.05,ty,z0,'#f59a8c');if((c.i+c.j)%2)basket(x0+.08,ty,z0+.02,'#f59a8c')}
            if(peach&&S==='秋'){basket(x0,ty,z0,'#f4b23e')}
            tuft(ty,4)}
          else if(OV===2)trellis('pear');
          else if(OV===5)trellis('grape');
          else if(OV===3)mikan();
          if(OV===2||OV===5)tuft(ty,5)}

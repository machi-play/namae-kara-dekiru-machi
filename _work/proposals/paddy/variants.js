        /* [paddy test] variants 1..5 of the 田んぼ cell. Everything stays inside the cell's own plate (GX±GW/2, GZ±GD/2) and stands on it (ty) or on a terrace band.
           Stacking, never burying: levees and fill start exactly on the plate top / band top (only opposite-facing faces meet there), the fill meets the levees'
           inner faces exactly, and no two faces facing the same way ever share a plane.
           1 あぜ道でくっきり  two paddies per cell, grass levees (畦) all round and a path levee (あぜ道) between them; rice in straight rows of clumps (instanced)
           2 四季の田んぼ      the rice calendar: mirror water + seedlings / dense 青田 / golden drooping heads, some plots cut with はさがけ / stubble in snow
           3 棚田              on a slope: three stepped bands per cell with curved (contour) levees; on flat ground the same as 1
           4 低ポリ            chunky levees, a solid soft field slab with faint raised rows, a little sheen on the spring water; no instancing
           5 四季＋小物        2 plus a scarecrow, a concrete irrigation channel along a road and now and then a small farm shed */
        {const PV=window.__PV|0,S=T.season,W=winter,q=rng(c.i*7919+c.j*104729+PV*13),GB=v=>{window.__pdBase=v};
          const nb=(a,b)=>C[c.i+a]?.[c.j+b],isRd=n=>!!(n&&(n.t==='road'||n.t==='bridge'));
          const same=n=>!!(n&&n.t==='field'&&Math.abs(topY(n)-ty)<1e-3);
          const rv=(a,b)=>nb(a,b)?.t==='river'?.02:0;/* the river's stone coping reaches .02 into the cell: the paddy stops at its inner face */
          const X0=gx-gw/2+rv(-1,0),X1=gx+gw/2-rv(1,0),Z0=gz-gd/2+rv(0,-1),Z1=gz+gd/2-rv(0,1),GW=X1-X0,GD=Z1-Z0,GX=(X0+X1)/2,GZ=(Z0+Z1)/2;
          const I=window.__pdI,V3=THREE.Vector3;
          const hash=k=>{const r=rng(c.i*92821+c.j*68917+k*7)();return r};
          /* one rice clump: an instance of a shared geometry (one draw call per kind for the whole town) */
          const GEO={
            sd:()=>new THREE.ConeGeometry(.026,.062,4,1,true).translate(0,.031,0),
            sm:()=>new THREE.OctahedronGeometry(1,0).scale(.045,.058,.045).translate(0,.058,0),
            au:()=>{const a=new THREE.OctahedronGeometry(1,0).scale(.04,.05,.04).translate(0,.05,0),b=new THREE.OctahedronGeometry(1,0).scale(.018,.042,.018).rotateZ(1.05).translate(.035,.083,0);
              const col=(g,h)=>{const cl=new THREE.Color(h),n=g.attributes.position.count,arr=new Float32Array(n*3);for(let i=0;i<n;i++){arr[i*3]=cl.r;arr[i*3+1]=cl.g;arr[i*3+2]=cl.b}g.setAttribute('color',new THREE.BufferAttribute(arr,3));return g};
              const m=BGU.mergeGeometries([col(a,'#c9b04a'),col(b,'#e7b93a')],false);return m},
            st:()=>new THREE.ConeGeometry(.013,.03,4,1,true).translate(0,.015,0)};
          const clump=(kind,x,y,z,s,col,yaw)=>{let e=I.get(kind);if(!e){e={g:GEO[kind](),list:[],cl:[],cast:kind!=='st'&&kind!=='sd'};I.set(kind,e)}
            const M=new THREE.Matrix4().compose(new V3(x,y,z),new THREE.Quaternion().setFromAxisAngle(new V3(0,1,0),yaw??q()*6.283),new V3(s,s*(.9+q()*.2),s));
            e.list.push(M);e.cl.push(new THREE.Color(col));if(window.__REC)window.__pdRec.push({inst:kind,M,cell:c,base:y,pd:true,c:col})};
          /* yaw by place, so overlapping neighbours never stand at the same angle (four-fold clumps: neighbours differ by 47.5°, 15.5°, 32° or 27° mod 90°) */
          const YAW=(r,k)=>(k*2.39996+r*1.3+c.i*.7+c.j*1.9)%6.2832;
          const jit=(h,k)=>mix(h,q()<.5?'#ffffff':'#000000',q()*k);
          /* seasonal palette (shared by 1, 2, 3, 5) */
          const LEV=S==='春'?'#79b94c':S==='夏'?'#5fa33e':S==='秋'?'#a3a250':'#e4e8e6',PATH=W?'#d9d6cc':'#cdb88a',RISER=W?'#a19a88':S==='秋'?'#8f8a4c':'#6f9446';

          /* ---------- the flat paddy: two plots per cell split by a path levee, edge levees shared with a neighbouring paddy ---------- */
          const flat=(st)=>{/* st: 'line' (1/3), 'cal' (2), 'cal+' (5) */
            const cal=st!=='line',LW=.05,LH=.032,WH=.012,MW=.07;
            const ex=[same(nb(-1,0))?LW/2:LW,same(nb(1,0))?LW/2:LW],ez=[same(nb(0,-1))?LW/2:LW,same(nb(0,1))?LW/2:LW];
            /* 5: a concrete irrigation channel (用水路) along the side facing a road */
            let ch=null;if(st==='cal+'){const R=[[1,0],[-1,0],[0,1],[0,-1]].filter(([a,b])=>isRd(nb(a,b)));if(R.length)ch=R[0]}
            const CW=.075;if(ch){if(ch[0]===-1)ex[0]=CW;if(ch[0]===1)ex[1]=CW;if(ch[1]===-1)ez[0]=CW;if(ch[1]===1)ez[1]=CW}
            const harvested=cal&&S==='秋'&&hash(3)<.4;
            const lev=(w,d,x,z,col=LEV)=>{GB(ty);box(w,LH,d,x,ty,z,col,{},0,true);GB(null)};
            /* the edge levees: the two along x run the full width, the two along z fit between them */
            const edge=(side)=>{if(ch&&((side==='x0'&&ch[0]===-1)||(side==='x1'&&ch[0]===1)||(side==='z0'&&ch[1]===-1)||(side==='z1'&&ch[1]===1)))return;
              const xa=X0+(ch&&ch[0]===-1?CW:0),xb=X1-(ch&&ch[0]===1?CW:0);if(side==='z0')lev(xb-xa,ez[0],(xa+xb)/2,Z0+ez[0]/2);if(side==='z1')lev(xb-xa,ez[1],(xa+xb)/2,Z1-ez[1]/2);
              if(side==='x0')lev(ex[0],GD-ez[0]-ez[1],X0+ex[0]/2,(Z0+ez[0]+Z1-ez[1])/2);if(side==='x1')lev(ex[1],GD-ez[0]-ez[1],X1-ex[1]/2,(Z0+ez[0]+Z1-ez[1])/2)};
            ['z0','z1','x0','x1'].forEach(edge);
            if(ch){/* the channel: two low concrete walls with a strip of water between, on the plate */const [a,b]=ch,al=a!==0,cx=a?(a>0?X1-CW/2:X0+CW/2):GX,cz=b?(b>0?Z1-CW/2:Z0+CW/2):GZ,L=al?GD:GW,CC=W?'#d4d4cf':'#bdb8ad';
              [-1,1].forEach(s=>{const o=s*(CW/2-.009);GB(ty);box(al?.018:L,LH+.008,al?L:.018,cx+(al?o:0),ty,cz+(al?0:o),CC,{},0,true);GB(null)});
              GB(ty);box(al?CW-.036:L,.016,al?L:CW-.036,cx,ty,cz,W?'#e8eef0':'#5f8f9c',{},0,false);GB(null)}
            /* the path levee (あぜ道) across the middle, with a bare earth track on top */
            const zi0=Z0+ez[0],zi1=Z1-ez[1],xi0=X0+ex[0],xi1=X1-ex[1],zm=(zi0+zi1)/2;
            GB(ty);box(xi1-xi0,LH,MW,(xi0+xi1)/2,ty,zm,LEV,{},0,true);GB(null);
            GB(ty+LH);box(xi1-xi0-.004,.005,MW*.5,(xi0+xi1)/2,ty+LH,zm,PATH,{},0,false);GB(null);
            /* the two plots */
            const plots=[[zi0,zm-MW/2],[zm+MW/2,zi1]];
            /* 5: now and then a small farm shed (農機小屋) in the corner by the road */
            let shed=null;if(st==='cal+'&&ch&&hash(9)<.34){const sx=ch[0]?(ch[0]>0?xi1-.1:xi0+.1):xi1-.1,sz=ch[1]?(ch[1]>0?zi1-.1:zi0+.1):zi1-.1;shed=[sx,sz]}
            plots.forEach(([za,zb],pi)=>{
              const FILL=W?'#eef2f3':S==='秋'?(harvested?'#93744a':'#a88a58'):S==='夏'?(cal?'#4f6f45':'#5e8a63'):(cal?null:'#9daf98');
              const fx0=xi0,fx1=xi1,fz0=za,fz1=zb;/* the fill meets the levees' inner faces exactly: no overlap, no gap */
              if(FILL){GB(ty);box(fx1-fx0,WH,fz1-fz0,(fx0+fx1)/2,ty,(fz0+fz1)/2,FILL,S==='春'||S==='夏'?{roughness:.4}:{},0,false);GB(null)}
              else{/* 2 / 5 spring: the mirror water, one mesh for the whole town with a sky reflection */
                const g=new THREE.BoxGeometry(fx1-fx0,WH,fz1-fz0).translate((fx0+fx1)/2,ty+WH/2,(fz0+fz1)/2);
                let e=window.__pdM.find(m=>m.kind==='mirror');if(!e){e={kind:'mirror',g:[],col:'#e3ebe6'};window.__pdM.push(e)}
                e.g.push(clean(g));if(window.__REC)window.__pdRec.push({g:g.clone(),c:'mirror',o:'{}',cell:c,base:ty,pd:true})}
              const top=ty+WH;
              /* the rice: rows along x */
              const kind=W?'st':S==='春'?'sd':S==='夏'?'sm':(harvested?'st':'au');
              const rp=kind==='sd'?(cal?.09:.075):kind==='sm'?(cal?.075:.085):kind==='st'?.08:.085,cp=kind==='sd'?(cal?.07:.06):kind==='sm'?(cal?.07:.08):kind==='st'?.065:.075;
              const nR=Math.max(1,Math.floor((zb-za)/rp)),nC=Math.max(1,Math.floor((xi1-xi0)/cp));
              const sc=kind==='sm'?(cal?1.15:1):kind==='au'?(cal?1.05:1):1;
              const colOf=()=>kind==='sd'?jit(cal?'#86cc52':'#7cc24a',.12):kind==='sm'?jit(cal?'#3f9a34':'#5aae3e',.1):kind==='au'?jit('#ffffff',.08):jit(W?'#7a6248':'#9a7a4c',.15);
              for(let r=0;r<nR;r++)for(let k=0;k<nC;k++){const x=xi0+(k+.5)*(xi1-xi0)/nC,z=za+(r+.5)*(zb-za)/nR;
                if(shed&&Math.abs(x-shed[0])<.13&&Math.abs(z-shed[1])<.13)continue;
                clump(kind,x,kind==='sd'||kind==='sm'?ty:top,z,sc,colOf(),YAW(r,k))}
              /* 2 / 5 autumn: a はさがけ rack on a cut plot, the sheaves hung over its rail */
              if(harvested&&pi===(c.i+c.j)%2){const zc=(za+zb)/2,xs=[-.24,0,.24].map(u=>(xi0+xi1)/2+u),PH=.125,PO=W?'#8a7a66':'#7a5a3a';
                xs.forEach(x=>{GB(top);box(.014,PH+.014,.014,x,top,zc,PO);GB(null)});
                box(.53,.012,.012,(xi0+xi1)/2,top+PH-.012,zc,PO);
                box(.5,.06,.042,(xi0+xi1)/2,top+PH-.012-.06+.006,zc,'#d6ae46');
                box(.5,.012,.05,(xi0+xi1)/2,top+PH-.006,zc,'#c79c3a')}
              /* 5: a scarecrow (案山子) in summer and autumn on some plots */
              if(st==='cal+'&&(S==='夏'||S==='秋')&&!harvested&&pi===0&&hash(5)<.5){const sx=xi0+.18+hash(6)*.5,sz=(za+zb)/2,y=top;
                GB(y);box(.012,.15,.012,sx,y,sz,'#7a5a3a');GB(null);box(.11,.009,.009,sx,y+.1,sz,'#7a5a3a');
                box(.05,.05,.026,sx,y+.06,sz,'#a8473a');put(new THREE.OctahedronGeometry(.022,1).translate(sx,y+.15+.016,sz),'#efe6d0');
                put(new THREE.ConeGeometry(.05,.03,8).translate(sx,y+.15+.03+.012,sz),'#c9a85a')}});
            if(shed){const [sx,sz]=shed,PH=LH+.006,WD=W?'#6e5a48':'#7a5a3c';GB(ty);box(.22,PH,.22,sx,ty,sz,'#c9c4b8',{},0,true);GB(null);
              GB(ty+PH);box(.16,.11,.14,sx,ty+PH,sz,WD);GB(null);box(.2,.012,.18,sx,ty+PH+.11,sz,W?'#f2f4f5':'#a9553a',{},0,true,.0,0);
              box(.06,.07,.004,sx,ty+PH,sz+.07+.002,'#5a4636',{},0,false)}};

          /* ---------- 4: the low-poly toy paddy ---------- */
          const toy=()=>{const LW=.075,LH=.05,SH=.022;
            const ex=[same(nb(-1,0))?LW/2:LW,same(nb(1,0))?LW/2:LW],ez=[same(nb(0,-1))?LW/2:LW,same(nb(0,1))?LW/2:LW];
            const LC=S==='春'?'#86c45a':S==='夏'?'#6fb34c':S==='秋'?'#b4ae5a':'#eef1f1';
            GB(ty);box(GW,LH,ez[0],GX,ty,Z0+ez[0]/2,LC);box(GW,LH,ez[1],GX,ty,Z1-ez[1]/2,LC);
            box(ex[0],LH,GD-ez[0]-ez[1],X0+ex[0]/2,ty,(Z0+ez[0]+Z1-ez[1])/2,LC);box(ex[1],LH,GD-ez[0]-ez[1],X1-ex[1]/2,ty,(Z0+ez[0]+Z1-ez[1])/2,LC);GB(null);
            const xi0=X0+ex[0],xi1=X1-ex[1],zi0=Z0+ez[0],zi1=Z1-ez[1];
            const F=S==='春'?'#9cc9ad':S==='夏'?'#79bd57':S==='秋'?'#e3bf55':'#f3f5f6',RW=S==='春'?'#86c95a':S==='夏'?'#68ab48':S==='秋'?'#d4ac43':'#ddd6c8';
            GB(ty);box(xi1-xi0,SH,zi1-zi0,(xi0+xi1)/2,ty,(zi0+zi1)/2,F,S==='春'?{roughness:.35}:{},0,false);GB(null);
            /* faint rows: low ridges standing .006 proud of the slab */const nR=S==='春'?6:7;
            for(let r=0;r<nR;r++){const z=zi0+(r+.5)*(zi1-zi0)/nR;GB(ty+SH);box(xi1-xi0-.03,.006,S==='春'?.034:.05,(xi0+xi1)/2,ty+SH,z,RW,{},0,false);GB(null)}
            if(S==='春'){/* a little sheen on the water: two pale streaks in the gaps between rows */[[.12,1],[-.16,3]].forEach(([u,g])=>{const z=zi0+(g+1)*(zi1-zi0)/nR;GB(ty+SH);box(.28,.004,.02,(xi0+xi1)/2+u,ty+SH,z,'#e4f4f0',{},0,false);GB(null)})}};

          /* ---------- 3: terraces on a slope ---------- */
          const terP=()=>{/* once per build: for every paddy, the uphill side and the step height */
            if(window.__pdTerP&&window.__pdTerP.T===T&&window.__pdTerP.n===C.length)return window.__pdTerP;const P=new Map();P.T=T;P.n=C.length;
            L.all.forEach(m=>{if(m.t!=='field')return;const tm=topY(m);let best=null,bd=0;
              [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[m.i+a]?.[m.j+b];if(!n||isW(n))return;const d=topY(n)-tm;if(d>.2&&d>bd+1e-6){bd=d;best=[a,b]}});
              if(best&&!notchOf(m))P.set(m,{a:best[0],b:best[1],st:Math.min(.11,bd/3)})});
            window.__pdTerP=P;window.__pdTer=new Set([...P.keys()].map(m=>m.i+','+m.j));return P};
          const terr=()=>{const P=terP(),tp=P.get(c);if(!tp)return false;
            const {a,b,st}=tp,n=3,A=.06,LAM=1.7,M=22,LW=1/M,LH=.032,WH=.012;/* every band samples the curves on the same s grid (step 1/M), so neighbouring bands share their edge points exactly */
            /* along t (0 = downhill edge, 1 = uphill edge) and across s (-.5..5); w = the world coordinate across, so the curves run on into the next cell */
            const P2=(t,s)=>a?[x0+(t-.5)*a,z0+s]:[x0+s,z0+(t-.5)*b],wOf=s=>a?z0+s:x0+s;
            const cur=(k,s)=>k<=0?0:k>=n?1:k/n+A*Math.sin(6.283*wOf(s)/LAM+k*.9);
            const cont=sg=>{/* the band runs on into the cell across: same uphill side, same step, same level */const m=a?nb(0,sg):nb(sg,0),o=m&&P.get(m);return !!(o&&o.a===a&&o.b===b&&Math.abs(o.st-st)<1e-6&&same(m))};
            const sL=cont(-1)?-.5:-.5+LW,sR=cont(1)?.5:.5-LW;
            /* a band between two curves t=f(s)+d0 and t=g(s)+d1 over s in [s0,s1], extruded from y0 to y0+h */
            const band=(f,d0,g,d1,s0,s1,y0,h,col,o={})=>{const k0=Math.round((s0+.5)*M),k1=Math.round((s1+.5)*M),pts=[];for(let k=k0;k<=k1;k++){const s=-.5+k/M;pts.push(P2(f(s)+d0,s))}for(let k=k1;k>=k0;k--){const s=-.5+k/M;pts.push(P2(g(s)+d1,s))}
              const sh=new THREE.Shape(pts.map(([X,Z])=>new THREE.Vector2(X,-Z))),gg=new THREE.ExtrudeGeometry(sh,{depth:h,bevelEnabled:false,steps:1,curveSegments:1});gg.rotateX(-Math.PI/2);gg.translate(0,y0,0);GB(y0);put(gg,col,o,true,true);GB(null);return pts};
            for(let k=0;k<n;k++){const f=s=>cur(k,s),g=s=>cur(k+1,s),hk=k*st,y=ty+hk;
              if(k>0)band(f,0,g,0,-.5,.5,ty,hk,RISER);
              /* the levee along the front (curved), the thin rim at the back, the side levees where the band ends */
              band(f,0,f,LW*(k?1:1),-.5,.5,y,LH,LEV);
              band(g,-.016,g,0,-.5,.5,y,LH,LEV);
              if(sL>-.5)band(f,LW,g,-.016,-.5,sL,y,LH,LEV);if(sR<.5)band(f,LW,g,-.016,sR,.5,y,LH,LEV);
              /* the water (or field) inside, meeting every levee's inner face exactly */
              const FILL=W?'#eef2f3':S==='秋'?'#a88a58':S==='夏'?'#5e8a63':'#9daf98';
              band(f,LW,g,-.016,sL,sR,y,WH,FILL,S==='春'||S==='夏'?{roughness:.4}:{});
              /* rice rows following the contour */
              const kind=W?'st':S==='春'?'sd':S==='夏'?'sm':'au',rp=.085,cp=kind==='sm'?.08:.075;
              const d=s=>(g(s)-.016)-(f(s)+LW),nR=Math.max(1,Math.round(d(0)/rp)),nC=Math.max(1,Math.floor((sR-sL)/cp));
              for(let r=0;r<nR;r++)for(let j=0;j<nC;j++){const s=sL+(j+.5)*(sR-sL)/nC,t=f(s)+LW+.012+(r+.5)*(d(s)-.024)/nR;if(d(s)<.05)continue;const [x,z]=P2(t,s);
                clump(kind,x,kind==='sd'||kind==='sm'?y:y+WH,z,1,kind==='sd'?jit('#7cc24a',.12):kind==='sm'?jit('#5aae3e',.1):kind==='au'?jit('#ffffff',.08):jit(W?'#7a6248':'#9a7a4c',.15),YAW(r,j))}}
            return true};

          if(PV===4)toy();
          else if(PV===3){if(!terr())flat('line')}
          else flat(PV===1?'line':PV===2?'cal':'cal+')}

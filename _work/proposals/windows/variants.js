    /* ===== [windows] window styles for the town's houses (window.WIN.v 1..4; 0 keeps the app's own three boxes).
       Each window is a few faces in the window's own frame (x across, y up from the bottom of the pane, z out of the wall; the wall face is z=0),
       turned to the wall and put() into the app's colour batches: one frame colour for the whole town instead of one per wall colour.
       The pane sits a little back from the frame's face and the frame's inner edges (the reveal) close the gap; every part touches the wall (z=0)
       or the part under it, nothing shares a plane with another colour. ===== */
    /* a function declaration, so it is ready when building() runs (both are hoisted in the build) */
    function wnHouse(o){const v=window.WIN.v;
    const wnq=(P,a,b,c,d)=>P.push(...a,...b,...c,...a,...c,...d);
    /* a bar standing out of the wall: front face and the sides named in f (t top, b bottom, l left, r right); never a back face (it is in the wall) */
    const wcub=(P,x0,x1,y0,y1,z0,z1,f)=>{wnq(P,[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]);
      if(f.includes('t'))wnq(P,[x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[x0,y1,z0]);if(f.includes('b'))wnq(P,[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1]);
      if(f.includes('l'))wnq(P,[x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0]);if(f.includes('r'))wnq(P,[x1,y0,z1],[x1,y0,z0],[x1,y1,z0],[x1,y1,z1])};
    /* a frame of bar width b round a W x H pane: its face at z=d, its outer edges back to the wall, the reveal from the face back to the pane at z=gz.
       Its underside is left out when a sill sits right under it (ns), its top when a hood covers it (nt); the reveal's top faces down and is never seen, so it has none */
    const wring=(P,W,H,b,d,gz,ns,nt)=>{const X=W/2+b,w=W/2;
      wnq(P,[-X,H,d],[X,H,d],[X,H+b,d],[-X,H+b,d]);wnq(P,[-X,-b,d],[X,-b,d],[X,0,d],[-X,0,d]);wnq(P,[-X,0,d],[-w,0,d],[-w,H,d],[-X,H,d]);wnq(P,[w,0,d],[X,0,d],[X,H,d],[w,H,d]);
      if(!nt)wnq(P,[-X,H+b,d],[X,H+b,d],[X,H+b,0],[-X,H+b,0]);wnq(P,[-X,-b,0],[-X,-b,d],[-X,H+b,d],[-X,H+b,0]);wnq(P,[X,-b,d],[X,-b,0],[X,H+b,0],[X,H+b,d]);if(!ns)wnq(P,[-X,-b,0],[X,-b,0],[X,-b,d],[-X,-b,d]);
      wnq(P,[-w,0,d],[w,0,d],[w,0,gz],[-w,0,gz]);wnq(P,[-w,0,d],[-w,0,gz],[-w,H,gz],[-w,H,d]);wnq(P,[w,0,gz],[w,0,d],[w,H,d],[w,H,gz])};
    /* the faces of one style, turned onto the wall at (u, y) of face n and put into its colour's batch */
    const wput=(P,c,o,at,n,u,y)=>{if(!P.length)return;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.computeVertexNormals();
      const [px,pz]=at(u,0);put(g.rotateY(Math.atan2(n[0],n[1])).translate(px,y,pz),c,o,false)};
    /* the styles: frame colour, bar width, depth of the frame's face and of the pane, sill, and what else the window has */
    const wnStyles={
      alu:{fc:'#c9ccd0',b:.009,d:.007,gz:.003,sill:[.006,.016,.004],mull:'v'},           /* aluminium sash, silver: 引き違い (two sliding panes, the meeting stile up the middle), a slim flashing sill */
      bro:{fc:'#5e5046',b:.009,d:.007,gz:.003,sill:[.006,.016,.004],mull:'v'},           /* the same sash in bronze (ステンカラー) */
      hood:{fc:'#5e5046',b:.009,d:.007,gz:.003,sill:[.008,.022,.006],mull:'v',hood:1},    /* bronze sash, a wider sill and a small hood (霧除け庇) above */
      wood:{fc:'#f4f1ea',b:.014,d:.009,gz:.003,sill:[.012,.03,.012],mull:'h'},           /* white timber frame of a Western-style house: sash window (上げ下げ窓) with its meeting rail across, a window board below */
      lat:{fc:'#5e5046',b:.009,d:.007,gz:.003,sill:[.008,.022,.006],mull:'v',hood:1,lat:'#6b3f2a'}, /* an older Japanese house: bronze sash behind a wooden 格子, under a small hood */
    };
    const wnGlass=on=>[on&&lit?winLit:glass,on&&lit?emis:{roughness:.25}];/* the app's own glass (same batches as its doors and balconies) */
    const q=rng((o.ws^0x5a17)>>>0);
      /* which style this house gets (its own random stream: the town's layout draws are unchanged) */
      let s=v===1?'alu':v===2?(o.apt?'bro':'hood'):v===3?(o.apt?'alu':'wood'):null;/* a hood is a house's: apartments keep a plain sash */
      let grille=false;
      if(v===4){if(o.apt)s='alu';else{const t=q();s=t<.18?'lat':t<.55?'bro':'alu';grille=s!=='lat'}}
      const S=wnStyles[s];let gi=0;
      /* a window: pane .12 x .155 (the app's), its bottom at zz; f the floor, isD on the face with the front door */
      const win=(at,n,u,zz,on,f,isD)=>{const P=[],F=[],[gc,go]=wnGlass(on),{b,d,gz}=S,W=.12,H=.155,X=W/2+b,hood=!!S.hood;wring(F,W,H,b,d,gz,!!S.sill,hood);
        if(S.sill){const [sh,sd,se]=S.sill;wcub(F,-X-se,X+se,-b-sh,-b,0,sd,'tlr')}
        if(S.mull==='v')wcub(F,-.0035,.0035,0,H,gz,gz+.003,'lr');else wcub(F,-W/2,W/2,H*.5-.005,H*.5+.005,gz,gz+.004,'tb');
        /* the hood: a thin plate out of the wall just above the frame, in the colour of the front door's hood (and in its batch); the grille is in the silver sash's colour, the 格子 in a front-door brown */
        if(hood){const L=[],hw=X+.016,y=H+b+.006;wcub(L,-hw,hw,y,y+.012,0,.05,'tlr');wput(L,shade(o.roof,.1),{},at,n,u,zz)}
        wput(F,S.fc,{},at,n,u,zz);
        /* the pane, a little back from the frame's face */
        wnq(P,[-W/2,0,gz],[W/2,0,gz],[W/2,H,gz],[-W/2,H,gz]);wput(P,gc,go,at,n,u,zz);
        /* 格子: upright wooden bars on the frame's face, held by a rail at the top and the bottom (ground floor, the street side only) */
        if(S.lat&&f===0&&isD){const L=[],z0=d,z1=d+.008,nb=5;wcub(L,-X,X,H+b-.01,H+b,z0,z1,'tlr');wcub(L,-X,X,-b,-b+.01,z0,z1,'tlr');
          for(let k=0;k<nb;k++){const x=-X+(k+.5)*2*X/nb;wcub(L,x-.004,x+.004,-b+.01,H+b-.01,z0,z1,'lr')}wput(L,S.lat,{},at,n,u,zz)}
        /* 面格子: an aluminium grille on one small side window downstairs (bathroom / toilet) */
        if(grille&&f===0&&!isD&&gi++===0){const L=[],z0=d,z1=d+.006;wcub(L,-X,X,H+b-.008,H+b,z0,z1,'tlr');wcub(L,-X,X,-b,-b+.008,z0,z1,'tlr');
          for(let k=0;k<4;k++){const x=-X+(k+.5)*2*X/4;wcub(L,x-.003,x+.003,-b+.008,H+b-.008,z0,z1,'lr')}wput(L,wnStyles.alu.fc,{},at,n,u,zz)}};
      return {s,win,
        /* a balcony's glazed door: the same frame, pane and meeting stile, standing on the slab (no sill, no hood) */
        door:(at,n,u,fb,dh,on)=>{const P=[],F=[],[gc,go]=wnGlass(on),{b,d,gz}=S,W=.125,H=dh-.03-b;wring(F,W,H,b,d,gz,true);wcub(F,-.0035,.0035,0,H,gz,gz+.003,'lr');
          wput(F,S.fc,{},at,n,u,fb+b);wnq(P,[-W/2,0,gz],[W/2,0,gz],[W/2,H,gz],[-W/2,H,gz]);wput(P,gc,go,at,n,u,fb+b)}}}/* wnHouse */

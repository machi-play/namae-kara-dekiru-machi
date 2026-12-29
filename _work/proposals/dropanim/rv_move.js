  /* the pose of one object at time t: false = not shown yet; 2 = landed (exactly the built pose, lean variants only) */
  const pose=(M,u,t,o)=>{const V=M.V,P=u.P;
    if(u.plant&&M.pm!=='A'){if(M.pm==='B')return 2;
      const q=M.pm==='C'?cl((t-V.o-u.k*V.S-V.D*.55)/.5):cl((t-(V.o+V.S+V.D)-u.k*.35)/.45);if(q<=0)return false;if(q>=1)return 2;
      const e=Math.max(.002,oc(q));M.ge=e;const B=u.PB||P;o.makeTranslation(B.x,B.y,B.z).multiply(M.a.makeScale(e,e,e)).multiply(M.b.makeTranslation(-B.x,-B.y,-B.z));
      if(RVC.chk){const y=M.v.copy(B).applyMatrix4(o).y-B.y;if(y<RVC.lo)RVC.lo=y}return true}
    const p=cl((t-V.o-u.k*V.S)/V.D);if(p<=0)return false;if(p>=1&&V.lean)return 2;const r=M.PO(p);
    o.makeTranslation(P.x,P.y+r.y,P.z).multiply(M.a.makeScale(r.sx,r.sy,r.sx)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));
    if(RVC.chk){const y=M.v.copy(P).applyMatrix4(o).y-P.y;if(y<RVC.lo)RVC.lo=y}return true};
  const moveM=(M,t)=>{const o=M.m,V=M.V,c0=performance.now();let fly=0;
    M.units.forEach(u=>{if(V.lean&&u.st===2)return;const v=pose(M,u,t,o);
      if(v===2){u.pv.visible=true;u.pv.matrix.identity();u.pv.matrixWorldNeedsUpdate=true;u.st=2;return}
      if(V.lean&&!v&&u.st===0)return;u.st=v?1:0;u.pv.visible=!!v;if(v){fly++;u.pv.matrix.copy(o);u.pv.matrixWorldNeedsUpdate=true}});
    const dirty=new Set();M.iu.forEach(u=>{if(V.lean&&u.st===2)return;const v=pose(M,u,t,o);
      if(V.lean&&!v&&u.st===0)return;u.st=v===2?2:v?1:0;if(v===true)fly++;
      const own=v===true&&u.grp&&u.plant&&M.pm!=='A';(u.grp||[u]).forEach(e=>{if(v===2)M.c.copy(e.inv).multiply(e.wm);else if(own){/* a flower of a patch grows about its own base */const w=e.wm.elements,g=M.ge;o.makeTranslation(w[12],w[13],w[14]).multiply(M.a.makeScale(g,g,g)).multiply(M.b.makeTranslation(-w[12],-w[13],-w[14]));M.c.copy(e.inv).multiply(o).multiply(e.wm)}else if(v)M.c.copy(e.inv).multiply(o).multiply(e.wm);e.im.setMatrixAt(e.i,v?M.c:M.z);dirty.add(e.im)})});
    dirty.forEach(im=>im.instanceMatrix.needsUpdate=true);
    if(RVC.log)RVC.log.push({t,ms:performance.now()-c0,fly})};
  const move=t=>moveM(RV.M,t);

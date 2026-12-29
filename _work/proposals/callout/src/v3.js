    /* 3 カメラで案内 (a museum audio guide, a guided tour for families): a little after 「できました」 the view glides to each character's thing in turn and shows its
       one bubble there, then glides back to the whole island. A thing of the sky (or a bird, the sun, the moon) is shown from the whole view. Any touch, wheel or key
       ends the tour where it is (the view stays, the bubble fades). With reduced motion the view does not move: the bubbles are shown one at a time in place */
    let tour=null;const S0=new THREE.Spherical(),S1=new THREE.Spherical(),O=new THREE.Vector3();
    const wipe=()=>{L.querySelectorAll('.cob').forEach(e=>e.remove());svg.innerHTML='';items=[];L.classList.remove('out')};
    function stop(){clear();tour=null;wipe()}
    const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
    /* the view for one stop: the island's whole view for a thing of the sky; otherwise nearer, looking at the thing, turned a little toward its side */
    const pose=(it,P0)=>{const p=!it.sky&&!it.mv&&it.pt&&it.pt();if(!p)return P0;const az=Math.atan2(p.x,p.z),th=P0.th+(Math.hypot(p.x,p.z)>1?THREE.MathUtils.clamp(wrap(az-P0.th),-.7,.7)*.6:0),ph=Math.min(P0.ph+.04,controls.maxPolarAngle-.05),
        /* the app keeps the eye on a low point when near, so a tall thing is framed by looking a little beyond it (it then stands a little below the middle) */
        s=Math.max(0,p.y-.35)*Math.tan(ph)*.5,m=N/2*.85,cl=x=>THREE.MathUtils.clamp(x,-m,m);
      return {x:cl(p.x-Math.sin(th)*s),z:cl(p.z-Math.cos(th)*s),r:Math.max(controls.minDistance*1.2,P0.r*.6),ph,th}};
    const show=it=>{L.querySelectorAll('.cob').forEach(e=>e.remove());items.forEach(o=>{o.show=0;o.el=null});it.el=bubble(it);it.show=1;if(!reduce.matches)it.el.classList.add('pop')};
    const fadeAll=(quick)=>{L.classList.add('out');tm.push(setTimeout(wipe,reduce.matches?0:quick?260:650))};
    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;
      later(()=>{items=list(T,hits,lab).filter(it=>!it.mv||it.sky||(it.pt()&&(proj(it.pt())||{}).in));if(!items.length)return;
        if(reduce.matches){items.forEach((it,i)=>later(()=>show(it),i*2600));later(()=>fadeAll(),items.length*2600);return}
        zoomTo=null;rotLeft=0;O.copy(camera.position).sub(controls.target);S0.setFromVector3(O);const P0={x:controls.target.x,z:controls.target.z,r:S0.radius,ph:S0.phi,th:S0.theta};
        const st=[];let t=0;items.forEach(it=>{const P=pose(it,P0),far=P!==P0;st.push({it,P,t0:t,g:far?1300:500});t+=(far?1300:500)+2100});st.push({P:P0,t0:t,g:1400});
        tour={st,P0,cur:{...P0},t0:performance.now(),k:-1}},2400)}
    /* each frame, after the controls: the view set along the tour (the app keeps the height it looks at, as for any zoom) */
    function tick(){if(!tour)return;const e=performance.now()-tour.t0,st=tour.st;let k=st.length-1;while(k>0&&e<st[k].t0)k--;const s=st[k],a=k?st[k-1].P:tour.P0,b=s.P,u=ease(Math.min(1,(e-s.t0)/s.g));
      if(k!==tour.k){tour.k=k;if(s.it)tour.pend=s.it;else{L.querySelectorAll('.cob').forEach(e=>e.classList.add('gone'));tm.push(setTimeout(wipe,400))}}
      if(tour.pend&&u>=1){show(tour.pend);tour.pend=null}
      const c={x:a.x+(b.x-a.x)*u,z:a.z+(b.z-a.z)*u,r:a.r+(b.r-a.r)*u,ph:a.ph+(b.ph-a.ph)*u,th:a.th+wrap(b.th-a.th)*u};
      controls.target.x=c.x;controls.target.z=c.z;S1.set(c.r,c.ph,c.th);camera.position.copy(controls.target).add(O.setFromSpherical(S1));camera.lookAt(controls.target);
      if(!s.it&&u>=1)tour=null}
    const quit=()=>{if(!tour&&!items.length)return;tour=null;clear();fadeAll(true)};
    fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});addEventListener('keydown',quit);controls.addEventListener('start',quit);
    return {go,stop,place:()=>{if(items.length)lay(items)},tick,list}})();


  /* ===== 演出テスト（このコピーだけ）：落とすアニメーションの案。0 は本番そのまま。lift() と land() は本番のまま使い、動き・時間の進み方・順番だけを替える ===== */
  const oc=p=>1-Math.pow(1-p,3),o4=p=>1-Math.pow(1-p,4);
  const VQ=new URLSearchParams(location.search);
  const RVC=window.__RVC=window.__RVC||{fix:true,pm:'A',v:Math.max(0,Math.min(5,parseInt(VQ.get('v')||'0',10)||0)),speed:parseFloat(VQ.get('s')||'1')||1,sh:VQ.get('sh')||'',manual:false,log:null};
  const VAR=window.__RVVAR=[
    {n:'現在',D:.7,S:1.05,o:.05,dur:1.85,order:'center',tick:'orig',lean:false,shadow:'live'},
    {n:'なめらか',D:.8,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'freeze'},
    {n:'ふわっと',D:.85,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'live'},
    {n:'ぽよん',D:.95,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'live'},
    {n:'波のように',D:.8,S:1.5,o:0,order:'wave',tick:'smooth',lean:true,shadow:'freeze'},
    {n:'地面から',D:.75,S:1.05,o:0,order:'center',tick:'smooth',lean:true,shadow:'live'}];
  const curV=()=>VAR[RVC.v]||VAR[0],durOf=V=>V.dur||V.o+V.S+V.D+.03;
  const Q={y:0,sx:1,sy:1};
  const POSE=[
    p=>{const y=.8*(1-oq(cl(p/.8))),s=.75+.25*oq(cl(p/.5)),k=Math.sin(Math.PI*cl((p-.72)/.28))*.035;Q.y=y;Q.sx=s*(1+k*.4);Q.sy=s*(1-k);return Q},
    p=>{const e=oc(cl(p/.72)),a=oc(cl(p/.28)),q=cl((p-.5)/.5),k=.055*Math.sin(2*Math.PI*q)*Math.sin(Math.PI*q)*Math.pow(1-q,1.5),s=a*(.75+.25*e);Q.y=.8*(1-e);Q.sx=s*(1+k*.35);Q.sy=s*(1-k);return Q},
    p=>{const e=o4(p),a=oc(cl(p/.35)),s=a*(.9+.1*e);Q.y=.3*(1-e);Q.sx=s;Q.sy=s;return Q},
    p=>{const a=oc(cl(p/.22));let y=0,k=0;
      if(p<.42){const f=p/.42;y=.8*(1-f*f)}
      else if(p<.54){k=.085*Math.sin(Math.PI*(p-.42)/.12)}
      else if(p<.76){const f=(p-.54)/.22;y=.11*4*f*(1-f);k=-.03*Math.sin(Math.PI*f)}
      else if(p<.88){k=.03*Math.sin(Math.PI*(p-.76)/.12)}
      Q.y=y;Q.sx=a*(1+k*.3);Q.sy=a*(1-k);return Q},
    null,
    p=>{const e=oc(p);Q.y=0;Q.sx=.8+.2*e;Q.sy=Math.max(.002,e);return Q}];
  POSE[4]=POSE[1];
  window.__rvPose=(v,p)=>{const r=POSE[v](p);return {y:r.y,sx:r.sx,sy:r.sy}};
  /* plants: A = drop with the variant, B = already standing when the town starts coming down, C = grow in place after their neighbours land, D = all grow together at the end */
  const PLANTK=/^(oak|fat|pineA|pineB|bush|bushL|autumn)$/;
  const leafy=m=>m&&!Array.isArray(m)&&m.vertexColors&&m.flatShading&&(m.roughness===.85||m.roughness===.9);
  const isPlantObj=o=>{if(o.userData&&o.userData.hedge)return true;if(o.isMesh)return leafy(o.material);let any=false,all=true;o.traverse(c=>{if(c.isMesh){any=true;if(!(c.userData.hedge||leafy(c.material)||(c.parent&&c.parent.userData&&c.parent.userData.hedge)))all=false}});return any&&all};
  const plantDur=(V,pm)=>pm==='C'?V.o+V.S+V.D*.55+.5+.03:pm==='D'?V.o+V.S+V.D+.35+.45+.03:0;

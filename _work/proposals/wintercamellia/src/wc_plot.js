    /* [wintercamellia] winter beds. The flower beds outside the field that would all grow camellias (a winter town of 椿 or 季, a season character over another flower,
       or the clumps beside a winter field) are planted as a street is in January instead, and a camellia stays only as a specimen bush in some beds
       (one bed in WK; one in three when the name itself has 椿, whose field stays camellias):
       @@V@@
       Each bed draws from its own random stream (the town's layout and every other plot are unchanged); every plant is an instance of a flower template (flTpl) */
    function wcOn(c){return winter/*@on*/&&!!c.flw&&!c.fld&&!T.wfield&&(T.flk==='tsubaki'||!T.flk&&mkFLS().one==='tsubaki'&&!!mkFLS().clump?.has(c))}
    var WCS_;function wcSpec(c){/*@wk*/if(!WCS_){const h=c=>{let x=Math.imul(c.i,374761393)+Math.imul(c.j,668265263)^T.seed;x=Math.imul(x^x>>>13,1274126177);return(x^x>>>16)>>>0},L=T.lay.all.filter(wcOn).sort((a,b)=>h(a)-h(b)),
        K=[T.A.n,T.B&&T.B.n].some(n=>n&&flowerOf(n)==='tsubaki')?3:WK;
      WCS_=new Set(L.filter((c,i)=>i%K===0))}return WCS_.has(c)}
    function wcPlot(c,x0,ty,z0){/*@wcv*/const q=rng(c.i*7919+c.j*104729+0x77c),sp=wcSpec(c),Y=new THREE.Vector3(0,1,0),turn=Math.floor(q()*4)*Math.PI/2,ct=Math.cos(turn),st=Math.sin(turn),
        /* a flight of steps that comes down into the bed (its foot on this plot): [direction toward it, how far in its first step reaches] */
        SL=LSTAIR.filter(s=>s.c.i+s.a===c.i&&s.c.j+s.b===c.j).map(s=>[-s.a,-s.b,.5-Math.max(4,Math.ceil((topY(s.c)-ty)/.04))*.045]),
        /* one plant at (u,v) in the bed (the bed's own quarter turn applied), dy over the soil, scale s; none where it would reach over such steps (R: the plant's reach) */
        P=(k,u,v,s,dy=0)=>{const [fx,fz]=inPlot(c,u*ct-v*st,u*st+v*ct),e=flTpl(k,Math.floor(q()*4)),R=({wcMulch:.36,tsubaki:.13,wcAza:.14}[k]||.08)*s;
          if(SL.some(([a,b,d0])=>fx*a+fz*b+R>d0&&Math.abs(fx*b-fz*a)-R<.27))return;e.list.push(new THREE.Matrix4().compose(new THREE.Vector3(x0+fx,ty+dy,z0+fz),new THREE.Quaternion().setFromAxisAngle(Y,q()*6.283),new THREE.Vector3(s,s,s)))},
        S=[[-.17,-.15],[.16,-.17],[-.15,.16],[.17,.15]].map(([u,v])=>[u+(q()-.5)*.05,v+(q()-.5)*.05]);for(let i=3;i>0;i--){const j=Math.floor(q()*(i+1));[S[i],S[j]]=[S[j],S[i]]}
      /*@1*/{/* three or four clipped azaleas in a loose row round the bed, a nandina in the last corner in most beds; a specimen bed has a camellia bush in its first corner */
        S.forEach(([u,v],i)=>{if(i===0&&sp)P('tsubaki',u*.85,v*.85,1.45);else if(i===3&&q()<.6)P('wcNan',u,v,1+q()*.15);else P('wcAza',u,v,1.05+q()*.25)});return}/*@1end*/
      /*@2*/{/* six ornamental cabbages in two rows, white and rose-centred alternately; behind them a nandina and two senryo, or a camellia bush in a specimen bed */
        const o=Math.floor(q()*2);for(let a=0;a<3;a++)for(let b=0;b<2;b++)P('wcHab'+((a+b+o)%2),(a-1)*.19,.02+b*.17,.95+q()*.15);
        if(sp)P('tsubaki',(q()-.5)*.2,-.17,1.3);else{P('wcNan',-.17,-.17,1+q()*.15);P('wcSen',.02,-.18,1+q()*.15);P('wcSen',.19,-.16,.9+q()*.15)}return}/*@2end*/
      /*@3*/{/* bark mulch over the whole bed and roses cut back for the winter on it; a specimen bed keeps one camellia bush in place of a rose */
        P('wcMulch',0,0,1);S.forEach(([u,v],i)=>{if(i===0&&sp)P('tsubaki',u*.85,v*.85,1.35);else if(i<3||q()<.5)P('wcRose0',u*.9,v*.9,1+q()*.2,.008)})}/*@3end*/}
    /* reuse: each kind is modelled once per variant (4 variants) and every plant is an instance of one, turned and scaled */
    function flTpl(fk,v){const key=fk+'|'+v;let e=FLI.get(key);
      if(!e){const parts=new Map();CAP=(g,c,o)=>{const kk=c+JSON.stringify(o)+STEMF;if(!parts.has(kk))parts.set(kk,{m:mat(c,o),g:[],stem:STEMF});parts.get(kk).g.push(clean(g))};
        try{flowerK(fk,0,0,0,v*977+13)}finally{CAP=null}
        e={parts:[...parts.values()].map(p=>({m:p.m,g:BGU.mergeGeometries(p.g,false),bare:p.stem})),list:[],lod:1};FLI.set(key,e)}
      return e}

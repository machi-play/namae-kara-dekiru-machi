    /* [plots] the flower plots read as planted: @@V@@
       A plot's plants keep their own random draws and are only gathered into its bed (inPlot); a plot with no bed stays plain lawn. The layout and every other stream are unchanged.
       A bed keeps short of a flight of steps that comes down onto the plot or leaves from it, of a broad flight's top, of a door that opens onto it, of the coping along a drop or the island's rim, and off a zoo's footpath */
    var PLB_;function plBeds(){if(PLB_)return PLB_;PLB_=new Map();
      const D4=[[1,0],[-1,0],[0,1],[0,-1]],at=(c,a,b)=>C[c.i+a]?.[c.j+b],F=mkFLS(),
        planted=c=>!!c.flw&&!c.fld&&!T.wfield&&(!!T.flk||!F.fk||F.clump.has(c))&&!(F.fk&&F.clump.has(c)&&nemoB()),
        /* how far from the plot's centre a bed may reach toward each side (D4 order) */
        reach=c=>{const ty=topY(c);return D4.map(([a,b])=>{let r=.45;
          LSTAIR.forEach(s=>{if(s.c.i+s.a===c.i&&s.c.j+s.b===c.j&&s.a===-a&&s.b===-b)r=Math.min(r,.5-Math.max(4,Math.ceil((topY(s.c)-ty)/.04))*.045-.04);if(s.c===c&&s.a===a&&s.b===b)r=Math.min(r,.3)});
          const n=at(c,a,b);if(!n||Math.abs(topY(n)-ty)>.01)r=Math.min(r,.36)/* the coping of a drop or of the island's rim */;if(n?.fst&&n.fst[0]===a&&n.fst[1]===b)r=Math.min(r,.3);if(n?.o?.k==='b'){const d=doorOf(n);if(d[0]===-a&&d[1]===-b)r=Math.min(r,.25)}return r})},
        /* a bed: centre (cx,cz) and half sizes (hx,hz) in the plot; the plants gather softly inside it (a plant meant for the plot's edge lands just inside the bed's) */
        bed=(cx,cz,hx,hz,m)=>({cx,cz,hx,hz,at:(dx,dz)=>[cx+(hx-m)*Math.tanh(dx/(hx-m)),cz+(hz-m)*Math.tanh(dz/(hz-m))]});
      let L=T.lay.all.filter(c=>planted(c)&&!ZPATH.some(z=>z.c===c));/*@pg*/
      /*@2*/{/* one plot in three keeps a bed (at least one); the others stay lawn */const h=c=>{let x=Math.imul(c.i,374761393)+Math.imul(c.j,668265263)^T.seed;x=Math.imul(x^x>>>13,1274126177);return(x^x>>>16)>>>0},
        K=new Set([...L].sort((a,b)=>h(a)-h(b)).filter((c,i)=>i%3===0));L.forEach(c=>PLB_.set(c,null));L=L.filter(c=>K.has(c))}/*@end*/
      L.forEach(c=>{const r=reach(c);let b=null;
        /*@1*/{/* one square bed, .62 across, centred where the plot allows */const ax=(hi,lo)=>{hi=Math.min(hi,.36);lo=Math.min(lo,.36);const w=Math.min(.62,hi+lo);return [Math.max(-lo+w/2,Math.min(hi-w/2,0)),w/2]},
          [cx,hx]=ax(r[0],r[1]),[cz,hz]=ax(r[2],r[3]);if(hx>=.17&&hz>=.17)b=bed(cx,cz,hx,hz,.085)}/*@end*/
        /*@2*/{/* one small round bed, the plants close together in it */const R=.2,cx=Math.max(-Math.min(r[1],.36)+R,Math.min(Math.min(r[0],.36)-R,0)),cz=Math.max(-Math.min(r[3],.36)+R,Math.min(Math.min(r[2],.36)-R,0));
          if(Math.abs(cx)<.17&&Math.abs(cz)<.17)b=bed(cx,cz,R,R,.07)}/*@end*/
        /*@34*/{/* one strip, .2 deep, along the plot's side on a street (else on a house): the 植え込み in front of a lot */
          const rd=n=>n&&(n.t==='road'||n.t==='bridge'),k=[0,1,2,3].filter(s=>rd(at(c,...D4[s])))[0]??[0,1,2,3].filter(s=>at(c,...D4[s])?.o?.k==='b')[0];
          if(k!==undefined&&r[k]>=.45){const [a,b2]=D4[k],p=a?[2,3]:[0,1],hi=Math.min(.42,r[p[0]]-.02),lo=Math.min(.42,r[p[1]]-.02),u=(hi-lo)/2,hu=(hi+lo)/2,dc=.45-.1;
            if(hu>=.22)b=a?bed(a*dc,u,.1,hu,.055):bed(u,b2*dc,hu,.1,.055)}}/*@end*/
        PLB_.set(c,b)});
      return PLB_}
    /* lays a plot's bed: true when the plot stays plain lawn (its plants are left out), false for every other cell */
    function plotBed(c,x0,ty,z0){/*@pv*/const B=plBeds();if(!B.has(c))return false;const b=B.get(c);if(!b)return true;
      const S=winter?'#d9d3cb':'#6f5241',X=x0+b.cx,Z=z0+b.cz;
      /*@2*/cyl(b.hx,b.hx,.018,20,X,ty-.01,Z,S,{},false);/*@end*/
      /*@3*/box(2*b.hx,.018,2*b.hz,X,ty-.01,Z,S,{},0,false);/*@end*/
      /*@14*/{/* the soil, sunk under the edging; the edging low, by the town's style: brick, granite kerb or timber sleepers (公園・前庭の花壇) */const t=.035,h=.045,n=T.pal.n,
        E=/石畳|港|黒壁|藍/.test(n)?'#bdb5a6':/パステル|緑|紫/.test(n)?'#9c7650':'#b4634c',w=2*b.hx,d=2*b.hz;
        box(w-2*t+.01,.018,d-2*t+.01,X,ty-.01,Z,S,{},0,false);
        box(w,h,t,X,ty,Z-b.hz+t/2,E,{},0,false);box(w,h,t,X,ty,Z+b.hz-t/2,E,{},0,false);
        box(t,h,d-2*t,X-b.hx+t/2,ty,Z,E,{},0,false);box(t,h,d-2*t,X+b.hx-t/2,ty,Z,E,{},0,false)}/*@end*/
      return false}

  /* [plots] a second 3×3 field of the town's own flower, apart from the first, as the separate fields of 国営ひたち海浜公園: only in a town named after a flower,
     on nine lots of lawn on one level (no house, landmark, path, pond, grave or paddy) at least one lot away from the first field, none of the lots round it a landmark's
     or a forecourt or open ground on another level (so no flight of steps comes to its edge), and a street or open lawn on its level along at least one side.
     As in the first field, a tree standing there moves to an open lot elsewhere, so the town keeps every tree. Site and new tree lots are picked by a hash of the
     town's seed, so every random draw above is unchanged; with no such site there is no second field */
  if(T.flk){const F1=all.filter(c=>c.fld);if(F1.length){const B1=F1[0].fld,ok=c=>!!c&&c.t==='grass'&&(!c.o||c.o.k==='t')&&!c.clear&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.fallc&&!c.rail&&!c.fore&&!c.fst&&!c.tana&&!c.lkp,
      hs=(i,j)=>{let h=Math.imul(i,374761393)+Math.imul(j,668265263)^Math.imul(T.seed|0,0x2f1e1d);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296},D=(a,b)=>Math.max(Math.abs(a.i-b.i),Math.abs(a.j-b.j));let best=null,bs=-1e9;
    all.forEach(c0=>{const S=[];for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)S.push(C[c0.i+a]?.[c0.j+b]);if(!S.every(c=>ok(c)&&c.e===c0.e)||F1.some(f=>D(f,c0)<3))return;
      let way=false;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){if(Math.max(Math.abs(a),Math.abs(b))<2)continue;const n=C[c0.i+a]?.[c0.j+b];if(!n)continue;
        if(n.o?.k==='lm'||n.fore||n.fst||n.lkp)return;if(Math.abs(a)===2&&Math.abs(b)===2)continue;if(n.t==='road'||n.t==='bridge'||n.t==='grass'&&n.e===c0.e&&(!n.o||n.o.k==='t'))way=true;else if(!isW(n)&&n.e!==c0.e)return}
      const sc=S.filter(c=>c.flw).length-1.5*S.filter(c=>c.o).length+hs(c0.i,c0.j);if(way&&sc>bs){bs=sc;best=S}});
    if(best){const c0=best[4],trees=best.filter(c=>c.o).map(c=>{const o=c.o;delete c.o;return o}),tc=c=>[-1,0,1].some(a=>[-1,0,1].some(b=>C[c.i+a]?.[c.j+b]?.o?.k==='t')),
        /* a lot near a house may lie on its doorstep, which the trees leave later on */hb=c=>[-2,-1,0,1,2].some(a=>[-2,-1,0,1,2].some(b=>C[c.i+a]?.[c.j+b]?.o?.k==='b')),
        /* a lot beside open ground on another level may become the top or the foot of a flight of steps, which keeps clear: not there */st=c=>[[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return n&&n.t==='grass'&&n.e!==c.e});
      best.forEach(c=>{c.fld=B1});
      const cand=all.filter(c=>c.t==='grass'&&!c.o&&!c.clear&&!c.fld&&!(T.ter==='山あい'&&c.e>=3)/* not into the mountain's own forest */&&D(c,c0)>2&&F1.every(f=>D(f,c)>1))
        .sort((a,b)=>st(a)-st(b)||hb(a)-hb(b)||Math.abs(a.e-c0.e)-Math.abs(b.e-c0.e)||tc(a)-tc(b)||hs(a.i,a.j)-hs(b.i,b.j));
      trees.forEach(o=>{const c=cand.find(c=>!c.o);if(c){c.o=o;delete c.flw}})}}}

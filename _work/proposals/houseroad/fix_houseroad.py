#!/usr/bin/env python3
"""[houseroad] 外構: houses that meet their street like lived-in homes instead of models set down on the lawn.

  python3 fix_houseroad.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_houseroad.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  玄関アプローチ: a line of paving slabs from every door that opens on to open ground to the street's pavement
               (over the town's own flights of steps where the way changes level)                      ref. 戸建ての玄関アプローチ（平板・飛び石）
  --variant 2  1 + 駐車場: beside a house that fronts a street, a concrete parking pad on the free plot next door with a parked car,
               the kerb dropped across it; one in three under a cantilever carport                       ref. 駐車場付き戸建て・片側支持カーポート
  --variant 3  2 + ブロック塀＋門柱: a low block wall (a white picket fence in the 洋風 palettes 港の白壁 / パステル横丁) along the
               front of each house that fronts a street, a gap at the door, a gate pillar with a letterbox and name plate   ref. ブロック塀と門柱 / picket fence
  --variant 4  2 + オープン外構: no wall, only a 機能門柱 (a slim post with letterbox, name plate and a small light) beside the door's way in
                                                                                                         ref. オープン外構の機能門柱
  --variant 5  自然な玄関アプローチ: 1's ways laid as in a garden: a short way as a few stepping stones of varied size set 千鳥 (staggered),
               a longer one as a narrow 真砂土 path between low concrete edgings, round the lawn's edges with rounded bends, joining a
               neighbour's path where it meets one; clear of the trees' trunks                          ref. 飛び石の千鳥打ち / 真砂土の園路と見切り
  --variant 6  飛び石の玄関アプローチ: every way as 5's stepping stones, set a stride apart (wider than 1's slabs); a way longer than two plots
               is not laid (the door keeps its steps on to the lawn); a way that comes up to a neighbour's stones joins their line   ref. 飛び石の千鳥打ち

Every replacement is exact-once. Nothing here draws from the town's random stream (the tufts keep their draws), so every town lays out as before.
"""
import argparse, os, sys

# the main ground loop: the plan is made just before it
A_LOOP = "    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);\n"
# grass tufts and the scattered flowers keep off the paving
A_TUFT = "for(let k=0;k<2;k++)cone(.03,.09,4,x0-.35+q()*.7,ty,z0-.35+q()*.7,shade(cc,.18))"
B_TUFT = "for(let k=0;k<2;k++){const tx=x0-.35+q()*.7,tz=z0-.35+q()*.7;if(!hrNo(tx,tz,.04))cone(.03,.09,4,tx,ty,tz,shade(cc,.18))}"
A_FLW = "else c.flw.forEach(([u,v,fc],k)=>{const [fx,fz]=inPlot(c,-.4+u*.8,-.4+v*.8);flower(x0+fx,ty,z0+fz,fc,c.i*31+c.j*17+k)})}"
# the same two after plots' variant 5 (fix_plots.py): the tufts keep out of one another and off the steps, and no flowers are scattered on the lawn
A_TUFT_P = "if(Math.hypot(tx-px,tz-pz)>=.06&&!onSteps(tx,tz,.03))cone(.03,.09,4,tx,ty,tz,shade(cc,.18))"
B_TUFT_P = "if(Math.hypot(tx-px,tz-pz)>=.06&&!onSteps(tx,tz,.03)&&!hrNo(tx,tz,.04))cone(.03,.09,4,tx,ty,tz,shade(cc,.18))"
B_FLW = "else c.flw.forEach(([u,v,fc],k)=>{const [fx,fz]=inPlot(c,-.4+u*.8,-.4+v*.8);if(!hrNo(x0+fx,z0+fz,.1))flower(x0+fx,ty,z0+fz,fc,c.i*31+c.j*17+k)})}"
# drawn after the flights of steps, before the zoo's footpath
A_BLD = "    function building(o,c,x0,ty,z0){"
B_BLD = A_BLD + "if(HRS.has(c)){x0+=HRS.get(c)[0];z0+=HRS.get(c)[1]}/* [houseroad] stands over beside its parking strip */"
A_DRAW = "    /* [zoo2] the zoo's footpath (ZPATH): paving stones .36 wide"

SUM = {1: '玄関アプローチ (paving slabs from the door to the pavement)',
       2: '玄関アプローチ and 駐車場 (a parking pad with a car next door, some under a carport)',
       3: '玄関アプローチ, 駐車場, and a low block wall or picket fence with a gate pillar (ブロック塀＋門柱)',
       4: '玄関アプローチ, 駐車場, and オープン外構 (only a 機能門柱 beside the way in)',
       5: '自然な玄関アプローチ (a few stepping stones for a short way, a narrow edged path of 真砂土 for a longer one)',
       6: '飛び石の玄関アプローチ (stepping stones a stride apart for every way up to two plots long)'}

PLAN_HEAD = r"""    /* [houseroad] 外構: %s. Planned here, before the ground is drawn, so the grass tufts and the scattered flowers keep off it (HRK: the footprints
       [x,z,half width,half length,turn]); drawn after the flights of steps. Nothing here draws from the town's random stream */
    const HRK=[],hrIn=(o,x,z,r)=>{const dx=x-o[0],dz=z-o[1],s=Math.sin(o[4]),k=Math.cos(o[4]);return Math.abs(dx*k-dz*s)<o[2]+r&&Math.abs(dx*s+dz*k)<o[3]+r},hrNo=(x,z,r)=>HRK.some(o=>hrIn(o,x,z,r)),
      hrNb=(c,a,b)=>C[c.i+a]?.[c.j+b],hrLv=(p,q)=>Math.abs(topY(p)-topY(q))<.05,hrCell=(x,z)=>C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],
      /* open ground a way may cross: lawn with nothing on it but trees (a stair notch's plot too: the notch itself is kept clear below); never water, a paddy, a flower field or a clump of its flowers,
         a landmark's ground or forecourt, or the mountain (a tunnel's hill is open ground: its portals are kept clear below) */
      hrFree=c=>!!c&&c.t==='grass'&&!isW(c)&&!c.wet&&!c.pond&&!c.bsn&&!c.grv&&!c.fld&&!c.fallc&&!c.rail&&!c.clear&&!c.fore&&!c.fst&&!c.tana&&!(c.flw&&mkFLS().clump?.has(c))&&!MSET.has(c)&&!(STAIRS.has(c)&&!notchOf(c))&&!ZPATH.some(z=>z.c===c)&&(!c.o||c.o.k==='t'),
      /* a street at that side with its pavement along that side (a straight street's pavements run along it; a crossroads has a footway on every side without a street) */
      hrPave=(r,a,b)=>!!r&&r.t==='road'&&!r.rail&&(r.dir==='x'||(r.dir==='i'?a===0:b===0));
"""

PLAN_ROUTE = r"""    /* 玄関アプローチ: a house whose door opens on to open ground gets a way from its door to the street's pavement: the cheapest way over open ground at the door's own level
       (1 a plot, a tree's plot .5 more, the plot at a flight's foot 2 more, a turn .3), on to another level only by one of the town's own flights of steps (3); it ends at a street's pavement
       or at the top of a flight down a stair notch to the street. No part of it lies on a flight's strip or its cheeks. */
    const HRW=[],HRG=[],HRT=[];
    {const D4=[[1,0],[-1,0],[0,1],[0,-1]],cen=c=>[WX(c.i)+.5,WX(c.j)+.5],fl=s=>{const n=hrNb(s.c,s.a,s.b);return {n,ns:Math.max(4,Math.ceil((topY(s.c)-topY(n))/.04)),W:s.zp?.354:.46,o:s.o||0/* moved along its face (where a fix moves it so) */}},
        LOW=new Set(LSTAIR.map(s=>fl(s).n)),
        /* what no slab may cover: each flight's strip with its cheeks, 1 cm round; a stair notch (a flight along the wall down to the street, in a strip cut out of the plot): the strip and the wall's coping (from .29 out) */
        NT=[...STAIRS.keys()].filter(c=>typeof c==='object'&&notchOf(c)&&!STAIRS.get(c).mid),
        /* a tunnel's hill: the band in front of each portal */
        TP=L.all.filter(c=>TUN.has(c)).flatMap(c=>D4.filter(([a,b])=>{const r=hrNb(c,a,b);return r&&r.t==='road'&&tunAt(r,-a,-b)}).map(([a,b])=>{const [x,z]=cen(c);return [x+a*.4,z+b*.4,a?.11:.51,a?.51:.11,0]})),
        KO=LSTAIR.map(s=>{const {ns,W,o}=fl(s),[x,z]=cen(s.c),d=ns*.045/2;return [x+s.a*(.5+d)+(s.b?o:0),z+s.b*(.5+d)+(s.a?o:0),s.a?d+.01:W/2+.045,s.a?W/2+.045:d+.01,0]}).concat(NT.map(c=>{const [a,b]=notchOf(c),[x,z]=cen(c);return [x+a*.395,z+b*.395,a?.115:.51,a?.51:.115,0]}),TP);
      L.all.forEach(h=>{if(h.o?.k!=='b')return;const [da,db]=doorOf(h),n0=hrNb(h,da,db);if(!n0)return;
        /* a door over a drop already has its own broad flight down: the way starts at its foot */
        const own=lsAt(h,da,db)?LSTAIR.find(s=>s.c===h&&s.a===da&&s.b===db):null;if(!hrFree(n0)||!own&&!hrLv(h,n0))return;
        const cost=new Map([[n0,0]]),prev=new Map(),dir=new Map([[n0,[da,db]]]),Q=[n0];let end=null;
        while(Q.length){let m=0;Q.forEach((u,k)=>{if(cost.get(u)<cost.get(Q[m]))m=k});const u=Q.splice(m,1)[0],cu=cost.get(u);
          const ex=D4.find(([a,b])=>{const r=hrNb(u,a,b);return hrPave(r,a,b)&&hrLv(r,u)})||NT.includes(u)&&!flight(u,...notchOf(u).slice(0,2),STAIRS.get(u)).skip&&notchOf(u).slice(0,2);if(ex){end=[u,ex];break}
          D4.forEach(([a,b])=>{const v=hrNb(u,a,b);if(!hrFree(v))return;let w,s=null;
            if(hrLv(u,v))w=1+(v.o?.5:0)+(LOW.has(v)?2:0);else{s=LSTAIR.find(e=>e.c===u&&e.a===a&&e.b===b||e.c===v&&e.a===-a&&e.b===-b);if(!s)return;w=3}
            const t=dir.get(u),c2=cu+w+(t[0]!==a||t[1]!==b?.3:0);if(cost.has(v)&&cost.get(v)<=c2)return;cost.set(v,c2);prev.set(v,[u,s]);dir.set(v,[a,b]);Q.push(v)})}
        if(!end)return;
        const cells=[];for(let v=end[0];v;v=prev.get(v)?.[0])cells.unshift({c:v,s:prev.get(v)?.[1]});
        const R=new Set(cells.map(e=>e.c));
"""

LAY_SLAB = r"""        /* 平板敷き: a line of paving slabs (.2 by .11, 5 cm of grass between) on the door's line while the way runs straight out, then through the plots' middles; at a flight the slabs stop
           short of its top step's edge and start again 3 cm past its foot. Each slab lies wholly inside the way's own plots at its level, 8 mm in from any other plot, clear of the slab
           before it; one that would not stays out. HRW: [x,z,half width,half length,turn,y] */
        /* do two turned rectangles overlap (m: the gap they must keep) */
        const hit=(A,B,m)=>{const ax=o=>[[Math.cos(o[4]),-Math.sin(o[4])],[Math.sin(o[4]),Math.cos(o[4])]],a=ax(A),b=ax(B),d=[B[0]-A[0],B[1]-A[1]],pr=(o,x,u)=>o[2]*Math.abs(x[0][0]*u[0]+x[0][1]*u[1])+o[3]*Math.abs(x[1][0]*u[0]+x[1][1]*u[1]);
          return [...a,...b].every(u=>Math.abs(d[0]*u[0]+d[1]*u[1])<pr(A,a,u)+pr(B,b,u)+m)};
        /* the door stands .48 of the way out along the front from its middle (as building() puts it); its own flight is on the plot's middle line */
        const [hx,hz]=cen(h),Lv=[-db,da],u0=own?0:-(da?h.o.b:h.o.a)*.48,P=[];let on=true,y=topY(n0),
          pts=[own?[hx+da*(.5+fl(own).ns*.045+.03),hz+db*(.5+fl(own).ns*.045+.03)]:[hx+da*.5+Lv[0]*u0,hz+db*.5+Lv[1]*u0]];
        cells.forEach((e,k)=>{const [x,z]=cen(e.c),nx=cells[k+1],mv=nx?[nx.c.i-e.c.i,nx.c.j-e.c.j]:end[1],s=nx?.s;
          if(!on)pts.push([x,z]);else if(s||mv[0]!==da||mv[1]!==db){if(!s)pts.push([x+Lv[0]*u0,z+Lv[1]*u0]);on=false}
          if(s){const g=fl(s).ns*.045+.03,up=s.c!==e.c;pts.push(up?[x+mv[0]*(.5-g),z+mv[1]*(.5-g)]:[x+mv[0]*.5,z+mv[1]*.5]);P.push({pts,y});
            pts=[up?[x+mv[0]*.5,z+mv[1]*.5]:[x+mv[0]*(.5+g),z+mv[1]*(.5+g)]];y=topY(nx.c)}
          else if(!nx){if(NT.includes(e.c)){/* down the notch's flight: to the wall's coping beside its top step */const {sg,uTop}=flight(e.c,mv[0],mv[1],STAIRS.get(e.c)),l=uTop-sg*.04;pts.push([x+mv[0]*.29+(mv[1]?l:0),z+mv[1]*.29+(mv[0]?l:0)])}
            else pts.push(on?[x+mv[0]*.5+Lv[0]*u0,z+mv[1]*.5+Lv[1]*u0]:[x+mv[0]*.5,z+mv[1]*.5])}});
        P.push({pts,y});
        /* a slab's edge kept 4 mm off the plots' edges, clear of the sides of the ground's blocks */
        const nud=(c,w)=>{const d=v=>v-WX(0)-Math.round(v-WX(0));let e=d(c-w);if(Math.abs(e)<.004)c+=.004-e;e=d(c+w);if(Math.abs(e)<.004)c-=.004+e;return c};
        const inside=o=>[[-1,-1],[-1,1],[1,-1],[1,1]].every(([p,q])=>{const lx=p*(o[2]+.008),lz=q*(o[3]+.008),c=hrCell(o[0]+lx*Math.cos(o[4])+lz*Math.sin(o[4]),o[1]-lx*Math.sin(o[4])+lz*Math.cos(o[4]));return R.has(c)&&Math.abs(topY(c)-o[5])<.01});
        P.forEach(({pts,y})=>{let s=.075;for(let k=0;k+1<pts.length;k++){const [x0,z0]=pts[k],[x1,z1]=pts[k+1],len=Math.hypot(x1-x0,z1-z0);if(len<1e-6)continue;const ry=Math.round(Math.atan2(x1-x0,z1-z0)/(Math.PI/2))*Math.PI/2/* slabs square to the plot, also on a slant */;
          for(;s<=len;s+=.16){const f=s/len,q=Math.abs(Math.sin(ry))>.5,o=[nud(x0+(x1-x0)*f,q?.055:.1),nud(z0+(z1-z0)*f,q?.1:.055),.1,.055,ry,y];if(inside(o)&&!KO.some(q=>hit(o,q,0))&&!HRW.some(q=>hit(o,q,.012))){HRW.push(o);HRK.push(o)}}s-=len}})
"""

LAY_NAT_HEAD = r"""        /* 自然な玄関アプローチ: as in a garden, not a dotted line. A short way (1.15 or less in all) is a few stepping stones (飛び石, 千鳥打ち: stones of varied size, each turned a little,
           to either side of the line in turn, a hand's width of grass between); a longer one is a narrow path of pale 真砂土 between low concrete edgings (見切り), with rounded bends.
           The way leaves the door from the foot of its steps on the door's line and meets each flight of the town's steps at the flight's middle; in between, each straight run keeps
           to the inside of its bends or, along a longer run, to the side of its plots that has a plot edge (a house, a street), so it goes round the open lawn instead of across it, and a long run sways gently (straight where a sway would not fit).
           A path that comes up to another house's way stops 2 cm short of its edging, so it reads as joining it. Everything stays inside the way's own plots at its level (4 mm in; 1.6 cm short of a flight's top step, 8 mm short of the pavement) (the house's own plot only in front of its door);
           a way that cannot be laid so is left out. It keeps clear of the trunks in its plots (12 cm more, as a tree may still step back from a house as it is drawn; a bush's
           22 cm); where one is found too near all the same when the ground is drawn, that house's way is left out (off). HRG: paths {O: centre line, y, h: the house, off};
           HRT: stones [x,z,half width,half length,turn,y,colour,the house] */
"""

# the way's plots to its lanes and centre lines (5 and 6)
LAY_CORE = r"""        const [hx,hz]=cen(h),Lv=[-db,da],u0=own?0:-(da?h.o.b:h.o.a)*.48,sd=h.o.apt?.5:Math.min((da?h.o.a:h.o.b)+.16,.495)/* where the door's steps end */,PC=[];
        const e0=sd>.486?.508:sd+.004;
        let pc={cs:[],E:own?[hx+da*(.5+fl(own).ns*.045+.03),hz+db*(.5+fl(own).ns*.045+.03)]:[hx+da*e0+Lv[0]*u0,hz+db*e0+Lv[1]*u0],d:[da,db],y:topY(n0),hm:!own};
        cells.forEach((e,k)=>{const [x,z]=cen(e.c),nx=cells[k+1],mv=nx?[nx.c.i-e.c.i,nx.c.j-e.c.j]:end[1],s=nx?.s;pc.cs.push({c:e.c,mv});
          if(s){const {ns,o}=fl(s),g=ns*.045+.03,up=s.c!==e.c,ox=mv[1]?o:0,oz=mv[0]?o:0/* the flight's middle line */;pc.X=up?[x+mv[0]*(.5-g)+ox,z+mv[1]*(.5-g)+oz]:[x+mv[0]*.484+ox,z+mv[1]*.484+oz];pc.fx=1;PC.push(pc);
            pc={cs:[],E:up?[x+mv[0]*.516+ox,z+mv[1]*.516+oz]:[x+mv[0]*(.5+g)+ox,z+mv[1]*(.5+g)+oz],d:mv,y:topY(nx.c)}}
          else if(!nx){if(NT.includes(e.c)){/* to the wall's coping beside the notch's top step */const {sg,uTop}=flight(e.c,mv[0],mv[1],STAIRS.get(e.c)),l=uTop-sg*.04;pc.X=[x+mv[0]*.27+(mv[1]?l:0),z+mv[1]*.27+(mv[0]?l:0)];pc.fx=1}
            else pc.X=[x+mv[0]*.492,z+mv[1]*.492];PC.push(pc)}});
        const hs=n=>{const v=Math.sin(n*12.9898+h.i*78.233+h.j*37.719)*43758.5453;return v-Math.floor(v)}/* a fixed hash: no draw from the random stream */,HW=.068/* the path's half width, edgings included */,
          /* the straight runs of a piece: [direction, its plots]; a plot where the way turns belongs to both runs */
          runs=p=>{const S=[{d:p.d,cs:[]}];p.cs.forEach(e=>{const g=S[S.length-1];g.cs.push(e.c);if(e.mv[0]!==g.d[0]||e.mv[1]!==g.d[1])S.push({d:e.mv,cs:[e.c]})});return S},
          /* the turning points for the runs' lanes (a run along x keeps its z, and the other way round); the first lane is the door's or the flight's, and so is the last where a flight or a notch ends it */
          way=(p,S,ln)=>{const W=[p.E];for(let j=0;j+1<S.length;j++){const q=S[j].d[0]?1:0,t=[0,0];t[q]=ln[j];t[1-q]=ln[j+1];W.push(t)}
            const q=S[S.length-1].d[0]?1:0,X=[...p.X];if(!p.fx)X[q]=ln[S.length-1];
            if(S.length===1&&Math.abs(X[q]-p.E[q])>.005){const d=S[0].d,L=Math.abs((X[0]-p.E[0])*d[0]+(X[1]-p.E[1])*d[1]),A=[p.E[0]+d[0]*L*.3,p.E[1]+d[1]*L*.3],B=[X[0]-d[0]*L*.3,X[1]-d[1]*L*.3];A[q]=p.E[q];B[q]=X[q];W.push(A,B)}
            W.push(X);return W},
          /* the centre line: each turn rounded (up to .2), a long straight run (bow) swaying 4 cm to either side about once a plot; points 2 cm apart */
          line=(W,bow)=>{const n=W.length,ds=(a,b)=>Math.hypot(b[0]-a[0],b[1]-a[1]),r=W.map((w,i)=>i&&i<n-1?Math.min(.2,.45*ds(W[i-1],w),.45*ds(w,W[i+1])):0),O=[];
            for(let i=0;i+1<n;i++){const a=W[i],b=W[i+1],L=ds(a,b);if(L<1e-6)continue;const ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L,s0=r[i],sl=L-r[i+1]-s0,m=Math.max(1,Math.ceil(sl/.02)),A=bow&&sl>.7?(hs(i)<.5?.04:-.04):0,wv=Math.max(1,Math.round(sl/1.1));
              for(let k=0;k<=m;k++){const t=k/m,s=s0+sl*t,o=A*Math.sin(Math.PI*wv*t);O.push([a[0]+ux*s-uz*o,a[1]+uz*s+ux*o])}
              if(r[i+1]){const c=W[i+2],L2=ds(b,c),p0=[b[0]-ux*r[i+1],b[1]-uz*r[i+1]],p2=[b[0]+(c[0]-b[0])/L2*r[i+1],b[1]+(c[1]-b[1])/L2*r[i+1]];
                for(let k=1;k<8;k++){const t=k/8,u=1-t;O.push([u*u*p0[0]+2*u*t*b[0]+t*t*p2[0],u*u*p0[1]+2*u*t*b[1]+t*t*p2[1]])}}}
            return O.filter((o,k)=>!k||Math.hypot(o[0]-O[k-1][0],o[1]-O[k-1][1])>1e-4)},
          len=O=>O.reduce((s,o,k)=>k?s+Math.hypot(o[0]-O[k-1][0],o[1]-O[k-1][1]):0,0),
          /* is a spot (x,z) with r round it on the way's own ground: its plots at its level (the house's own only for the piece from the door), off the flights and notches */
          TK=[...R].flatMap(c=>c.o?.k==='t'?c.o.tr.map(t=>[WX(c.i)+t.u,WX(c.j)+t.v,t.s<.86?.22:.12]):[]),tk=(x,z,r)=>!TK.some(([a,b,q])=>Math.hypot(a-x,b-z)<q+r),
          on=(p,x,z,r)=>[[r,0],[-r,0],[0,r],[0,-r]].every(([a,b])=>{const c=hrCell(x+a,z+b);return (R.has(c)||p.hm&&c===h)&&Math.abs(topY(c)-p.y)<.01})&&!KO.some(q=>hrIn(q,x,z,r));
        /* lanes for each piece: the free runs tried at .24 to their better side, in the middle, then at .24 to the other side */
        const LN=PC.map(p=>{const S=runs(p),n=S.length,opt=S.map((g,j)=>{const q=g.d[0]?1:0;if(j===0)return [p.E[q]];if(j===n-1&&p.fx)return [p.X[q]];const m=cen(g.cs[0])[q],
            sc=sg=>g.cs.reduce((s,c)=>{const v=hrNb(c,q?0:sg,q?sg:0);return s+(v&&!R.has(v)&&!hrFree(v)?.5:0)},0)+(j+1<n&&S[j+1].d[q]===sg?1:0)+(-S[j-1].d[q]===sg?1:0),
            b=sc(1)>=sc(-1)?1:-1;return sc(b)>0?[m+b*.24,m,m-b*.24]:[m,m+.2,m-.2]});
          let best=null;const pick=(j,ln)=>{if(best)return;if(j===n){const W=way(p,S,ln);/* each run goes forward, 6 cm at least */if(n>1&&S.some((g,i)=>(W[i+1][0]-W[i][0])*g.d[0]+(W[i+1][1]-W[i][1])*g.d[1]<.06))return;for(const bw of [1,0]){const O=line(W,bw);if(O.every(([x,z],k)=>{const k0=Math.max(0,k-1),k1=Math.min(O.length-1,k+1),tx=O[k1][0]-O[k0][0],tz=O[k1][1]-O[k0][1],l=Math.hypot(tx,tz)||1;
              return on(p,x,z,.004)&&on(p,x-tz/l*HW,z+tx/l*HW,.004)&&on(p,x+tz/l*HW,z-tx/l*HW,.004)&&tk(x,z,HW)})){best={S,ln,O};return}}return}opt[j].forEach(v=>pick(j+1,[...ln,v]))};pick(0,[]);return best});
        if(LN.some(b=>!b))return;
"""

# 飛び石 along each piece's centre line: (start of the loop over the pieces, the stride, a check before each stone)
STONES = (r"""for(;i<O.length-1&&a+Math.hypot(O[i][0]-O[i-1][0],O[i][1]-O[i-1][1])<s;i++)a+=Math.hypot(O[i][0]-O[i-1][0],O[i][1]-O[i-1][1]);
              const l=Math.hypot(O[i][0]-O[i-1][0],O[i][1]-O[i-1][1])||1,tx=(O[i][0]-O[i-1][0])/l,tz=(O[i][1]-O[i-1][1])/l,f=(s-a)/l,off=(n&1?.022:-.022)*(T<.3?0:1),
                x=O[i-1][0]+tx*f*l-tz*off,z=O[i-1][1]+tz*f*l+tx*off,w=.05+.014*hs(n*3+k),d=w*(.7+.18*hs(n*5+k+1)),r=Math.max(w,d);
""", r"""              if(on(p,x,z,r+.006)&&tk(x,z,r)&&!HRK.some(o=>Math.hypot(o[0]-x,o[1]-z)<o[2]+r+.012)){const o=[x,z,w,d,Math.atan2(tx,tz)+(hs(n*7+k+2)-.5)*.6,p.y,['#aea698','#a59d90','#b6aea1'][n%3],h];HRT.push(o);HRK.push([x,z,r,r,0])}
""", r"""              s+=%s;n++}})""")


def stones(loop, step, join=''):
    """the stepping stones' code: loop opens the pieces' loop, step is the distance to the next stone, join runs before each stone is laid"""
    return loop + STONES[0] + join + STONES[1] + STONES[2] % step


LAY_NAT = (LAY_NAT_HEAD + LAY_CORE + "        const OS=LN.map(b=>b.O);\n        if(OS.reduce((s,O)=>s+len(O),0)<=1.15){/* 飛び石 */" + stones(r"""PC.forEach((p,k)=>{const O=line(way(p,LN[k].S,LN[k].ln),0),T=len(O);let s=.07,n=0,a=0,i=1;
            while(s<T-.04){""", '.12+.035*hs(n*11+k+3)') + "}\n" + r"""        else{/* the path, up to 6 mm short of another way's edge where it comes up to one: cl(O,k,y) is how far the path's width at point k stays clear of the other ways */
          const cl=(O,k,y)=>{const j=Math.min(O.length-1,k+1),i=Math.max(0,k-1),l=Math.hypot(O[j][0]-O[i][0],O[j][1]-O[i][1])||1,nx=-(O[j][1]-O[i][1])/l*HW,nz=(O[j][0]-O[i][0])/l*HW,[x,z]=O[k];
            return Math.min(...[[x,z],[x+nx,z+nz],[x-nx,z-nz]].flatMap(([a,b])=>[...HRG.filter(g=>Math.abs(g.y-y)<.01).flatMap(g=>g.O.map(o=>Math.hypot(o[0]-a,o[1]-b)-HW)),...HRT.map(t=>Math.hypot(t[0]-a,t[1]-b)-Math.max(t[2],t[3]))]),9)};
          let stop=false;PC.forEach((p,k)=>{if(stop)return;let O=OS[k];const m=O.findIndex((o,k)=>cl(O,k,p.y)<.02);
            if(m>=0){stop=true;if(m>0){const c0=cl(O,m-1,p.y),t=(c0-.02)/Math.max(1e-6,c0-cl(O,m,p.y));O=[...O.slice(0,m),[O[m-1][0]+(O[m][0]-O[m-1][0])*t,O[m-1][1]+(O[m][1]-O[m-1][1])*t]]}else O=[]}
            if(O.length<6)return/* nothing shorter than 10 cm */;HRG.push({O,y:p.y,h});O.forEach(([x,z],k)=>{if(k%2===0)HRK.push([x,z,HW+.012,HW+.012,0])})})}
""")

LAY_ST = r"""        /* 飛び石の玄関アプローチ: every way is a line of stepping stones (飛び石, 千鳥打ち), the stones as in 5 (varied size, each turned a little, to either side of the line in turn)
           but a stride apart: .21 to .245 from middle to middle, so 10 to 17 cm of grass between stones about 9 cm long (1's slabs: .16 apart, 5 cm between).
           The line is laid as in 5 (from the foot of the door's steps, round the lawn's edges, meeting each flight at its middle), straight between rounded turns.
           A way longer than about two plots in all (2.3) is not laid: the door keeps only its steps on to the lawn. A way that comes within a stride (.3) of a neighbour's stones has
           reached their line and stops there, so neighbours share one line instead of running two side by side. HRT: stones [x,z,half width,half length,turn,y,colour,the house] */
""" + LAY_CORE + r"""        const SO=PC.map((p,k)=>line(way(p,LN[k].S,LN[k].ln),0));if(SO.reduce((s,O)=>s+len(O),0)>2.3)return;
        let met=false;""" + stones(r"""PC.forEach((p,k)=>{if(met)return;const O=SO[k],T=len(O);let s=.07,n=0,a=0,i=1;
            while(!met&&s<T-.04){""", '.21+.035*hs(n*11+k+3)', r"""              if(HRT.some(t=>t[7]!==h&&Math.abs(t[5]-p.y)<.01&&Math.hypot(t[0]-x,t[1]-z)<.3)){met=true;break}
""") + "\n"

ROUTE_END = "      })}\n"


PLAN_PARK = r"""    /* 駐車場付き戸建て: a house that fronts a street (not an apartment block) parks its car beside itself, in a strip of its own plot along the side away from its door. Where the strip would be
       too narrow for a car the house stands over toward its door's side, just so far that its eaves stay inside the plot; it does so only with open ground at its own level beside it on that
       side (no street, landmark or water), and only with ground at its own level on the strip's side (not a corner plot's side street). The strip: a concrete pad from 4 mm short of the pavement .45 back, the kerb dropped
       across it (切り下げ, not where a street lamp stands on that pavement or another way already crosses it); a car backed in on two pads in three, a cantilever carport over one in three.
       HRS: house -> [shift x, z, pad, where the strip starts along the front] */
    const HRS=new Map(),hrFront=h=>{if(h.o?.k!=='b'||h.o.apt)return null;const [a,b]=doorOf(h),r=hrNb(h,a,b);return hrPave(r,a,b)&&hrLv(h,r)&&r.dir!=='x'?r:null};
    L.all.forEach(h=>{const r=hrFront(h);if(!r)return;const [da,db]=doorOf(h),Lv=[-db,da],hw=da?h.o.b:h.o.a,sh=Math.max(0,hw-.285),p=hrNb(h,Lv[0],Lv[1]),m=hrNb(h,-Lv[0],-Lv[1]);
      if(sh>.42-hw||!p||isW(p)||p.t==='road'||!hrLv(h,p)||sh&&(!m||isW(m)||m.t==='road'||m.o?.k==='lm'||!hrLv(h,m))||(KC.get(r)||[]).some(k=>k.s===(r.dir==='i'?-db:-da)))return;
      const l0=hw-sh+.035,l1=.496,lc=(l0+l1)/2,v0=.046,v1=.496,vc=(v0+v1)/2,x=WX(h.i)+.5+Lv[0]*lc+da*vc,z=WX(h.j)+.5+Lv[1]*lc+db*vc;
      /* the street lamp stands at its plot's (-,-) corner, a little along its pavement */if(r.o?.k==='lamp'&&da+db>0&&Math.abs(-.4*(Lv[0]+Lv[1])-lc)<(l1-l0)/2+.12)return;
      const pad=[x,z,da?(v1-v0)/2:(l1-l0)/2,da?(l1-l0)/2:(v1-v0)/2,0,topY(h)];HRS.set(h,[-Lv[0]*sh,-Lv[1]*sh,pad,l0]);HRK.push(pad);
      const al=r.dir==='i',lw=al?WX(h.i)+.5+Lv[0]*lc-(WX(r.i)+.5):WX(h.j)+.5+Lv[1]*lc-(WX(r.j)+.5);if(!KC.has(r))KC.set(r,[]);KC.get(r).push({s:al?-db:-da,a0:lw-(l1-l0)/2,a1:lw+(l1-l0)/2,h:.012})});
"""

DRAW_HEAD = r"""    /* [houseroad] the 外構 planned before the ground (HRK) */
    yield;
"""

DRAW_WALK = r"""    /* the approach slabs: 3 mm into the ground, 12 mm above it; a slab that a tree's trunk now stands on (trees step back from houses as the ground is drawn) stays out */
    RVT=1;HRW.forEach(o=>{const c=hrCell(o[0],o[1]),tr=[c,...[[1,0],[-1,0],[0,1],[0,-1]].map(([a,b])=>hrNb(c,a,b))].flatMap(q=>q?.o?.k==='t'?q.o.tr.map(t=>[WX(q.i)+t.u,WX(q.j)+t.v]):[]);
      if(!tr.some(([x,z])=>hrIn(o,x,z,.06)))box(o[2]*2,.015,o[3]*2,o[0],o[5]-.003,o[1],'#d9d4c9',{},o[4],false)});RVT=0;
"""

DRAW_NAT_HEAD = r"""    /* the natural approaches: the paths' 真砂土 6 mm proud between edgings 12 mm proud, both 3 mm into the ground (the 真砂土 runs 8 mm short of the edgings' ends, under them at its sides);
       the stepping stones 11 mm proud, 4 mm into the ground. A strip along a centre line O from a to b across it, as one closed piece */
    {const rib=(O,a,b,y0,y1)=>{const n=O.length,V=[],N=O.map((o,k)=>{const p=O[Math.min(n-1,k+1)],q=O[Math.max(0,k-1)],l=Math.hypot(p[0]-q[0],p[1]-q[1])||1;return [-(p[1]-q[1])/l,(p[0]-q[0])/l]}),
        P=(k,o,y)=>new THREE.Vector3(O[k][0]+N[k][0]*o,y,O[k][1]+N[k][1]*o),
        F=(p,q,r,s,out)=>{const c=q.clone().sub(p).cross(r.clone().sub(p));V.push(...(c.dot(out)<0?[p,s,r,p,r,q]:[p,q,r,p,r,s]))},up=new THREE.Vector3(0,1,0);
      for(let k=0;k+1<n;k++){const s=new THREE.Vector3(N[k][0]+N[k+1][0],0,N[k][1]+N[k+1][1]);F(P(k,a,y1),P(k+1,a,y1),P(k+1,b,y1),P(k,b,y1),up);
        F(P(k,b,y1),P(k+1,b,y1),P(k+1,b,y0),P(k,b,y0),s);F(P(k,a,y1),P(k+1,a,y1),P(k+1,a,y0),P(k,a,y0),s.clone().negate())}
      [[0,1],[n-1,n-2]].forEach(([k,j])=>F(P(k,a,y1),P(k,b,y1),P(k,b,y0),P(k,a,y0),new THREE.Vector3(O[k][0]-O[j][0],0,O[k][1]-O[j][1])));
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(V.flatMap(v=>[v.x,v.y,v.z]),3));return g},
      cut=(O,d)=>[[0,1],[O.length-1,O.length-2]].reduce((Q,[k,j])=>{const l=Math.hypot(O[j][0]-O[k][0],O[j][1]-O[k][1]);Q[k]=[O[k][0]+(O[j][0]-O[k][0])*d/l,O[k][1]+(O[j][1]-O[k][1])*d/l];return Q},[...O]);
"""

# the plants drawn on the ground so far, and the stones laid out of their way (5 and 6)
DRAW_PL = r"""    /* the plants drawn on the ground so far (IN: the models' instances still to be made): a way that one of them stands too near after all is left out */
    const PL=[...IN.values()].filter(e=>PLANT.test(e.k)).flatMap(e=>e.list.map(m=>[m.elements[12],m.elements[14],/^bush/.test(e.k)?.2:.05])),off=new Set();
"""
DRAW_T_OFF = r"""HRT.forEach(t=>{if(PL.some(([a,b,r])=>Math.hypot(a-t[0],b-t[1])<Math.max(t[2],t[3])+r))off.add(t[7])});
"""
DRAW_T_SET = r"""HRT.forEach(t=>{t[8]=off.has(t[7])});
"""
DRAW_T = r"""HRT.forEach(([x,z,w,d,ry,y,c,,off])=>off||put(TR(new THREE.CylinderGeometry(1,1,.015,7).scale(w,1,d),x,y-.004+.0075,z,ry),c,{},false));"""

DRAW_NAT = (DRAW_NAT_HEAD + DRAW_PL + r"""    HRG.forEach(g=>{if(g.O.some(([x,z])=>PL.some(([a,b,r])=>Math.hypot(a-x,b-z)<.068+r)))off.add(g.h)});""" + DRAW_T_OFF + r"""    HRG.forEach(g=>{g.off=off.has(g.h)});""" + DRAW_T_SET
            + r"""    RVT=1;HRG.forEach(({O,y,off})=>{if(off)return;put(rib(O,-.068,-.056,y-.003,y+.012),'#7d776e',{},false);put(rib(O,.056,.068,y-.003,y+.012),'#7d776e',{},false);put(rib(cut(O,.008),-.062,.062,y-.003,y+.006),'#b39a70',{},false)});
      """ + DRAW_T + "RVT=0}\n")

DRAW_ST = (r"""    /* the stepping stones 11 mm proud, 4 mm into the ground */
    {""" + DRAW_PL.lstrip() + "    " + DRAW_T_OFF + "    " + DRAW_T_SET + "    RVT=1;" + DRAW_T + "RVT=0}\n")

DRAW_PARK = r"""    /* the parking pads (土間コンクリート), the cars (a parked car keeps its snow in winter), and the carports: two posts at the pad's outer corners (clear of the car's ends), a beam along them and a flat roof reaching
       back over the pad to 3 cm short of the house's wall, under its eaves */
    HRS.forEach(([,,o],h)=>{const [x,z,hx,hz,,y]=o,[da,db]=doorOf(h),Lv=[-db,da],w=da?hz:hx,q=h.o.ws%3;RVT=1;box(hx*2,.015,hz*2,x,y-.003,z,'#d3d0c8',{},0,false);RVT=0;
      const ks=['car_sedan','car_hatchback','car_stationwagon'],k=ks[Math.floor(h.o.ws/3)%3],car=q<2&&cloneM(k);
      if(car){car.scale.setScalar(fitS(k,.34));car.position.set(x+da*.02,y+.012,z+db*.02);car.rotation.y=Math.atan2(da,db);car.userData.rvCar=1;world.add(car)}
      if(q)return;const P=(l,v)=>[x+Lv[0]*l+da*v,z+Lv[1]*l+db*v],gy='#8f969c';
      [-.213,.213].forEach(v=>{const [px,pz]=P(w-.012,v);box(.022,.21,.022,px,y+.012,pz,gy)});{const [px,pz]=P(w-.012,0);box(da?.43:.03,.03,da?.03:.43,px,y+.205,pz,gy)}
      {const [px,pz]=P(-.003,0);box(da?.43:w*2+.004,.012,da?w*2+.004:.43,px,y+.235,pz,'#dfe5e8',{roughness:.4})}});
"""

DRAW_WALL = r"""    /* ブロック塀＋門柱: along the front of a house that fronts a street, 3 cm inside its plot, a low wall of concrete blocks under a coping (a white picket fence in the 洋風 palettes),
       a gap .38 wide at the door's steps, open where the car drives in, and on the house's side of the door's gap a rendered gate pillar (門柱) with a letterbox and a name plate on its street face.
       The wall stops 4 mm short of the plot's side */
    {const pk=['港の白壁','パステル横丁'].includes(T.pal.n);L.all.forEach(h=>{if(!hrFront(h))return;const [da,db]=doorOf(h),Lv=[-db,da],S=HRS.get(h),dl=(S?S[0]*Lv[0]+S[1]*Lv[1]:0)-(da?h.o.b:h.o.a)*.48,
        e=S?S[3]-.008:.496/* the wall's end at the parking strip */,x0=WX(h.i)+.5,z0=WX(h.j)+.5,y=topY(h),
        seg=(l0,l1,v,t,hh,c,dy)=>{const l=(l0+l1)/2;box(da?t:l1-l0,hh,da?l1-l0:t,x0+Lv[0]*l+da*v,y+dy,z0+Lv[1]*l+db*v,c,{},0,false)},g=dl+.215/* the pillar's middle */;
      /* [wall from, to, coping from, to]: the coping overhangs an open end by 4 mm, stops 2 mm short of the wall's end at the plot's side, and just runs into the pillar */
      [[-.496,dl-.19,-.494,dl-.186],[dl+.19,e,dl+.2,S?e+.004:e-.002]].forEach(([l0,l1,c0,c1])=>{if(pk){[.02,.06].forEach(dy=>seg(l0,l1,.45,.008,.012,'#fbfaf5',dy));for(let l=l0+.014;l<l1-.006;l+=.032)seg(l-.006,l+.006,.456,.004,.085,'#fbfaf5',-.005)}
        else{seg(l0,l1,.45,.04,.085,'#c9c6bf',-.005);seg(c0,c1,.45,.05,.012,'#b5b0a6',.08)}});
      seg(g-.03,g+.03,.45,.06,.138,'#e6dfd2',-.008);seg(g-.034,g+.034,.45,.066,.012,'#c9bfae',.13);seg(g-.018,g+.018,.4855,.012,.03,'#3a3d44',.06);seg(g-.016,g+.016,.481,.004,.012,'#f4efe4',.1)})}
"""

DRAW_POST = r"""    /* オープン外構: no wall; beside the way in to a house that fronts a street, on the house's side of its steps and 3 cm inside the plot, a 機能門柱: a slim aluminium post with a letterbox,
       a name plate and a small light at its top (lit after dark) */
    L.all.forEach(h=>{if(!hrFront(h))return;const [da,db]=doorOf(h),Lv=[-db,da],S=HRS.get(h),l=(S?S[0]*Lv[0]+S[1]*Lv[1]:0)-(da?h.o.b:h.o.a)*.48+.2,x0=WX(h.i)+.5,z0=WX(h.j)+.5,y=topY(h),
        B=(w,hh,t,v,dy,c,o={})=>box(da?t:w,hh,da?w:t,x0+Lv[0]*l+da*v,y+dy,z0+Lv[1]*l+db*v,c,o,0,false);
      B(.034,.16,.02,.46,-.005,'#5d6168');B(.026,.032,.012,.4755,.08,'#3a3d44');B(.024,.01,.004,.4715,.125,'#f4efe4');B(.026,.012,.016,.46,.155,lit?winLit:'#f3e7c4',lit?lampE:{})});
"""


DECL = '    const HRW=[],HRG=[],HRT=[];'


def route(v):
    """the way from each door, declaring only the arrays variant v's layout fills"""
    return PLAN_ROUTE.replace(DECL, {5: '    const HRG=[],HRT=[];', 6: '    const HRT=[];'}.get(v, '    const HRW=[];'))


def blocks(v):
    """the code for variant v: (plan inserted before the ground loop, drawing inserted before the zoo's footpath)"""
    plan = PLAN_HEAD % SUM[v] + route(v) + {5: LAY_NAT, 6: LAY_ST}.get(v, LAY_SLAB) + ROUTE_END + (PLAN_PARK if 2 <= v <= 4 else '')
    draw = DRAW_HEAD + {5: DRAW_NAT, 6: DRAW_ST}.get(v, DRAW_WALK) + (DRAW_PARK if 2 <= v <= 4 else '') + (DRAW_WALL if v == 3 else '') + (DRAW_POST if v == 4 else '')
    return plan, draw


def edits(v, page=()):
    """(anchor, replacement) pairs for variant v; page (the variants to offer, 0 = the app as it is): all of them in one file, chosen at build time by window.__HRV"""
    if page:
        g = lambda code, a, cond: code.replace(a, cond + a, 1) if code.count(a) == 1 else (_ for _ in ()).throw(SystemExit('page anchor ' + a[:40]))
        park = any(2 <= k <= 4 for k in page)
        plan = (PLAN_HEAD % 'the comparison page: every version, chosen by window.__HRV').replace('    const HRK=[]', '    const HRV=window.__HRV||0,HRK=[]', 1)
        lay = [(k, c) for k, c in ((5, LAY_NAT), (6, LAY_ST)) if k in page] + [(None, LAY_SLAB)] * any(1 <= k <= 4 for k in page)
        plan += g(PLAN_ROUTE, "    {const D4=", "    if(HRV)") + ''.join(('        ' if n == 0 else '        }else ') + ('if(HRV===%d){\n' % k if k else '{\n') + c for n, (k, c) in enumerate(lay)) + '        }\n' + ROUTE_END
        plan += g(PLAN_PARK, "    L.all.forEach(h=>{const r=hrFront(h)", "    if(HRV>=2&&HRV<=4)") if park else ''
        draw = DRAW_HEAD + (DRAW_NAT if 5 in page else DRAW_ST if 6 in page else '') + (DRAW_WALK if any(1 <= k <= 4 for k in page) else '')
        draw += DRAW_PARK + g(DRAW_WALL, "    {const pk=", "    if(HRV===3)") + g(DRAW_POST, "    L.all.forEach(h=>{if(!hrFront(h))", "    if(HRV===4)") if park else ''
    elif v == 0:
        return []
    else:
        plan, draw = blocks(v)
    return [(A_LOOP, plan + A_LOOP), (A_TUFT, B_TUFT), (A_FLW, B_FLW), (A_DRAW, draw + A_DRAW)] + ([(A_BLD, B_BLD)] if any(2 <= k <= 4 for k in page) or not page and 2 <= v <= 4 else [])


def plots(src):
    """has plots' variant 5 been applied to src (its lawn: tufts of its own, no scattered flowers)?"""
    return src.count(A_TUFT_P) == 1 and A_TUFT not in src and A_FLW not in src


def anchors(src):
    return [A_LOOP, A_TUFT_P, A_DRAW, A_BLD] if plots(src) else [A_LOOP, A_TUFT, A_FLW, A_DRAW, A_BLD]


def apply(src, reps):
    if plots(src):
        reps = [(A_TUFT_P, B_TUFT_P) if a == A_TUFT else (a, b) for a, b in reps if a != A_FLW]
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:80]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3, 4, 5, 6])
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [(x[:70], src.count(x)) for x in anchors(src) if src.count(x) != 1]
        if bad:
            raise SystemExit('check FAILED: %r' % bad)
        for v in (1, 2, 3, 4, 5, 6):
            apply(src, edits(v))
        print('check ok: every anchor found exactly once; variants 1-6 apply' + (' (on plots variant 5)' if plots(src) else ''))
        return
    if a.variant is None:
        raise SystemExit('give --variant N or --check')
    out = apply(src, edits(a.variant))
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print('wrote', a.out or a.src, 'variant', a.variant)


if __name__ == '__main__':
    main()

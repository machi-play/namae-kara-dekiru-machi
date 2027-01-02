#!/usr/bin/env python3
"""lmground: no pale slab under / in front of landmarks.

 * A landmark nobody drives to (torii, tower, park, castle ...) stands in the same ground as
   the plots round it (grass / sand / snow, same colour, tone and height), keeps its own paving,
   and gets a footpath from its way in to the street.
 * A landmark people drive to (city hall, hospital, school, stadium, onsen inn, zoo) gets an
   asphalt driveway (street asphalt, kerbed edges) from its own drive / gate to the street,
   with the street's kerb dropped where it crosses; a lamp post there stands aside.
 * The station (forecourt owned by station_access) is left exactly as it is.

usage:  python3 main_fix_lmground.py [--check] [--variant N] [--param] [--wheel-feet-only] [--tower-only] SRC [DST]
   --check     only verify every anchor occurs exactly once (nothing written)
   --variant   1 = driveway only (default), 2 = driveway + small car park on the forecourt
   --drive     the city hall's and hospital's drive: 0 = one driveway (default), 1 = kerbed loop + zebra, 2 = level loop + bollards, car park on its own cut
   --param     (test pages only) read the variant from window.__LGV at build time
   --way-out-only  apply only the props moved off the way out (the stadium's benches and hedge cubes, the new town's middle lamp)
   --wheel-feet-only  apply only the Ferris wheel base fix (independent of the variant)
   --tower-only       apply only the observation tower plaza fix (side beds, benches)
   (the group options can be combined; without any, every group plus the landmark grounds is applied)
DST defaults to SRC (in place).  Every replacement must match exactly once or nothing is written.
"""
import sys

HELPERS = r"""
    /* ---- landmark grounds: no pale slab under or in front of a landmark. One nobody drives to (a shrine gate, a tower, a garden ...) stands in the same ground as the plots round it
       (grass, sand or snow, the same colour and tone, at the same height), its own paving kept, with a footpath from its way in to the street;
       one people drive to (the city hall, the hospital, a school ...) gets a driveway in the street's own asphalt from its drive or gate to the street, the kerb dropped where it crosses.
       The station's forecourt is its own. r: the driveway's span across the front (local x, +z faces the street); pk: room for a small car park beside it on the forecourt;
       v0: where the footpath starts (from the centre toward the street), u/w/c: its centre, width and stone ---- */
    const LGV=__LGVEXPR__,HDV=__HDVEXPR__/* the city hall's and the hospital's drive layout: 0 = one driveway (as above); 1, 2 = the loop under the entrance canopy (see DRIVE) */,
      /* rs: the driveways (each with its own dropped kerb), wk: footpaths between them, ramp: each driveway rises in one even slope from the street's level to the forecourt's */
      HDL={hall:[{rs:[[-.42,-.24],[.08,.26]],wk:[[-.214,.054]],k:.011,ramp:1},{rs:[[-.42,-.24],[.08,.26],[.4,.88,.024/* the car park's own asphalt */]],wk:[[-.214,.054]],k:.011,ramp:1}],
        hospital:[{rs:[[-.66,-.48],[-.2,-.02],[.74,.92]],wk:[[-.454,-.226]],k:.011,ramp:1},{rs:[[-.66,-.48],[-.2,-.02],[.06,.66],[.74,.92]],wk:[[-.454,-.226]],k:.011,ramp:1}]},
      LMG={hall:HDV?HDL.hall[HDV-1]:{r:[-.24,.95],k:.011},hospital:HDV?HDL.hospital[HDV-1]:{r:[-.15,.96],k:.011},school:{r:[-.26,.26],pk:1},stadium:{w:.4,c:'#e9e5e1'/* a footpath in the plaza's own pale paving, the entrance's width (.3) and a little more; no driveway, so no car park either */},onsen:{r:[-.34,.34],pk:1,k:.043},zoo:{r:[-.3,.3],k:.041/* chosen: driveway only, no car park */},
        torii:{own:1/* the gate stands in the plain ground, no approach paved to it */},clock:{v0:.48,w:.26},light:{v0:.68,w:.2},mill:{own:1/* the windmill stands in the plain ground; its door is turned under the sails elsewhere */},wheel:{own:1/* the wheel stands in the plain ground, no path */},stage:{own:1/* so does the open-air stage */},fountain:{w:.36},library:{w:.36}/* plain ground round the plot, a 0.36 footpath from the front to the street (the forecourt itself is the landmark's own) */,park:{u:-.18,w:.42},
        newtown:{w:.36},temple:{w:.4,c:'#d2cabb'},castle:{w:.36,c:'#d2cabb'},arcade:{w:.5}/* the same: plain ground, one footpath to the street (temple and castle in a warmer stone) */,heart:{own:1/* the heart plaza stands in the plain ground, no path */}},
      lgRef=c=>c&&c.t==='plaza'?(c.o?.k==='lm'?c.o.ref:c.fref):null,LG=c=>{if(!LGV)return false;const r=lgRef(c);return !!(r&&r.lm!=='station')};"""

PREPASS = r"""/* landmark grounds: each landmark's way in (its footpath or driveway), the stretch of pavement it crosses, and the dropped kerbs of a driveway */
    const APR=[],KC=new Map();
    if(LGV){const seen=new Set();L.all.forEach(c=>{const R=c.o?.k==='lm'&&c.o.ref;if(!R||R.lm==='station'||seen.has(R))return;seen.add(R);
      const S=R.S||2,fo=faceOf(R.gi,R.gj,false,S),sp=LMG[R.lm]||{},f=fo.r,cf=Math.round(Math.cos(f)),sf=Math.round(Math.sin(f)),cx=WX(R.gi-1)+S/2,cz=WX(R.gj-1)+S/2,
        W=(u,v)=>[cx+u*cf+v*sf,cz-u*sf+v*cf],d=Math.max(1,fo.d||1),flat=d===1||!!fo.flat,vr=S/2+d-1,
        sp2=sp.rs?[Math.min(...sp.rs.map(q=>q[0])),Math.max(...sp.rs.map(q=>q[1]))]:sp.r?[sp.r[0],sp.r[1]]:[(sp.u||0)-(sp.w||.36)/2,(sp.u||0)+(sp.w||.36)/2];
      const a={R,fo,S,f,cf,sf,W,d,flat,vr,sp,sp2,y:topY(C[R.gi-1][R.gj-1])};APR.push(a);
      /* a lighthouse with a beach beside it keeps no paved way: it turns its door to the sea, over the beach */
      if(R.lm==='light'){const i0=R.gi-1,j0=R.gj-1,K=Array.from({length:S},(_,k)=>k),sd=[[0,0,1],[Math.PI/2,1,0],[-Math.PI/2,-1,0],[Math.PI,0,-1]],
          band=([r,di,dj],dd)=>K.map(k=>di?C[di>0?i0+S-1+dd:i0-dd]?.[j0+k]:C[i0+k]?.[dj>0?j0+S-1+dd:j0-dd]),
          beach=K.some(p=>K.some(q=>C[i0+p][j0+q].g0==='sand'))||sd.some(e=>[1,2].some(dd=>band(e,dd).some(q=>q&&q.t==='sand'))),
          walk=e=>band(e,1).every(q=>q&&!isW(q)&&q.e===C[i0][j0].e),
          sides=sd.map(e=>[e,[1,2,3,4].reduce((n,dd)=>n+band(e,dd).filter(q=>q&&q.t==='sea').length*(5-dd),0)]).filter(p=>p[1]>0).sort((p,q)=>q[1]-p[1]),
          sea=sides.find(p=>walk(p[0]));a.cliff=!!(beach&&sides.length&&!walk(sides[0][0]));
        /* the door opens onto level beach on the side most open to the sea; where the sea side is a drop straight into the water it takes the next such side, and failing that keeps its path to the street */
        if(beach&&sea){a.sea=sea[0][0];return}}
      if(!fo.d||sp.own||!flat)return;
      /* the crossing: the stretch of the near pavement the way in meets (no lamp post stands in it) */
      const p0=W(sp2[0]-.1,vr-.12),p1=W(sp2[1]+.1,vr+.25);a.box=[Math.min(p0[0],p1[0]),Math.max(p0[0],p1[0]),Math.min(p0[1],p1[1]),Math.max(p0[1],p1[1])];
      /* a driveway drops the kerb of each straight street cell it crosses */
      (sp.rs||(sp.r?[sp2]:[])).forEach(sp3=>{for(let k=0;k<S;k++){const [X,Z]=W(-S/2+k+.5,vr+.5),q=C[Math.floor(X+N/2)]?.[Math.floor(Z+N/2)];if(!q||q.t!=='road'||q.dir==='x'||(q.dir==='i')!==(sf===0))continue;
        const al=q.dir==='i',x0=WX(q.i)+.5,z0=WX(q.j)+.5,s=al?-cf:-sf,e=sp3.slice(0,2).map(u=>al?cx+u*cf-x0:cz-u*sf-z0);if(!KC.has(q))KC.set(q,[]);KC.get(q).push({s,a0:Math.min(...e)-.006,a1:Math.max(...e)+.006,h:sp.ramp?0:.012}/* the dropped kerb a little wider than the drive, so their ends lie in no common plane; under a ramped driveway it is cut right down, level with the street */)}})})}
    const lgBlock=(x,z)=>APR.some(a=>a.box&&x>a.box[0]&&x<a.box[1]&&z>a.box[2]&&z<a.box[3]);
    /* a pavement along a street cell, its kerb dropped (a low ramp-topped strip) where a driveway crosses */
    const lgPave=(c,al,s,x0,ty,z0)=>{const cs=(KC.get(c)||[]).filter(k=>k.s===s).map(k=>[Math.max(-.5,k.a0),Math.min(.5,k.a1),k.h??.012]).filter(k=>k[1]-k[0]>.02).sort((p,q)=>p[0]-q[0]),
        seg=(a,b,h,col)=>{if(b-a<.004)return;const m=(a+b)/2;box(al?b-a:.13,h,al?.13:b-a,x0+(al?m:s*.435),ty,z0+(al?s*.435:m),col,{},0,false)};
      let p=-.5;cs.forEach(([a,b,h])=>{a=Math.max(a,p);if(b<=a)return;seg(p,a,.035,'#dcdcd8');if(h)seg(a,b,h,'#d2d2cd');p=b});seg(p,.5,.035,'#dcdcd8')};
    /* the way in itself, drawn with its landmark */
    const lgSea=R=>{const a=APR.find(a=>a.R===R);return a&&a.sea!==undefined?{r:a.sea,d:0}:null};
    const lgDraw=R=>{const a=APR.find(a=>a.R===R);if(!a||a.sp.own||a.sea!==undefined||!a.fo.d)return;const {S,W,vr,flat,sp,sp2,y}=a,
        B2=(u0,u1,v0,v1,h,col,dy=0,sk=dy?0:.003/* a slab is sunk a little into the ground, so its underside lies in no other's plane; kerbs deeper still, their ends tucked 3 mm into the landmark's ground and the pavement so no grass shows between */)=>{if(u1-u0<.002||v1-v0<.002)return;const [X,Z]=W((u0+u1)/2,(v0+v1)/2);box(u1-u0,h+sk,v1-v0,X,y+dy-sk,Z,col,{},a.f,false)},vEnd=flat?vr+.04:S/2;
      if(sp.rs){if(!flat)return;/* the loop's driveways: each a ramp of the street's asphalt in one even slope, from the forecourt's drive (.024 up) down to 2 mm above the street, ending at the dropped kerb
           (where there is no forecourt cell the ramp runs on over the cut pavement); kerbed along both sides across a forecourt cell; footpaths between them */
        const asph=capC({t:'road'}),kb='#e4e2dc',fore=vr>S/2+.5,low=.006,ve=S/2-.016,va=ve-.014,vb=vr+.134/* 4 mm onto the street, so its end lies in no plane of the pavement's */,L=vb-va,T=.03,kz=sp.k||.003;
        sp.rs.forEach(([u0,u1,top=.026])=>{const sl=(top-low)/(vb-ve),ha=top+sl*(ve-va),th=Math.atan2(ha-low,L);const [X,Z]=W((u0+u1)/2,(va+vb)/2);box(u1-u0+.012,T,L/Math.cos(th),X,y+(ha+low)/2-T/2/Math.cos(th)-T/2,Z,asph,{},a.f,false,th);
          if(fore){B2(u0-.024,u0,S/2-kz,vr+.003,.036,kb,0,.006);B2(u1,u1+.024,S/2-kz,vr+.003,.036,kb,0,.006)}});
        (sp.wk||[]).forEach(([w0,w1])=>B2(w0,w1,S/2-.06,vEnd,.012,'#dedad2'));return}
      if(!sp.r){/* a footpath of paving stones from the way in to the street's pavement */
        B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,.012,sp.c||'#dedad2');return}
      /* a driveway: the street's asphalt from under the landmark's own drive or gate to the dropped kerb, kerbed along both sides across the forecourt */
      const asph=capC({t:'road'}),kb='#e4e2dc',fore=flat&&vr>S/2+.5;B2(sp2[0],sp2[1],S/2-.06,vEnd,.004,asph);
      let pk=null;if(LGV===2&&sp.pk&&fore){const L0=sp2[0]+S/2,R0=S/2-sp2[1];pk=R0>=L0?[sp2[1],S/2-.06,1]:[-S/2+.06,sp2[0],-1];if(pk[1]-pk[0]<.34)pk=null}
      const pv0=S/2+.1,pv1=vr-.08,kz=sp.k||.003/* a kerb starts 3 mm under the landmark's own forecourt, wherever that ends */;
      [[sp2[0]-.024,sp2[0],-1],[sp2[1],sp2[1]+.024,1]].forEach(([u0,u1,e])=>{if(!fore)return;if(pk&&pk[2]===e){B2(u0,u1,S/2-kz,pv0,.024,kb,0,.006);B2(u0,u1,pv1,vr+.003,.024,kb,0,.006)}else B2(u0,u1,S/2-kz,vr+.003,.024,kb,0,.006)});
      if(pk){/* a small car park beside the drive: marked bays, a few parked cars, a kerb round the outside */
        const [q0,q1,e]=pk,inn=e>0?q0:q1,out=e>0?q1:q0,lo=Math.min(inn,out),hi=Math.max(inn,out);B2(lo,hi,pv0,pv1,.004,asph);
        const k0=e>0?inn+.024:lo-.024,k1=e>0?hi+.024:inn-.024;B2(k0,k1,pv0-.024,pv0,.024,kb,0,.006);B2(k0,k1,pv1,pv1+.024,.024,kb,0,.006);if(e>0)B2(hi,hi+.024,pv0,pv1,.024,kb,0,.006);else B2(lo-.024,lo,pv0,pv1,.024,kb,0,.006);
        const n=Math.max(2,Math.floor((pv1-pv0)/.15)),bw=(pv1-pv0)/n,cs=['#e0453c','#3a78d6','#f4f4f4','#2b2f36','#c9ced4','#e8b84a'],hq=hash(R.lm+R.gi*31+R.gj);
        for(let i=0;i<=n;i++){const v=pv0+i*bw,u0=out-e*.25,u1=out-e*.02;B2(Math.min(u0,u1),Math.max(u0,u1),v-.004,v+.004,.004,'#f4f4f4',.004)}
        for(let i=0;i<n;i++){if((hq>>i)%3===0)continue;const v=pv0+(i+.5)*bw,uc=out-e*.14,col=cs[(hq+i*7)%cs.length];
          B2(uc-.1,uc+.1,v-.052,v+.052,.04,col,.016);B2(uc-.045-e*.01,uc+.045-e*.01,v-.046,v+.046,.034,'#2d3a48',.056);B2(uc-.05-e*.01,uc+.05-e*.01,v-.047,v+.047,.006,col,.09);
          [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([p,q])=>B2(uc+p*.065-.018,uc+p*.065+.018,v+q*.05-.006,v+q*.05+.006,.032,'#222428',.004))}}};
    """

# the Ferris wheel's base: its legs splay out along the wheel's plane (turned 45 degrees), so two of the four feet fell beyond the ends of the 1.6 x 0.9 slab and hung in the air.
# The slab is widened to 1.6 x 1.6 (same stone, same height): every foot (at most 0.735 out along either axis, 0.042 radius) stands on it with 2 cm to spare.
# Independent of the variant: a defect in main as it is; apply alone with --wheel-feet-only.
WHEEL_FEET = [
    ("box(1.6,.1,.9,x,y,z,'#b9ae9c');const R=1.06,",
     "box(1.6,.1,1.6,x,y,z,'#b9ae9c')/* wide enough for all four feet of the splayed legs */;const R=1.06,"),
]

# the observation tower's plaza: the hedge that runs from each corner bed along the plaza's side stood on the paving; it now stands in a raised bed
# of the same stone kerb and soil, butting onto the corner bed so the bed runs on round the L; the two benches move out beside these beds (from 0.5 to 0.65 off the axis),
# facing the tower, clear of its base and leg footings (0.19), the lamps, the cherry trunks and the bed kerbs. Independent of the variant: apply alone with --tower-only.
TOWER = [
    ("const m=hedgeM(.4,.075,.085,true);m.position.set(a*.86,.064,b*.5);",
     "B(.13,.053,.5,'#d0c9bd',a*.86,.057,b*.5);B(.1,.043,.47,winter?'#eef2f6':'#7a5a40',a*.86,.069,b*.5,{},false)/* the side bed, butting onto the corner bed; its kerb and soil start a little lower than the paving's and the corner bed's, so no underside shares their plane */;const m=hedgeM(.4,.075,.085,true);m.position.set(a*.86,.11,b*.5);"),
    ("bench(-.5,.42,Math.PI/2);bench(.5,.42,-Math.PI/2);",
     "bench(-.65,.43,Math.PI/2);bench(.65,.43,-Math.PI/2)/* beside the side beds, facing the tower; its feet clear of the paving's joint lines */;"),
]


# ---- DRIVE: the city hall's and the hospital's drive, after Japanese examples (a 市庁舎 with a porte-cochère, a 病院 with a ロータリー and a separate 救急入口) ----
# 1 and 2 share the loop: in on the left, along the door under a deeper canopy (the car's near side to the door, as cars keep left), out on the right,
# each way with its own dropped kerb (入口 / 出口); a raised island between them carries the footpath from the street to the door.
#   1 kerbed: the door's apron is a kerb step up from the drive, the walk crosses the drive on a zebra; the car park opens off the out lane (two cuts; the hospital's ambulance lane a third).
#   2 level: drive and apron flush, in granite setts, a row of bollards between them (barrier-free, as at newer hospitals); the car park has its own cut and a bed between it and the loop.
# The hospital's ambulance lane runs in from its own cut at the far right, straight to a 救急入口 at the right end of the outpatient wing, kept apart from the car park by a kerb.
# Forecourt props moved or trimmed (see the report): the canopies, the hall's fountain, lamps and a hedge, the hospital's beds, front hedge, tree, benches, lamps and sign pillar.
DRIVE_HALL_OLD_START = "          /* ---- entrance: porte-cochère, a canopy on two square columns over the glass doors, the name on its fascia ---- */\n"
DRIVE_HALL_OLD_END = "          path('#e3dfd6',.5)}"
DRIVE_HALL_NEW = r"""          else{/* [drive] the loop under a deeper porte-cochère */const o=HDO,CW=.56,CD=.52,CH=.3,LZ0=Z1+.23,LZ1=Z1+.435,E0=-.42,E1=-.24,F0=.08,F1=.26,AT=o===2?.026:.035,LM=(LZ0+LZ1)/2,
              /* every slab here starts below the paving (.02) at its own depth, and the drive's top (.026) clears the paving joints, so no two faces share a plane */
              ad=(x0,x1,z0,z1)=>B(x1-x0,.018,z1-z0,'#8d9096',(x0+x1)/2,.008,(z0+z1)/2,{roughness:.9},false),cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026},
              bol=(px,pz,py)=>{CY(.011,.012,.05,8,'#5d636b',px,py,pz);CY(.0125,.0125,.008,8,'#e8c34a',px,py+.034,pz)};
            /* the door's apron: a kerb step up from the drive (1), or flush with it (2); it runs on left to the plaza */
            B(.76,AT-.004,LZ0-Z1,'#ecebe6',-.09,.004,(Z1+LZ0)/2);
            /* the canopy now spans the drive lane; its two columns stand on the island beyond it */
            B(CW,.035,CD,'#f6f6f3',EX,CH,Z1+CD/2);B(CW+.012,.1,.03,'#fbfbf9',EX,CH-.045,Z1+CD-.008);[-1,1].forEach(e=>B(.05,CH-.065,.05,'#f9f9f7',EX+e*.11,.02,Z1+CD-.05));
            if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(EX,CH-.03,LM);sp.scale.setScalar(.34);g.add(sp)}
            doors(EX,Z1,EW,.2);fasciaLetters(EX,CH+.005,Z1+CD+.007,.056,'#4a3828');
            /* the lane along the door: asphalt with a zebra from the island to the door (1), or granite setts level with the apron behind bollards (2) */
            if(o===2){B(F1-E0,.02,LZ1-LZ0,'#cdc4b4',(E0+F1)/2,.006,LM,{roughness:.9},false);for(let q=E0+.04;q<F1-.01;q+=.04)B(.003,.0008,LZ1-LZ0-.01,'#b9af9e',q,.026,LM,{},false);[-.4,-.3,-.2,.04,.14,.24].forEach(px=>bol(px,LZ0-.015,AT))}
            else{ad(E0,F1,LZ0,LZ1);for(let q=-.16;q<.03;q+=.045)B(.022,.0012,LZ1-LZ0-.03,'#f4f4f4',q,.026,LM,{},false);bol(-.45,LZ0-.02,AT);bol(.275,LZ0-.02,AT)}
            /* in (left) and out (right), each to its own dropped kerb; a kerb along the plaza */
            ad(E0,E1+.01,LZ1,.984);ad(F0-.01,F1,LZ1,.984);B(.024,.052,.978-LZ0,kerb,E0-.006,-.012,(LZ0+.978)/2);
            /* the island: a raised walk from the street to the door, its lamps */
            B(F0-E1,.041,.978-LZ1,'#e2ded5',(E1+F0)/2,-.006,(LZ1+.978)/2);
            glamp(-.215,.36,.035);glamp(.055,.78,.035);
            /* car park beside the wing: off the out lane (1, its front closed by a hedged planter), or on its own in/out cut behind a hedged bed (2) */
            {const PX0=.32,PX1=.95,PZ0=-.31;asph(PX0,PX1,PZ0,.99);bays(PX0+.02,PX1-.02,PZ0+.01,PZ0+.37,4,['#e0453c','#3a78d6','#f4f4f4','']);planterHedge(PX0-.02,PX1-.01,WZ1+.06,.07);
              if(o===2){B(.068,.058,1.288,kerb,.29,-.008,.334);B(.044,.008,1.28,grass,.29,.05,.34,{},false);const m=hedgeM(1.2,.05,.036);m.rotation.y=Math.PI/2;m.position.set(.29,.054,.36);g.add(m)}
              else{ad(F1,PX0,PZ0,.984);planterHedge(.34,.93,.935,.07)}}
            /* the plaza left of the drive: the fountain a little further left, the lamps that stood on the old drive's edge now on the island */
            {const fx=-.64;fountain(fx,.3,.14);ptree(-.84,-.095);ptree(-.84,.7);planterHedge(-.92,-.56,.9);planterHedge(-.935,-.5,Z1+.08);
              bench(-.6,.6,Math.PI);bench(-.58,-.08,0);glamp(-.93,.32);glamp(.95,.62)}
            /* people, and a car setting down under the canopy */
            person(EX-.04,.42,'#e07a5f',.8,Math.PI,.035);person(-.5,.75,'#3d78b0',.8,.4);person(EX+.06,Z1+.1,'#d9a14a',.78,Math.PI,AT);person(.5,.5,'#7a8a9a',.78,-.6,.024);
            cr(.15,LM,Math.PI/2,'#2f3a4a')}}"""

def drive_edits(hdv):
    h0 = "else if(k==='hall'||k==='hospital'){"
    return [
      (h0, h0 + "const HDO=" + hdv + "/* [drive] 0: as before; 1, 2: the loop (see DRIVE) */;"),
      # hall: the old porte-cochère, drive, car park, forecourt and people stay as they were for 0; 1 and 2 draw the loop
      (DRIVE_HALL_OLD_START, "          if(!HDO){" + DRIVE_HALL_OLD_START.lstrip(' ')),
      (DRIVE_HALL_OLD_END, DRIVE_HALL_OLD_END + "\n" + DRIVE_HALL_NEW),
      # hospital
      ("{const cz0=tf,cz1=tf+.36;B(.5,.045,cz1-cz0,slab,-.42,.29,(cz0+cz1)/2);B(.5,.012,cz1-cz0-.02,'#e3e7ea',-.42,.282,(cz0+cz1)/2,{},false);[-.62,-.22].forEach(px=>B(.045,.27,.045,slab,px,.02,cz1-.04));\n            if(lit)[-.5,-.34].forEach(px=>",
       "{/* [drive] 1, 2: deeper and wider, over the drive lane; its columns on the island */const cz0=tf,cz1=tf+(HDO?.42:.36),cw=HDO?.72:.5,ccx=HDO?-.36:-.42;B(cw,.045,cz1-cz0,slab,ccx,.29,(cz0+cz1)/2);B(cw,.012,cz1-cz0-.02,'#e3e7ea',ccx,.282,(cz0+cz1)/2,{},false);(HDO?[-.455,-.225]:[-.62,-.22]).forEach(px=>B(.045,.27,.045,slab,px,.02,cz1-.04));\n            if(lit)(HDO?[-.56,-.36,-.16]:[-.5,-.34]).forEach(px=>"),
      ("B(.98,.006,.36,'#b3b5b8',-.36,.02,tf+.2,{roughness:.9},false);B(.26,.006,.62,'#b3b5b8',-.02,.02,tf+.66,{roughness:.9},false);",
       "if(!HDO){B(.98,.006,.36,'#b3b5b8',-.36,.02,tf+.2,{roughness:.9},false);B(.26,.006,.62,'#b3b5b8',-.02,.02,tf+.66,{roughness:.9},false)}" + HOSP_LOOP + ";"),
      ("const PX0=.14,PX1=.96,PZ0=-.2,PZ1=.96;B(PX1-PX0,",
       "if(!HDO){const PX0=.14,PX1=.96,PZ0=-.2,PZ1=.96;B(PX1-PX0,"),
      ("B(.3,.003,.34,'#e8c34a',.78,.027,.02,{},false);B(.26,.004,.3,asph,.78,.028,.02,{},false);",
       "B(.3,.003,.34,'#e8c34a',.78,.027,.02,{},false);B(.26,.004,.3,asph,.78,.028,.02,{},false)}" + HOSP_PARK + ";"),
      ("amb.position.set(.78,0,.02);amb.rotation.y=Math.PI;",
       "if(HDO)amb.position.set(.83,.026,-.08)/* [drive] in its own bay at the 救急入口, nose to the street */;else{amb.position.set(.78,0,.02);amb.rotation.y=Math.PI}"),
      ("plant(-.95,-.6,.3,.52,1);plant(-.95,-.75,.6,.91,0);plant(-.5,-.22,.62,.82,1);box(-.95,-.25,.97);\n          ptree(-.36,.97,T.season==='春'?'#f38db3':null,1);\n          bench(-.42,.55,0);bench(-.62,.81,Math.PI/2);\n          lampP(-.5,.38);lampP(-.92,.2);lampP(.12,.62);",
       "if(!HDO){plant(-.95,-.6,.3,.52,1);plant(-.95,-.75,.6,.91,0);plant(-.5,-.22,.62,.82,1);box(-.95,-.25,.97);\n          ptree(-.36,.97,T.season==='春'?'#f38db3':null,1);\n          bench(-.42,.55,0);bench(-.62,.81,Math.PI/2);\n          lampP(-.5,.38);lampP(-.92,.2);lampP(.12,.62)}\n"
       "          else{/* [drive] the garden left of the in lane, trimmed to clear it; the middle bed moves into the garden, the tree, a lamp and a bench onto the island */\n"
       "            plant(-.95,-.7,.3,.52,1);plant(-.95,-.75,.6,.91,0);plant(-.95,-.72,-.08,.2,1);box(-.95,-.7,.97);ptree(-.27,.86,T.season==='春'?'#f38db3':null,1);\n"
       "            bench(-.82,.56,0);bench(-.72,.8,Math.PI/2);bench(-.3,.36,Math.PI/2);lampP(-.455,.55);lampP(-.92,.25);lampP(.72,.5)}"),
      ("{B(.07,.3,.05,'#ffffff',.2,.02,.9);B(.04,.012,.052,'#22a35f',.2,.25,.9,{},false);B(.012,.04,.052,'#22a35f',.2,.236,.9,{},false);const ps=sign('病院','#ffffff','#2a9d84',.066,.03);ps.position.set(.2,.17,.926)}",
       "{const sx=HDO?-.42:.2/* [drive] on the island's front */;B(.07,.3,.05,'#ffffff',sx,.02,.9);B(.04,.012,.052,'#22a35f',sx,.25,.9,{},false);B(.012,.04,.052,'#22a35f',sx,.236,.9,{},false);const ps=sign('病院','#ffffff','#2a9d84',.066,.03);ps.position.set(sx,.17,.926)}"),
    ]

HOSP_LOOP = r"""else{/* [drive] the ロータリー: in on the left, along the door under the canopy, out on the right; the island between carries the walk, a bus and taxi stop */
            const o=HDO,LZ0=-.13,LZ1=.08,E0=-.66,E1=-.48,F0=-.2,F1=-.02,AT=o===2?.026:.035,LM=(LZ0+LZ1)/2,kb='#dedad2',ad=(x0,x1,z0,z1)=>B(x1-x0,.018,z1-z0,asph,(x0+x1)/2,.008,(z0+z1)/2,{roughness:.9},false),cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026},
              bol=(px,pz,py)=>{CYL(.011,.012,.05,'#5d636b',px,py,pz);CYL(.0125,.0125,.008,'#e8c34a',px,py+.034,pz)};
            B(.72,AT-.004,LZ0-tf,'#ecebe6',-.36,.004,(tf+LZ0)/2);
            if(o===2){B(F1-E0,.02,LZ1-LZ0,'#cdc4b4',(E0+F1)/2,.006,LM,{roughness:.9},false);for(let q=E0+.04;q<F1-.01;q+=.04)B(.003,.0008,LZ1-LZ0-.01,'#b9af9e',q,.026,LM,{},false);[-.68,-.58,-.27,-.16,-.06].forEach(px=>bol(px,LZ0-.015,AT))}
            else{ad(E0,F1,LZ0,LZ1);for(let q=-.4;q<-.23;q+=.04)B(.022,.0012,LZ1-LZ0-.03,'#f4f4f4',q,.026,LM,{},false);bol(-.7,LZ0-.02,AT);bol(-.01,LZ0-.02,AT)}
            ad(E0,E1+.01,LZ1,.984);ad(F0-.01,F1,LZ1,.984);B(.024,.052,.978-LZ0,kb,E0-.006,-.012,(LZ0+.978)/2);
            B(F0-E1,.041,.978-LZ1,'#e4e0d7',(E1+F0)/2,-.006,(LZ1+.978)/2);
            /* bus and taxi stop on the island, facing the out lane; a taxi setting down at the door */
            CYL(.005,.005,.26,'#9aa0a8',-.225,.035,.2);{const s1=sign('バス','#2a6fd6','#ffffff',.06,.03);s1.position.set(-.219,.27,.2);s1.rotation.y=Math.PI/2;const s2=sign('タクシー','#ffffff','#2b2f36',.07,.022);s2.position.set(-.219,.232,.2);s2.rotation.y=Math.PI/2}
            cr(-.12,LM,Math.PI/2,'#f2c230');B(.03,.016,.022,'#ffffff',-.12,.13,LM,{},false)}"""

HOSP_PARK = r"""else{/* [drive] car park between the loop and the ambulance lane: off the out lane (1, its front closed by a hedged planter) or on its own cut behind a kerb (2) */
            const o=HDO,P0=o===2?.02:-.02,P1=.7,kb='#dedad2',cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026};B(P1-P0,.018,1.184,asph,(P0+P1)/2,.008,.392,{roughness:.9},false);if(o===2)B(.048,.062,1.172,kb,0,-.012,.386);
            {const n=5,w=(P1-P0-.04)/n,x0=P0+.02;[[-.19,.03,Math.PI,['#f2f2f2','#d9433b','','#2b2f36','#c9ced4']],[.24,.46,0,['','#9aa3ad','#f2f2f2','#3f6fb5','']]].forEach(([z0,z1,ry,cols])=>{
              for(let u=0;u<=n;u++)B(.008,.0015,z1-z0,'#f4f4f4',x0+u*w,.026,(z0+z1)/2,{},false);cols.forEach((c2,u)=>{if(c2)cr(x0+w*(u+.5),(z0+z1)/2,ry,c2)})})}
            if(o===1){B(.66,.06,.09,kb,.33,-.01,.935);const m=hedgeM(.64,.06,.07);m.position.set(.33,.05,.935);g.add(m)}
            /* the ambulance lane on its own cut, kerbed off the car park, to the 救急入口 at the wing's right end */
            B(.18,.016,1.244,asph,.83,.01,.362,{roughness:.9},false);B(.044,.058,1.228,kb,.72,-.008,.364);
            B(.15,.2,.012,'#d23b3b',.83,.02,of+.038);B(.12,.17,.006,gl,.83,.02,of+.047,go,false);{const es=sign('救急入口','#d23b3b','#ffffff',.16,.04);es.position.set(.83,.27,of+.052)}}"""

# props on the way out. The stadium's front: two benches stood at the head of the way in, square in front of the entrance, and the hedge cubes either side of it narrowed the way out to the left
# of the doors. The benches move to the right of the plaza (one at the front, one before the right-hand planter, both clear of the flags, trees and planters); the left
# hedge cube and the grey bin beside it step out a little, so the 0.4 path in front of the 0.3 doors meets no prop. Independent of the variant: --way-out-only.
WAY_OUT = [
    ("hedge(-.78,.92,.3,.07);B(.2,.035,.05,'#c3c8cf',-.36,Y0,.95);hedge(-.18,.95,.12,.07);hedge(.3,.95,.1,.07);",
     "hedge(-.78,.92,.3,.07);B(.2,.035,.05,'#c3c8cf',-.42,Y0,.95);hedge(-.26,.95,.1,.07);hedge(.27,.95,.1,.07)/* clear of the way out (|x|<.2) */;"),
    ("[[-.02,.93],[.13,.93]].forEach(([px,pz])=>{B(.12,.012,.04,SC.bench",
     "[[.64,.93],[.62,.68]].forEach(([px,pz])=>{/* off the line from the doors to the street */B(.12,.012,.04,SC.bench"),
    # the new town's street-side plaza: the middle one of its three lamps stood square on the line from the plaza to the street (the footpath); the two at +-0.5 stay
    ("lamp(-.5,.88);lamp(0,.88);[[-1,1],[1,1]]", "lamp(-.5,.88);[[-1,1],[1,1]]"),
]

GROUPS = {'--wheel-feet-only': 'WHEEL_FEET', '--tower-only': 'TOWER', '--way-out-only': 'WAY_OUT'}

def edits(variant, param, drive=0):
    lgv = "window.__LGV??%d" % variant if param else str(variant)
    hdv = '(window.__HDV|0)' if param else str(drive)
    return [
      # 1. layout: remember what ground a landmark's cells were (grass or sand), and which landmark a forecourt cell belongs to
      ("SQ.forEach(([a,b])=>{const c=C[i+a][j+b];c.t='plaza';",
       "SQ.forEach(([a,b])=>{const c=C[i+a][j+b];c.g0=c.t;c.t='plaza';"),
      ("q.t='plaza';q.fore=1;",
       "q.g0=q.t;q.t='plaza';q.fore=1;q.fref=ref;"),
      # 2. render helpers (build scope, before anything is drawn)
      ("const topY=c=>isW(c)?WY:c.e*STEP,WX=i=>i-N/2,lamp=[];let curRef=null;",
       "const topY=c=>isW(c)?WY:c.e*STEP,WX=i=>i-N/2,lamp=[];let curRef=null;" + HELPERS.replace('__LGVEXPR__', lgv).replace('__HDVEXPR__', hdv)),
      # 3. the plot and its forecourt take the ground's own colour and tone; no pale slab
      ("if(c.t==='plaza')return '#e5ddcb';",
       "if(c.t==='plaza'&&!LG(c))return '#e5ddcb';if(c.t==='plaza')return capC(Object.assign({},c,{t:c.g0||'grass'}));"),
      ("return c.t==='grass'||c.fld||c.t==='field'?",
       "return c.t==='grass'||c.fld||c.t==='field'||(LG(c)&&(c.g0||'grass')==='grass')?"),
      ("if(c.t==='plaza'&&!c.fore)box(.8,.015,.8,x0,ty,z0,'#efe9dc',{},0,false);",
       "if(c.t==='plaza'&&!c.fore&&!LG(c))box(.8,.015,.8,x0,ty,z0,'#efe9dc',{},0,false);"),
      ("&&c.t!=='road'&&c.t!=='plaza')[[1,0]",
       "&&c.t!=='road'&&(c.t!=='plaza'||LG(c)))[[1,0]"),
      # 4. pre-pass: ways in, crossings, dropped kerbs
      ("yield;const STAIRS=new Map();",
       PREPASS + "yield;const STAIRS=new Map();"),
      # 5. street pavements with dropped kerbs
      ("[-1,1].forEach(s=>box(al?1:.13,.035,al?.13:1,x0+(al?0:s*.435),ty,z0+(al?s*.435:0),'#dcdcd8',{},0,false))}",
       "[-1,1].forEach(s=>lgPave(c,al,s,x0,ty,z0))}"),
      # 6. no street lamp in the middle of a way in
      (".some(q=>q?.o?.k==='lm')){/* no street lamp",
       ".some(q=>q?.o?.k==='lm')||o.k==='lamp'&&lgBlock(x0-.4,z0-.4)){/* no street lamp (nor one in the middle of a landmark's way in)"),
      # 7. draw the way in with its landmark (before figures are set on their ground)
      ("faceOf(o.ref.gi,o.ref.gj,false,S),S);",
       "(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);"),
      # 8. the old forecourt paths of the hall, hospital and school give way to the driveway
      ("const path=(col,w)=>{if(fo.d&&fo.flat){",
       "const path=(col,w)=>{if(!LGV&&fo.d&&fo.flat){"),
      ("/* earthen path from the street to the main gate */\n        if(fo.d&&fo.flat){",
       "/* earthen path from the street to the main gate */\n        if(!LGV&&fo.d&&fo.flat){"),
      # 8b. the heart garden's plinth lawn and its forecourt lawn are the town's own grass (they read as a pale slab otherwise)
      ("B(1.92,.03,1.92,winter?'#eef2f6':'#a3d47e',0,0,0,{},false);",
       "B(1.92,.03,1.92,LGV?capC({t:'grass',e:Math.round(y/STEP)}):winter?'#eef2f6':'#a3d47e',0,0,0,{},false);"),
      ("if(fore)B(1.996,.03,1.038,winter?'#eef2f6':'#a3d47e',0,0,1.479,{},false);",
       "if(fore)B(1.996,.03,1.038,LGV?capC({t:'grass',e:Math.round(y/STEP)}):winter?'#eef2f6':'#a3d47e',0,0,1.479,{},false);"),
    ]

def main():
    a = sys.argv[1:]
    check = '--check' in a; param = '--param' in a
    only = [GROUPS[x] for x in a if x in GROUPS]
    variant = 1
    if '--variant' in a:
        variant = int(a[a.index('--variant') + 1]); del a[a.index('--variant'):a.index('--variant') + 2]
    drive = 0
    if '--drive' in a:
        drive = int(a[a.index('--drive') + 1]); del a[a.index('--drive'):a.index('--drive') + 2]
    a = [x for x in a if x not in ('--check', '--param') and x not in GROUPS]
    if not a: print(__doc__); sys.exit(2)
    src = a[0]; dst = a[1] if len(a) > 1 else src
    h = open(src, encoding='utf-8').read()
    names = only or list(GROUPS.values())
    DE = drive_edits('(window.__HDV|0)' if param else str(drive)) if (param or drive) and not only else []
    E = [e for n in names for e in globals()[n]] + ([] if only else edits(variant, param, drive)) + DE
    bad = 0
    for old, new in E:
        n = h.count(old)
        if n != 1:
            print('ANCHOR x%d: %r' % (n, old[:90])); bad += 1
        if 'LG(' in old or 'lgPave' in old or 'lgDraw(' in old:
            print('already applied?', old[:60]); bad += 1
    if bad: print('FAILED: nothing written'); sys.exit(1)
    if check: print('check ok: %d replacements (%s), each anchor found exactly once' % (len(E), ', '.join('%s %d' % (n, len(globals()[n])) for n in names) + ('' if only else ', landmark grounds %d' % len(edits(variant, param))) + (', DRIVE %d' % len(DE) if DE else ''))); return
    for old, new in E:
        h = h.replace(old, new, 1)
    open(dst, 'w', encoding='utf-8').write(h); print('written', dst)

if __name__ == '__main__':
    main()

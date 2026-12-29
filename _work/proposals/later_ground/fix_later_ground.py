#!/usr/bin/env python3
"""later_ground: the ground items left for later (later_list 22, 23+43, 24+30, 26, 31, 46, 54).

 parts (each can be merged alone; any combination works; default = all):
   drive   22     a driveway runs in one ramp from the landmark's own drive down to the street: no 2 cm drop at the plot's edge,
                  no 8 mm rise at the dropped kerb (the kerb is cut right down and the ramp ends level with the street)
   colour  23+43  the landmarks' own lawns (heart plaza, castle, onsen, the city hall's planters) take the town's ground colour, plot by plot
                  (same season colour, same tone, snow in winter as round them); drive kerbs in the street's kerb colour
   flat    24+30  the city hall, hospital and onsen plots sit at the height of the ground round them (no 2-3 cm plinth)
   hall    26     city hall: no driveway to the door; the car park on the right gets its own way in from the street (kerbed, across the
                  lawn strip where there is one), the entrance's white path runs on to the street's pavement, a hedged planter closes the car park's front
   hedge   31     hospital: the front hedge at its full original length (x -.95..-.25), the loop's way in moved (--variant 1 or 2)
   wall    54     hospital: the outpatient wing stops short of the low side wall (it ran 1 cm into it)
   joins   65+66  a straight stretch of retaining wall reads as one wall: every piece has the same face and coping (they were set 2.5 mm / 12.5 mm in and out, cell by cell, against
                  flicker) and they meet end to end; a hill step's grass lip runs as one lip, stops cleanly inside a stone wall's end or at a stair notch, and is no longer laid (hidden) under a wall's coping
   rails   67     a wall flight's handrail is one frame: the sloped rail runs on the landing rail's line, so its top post is the landing rail's first post and the two meet there; the landing
                  starts right at the top step and runs to the notch's stone return; the return comes out to the face of the next block's retaining wall (no gap, no step between them)
   foot    61     a wall flight whose foot ends hard against the next block of wall: that block's corner is cut back like the notch (12 cm), so there is room at the foot to step onto it
                  (alone on a main that already has joins and rails and flight(): 33ce and later, also after the merge-8 chain; with joins,rails on 08ca)
   stairs  46,72  every front door can be walked to from a street, without using another house's own door flight: where a door faces ground nobody can reach, flights of
                  steps are added, level by level, from that ground to ground that is reached (案1); no door is turned
   railcut        no front door faces the railway (its track, a cutting dug for it, a level crossing): a house whose door opened onto a cutting
                  (旅町 (4,3): 0.3 down, no step) faces its next choice instead, the street below, and gets its own door flight down to it as any house above a street

   footlevel 247-250  at a wall flight: the notch's floor (and a foot's recess) lies level with the street's pavement beside it (it lay 3.5 cm below) and the flight
                  starts from it; the coping turns the corner onto the stone return where a notch's end or a foot's recess meets a coped wall; the steps and their landing
                  show one face toward the street (--top a: the steps as wide as the landing, b: the landing cut to the steps' width, its rails moved in with it).
                  Needs joins and rails (merged in 7): its --check passes on the main after merge 7, alone or with hedge and foot

   lsapart  257   two flights joining the levels never meet: in an inside corner of a terrace two of them ran into each other (陽翔台), leaving a triangle of soil between them

usage:  python3 fix_later_ground.py [--check] [--part a,b,..] [--variant 1|2] [--top a|b] [--corner a|b] [--src] SRC [-o OUT]
   --check      only verify every anchor occurs exactly once (nothing written)
   --part       comma list of parts (default: all)
   --variant    hedge layout for part 'hedge': 1 = in-lane moved right of the hedge, along its inside (default); 2 = one two-way gate, walk by the car park
   --corner     part 'lsapart': a = a flight joining two levels that meets another moves to its next best place that meets none, else as b (default); b = the two flights stay, each moved along its face away from the corner
   --top        part 'footlevel': a = the steps widened to the landing (default); b = the landing cut to the steps
   --src SRC    the source file (same as giving it bare)
   -o OUT       output file (default: SRC, in place)
Every replacement must match exactly once or nothing is written.
"""
import sys

ALL = ['drive', 'colour', 'flat', 'hall', 'hedge', 'wall', 'stairs', 'joins', 'rails', 'foot', 'railcut', 'footlevel', 'lsapart']


def edits(parts, variant=1, top='a', corner='a', src=''):
    P = set(parts)
    E = []
    rep = lambda a, b: E.append((a, b))
    flat, col, drv, hall, hed = 'flat' in P, 'colour' in P, 'drive' in P, 'hall' in P, 'hedge' in P

    # ---------------- landmark ground settings (LMG / HDL1) ----------------
    hT = .006 if flat else .026          # top of the hospital's own asphalt at the plot's edge
    if hed and variant == 1:
        hosp_rs = "[[-.24,-.06,%s],[.1,.26,%s],[.74,.92,%s]],wk:[[-.04,.08]]" % (hT, hT, hT)
    elif hed and variant == 2:
        hosp_rs = "[[-.24,.02,%s],[.74,.92,%s]],wk:[[.04,.16]]" % (hT, hT)
    else:
        hosp_rs = "[[-.66,-.48%s],[-.2,-.02%s],[.74,.92%s]],wk:[[-.454,-.226]]" % ((',%s' % hT,) * 3 if drv else ('',) * 3)
    old_hdl = "HDL1={rs:[[-.66,-.48],[-.2,-.02],[.74,.92]],wk:[[-.454,-.226]],k:.011,ramp:1},"
    new_hdl = "HDL1={rs:" + hosp_rs + (",k:.011}," if drv else ",k:.011,ramp:1},")
    if hed:
        new_hdl = new_hdl.replace('HDL1={', 'HDL1={', 1)
    if new_hdl != old_hdl:
        rep(old_hdl, new_hdl)
    if hed:
        rep("      /* the hospital's drive (案1, the loop): rs its driveways (each with its own dropped kerb), wk the footpath between them, ramp: each driveway rises in one even slope from the street */\n",
            "      /* the hospital's drive (案1, the loop, its way in beside the full front hedge): rs its driveways (each with its own dropped kerb), wk the footpath to the street */\n")
    elif drv:
        rep("      /* the hospital's drive (案1, the loop): rs its driveways (each with its own dropped kerb), wk the footpath between them, ramp: each driveway rises in one even slope from the street */\n",
            "      /* the hospital's drive (案1, the loop): rs its driveways (each with its own dropped kerb, [u0,u1,top at the plot's edge]), wk the footpath between them */\n")
    if drv:
        rep("      /* rs: the driveways (each with its own dropped kerb), wk: footpaths between them, ramp: each driveway rises in one even slope from the street's level to the forecourt's */\n",
            "      /* rs: the driveways (each with its own dropped kerb, [u0,u1,top]), wk: footpaths ([u0,u1,height,start,colour]); top: the height of the landmark's own drive at the plot's edge, where its ramp starts */\n")
    # the LMG line
    hall_t = .004 if flat else .024
    if hall:
        hall_s = "hall:{rs:[[.62,.94,%s]],wk:[[-.24,.08,%s,.99,'#d2ccc1']],k:.011}/* no drive to the door: the car park's own way in, the entrance's path on to the pavement */" % (hall_t, .003 if flat else .023)
    elif drv:
        hall_s = "hall:{r:[-.24,.95],k:.011,top:%s}" % hall_t
    else:
        hall_s = "hall:{r:[-.24,.95],k:.011}"
    sch = "school:{r:[-.26,.26],top:.02}" if drv else "school:{r:[-.26,.26],pk:1}"  # drive drops the never-used car park (it needed LGV===2; LGV is 1), so its flag goes too
    ons = "onsen:{w:.3,c:'#c9c1b0',h:.004,v0:.955" if flat else "onsen:{w:.3,c:'#c9c1b0'"
    zoo = "zoo:{r:[-.3,.3],k:.041,top:.036" if drv else "zoo:{r:[-.3,.3],k:.041"
    lmg_new = "LMG={" + hall_s + ",hospital:HDL1," + sch + ","
    if lmg_new != "LMG={hall:{r:[-.24,.95],k:.011},hospital:HDL1,school:{r:[-.26,.26],pk:1},":
        rep("LMG={hall:{r:[-.24,.95],k:.011},hospital:HDL1,school:{r:[-.26,.26],pk:1},", lmg_new)
    if flat or drv:
        rep("onsen:{w:.3,c:'#c9c1b0'/* the inn's own stone path, at its own width, on to the street (no driveway) */},zoo:{r:[-.3,.3],k:.041/* chosen: driveway only, no car park */},",
            ons + "/* the inn's own stone path, at its own width, on to the street (no driveway)" + (", level with the inn's path" if flat else "") + " */}," + zoo + "/* chosen: driveway only, no car park */},")
    if flat:
        rep("      lgRef=c=>c&&c.t==='plaza'?(c.o?.k==='lm'?c.o.ref:c.fref):null,LG=c=>",
            "      /* landmarks that stand level with the ground round them: their own paving (or lawn) is this thick and is let into the ground, its top at the ground's height */\n"
            "      LFL={hall:.02,hospital:.02,onsen:.03},\n"
            "      lgRef=c=>c&&c.t==='plaza'?(c.o?.k==='lm'?c.o.ref:c.fref):null,LG=c=>")
        rep("landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c),WX(o.ref.gj-1)+S/2,",
            "landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,")
        rep("/* the ground the water cuts into is drawn with the water */if(!c.wet)box(gw,.08,gd,gx,ty-.08,gz,",
            "/* the ground the water cuts into is drawn with the water; under a landmark that stands level with it the ground stops short by its paving's thickness */if(!c.wet)box(gw,.08-(c.o?.k==='lm'&&LFL[c.o.ref.lm]||0),gd,gx,ty-.08,gz,")
        rep("B(1.98,.02,1.98,pave,0,0,0,{roughness:.95},false);", "B(2,.02,2,pave,0,0,0,{roughness:.95},false);")
        rep("B(1.98,.02,1.98,stone,0,0,0,{roughness:.95},false);", "B(2,.02,2,stone,0,0,0,{roughness:.95},false);")

    # ---------------- 22: the driveway ramps; 23: kerb colour ----------------
    KB = "'#dcdcd8'" if col else "'#e4e2dc'"
    if drv:
        rep("h:sp.ramp?0:.012}/* the dropped kerb a little wider than the drive, so their ends lie in no common plane; under a ramped driveway it is cut right down, level with the street */",
            "h:0}/* the dropped kerb a little wider than the drive, so their ends lie in no common plane; it is cut right down, level with the street, under the driveway's ramp */")
        old_rs = """      if(sp.rs){if(!flat)return;/* the loop's driveways: each a ramp of the street's asphalt in one even slope, from the forecourt's drive (.024 up) down to 2 mm above the street, ending at the dropped kerb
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
          [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([p,q])=>B2(uc+p*.065-.018,uc+p*.065+.018,v+q*.05-.006,v+q*.05+.006,.032,'#222428',.004))}}};"""
        new_rs = """      /* a driveway: the street's asphalt in a ramp from the landmark's own drive (top: its height at the plot's edge; the ramp starts 3 mm under its end, wherever that is, 1.5 mm lower) to the street, with no step anywhere: across a forecourt it falls evenly
         to 4 mm over the ground, then over the cut-down kerb on to the street, its end 3 mm under the street's surface so the two meet in a line; kerbed along both sides across a forecourt,
         the kerbs following the ramp 2 cm above it (they start 2.5 mm further under the landmark's own forecourt than the ramp); the forecourt part is 2.5 mm wider than the rest (its sides under the kerbs)
         and runs on 6 mm under it, so no face of the one lies in the other's plane */
      const asph=capC({t:'road'}),kb=__KB__,fore=flat&&vr>S/2+.5,
        ramp=(u0,u1,v0,v1,h0,h1,col,T=.03)=>{const L=v1-v0,th=Math.atan2(h0-h1,L),[X,Z]=W((u0+u1)/2,(v0+v1)/2);box(u1-u0,T,L/Math.cos(th),X,y+(h0+h1)/2-T/2/Math.cos(th)-T/2,Z,col,{},a.f,false,th)},
        drive=(u0,u1,top)=>{if(!flat)return;const kz=sp.k||.003,v0=S/2-kz,h0=top-.0015,hk=fore?.004:h0;if(fore)ramp(u0-.0065,u1+.0065,v0,vr+.006,h0,hk-.006*(h0-hk)/(vr-v0),asph);ramp(u0-.004,u1+.004,fore?vr:v0,vr+.134,hk,-.003,asph);
          if(fore)[[u0-.024,u0],[u1,u1+.024]].forEach(([k0,k1])=>ramp(k0,k1,v0-.0025,vr+.003,top+.02,.024,kb,.06))};
      if(sp.rs){sp.rs.forEach(([u0,u1,top])=>drive(u0,u1,top));(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2'])=>B2(w0,w1,v0,vEnd,h,c));return}
      if(!sp.r){/* a footpath of paving stones from the way in to the street's pavement */
        B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.h||.012,sp.c||'#dedad2');return}
      drive(sp2[0],sp2[1],sp.top)};""".replace('__KB__', KB)
        rep(old_rs, new_rs)
    elif col:
        rep("const asph=capC({t:'road'}),kb='#e4e2dc',fore=vr>S/2+.5,low=.006,", "const asph=capC({t:'road'}),kb='#dcdcd8',fore=vr>S/2+.5,low=.006,")
        rep("const asph=capC({t:'road'}),kb='#e4e2dc',fore=flat&&vr>S/2+.5;", "const asph=capC({t:'road'}),kb='#dcdcd8',fore=flat&&vr>S/2+.5;")
    if flat and not drv:
        # the footpath's own height (onsen: level with the inn's path)
        rep("B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,.012,sp.c||'#dedad2');return}",
            "B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.h||.012,sp.c||'#dedad2');return}")
        # the loop's ramps start at the forecourt's (now lower) asphalt
        rep("sp.rs.forEach(([u0,u1,top=.026])=>{", "sp.rs.forEach(([u0,u1,top=.006])=>{")
        rep("const asph=capC({t:'road'}),kb=" + KB + ",fore=flat&&vr>S/2+.5;B2(sp2[0],sp2[1],S/2-.06,vEnd,.004,asph);",
            "const asph=capC({t:'road'}),kb=" + KB + ",fore=flat&&vr>S/2+.5;B2(sp2[0],sp2[1],R.lm==='hall'?S/2-.01:S/2-.06,vEnd,.004,asph);")
        if not hall:
            # the hall's own car park stops where the driveway starts (both now 4 mm over the ground)
            rep("asph(PX0,PX1,PZ0,.99);", "asph(PX0,PX1,PZ0,.99)/* the street's driveway starts at its front */;")

    # ---------------- 23 + 43: the landmarks' own lawns in the town's ground colour ----------------
    if col:
        rep("    const lowL=n=>n&&!isW(n)&&n.t!=='bridge'&&topY(n)<=WY+.15,",
            "    /* the ground's own colour at a spot (the plot's colour and tone, snow in winter), and a landmark's lawn laid as one slab per plot in it, so a lawn reads as the ground round it:\n"
            "       x,y,z,f the landmark's centre and turn, u0..u1 x v0..v1 the lawn in its frame (+v toward the street), h its height */\n"
            "    const lawnAt=(X,Z)=>{const q=C[Math.floor(X+N/2)]?.[Math.floor(Z+N/2)];return q?capTone(q,capC(q)):capC({t:'grass',e:1})},\n"
            "      lawnSlab=(x,y,z,f,u0,u1,v0,v1,h)=>{const cf=Math.round(Math.cos(f)),sf=Math.round(Math.sin(f)),P=(u,v)=>[x+u*cf+v*sf,z-u*sf+v*cf],[a0,b0]=P(u0,v0),[a1,b1]=P(u1,v1),\n"
            "          X0=Math.min(a0,a1),X1=Math.max(a0,a1),Z0=Math.min(b0,b1),Z1=Math.max(b0,b1),cut=(p,q)=>{const s=[p];for(let k=Math.floor(p+N/2)+1;k-N/2<q-1e-6;k++)s.push(k-N/2);s.push(q);return s},xs=cut(X0,X1),zs=cut(Z0,Z1);\n"
            "        for(let i=0;i+1<xs.length;i++)for(let j=0;j+1<zs.length;j++){const xc=(xs[i]+xs[i+1])/2,zc=(zs[j]+zs[j+1])/2;box(xs[i+1]-xs[i],h,zs[j+1]-zs[j],xc,y,zc,lawnAt(xc,zc),{},0,false)}};\n"
            "    const lowL=n=>n&&!isW(n)&&n.t!=='bridge'&&topY(n)<=WY+.15,")
        rep("        B(1.92,.03,1.92,LGV?capC({t:'grass',e:Math.round(y/STEP)}):winter?'#eef2f6':'#a3d47e',0,0,0,{},false);\n",
            "        lawnSlab(x,y,z,face,-.96,.96,-.96,.96,.03);\n")
        rep("if(fore)B(1.996,.03,1.038,LGV?capC({t:'grass',e:Math.round(y/STEP)}):winter?'#eef2f6':'#a3d47e',0,0,1.479,{},false);",
            "if(fore)lawnSlab(x,y,z,face,-.998,.998,.96,1.998,.03);")
        rep("const grassC=winter?'#eef2f6':GR[T.season];B(1.92,.03,1.92,grassC,0,0,0,{},false);",
            "lawnSlab(x,y,z,face,-.96,.96,-.96,.96,.03);")
        w = "1" if flat else ".96"
        rep("B(1.92,.03,1.92,winter?'#eef2f6':'#8fbf6a',0,0,0,{},false);",
            "lawnSlab(x,y,z,face,-%s,%s,-%s,%s,.03);" % (w, w, w, w))
        rep("grass=winter?'#eef2f6':(T.season==='秋'?'#9cbf5a':'#8cc463'),crown=",
            "lawn=(px,pz)=>lawnAt(x+px*Math.cos(face)+pz*Math.sin(face),z-px*Math.sin(face)+pz*Math.cos(face))/* the planters' grass: the ground's own colour there */,crown=")
        rep("B(sq-.04,.042,sq-.04,grass,px,.02,pz,{},false)", "B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false)")
        rep("B(sx1-sx0-.03,.004,.47,grass,cx,.05,.36,{},false)", "B(sx1-sx0-.03,.004,.47,lawn(cx,.36),cx,.05,.36,{},false)")
    elif flat:
        rep("B(1.92,.03,1.92,winter?'#eef2f6':'#8fbf6a',0,0,0,{},false);", "B(2,.03,2,winter?'#eef2f6':'#8fbf6a',0,0,0,{},false);")

    # ---------------- 26: the city hall's car park and its way in ----------------
    if hall:
        rep("          asph(PX0,PX1,PZ0,.99);\n",
            "          asph(PX0,PX1,PZ0,.984)/* to the plot's edge, where the street's driveway into it starts */;\n")
        rep("          planterHedge(PX0-.02,PX1-.01,WZ1+.06,.07);\n",
            "          planterHedge(PX0-.02,PX1-.01,WZ1+.06,.07);\n"
            "          /* the car park's front: a hedged planter on the asphalt, left of its way in from the street (x .62-.94) */{const p0=PX0,p1=.59,L=p1-p0;B(L,.049,.07,kerb,(p0+p1)/2,.021,.93);const m=hedgeM(L-.012,.065,.056);m.position.set((p0+p1)/2,.07,.93);g.add(m)}\n")
        rep("B(DX1-DX0,.003,.99-(Z1+.22),'#d2ccc1',EX,.02,(Z1+.22+.99)/2,{roughness:.9},false);/* the drive: granite setts from the street to the canopy */",
            "B(DX1-DX0,.003,.99-(Z1+.22),'#d2ccc1',EX,.02,(Z1+.22+.99)/2,{roughness:.9},false);/* the entrance's walk: granite setts from the canopy, running on to the street's pavement */")
        rep("          /* ---- drive and car park ---- */\n", "          /* ---- the entrance's walk and the car park ---- */\n")

    # ---------------- 31: the hospital's front hedge at full length, the loop's way in moved ----------------
    if hed:
        old_drive = open_block(HOSP_OLD_DRIVE)
        rep(old_drive, HOSP_NEW[variant])
        rep("plant(-.95,-.7,.3,.52,1);plant(-.95,-.72,-.08,.2,1);box(-.95,-.7,.97);ptree(-.27,.86,T.season==='春'?'#f38db3':null,1);",
            "plant(-.95,-.7,.3,.52,1);plant(-.95,-.72,-.08,.2,1);box(-.95,-.25,.97)/* the front hedge at its full length (later_list 31) */;ptree(-.52,.86,T.season==='春'?'#f38db3':null,1);")
        rep("{const sx=-.42/* [drive] on the island's front */;", "{const sx=-.33/* behind the hedge's right end, by the way in */;")
        rep("{/* [drive] the garden left of the in lane, trimmed to clear it; the middle bed moves into the garden, the tree, a lamp and a bench onto the island */",
            "{/* [drive] the garden on the left, the tree in the strip behind the full front hedge, a lamp and a bench on the island */")

    # ---------------- 54: the outpatient wing clear of the low side wall ----------------
    if 'wall' in P:
        rep("const OX0=.04,OX1=.96,OZ=-.55,OD=.56,", "const OX0=.04,OX1=.93/* clear of the low side wall (x .95-.98) */,OZ=-.55,OD=.56,")

    # ---------------- 65 + 66 (joins), 67 (rails), 61 (foot): retaining walls, grass lips, stair notches ----------------
    J, R, F = 'joins' in P, 'rails' in P, 'foot' in P
    # 61 on a main that already has joins and rails (merge 7: 9df8, 33ce and later) and the flight's geometry in flight(c,a,b,SR) (33ce): the same drawing as joins+rails+foot on 08ca
    FM = F and not (J or R) and 'endFace=(m,na,nb,tn)=>' in src and 'const flight=(c,a,b,SR)=>' in src
    if FM:
        LD = "/* a house whose front door opens over a notched flight: the landing comes right up to the sill, so the door needs no steps of its own */const landDoor=c=>{if(c.o?.k!=='b')return false;const nt=notchOf(c),dr=doorOf(c);return !!(nt&&dr&&nt[0]===dr[0]&&nt[1]===dr[1])};\n"
        rep(LD, LD +
            "    /* a flight whose foot ends hard against the next block of wall leaves no room to step onto it (later_list 61): that block's corner is cut back like the notch, FRW along the wall,\n"
            "       so the notch runs on past the foot (not where a house stands too near, or that block is not plain ground with a wall of its own; a tree or lamp in the corner goes) */\n"
            "    const FRW=.12,FREC=new Map();STAIRS.forEach((e,c)=>{if(typeof c!=='object'||!notchOf(c))return;const SR=stairAt(c,e.a,e.b),Fl=SR&&flight(c,e.a,e.b,SR);if(!Fl||Fl.skip)return;\n"
            "      const tx=e.b?1:0,tz=e.a?1:0,s=-Fl.sg,tn=topY(C[c.i+e.a][c.j+e.b]),m=C[c.i+(tx?s:0)]?.[c.j+(tz?s:0)];if(!endFace(m,e.a,e.b,tn)||.47-(Fl.uTop-Fl.sg*Fl.Lr)*s>=.1)return;\n"
            "      const o=m.o,half=o?.k==='b'?(tx?o.a:o.b)+.025:0;if(m.t!=='grass'||m.wet||m.bsn||TUN.has(m)||notchOf(m)||FREC.has(m)||!wallAt(m,e.a,e.b)||Math.abs(topY(C[m.i+e.a][m.j+e.b])-tn)>.005||o&&(o.k==='lm'||o.k==='b'&&half>.5-FRW-.01))return;\n"
            "      if(o&&(o.k==='t'||o.k==='lamp'||o.k==='umb'))m.o=null;FREC.set(m,{a:e.a,b:e.b,s:-s,tn,c})});\n")
        # the ground under a block with a recess: its main box stops at the recess; in the recess the notch's pavement and a stone return at its inner end
        rep("const NT=notchOf(c),gw=NT&&NT[0]?1-NOTD:1,gd=NT&&NT[1]?1-NOTD:1,gx=x0-(NT?NT[0]*NOTD/2:0),gz=z0-(NT?NT[1]*NOTD/2:0);",
            "const NT=notchOf(c),RC=FREC.get(c),gw=NT&&NT[0]?1-NOTD:RC&&!RC.a?1-FRW:1,gd=NT&&NT[1]?1-NOTD:RC&&RC.a?1-FRW:1,gx=x0-(NT?NT[0]*NOTD/2:RC&&!RC.a?RC.s*FRW/2:0),gz=z0-(NT?NT[1]*NOTD/2:RC&&RC.a?RC.s*FRW/2:0);")
        rep("      if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';",
            "      if(RC){/* the recess beside a flight's foot (61): u along the wall, d out toward the street */const {a,b,s,tn}=RC,q0=s>0?.5-FRW:-.5,q1=s>0?.5:-.5+FRW,\n"
            "          U=(d0,d1,h,y,col,cast=true,u0=q0,u1=q1)=>box(a?d1-d0:u1-u0,h,a?u1-u0:d1-d0,x0+(a?a*(d0+d1)/2:(u0+u1)/2),y,z0+(a?(u0+u1)/2:b*(d0+d1)/2),col,{},0,cast);\n"
            "        U(-.5,.5-NOTD,-.3-BOT,BOT,'#6c4a36');if(ty-.08>-.3)U(-.5,.5-NOTD,ty-.08+.3,-.3,sideC);U(-.5,.5-NOTD,.08,ty-.08,capTone(c,cc),false);\n"
            "        U(.5-NOTD,.5,-.3-BOT,BOT,'#6c4a36');if(tn-.08>-.3)U(.5-NOTD,.5,tn-.08+.3,-.3,'#8d603f');U(.5-NOTD,.5,.08,tn-.08,'#e4ded2',false);\n"
            "        {const r=s>0?q0:q1-.03;U(.5-NOTD,.54,ty-tn,tn,'#bdb5a8',true,r,r+.03)}}\n"
            "      if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';")
        # the notch strip's stone return: none where a recess is cut to meet the strip
        rep("(and does not carry the strip on), get the same stone facing", "(and does not carry the strip on, nor has a recess cut to meet it), get the same stone facing")
        rep("[-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn))return;",
            "[-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn)||FREC.get(m)?.c===c)return;")
        # the wall piece: with a recess cut into this block it runs in two pieces (on along the street, and set back round the recess)
        rep("on=(s,nb)=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return wallAt(m,a,b)&&nbOf(m,a,b)===nb},e0=on(-1,NB)?-.0025:.003,e1=on(1,NB)?.0025:.003,f0=on(-1,NB)?.0025:.006,f1=on(1,NB)?-.0025:.006,wl=1+e0+e1,ws=(e1-e0)/2,cl=1+f0+f1,cs=(f1-f0)/2;let co=.545;",
            "on=(s,nb)=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return wallAt(m,a,b)&&(nbOf(m,a,b)===nb||nb&&FREC.get(m)?.c===c&&FREC.get(m).a===a&&FREC.get(m).b===b)},\n"
            "            /* with a recess cut into this block beside a flight's foot (61) the wall runs in two pieces: on along the street, and set back round the recess (stopping inside the recess's stone return: the wall 2.5 mm, its coping 6 mm); the coping runs on over the return */\n"
            "            RC=FREC.get(c),sgm=RC&&RC.a===a&&RC.b===b?(RC.s>0?[[-.5,.5-FRW,NB,0,1],[.5-FRW,.5,NOTD,1,0]]:[[-.5+FRW,.5,NB,1,0],[-.5,-.5+FRW,NOTD,0,1]]):[[-.5,.5,NB,0,0]];let co=.545;")
        rep("box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-NB)+(a?0:ws),tn-.035,z0+b*((wi+wo)/2-NB)+(a?ws:0),stone);box(a?co-ci:cl,.04+2*ce,a?cl:co-ci,x0+a*((ci+co)/2-NB)+(a?0:cs),ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?cs:0),cope)",
            "for(const [p0,p1,nb,i0,i1] of sgm){const e0=i0?(nb?-.0025:0):(on(-1,nb)?-.0025:.003),e1=i1?(nb?-.0025:0):(on(1,nb)?.0025:.003),f0=i0?(nb?-.006:.036):(on(-1,nb)?.0025:.006),f1=i1?(nb?-.006:.036):(on(1,nb)?-.0025:.006),"
            "wl=p1-p0+e0+e1,ws=(p0+p1+e1-e0)/2,cl=p1-p0+f0+f1,cs=(p0+p1+f1-f0)/2;\n"
            "            box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-nb)+(a?0:ws),tn-.035,z0+b*((wi+wo)/2-nb)+(a?ws:0),stone);box(a?co-ci:cl,.04+2*ce,a?cl:co-ci,x0+a*((ci+co)/2-nb)+(a?0:cs),ty-.03-ce,z0+b*((ci+co)/2-nb)+(a?cs:0),cope)}")
        F = False
    NOTCH = "yield;const NOTD=.17,notchOf=c=>{if(c.t==='road'||isW(c))return null;const e=STAIRS.get(c);if(!e||typeof e!=='object')return null;const n=C[c.i+e.a]?.[c.j+e.b];return n&&n.t==='road'&&topY(c)-topY(n)>.05?[e.a,e.b,topY(n)]:null};\n"
    if J or R or F:
        h = []
        h.append("    /* wallAt: higher ground facing a street below on side a,b gets a dressed stone retaining wall (not where a tunnel portal holds that face)" +
                 (", nbOf: how far that wall stands back in a stair notch" if J else "") +
                 (";\n       endFace: the stone return at the end of a stair notch's strip, where the next cell along (m) still stands at full height and does not carry the strip on" if R or F else "") +
                 (";\n       turfAt: a grass lip rolls over the edge of a hill step there (not over a stone wall, whose coping covers the edge, nor into a notch)" if J else "") + " */\n")
        h.append("    const wallAt=(c,a,b)=>{const n=c&&C[c.i+a]?.[c.j+b];return !!n&&!isW(c)&&c.t!=='road'&&n.t==='road'&&topY(c)-topY(n)>=.05&&!tunAt(n,-a,-b)}")
        if J:
            h.append(",nbOf=(c,a,b)=>{const q=notchOf(c);return q&&q[0]===a&&q[1]===b?NOTD:0}")
        if R or F:
            h.append(",\n      endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)}")
        if J:
            h.append(",\n      turfAt=(c,a,b)=>{const n=c&&C[c.i+a]?.[c.j+b];return !!n&&T.ter!=='山あい'&&c.e>=2&&!isW(c)&&!c.wet&&c.t!=='road'&&(c.t!=='plaza'||LG(c))&&topY(n)<=topY(c)-.1&&!nbOf(c,a,b)&&!wallAt(c,a,b)}")
        h.append(";\n")
        rep(NOTCH, NOTCH + ''.join(h))
    if J:
        rep("      if(T.ter!=='山あい'&&c.e>=2&&!isW(c)&&!c.wet&&c.t!=='road'&&(c.t!=='plaza'||LG(c)))[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(!n||topY(n)>ty-.1||(NT&&NT[0]===a&&NT[1]===b))return;/* turf rolls over the edge of a hill step */\n        box(a?.05:1.02,.106,a?1.02:.05,x0+a*.505,ty-.11,z0+b*.505,mix(cc,'#3f6b35',.18),{},0,false)});\n",
            "      /* turf rolls over the edge of a hill step: one lip along the whole bank (each piece meets the next end to end, set 2.5 mm along so the joint is off the cell's edge); against a stone wall's end it stops inside the wall, at a stair notch\n"
            "         at the notch's edge; elsewhere it runs on a centimetre, round the corner */\n"
            "      [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(!turfAt(c,a,b))return;const en=s=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return !m?.01:turfAt(m,a,b)&&Math.abs(topY(m)-ty)<.005?s*.0025:nbOf(m,a,b)?0:wallAt(m,a,b)?-.0015:.01},e0=en(-1),e1=en(1),tl=1+e0+e1,ts=(e1-e0)/2;\n"
            "        box(a?.05:tl,.106,a?tl:.05,x0+a*.505+(a?0:ts),ty-.11,z0+b*.505+(a?ts:0),mix(cc,'#3f6b35',.18),{},0,false)});\n")
    elif F:
        rep("if(!n||topY(n)>ty-.1||(NT&&NT[0]===a&&NT[1]===b))return;/* turf rolls over the edge of a hill step */",
            "if(!n||topY(n)>ty-.1||(NT&&NT[0]===a&&NT[1]===b)||RC&&RC.a===a&&RC.b===b)return;/* turf rolls over the edge of a hill step (not over a recess cut into it) */")
    if J or F:
        rep("if(!isW(c)&&!isRoad(c))[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(!isRoad(n)||n.t==='bridge')return;const tn=topY(n);if(ty-tn<.05)return;if(n.t==='road'&&tunAt(n,-a,-b))return;/* that face holds a tunnel portal */\n          const NB=(()=>{const q=notchOf(c);return q&&q[0]===a&&q[1]===b?NOTD:0})(),",
            "[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(!wallAt(c,a,b))return;const n=C[c.i+a][c.j+b],tn=topY(n);\n          const NB=" + ("nbOf(c,a,b)," if J else "(()=>{const q=notchOf(c);return q&&q[0]===a&&q[1]===b?NOTD:0})(),"))
    if J:
        rep("/* a hair longer than the cell, so its ends sink into the next block instead of sharing its face (which flickers) */", "")
    # the wall piece and its coping
    PQ = "{const pq=(c.i+c.j)&1,wi=.495-.0025*pq,wo=.54+.0025*pq,ce=(b?.005:0)+.0025*pq,ci=.468-.0025*pq;let co=.545+.0125*pq;"
    BX0 = "box(a?wo-wi:1.006,ty-tn+.025,a?1.006:wo-wi,x0+a*((wi+wo)/2-NB),tn-.035-.0025*pq,z0+b*((wi+wo)/2-NB),stone);box(a?co-ci:1.014,.04+2*ce,a?1.014:co-ci,x0+a*((ci+co)/2-NB),ty-.03-ce,z0+b*((ci+co)/2-NB),cope)}"
    if J:
        cmt = ("/* every piece of a stretch of wall has the same face and coping; where the next cell along carries on the same wall (the same face, whatever its height; a notch's wall carries on round a recess) the two meet\n"
               "             end to end, each set 2.5 mm along and its coping 2.5 mm back (so no joint lies on the cell's edge, where the ground's own faces are); elsewhere the wall runs on 3 mm and its coping 6 mm into the next block */\n")
        ON = "on=(s,nb)=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return wallAt(m,a,b)&&" + ("(nbOf(m,a,b)===nb||nb&&FREC.get(m)?.c===c&&FREC.get(m).a===a&&FREC.get(m).b===b)}" if F else "nbOf(m,a,b)===nb}")
        if F:
            rep(PQ, cmt + "          {const wi=.495,wo=.54,ce=b?.005:0,ci=.468," + ON + ";let co=.545;")
        else:
            rep(PQ, cmt + "          {const wi=.495,wo=.54,ce=b?.005:0,ci=.468," + ON + ",e0=on(-1,NB)?-.0025:.003,e1=on(1,NB)?.0025:.003,f0=on(-1,NB)?.0025:.006,f1=on(1,NB)?-.0025:.006,wl=1+e0+e1,ws=(e1-e0)/2,cl=1+f0+f1,cs=(f1-f0)/2;let co=.545;")
    if F:
        X = (lambda s: "(on(%s,nb)?%s.0025:.003)" % (s, '-' if s < 0 else '')) if J else (lambda s: ".003")
        Y = (lambda s: "(on(%s,nb)?%s.0025:.006)" % (s, '' if s < 0 else '-')) if J else (lambda s: ".007")
        bot = "tn-.035" if J else "tn-.035-.0025*pq"
        rep(BX0 if not J else "box(a?wo-wi:1.006,ty-tn+.025,a?1.006:wo-wi,x0+a*((wi+wo)/2-NB),tn-.035-.0025*pq,z0+b*((wi+wo)/2-NB),stone);box(a?co-ci:1.014,.04+2*ce,a?1.014:co-ci,x0+a*((ci+co)/2-NB),ty-.03-ce,z0+b*((ci+co)/2-NB),cope)}",
            "/* with a recess cut into this block beside a flight's foot (61) the wall runs in two pieces: on along the street, and set back round the recess (stopping inside the recess's stone return: the wall 2.5 mm, its coping 6 mm); the coping runs on over the return */\n"
            "          {const RC=FREC.get(c),sgm=RC&&RC.a===a&&RC.b===b?(RC.s>0?[[-.5,.5-FRW,NB,0,1],[.5-FRW,.5,NOTD,1,0]]:[[-.5+FRW,.5,NB,1,0],[-.5,-.5+FRW,NOTD,0,1]]):[[-.5,.5,NB,0,0]];\n"
            "          for(const [p0,p1,nb,i0,i1] of sgm){const e0=i0?(nb?-.0025:0):" + X(-1) + ",e1=i1?(nb?-.0025:0):" + X(1) + ",f0=i0?(nb?-.006:.036):" + Y(-1) + ",f1=i1?(nb?-.006:.036):" + Y(1) + ",wl=p1-p0+e0+e1,ws=(p0+p1+e1-e0)/2,cl=p1-p0+f0+f1,cs=(p0+p1+f1-f0)/2;\n"
            "            box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-nb)+(a?0:ws),%s,z0+b*((wi+wo)/2-nb)+(a?ws:0),stone);box(a?co-ci:cl,.04+2*ce,a?cl:co-ci,x0+a*((ci+co)/2-nb)+(a?0:cs),ty-.03-ce,z0+b*((ci+co)/2-nb)+(a?cs:0),cope)}}}" % bot)
    elif J:
        rep(BX0, "box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-NB)+(a?0:ws),tn-.035,z0+b*((wi+wo)/2-NB)+(a?ws:0),stone);box(a?co-ci:cl,.04+2*ce,a?cl:co-ci,x0+a*((ci+co)/2-NB)+(a?0:cs),ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?cs:0),cope)}")
    # the notch strip's stone return at its ends
    if R or F:
        FX = ("const ww=wallAt(m,na,nb)?.04:0,fw=ww?.027:.03,fu=sg*(.5-fw/2-(ww?.003:0)),d=ww?.003:0;box(na?NOTD-d:fw,hh,na?fw:NOTD-d,sx-(na?na*d/2:-fu),tn,sz-(na?-fu:nb*d/2),'#bdb5a8');if(ww)box(na?ww+d:fw,hh+.035,na?fw:ww+d,sx+(na?na*(NOTD+ww-d)/2:fu),tn-.035,sz+(na?fu:nb*(NOTD+ww-d)/2),'#bdb5a8')" if R else
              "box(na?NOTD:.03,hh,na?.03:NOTD,sx+(na?0:sg*.485),tn,sz+(na?sg*.485:0),'#bdb5a8')")
        rep("        /* the strip's two ends, where the neighbouring ground still stands at full height, get the same stone facing */\n"
            "        [-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!m||isW(m)||topY(m)-tn<.05)return;/* the strip runs on into a neighbour's strip: no wall between them */{const q=notchOf(m);if(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)return}const hh=Math.min(topY(m),ty)-tn;box(na?NOTD:.03,hh,na?.03:NOTD,sx+(na?0:sg*.485),tn,sz+(na?sg*.485:0),'#bdb5a8')})}",
            "        /* the strip's two ends, where the neighbouring ground still stands at full height (and does not carry the strip on" + (", nor has a recess cut to meet it" if F else "") + "), get the same stone facing" +
            (", out to the face of the neighbour's retaining wall where it has one (3 mm thinner there, so it meets that wall's end, which runs 3 mm into this cell), so the two read as one wall; the piece from 3 mm short of the strip's edge out to that wall's face stands down in the paving as the wall does (3.5 cm), so neither its underside nor its end lies in a plane of the paving's" if R else "") + " */\n"
            "        [-1,1].forEach(sg=>{const m=C[c.i+(na?0:sg)]?.[c.j+(na?sg:0)];if(!endFace(m,na,nb,tn)" + ("||FREC.get(m)?.c===c" if F else "") + ")return;const hh=Math.min(topY(m),ty)-tn;" + FX + "})}")
    if R:
        rep("if(SR.mid){/* the landing stands a hair proud of the ground beside it and stops short of the walls it meets, so no two faces share a plane and flicker */const lw=.495-(.5-NB)-.004,lc=(.495+.5-NB)/2,ll=Math.abs(uF-uTop)-.003,lm=(uTop+.003*sg+uF)/2;",
            "if(SR.mid){/* the landing stands a hair proud of the ground beside it; it starts right at the top step and runs to the stone return at the strip's end where there is one (else to the railed end), so no gap shows */"
            "const lw=.495-(.5-NB)-.004,lc=(.495+.5-NB)/2,ue=!far&&endFace(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn)?.47*sg:uF,ll=Math.abs(ue-uTop)-.0012,lm=(uTop+.0012*sg+ue)/2;")
        rep("const u0=uTop-sg*Lr,u1=uTop,hx=ox+a*.06,hz=oz+b*.06;",
            "const u0=uTop-sg*Lr,u1=uTop,hx=x0+a*.48,hz=z0+b*.48/* on the landing rail's line: the sloped rail's top post is the landing rail's first post, the rails meet in it */;")
    if F:
        LD = "/* a house whose front door opens over a notched flight: the landing comes right up to the sill, so the door needs no steps of its own */const landDoor=c=>{if(c.o?.k!=='b')return false;const nt=notchOf(c),dr=doorOf(c);return !!(nt&&dr&&nt[0]===dr[0]&&nt[1]===dr[1])};\n"
        rep(LD, LD +
            "    /* the short steep flight along a notched wall (c's face a,b): its height, steps, which way it climbs (sg), where its top step ends (uTop), its length (Lr), the landing's far end (uF) */\n"
            "    const wallFlight=(c,a,b)=>{const SR=stairAt(c,a,b);if(!SR)return null;const n=C[c.i+a][c.j+b],tn=topY(n),ty=topY(c),x0=WX(c.i)+.5,z0=WX(c.j)+.5,\n"
            "        LU=SR.mid&&landDoor(c)?.06:0,tx=b?1:0,tz=a?1:0,H=ty-tn+LU,ns=Math.max(4,Math.ceil(H/.04)),cx=SR.c[0],cz=SR.c[1];\n"
            "      __FLIGHT__\n"
            "      return {SR,LU,tx,tz,H,ns,ps,far,sg,uTop,Lr,uF,st}};\n"
            "    /* a flight whose foot ends hard against the next block of wall leaves no room to step onto it (later_list 61): that block's corner is cut back like the notch, FRW along the wall,\n"
            "       so the notch runs on past the foot (not where a house stands too near, or that block is not plain ground with a wall of its own; a tree or lamp in the corner goes) */\n"
            "    const FRW=.12,FREC=new Map();STAIRS.forEach((e,c)=>{if(typeof c!=='object'||!notchOf(c))return;const Fl=wallFlight(c,e.a,e.b);if(!Fl||!Fl.SR.mid&&Fl.ps&&Fl.ps===Fl.sg)return;\n"
            "      const s=-Fl.sg,tn=topY(C[c.i+e.a][c.j+e.b]),m=C[c.i+(Fl.tx?s:0)]?.[c.j+(Fl.tz?s:0)];if(!endFace(m,e.a,e.b,tn)||.47-(Fl.uTop-Fl.sg*Fl.Lr)*s>=.1)return;\n"
            "      const o=m.o,half=o?.k==='b'?(Fl.tx?o.a:o.b)+.025:0;if(m.t!=='grass'||m.wet||m.bsn||TUN.has(m)||notchOf(m)||FREC.has(m)||!wallAt(m,e.a,e.b)||Math.abs(topY(C[m.i+e.a][m.j+e.b])-tn)>.005||o&&(o.k==='lm'||o.k==='b'&&half>.5-FRW-.01))return;\n"
            "      if(o&&(o.k==='t'||o.k==='lamp'||o.k==='umb'))m.o=null;FREC.set(m,{a:e.a,b:e.b,s:-s,tn,c})});\n")
        # the flight's geometry moves into wallFlight (one place)
        FL0 = ("            const LU=SR.mid&&landDoor(c)?.06:0,tx=b?1:0,tz=a?1:0,H=ty-tn+LU,ns=Math.max(4,Math.ceil(H/.04)),ox=x0+a*(.575-NB),oz=z0+b*(.575-NB),cx=SR.c[0],cz=SR.c[1];\n            ")
        rep(FL0 + "/* a tunnel mouth", "/* a tunnel mouth")
        E.append(('__MOVE_FLIGHT__', None))
        rep("a landing right under a house door */\nif(!SR.mid&&ps&&ps===sg)return;",
            "a landing right under a house door */\n            const {LU,tx,tz,H,ns,ps,far,sg,uTop,Lr,uF,st}=wallFlight(c,a,b),ox=x0+a*(.575-NB),oz=z0+b*(.575-NB);if(!SR.mid&&ps&&ps===sg)return;")
        # the ground under a block with a recess: its main box stops at the recess; behind the recess the rest of the block, in the recess the notch's pavement and a stone return at its inner end
        rep("const NT=notchOf(c),gw=NT&&NT[0]?1-NOTD:1,gd=NT&&NT[1]?1-NOTD:1,gx=x0-(NT?NT[0]*NOTD/2:0),gz=z0-(NT?NT[1]*NOTD/2:0);",
            "const NT=notchOf(c),RC=FREC.get(c),gw=NT&&NT[0]?1-NOTD:RC&&!RC.a?1-FRW:1,gd=NT&&NT[1]?1-NOTD:RC&&RC.a?1-FRW:1,gx=x0-(NT?NT[0]*NOTD/2:RC&&!RC.a?RC.s*FRW/2:0),gz=z0-(NT?NT[1]*NOTD/2:RC&&RC.a?RC.s*FRW/2:0);")
        rep("      if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';",
            "      if(RC){/* the recess beside a flight's foot (61): u along the wall, d out toward the street */const {a,b,s,tn}=RC,q0=s>0?.5-FRW:-.5,q1=s>0?.5:-.5+FRW,\n"
            "          U=(d0,d1,h,y,col,cast=true,u0=q0,u1=q1)=>box(a?d1-d0:u1-u0,h,a?u1-u0:d1-d0,x0+(a?a*(d0+d1)/2:(u0+u1)/2),y,z0+(a?(u0+u1)/2:b*(d0+d1)/2),col,{},0,cast);\n"
            "        U(-.5,.5-NOTD,-.3-BOT,BOT,'#6c4a36');if(ty-.08>-.3)U(-.5,.5-NOTD,ty-.08+.3,-.3,sideC);U(-.5,.5-NOTD,.08,ty-.08,capTone(c,cc),false);\n"
            "        U(.5-NOTD,.5,-.3-BOT,BOT,'#6c4a36');if(tn-.08>-.3)U(.5-NOTD,.5,tn-.08+.3,-.3,'#8d603f');U(.5-NOTD,.5,.08,tn-.08,'#e4ded2',false);\n"
            "        {const r=s>0?q0:q1-.03;U(.5-NOTD,.54,ty-tn,tn,'#bdb5a8',true,r,r+.03)}}\n"
            "      if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';")

    # ---------------- 46: every front door can be walked to ----------------
    if 'stairs' in P:
        rep("    /* every front door that opens over a drop gets its own way down: to a street below,",
            STAIRS + "    /* every front door that opens over a drop gets its own way down: to a street below,")
        # the new flights (nw) take no part in placing the trees: every tree goes where it went before; then what stands on a new flight's own cells is cleared away
        # (its foot, and its top unless that is the open mountain's (op), which stays the mountain's)
        rep("LSTAIR.forEach(({c,a,b})=>{clear(C[c.i+a]?.[c.j+b]);clear(c)});\n      STAIRS.forEach((e,c)=>{if(typeof c==='object')clear(c)});",
            "LSTAIR.forEach(({c,a,b,nw})=>{if(!nw){clear(C[c.i+a]?.[c.j+b]);clear(c)}});\n      STAIRS.forEach((e,c)=>{if(typeof c==='object'&&!e.nw)clear(c)});")
        rep("LSTAIR.forEach(({c,a,b})=>{SZ.add(c);const n=C[c.i+a]?.[c.j+b];if(n)SZ.add(n)});STAIRS.forEach((e,c)=>{if(typeof c==='object')SZ.add(c)});",
            "LSTAIR.forEach(({c,a,b,nw})=>{if(nw)return;SZ.add(c);const n=C[c.i+a]?.[c.j+b];if(n)SZ.add(n)});STAIRS.forEach((e,c)=>{if(typeof c==='object'&&!e.nw)SZ.add(c)});")
        rep("far(n.i+.17,n.j+t.v))*.33}})})}}\n",
            "far(n.i+.17,n.j+t.v))*.33}})})}\n"
            "      /* the flights added so that every door can be walked to (nw) are cleared only now, once every tree has its place: they move none */\n"
            "      LSTAIR.forEach(({c,a,b,nw,op})=>{if(!nw)return;clear(C[c.i+a]?.[c.j+b]);if(!op)clear(c)});STAIRS.forEach((e,c)=>{if(typeof c==='object'&&e.nw)clear(c)})}\n")
        rep("LSC=new Set();LSTAIR.forEach(({c,a,b})=>{LSC.add(c);const n=C[c.i+a]?.[c.j+b];if(n)LSC.add(n)});\n"
            "      MTN.forEach(c=>{if(c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!TUN.has(c)&&!STAIRS.has(c)&&!LSC.has(c)&&!notchOf(c)&&(!c.o||c.o.k==='t'))MSET.add(c)});\n"
            "      const PIN=MTN.filter(c=>!MSET.has(c)),",
            "LSC=new Set(),LS0=new Set();LSTAIR.forEach(({c,a,b,op,nw})=>[op?null:c,C[c.i+a]?.[c.j+b]].forEach(q=>{if(!q)return;LSC.add(q);if(!nw)LS0.add(q)}));\n"
            "      const open=(c,ls,st)=>c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!TUN.has(c)&&!st(c)&&!ls.has(c)&&(!c.o||c.o.k==='t');MTN.forEach(c=>{if(open(c,LSC,q=>STAIRS.has(q)))MSET.add(c)});\n"
            "      /* the cells that are no longer open mountain only for a flight added so that every door can be walked to (nw): the ground round them is cut as round any kept block, "
            "but the forest is chosen on the ground as it was without them (gB below), so every tree stands where it stood, on the ground as it now is */\n"
            "      const NEWK=new Set(MTN.filter(c=>!MSET.has(c)&&open(c,LS0,q=>STAIRS.has(q)&&!STAIRS.get(q).nw))),PIN=MTN.filter(c=>!MSET.has(c)),")
        rep("      const RS=4,NV=N*RS+1,G=new Float32Array(NV*NV).fill(NaN);let GMAX=0;\n      const gH=(u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];",
            "      const RS=4,NV=N*RS+1;let GMAX=0;\n      /* the height field over the kept blocks PN and the open cells MS */\n      const field=(PN,MS)=>{const G=new Float32Array(NV*NV).fill(NaN);return (u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];")
        rep("let wp=0;PIN.forEach(p=>{wp=Math.max(wp,cl(1.5-dRect(ci,cj,p),0,1))});", "let wp=0;PN.forEach(p=>{wp=Math.max(wp,cl(1.5-dRect(ci,cj,p),0,1))});")
        rep("ti.forEach(i=>tj.forEach(j=>{const c=C[i]?.[j];if(!c||MSET.has(c)||isW(c))return;lo=Math.max(lo,topY(c)+(c.e>=3?0:.3))}));\n        y=Math.max(y,lo);G[k]=y;GMAX=Math.max(GMAX,y);return y};",
            "ti.forEach(i=>tj.forEach(j=>{const c=C[i]?.[j];if(!c||MS.has(c)||isW(c))return;lo=Math.max(lo,topY(c)+(c.e>=3?0:.3))}));\n        y=Math.max(y,lo);G[k]=y;return y}},\n"
            "        gD=field(PIN,MSET),gH=(u,v)=>{const y=gD(u,v);GMAX=Math.max(GMAX,y);return y},gB=NEWK.size?field(PIN.filter(c=>!NEWK.has(c)),new Set([...MSET,...NEWK])):gD;")
        rep("      const surfY=(x,z)=>{const fu=(x+N/2)*RS,", "      const surfOn=g=>(x,z)=>{const fu=(x+N/2)*RS,")
        rep("const h00=gH(u,v),h10=gH(u+1,v),h01=gH(u,v+1),h11=gH(u+1,v+1);", "const h00=g(u,v),h10=g(u+1,v),h01=g(u,v+1),h11=g(u+1,v+1);")
        rep("return s+t<1?h00+(h10-h00)*s+(h01-h00)*t:h11+(h01-h11)*(1-s)+(h10-h11)*(1-t)};\n",
            "return s+t<1?h00+(h10-h00)*s+(h01-h00)*t:h11+(h01-h11)*(1-s)+(h10-h11)*(1-t)},surfY=surfOn(gH),surfB=surfOn(gB)/* the ground without the added flights' cuts */;\n")
        rep("const relief=(x,z,r)=>{let m=1e9,M=-1e9;for(let k=0;k<=6;k++){const a=k*Math.PI/3,h=k?surfY(x+Math.cos(a)*r,z+Math.sin(a)*r):surfY(x,z);",
            "const relief=(x,z,r)=>{let m=1e9,M=-1e9;for(let k=0;k<=6;k++){const a=k*Math.PI/3,h=k?surfB(x+Math.cos(a)*r,z+Math.sin(a)*r):surfB(x,z);")
        rep("const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,h=fjH(surfY(x,z));", "const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,h=fjH(surfB(x,z));")
        rep("no tunnel bore, no flight, no notch) is drawn anew,", "no tunnel bore, no flight on it or cut into it (one up on to its foot leaves it be), no notch) is drawn anew,")

    # ---------------- railcut: no front door opens onto the railway ----------------
    if 'railcut' in P:
        rep("const doorOf=c=>{if(c.door)return c.door.d;const D=[[0,1],[1,0],[-1,0],[0,-1]],at=([a,b])=>C[c.i+a]?.[c.j+b];",
            "const doorOf=c=>{if(c.door)return c.door.d;const D=[[0,1],[1,0],[-1,0],[0,-1]],at=([a,b])=>{const q=C[c.i+a]?.[c.j+b];return q&&!q.rail?q:null}/* never onto the railway: not its track, not a cutting dug for it, not a level crossing */;")
        rep("if(!q||isW(q)||q.wet||q.t==='bridge')return false;", "if(!q||isW(q)||q.wet||q.t==='bridge'||q.rail)return false;")
    # ---------------- 247-250 (footlevel): the floor at a wall flight's foot, the coping at a notch's corner, the flight's side ----------------
    if 'footlevel' in P:
        F = 'foot' in P
        # the notch's floor (and a flight's recess) is laid level with the street's pavement beside it, and the flight starts from it
        rep("yield;const NOTD=.17,",
            "yield;const NOTD=.17,/* the top of the pavement along a street cell's side a,b (a level crossing's deck and a junction have none there) */PVH=.035,pvAt=(n,a,b)=>n&&n.t==='road'&&!n.rail&&n.dir===(a?'j':'i')?PVH:0,\n"
            "      /* the outer face of a wall's coping on side a,b (NB: the wall set back by it); in a stair notch it comes near the plinth of a house on the terrace: kept 4 mm clear of it */\n"
            "      copeOut=(c,a,b,NB)=>{let co=.545;const o=c.o;if(o&&o.k==='b'){const dr=doorOf(c),ph=(a?o.a:o.b)+.025+NB-(lsAt(c,dr[0],dr[1])?(dr[0]*a+dr[1]*b)*.11:0);if(Math.abs(co-ph)<.004)co=ph+.004}return co},")
        rep("let co=.545;/* in a stair notch the cope's outer face comes near the plinth of a house on the terrace: kept 4 mm clear of it */{const o=c.o;if(o&&o.k==='b'){const dr=doorOf(c),ph=(a?o.a:o.b)+.025+NB-(lsAt(c,dr[0],dr[1])?(dr[0]*a+dr[1]*b)*.11:0);if(Math.abs(co-ph)<.004)co=ph+.004}}",
            "const co=copeOut(c,a,b,NB);")
        rep("?[e.a,e.b,topY(n)]:null}", "?[e.a,e.b,topY(n)+pvAt(n,e.a,e.b)/* its floor: level with the pavement */]:null}")
        rep("const SR=stairAt(c,a,b);if(SR){", "const SR=stairAt(c,a,b);if(SR){const tn=topY(n)+pvAt(n,a,b)/* from the notch's floor, level with the pavement */;")
        if F:
            if not FM:  # (in wallFlight; with flight() on a merged main the flight's own tn is set where it is drawn)
                rep("tn=topY(n),ty=topY(c),", "tn=topY(n)+pvAt(n,a,b),ty=topY(c),")
            rep("FREC.set(m,{a:e.a,b:e.b,s:-s,tn,c})", "FREC.set(m,{a:e.a,b:e.b,s:-s,tn:tn+pvAt(C[m.i+e.a][m.j+e.b],e.a,e.b),c})")
            # the recess's stone return gets the wall's coping, round from the street's coping to the set-back wall's
            rep("{const r=s>0?q0:q1-.03;U(.5-NOTD,.54,ty-tn,tn,'#bdb5a8',true,r,r+.03)}}",
                "{const r=s>0?q0:q1-.03;U(.5-NOTD,.54,ty-tn,tn,'#bdb5a8',true,r,r+.03);\n"
                "          /* its top capped as the wall is: the coping turns the corner from the street's (which runs on over the return) to the set-back wall's, butting both (2.7 cm over the ground behind, as the wall's) */\n"
                "          const ce=b?.005:0,ch=.04+2*ce,cy=ty-.03-ce;if(s>0){U(.5-NOTD+.045,.468,ch,cy,'#9d958a',true,q0-.027,q0+.036);U(.5-NOTD-.032,.5-NOTD+.045,ch,cy,'#9d958a',true,q0-.027,q0+.006)}\n"
                "          else{U(.5-NOTD+.045,.468,ch,cy,'#9d958a',true,q1-.036,q1+.027);U(.5-NOTD-.032,.5-NOTD+.045,ch,cy,'#9d958a',true,q1-.006,q1+.027)}}}")
        # the stone return at a notch strip's end, where the next block's coped wall meets it: the coping turns the corner onto it
        rep("if(ww)box(na?ww+d:fw,hh+.035,na?fw:ww+d,sx+(na?na*(NOTD+ww-d)/2:fu),tn-.035,",
            "const pv=pvAt(C[c.i+na][c.j+nb],na,nb)/* the floor raised to the pavement: the piece still stands as far down below it */;if(ww)box(na?ww+d:fw,hh+.035+pv,na?fw:ww+d,sx+(na?na*(NOTD+ww-d)/2:fu),tn-.035-pv,")
        rep("nb*(NOTD+ww-d)/2),'#bdb5a8')})}",
            "nb*(NOTD+ww-d)/2),'#bdb5a8');\n"
            "          /* where the next block stands at this one's height the coping turns the corner onto that return: from the next block's coping (which ends 6 mm into this cell) to the set-back wall's, butting both */\n"
            "          if(Math.abs(topY(m)-ty)<.005){const ce=nb?.005:0,k0=copeOut(c,na,nb,NOTD)-NOTD/* from the set-back wall's coping's outer face */,K=(d0,d1,u0,u1)=>box(na?d1-d0:u1-u0,.04+2*ce,na?u1-u0:d1-d0,x0+(na?na*(d0+d1)/2:sg*(u0+u1)/2),ty-.03-ce,z0+(na?sg*(u0+u1)/2:nb*(d0+d1)/2),'#9d958a');\n"
            "            if(ww){K(k0,.545,.465,.494);K(k0,.468,.494,.527)}else K(k0,.505,.465,.506)/* no wall beyond: the set-back wall's coping turns onto the return and stops with it, as far on as that coping runs */}})}")
        if top == 'a':
            # the steps as wide as the landing: one face toward the street from the foot to the landing's end
            rep("box(tx?st+.002:.13,(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:.13,ox+tx*u,tn-.01,oz+tz*u,'#cfc6b6')",
                "box(tx?st+.002:.13+(SR.mid?.023:0),(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:.13+(SR.mid?.023:0),ox+tx*u+(SR.mid?a*.0115:0),tn-.01,oz+tz*u+(SR.mid?b*.0115:0),'#cfc6b6')/* under a landing as wide as it, so the flight and the landing show one face to the street */")
            W = '.48'
        else:
            # the landing cut to the flight's width, its rails 1.2 cm in from its edge as before
            rep("const lw=.495-(.5-NB)-.004,lc=(.495+.5-NB)/2,", "const lw=NB-.032,lc=(.972-NB)/2/* no wider than the flight: one face toward the street */,")
            rep("wR=.48,wI=.5-NB+.012,", "wR=.458,wI=.5-NB+.012,")
            W = '.458'
        # the sloped rail's foot post, now over the steps' line: on the floor just clear of the first step where there is room before it, else on the first tread
        rep("const u0=uTop-sg*Lr,u1=uTop,hx=x0+a*.48,hz=z0+b*.48",
            "const rm=.47-Math.abs(uTop-sg*Lr)>=.015/* room on the floor before the first step */,u0=uTop-sg*(Lr+(rm?.007:-.012)),y0=rm?tn-.01:tn+H/ns-.002/* its foot post: on the floor just clear of the first step, else on the first tread */,u1=uTop,hx=x0+a*%s,hz=z0+b*%s" % (W, W))
        rep("cyl(.006,.006,.15,5,hx+tx*u0,tn-.01,hz+tz*u0,'#6b6f78');", "cyl(.006,.006,.15,5,hx+tx*u0,y0,hz+tz*u0,'#6b6f78');")
        rep("const A=new THREE.Vector3(hx+tx*u0,tn+.14,hz+tz*u0),", "const A=new THREE.Vector3(hx+tx*u0,y0+.15,hz+tz*u0),")

    # ---------------- 257 (lsapart): no two flights of steps meet (in an inside corner of a terrace a flight joining the levels and a house's own flight ran into each other) ----------------
    if 'lsapart' in P:
        # a flight's footprint on the lower ground (from the face out to its foot, with its cheeks; o: moved along its face), and whether two meet (overlap, or touch at an edge or a corner)
        rep("LSTAIR.push({c,a,b})};",
            "LSTAIR.push({c,a,b})},\n"
            "      /* a flight's footprint on the lower ground (from the face to its foot, with its cheeks; o: moved along its face), and whether two meet (overlap, or touch at an edge or a corner) */\n"
            "      lsR=(c,a,b,o=0)=>{const n=C[c.i+a]?.[c.j+b],H=n?topY(c)-topY(n):.3,D=Math.max(4,Math.ceil(H/.04))*.045,hw=.265,x0=c.i+.5+(b?o:0),z0=c.j+.5+(a?o:0);\n"
            "        return a?[Math.min(x0+a*.5,x0+a*(.5+D)),Math.max(x0+a*.5,x0+a*(.5+D)),z0-hw,z0+hw]:[x0-hw,x0+hw,Math.min(z0+b*.5,z0+b*(.5+D)),Math.max(z0+b*.5,z0+b*(.5+D))]},\n"
            "      lsMeet=(A,B)=>Math.min(A[1],B[1])>=Math.max(A[0],B[0])-1e-6&&Math.min(A[3],B[3])>=Math.max(A[2],B[2])-1e-6,fR=f=>lsR(f.c,f.a,f.b,f.o||0);")
        SHIFT = ("    /* two flights that still run into one inside corner of a terrace (perpendicular, into the same plot) each move along their face away from the corner, to the far side of the plot (o) */\n"
                 "    LSTAIR.forEach(f=>LSTAIR.forEach(g=>{if(f===g||!f.a===!g.a||f.o||g.o)return;const nf=C[f.c.i+f.a]?.[f.c.j+f.b],ng=C[g.c.i+g.a]?.[g.c.j+g.b];if(!nf||nf!==ng||!lsMeet(fR(f),fR(g)))return;\n"
                 "      const sf=f.a?Math.sign(f.c.j-g.c.j)||1:Math.sign(f.c.i-g.c.i)||1,sg=g.a?Math.sign(g.c.j-f.c.j)||1:Math.sign(g.c.i-f.c.i)||1,O=.225/* its cheek then 1 cm short of the plot's edge */,F=lsR(f.c,f.a,f.b,sf*O),G=lsR(g.c,g.a,g.b,sg*O);\n"
                 "      if(lsMeet(F,G)||LSTAIR.some(h=>h!==f&&h!==g&&(lsMeet(F,fR(h))||lsMeet(G,fR(h)))))return;f.o=sf*O;g.o=sg*O}));")
        DOOR = "else if(!(n.o&&(n.o.k==='b'||n.o.k==='lm')))addLS(c,a,b)});"
        if corner == 'a':
            # the flight joining two levels keeps its other places (best first); where it meets another flight once every door has its own, it moves to the best of them that meets none;
            # two that still meet (no such place) each move along their face away from the corner
            rep("o=cand.get(k);if(!o||sc>o.sc)cand.set(k,{sc,c,n,a,b})", "o=cand.get(k)||[];o.push({sc,c,n,a,b});cand.set(k,o)")
            rep("cand.forEach((v,k)=>{if(done.has(k))return;if(rd(v.n))",
                "cand.forEach((V,k)=>{if(done.has(k))return;V.sort((p,q)=>q.sc-p.sc);const v=V[0];if(rd(v.n))")
            rep("else addLS(v.c,v.a,v.b);done.add(k)})}",
                "else{addLS(v.c,v.a,v.b);const f=LSTAIR.find(f=>f.c===v.c&&f.a===v.a&&f.b===v.b);if(f)f.alt=V.filter(w=>!rd(w.n))/* its other places, best first */}done.add(k)})}")
            rep(DOOR, DOOR + "\n"
                "    /* no two flights meet: a flight joining two levels that meets another (in an inside corner of a terrace it ran into a house's own flight) goes to the best of its other places that meets none */\n"
                "    LSTAIR.forEach(f=>{if(!f.alt||!LSTAIR.some(g=>g!==f&&lsMeet(fR(f),fR(g))))return;const w=f.alt.find(w=>!lsAt(w.c,w.a,w.b)&&!LSTAIR.some(g=>g!==f&&lsMeet(lsR(w.c,w.a,w.b),fR(g))));if(!w)return;\n"
                "      LSK.delete(f.c.i+','+f.c.j+','+f.a+','+f.b);LSK.add(w.c.i+','+w.c.j+','+w.a+','+w.b);f.c=w.c;f.a=w.a;f.b=w.b});\n" + SHIFT)
        else:
            # as placed, but two flights that meet in an inside corner each move along their face away from the corner, to the far side of the plot
            rep(DOOR, DOOR + "\n" + SHIFT)
        rep("LSTAIR.forEach(({c,a,b})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,",
            "LSTAIR.forEach(({c,a,b,o=0})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5+(b?o:0)/* o: moved along its face, away from an inside corner */,z0=WX(c.j)+.5+(a?o:0),")
    return E


HOSP_OLD_DRIVE = ("          {/* [drive] the ロータリー: in on the left, along the door under the canopy, out on the right; the island between carries the walk, a bus and taxi stop */\n",
                  "            {B(.66,.06,.09,kb,.33,-.01,.935);const m=hedgeM(.64,.06,.07);m.position.set(.33,.05,.935);g.add(m)}\n")


def open_block(se):
    return se  # resolved in apply() (start .. end inclusive)


# the hospital's loop with the full front hedge. Local frame: x right, z toward the street, the plot -1..1, its front edge z=1; the hedge x -.95..-.25 at z .93-1.01.
# Shared: the door apron, the drop-off lane along the door (top), the left lane up from a lane that runs behind the hedge (bottom), the island between, the out lane, the car park, its hedged front.
def _hosp(v):
    if v == 1:
        # in at x -.24..-.06, up to the lane behind the hedge, left, up the left lane, right along the door (passengers on the near side), down the out lane at .1..26; the walk between the two gate lanes
        d = dict(GI0='-.24', GI1='-.06', OL0='.1', OL1='.26', IR='.08', WK0='-.04', WK1='.08', P0='.26', NB='3',
                 note="in at the right of the hedge, round behind it and up the left lane; out down the right lane; the walk to the door between the two",
                 BUS='.075', cols1="['#f2f2f2','#d9433b','#2b2f36']", cols2="['#9aa3ad','','#3f6fb5']")
    else:
        # one gate x -.24..+.02: in on its left half, out on its right half; the walk beside the car park (x .04-.16) and a zebra across the out lane to the island
        d = dict(GI0='-.24', GI1='-.11', OL0='-.11', OL1='.02', IR='-.11', WK0='.04', WK1='.16', P0='.18', NB='4',
                 note="one gate: in on its left half, round behind the hedge and up the left lane; out down its right half; the walk beside the car park, a zebra to the island",
                 BUS='-.125', cols1="['#f2f2f2','#d9433b','','#2b2f36']", cols2="['','#9aa3ad','#f2f2f2','#3f6fb5']")
    s = """          {/* [drive] the ロータリー with the full front hedge (later_list 31): __NOTE__. The island carries a bus and taxi stop */
            const LZ0=-.13,LZ1=.08,E0=-.66,E1=-.48,BZ0=.62,BZ1=.8,GI0=__GI0__,GI1=__GI1__,OL0=__OL0__,OL1=__OL1__,AT=.035,LM=(LZ0+LZ1)/2,kb='#dedad2',ad=(x0,x1,z0,z1)=>B(x1-x0,.018,z1-z0,asph,(x0+x1)/2,.008,(z0+z1)/2,{roughness:.9},false),cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026},
              bol=(px,pz,py)=>{CYL(.011,.012,.05,'#5d636b',px,py,pz);CYL(.0125,.0125,.008,'#e8c34a',px,py+.034,pz)},isl=(x0,x1,z0,z1)=>B(x1-x0,.041,z1-z0,'#e4e0d7',(x0+x1)/2,-.006,(z0+z1)/2);
            B(.72,AT-.004,LZ0-tf,'#ecebe6',-.36,.004,(tf+LZ0)/2);
            ad(E0,__P0__,LZ0,LZ1)/* along the door, on to the car park */;for(let q=-.4;q<-.23;q+=.04)B(.022,.0012,LZ1-LZ0-.03,'#f4f4f4',q,.026,LM,{},false);bol(-.7,LZ0-.02,AT);bol(__P0__+.01,LZ0-.02,AT);
            /* the left lane, the lane behind the hedge, the gate's way in; the way out */
            ad(E0,E1,LZ1,BZ1);ad(E1,GI1,BZ0,BZ1);ad(GI0,GI1,BZ1,.984);ad(OL0,OL1,LZ1,.984);B(.024,.052,BZ1-LZ0,kb,E0-.006,-.012,(LZ0+BZ1)/2);
            /* the island inside the loop, the strip between the loop and the hedge, the walk */
            isl(E1,__IR__,LZ1,BZ0);B(GI0-E0+.012,.041,.978-BZ1,'#e4e0d7',(E0+GI0)/2-.006,-.006,(BZ1+.978)/2);isl(__WK0__,__WK1__,__WZ0__,.978);__ZEB__
            /* bus and taxi stop on the island, facing the out lane; a taxi setting down at the door */
            CYL(.005,.005,.26,'#9aa0a8',__BUS__,.035,.2);{const s1=sign('バス','#2a6fd6','#ffffff',.06,.03);s1.position.set(__BUS__+.006,.27,.2);s1.rotation.y=Math.PI/2;const s2=sign('タクシー','#ffffff','#2b2f36',.07,.022);s2.position.set(__BUS__+.006,.232,.2);s2.rotation.y=Math.PI/2}
            cr(-.12,LM,Math.PI/2,'#f2c230');B(.03,.016,.022,'#ffffff',-.12,.13,LM,{},false)};
          /* -- car park with marked bays and an ambulance bay by the wing -- */
          {/* [drive] car park between the loop and the ambulance lane: off the out lane, its front closed by a hedged planter */
            const P0=__P0__,P1=.7,kb='#dedad2',cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026};B(P1-P0,.018,1.184,asph,(P0+P1)/2,.008,.392,{roughness:.9},false);
            {const n=__NB__,w=(P1-P0-.04)/n,x0=P0+.02;[[-.19,.03,Math.PI,__C1__],[.24,.46,0,__C2__]].forEach(([z0,z1,ry,cols])=>{
              for(let u=0;u<=n;u++)B(.008,.0015,z1-z0,'#f4f4f4',x0+u*w,.026,(z0+z1)/2,{},false);cols.forEach((c2,u)=>{if(c2)cr(x0+w*(u+.5),(z0+z1)/2,ry,c2)})})}
            {B(P1-P0-.04,.06,.09,kb,(P0+P1)/2+.01,-.01,.935);const m=hedgeM(P1-P0-.06,.06,.07);m.position.set((P0+P1)/2+.01,.05,.935);g.add(m)}
"""
    if v == 1:
        zeb, wz0 = '', 'BZ0'
        # the walk between the gate lanes joins the island above the lane behind the hedge; the island runs on to the out lane
    else:
        # the walk beside the car park from the door's lane to the street; a zebra from it across the out lane to the island
        zeb = "for(let q=.2;q<.36;q+=.04)B(OL1-OL0-.03,.0012,.022,'#f4f4f4',(OL0+OL1)/2,.026,q,{},false);"
        wz0 = 'LZ1'
    d.update(NOTE=d.pop('note'), ZEB=zeb, WZ0=wz0, C1=d.pop('cols1'), C2=d.pop('cols2'))
    for k, val in d.items():
        s = s.replace('__%s__' % k, val)
    assert '__' not in s.replace('__lg', ''), s
    return s


HOSP_NEW = {1: _hosp(1), 2: _hosp(2)}

STAIRS = r"""    /* every front door can be walked to from a street (later_list 46, 72, 案1): where a door opens onto ground that no street, shared flight of steps or bridge leads to (a terrace or a nook hemmed in
       by cliffs and houses), flights of steps are added from the ground in front of it, level by level, the fewest to ground that is reached (a paddy on the way, on the same level, becomes a plot of grass):
       each terrace with houses gets its way down; no door is turned. A flight from a street or the ground below up to one house's door belongs to that house: it is its own way down, never a neighbour's.
       A house's own plot counts as passable round the house; a flight never starts on a street or lands on a house, a landmark or water, and a flight down to a street is the kind that stands in its own notch.
       In a 山あい town the open mountain (MSET below) keeps its shape and its trees: none of its paddies turns to grass, and a flight from the town's top level (2) up on to its foot (3), where the slope
       meets the town at the flight's own height, keeps its top cell in the mountain, unclaimed (op); a flight that must stand on it or be cut into it costs more, and its cell, though no longer open
       mountain, pulls no ground round it to its level (NEWK below): only the ground touching it rises to its top.
       These flights (nw) move no tree: the trees are placed as if they were not there, and only what then stands on their own cells is cleared */
    yield;{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],rdq=q=>!!q&&(q.t==='road'||q.t==='bridge'),blq=q=>!!q&&!!q.o&&(q.o.k==='b'||q.o.k==='lm'),
        wk=q=>!!q&&!isW(q)&&!q.bsn&&!q.wet&&!q.rail/* never along the railway */&&q.t!=='field'&&q.o?.k!=='lm',lv=q=>Math.round(topY(q)*100),
        mo=q=>T.ter==='山あい'&&q.e>=3&&q.t==='grass'&&!q.wet&&!q.pond&&!q.fld&&!q.bsn&&!q.grv&&!q.rail&&!q.fallc&&!TUN.has(q)&&!STAIRS.has(q)&&(!q.o||q.o.k==='t')&&!LSTAIR.some(e=>!e.op&&(e.c===q||nb(e.c,e.a,e.b)===q))/* open mountain */,
        op=(up,lo)=>mo(up)&&!mo(lo)&&lo.t!=='road'&&up.e===3&&lo.e===2/* up on to the mountain's foot, where its slope meets the town at the flight's top */;
      /* the ground reached from the streets: level steps between plots, the shared flights (not a house's own door flight), the bridges along their roads */
      const reached=()=>{const adj=new Map(),ad=(p,q)=>{if(!p||!q)return;(adj.get(p)||adj.set(p,[]).get(p)).push(q);(adj.get(q)||adj.set(q,[]).get(q)).push(p)};
        L.all.forEach(c=>{if(!wk(c)&&!rdq(c))return;[[1,0],[0,1]].forEach(([a,b])=>{const n=nb(c,a,b);if(!n||!(wk(n)||rdq(n)))return;
          if(c.t==='bridge'||n.t==='bridge'){const br=c.t==='bridge'?c:n,o=br===c?n:c;if(rdq(o)&&(br.dir==='x'||br.dir===(a?'i':'j')))ad(c,n);return}if(lv(c)===lv(n))ad(c,n)})});
        LSTAIR.forEach(({c,a,b})=>{if(c.o?.k!=='b')ad(c,nb(c,a,b))});STAIRS.forEach((e,c)=>{if(typeof c==='object'&&!e.mid)ad(c,nb(c,e.a,e.b))});L.all.forEach(c=>{if(c.fst)ad(c,nb(c,-c.fst[0],-c.fst[1]))});
        const R=new Set(L.all.filter(c=>c.t==='road')),q=[...R];for(let k=0;k<q.length;k++)(adj.get(q[k])||[]).forEach(n=>{if(!R.has(n)){R.add(n);q.push(n)}});return {R,adj}};
      const skip=new Set(),tried=new Map();for(let it=0;it<80;it++){const {R,adj}=reached(),c=L.all.find(c=>{if(c.o?.k!=='b'||skip.has(c))return false;const [a,b]=doorOf(c),n=nb(c,a,b);return !!n&&!isW(n)&&n.t!=='road'&&!R.has(n)});if(!c)break;
        tried.set(c,(tried.get(c)||0)+1);if(tried.get(c)>2){skip.add(c);continue}
        /* from the ground in front of the door (the foot of the flight it gets just below, or a level face), the cheapest way to reached ground: walking is free, each new flight costs, more where it lands on a tree or a paddy or drops far */
        const fl=q=>q.t==='field'&&!q.bsn&&!q.wet&&!(T.ter==='山あい'&&q.e>=3),[da,db]=doorOf(c),s0=[[da,db],...D4].map(([a,b])=>[a,b,nb(c,a,b)]).find(([a,b,n])=>n&&(wk(n)||fl(n))&&!blq(n)&&(Math.abs(topY(n)-topY(c))<.05||a===da&&b===db&&topY(c)-topY(n)>=.05&&topY(c)-topY(n)<=.65))?.[2];if(!s0){skip.add(c);continue}
        const cost=new Map([[s0,0]]),how=new Map(),Q=[s0];let goal=null;
        while(Q.length){let m=0;Q.forEach((u,k)=>{if(cost.get(u)<cost.get(Q[m]))m=k});const u=Q.splice(m,1)[0],cu=cost.get(u);if(R.has(u)){goal=u;break}
          const go=(v,w,e)=>{if(!v||cost.has(v)&&cost.get(v)<=cu+w)return;cost.set(v,cu+w);how.set(v,[u,e]);Q.push(v)};
          (adj.get(u)||[]).forEach(v=>go(v,0,null));
          D4.forEach(([a,b])=>{const v=nb(u,a,b);if(!v)return;const dh=topY(u)-topY(v);
            /* a paddy on the way, on the same level, becomes a plot of grass to cross (as at a flight's foot) */
            if(Math.abs(dh)<.05){if(fl(v))go(v,1500,['f',v]);else if(fl(u)&&(wk(v)&&!blq(v)||v.t==='road'))go(v,0,null);return}
            if(fl(u)||!wk(v)&&v.t!=='road'||Math.abs(dh)>.65)return;
            const [up,lo,sa,sb]=dh>0?[u,v,a,b]:[v,u,-a,-b];if(rdq(up)||blq(up)||blq(lo)||up.bsn||lo.bsn||lo.t==='bridge'||lo.t==='road'&&STAIRS.has(up))return;
            go(v,1000+(lo.o?12:0)+(lo.fld?15:0)+Math.abs(dh)*20+(mo(lo)||mo(up)&&!op(up,lo)?400:0),[up,sa,sb])})}
        if(!goal){skip.add(c);continue}if(fl(s0))s0.t='grass';
        for(let v=goal;how.has(v);v=how.get(v)[0]){const e=how.get(v)[1];if(!e)continue;if(e[0]==='f'){e[1].t='grass';continue}const [up,a,b]=e;if(nb(up,a,b).t==='road')STAIRS.set(up,{a,b,c:[WX(up.i)+.5,WX(up.j)+.5],nw:1});else{const k=LSTAIR.length,o=op(up,nb(up,a,b));addLS(up,a,b);if(LSTAIR.length>k)Object.assign(LSTAIR[k],{nw:1},o?{op:1}:{})}}}}
"""


def apply(src, parts, variant, top='a', corner='a'):
    t = src
    for a, b in edits(parts, variant, top, corner, src):
        if a == '__MOVE_FLIGHT__':
            # the flight's geometry, cut from where the wall is drawn, into wallFlight (one copy)
            i = t.find("/* a tunnel mouth at one end of this stretch of wall")
            j = t.find("st=Lr/ns;", i)
            if i < 0 or j < 0 or t.count('__FLIGHT__') != 1:
                raise SystemExit('flight block not found')
            blk = t[i:j + len("st=Lr/ns;")]
            t = t[:i] + t[j + len("st=Lr/ns;"):]
            t = t.replace('__FLIGHT__', blk.replace('\n            ', '\n      '))
            continue
        if isinstance(a, tuple):
            i = t.find(a[0])
            j = t.find(a[1])
            if i < 0 or j < 0 or t.count(a[0]) != 1 or t.count(a[1]) != 1 or j < i:
                raise SystemExit('block anchor not found exactly once: ' + a[0][:80])
            a = t[i:j + len(a[1])]
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:120]))
        t = t.replace(a, b)
    return t


def main(argv):
    check = '--check' in argv
    parts = ALL
    variant = 1
    top = 'a'
    corner = 'a'
    out = None
    args = []
    k = 0
    while k < len(argv):
        x = argv[k]
        if x == '--check':
            pass
        elif x == '--part':
            k += 1
            parts = [p.strip() for p in argv[k].split(',') if p.strip()]
            bad = [p for p in parts if p not in ALL]
            if bad:
                raise SystemExit('unknown part(s): %s (known: %s)' % (bad, ','.join(ALL)))
        elif x == '--variant':
            k += 1
            variant = int(argv[k])
            if variant not in (1, 2):
                raise SystemExit('--variant must be 1 or 2')
        elif x == '--corner':
            k += 1
            corner = argv[k]
            if corner not in ('a', 'b'):
                raise SystemExit('--corner must be a or b')
        elif x == '--top':
            k += 1
            top = argv[k]
            if top not in ('a', 'b'):
                raise SystemExit('--top must be a or b')
        elif x == '--src':
            k += 1
            args.append(argv[k])
        elif x == '-o':
            k += 1
            out = argv[k]
        else:
            args.append(x)
        k += 1
    if len(args) != 1:
        raise SystemExit(__doc__)
    src = open(args[0], encoding='utf-8').read()
    t = apply(src, parts, variant, top, corner)
    if check:
        print('ok: every anchor found exactly once (%s%s)' % (','.join(parts), ', hedge variant %d' % variant if 'hedge' in parts else ''))
        return
    open(out or args[0], 'w', encoding='utf-8').write(t)
    print('written', out or args[0], len(t))


if __name__ == '__main__':
    main(sys.argv[1:])

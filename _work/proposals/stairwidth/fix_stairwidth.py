#!/usr/bin/env python3
"""[stairwidth] (issue 322 「階段同士を重ねるな」「階段の横幅を狭く」) the flights of steps that join two levels of open ground (LSTAIR: a level's shared flight,
a house's own flight from its door, the flights added so every door can be walked to) are narrower and never meet.

Before: every such flight was .46 wide (.53 with its stone cheeks, over half the plot), centred on its plot; where a shared flight and a house's own flight
came down into the same plot in an inside corner of a terrace they ran into each other (13 of the gate's 160 towns, 陽翔台 among them), leaving a triangle of soil.

  --variant 1  公園の階段: the steps .30 wide (two people abreast; .37 with the cheeks), still centred on the plot (the door); where two flights would meet,
               the shared one moves along its face away from the other, just far enough to leave 12 cm of terrace edge between them (a house's own flight
               and the footpath's stay on their door / path)
  --variant 2  法面の階段 with 袖壁: as 1, and the cheeks are one stone wall each side, 5 cm thick, its top running down 4 cm over the nosings (not a block per step)
  --variant 3  one flight where the way needs it: as 1, but a shared flight that would meet another first goes to the best of its other places on the same
               two levels that meets none (later_ground's --corner a); only where there is none does it move along its face as in 1

  --variant 4  as 1, and (issue 338 「家がないのになんであるの？」) a level's shared flight or wall flight stays only where a walk to a door, a landmark,
               the footpath, a beach umbrella, a boat or an orchard needs it; one that only joins empty lawn terraces goes
  --variant 5  as 3, with the same pruning as 4

  python3 fix_stairwidth.py --src IN -o OUT [--variant 1..5]   write the patched app (default variant 1)
  python3 fix_stairwidth.py --check [--src IN] [--variant N]     only verify every anchor is found exactly once

Supersedes later_ground's part 'lsapart' (same anchors, same problem): apply later_ground with --part not including lsapart.
Writing to the main app (/home/user/name-town/index.html) is refused. Every replacement is exact-once.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

RENDER_OLD = (
    "    /* flights between two terraces: steps stand against the face on the lower ground, climbing along it, with a handrail on the open side */\n"
    "    /* broad flights between two levels of open ground: straight out from the face (from the door, where there is one), stone cheeks stepping down either side */\n"
    "    yield;RVT=1;LSTAIR.forEach(({c,a,b,zp})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),tn=topY(n),H=ty-tn,ns=Math.max(4,Math.ceil(H/.04)),tr=.045,W=zp?.354:.46,ta=b?1:0,tb=a?1:0;\n"
    "      for(let k=0;k<ns;k++){const d=.5+(k+.5)*tr,h=(ns-k)*H/ns,px=x0+a*d,pz=z0+b*d;box(a?tr+.002:W,h,a?W:tr+.002,px,tn,pz,'#d8d0c2');\n"
    "        [-1,1].forEach(sd=>box(a?tr+.002:.035,h+.03,a?.035:tr+.002,px+ta*sd*(W/2+.0175),tn,pz+tb*sd*(W/2+.0175),'#b3aa9b'))}});RVT=0;")


def edits(variant=1):
    E = []
    base, prune = {4: 1, 5: 3}.get(variant, variant), variant >= 4
    rep = lambda a, b: E.append((a, b))
    CW = '.05' if base == 2 else '.035'
    # the flight's width and footprint on the lower ground (from the face to its foot, with its cheeks), and whether two come within g of each other
    rep("LSTAIR.push({c,a,b})};",
        "LSTAIR.push({c,a,b})},\n"
        "      /* [stairwidth] a flight's footprint on the lower ground, in plots: from the face to its foot, its cheeks included, moved along its face by o; two meet when less than g apart */\n"
        "      lsW=f=>f.zp?.354/* as wide as the footpath */:.30/* two people abreast, as a park's flight up a bank */,LSCW=" + CW + "/* its cheeks */,\n"
        "      lsR=(f,c=f.c,a=f.a,b=f.b,o=f.o||0)=>{const n=C[c.i+a]?.[c.j+b],H=n?topY(c)-topY(n):.3,D=Math.max(4,Math.ceil(H/.04))*.045+.006,hw=lsW(f)/2+LSCW,u=(a?c.j:c.i)+.5+o,\n"
        "        d0=a?c.i+.5+a*.5:c.j+.5+b*.5,d1=d0+(a||b)*D,R=[Math.min(d0,d1),Math.max(d0,d1),u-hw,u+hw];return a?R:[R[2],R[3],R[0],R[1]]},\n"
        "      lsMeet=(A,B,g=0)=>Math.min(A[1],B[1])-Math.max(A[0],B[0])>-g-1e-6&&Math.min(A[3],B[3])-Math.max(A[2],B[2])>-g-1e-6;")
    if base == 3:
        # the shared flight keeps its other places on the same two levels (best first)
        rep("o=cand.get(k);if(!o||sc>o.sc)cand.set(k,{sc,c,n,a,b})", "o=cand.get(k)||[];o.push({sc,c,n,a,b});cand.set(k,o)")
        rep("cand.forEach((v,k)=>{if(done.has(k))return;if(rd(v.n))",
            "cand.forEach((V,k)=>{if(done.has(k))return;V.sort((p,q)=>q.sc-p.sc);const v=V[0];if(rd(v.n))")
        rep("else addLS(v.c,v.a,v.b);done.add(k)})}",
            "else{addLS(v.c,v.a,v.b);const f=LSTAIR.find(f=>f.c===v.c&&f.a===v.a&&f.b===v.b);if(f)f.alt=V.slice(1).filter(w=>!rd(w.n))/* [stairwidth] its other places, best first */}done.add(k)})}")
    MOVE = ("    /* [stairwidth] no two flights meet: where two would come within LG of each other (a shared flight and a house's own one, down into one plot in an inside corner of a terrace),\n"
            + ("       the shared one goes to the best of its other places on the same two levels that meets none; where it has none, it moves along its face as below.\n" if base == 3 else "")
            + "       The shared one moves along its face away from the other, just far enough to leave LG of terrace edge between them, its cheek at least 2 cm inside its plot\n"
            "       (and clear of a wall flight's notch strip on the plot above or below); a house's own flight stays on its door and the footpath's on the path */\n"
            "    {const LG=.12,mv=f=>f.c.o?.k!=='b'&&!f.zp,oth=f=>LSTAIR.filter(g=>g!==f),clash=(f,R)=>oth(f).some(g=>lsMeet(R,lsR(g),LG));\n")
    if base == 3:
        MOVE += ("      LSTAIR.forEach(f=>{if(!f.alt||!mv(f)||!clash(f,lsR(f)))return;const w=f.alt.find(w=>!lsAt(w.c,w.a,w.b)&&!clash(f,lsR(f,w.c,w.a,w.b,0)));if(!w)return;\n"
                 "        LSK.delete(f.c.i+','+f.c.j+','+f.a+','+f.b);LSK.add(w.c.i+','+w.c.j+','+w.a+','+w.b);f.c=w.c;f.a=w.a;f.b=w.b});\n")
    MOVE += ("      LSTAIR.forEach(f=>{if(!mv(f))return;const g=oth(f).find(g=>lsMeet(lsR(f),lsR(g),LG));if(!g)return;const k=f.a?2:0,R=lsR(f),G=lsR(g),u=(f.a?f.c.j:f.c.i)+.5,hw=(R[k+1]-R[k])/2,\n"
             "          s=Math.sign(u-(G[k]+G[k+1])/2)||1,o=s*.002+(s>0?G[k+1]+LG-(u-hw):G[k]-LG-(u+hw)),\n"
             "          /* a wall flight's notch along the plot's side it moves toward, on the plot above or below, keeps its strip */nt=[f.c,C[f.c.i+f.a]?.[f.c.j+f.b]].some(q=>stairAt(q,f.a?0:s,f.a?s:0)),\n"
             "          lim=.5-hw-.02-(nt?.17:0);if(Math.abs(o)>lim||clash(f,lsR(f,f.c,f.a,f.b,o)))return;f.o=o})}\n")
    # which flights may go, and what a walk must still reach: v1-3 only the flights on to the mountain, for the doors; v4-5 (issue 338) every shared flight, for every destination
    if prune:
        CAND_L, CAND_S = "f.c.o?.k!=='b'&&!f.zp", "!e.mid&&e.c[0]===WX(c.i)+.5&&e.c[1]===WX(c.j)+.5/* a level's own (not a landmark's, a door's or the footpath's) */"
        GOALX = (",...L.all.flatMap(c=>c.o?.k==='lm'?D4.map(([a,b])=>nb(c,a,b)).filter(wk):c.o&&!['b','t','lamp'].includes(c.o.k)?[c]:[]),...ZPATH.map(z=>z.c)")
        ORDER = (",zone=s=>{const Z=new Set([s]),q=[s];for(let k=0;k<q.length;k++)D4.forEach(([a,b])=>{const n=nb(q[k],a,b);if(n&&!Z.has(n)&&(wk(n)||rdq(n))&&lv(n)===lv(q[k])){Z.add(n);q.push(n)}});return Z},\n"
                 "          use=([,,c,n])=>{const G=new Set(goals()),Z=new Set([...zone(c),...zone(n)]);return [...Z].filter(q=>G.has(q)).length}")
        SORT = ".sort((p,q)=>use(p)-use(q))/* the ones with least round them first */"
        HEAD = ("        /* [stairwidth] (issue 338) a flight that joins two levels of open ground, or a level's wall flight up from a street, stays only where a walk from the streets\n"
                "           to something needs it: a front door, a landmark, the footpath, a beach umbrella, a boat or an orchard; one that only joins empty lawn goes, the ones with\n"
                "           the least round them first (keeping a flight cannot make another one needless, so one pass leaves none that could go) */\n")
    else:
        CAND_L, CAND_S, GOALX, ORDER, SORT = "f.nw&&mt(f.c)", "e.nw&&mt(c)", "", "", ""
        HEAD = ""
    PRUNE = (HEAD +
             "        {const goals=()=>[...fr()" + GOALX + "]" + ORDER + ";\n"
             "        [...LSTAIR.filter(f=>" + CAND_L + ").map(f=>[1,f,f.c,nb(f.c,f.a,f.b)]),...[...STAIRS].filter(([c,e])=>typeof c==='object'&&" + CAND_S + ").map(([c,e])=>[0,e,c,nb(c,e.a,e.b)])]" + SORT + "\n"
             "          .forEach(([ls,f,c])=>{const R0=reached().R,G=goals().filter(n=>R0.has(n)),k=LSTAIR.indexOf(f),ok=()=>G.every(n=>reached().R.has(n));\n"
             "            if(ls){LSTAIR.splice(k,1);if(ok())LSK.delete(c.i+','+c.j+','+f.a+','+f.b);else LSTAIR.splice(k,0,f)}else{STAIRS.delete(c);if(!ok())STAIRS.set(c,f)}})}\n")
    # (issue 327) the open mountain is no way to a door: a door reached only across its slope faces the street below instead; a flight on to the mountain that then serves no door is not built
    rep("const reached=()=>{const adj=new Map(),ad=(p,q)=>{if(!p||!q)return;",
        "const reached=noM=>{const adj=new Map(),ad=(p,q)=>{if(!p||!q||noM&&(mt(p)||mt(q)))return;/* noM: nothing on the mountain (level 3 and up of a 山あい town, grass or trees) is a way */")
    rep("op=(up,lo)=>mo(up)&&", "mt=q=>T.ter==='山あい'&&q.e>=3&&q.t==='grass'&&(!q.o||q.o.k==='t'),op=(up,lo)=>mo(up)&&")
    rep("Object.assign(LSTAIR[k],{nw:1},o?{op:1}:{})}}}}",
        "Object.assign(LSTAIR[k],{nw:1},o?{op:1}:{})}}}\n"
        "      /* [stairwidth] (issue 327) the open mountain is no way to a door: a door reached only across the mountain's slope (up a flight on to its foot) faces instead the street\n"
        "         below it, where it has one (as its neighbours along that street do), and gets its own short flight down the wall; a flight on to the mountain (up from a terrace,\n"
        "         or up the wall from a street) that then serves no door is not built. A door with no street below keeps its way over the mountain */\n"
        "      {const RM=reached(1).R,fr=()=>L.all.filter(c=>c.o?.k==='b').map(c=>{const [a,b]=doorOf(c);return nb(c,a,b)}).filter(n=>n&&!isW(n)&&n.t!=='road');\n"
        "        L.all.forEach(c=>{if(c.o?.k!=='b')return;const [a,b]=doorOf(c),n=nb(c,a,b);if(!n||isW(n)||n.t==='road'||RM.has(n))return;\n"
        "          const d=D4.find(([p,q])=>{const m=nb(c,p,q),dh=m?topY(c)-topY(m):0;return !!m&&m.t==='road'&&!m.rail&&dh>.05&&dh<=.65});if(d)c.door={d,path:[]}});\n"
        + PRUNE + "}}")
    DOOR = "else if(!(n.o&&(n.o.k==='b'||n.o.k==='lm')))addLS(c,a,b)});"
    rep(DOOR, DOOR + "\n" + MOVE)
    if base == 2:
        CHEEK = ("\n      /* 袖壁: one stone wall each side, LSCW thick, standing on the lower ground from the face to 5 mm past the foot, its top 4 cm over the nosings */\n"
                 "      [-1,1].forEach(sd=>{const L=ns*tr+.006,sh=new THREE.Shape([new THREE.Vector2(-.0005,0),new THREE.Vector2(L,0),new THREE.Vector2(L,H/ns+.04),new THREE.Vector2(tr,H+.04),new THREE.Vector2(-.0005,H+.04)]);\n"
                 "        put(TR(new THREE.ExtrudeGeometry(sh,{depth:LSCW,bevelEnabled:false,curveSegments:1}).translate(0,0,-LSCW/2),x0+a*.5+ta*sd*(W/2+LSCW/2),tn,z0+b*.5+tb*sd*(W/2+LSCW/2),Math.atan2(-b,a)),'#b3aa9b')})});RVT=0;")
        STEP_CHEEK = ""
        HEAD = "stone cheek walls (袖壁) either side"
    else:
        CHEEK = "});RVT=0;"
        STEP_CHEEK = ";\n        [-1,1].forEach(sd=>box(a?tr+.002:LSCW,h+.03,a?LSCW:tr+.002,px+ta*sd*(W/2+LSCW/2),tn,pz+tb*sd*(W/2+LSCW/2),'#b3aa9b'))"
        HEAD = "stone cheeks stepping down either side"
    rep(RENDER_OLD,
        "    /* flights between two levels of open ground: straight out from the face (from the door, where there is one), " + HEAD + ";\n"
        "       [stairwidth] lsW(f) wide, moved along the face by o (away from another flight, see above) */\n"
        "    yield;RVT=1;LSTAIR.forEach(f=>{const {c,a,b}=f,o=f.o||0,n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5+(b?o:0),z0=WX(c.j)+.5+(a?o:0),ty=topY(c),tn=topY(n),H=ty-tn,ns=Math.max(4,Math.ceil(H/.04)),tr=.045,W=lsW(f),ta=b?1:0,tb=a?1:0;\n"
        "      for(let k=0;k<ns;k++){const d=.5+(k+.5)*tr,h=(ns-k)*H/ns,px=x0+a*d,pz=z0+b*d;box(a?tr+.002:W,h,a?W:tr+.002,px,tn,pz,'#d8d0c2')" + STEP_CHEEK + "}" + CHEEK)
    return E


def apply(t, variant=1):
    for a, b in edits(variant):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:120]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=(1, 2, 3, 4, 5))
    A = ap.parse_args()
    t = apply(open(A.src, encoding='utf-8').read(), A.variant)
    if A.check:
        print('ok: every anchor found exactly once (variant %d)' % A.variant)
        return
    if not A.out:
        raise SystemExit('give -o OUT')
    if os.path.realpath(A.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app')
    open(A.out, 'w', encoding='utf-8').write(t)
    print('written', A.out, len(t))


if __name__ == '__main__':
    main()

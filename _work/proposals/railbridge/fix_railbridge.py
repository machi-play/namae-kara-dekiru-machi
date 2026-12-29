#!/usr/bin/env python3
"""[railbridge] the railway bridge of fix_trackends.py (線路の橋) and the track from it to the station: to-do B18 and B19.

  python3 fix_railbridge.py --src IN [--variant 1|2] [--part piers,colour,join] [--sleeper dark|pale] -o OUT
  python3 fix_railbridge.py --src IN [--variant 1|2] [--part ...] [--sleeper ...] --check     only verify the anchors; writes nothing

The bridge with piers is the one fix_trackends.py builds (the released app has only a plate on the water). IN may be the app with
fix_trackends.py already applied, or without it: then --variant 1 (plate girders) or 2 (pony truss) is needed and that patch is applied
first (from /home/user/proposals/trackends), exactly as its own script would.

  piers   (B18) what was wrong: each pier was a slim shaft hidden under a thin wide cap (12 x 52 cm in the app's units, 1.6 cm thick) of
          near-white concrete, 6.6 cm over the river, with a white ring of foam on the water round it. From above only the cap and the
          ring showed: a white board lying on the water, nothing going down. (The river is 94% opaque by design, so nothing under its
          surface can show; the pier has to read as a column above the water.)
          Now a pier is one solid wall pier with rounded ends: a footing of damp, darker concrete comes up out of the bed and ends
          1.5 cm over the water; on it the shaft, battered (wider at the foot than at the top, so its sloping faces show from above),
          up to the bearings. No cap, no foam ring. The shaft reaches out under the overhead line's mast as the cap did. The pier at the
          island's edge still stands inside the island (its footing 4 mm inside the cut).
  colour  (B19) what was wrong: two pieces of code draw sleepers: the line's own track (the station plot and every land cell:
          '#7a6a58' on pale ballast) and the bridge's timbers ('#5b4a3c'). The rails were one colour already ('#c3c7cd' everywhere).
          --sleeper dark (default): the line's sleepers take the bridge's dark brown (the station side is where the user saw the
          colour change; dark timber also reads better on the pale ballast). --sleeper pale: the bridge's timbers take the line's
          colour instead, the rest of the line as released.
  join    (B19) what was wrong: the running rails did run on from the bridge to the station at one gauge and height (same boxes, end to
          end), but the bridge also carried a pair of guard rails (護輪軌条) inside them, which stopped dead at the bank: four rails
          became two, and the two that went on looked offset from the four. The guard rails are taken out: two rails, one line, from
          the bridge through the open track into the station.

Nothing random is drawn or moved: the town's layout is unchanged. Every anchor must occur exactly once.
"""
import argparse, hashlib, importlib.util, pathlib, sys

TRACKENDS = '/home/user/proposals/trackends/fix_trackends.py'
MARK = "/* [trackends] a low railway bridge"

# ---------------------------------------------------------------- piers
P_DOC_A = ("concrete piers (橋脚: round-ended, a hammerhead cap; the cap reaches out under the mast) standing "
           "1 cm into the bed every half cell (spans of about 16 m), the last one 7 cm inside the island's edge where the bridge runs off the island (on beyond it, cut off with "
           "the island); a ring of foam where a pier meets a river; the spans")
P_DOC_B = ("concrete piers (橋脚) standing "
           "1 cm into the bed every half cell (spans of about 16 m), the last one 7 cm inside the island's edge where the bridge runs off the island (on beyond it, cut off with "
           "the island); the spans")
P_RIV_A = "SEAT=-.018,CON='#b8b3a8',riv=R.cells.slice(k,e+1).every(q=>q.t==='river'),"
P_RIV_B = "SEAT=-.018,CON='#b8b3a8',"
P_PIER_A = ("pier=u=>{const h=SEAT-.016-bd+.01;add(new THREE.ExtrudeGeometry(stad(.17,.05),{depth:h,bevelEnabled:false,curveSegments:10}).rotateX(-Math.PI/2),CON,X(u),bd-.01,TZ);"
            "B(.12,.016,CW,CON,X(u),SEAT-.016,TZ+CZ);if(u%1!==.5||n===1&&!edge)mast(X(u));"
            "if(riv){const o=stad(.17,.066);o.holes.push(stad(.17,.053));add(new THREE.ShapeGeometry(o,10).rotateX(-Math.PI/2),'#eef7f5',X(u),wl+.003,TZ,{},false)}};")
P_PIER_B = ("/* [railbridge] a pier is a solid wall pier with rounded ends that visibly stands in the water (the old one was a slim shaft under a thin wide cap: from above, a "
            "white board on the water): a footing of damp, darker concrete from the bed to 1.5 cm over the water, and on it the shaft, battered from 6.2 cm (half width) at its "
            "foot to 4 cm at the bearings, so its faces show from above; 2 cm off the track's centre line toward the masts' side, so the mast stands on its top */"
            "pier=u=>{const ft=wl+.015,f=.062/.04,sh=new THREE.ExtrudeGeometry(stad(.225,.04),{depth:SEAT-ft,bevelEnabled:false,curveSegments:10}).rotateX(-Math.PI/2),p=sh.attributes.position;"
            "for(let i=0;i<p.count;i++)if(p.getY(i)<1e-6){const z=p.getZ(i),zc=Math.max(-.225,Math.min(.225,z));p.setXYZ(i,p.getX(i)*f,0,zc+(z-zc)*f)}sh.computeVertexNormals();"
            "add(new THREE.ExtrudeGeometry(stad(.225,.066),{depth:ft-bd+.01,bevelEnabled:false,curveSegments:10}).rotateX(-Math.PI/2),'#8f8b82',X(u),bd-.01,TZ-.02);"
            "add(sh,CON,X(u),ft,TZ-.02);if(u%1!==.5||n===1&&!edge)mast(X(u))};")
# the cap's width and offset, per variant of fix_trackends.py (exactly one of the two is in the app)
P_CAP = [("const MZ=TZ-.22,CW=.5,CZ=0,BZ=[TZ-.085,TZ+.085],GR='#8c3b2e',", "const MZ=TZ-.22,BZ=[TZ-.085,TZ+.085],GR='#8c3b2e',"),
         ("const MZ=TZ-.25,CW=.52,CZ=-.02,BZ=[TZ-.2,TZ+.2],GR='#6e767f',", "const MZ=TZ-.25,BZ=[TZ-.2,TZ+.2],GR='#6e767f',")]

# ---------------------------------------------------------------- colour
DARK, PALE = "'#5b4a3c'", "'#7a6a58'"
C_LINE_A = "B(.025,.008,cut&&Math.abs(xq)<PW?.2:.24,'#7a6a58',xq,y0+.006,TZ,{},false)}"
C_LINE_B = ("/* [railbridge] sleepers of one colour along the whole line: the dark brown of the bridge's timbers */"
            "B(.025,.008,cut&&Math.abs(xq)<PW?.2:.24,'#5b4a3c',xq,y0+.006,TZ,{},false)}")
C_BR_A = "for(let q=0;q<20;q++)B(.024,.014,.28,'#5b4a3c',x0+.025+q*.05,.04,TZ,{},false);"
C_BR_B = ("/* [railbridge] the timbers in the colour of the line's sleepers */"
          "for(let q=0;q<20;q++)B(.024,.014,.28,'#7a6a58',x0+.025+q*.05,.04,TZ,{},false);")

# ---------------------------------------------------------------- join
J_DOC_A = "bridge timbers on the steel (no ballast), the running rails, guard rails (護輪軌条) inside them */"
J_DOC_B = ("bridge timbers on the steel (no ballast) and the running rails, the same two rails as on the land cells either side ([railbridge] no guard rails inside them: "
           "they stopped dead at the bank, so the rails seemed to break off there) */")
J_RAIL_A = ("[-1,1].forEach(e=>{B(1,.012,.012,'#c3c7cd',lx,RBOT,TZ+e*.07,{metalness:.7,roughness:.3},false);"
            "B(1,.007,.01,'#8f939a',lx,.054,TZ+e*.045,{metalness:.6,roughness:.4},false)});DECK(lx)}")
J_RAIL_B = "[-1,1].forEach(e=>B(1,.012,.012,'#c3c7cd',lx,RBOT,TZ+e*.07,{metalness:.7,roughness:.3},false));DECK(lx)}"

PARTS = ('piers', 'colour', 'join')


def reps(t, parts, sleeper):
    r = []
    if 'piers' in parts:
        cap = [c for c in P_CAP if t.count(c[0]) == 1]
        if len(cap) != 1:
            sys.exit('piers: the cap constants of exactly one variant of fix_trackends.py must be in the app (found %d)' % len(cap))
        r += [(P_DOC_A, P_DOC_B), (P_RIV_A, P_RIV_B), (P_PIER_A, P_PIER_B), cap[0]]
    if 'colour' in parts:
        r.append((C_LINE_A, C_LINE_B) if sleeper == 'dark' else (C_BR_A, C_BR_B))
    if 'join' in parts:
        r += [(J_DOC_A, J_DOC_B), (J_RAIL_A, J_RAIL_B)]
    return r


def with_trackends(t, variant):
    """The app with fix_trackends.py's bridge: as given if it is there, else that patch applied first."""
    if t.count(MARK) == 1:
        return t
    if t.count(MARK):
        sys.exit('fix_trackends.py seems applied more than once')
    if not variant:
        sys.exit('the source has no fix_trackends.py bridge: give --variant 1 or 2 to apply it first')
    spec = importlib.util.spec_from_file_location('fix_trackends', TRACKENDS)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for o, n in m.REPS[variant]:
        if t.count(o) != 1:
            sys.exit('fix_trackends.py anchor not exactly once: ' + o[:70])
        t = t.replace(o, n)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', type=int, choices=(1, 2), help='fix_trackends.py variant to apply first when the source lacks it')
    ap.add_argument('--part', default=','.join(PARTS))
    ap.add_argument('--sleeper', default='dark', choices=('dark', 'pale'))
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    parts = [p for p in a.part.split(',') if p]
    if not parts or any(p not in PARTS for p in parts):
        sys.exit('--part: any of ' + ','.join(PARTS))
    src = pathlib.Path(a.src).read_text(encoding='utf8')
    print('src', a.src, 'md5', hashlib.md5(src.encode('utf8')).hexdigest())
    t = with_trackends(src, a.variant)
    R = reps(t, parts, a.sleeper)
    bad = [o[:70] for o, _ in R if t.count(o) != 1]
    if bad:
        sys.exit('anchors not exactly once: ' + ' | '.join(bad))
    if a.check:
        print('check ok: %d anchors, each exactly once (parts %s)' % (len(R), ','.join(parts)))
        return
    if not a.out:
        sys.exit('-o OUT needed')
    out = pathlib.Path(a.out).resolve()
    if str(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in R:
        t = t.replace(o, n)
    out.write_text(t, encoding='utf8')
    print('wrote', out)


if __name__ == '__main__':
    main()

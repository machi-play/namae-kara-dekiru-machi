#!/usr/bin/env python3
"""[stationpoke] three small fixes to the station (駅) and its way to the platform; each part can be applied on its own.

  python3 fix_stationpoke.py [--src index.html] [--part roof,slope,door] -o OUT   write the patched app (never under /home/user/name-town)
  python3 fix_stationpoke.py --check [--src index.html] [--part ...]             only verify that every anchor occurs exactly once; writes nothing

  roof  (「飛び出しているのが違和感」) the station house's ridge cap, a dark bar 2 cm square, lay 2-4 cm below the roof's ridge, inside the roof, and 1 cm longer
        than the roof at each end, so all that showed of it were its two ends sticking out of the gables just under the apex (at the platform-side corner in the
        user's view). Now it is a slim ridge cap sitting on the ridge (4 mm proud of it, a shade darker than the roof, paler under snow),
        overhanging each gable by 5 mm.
  slope (「スロープが最後に水平になってないんだよね」) the ramp from the landing outside the back door up to the platform ran on a slope until 6 cm before its
        end, so it seemed to run straight into the platform. Now it starts level for 5 cm past the door landing, climbs (a touch steeper: 1:5.4 instead of 1:5.7),
        and ends in a level landing (踊り場) 15 cm long at the platform's height (x .40 to .55), reaching 12 cm further past the house's corner; the platform keeps
        its length. The one-piece rail of fix_slope_rail.py (案1) follows it: level past the foot, up the slope, level along the landing, round the corner along
        the landing's open end on to the platform, its end bent down to the floor; the 点状 blocks move to where the landing meets the platform.
        Needs fix_slope_rail.py's rail: applied to a source without it, that patch is applied first (from /home/user/proposals/sloperail).
  door  (「ここの扉も少し雑」) the glazed door in the back wall (station house to platform) was one pale pane laid on the wall with a centre bar and a thick bar
        across its top, no frame at its sides or foot. Now it is a pair of aluminium-framed glass doors set in the wall opening as the front entrance's: a jamb
        and head frame standing out of the wall, each leaf framed (stiles, bottom rail, a mid rail), pull handles at the meeting stiles, and behind the glass the
        lit lobby (the front doors' sfLobby: glowing at dusk and night).
"""
import argparse, hashlib, importlib.util, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')
MAIN = os.path.join(MAIN_DIR, 'index.html')
SLOPERAIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix_slope_rail.py')  # [merge49 snapshot] was /home/user/proposals/sloperail/fix_slope_rail.py (copied beside it)

# ---------------------------------------------------------------- roof
A_ROOF = "B(W+.16,.02,.02,'#3b4049',0,WT+.12,SZ);return WT-.004};"
B_ROOF = ("/* [stationpoke] the ridge cap (棟) sits on the ridge (its apex at WT+.158): 1.8 cm wide, 4 mm proud of the apex, its foot 1 mm into both slopes, a shade"
          " darker than the roof (paler under snow), overhanging each gable by 5 mm (the old dark bar lay 2-4 cm under the ridge, inside the roof, and only its"
          " ends stuck out of the gables as two dark blocks) */"
          "B(W+.15,.011,.018,winter?'#cdd3da':'#4b535e',0,WT+.151,SZ);return WT-.004};")
ROOF = [(A_ROOF, B_ROOF)]

# ---------------------------------------------------------------- slope
A_HR = "hr=x=>FL+Math.min(1,(x+.03)/.4)*(PT-FL);"
B_HR = ("hr=x=>FL+Math.min(1,Math.max(0,(x-.02)/.38))*(PT-FL)/* [stationpoke] the ramp's floor: level (FL) for 5 cm past the door landing, up to .40, then level"
        " (PT) along its top landing to .55 */;")
A_RAMP = ("{const s=new THREE.Shape([new THREE.Vector2(-.03,.03),new THREE.Vector2(.43,.03),new THREE.Vector2(.43,PT),new THREE.Vector2(.37,PT),"
          "new THREE.Vector2(-.03,FL)]);add(new THREE.ExtrudeGeometry(s,{depth:.18,bevelEnabled:false}),pv,0,0,-.07)}")
B_RAMP = ("/* [stationpoke] the ramp (スロープ) as barrier-free ramps are built: a level start beside the door landing, the slope, and a level landing (踊り場) at the"
          " platform's height at its top, 15 cm long (x .40 to .55: past the house's corner, beside the platform, which keeps its length) */"
          "{const s=new THREE.Shape([new THREE.Vector2(-.03,.03),new THREE.Vector2(.55,.03),new THREE.Vector2(.55,PT),new THREE.Vector2(.40,PT),"
          "new THREE.Vector2(.02,FL),new THREE.Vector2(-.03,FL)]);add(new THREE.ExtrudeGeometry(s,{depth:.18,bevelEnabled:false}),pv,0,0,-.07)}")
A_RRAIL = ("            /* the ramp's rail on the house side: level past the foot over the landing, up the ramp, level past its top, round the corner and along the top's open end on to the platform */\n"
           "            rail([[-.0525,FL-.001,.1],[-.0525,FL+.08,.1],[-.03,FL+.08,.1],[.37,PT+.08,.1],[.425,PT+.08,.1,.02],[.425,PT+.08,-.0925],[.425,PT-.001,-.0925]],[[.2,hr(.2),.1,hr(.2)+.08],[.425,PT,.01,PT+.08]]);\n")
B_RRAIL = ("            /* the ramp's rail on the house side: level past the foot over the landing and the ramp's level start, up the ramp, level along its top landing ([stationpoke]),"
           " round the corner and along the landing's open end on to the platform */\n"
           "            rail([[-.0525,FL-.001,.1],[-.0525,FL+.08,.1],[.02,FL+.08,.1],[.40,PT+.08,.1],[.525,PT+.08,.1,.02],[.525,PT+.08,-.0925],[.525,PT-.001,-.0925]],"
           "[[.21,hr(.21),.1,hr(.21)+.08],[.465,PT,.1,PT+.08],[.525,PT,.01,PT+.08]]);\n")
A_TAC = "svRun('x',.3725,.4175,-.095,-.0725,0);/* 点状 at the ramp's top, where it meets the platform */"
B_TAC = "svRun('x',.4325,.5225,-.095,-.0725,0);/* 点状 at the ramp's top landing, where it meets the platform ([stationpoke]) */"
SLOPE = [(A_HR, B_HR), (A_RAMP, B_RAMP), (A_RRAIL, B_RRAIL), (A_TAC, B_TAC)]

# ---------------------------------------------------------------- door
A_DOOR = ("add(new THREE.BoxGeometry(.14,.143,.006),lit?winLit:'#a9c6dc',-.15,FL+.0745,BZ-.004,lit?emis:{roughness:.15},false);"
          "B(.006,.15,.008,'#7d858f',-.15,FL,BZ-.008,{},false);B(.16,.012,.012,'#7d858f',-.15,FL+.15,BZ-.006,{},false);")
B_DOOR = ("/* [stationpoke] the back door: a pair of aluminium-framed glass doors set in the wall opening, as the front entrance's: the lit lobby behind the glass"
          " (3 mm inside the frame's face), a jamb and head frame 12 mm deep standing out of the wall, each leaf framed (stiles, a bottom rail, a mid rail) 3-9 mm"
          " out, pull handles at the meeting stiles */"
          "{const DX=-.15,DW=.14,DH=.15,AL='#b9bfc6',AM={metalness:.5,roughness:.35};sfLobby('back door glass',DW,DH,DX,FL+DH/2,BZ-.003,{ry:Math.PI,gates:false,board:false});"
          "sfFrame('back door frame',DX,FL,DW,DH,BZ-.012,.007,.012,AL,Object.assign({noBottom:true},AM));"
          "sB('back door leaf',DW,.012,.006,AL,DX,FL,BZ-.006,AM,false);sB('back door leaf',DW,.006,.006,AL,DX,FL+DH-.006,BZ-.006,AM,false);"
          "sB('back door leaf',DW,.004,.006,AL,DX,FL+.052,BZ-.006,AM,false);"
          "[-1,0,1].forEach(s=>sB('back door leaf',s?.006:.008,DH-.018,.006,AL,DX+s*(DW/2-.003),FL+.012,BZ-.006,AM,false));"
          "[-.0035,.0035].forEach(o=>{sRod('back door handle',DX+o,FL+.065,BZ-.0125,DX+o,FL+.11,BZ-.0125,.0016,'#e4e7ea');"
          "[.07,.105].forEach(h=>sB('back door handle',.002,.003,.004,'#e4e7ea',DX+o,FL+h,BZ-.0105,{},false))})}")
DOOR = [(A_DOOR, B_DOOR)]

PARTS = {'roof': ROOF, 'slope': SLOPE, 'door': DOOR}


def load_sloperail():
    spec = importlib.util.spec_from_file_location('fix_slope_rail', SLOPERAIL)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.edits()


def plan(t, parts):
    """the edits to apply, in order; the slope part brings in fix_slope_rail.py's rail where it is not there yet"""
    E = []
    for p in parts:
        if p == 'slope' and t.count(A_RRAIL) == 0:
            sr = load_sloperail()
            if all(t.count(a) == 1 for a, _ in sr):
                print('slope: fix_slope_rail.py (案1 rail) not in the source: applied first')
                E += sr
        E += PARTS[p]
    return E


def run(t, E):
    for a, b in E:
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor not exactly once (x%d): %s' % (n, a[:100]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--part', default='roof,slope,door', help='comma list of roof, slope, door (default: all)')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    parts = [p.strip() for p in a.part.split(',') if p.strip()]
    for p in parts:
        if p not in PARTS:
            sys.exit('unknown part %r (roof, slope, door)' % p)
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest(), 'parts', ','.join(parts))
    E = plan(t, parts)
    out = run(t, E)  # every anchor checked exactly once, in order
    if a.check:
        print('check ok: %d anchor(s), each exactly once' % len(E))
        return
    if not a.out:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.out)
    if o == MAIN_DIR or o.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under %s: give -o with another path' % MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(out)
    print('wrote', o, 'md5', hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

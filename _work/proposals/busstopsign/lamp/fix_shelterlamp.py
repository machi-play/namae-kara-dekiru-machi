#!/usr/bin/env python3
"""[shelterlamp] light for the バス停's shelter (上屋) and the 自転車置き場's cycle port (サイクルポート) at dusk and night.

  python3 fix_shelterlamp.py --variant N --src IN -o OUT   write the patched app
  python3 fix_shelterlamp.py --check [--src IN]            only verify every anchor of every variant is found exactly once; writes nothing

  --variant 0  the app unchanged (現在: only the street lamps along the street light the lots; their heads stand 5.8 m up, above the
               roofs (2.7-2.8 m), so nothing lights the bench or the bikes under the roof)
  --variant 1  屋根裏の照明: a slim LED fixture fitted under each roof (one along the shelter, two between the port's arms), a pool of
               light on the floor under the roof
  --variant 2  低い歩道灯: a 3.4 m footway lamp standing at the open end of the shelter / the front corner of the port, its head on a short
               arm just outside the roof's edge, lighting the front of the bench and of the bikes
  --variant 3  ソーラー式の照明: a small solar panel tilted on the roof (as on country bus shelters and small cycle ports) feeding one
               small LED under the roof, a smaller pool of light

The street lamps themselves are not moved: they stand on the street's pavement and their heads never come over a lot's roof
(checked over the probe towns: none within .25 of a roof); seen from above and in front, a head 5.8 m up in front of a roof only
looks as if it hung at the roof's edge. Lights are drawn only at dusk and night as lit (the lamp heads' material, a pool
on the ground); by day the fixtures are plain. Nothing here draws from the town's random streams.
"""
import argparse, os, sys

ROOT = '/home/user/name-town'

A_BUS = "Bx(.46,.012,.17,.12,.268,.37,'#8d949c');Bx(.4,.17,.006,.12,.05,.3,'#d5e3ea',false);"
A_BIKE = ("Bx(.8,.01,.44,0,0,-.17,'#c9c6bf',false);[-.36,0,.36].forEach(s=>{Cy(.009,.245,8,s,.01,-.37,'#8d949c');Bx(.02,.012,.42,s,.248,-.17,'#8d949c')});"
          "Bx(.82,.012,.44,0,.26,-.17,'#a9b4bd');")
# the helpers go with the lot drawer's own (dnDraw), after the bench
A_DEF = "M(.012,.042,.04,'#4a4f57',e*.07,0,0);M(.012,.05,.008,'#4a4f57',e*.07,.054,-.026)})};\n"

# a fixture's lit face: the lamp heads' material at dusk and night (a glow only on the footway lamp's open head), a plain light grey by day; a pool of light on the floor
H_LIT = ("    /* [shelterlamp] a light fitted to a lot's roof or post (s,y,t its underside's middle; w across s, d along t): lit like the street lamps' heads at dusk and night, a pool of light (radius r) on the floor at fy, and with gl a glow round it (only where nothing is over it: a glow's sprite would stand through a roof) */\n"
         "    LT=(w,d,s,y,t,r,fy,gl=0)=>{put(at(new THREE.BoxGeometry(w,.005,d).translate(0,.0025,0),s,y,t),lit?winLit:'#eef1f4',lit?lampE:{},false);const [x,z]=W(s,t);if(gl)glow(x,ty+y,z,.16+r*.2);pool(x,ty+fy,z,r*2)},\n")
# 3: a solar panel tilted toward the street on two little brackets on a roof whose top is at y (w across, d deep, its middle at s,t)
H_SOL = ("    /* [shelterlamp] a small solar panel on a roof whose top is at y: tilted .3 rad toward the street on a bracket at each edge, w across, d deep, its middle at (s,t) */\n"
         "    SOL=(w,d,s,t,y)=>{const a=.3,c=Math.cos(a)*d/2,h=Math.sin(a)*d/2,y0=y+.006+h;Bx(.008,h*2+.004,.008,s-w*.35,y,t-c+.002,'#9aa1a8');Bx(.008,.004,.008,s-w*.35,y,t+c-.002,'#9aa1a8');Bx(.008,h*2+.004,.008,s+w*.35,y,t-c+.002,'#9aa1a8');Bx(.008,.004,.008,s+w*.35,y,t+c-.002,'#9aa1a8');\n"
         "      put(at(new THREE.BoxGeometry(w,.004,d).rotateX(a),s,y0,t),'#2f3f58');put(at(new THREE.BoxGeometry(w+.006,.003,d+.006).rotateX(a).translate(0,-.004,0),s,y0,t),'#c9ced3')},\n")
# 2: a footway lamp: a post on a small foot, a short arm toward -s, a flat head with its lit lens under it
H_FW = ("    /* [shelterlamp] a footway lamp (歩道灯) standing at (s,t) on a floor at fy: a 3.3 m post, a 7 cm arm toward -s, a flat head (lens 3.2 m up), its light pooled round the head's foot */\n"
        "    FW=(s,t,fy,r)=>{Cy(.012,.006,10,s,fy,t,'#6a7179');Cy(.0055,.32,8,s,fy+.006,t,'#5f666e');rod([s,fy+.318,t],[s-.06,fy+.33,t],.004,'#5f666e');Bx(.034,.012,.02,s-.07,fy+.322,t,'#5f666e');LT(.026,.014,s-.07,fy+.317,t,r,fy,1)},\n")

V = {
 1: dict(defs=H_LIT,
         bus="/* [shelterlamp] an LED fixture under the shelter's roof, over the bench's front */LT(.28,.014,.12,.263,.4,.42,.018);",
         bike="/* [shelterlamp] two LED fixtures under the port's roof, between its arms */[-.18,.18].forEach(s=>LT(.014,.3,s,.255,-.17,.5,.01));"),
 2: dict(defs=H_LIT + H_FW,
         bus="/* [shelterlamp] a footway lamp at the shelter's open end, its head just outside the roof's end */FW(.45,.44,.018,.55);",
         bike="/* [shelterlamp] a footway lamp at the port's front corner, its head in front of the roof's edge */FW(.45,.12,0,.75);"),
 3: dict(defs=H_LIT + H_SOL,
         bus="/* [shelterlamp] a solar panel on the shelter's roof, a small LED under it */SOL(.14,.08,.2,.37,.28);LT(.06,.014,.12,.263,.4,.3,.018);",
         bike="/* [shelterlamp] a solar panel on the port's roof, a small LED under it */SOL(.2,.12,-.18,-.17,.272);LT(.06,.014,.18,.255,-.17,.38,.01);"),
}
VARIANTS = [0] + sorted(V)


def edits(v):
    if v == 0:
        return []
    c = V[v]
    d = c['defs'].rstrip(',\n')
    return [(A_DEF, A_DEF[:-3] + '},\n' + d + ';\n'), (A_BUS, A_BUS + c['bus']), (A_BIKE, A_BIKE + c['bike'])]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            sys.exit('anchor found %d times: %r' % (n, a[:90]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=os.path.join(ROOT, 'index.html'))
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in VARIANTS:
            apply(src, edits(v))
        print('ok: every anchor found once, variants', VARIANTS)
        return
    if a.variant is None or not a.out:
        ap.error('--variant N and -o OUT are needed (or --check)')
    out = os.path.realpath(a.out)
    if out == ROOT or out.startswith(ROOT + os.sep):
        sys.exit('refusing to write under ' + ROOT)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()

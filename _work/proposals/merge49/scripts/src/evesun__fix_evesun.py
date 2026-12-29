#!/usr/bin/env python3
"""夕方の太陽: the evening sun's disc read pale cream, almost white, in its glow. Each variant makes the setting sun orange,
as a real sun low over the horizon: a warm orange disc with a slightly yellower centre, in an orange glow that turns red-orange
as it fades out. The morning sun (and a winter-morning disc, if fix_wintermorning.py is applied first) is unchanged.

v1 やわらかいオレンジ: a soft orange disc in a light orange glow; on the screen (after the dusk's tone mapping) about #eacb8a
   at the centre to #f0a95f at the rim.
v2 こいオレンジ: a deeper orange disc in a red-orange glow, closer to a real sunset; on the screen about #eeb86d at the centre
   to #ee8b46 at the rim.
v3 うすいオレンジ: about halfway from the old cream disc to v1: a pale apricot disc in a light peach-orange glow; on the screen
   about #e7d6aa at the centre to #ebc489 at the rim.
v4 ほんのりオレンジ: about a third of the way: a cream disc with just a hint of orange at the rim; on the screen about #e6dec6
   at the centre to #e8cfa5 at the rim.
(The colours below are stronger than those on the screen: the filmic tone mapping lightens and pales them.)
usage: fix_evesun.py --check [--src IN] | --variant 1|2|3|4 [--src IN] -o OUT   (never writes into /home/user/name-town/)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)

# per variant: the glow's stops (centre, halo, fading edge) and the disc's (centre, middle, rim)
V = {
    1: dict(glow=("rgba(255,187,102,.95)", "rgba(254,150,80,.6)", "rgba(250,120,80,0)"), disc=("#ffbb66", "#fda25a", "#fe8b48")),
    2: dict(glow=("rgba(255,157,81,.95)", "rgba(245,120,65,.6)", "rgba(235,95,70,0)"), disc=("#ff9d51", "#f9803f", "#ee7039")),
    3: dict(glow=("rgba(255,206,131,.95)", "rgba(255,170,100,.6)", "rgba(255,150,100,0)"), disc=("#fdd086", "#ffbe78", "#ffae68")),
    4: dict(glow=("rgba(255,218,150,.95)", "rgba(255,184,114,.6)", "rgba(255,155,106,0)"), disc=("#fff0c4", "#ffe4a8", "#fdcc8c")),
}

GLOW = ("gl.addColorStop(0,'rgba(255,224,160,.95)');gl.addColorStop(.06,'rgba(255,190,120,.6)');"
        "gl.addColorStop(.2,'rgba(255,160,110,0)');gl.addColorStop(1,'rgba(255,160,110,0)')}")
# the disc as in main, and as fix_wintermorning.py (variants 1 and 3) leaves it
DISC = "if(eve){g.fillStyle='#fff1c9';g.beginPath();g.arc(o,o,7,0,7);g.fill()}"
DISC_WM = "if(eve||tkey(T)==='冬の朝'){g.fillStyle='#fff1c9';g.beginPath();g.arc(o,o,eve?7:19,0,7);g.fill()}"
NOTE = "/* [evesun] the setting sun is orange: a slightly yellower centre to an orange rim */"


def reps(v, t):
    a, b, c = V[v]['glow']
    d0, d1, d2 = V[v]['disc']
    grad = f"const d=g.createRadialGradient(o,o,0,o,o,7);d.addColorStop(0,'{d0}');d.addColorStop(.55,'{d1}');d.addColorStop(1,'{d2}');"
    r = [(GLOW, f"/* [evesun] an orange glow, red-orange where it fades */gl.addColorStop(0,'{a}');gl.addColorStop(.06,'{b}');"
                f"gl.addColorStop(.2,'{c}');gl.addColorStop(1,'{c}')}}")]
    if DISC_WM in t:
        r.append((DISC_WM, "if(eve||tkey(T)==='冬の朝'){" + NOTE + "let f='#fff1c9';if(eve){" + grad + "f=d}"
                  "g.fillStyle=f;g.beginPath();g.arc(o,o,eve?7:19,0,7);g.fill()}"))
    else:
        r.append((DISC, "if(eve){" + NOTE + grad + "g.fillStyle=d;g.beginPath();g.arc(o,o,7,0,7);g.fill()}"))
    return r


def apply(t, v):
    for a, b in reps(v, t):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, choices=sorted(V))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in V:
            assert apply(t, v).count('\n') == t.count('\n')
        print('check ok', sorted(V))
        return
    if not a.variant or not a.o:
        sys.exit('give --variant 1|2|3|4 and -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[parkjoin] 月極駐車場: the lot's asphalt runs right up to the street's pavement (no strip of lawn between),
the pavement is dropped across the entrance (切り下げ) to just under the lot's asphalt, and the 月極 sign stands on the
asphalt corner at the street edge.

usage: fix_parkjoin.py [--check] [--src MAIN] [-o OUT]
  --check  only verify that every anchor occurs exactly once (nothing is written)
  default  --src /home/user/name-town/index.html, -o ./index_parkjoin.html (never under /home/user/name-town)
"""
import argparse, os, pathlib, sys

H = pathlib.Path(__file__).resolve().parent
MAIN = '/home/user/name-town/index.html'

# 1. after the lots' DNDOOR set is made: each drawn car park on a straight street that runs past it lowers that street's pavement across its entrance
A_KC = "Q.forEach(m=>DNDOOR.add(m))});"
B_KC = (A_KC + "/* [parkjoin] a 月極駐車場's way in: where its street is straight and runs past the lot, the pavement is dropped across the entrance (切り下げ)"
        " to 1 mm under the lot's asphalt, so a car steps 1 cm up off the street on to it and people walk on level from the pavement on to the lot */"
        "L.all.forEach(c=>{if(c.use?.k!=='pk'||DNDOOR.has(c))return;const [a,b]=c.use.f,q=C[c.i+a]?.[c.j+b];"
        "if(!q||q.t!=='road'||q.rail||q.dir!==(a?'j':'i'))return;if(!KC.has(q))KC.set(q,[]);KC.get(q).push({s:-a-b,a0:-.3,a1:.3,h:.011})});")

# 2. the pad: on to the lot's street edge (and, on a corner lot, its side street's)
A_PAD = "Bx(.86,.012,.84,0,0,0,'#6b6f75',false);"
B_PAD = ("/* [parkjoin] the asphalt runs to the lot's edge on its street side, meeting the pavement's outer face (and on a side with a street on its level, that street's) */"
         "{const sd=e=>{const n=C[c.i+e*fb]?.[c.j-e*fa];return n&&n.t==='road'&&n.e===c.e?.5:.43},s0=-sd(-1),s1=sd(1);Bx(s1-s0,.012,.92,(s0+s1)/2,0,.04,'#6b6f75',false)}")

# 3. the sign: on the asphalt corner at the street edge
A_SIGN = "Cy(.006,.2,8,.37,.012,.36,'#8a8f96');Bx(.11,.07,.016,.37,.16,.36,'#f4f4f0');"
B_SIGN = "Cy(.006,.2,8,.37,.012,.45,'#8a8f96');Bx(.11,.07,.016,.37,.16,.45,'#f4f4f0');"
A_FACE = "const [x,z]=W(.37,.371),m=new THREE.Mesh(new THREE.PlaneGeometry(.1,.064)"
B_FACE = "const [x,z]=W(.37,.461),m=new THREE.Mesh(new THREE.PlaneGeometry(.1,.064)"

# the comment at the head of the car park
A_DOC = "if(u.k==='pk'){/* 月極駐車場 (a small monthly car park on a street lot): asphalt, three stalls in white lines with concrete wheel stops, a 月極 sign on a post at the street;"
B_DOC = "if(u.k==='pk'){/* 月極駐車場 (a small monthly car park on a street lot): asphalt up to the pavement, three stalls in white lines with concrete wheel stops, a 月極 sign on a post at the street;"

REPS = [(A_KC, B_KC), (A_PAD, B_PAD), (A_SIGN, B_SIGN), (A_FACE, B_FACE), (A_DOC, B_DOC)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', default=str(H / 'index_parkjoin.html'))
    a = ap.parse_args()
    s = pathlib.Path(a.src).read_text(encoding='utf8')
    bad = [(k, s.count(o)) for k, (o, n) in enumerate(REPS) if s.count(o) != 1]
    if bad:
        sys.exit('anchors not found exactly once: ' + ', '.join('#%d x%d' % b for b in bad))
    if a.check:
        print('ok: %d anchors, each once' % len(REPS))
        return
    out = os.path.realpath(a.o)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in REPS:
        s = s.replace(o, n, 1)
    pathlib.Path(out).write_text(s, encoding='utf8')
    print('wrote', out, len(s))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[bandjoin] the floor bands and the roof parapet of a block of flats meet at the corners (user, with a close picture of a brick
block: "connect these" - the band along a wall ended in a square stub just past the corner, a step short of the next wall's band).
Before: each of the four walls carried its own band piece, as long as the wall plus 6 mm at either end, standing 16 mm out of the wall.
So at every corner a 10 x 10 mm square was missing from the outer corner (each band stopped 10 mm short of the other band's face),
and the two pieces lay inside one another over the rest of the corner with their tops in one plane. The parapet round the flat roof
was built the same way (40 mm thick, each piece 10 mm past the wall: the same 10 x 10 mm notch at each corner).
Now the pieces on the front and back walls (those facing +z/-z) run the full width, out to the outer faces of the side walls' pieces,
and the side walls' pieces run between them (a butt joint): one closed ring at one height and one projection, no notch, no piece
inside another, no two faces in one plane on top of each other. Height, thickness, projection, colour and the side that faces the
door are unchanged; no random draw is involved.
usage: fix_bandjoin.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("box(n[0]?.02:w+.012,.035,n[0]?d+.012:.02,px,y0+f*fh-.02,pz,shade(o.wall,.14),{},0,false)}",
      "/* [bandjoin] the floor band is one ring: the pieces on the walls that face z run out to the ring's outer corners (.016 past the walls), the other two butt between them (.004 inside the walls, where those pieces' backs are) */box(n[0]?.02:w+.032,.035,n[0]?d-.008:.02,px,y0+f*fh-.02,pz,shade(o.wall,.14),{},0,false)}"),
     ("box(a?.04:w+.02,.07,a?d+.02:.04,x0+a*w/2,zt,z0+b*d/2,shade(o.wall,.1)));",
      "/* [bandjoin] the parapet is one ring too: the pieces along x run to its outer corners, the other two butt between them */box(a?.04:w+.04,.07,a?d-.04:.04,x0+a*w/2,zt,z0+b*d/2,shade(o.wall,.1)));")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

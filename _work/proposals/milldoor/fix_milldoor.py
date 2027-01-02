#!/usr/bin/env python3
"""Windmill (風車) entrance: the steps and the door meet cleanly (user: 「階段とドアってきれいに繋がってない」).
Before, the mill used the shared doorW() on a corner of its eight-sided tower: the steps began 3 cm in front of the door's
wall slab (a groove down to the base between them), the steps were wider than the slab (.28 against .24), the flat slab
stood in front of the tower's corner with a wedge gap behind its edges and top (up to 5 cm, the wall falls away to both
sides of a corner), the dark door reveal stood proud of the light trim (a thin dark strip seen from the side), and the two
wall lamps hung beyond the slab's edges, 11 cm in front of the wall. The window above had the same wedge gap (2 cm).
Now the octagon (base and tower) is turned an eighth further so a flat face is toward the door, and the mill builds its own
entrance in the cap's frame (Bf: u sideways, h up from the tower foot, w out toward the wind): a wall slab from the ground,
sunk into that flat face, a white casing (額縁) with the door leaf set inside it, lamps and a hood on the slab, and steps as
wide as the slab whose top tread runs back to the slab and meets the door sill. The window is set into the flat face.
  1: minimal: three steps straight up to the sill
  2: as 1, plus a stone landing (踊り場) wider than the door with a capstone, two steps down from it, and the casing standing
     on plinth blocks on the landing (Kinderdijk / Huis Ten Bosch Dutch mill entrance)
usage: fix_milldoor.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

A_OCT = ("/* the eight-sided base, tower and cap are turned with it, a corner to the door, so the door's surround sits on the wall as before */"
         "const oct=(rt,rb,h,y0,c)=>put(TR(new THREE.CylinderGeometry(rt,rb,h,8),x,y0+h/2,z,RW),c);")
B_OCT = ("/* the eight-sided base and tower are turned with it, a flat face to the door, so the door's slab, its hood and the window above sit flat on the wall */"
         "const oct=(rt,rb,h,y0,c)=>put(TR(new THREE.CylinderGeometry(rt,rb,h,8),x,y0+h/2,z,RW+Math.PI/8),c);")

A_BF = "const Bf=(wd,ht,dp,u,h,w,c)=>{const g=new THREE.BoxGeometry(wd,ht,dp).translate(u,h+ht/2,w);g.rotateY(RW);g.translate(x,y,z);put(g,c,{})};"
B_BF = "const Bf=(wd,ht,dp,u,h,w,c,o={})=>{const g=new THREE.BoxGeometry(wd,ht,dp).translate(u,h+ht/2,w);g.rotateY(RW);g.translate(x,y,z);put(g,c,o)};"

A_DOOR = ("box(.24,.32,.06,x+wx*.4,y+.1,z+wz*.4,'#efe2c8',{},RW);"
          "doorW(x+wx*.43,y+.1,z+wz*.43,RW,{w:.14,h:.26,steps:.1,so:.03,col:'#6b4a33',trim:'#efe2c8'});")

# the door, its casing, lamps, hood and wall slab, with the sill at height SL and the slab's face at w F; JB = where the casing's jambs start
DOOR = (
    "/* [milldoor] the entrance, in the cap's frame: a wall slab .25 wide (narrower than the flat face it stands on) from just above the ground (its foot is in the base) to the hood, its back (.33) sunk into the tower's flat face, its face at .40;"
    " on it a white casing (額縁) with the door leaf set in it, a lamp each side and a hood whose back is sunk into the wall too. The sill is at %(SL)s */"
    "{const SL=%(SL)s,F=.4,dc=WOOD2,cw='#fbf7ee';"
    "Bf(.25,SL+.32,F-.33,0,.01,(F+.33)/2,'#efe2c8');"
    "Bf(.14,.26,.015,0,SL,F+.0075,dc);[-1,1].forEach(e=>Bf(.05,.08,.006,e*.035,SL+.03,F+.018,mix(dc,'#ffffff',.13)));"
    "Bf(.1,.08,.006,0,SL+.15,F+.018,lit?winLit:mix(glass,'#ffffff',.15),lit?emis:{roughness:.2});Bf(.005,.084,.008,0,SL+.148,F+.022,dc);Bf(.1,.005,.003,0,SL+.1875,F+.0225,dc);"
    "Bf(.014,.014,.014,.05,SL+.115,F+.022,'#d8b45a',{metalness:.6,roughness:.3});"
    "[-1,1].forEach(e=>Bf(.02,SL+.26-(%(JB)s),.025,e*.08,%(JB)s,F+.0125,cw));Bf(.2,.025,.025,0,SL+.26,F+.0125,cw);"
    "[-1,1].forEach(e=>{Bf(.028,.045,.028,e*.107,SL+.15,F+.014,'#34343a');Bf(.02,.032,.022,e*.107,SL+.157,F+.025,lit?winLit:'#f3e7c4',lit?lampE:{})});"
    "Bf(.26,.025,F+.09-.32,0,SL+.32,(F+.09+.32)/2,'#efe2c8');Bf(.27,.012,F+.095-.312,0,SL+.345,(F+.095+.312)/2,shade(dc,.1));%(EXTRA)s}"
)

V = {
    '1': dict(SL='.1', JB='SL', EXTRA=(
        "/* three steps as wide as the slab; the top tread runs back to the slab's face, so it meets the sill */"
        "[[.1,F,F+.09],[.0667,F+.09,F+.155],[.0333,F+.155,F+.22]].forEach(([hh,w0,w1],i)=>Bf(.25,hh,w1-w0,0,0,(w0+w1)/2,mix('#d8d2c6','#ffffff',i%2?.12:0)))")),
    '2': dict(SL='.12', JB='SL+.04', EXTRA=(
        "/* the casing stands on two plinth blocks on the landing */"
        "[-1,1].forEach(e=>Bf(.026,.04,.035,e*.083,SL,F+.0135,cw));"
        "/* a stone landing (踊り場) wider than the door, its back sunk into the tower and base, with a capstone overhanging it a little; two steps as wide as the slab go down from it */"
        "Bf(.36,.095,F+.125-.315,0,0,(F+.125+.315)/2,'#bdb6a8');Bf(.38,.025,F+.135-.315,0,.095,(F+.135+.315)/2,'#d8d2c6');"
        "[[.08,F+.125,F+.19],[.04,F+.19,F+.255]].forEach(([hh,w0,w1],i)=>Bf(.25,hh,w1-w0,0,0,(w0+w1)/2,mix('#d8d2c6','#ffffff',i%2?0:.12)))")),
}

# the small window up the tower, moved back onto the flat face (its back .293 is in the wall from its foot to its head, the tower leans back as it rises)
A_WIN = "box(.12,.14,.03,x+wx*.33,y+.72,z+wz*.33,'#5f789a',{},RW);"
B_WIN = "box(.12,.14,.03,x+wx*.308,y+.72,z+wz*.308,'#5f789a',{},RW);"


def apply(t, v):
    R = [(A_OCT, B_OCT), (A_BF, B_BF), (A_DOOR, DOOR % V[v]), (A_WIN, B_WIN)]
    for a, _ in R:
        if t.count(a) != 1:
            sys.exit('anchor x%d: %s' % (t.count(a), a[:60]))
    for a, b in R:
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', default='1', choices=sorted(V))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        [apply(t, v) for v in V]
        print('check ok')
        sys.exit()
    if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing: give -o, never the main file')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)

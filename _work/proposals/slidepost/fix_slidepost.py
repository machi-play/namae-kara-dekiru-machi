#!/usr/bin/env python3
"""[slidepost] 公園のすべり台: one clean frame of square posts (「ここに柱が欲しい」 review 539; 「柱が繋がってない」 review 396).

Now (main): four square posts (.026) hold the deck, set at +-.097 so their outer faces are flush with the deck's sides; above the
deck the railing is round rods (6-sided) at +-.1, so every corner bar stands 3 mm beside the post under it, and the two top rails
meet at the back-left corner as two flat rod ends (a notch). The right side has only a short stub at the back, ending in the air;
the stair's handrails start in the air at the deck's edge; the stringers sit at +-.075 while the treads reach only +-.065
(every tread floats 1 cm off them); the middle baluster pokes up through the handrail.

Fix (as on a real playground slide, whose frame is a few square posts that every rail is bolted to):
  - the four corner posts run in one piece from the sand up past the deck to the railing, each with a small cap; they stand at
    +-.1 (the railing's line), 3 mm proud of the deck's sides (no flush faces), so the deck's corners are inside them;
  - the top rails (back and left) are square bars centred on the posts' centre lines, butting into the posts' sides 7 mm under
    their tops; the balusters are square too, standing on the deck and ending inside the rail;
  - all four corner posts are red from the sand to the cap (the old green leg under one corner would end half-way up a red post);
  - the stair is as wide as the opening between the two right-hand posts: its stringers and handrails run on the posts' centre
    lines (z = +-.1), from inside the deck posts down into a square foot post (with a cap) at the bottom on each side, and the
    treads reach the stringers' inner faces; the middle baluster stands on the stringer and ends inside the handrail;
  - the double chute is as wide as the gap between the two front posts, so its bed and walls run between them.
Every joint ends inside the part it meets; no two parts share a visible face. Fixed numbers only: nothing else in the town moves.

  python3 fix_slidepost.py --check [--src FILE]
  python3 fix_slidepost.py --src IN -o OUT        (OUT may not be inside /home/user/name-town/)
"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
R = [
    # the playground's green (only the one leg used it): no longer needed
    ("red:'#cd4942',yel:'#f7b900',blu:'#2c5091',post:'#3d9c4e',", "red:'#cd4942',yel:'#f7b900',blu:'#2c5091',"),
    # deck and corner posts
    ('B(.22,.025,.22,PC.red,sx,hD,sz);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a2,b2])=>B(.026,hD-GS,.026,a2>0&&b2>0?PC.post:PC.red,sx+a2*.097,GS,sz+b2*.097));',
     '/* [slidepost] one frame of square posts (PW), every rail centred on a post and ending inside it: the corner posts stand at +-PP, 3 mm proud of the deck\'s sides,'
     ' from 5 mm down in the sand up past the deck to just above the rails (RY), each with a small cap (post); slant: a square bar between two points in the x-y plane */'
     'const PW=.026,PP=.1,RW=.016,top=hD+.025,RY=top+dh,y0=GS-.005,post=(x,z,h,c,b0=y0)=>{B(PW,h-b0,PW,c,x,b0,z);B(PW+.008,.008,PW+.008,c,x,h,z)},'
     'slant=(ax,ay,bx,by,z,h,w,c)=>{const m=add(new THREE.BoxGeometry(Math.hypot(bx-ax,by-ay),h,w),c,(ax+bx)/2,(ay+by)/2,z);m.rotation.z=Math.atan2(by-ay,bx-ax)};'
     'B(.22,.025,.22,PC.red,sx,hD,sz);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a2,b2])=>post(sx+a2*PP,sz+b2*PP,RY+.015,PC.red));'),
    ('/* railings: back and left sides, bars and a top rail; the front is open for the chute, the right for the steps */',
     '/* railings: back and left sides, a square top rail between the corner posts (3 mm into each) on two square balusters standing on the deck; the front is open for the chute, the right for the steps */'),
    ('const top=hD+.025,rl=(x0,z0,x1,z1,n,q0=0)=>{rod(sx+x0,top+dh,sz+z0,sx+x1,top+dh,sz+z1,.009,PC.red);for(let q=q0;q<=n;q++){const t=q/n;rod(sx+x0+(x1-x0)*t,top,sz+z0+(z1-z0)*t,sx+x0+(x1-x0)*t,top+dh,sz+z0+(z1-z0)*t,.008,PC.red)}};',
     'const RL=2*(PP-PW/2+.003);B(RL,RW,RW,PC.red,sx,RY-RW/2,sz-PP);B(RW,RW,RL,PC.red,sx-PP,RY-RW/2,sz);'),
    ('rl(-.1,-.1,.1,-.1,3);rl(-.1,-.1,-.1,.1,3,1);rod(sx+.1,top+dh,sz-.1,sx+.1,top+dh,sz-.07,.009,PC.red);',
     '[-1,1].forEach(e=>{const h=RY-RW/2+.002-(top-.001);B(.01,h,.01,PC.red,sx+e*PP/3,top-.001,sz-PP);B(.01,h,.01,PC.red,sx-PP,top-.001,sz+e*PP/3)});'),
    ('/* blue steps down to the right between red stringers, with red handrails */',
     '/* blue steps down to the right between red stringers, with red handrails: the stair fills the opening between the two right-hand posts; its stringers and handrails run on the posts\' centre lines,'
     ' from inside the deck posts down into a square foot post on each side; the treads reach the stringers\' inner faces, the stringers pass 1 cm above the treads\' centres */'),
    ('const n=6,L0=sx+.11,L1=sx+.34;for(let q=1;q<=n;q++){const t=q/(n+1);B(.05,.014,.13,PC.blu,L0+t*(L1-L0),hD*(1-t)+GS*t,sz,{},true)}',
     'const n=6,L0=sx+.11,L1=sx+.34,SW=.014;for(let q=1;q<=n;q++){const t=q/(n+1);B(.05,.014,2*(PP-SW/2),PC.blu,L0+t*(L1-L0),hD*(1-t)+GS*t,sz,{},true)}'),
    ('[-1,1].forEach(e=>{const zz=sz+e*.075;rod(L0,hD+.02,zz,L1,GS+.01,zz,.012,PC.red);rod(L0,hD+.02+dh,zz,L1,GS+dh*.9,zz,.009,PC.red);rod(L1,GS,zz,L1,GS+dh*.9,zz,.009,PC.red);rod(L0+(L1-L0)*.5,(hD+GS)/2+.02,zz,L0+(L1-L0)*.5,(hD+GS)/2+.02+dh*.95,zz,.008,PC.red)});',
     '{const X0=sx+PP,YF=.14,ys=x=>hD+.017-(hD-GS)*(x-L0)/(L1-L0),hy=x=>RY+(YF-RY)*(x-X0)/(L1-X0),xm=L0+(L1-L0)*.5;'
     '[-1,1].forEach(e=>{const zz=sz+e*PP;slant(X0,ys(X0),L1,ys(L1),zz,.03,SW,PC.red);slant(X0,RY,L1,YF,zz,RW,RW,PC.red);post(L1,zz,YF+.04,PC.red);B(.01,hy(xm)-ys(xm),.01,PC.red,xm,ys(xm),zz)})}'),
    # the chute between the front posts
    ('const bt=add(new THREE.BoxGeometry(.19,.016,L+.008),PC.yel,sx,cy,cz,{},true);',
     'const bt=add(new THREE.BoxGeometry(2*(PP-PW/2),.016,L+.008),PC.yel,sx,cy,cz,{},true);'),
    ('[-1,0,1].forEach(e=>{const w=add(new THREE.BoxGeometry(e?.018:.012,.04,L+.008),PC.yel,sx+e*.094,',
     '[-1,0,1].forEach(e=>{const w=add(new THREE.BoxGeometry(e?.018:.012,.04,L+.008),PC.yel,sx+e*(PP-PW/2-.009),'),
    ('run(C0,C1);run(C1,C2);B(.19,.04,.03,PC.yel,sx,GS,sz+.49)}',
     'run(C0,C1);run(C1,C2);B(2*(PP-PW/2),.04,.03,PC.yel,sx,GS,sz+.49)}'),
]


def apply(t):
    for a, b in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:80]))
    for a, b in R:
        t = t.replace(a, b)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf-8').read()
if a.check:
    apply(t)
    print('check ok:', a.src)
    sys.exit()
if not a.o:
    sys.exit('give -o OUT')
o = os.path.realpath(a.o)
if o == os.path.realpath(MAIN) or o.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
    sys.exit('refusing to write inside /home/user/name-town/')
open(o, 'w', encoding='utf-8').write(apply(t))
print('wrote', o)

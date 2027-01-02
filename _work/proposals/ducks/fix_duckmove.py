#!/usr/bin/env python3
"""Farm-pond ducks: smooth meetings (user: 「アヒル同士がぶつかった時にかくかくする」; before that 「方向転換がかくかくすぎ」).
Applies on top of fix_ducks3 (any shape A/B/C; the current main carries C).
Cause: a swimming duck with another duck within .11 ahead of it picked a new random spot on EVERY frame for as long as the
other stayed there (some 3000 new spots a minute in all), so its turn command jumped from side to side each frame: it stalled
on the spot with its heading twitching to and fro, often for 10 to 20 s, two ducks blocking each other; and the push-apart
(inside .095 between centres, up to .1 a second, five times the swimming speed) slid ducks sideways, while bills still
poked into the other duck because they reach .055 ahead of a duck's centre.
  1: steering, after spot-billed ducks (カルガモ) on a park pond: a duck that meets another bears away from it on a fixed
     hand (one nearly dead ahead is always passed the same way, so the two swing apart instead of dodging back and forth),
     eases off as the gap ahead of its bill closes, bears back toward the middle near the bank, and picks another spot only
     after being held up 1.5 s; it slows down faster than it speeds up; ducks that still touch (body, bill) ease apart by a
     small share of the overlap a frame
  2: as 1, and a resting duck makes way: when a swimming duck comes close it turns away and paddles slowly aside, then
     settles again
  both: a step's time can no longer run backward (see A_DT)
usage: fix_duckmove.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

A_NOTE = ("/* [ducks] each duck paddles on its own: to a spot inside the pond (clear of the others; a duck about to bump another picks a new spot instead),"
          " turning toward it as it goes, then rests a while and picks another; resting, it now and then dips its bill into the water or turns its head back to preen */")
B_NOTE = {
    '1': ("/* [ducks] each duck paddles on its own: to a spot inside the pond (clear of the others), turning toward it as it goes, then rests a while and picks"
          " another; a duck that meets another swings round it and eases off rather than bumping; resting, it now and then dips its bill into the water or turns"
          " its head back to preen */"),
    '2': ("/* [ducks] each duck paddles on its own: to a spot inside the pond (clear of the others), turning toward it as it goes, then rests a while and picks"
          " another; a duck that meets another swings round it and eases off rather than bumping, and a resting duck paddles a little aside to make way;"
          " resting, it now and then dips its bill into the water or turns its head back to preen */"),
}
A_ST = "w:q*1.3,lt:0,k:0,av:0,sp:0}))"
# a step's time never runs backward: the snow pass (winter) calls every animation with a made-up clock (41234) and then the real one, and a
# town built inside a frame (the test catalog) calls them with the real clock before that frame's own, earlier time stamp; a step of minus
# seconds flung the eased turn rate, speed and head pose far out (a duck spinning and backing, its head whirling, for a second or two)
A_DT = "dt=s.lt?Math.min(.1,(t-s.lt)/1000):0;"
B_DT = "dt=s.lt?Math.min(.1,Math.max(0,(t-s.lt)/1000)):0;"
B_ST = "w:q*1.3,lt:0,k:0,av:0,sp:0,bk:0}))"
A_STEER = ("else{const dh=((Math.atan2(-dz,dx)-s.h+Math.PI)%6.283+6.283)%6.283-Math.PI,cx=Math.cos(s.h),cz=-Math.sin(s.h);at=Math.max(-.7,Math.min(.7,dh*1.4));"
           "if(st.some(o=>o!==s&&Math.hypot(o.x-s.x,o.z-s.z)<.11&&(o.x-s.x)*cx+(o.z-s.z)*cz>0))pick(s);else vt=.022*Math.max(.15,Math.cos(dh))*Math.min(1,dl/.03)}}"
           "s.av+=(at-s.av)*Math.min(1,dt*1.6);s.h+=s.av*dt;s.sp+=(vt-s.sp)*Math.min(1,dt*1.2);s.x+=Math.cos(s.h)*s.sp*dt;s.z-=Math.sin(s.h)*s.sp*dt;"
           "st.forEach(o=>{if(o===s)return;const ex=s.x-o.x,ez=s.z-o.z,l=Math.hypot(ex,ez);if(l>0&&l<.095){const m=Math.min(.02,(.095-l)*dt*4)/l;s.x+=ex*m;s.z+=ez*m}});")

# the other duck o seen from duck s: l the gap, a how far ahead it lies (1 dead ahead, 0 abeam), b which side (+: the side s turns to as its heading grows)
SEEN = "const rx=o.x-s.x,rz=o.z-s.z,l=Math.hypot(rx,rz)||1e-6,a=(rx*cx+rz*cz)/l,b=(rx*cz-rz*cx)/l"
STEER = ("else{const cx=Math.cos(s.h),cz=-Math.sin(s.h);let ah=0,f=1;"
         "/* meeting another duck: it bears away from it, more the nearer and the more ahead it is (one within about 20 degrees of dead ahead is always passed"
         " on the same hand, so two ducks swing apart instead of dodging back and forth), and eases off as the gap ahead closes; held up a few seconds, it"
         " picks another spot */"
         "st.forEach(o=>{if(o===s)return;" + SEEN + ",w=Math.max(0,1-l/.18)*Math.min(1,Math.max(0,(a+.3)/.5));"
         "ah-=(b>-.35?1:-1)*3*w;f=Math.min(f,1-Math.min(1,Math.max(0,a*3))*(1-Math.min(1,Math.max(0,(Math.hypot(rx-cx*.045,rz-cz*.045)-.05)/.06))))});"
         "/* near the bank it bears back toward the middle, so it is not pressed along the bank into another duck */"
         "{const ux=.52-s.x,uz=.5-s.z,ul=Math.hypot(ux,uz)||1e-6,e=Math.hypot((s.x-.52)/.18,(s.z-.5)/.135);if(e>.75)ah+=((ux*cz-uz*cx)/ul>0?1:-1)*(e-.75)*8*(1-(ux*cx+uz*cz)/ul)/2}"
         "const dh=((Math.atan2(-dz,dx)-s.h+Math.PI)%6.283+6.283)%6.283-Math.PI+ah;at=Math.max(-.7,Math.min(.7,dh*1.4));"
         "vt=.022*f*Math.max(.15,Math.cos(dh))*Math.min(1,dl/.03);s.bk=f<.35?s.bk+dt:0;if(s.bk>1.5){pick(s);s.bk=0}}}")
A_REST = "let vt=0,at=0;if(s.w>0)s.w-=dt;else{"
B_REST = ("let vt=0,at=0;if(s.w>0){s.w-=dt;"
          "/* resting, it makes way for a swimming duck coming close: it turns away from it and paddles slowly aside, then settles again */"
          "const cx=Math.cos(s.h),cz=-Math.sin(s.h);let ah=0,f=0;st.forEach(o=>{if(o===s||o.w>0)return;" + SEEN + ",w=Math.max(0,1-l/.13);"
          "ah-=(b>0?1:-1)*Math.max(0,1-Math.abs(a))*3*w;f=Math.max(f,w*(1-a)*.5)});at=Math.max(-.5,Math.min(.5,ah));vt=.012*Math.min(1,f*2)}else{")
MOVE = ("s.av+=(at-s.av)*Math.min(1,dt*1.6);s.h+=s.av*dt;s.sp+=(vt-s.sp)*Math.min(1,dt*(vt<s.sp?2.5:1.2));s.x+=Math.cos(s.h)*s.sp*dt;s.z-=Math.sin(s.h)*s.sp*dt;"
        "/* two ducks that still end up touching (a bill swung into the other's side while turning, say) ease apart: body to body, bill to body and bill to"
        " bill, each by a small share of the overlap a frame */"
        "{const nx=Math.cos(s.h)*.04,nz=-Math.sin(s.h)*.04;st.forEach(o=>{if(o===s)return;const mx=Math.cos(o.h)*.04,mz=-Math.sin(o.h)*.04;"
        "[[0,0,0,0,.055],[nx,nz,0,0,.045],[0,0,mx,mz,.045],[nx,nz,mx,mz,.025]].forEach(([p,r,u,v,c])=>{const ex=s.x+p-o.x-u,ez=s.z+r-o.z-v,l=Math.hypot(ex,ez);"
        "if(l>0&&l<c){const m=(c-l)*Math.min(1,dt*3)/l;s.x+=ex*m;s.z+=ez*m}})})}")


def apply(t, v):
    R = [(A_NOTE, B_NOTE[v]), (A_ST, B_ST), (A_DT, B_DT), (A_STEER, STEER + MOVE)] + ([(A_REST, B_REST)] if v == '2' else [])
    for a, _ in R:
        if t.count(a) != 1:
            sys.exit('anchor x%d: %s' % (t.count(a), a[:60]))
    for a, b in R:
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', default='1', choices=sorted(B_NOTE))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        [apply(t, v) for v in B_NOTE]
        print('check ok')
        sys.exit()
    if not a.o or os.path.realpath(a.o).startswith(os.path.dirname(MAIN) + os.sep):
        sys.exit('refusing: give -o, never inside ' + os.path.dirname(MAIN))
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)

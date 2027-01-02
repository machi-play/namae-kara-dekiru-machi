#!/usr/bin/env python3
"""[swinghigh] 児童公園: a push sends the child on the swing higher; left alone it swings as before.

Applies on top of fix_kidsplay2.py (the child on the swing is that patch's). The user asked whether the swing could go higher, and chose:
higher only when pushed; with no push it stays at its 29 degrees, and a while after the last push it comes back down to that.
Before: a tap on the ridden swing laid the town's generic tap swing (a 2.1 s spring, up to 1.2 rad) over the child's own, and the child stopped
pumping and sat still on it for a while. Now a tap on that swing (its seat, its chains, or the child sitting on it) is a push of the child's own swing:
  - each push adds 0.15 rad (8.6 degrees) to how high it swings, up to 1.05 rad (60 degrees) in all: 37, 46, 54, 60 degrees from the usual 29.
    Only the height grows, easing in over about half a swing; where the swing is in its to and fro is kept, so nothing jumps;
  - 8 s after the last push the extra height runs down again (3.4 degrees a second, eased) to the child's own 29 degrees;
  - the child's own 40 s round (high, dying down, at rest, pumping up) stands still while there is any extra height and goes on from where it was
    afterwards; a push while the child rests or is only half way up works the same, on top of the height it has then;
  - above its own 29 degrees the swing takes longer, as a pendulum does (by the angle squared over 16: 2.85 s at 29 degrees, 3.0 s at 60);
  - the higher it is pushed the less the child leans back on the way forward (at 60 degrees the seat itself tips it back), so it never lies flat.
With no push every angle and pose is exactly what fix_kidsplay2.py gives. A tap on the child still opens the person's card as before; it now also pushes.
The cap is 60 degrees, not more, for the back fence: measured on the built town at the cap, the child's tucked feet come within 24 cm of it
(front rail 78 cm, ground 17 cm, top bar 1.08 m, frame leg 58 cm).
At night no swing moves by itself: the landmark park's swing set (公園: one empty seat swinging 0.35 rad, 20 degrees, the other rocking 0.02 rad, at all
hours until now) hangs still when the town's time is 夜 (dusk 夕方 and the morning stay as the day: the app's night flag is 夜 only). The 児童公園's swings
already move only under the child, who is not there at night. A tap's push works at night as by day and dies down as before.
Untouched: the empty seat beside it (its tap push, up to 1.2 rad, as before), the children's hours (by day, not at
night, not while it snows), every random draw. No sound, no text.
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_swinghigh.py --check --src IN  |  fix_swinghigh.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
EDITS = [
    # the swing's numbers: the cap, the extra height and its target, the time since the last push
    ("W2=2*Math.PI/2.85,A0=.5;let ps=0,tf=1,tk=0;k.K.position.set(0,Y,0);",
     "W2=2*Math.PI/2.85,A0=.5,CAP=1.05;let ps=0,tk=0,X=0,XT=0,idle=0;k.K.position.set(0,Y,0);"),
    # the pose: less lean back the higher it is pushed
    ("const seat=(th,a)=>{/* a: how hard it pumps (0..1); e: legs out (1) or tucked (0); leaning back with the legs out, in with them tucked */",
     "const seat=(th,a,b)=>{/* a: how hard it pumps (0..1); e: legs out (1) or tucked (0); leaning back with the legs out, in with them tucked; [swinghigh] b: how far it is pushed above its own height (0..1): the higher, the less it leans back (the seat itself tips it back) */"),
    ("pt=lerp(.06,-.3,e),p=[0,Y+.0072,.0025],", "pt=lerp(.06,-.3+.24*b,e),p=[0,Y+.0072,.0025],"),
    # the swing's clock: the tap's push
    ("""seat(0,0);PK.push(clock(dt=>{tk+=dt;
          /* a tap's push (the reaction's own swing, laid over this one) takes over: the child stops pumping and lets it swing, then slowly pumps it up again */
          tf=cl(tf+(sw.userData.rxw&&sw.userData.rxw.rotationx?-3:.12)*dt,0,1);
          /* 24 s swinging high, 6 s letting it die down, 3 s at rest, 7 s pumping it up again */
          const c=tk%40,a=(c<24?1:c<30?1-sm(c,24,30):c<33?0:sm(c,33,40))*tf;ps+=W2*dt;seat(-A0*a*Math.sin(ps),a)}))}""",
     """/* 24 s swinging high, 6 s letting it die down, 3 s at rest, 7 s pumping it up again */
        const rnd=()=>{const c=tk%40;return c<24?1:c<30?1-sm(c,24,30):c<33?0:sm(c,33,40)};
        /* [swinghigh] a tap on this swing is a push (kick, called by the tap's reaction in place of its own swing): each adds .15 rad to how high it swings, up to CAP (60 degrees) in all */
        sw.userData.kick=()=>{XT=Math.min(XT+.15,CAP-A0*rnd());idle=0};
        seat(0,0,0);PK.push(clock(dt=>{
          /* [swinghigh] the extra height X eases toward its target (in about half a swing: the height grows, the to and fro goes on as it was); 8 s after the last push the target
             runs down again. The child's own round stands still meanwhile and goes on afterwards */
          if(XT>0||X>0){idle+=dt;if(idle>8)XT=Math.max(0,XT-.06*dt);X+=(XT-X)*Math.min(1,2*dt);if(!XT&&X<.0005)X=0}else tk+=dt;
          /* above its own height the swing takes longer, as a pendulum does (by the angle squared over 16) */
          const A=A0*rnd()+X;ps+=(A>A0?W2*(16+A0*A0)/(16+A*A):W2)*dt;seat(-A*Math.sin(ps),cl(A/A0,0,1),cl((A-A0)/(CAP-A0),0,1))}))}"""),
    # the tap: a swing with a push of its own takes it; the others get the reaction's swing as before
    ("S.forEach(o=>{const w=o.userData.swing===1?2.2:3;rxGo(o,",
     "S.forEach(o=>{/* [swinghigh] the seat a child rides is pushed higher in the child's own swing */if(o.userData.kick){o.userData.kick();return}const w=o.userData.swing===1?2.2:3;rxGo(o,"),
    # a tap that lands on the ridden swing itself: on the child (its card opens as before, and the swing is pushed) or on the seat or a chain
    ("const b=up.find(q=>q.userData.boat||q.userData.yakata||q.userData.barge);",
     "/* [swinghigh] a tap on the swing a child rides, or on the child on it (whose card opens all the same), pushes that swing */{const ws=up.find(q=>q.userData.kick);if(ws){ws.userData.kick();if(k!=='person')return {bb:rxBB([ws])}}}\n      const b=up.find(q=>q.userData.boat||q.userData.yakata||q.userData.barge);"),
    # the landmark park's swing set: its seats swing by themselves (one 0.35 rad, the other 0.02 rad); not at night
    ("seat.position.y=-.38;seat.castShadow=true;sw.add(seat);anim.push(q?t=>{sw.rotation.x=Math.sin(t*.0022+1.9)*.35}:t=>{sw.rotation.x=Math.sin(t*.0022+.33)*.02})})}",
     "seat.position.y=-.38;seat.castShadow=true;sw.add(seat);/* [swinghigh] at night the seats hang still (nobody is in the park then); a tap's push still swings one */if(!night)anim.push(q?t=>{sw.rotation.x=Math.sin(t*.0022+1.9)*.35}:t=>{sw.rotation.x=Math.sin(t*.0022+.33)*.02})})}"),
]
def apply(t):
    if '[swinghigh]' in t:
        sys.exit('[swinghigh] is already in the source')
    if '[kidsplay]' not in t:
        sys.exit('apply fix_kidsplay2.py first: the child on the swing is its')
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:90]))
        t = t.replace(a, b)
    return t
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    if a.check:
        apply(t); print('ok'); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t)); print('wrote', a.o)

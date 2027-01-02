#!/usr/bin/env python3
"""fix_stepwalk.py: walkers go up and down steps smoothly (main merge48, md5 3486402fa2f80081e8dd4966133ddde5).

「人が段差を上り下りする時の感じをもう少し滑らかにできないのかな」
Before: a walk is sampled every 1.5 cm and the walker stands at the sample's height; where two samples differ by more than 8 mm (a crossing's
kerb, 3.5 cm, about four fifths of a leg; a door's step, 2.5 cm; a landmark path's steps) its height jumped the whole step in one frame, halfway
between two samples, about 2 cm before the edge on the lower side, and measured on the walk's middle line, not on the walker's own line beside it
(on a crossing it walks 3.5 or 12 cm to one side), so the jump came a little before or after the edge. The legs stayed as on the flat: for a moment
one foot hung up to 3.5 cm in the air or stood as deep inside the kerb. (Walkers keep to pavements, crossings, door paths and landmark paths: no
walk takes a flight between the town's levels.)

Both variants work from the ground under the walker's own line (the town's ground, a few cm ahead and behind, along its walk), not the samples
(a dip or bump under 2 cm across, such as a gutter, is stepped over); stopping, the body settles onto the ground under it; and the body never
goes up or down faster than 15 cm a second at full size, so nothing makes it jump:
  --variant 1  なめらかに上り下り: the body goes up or down each step smoothly (smootherstep) over 10 cm about its edge, about one step of the
               walker's (ref. a person stepping up onto a kerb: the rise starts as the foot reaches the edge and ends a step later); where steps
               follow one another (a flight) the windows run into each other, an even climb with a slight beat at each tread. Each leg reaches
               the ground under its own foot: the one it stands on straightens (to 1.35 of its length) or bends (to .4); the one swinging
               forward is lifted over a step's edge (bent to .15), never through it.
  --variant 2  案1＋足どり: as 1, and the steps are timed to the step: nearing a step, the walker lengthens or shortens its strides a little so a
               foot lands just past the edge (6 mm); going up, the body rises from just before that foot lands (the heel behind lifting) to the
               next step; going down, it sinks as that foot reaches down and lands softly just after; it leans a little forward going up and back
               going down. Where steps follow one another (two within 15 cm) its strides are shorter and it walks a fifth slower
               (ref. a person on a station's stairs: about a step a tread, a little slower than on the flat).

Stacks with /home/user/proposals/walkers/fix_walkers.py in either order, with the same result (no anchor shared or overlapping).

  python3 fix_stepwalk.py --variant 1|2 [--check] [--src IN] [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be under /home/user/name-town."""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__)) + '/'
MAIN = '/home/user/name-town/'

PSTART_A = "pose=(w,dt)=>{w.amp+=((w.cv>0?.55:0)-w.amp)*Math.min(1,dt/120);const a=w.amp*Math.sin(w.ph),L=.05*w.sc;"
# the steps on the walker's own line (both variants)
SX = """/* [stepwalk] the steps on the walker's own line, from 7 cm behind it to R ahead along its walk (its own offset from the walk kept): each [how far ahead its edge is (to 1.25 mm),
             how much the ground goes up there]; g0 the ground under it. (A step: the ground 8 mm higher or lower within 1 cm; nothing is looked at past the walk's ends;
             a dip or bump under 2 cm across, such as a gutter by the kerb, is stepped over: left out) */
          sx=(w,R)=>{const q=[0,0,0],p=pos(w.s,w.u,[0,0,0]),lx=w.x-p[0],lz=w.z-p[2],yr=w.y+.03,G=o=>{pos(w.s,w.u+w.d*o,q);return gy(q[0]+lx,q[2]+lz,yr)},E=[];let a=G(-.07);
            for(let o=-.06;o<R;o+=.01){const b=G(o);if(Math.abs(b-a)>.008){let l=o-.01,r=o;for(let n=0;n<3;n++){const m=(l+r)/2;if(Math.abs(G(m)-a)>.004)r=m;else l=m}E.push([(l+r)/2,b-a])}a=b}
            for(let i=E.length-1;i>0;i--)if(E[i][0]-E[i-1][0]<.02&&Math.abs(E[i][1]+E[i-1][1])<.012){E.splice(i-1,2);i--}E.g0=G(0);return E},
          """
PSTART_B1 = SX + PSTART_A
PSTART_B2 = SX + """pose=(w,dt)=>{pse(w,dt);w.g.rotation.x+=w.ln},
          /* [stepwalk] nearing a step (within 20 cm of where its foot should land, 6 mm past the edge) the walker lengthens or shortens its strides (by up to half), so a foot lands there
             (standing still, it is set at once); where steps follow one another (two within 15 cm ahead or 5 cm behind: fl) its strides are shorter (.42 for .55) and it walks slower (see va);
             it leans forward going up (.05) and back going down (.03), easing in and out over a fifth of a second */
          pse=(w,dt)=>{const on=w.m==='net'||w.m==='lot',R0=.03*w.sc,xf=.006-.05*w.sc*Math.sin(.55);let D=1e9,n=0,lt=0;w.E=on?sx(w,.2):[];
            for(const [e,h] of w.E){if(e+xf>0)D=Math.min(D,e+xf);if(e>-.05&&e<.15)n++;if(e>-.04&&e<.08&&!lt)lt=h>0?.05:-.03}
            w.fl=n>1;w.ln=(w.ln||0)+(lt-(w.ln||0))*Math.min(1,dt/200);
            if(D<.2){const q=((w.ph+D/R0-Math.PI/2)%Math.PI+Math.PI*1.5)%Math.PI-Math.PI/2,fr=w.cv*dt/R0;w.ph-=w.amp<.05&&!w.cv?q:Math.sign(q)*Math.min(.5*fr,Math.abs(q)*fr/(D/R0))}
            w.amp+=((w.cv>0?w.fl?.42:.55:0)-w.amp)*Math.min(1,dt/120);const a=w.amp*Math.sin(w.ph),L=.05*w.sc;"""

# the legs: each foot on the ground under it (both variants)
LEGS = ("/* [stepwalk] each foot on the ground under it: the leg it stands on reaches it, straightened (to 1.35 of its length) or bent (to .4); the one swinging forward "
        "is lifted over a step's edge (bent to .15), never through it; standing still, both stand */"
        "{const h=yb+L*Math.cos(a),ry=w.yaw+(w.gl||0),c=Math.cos(ry),s=Math.sin(ry);w.legs.forEach((g,i)=>{const r=i?-a:a,x=(i?.014:-.014)*w.sc,"
        "N=k=>{const z=-k*L*Math.sin(r);return (h-gy(w.x+x*c+z*s,w.z-x*s+z*c,w.y+.03))/(L*Math.cos(r))},st=w.amp<.1||Math.cos(w.ph)*(i?-1:1)>0,"
        "C=v=>st?Math.max(.4,Math.min(1.35,v)):Math.max(.15,Math.min(1,v));let n=1;"
        "/* (a leg's new length moves its foot nearer or further: its ground is looked at again there; where that takes the foot back and forth over an edge, the foot is set on the edge) */"
        "if(on){const p=C(N(1));n=C(N(p));if(Math.abs(n-p)>.01){let l=Math.min(p,n),u=Math.max(p,n);const gl=C(N(l))>l;for(let j=0;j<5;j++){const m=(l+u)/2;if(C(N(m))>m===gl)l=m;else u=m}n=(l+u)/2}}"
        "g.scale.y=C(n)})}")
POSE_A = "w.g.position.set(w.x,w.y-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);"
POSE_B1 = ("/* [stepwalk] the body: each step taken smoothly (smootherstep) over 10 cm about its edge, about one of the walker's steps (ref. a person stepping up onto a kerb: "
           "the rise starts as the foot reaches the edge and ends a step later); where steps follow one another, an even climb with a slight beat at each tread */"
           "const on=w.m==='net'||w.m==='lot';let yb=w.y;if(on){const E=sx(w,.06);yb=E.g0;for(const [e,h] of E)if(e>-.05&&e<.05)yb+=h*(THREE.MathUtils.smootherstep(-e,-.05,.05)-(e<=0));"
           "/* (stopping, its feet come under it: the body settles onto the ground there; and the body never goes up or down faster than 15 cm a second (at full size: a step of 3.5 cm in about a quarter of a second), so the ground flickering under it does not shake it) */yb=E.g0+(yb-E.g0)*Math.min(1,w.amp/.3);if(w.by!==undefined&&Math.abs(yb-w.by)<.05){const v=.15*w.sc*dt/1000;yb=w.by+Math.max(-v,Math.min(v,yb-w.by))}w.by=yb}"
           + LEGS + "w.g.position.set(w.x,yb-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);")
POSE_B2 = ("/* [stepwalk] the body: each step taken smoothly (smootherstep, over 8 cm at full size), timed to the foot that lands just past the edge (xf: where the body is then): "
           "up, from just before it lands (the heel behind lifting) to the next step; down, sinking as it reaches down, landing softly just after */"
           "let yb=w.y;if(on){const W=.08*w.sc,xf=.006-.05*w.sc*Math.sin(.55);yb=w.E.g0;for(const [e,h] of w.E){const t0=xf-(h>0?.4:.6)*W;if(-e>t0&&-e<t0+W)yb+=h*(THREE.MathUtils.smootherstep(-e,t0,t0+W)-(e<=0))}"
           "/* (stopping, its feet come under it: the body settles onto the ground there; and the body never goes up or down faster than 15 cm a second (at full size: a step of 3.5 cm in about a quarter of a second), so the ground flickering under it does not shake it) */yb=w.E.g0+(yb-w.E.g0)*Math.min(1,w.amp/.3);if(w.by!==undefined&&Math.abs(yb-w.by)<.05){const v=.15*w.sc*dt/1000;yb=w.by+Math.max(-v,Math.min(v,yb-w.by))}w.by=yb}"
           + LEGS + "w.g.position.set(w.x,yb-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);")
VA_A = "let va=1;for(const o of P){"
VA_B = "let va=w.fl?.8:1;for(const o of P){"


def reps(v):
    if v == 1:
        return [(PSTART_A, PSTART_B1), (POSE_A, POSE_B1)]
    return [(PSTART_A, PSTART_B2), (POSE_A, POSE_B2), (VA_A, VA_B)]


def apply(h, v):
    R = reps(v)
    for a, b in R:
        n = h.count(a)
        if n != 1:
            raise SystemExit('anchor x%d: %r' % (n, a[:80]))
    for a, b in R:
        h = h.replace(a, b)
    return h, len(R)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=(1, 2), required=True)
    ap.add_argument('--check', action='store_true', help='only check that every anchor occurs exactly once')
    ap.add_argument('--src', default=D + 'index_orig.html')
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    h, n = apply(open(a.src, encoding='utf-8').read(), a.variant)
    if a.check:
        print('ok: variant %d, %d anchors, each once, in %s' % (a.variant, n, a.src))
        return
    if not a.out:
        sys.exit('give -o OUT')
    out = os.path.realpath(a.out)
    if out == MAIN.rstrip('/') or out.startswith(MAIN):
        sys.exit('refusing to write under ' + MAIN)
    open(out, 'w', encoding='utf-8').write(h)
    print('wrote', out)


if __name__ == '__main__':
    main()

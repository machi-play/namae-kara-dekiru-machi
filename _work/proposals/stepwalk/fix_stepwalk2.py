#!/usr/bin/env python3
"""fix_stepwalk2.py: walkers go up and down kerbs and steps smoothly (fix_stepwalk.py re-made on the current body, with two defects of its test page put right).

Now: a walker stands at its walk's sample height, so at a step (a crossing's kerb, 3.5 cm; a door's step; a landmark path's steps) its height jumps the
whole step in one frame, its legs as on the flat.

Both variants: the body goes up or down each step smoothly (smoothstep) and never faster than 15 cm a second at full size; each leg reaches the ground
under its own foot (straightened to 1.35 of its length, or shortened to .2); stopping, the body settles onto the ground under it.
  --variant 1  なめらかに上り下り: each step is taken over 10 cm about its edge (about one of the walker's steps); where steps follow one another the
               windows run into each other, an even climb.
  --variant 2  案1＋足どり: as 1, and the strides are timed to the step: nearing one, the walker lengthens or shortens its strides a little so a foot
               lands just past the edge; it leans a little forward going up and back going down, and on a flight its strides are shorter and it
               walks a fifth slower.

The two defects put right (both variants):
  (1) a walker stood a little aside (passing another) did the step motion beside a kerb: a leg stretched down to the carriageway. Now the ground is
      read only along the walker's way (its own line along its walk, checked against the walk's middle line), never to the side under a foot, and the
      legs are worked out only with a step on that way close by: it does the motion only where its walk really goes up or down a step.
  (2) a foot sank into the step. Now a foot's ground is the highest under its whole sole (and under its leg toward the hip, so the shin does not cut
      the step's corner), the body is held at least high enough for the shortest leg to stand on it, and it starts up a step early enough for a short
      walker (a child) to have its foot on top: a foot is always on top of the step, never in it.

No random draw is added, removed or moved.

  python3 fix_stepwalk2.py --variant 1|2 --src IN (--check | -o OUT)
Every anchor must occur exactly once in IN or nothing is written; OUT may not be under /home/user/name-town."""
import argparse, os, sys

MAIN = '/home/user/name-town/'

PSTART_A = "pose=(w,dt)=>{w.amp+=((w.cv>0?.55:0)-w.amp)*Math.min(1,dt/120);const a=w.amp*Math.sin(w.ph),L=.05*w.sc;"
# the ground along the walker's way, its steps, and when the body takes each (both variants)
SX = """/* [stepwalk] the ground along the walker's way, o ahead of it along its walk: under its own line (its offset from the walk kept), but only where the walk's middle line is as high there
             or within 7.5 cm before or after (a step met a little sooner or later to one side); else under the middle line: so one stood aside over a kerb's edge is not on a step */
          og=w=>{const q=[0,0,0],p=pos(w.s,w.u,[0,0,0]),lx=w.x-p[0],lz=w.z-p[2],yr=w.y+.03,C=o=>{pos(w.s,w.u+w.d*o,q);return gy(q[0],q[2],yr)};
            return o=>{const c=C(o);if(!lx&&!lz)return c;const g=gy(q[0]+lx,q[2]+lz,yr);if(Math.abs(g-c)<.004)return g;for(const d of [-.075,-.05,-.025,.025,.05,.075])if(Math.abs(C(o+d)-g)<.004)return g;return c}},
          /* [stepwalk] the steps on that way, from 9 cm behind the walker to R ahead: each [how far ahead its edge is (to 1.25 mm), how much the ground goes up there]; g0 the ground under it, G the ground
             along its way. (A step: the ground 8 mm higher or lower within 1 cm; a dip or bump under 2 cm across, such as a gutter by the kerb, is stepped over: left out) */
          sx=(w,R)=>{const G=og(w),E=[];let a=G(-.09);
            for(let o=-.08;o<R;o+=.01){const b=G(o);if(Math.abs(b-a)>.008){let l=o-.01,r=o;for(let n=0;n<3;n++){const m=(l+r)/2;if(Math.abs(G(m)-a)>.004)r=m;else l=m}E.push([(l+r)/2,b-a])}a=b}
            for(let i=E.length-1;i>0;i--)if(E[i][0]-E[i-1][0]<.02&&Math.abs(E[i][1]+E[i-1][1])<.012){E.splice(i-1,2);i--}E.g0=G(0);E.G=G;return E},
          /* [stepwalk] over which stretch the body takes a step of h: from its edge p ahead to q ahead (q<0: behind), but going up it starts early enough to be high enough for its front foot
             to stand on top when that first reaches the step, and going down it ends late enough for its back foot still to stand on top (a short walker's legs are little longer than a kerb) */
          sw=(w,h,p,q)=>{const L=.05*w.sc,f=Math.max(0,1-.8*L*Math.cos(.55)/Math.abs(h)),t=Math.min(.9,.5-Math.sin(Math.asin(1-2*f)/3)),c=L*Math.sin(.55);return h>0?[Math.max(p,(c+.013*w.sc-t*q)/(1-t)),q]:[p,Math.min(q,p-(p+c)/(1-t))]},
          """
PSTART_B1 = SX + PSTART_A
PSTART_B2 = SX + """pose=(w,dt)=>{pse(w,dt);w.g.rotation.x+=w.ln},
          /* [stepwalk] where the body is, from a step's edge, as the foot lands that first stands past it: its whole sole just on top going up; going down far enough out for its leg to clear the step's corner */
          xl=(w,h)=>.015*w.sc+(h<0?.0215:0)-.05*w.sc*Math.sin(.55),
          /* [stepwalk] nearing a step (within 20 cm of where that foot lands) the walker lengthens or shortens its strides (by up to half), so a foot lands there
             (standing still, it is set at once); where steps follow one another (two within 15 cm ahead or 5 cm behind: fl) its strides are shorter (.42 for .55) and it walks slower (see va);
             it leans forward going up (.05) and back going down (.03), easing in and out over a fifth of a second */
          pse=(w,dt)=>{const on=w.m==='net'||w.m==='lot',R0=.03*w.sc;let D=1e9,n=0,lt=0;w.E=on?sx(w,.2):[];
            for(const [e,h] of w.E){const x=e+xl(w,h);if(x>0)D=Math.min(D,x);if(e>-.05&&e<.15)n++;if(e>-.04&&e<.08&&!lt)lt=h>0?.05:-.03}
            w.fl=n>1;w.ln=(w.ln||0)+(lt-(w.ln||0))*Math.min(1,dt/200);
            if(D<.2){const q=((w.ph+D/R0-Math.PI/2)%Math.PI+Math.PI*1.5)%Math.PI-Math.PI/2,fr=w.cv*dt/R0;w.ph-=w.amp<.05&&!w.cv?q:Math.sign(q)*Math.min(.5*fr,Math.abs(q)*fr/(D/R0))}
            w.amp+=((w.cv>0?w.fl?.42:.55:0)-w.amp)*Math.min(1,dt/120);const a=w.amp*Math.sin(w.ph),L=.05*w.sc;"""

# the body's height eased and never faster than 15 cm a second (both variants)
EASE = ("/* (stopping, its feet come under it: the body settles onto the ground there; and the body never goes up or down faster than 15 cm a second at full size, so the ground flickering under it does not shake it) */"
        "yb=E.g0+(yb-E.g0)*Math.min(1,w.amp/.3);if(w.by!==undefined&&Math.abs(yb-w.by)<.05){const v=.15*w.sc*dt/1000;yb=w.by+Math.max(-v,Math.min(v,yb-w.by))}w.by=yb}")
# the legs: each foot on top of the ground under it (both variants)
LEGS = ("/* [stepwalk] the legs, with a step on its way close by: each foot on top of the ground along the way under it, the highest under its whole sole (1.3 cm round) and under its leg toward the hip "
        "(as far as the leg reaches that way at a kerb's height, so the shin does not cut a step's corner); GM: that ground with the leg at k of its length. The body is held high enough for the shortest leg (.2) to stand there; "
        "the leg it stands on reaches its ground, straightened (to 1.35) or shortened; the one swinging forward is never longer than on the flat, so it is lifted over a step's edge; standing still, both stand */"
        "{const ok=on&&E.length>0,ry=w.yaw+(w.gl||0),c=Math.cos(ry),s=Math.sin(ry),ca=L*Math.cos(a),wl=Math.hypot(w.s.q[0]-w.s.p[0],w.s.q[1]-w.s.p[1])*w.d,fx=(w.s.q[0]-w.s.p[0])/wl,fz=(w.s.q[1]-w.s.p[1])/wl,rf=.013*w.sc,lo=.2,"
        "GM=(i,k)=>{const o=(i?.014:-.014)*w.sc*(c*fx-s*fz)+(i?k:-k)*L*Math.sin(a)*(s*fx+c*fz),t=-Math.sign(o)*(rf+Math.min(.035*Math.tan(Math.abs(a)),k*L*Math.sin(Math.abs(a))));return Math.max(E.G(o-rf),E.G(o),E.G(o+rf),E.G(o+t))};"
        "let h=yb+ca;if(ok){h=Math.max(h,GM(0,lo)+lo*ca,GM(1,lo)+lo*ca);yb=w.by=h-ca}"
        "w.legs.forEach((g,i)=>{const N=k=>(h-GM(i,k))/ca,st=w.amp<.1||Math.cos(w.ph)*(i?-1:1)>0,C=v=>Math.max(lo,Math.min(st?1.35:1,v));let n=1;"
        "/* (a leg's new length moves its foot nearer or further: its ground is looked at again there; where that takes the foot back and forth over an edge, the foot is set on the edge; "
        "and a foot still in the ground there is drawn up onto it, or the leg is at its shortest, which always stands clear) */"
        "if(ok){const p=C(N(1));n=C(N(p));if(Math.abs(n-p)>.01){let l=Math.min(p,n),u=Math.max(p,n);const gl=C(N(l))>l;for(let j=0;j<5;j++){const m=(l+u)/2;if(C(N(m))>m===gl)l=m;else u=m}n=(l+u)/2}"
        "if(N(n)<n-.02){n=C(N(n));if(N(n)<n-.02)n=lo}}"
        "g.scale.y=n})}")
POSE_A = "w.g.position.set(w.x,w.y-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);"
POSE_END = "w.g.position.set(w.x,yb-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);"
POSE_B1 = ("/* [stepwalk] the body: each step taken smoothly (smoothstep) over 10 cm about its edge, about one of the walker's steps (ref. a person stepping up onto a kerb); "
           "where steps follow one another, an even climb with a slight beat at each tread */"
           "const on=w.m==='net'||w.m==='lot',E=on?sx(w,.1):null;let yb=w.y;if(on){yb=E.g0;for(const [e,h] of E){const [p,q]=sw(w,h,.05,-.05);if(e<p&&e>q)yb+=h*(THREE.MathUtils.smoothstep(p-e,0,p-q)-(e<=0))}"
           + EASE + LEGS + POSE_END)
POSE_B2 = ("/* [stepwalk] the body: each step taken smoothly (smoothstep, over 8 cm at full size), timed to the foot that lands just past the edge (xl: where the body is then): "
           "up, from just before it lands (the heel behind lifting) to the next step; down, sinking as it reaches down, landing softly just after */"
           "const E=w.E;let yb=w.y;if(on){const W=.08*w.sc;yb=E.g0;for(const [e,h] of E){const b=(h>0?.4:.6)*W-xl(w,h),[p,q]=sw(w,h,b,b-W);if(e<p&&e>q)yb+=h*(THREE.MathUtils.smoothstep(p-e,0,p-q)-(e<=0))}"
           + EASE + LEGS + POSE_END)
VA_A = "let va=1;for(const o of P){"
VA_B = "let va=/* [stepwalk] (a fifth slower on a flight) */w.fl?.8:1;for(const o of P){"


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
    ap.add_argument('--src', required=True)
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

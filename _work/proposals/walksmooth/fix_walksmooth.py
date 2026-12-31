#!/usr/bin/env python3
"""[walksmooth] the walking people still jerked (user, 12/31: "the people are still choppy"). Measured by stepping the town's own animation
at 60 fps, 30 fps and an uneven 16/33/16/50 ms and logging every walker every frame, the jerks were, in order:
  node   at every walk's end (each pavement piece, each corner, each kerb) the walker stood still for one frame: the frame's step was thrown away.
         The rest of the step is now taken along the new walk. And a step aside was counted twice when the new walk turned (once in how far along
         the new walk it stands, once more as the step aside itself): a jump of up to 6 cm coming off a crossing, then a slide back. It is now
         counted once; what is left of it along the way fades at no more than .3 of the walker's pace (it used to add up to its whole pace).
  turn   at a corner it froze until it had turned to within 69 degrees, then went at full pace in one frame. It now walks on round the corner,
         slowing to no less than .3 of its pace while it turns and picking up again; only a turn right round (over 109 degrees) is made standing,
         and from any stand (a turn round, a pause, being held up) it sets off over 0.3 s instead of at full pace at once. The turn itself
         ends gently (its last 14 degrees slow down) instead of stopping dead. Toward a dead end, and the end of a street at the water, it
         slows to a quarter of its pace before it turns round (it used to turn round at full or half pace).
  held   held up by someone, the step aside went on changing unseen (the part along the way fading), and showed as a jump of 2-3 cm when
         it could step again. Held up, the step aside now stays as drawn; squeezing past, each legal sideways step is drawn as it is made.
  kerb   waiting at a crossing it stopped dead from full pace 3 cm on. It now brakes evenly over those 3 cm (as one giving way already did).
  pose   a kerb, a doorstep or a stair moved the figure up or down 2.5 cm in one frame: it now takes a tenth of a second; and the look up at
         a cherry tilts over 0.2 s, not in one frame.
  shadow the walkers' shadow update built two strings per walker per frame only to compare five whole numbers (16% of all the garbage the
         animation makes, which the collector then stops a frame for): compared as numbers now. Nothing else changes.
No random draw is added, removed or moved; the rules that keep walkers apart (the step that brings one too near another is not taken) are untouched.
usage: fix_walksmooth.py (--check | -o OUT) --src IN [--part node,turn,held,kerb,pose,shadow]"""
import argparse, os, sys
ALL = ['node', 'turn', 'held', 'kerb', 'pose', 'shadow']
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', default=','.join(ALL))
a = ap.parse_args()
parts = [p for p in a.part.split(',') if p]
if not parts or any(p not in ALL for p in parts):
    sys.exit('--part: any of ' + ','.join(ALL))
t = open(a.src, encoding='utf-8').read()
R = {
 'node': [
  ("if(go&&(u<0||u>w.s.len)){let n=u<0?w.s.A:w.s.B;go=false;",
   "if(go&&(u<0||u>w.s.len)){let n=u<0?w.s.A:w.s.B;go=false;/* [walksmooth] (how far this frame's step went past the walk's end) */const rem=u<0?-u:u-w.s.len;"),
  ("const ox0=w.ox,oz0=w.oz;let vin=1;{const s=w.s,ta=", "let ox0=w.ox,oz0=w.oz,vin=1;{const s=w.s,ta="),
  ("a=Math.max(0,Math.min(.06,e));w.u=w.d>0?a:s.len-a}}",
   "a=Math.max(0,Math.min(.06,e));w.u=w.d>0?a:s.len-a;"
   "/* [walksmooth] (what of its step aside lies along the new walk is now in how far along it stands, so it is taken out of the step aside: counted twice it was a jump of up to 6 cm round a corner; "
   "and the rest of this frame's step is taken along the new walk rather than lost, so it no longer stands still for a frame at every walk's end; onto a crossing it first looks, as before) */"
   "{const fl=Math.hypot(s.q[0]-s.p[0],s.q[1]-s.p[1])||1,ux=(s.q[0]-s.p[0])*w.d/fl*a,uz=(s.q[1]-s.p[1])*w.d/fl*a;w.ox-=ux;w.oz-=uz;ox0-=ux;oz0-=uz;if(!w.xw){u=w.u+w.d*Math.min(rem,s.len-a);go=true}}}}"),
  ("az=oz-nz*l,f=1-Math.min(1,dt/300);",
   "az=oz-nz*l,/* [walksmooth] (it fades at no more than .3 of its pace: it used to add as much as its whole pace for a moment) */al=Math.hypot(ax,az),f=al>0?1-Math.min(1,dt/300,.3*w.v*dt/al):1;"),
 ],
 'turn': [
  ("w.yaw+=Math.sign(dy)*Math.min(Math.abs(dy),.006*dt);if(Math.abs(dy-ln)>1.2)go=false;",
   "/* [walksmooth] the turn slows over its last 14 degrees instead of stopping dead; round a corner it walks on, slower (see its pace below), and only a turn right round (over 109 degrees) is made standing, from which it sets off anew */"
   "w.yaw+=Math.sign(dy)*Math.min(Math.abs(dy),dt*Math.min(.006,.0012+.02*Math.abs(dy)));const tn=Math.abs(dy-ln);if(tn>1.9){go=false;w.vk=0}"),
  ("let go=dt>0;if(w.pz>0){w.pz-=dt;go=false}else w.lk=undefined;",
   "let go=dt>0;if(w.pz>0){w.pz-=dt;go=false;/* [walksmooth] (after a pause it sets off over 0.3 s) */w.vk=0}else w.lk=undefined;"),
  ("const vt=Math.min(vf,va,vin);",
   "const vt=Math.min(vf,va,vin,/* [walksmooth] turning (over 29 degrees still to go): down to .3 of its pace */tn>.5?Math.max(.3,1.5-tn):1);"),
  ("const r=(w.d>0?w.s.len-w.u:w.u)+se.x-w.sb;if(r>.004)va=Math.min(va,.5+.5*Math.min(1,r/.06));",
   "const r=(w.d>0?w.s.len-w.u:w.u)+se.x-w.sb;if(r>.004)va=Math.min(va,/* [walksmooth] to a quarter of its pace (was half) */.25+.75*Math.min(1,r/.06));"),
  ("{const se=w.s.se;if(se&&se.d===w.d&&w.m==='net'",
   "/* [walksmooth] toward a dead end (a pavement's end with no other way on, no way out, no door) it slows over its last 6 cm to a quarter of its pace, and turns round there as before */"
   "{const nE=w.d>0?w.s.B:w.s.A;if(w.s.k==='p'&&nE&&nE.e.length===1&&!nE.out)va=Math.min(va,.25+.75*Math.min(1,(w.d>0?w.s.len-w.u:w.u)/.06))}"
   "{const se=w.s.se;if(se&&se.d===w.d&&w.m==='net'"),
  ("if(bo||car){if(go)w.st+=dt;",
   "if(bo||car){if(go)w.st+=dt;/* [walksmooth] (held up, it sets off again over up to 0.3 s) */w.vk=Math.max(0,(w.vk??1)-dt/100);"),
 ],
 'held': [
  ("if(!w.sq){[w.ox,w.oz]=cl(ox0,oz0);w.ovx=w.ovz=0}",
   "/* [walksmooth] (exactly where it is drawn: the part along the way used to go on fading unseen, a jump when it stepped on; and squeezing past, alone, each step aside that does not bring it nearer anyone is drawn as it is made, not all at once later) */"
   "if(!w.sq){w.ox=ox0;w.oz=oz0;w.ovx=w.ovz=0}else if(!car&&!w.G){pos(w.s,w.u,q);q[0]+=w.ox;q[2]+=w.oz;if(!near(q[0],q[2])){w.x=q[0];w.z=q[2]}}"),
 ],
 'kerb': [
  ("let va=1;for(const o of P){if(o===w||!o.g.visible||w.G&&o.G===w.G)continue;const dx=o.x-w.x,dz=o.z-w.z,ah=dx*hx+dz*hz;if(ah<=0||ah>.3",
   "let va=/* [walksmooth] waiting at a crossing it brakes evenly over its 3 cm to the kerb (it stopped dead there) */w.xw?Math.sqrt(Math.max(0,Math.min(1,((w.d>0?.03-w.u:w.u-w.s.len+.03)-.002)/.06))):1;"
   "for(const o of P){if(o===w||!o.g.visible||w.G&&o.G===w.G)continue;const dx=o.x-w.x,dz=o.z-w.z,ah=dx*hx+dz*hz;if(ah<=0||ah>.3"),
 ],
 'pose': [
  ("w.g.position.set(w.x,w.y-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);w.g.rotation.x=w.pz>0&&w.lk!==undefined?-.12:0;",
   "/* [walksmooth] a kerb, a doorstep or a stair (a change of level of 4 mm to 6 cm in one frame) is stepped up or down over about a tenth of a second (25 cm a second), not in one frame; "
   "and the look up at a cherry tilts over 0.2 s */"
   "{const d=w.y-(w.py??w.y),far=Math.hypot(w.x-(w.px??w.x),w.z-(w.pq??w.z))>.02;w.py=w.y;w.px=w.x;w.pq=w.z;/* (not when it has come back in somewhere else) */w.yo=far||Math.abs(d)>.06?0:(w.yo||0)-(Math.abs(d)>.004?d:0);w.yo-=Math.sign(w.yo)*Math.min(Math.abs(w.yo),.00025*dt)}"
   "w.g.position.set(w.x,w.y+w.yo-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);w.g.rotation.x+=Math.max(-.0006*dt,Math.min(.0006*dt,(w.pz>0&&w.lk!==undefined?-.12:0)-w.g.rotation.x));"),
 ],
 'shadow': [
  ("if(h.bx&&h.bx.join()===[i0,i1,j0,j1,yq].join())return;h.bx=[i0,i1,j0,j1,yq];",
   "/* [walksmooth] (compared as numbers: two strings were built for every walker every frame) */{const b=h.bx;if(b&&b[0]===i0&&b[1]===i1&&b[2]===j0&&b[3]===j1&&b[4]===yq)return}h.bx=[i0,i1,j0,j1,yq];"),
 ],
}
for p in ALL:
    if p not in parts:
        continue
    for o, n in R[p]:
        if t.count(o) != 1:
            sys.exit('anchor x%d (%s): %s' % (t.count(o), p, o[:60]))
        t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

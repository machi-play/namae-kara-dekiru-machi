#!/usr/bin/env python3
"""[walksmooth] the walking people still jerked (user, 12/31: "the people are still choppy"). Measured by stepping the town's own animation
at 60 fps, 30 fps and an uneven 16/33/16/50 ms and logging every walker every frame, the jerks were, in order:
  node   at every walk's end (each pavement piece, each corner, each kerb) the walker stood still for one frame: the frame's step was thrown away.
         The rest of the step is now taken along the new walk. And it jumped there, up to 6 cm: its step aside was counted twice when the new
         walk turned (once in how far along the new walk it stands, once more as the step aside itself), and two walks' ends do not always meet
         (pavements of different widths end up to 3.5 cm apart). It now starts the new walk exactly where it is drawn, and what that leaves beside
         the way eases out as any step aside does; along the way it fades at no more than .3 of the walker's pace (it used to add up to its whole
         pace). The same going out over the island's edge (it used to stand a frame, jump to the middle of the way and face the way out at once)
         and coming in over it. And where the room beside the way narrows from one step to the next, one stepped aside jumped in by a centimetre
         or more: it now comes in at its own pace (from at most 1.5 cm outside the room, for a tenth of a second).
  turn   at a corner it froze until it had turned to within 69 degrees, then went at full pace in one frame. It now walks on round the corner,
         slowing to no less than .3 of its pace while it turns and picking up again; only a turn right round (over 109 degrees) is made standing,
         and from any stand (a turn round, a pause, being held up) it sets off over 0.3 s instead of at full pace at once. The turn itself
         ends gently (its last 14 degrees slow down) instead of stopping dead. Toward a dead end, and the end of a street at the water, it
         slows to a quarter of its pace before it turns round (it used to turn round at full or half pace).
  held   held up by someone, the step aside went on changing unseen (the part along the way fading), and showed as a jump of 2-3 cm when
         it could step again. Held up, the step aside now stays as drawn; squeezing past, each legal sideways step is drawn as it is made.
  kerb   waiting at a crossing it stopped dead from full pace 3 cm on, and it took those 3 cm at its crossing pace (1.25 to 1.5 times its own:
         a lurch forward, then the stop). It now brakes evenly over those 3 cm at its own pace (as one giving way already did), and the quicker
         pace of a crossing comes and goes over 0.15-0.3 s instead of in one frame.
  pose   a kerb, a doorstep or a stair moved the figure up or down 2.5 cm in one frame: it now takes a tenth of a second; and the look up at
         a cherry tilts over 0.2 s, not in one frame.
  wait   one waiting at a crossing's kerb looked shoved when another walked up: it stood still until the other had been held up against it
         (6-7 cm off) for 0.2 s, then the two squeezed past each other, the one standing sliding aside with its legs still. Now one waiting
         at a kerb is never drawn into a squeeze: the other goes round it alone, or with no room stands behind it until the light. The one
         waiting makes room by itself and early instead: when someone walking is within 20 cm (still 8 cm or more off) and heading for where
         it stands, it steps 5 cm along the kerb away from that one (never toward the middle of the crossing), at the gentle pace of any step
         aside, and back to its lane when the other has gone 20 cm away; once at rest it does not start to move while anyone is nearer than
         8 cm. And anyone standing who is moved a little takes small steps, not a slide.
  shadow the walkers' shadow update built two strings per walker per frame only to compare five whole numbers (16% of all the garbage the
         animation makes, which the collector then stops a frame for): compared as numbers now. Nothing else changes.
No random draw is added, removed or moved; the rules that keep walkers apart (the step that brings one too near another is not taken) are untouched.
usage: fix_walksmooth.py (--check | -o OUT) --src IN [--part node,turn,held,kerb,pose,shadow,wait]"""
import argparse, os, sys
ALL = ['node', 'turn', 'held', 'kerb', 'pose', 'shadow', 'wait']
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
   "/* [walksmooth] (it starts the new walk exactly where it is drawn: its step aside becomes what is left between there and its place on the new walk. That part of it along the new walk used to be counted twice, and the two walks' ends do not always meet: a jump of up to 6 cm; "
   "and the rest of this frame's step is taken along the new walk rather than lost, so it no longer stands still for a frame at every walk's end; toward a crossing no further than its kerb, where it first looks, as before) */"
   "{const h=w.hs[w.hs.length-1].s,j=jnGap(h,h.B===n?h.len:0,s,w.u);w.ox+=j[0];w.oz+=j[1];ox0+=j[0];oz0+=j[1];u=w.u+w.d*Math.min(rem,w.xw?Math.max(0,.028-a):s.len-a);go=true}}}"),
  ("let last=0;anim.push(t=>{const dt=last?Math.max(0,Math.min(60,t-last)):0;last=t;const m=t%SC;\n",
   "/* [walksmooth] from the end of one walk to where it starts on the next: the two do not always meet (pavements of different widths end up to 3.5 cm apart, side by side), and it used to jump across */"
   "const jnGap=(s0,u0,s1,u1)=>{const a=pos(s0,u0,[0,0,0]),b=pos(s1,u1,[0,0,0]);return [a[0]-b[0],a[2]-b[2]]};"
   "let last=0;anim.push(t=>{const dt=last?Math.max(0,Math.min(60,t-last)):0;last=t;const m=t%SC;\n"),
  ("const h=w.gb.shift();w.hs.pop();w.s=h.s;w.d=-h.d;u=w.u=h.d>0?h.s.len:0;",
   "const h=w.gb.shift(),/* [walksmooth] (backing off on to the walk before: no jump either) */j=jnGap(w.s,u<0?0:w.s.len,h.s,h.d>0?h.s.len:0);w.ox+=j[0];w.oz+=j[1];ox0+=j[0];oz0+=j[1];w.hs.pop();w.s=h.s;w.d=-h.d;u=w.u=h.d>0?h.s.len:0;"),
  ("if(n?.out&&!w.home){w.m='exit';w.en=n;w.eu=0;w.xw=false;w.yaw=Math.atan2(n.out[0],n.out[1]);continue}",
   "if(n?.out&&!w.home){w.m='exit';w.en=n;w.xw=false;/* [walksmooth] it goes out from where it stands (beside the way too: it used to jump on to the middle of the way, up to 6 cm), "
   "and takes this frame's step unless anyone is within 9 cm (then it stands this one frame, as it always did) */"
   "{const dx=w.x-n.x,dz=w.z-n.z,al=dx*n.out[0]+dz*n.out[1],fr=P.some(o=>o!==w&&o.g.visible&&!(w.G&&o.G===w.G)&&Math.hypot(o.x-w.x,o.z-w.z)<.09)?0:Math.abs(u-w.u);"
   "w.eo=[dx-n.out[0]*al,dz-n.out[1]*al];w.eu=al+fr;w.x+=n.out[0]*fr;w.z+=n.out[1]*fr;w.ph+=fr/(.03*w.sc);w.cv=fr/dt;if(fr&&w.G)tp(w.G,w)}pose(w,dt);continue}"),
  ("if(w.m==='exit'||w.m==='enter'){const e=w.en,eu=w.eu+(w.m==='exit'?1:-1)*w.v*dt,nx=e.x+e.out[0]*eu,nz=e.z+e.out[1]*eu,",
   "if(w.m==='exit'||w.m==='enter'){const e=w.en,/* [walksmooth] (going out: beside the way as it was, and it turns to the way out as it turns anywhere, not in one frame) */ex=w.m==='exit',"
   "eu=w.eu+(ex?1:-1)*w.v*dt,nx=e.x+e.out[0]*eu+(ex?w.eo[0]:0),nz=e.z+e.out[1]*eu+(ex?w.eo[1]:0),"),
  ("w.est=bk?(w.est||0)+dt:0;if(st){w.eu=eu;w.x=nx;w.z=nz;if(w.G)tp(w.G,w)}",
   "w.est=bk?(w.est||0)+dt:0;if(st){w.eu=eu;w.x=nx;w.z=nz;if(w.G)tp(w.G,w)}if(ex){let dy=Math.atan2(e.out[0],e.out[1])-w.yaw;dy=Math.atan2(Math.sin(dy),Math.cos(dy));w.yaw+=Math.sign(dy)*Math.min(Math.abs(dy),.006*dt)}"),
  ("w.u=w.d>0?0:s.len;w.hs=[];w.xw=false;w.ox=w.oz=w.ovx=w.ovz=0}",
   "w.u=w.d>0?0:s.len;w.hs=[];w.xw=false;w.ovx=w.ovz=0;/* [walksmooth] (coming in over the edge it starts its walk where it is drawn: the way in and the pavement's line are up to 1.5 cm apart, and it used to jump across) */{const b=pos(s,w.u,[0,0,0]);w.ox=w.x-b[0];w.oz=w.z-b[2]}}"),
  ("l=ox*nx+oz*nz,lc=Math.max(lo,Math.min(hi,l)),ax=ox-nx*l,",
   "l=ox*nx+oz*nz,lh=Math.max(lo,Math.min(hi,l)),/* [walksmooth] (where the room narrows from one step to the next it comes in at its own pace, from no more than 1.5 cm outside: it used to jump in, a centimetre or more at once) */"
   "lc=lh+Math.sign(l-lh)*Math.max(0,Math.min(.015,Math.abs(l-lh)-w.v*dt)),ax=ox-nx*l,"),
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
   "if(!w.sq){w.ox=ox0;w.oz=oz0;w.ovx=w.ovz=0}else if(!car&&!w.G){pos(w.s,w.u,q);const ex=q[0]+w.ox-w.x,ez=q[2]+w.oz-w.z,el=Math.hypot(ex,ez);if(!near(w.x+ex,w.z+ez)){w.x+=ex;w.z+=ez}/* (and a step aside that cannot be drawn does not run more than 3 mm ahead of where it stands: it used to pile up unseen and show all at once, a slide quicker than it walks) */else if(el>.003){w.ox-=ex*(1-.003/el);w.oz-=ez*(1-.003/el);w.ovx=w.ovz=0}}"),
 ],
 'kerb': [
  ("let va=1;for(const o of P){if(o===w||!o.g.visible||w.G&&o.G===w.G)continue;const dx=o.x-w.x,dz=o.z-w.z,ah=dx*hx+dz*hz;if(ah<=0||ah>.3",
   "let va=/* [walksmooth] waiting at a crossing it brakes evenly over its 3 cm to the kerb (it stopped dead there) */w.xw?Math.sqrt(Math.max(0,Math.min(1,((w.d>0?.03-w.u:w.u-w.s.len+.03)-.002)/.06))):1;"
   "for(const o of P){if(o===w||!o.g.visible||w.G&&o.G===w.G)continue;const dx=o.x-w.x,dz=o.z-w.z,ah=dx*hx+dz*hz;if(ah<=0||ah>.3"),
  ("let u=w.u+w.d*w.v*xf*w.vk*(w.yd>0?0:1)*dt;",
   "/* [walksmooth] its quicker pace on a crossing (1.25 times, up to 1.5 hurrying) comes and goes over 0.15-0.3 s, and not before it sets out: it used to change in one frame, and one coming up to a red light took its last 3 cm to the kerb at 1.5 times its pace */"
   "w.xk=(w.xk??1)+Math.max(-dt/600,Math.min(dt/600,(w.xw?1:xf)-(w.xk??1)));let u=w.u+w.d*w.v*w.xk*w.vk*(w.yd>0?0:1)*dt;"),
 ],
 'pose': [
  ("w.g.position.set(w.x,w.y-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);w.g.rotation.x=w.pz>0&&w.lk!==undefined?-.12:0;",
   "/* [walksmooth] a kerb, a doorstep or a stair (a change of level of 4 mm to 6 cm in one frame) is stepped up or down over about a tenth of a second (25 cm a second), not in one frame; "
   "and the look up at a cherry tilts over 0.2 s */"
   "{const d=w.y-(w.py??w.y),far=Math.hypot(w.x-(w.px??w.x),w.z-(w.pq??w.z))>.02;w.py=w.y;w.px=w.x;w.pq=w.z;/* (not when it has come back in somewhere else) */w.yo=far||Math.abs(d)>.06?0:(w.yo||0)-(Math.abs(d)>.004?d:0);w.yo-=Math.sign(w.yo)*Math.min(Math.abs(w.yo),.00025*dt)}"
   "w.g.position.set(w.x,w.y+w.yo-L*(1-Math.cos(a)),w.z);w.g.rotation.y=w.yaw+(w.gl||0);w.g.rotation.x+=Math.max(-.0006*dt,Math.min(.0006*dt,(w.pz>0&&w.lk!==undefined?-.12:0)-w.g.rotation.x));"),
 ],
 'wait': [
  ("/* on a crossing, and waiting at its kerb: in its lane (qo), on its own left half of the zebra;",
   "/* [walksmooth] one waiting at a kerb looked shoved when another came up: it stood until the other had been held up against it for 0.2 s (6-7 cm off), and then the two squeezed past each other, the one standing sliding aside. "
   "Now one that has come to the kerb (2 cm or more on to the crossing's walk) neither starts a squeeze nor is drawn into one. It makes room by itself and early instead: when someone walking (wa) comes within 20 cm, still 8 cm or more off, heading to pass within 9 cm of it, "
   "it steps 5 cm along the kerb away from that one (never nearer the middle of the crossing than the inner lane, 3.5 cm: its own half), and back to its lane when the other is 20 cm away again; "
   "once at rest it does not start to move while anyone is nearer than 8 cm (wn: the nearest) */"
   "if(w.xw&&(w.d>0?w.u:w.s.len-w.u)>.02&&!w.G){let ap=null;w.wn=9;for(const o of P){if(o===w||!o.g.visible)continue;const dx=w.x-o.x,dz=w.z-o.z,d=Math.hypot(dx,dz);if(d<w.wn)w.wn=d;"
   "if(!ap&&o.cv>0&&d<.2&&d>=.08){const ax=Math.sin(o.yaw),az=Math.cos(o.yaw);if(dx*ax+dz*az>0&&Math.abs(dx*az-dz*ax)<.09)ap=o}}"
   "if(w.wa&&(!w.wa.o.g.visible||Math.hypot(w.wa.o.x-w.x,w.wa.o.z-w.z)>.2))w.wa=null;if(!w.wa&&ap)w.wa={o:ap,sd:0}}else w.wa=null;\n            "
   "/* on a crossing, and waiting at its kerb: in its lane (qo), on its own left half of the zebra;"),
  ("s.k==='x'?w.qo:lg*.06;",
   "s.k==='x'?w.qo:lg*.06;/* [walksmooth] (waiting at a kerb: aside from the one coming, see above; and where it is while anyone is within 8 cm of it at rest) */"
   "if(w.xw&&!o&&(w.d>0?w.u:w.s.len-w.u)>.02){if(w.wa){if(!w.wa.sd)w.wa.sd=(w.wa.o.x-w.x)*lx+(w.wa.o.z-w.z)*lz>0?-1:1;L=Math.max(.035,w.qo+.05*w.wa.sd)}if(!w.ovx&&!w.ovz&&w.wn<.08)L=w.ox*lx+w.oz*lz}"),
  ("if(bo&&w.st>200&&(bo.st>200||bo.cv===0||bo.G)){w.sq=bo;if(!bo.sq)bo.sq=w}",
   "if(bo&&w.st>200&&(bo.st>200||bo.cv===0||bo.G)&&/* [walksmooth] (one that has come to a kerb to wait starts no squeeze, and one waiting at a kerb is not drawn into one: the other goes round it alone, or with no room stands behind it) */!(w.xw&&(w.d>0?w.u:w.s.len-w.u)>.02)){w.sq=bo;if(!bo.sq&&!bo.xw)bo.sq=w}"),
  ("{w.sq=o;if(!o.sq)o.sq=w;w.yd=o.G?6000:2500}",
   "{w.sq=o;if(!o.sq&&/* [walksmooth] (not one waiting at a kerb) */!o.xw)o.sq=w;w.yd=o.G?6000:2500}"),
  ("w.amp+=((w.cv>0?.55:0)-w.amp)*Math.min(1,dt/120);",
   "/* [walksmooth] one standing that is moved (a step aside while it waits) takes steps too, smaller ones: it used to slide with its legs still */"
   "{const st=Math.hypot(w.x-(w.sx??w.x),w.z-(w.sz??w.z));w.sx=w.x;w.sz=w.z;w.sv=!(w.cv>0)&&st>1e-5&&st<.01;if(w.sv)w.ph+=st/(.03*w.sc)}"
   "w.amp+=((w.cv>0?.55:w.sv?.35:0)-w.amp)*Math.min(1,dt/120);"),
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

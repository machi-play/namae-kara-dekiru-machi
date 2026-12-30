#!/usr/bin/env python3
"""[nofreeze] 人同士がぶつかったとき、しばらく固まらない (12/29: 「人同士がぶつかったときしばらく固まるのやめよう」「どうしようもなく止まった時の対策も」
「横断歩道で待っている人とその道をそのまま通りたい人とで対立する」).
What was wrong (all in the walkers' step):
 1. Two held up face to face stood 0.6 s before they began to squeeze past each other, 1.2 s (in the middle of a pavement 3 s) before one backed off where they could
    not pass, and 4 s (middle of a pavement 6 s) before one turned back; the last way out of a knot came only after 8 s (by a crossing 6 s, turning back after 18 s).
 2. One giving way with no wider spot behind it turned back even at a dead end; there it was turned round again at once, and so it turned on the spot every frame
    (never moving) until the other reached it and the 8 s rule let it go.
 3. One walking on along a pavement was held up 7.5 cm short of someone waiting at a crossing's kerb, and the two stood there.
The fix:
 1. They squeeze past after 0.2 s; where they cannot pass one backs off after 1.2 s, and one held up 2 s turns back (a line of schoolchildren keeps its own times).
 2. One giving way turns back only if it has a wider spot behind or a way it came by (not where it has just turned round).
 3. One waiting at a kerb is walked past as close as two squeezing past each other (bodies and 6 mm), without stopping.
 5. One giving way walks to its waiting spot no quicker than it need be there as the other comes by (down to .4 of its pace), so it stands there less.
 4. The last resort: one (not a schoolchild) that has got no further than 3 cm for 2.5 s turns back; if 2.5 s later it still has not got on, it fades out where it stands and
    comes back in at a free spot elsewhere (the town's own way of leaving); by a crossing it first stands aside twice (after 2 and 4 s), then turns back (6 s), then fades (8 s). Waiting aside for one who is himself standing, or for longer than 3 s, counts as not getting on.
No draw is added to the town's layout; nobody passes through anybody (the rule that a step into someone is not taken is unchanged, but for 3).
usage: fix_nofreeze.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 # 2. giving way with nowhere to back off to
 ("&&line(w).length===1){const y=wide(w);w.st=0;w.d=-w.d;if(y){w.yb=y[0].u??undefined;w.gb=y.slice(1)}else w.hs=[]}}break}}}",
  "&&line(w).length===1){const y=wide(w);/* [nofreeze] (with no wider spot it turns back only along a way it came by: not where it has just turned round, as at a dead end, where it would turn on the spot for good) */if(y||w.hs.length){w.st=0;w.d=-w.d;if(y){w.yb=y[0].u??undefined;w.gb=y.slice(1)}else w.hs=[]}}}break}}}"),
 # 3. past one waiting at a kerb
 ("if(w.sq===o||o.sq===w||o.G&&w.sq&&w.sq.G===o.G)return d<pd(w,o)",
  "/* [nofreeze] (and one walking on along a pavement past one waiting at a crossing's kerb: it goes by without stopping) */if(w.sq===o||o.sq===w||o.G&&w.sq&&w.sq.G===o.G||o.xw&&!(o.cv>0)&&!w.xw&&w.s.k==='p')return d<pd(w,o)"),
 # 1. squeeze, back off, turn back: sooner
 ("/* held up a moment (0.6 s) by one who stands", "/* held up a moment ([nofreeze] 0.2 s, was 0.6 s) by one who stands"),
 ("if(bo&&w.st>600&&(bo.st>600||bo.cv===0||bo.G)){w.sq=bo;", "if(bo&&w.st>200&&(bo.st>200||bo.cv===0||bo.G)){w.sq=bo;"),
 ("in the middle of a pavement only after 3 s): the one that gives way", "[nofreeze] after 1.2 s anywhere, was 3 s in the middle of a pavement): the one that gives way"),
 ("held up long (4 s; in the middle of a pavement 6 s; not at a crossing", "held up long ([nofreeze] 2 s; a line of schoolchildren as before, 4 s, in the middle of a pavement 6 s; not at a crossing"),
 ("if(ff&&w.st>(m2?3000:1200)&&bo.st>1200&&", "if(ff&&w.st>1200&&bo.st>1200&&"),
 ("if(w.st>(m2?6000:4000)&&!kz(w)&&!(w.lxc>0)){", "if(w.st>(w.G?m2?6000:4000:2000)&&!kz(w)&&!(w.lxc>0)){"),
 # 4. the last resort
 ("elsewhere it turns back at once; one that turns back so leaves at the next bend or door */",
  "elsewhere it turns back at once; one that turns back so leaves at the next bend or door.\n"
  "               [nofreeze] the times are now 2.5 s (at a crossing 2 s; a line of schoolchildren as before), and one that has turned back (at a crossing: stood aside twice and then turned back, or could not) and\n"
  "               still has not got on fades out where it stands and comes back in elsewhere (see [leaving]): so nobody stands in a knot longer than 5 s (at a crossing 8 s) */"),
 ("if((w.sd+=dt)>(kx?6000:8000)){", "if((w.sd+=dt)>(w.G?kx?6000:8000:kx?2000:2500)){"),
 ("if(o&&kx&&(w.yc<3||w.s.k==='x')&&!w.G){w.sq=o;if(!o.sq)o.sq=w;w.yd=o.G?6000:2500}else if(w.s.k==='p'&&!w.G){w.d=-w.d;w.hs=[];w.yb=undefined;w.gb=null;w.er=0;w.yc=0;w.su=w.u}}}",
  "if(!w.G&&w.yc>(kx?3:1)){if(!w.fv)fade(w,-1)}else if(o&&kx&&w.yc<3&&!w.G){w.sq=o;if(!o.sq)o.sq=w;w.yd=o.G?6000:2500}else if(w.s.k==='p'&&!w.G){w.d=-w.d;w.hs=[];w.yb=undefined;w.gb=null;w.er=0;w.su=w.u}}}"),
 # 5. giving way: no hurry to its waiting spot
 ("if(w.yf){let r=0;for(const p of way(w))if(p.s===w.ys.s){r=Math.max(0,p.t0+(w.ys.u-p.u0)*p.d);break}va=Math.min(va,Math.sqrt(Math.max(0,Math.min(1,(r-.002)/.06))))}",
  "if(w.yf){let r=0;const Wy=way(w),to=onc(Wy,w.yf);for(const p of Wy)if(p.s===w.ys.s){r=Math.max(0,p.t0+(w.ys.u-p.u0)*p.d);break}va=Math.min(va,Math.sqrt(Math.max(0,Math.min(1,(r-.002)/.06))));"
  "/* [nofreeze] (and it walks there no quicker than it need to be there as the other comes by, down to .4 of its pace: so it strolls up rather than stand waiting) */if(to>r)va=Math.min(va,Math.max(.4,r*w.yf.v/((to-r)*w.v)))}"),
 ("if(!w.xw&&!(w.pz>0)&&!w.yf&&w.s===w.ss&&Math.abs(w.u-w.su)<.03){",
  "if(!w.xw&&!(w.pz>0)&&/* [nofreeze] (waiting aside counts as waiting only while the one it waits for is walking, and for 3 s) */!(w.yf&&w.yf.cv>0&&!(w.yw>3000))&&w.s===w.ss&&Math.abs(w.u-w.su)<.03){"),
 ("if(me){if(pw.sp){w.yf=o;w.ys=pw.sp;w.yw=0}",
  "if(me){if(pw.sp){w.yf=o;w.ys=pw.sp;/* [nofreeze] (giving way to one after another without a step between, its wait runs on) */if(w.cv>0)w.yw=0}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for o, n in EDITS:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

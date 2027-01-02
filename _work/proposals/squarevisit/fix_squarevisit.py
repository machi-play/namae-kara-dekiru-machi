#!/usr/bin/env python3
"""[squarevisit] a street walker who comes up a landmark's footpath stays a while (user, 12/31, at the fountain square and the observation tower:
"someone comes in from the street at the start and leaves again at once without staying").
Measured in the body (珠, 軌塔遊, 150 s): the one put on each landmark's footpath at the start, and any walker who turns up it later, went in, stood 1-2.5 s at the
entrance, walked to one to four spots with no stop at them, and went back (17 s at the fountain, 5.5 s and 15 cm in at the tower); where six tries found no clear
straight walk it turned round at the entrance at once.
Now, in stroll() only (the per-frame code is as it was): a clear walk is looked for up to 24 times (the last 12 for a spot half as far off); at each spot it reaches it stands 6-20 s (under a cherry in
blossom at least as long as before) before the next, and as long at the last one before it walks back out the way it came. Two to four spots, as before.
usage: fix_squarevisit.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [
 ("for(let k=0;k<6;k++){let g=a.W((R()-.5)*(a.S-.3),(R()-.5)*(a.S-.3));",
  "for(let k=0;k</* [squarevisit] 24 tries (was 6), the last 12 for a spot half as far */24;k++){let g=a.W((R()-.5)*(a.S-.3),(R()-.5)*(a.S-.3));if(k>11)g=[(g[0]+w.x)/2,(g[1]+w.z)/2];"),
 ("w.pz=800+R()*1700;", "w.pz=/* [squarevisit] at a spot it has walked to it stands 6-20 s (at the entrance, as before, 1-2.5 s) */w.stk.length>1?6000+R()*14000:800+R()*1700;"),
 ("if(c){w.pz=2500+R()*2500;", "if(c){w.pz=Math.max(w.pz,2500+R()*2500);"),
 ("w.bk=true;if(w.d>0&&w.s.k!=='l'){w.d=-1;return}", "/* [squarevisit] and as long at its last spot, before it goes back */if(!w.bk&&w.stk.length)w.pz=6000+R()*14000;w.bk=true;if(w.d>0&&w.s.k!=='l'){w.d=-1;return}"),
]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

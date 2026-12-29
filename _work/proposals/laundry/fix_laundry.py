#!/usr/bin/env python3
"""洗濯物を落ちてこないように: while the town comes in (the reveal), a house yard's 物干し (lot 'shed') and its washing no longer fall from the sky;
they come in as one thing, with nothing dropping. Uses the reveal's ids from [revealfall] (rvAs: RVPP pops up in place, RVOB is one made thing).

v1: 物干しごと、その場にぽんと - the feet, posts, poles and the washing are one figure-like thing (RVPP): it pops up in place, all together,
    when the drop reaches it, as the visitors and the people do.
v2: 物干しが立って、洗濯物がぽん - the feet, posts and poles are one made thing (RVOB) that stands up in place over its own turn (it grows
    upward from its foot, nothing drops); the washing is a thing of its own (RVPP) that pops up on the poles right after, when the drop would land.
The yard's keep-out test (its returned closure) and everything the yard draws stay as they are; every insertion keeps the file's line count.
usage: fix_laundry.py --check [--src IN] | --variant 1|2 [--src IN] -o OUT   (never writes into /home/user/name-town/)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)

RACK0 = "T=.02;[-1,1].forEach(k=>{Bx(.045"
RACK1 = "rod([S-.165,.2,T+b*.03],[S+.165,.2,T+b*.03],.003,'#9fb3c4',6));"
WASH0 = "if(!winter){const L=['#ffffff','#f6e7a8'"
WASH1 = "col,false)}})}return (x,z)=>{const dx=x-x0,dz=z-z0;return Math.abs(fb*dx-fa*dz-S)<.21"
CLOSE = "return (x,z)=>{const dx=x-x0,dz=z-z0;return Math.abs(fb*dx-fa*dz-S)<.21"

V1 = [
    (RACK0, "T=.02;/* [laundry] the rack and its washing are one thing that pops up in place in the reveal */rvAs(RVPP,()=>{[-1,1].forEach(k=>{Bx(.045"),
    (WASH1, "col,false)}})}});" + CLOSE),
]

V2 = [
    # the stand-up ids: made things (RVOB) that stand up in place over their own turn instead of coming down
    ("let RVN=0;const RVPL=256,",
     "let RVN=0;/* [laundry] RVUP: the ids of made things that stand up in place over their turn (a yard's 物干し) */const RVUP=new Set(),RVPL=256,"),
    ("R3.buildGen=function*(T){WT.yc=0;RVT=0;RVN=0;", "R3.buildGen=function*(T){WT.yc=0;RVT=0;RVN=0;RVUP.clear();"),
    (RACK0, "T=.02;/* [laundry] in the reveal the rack stands up in place and its washing pops up on it right after */rvAs(RVOB,()=>{RVUP.add(RVT);[-1,1].forEach(k=>{Bx(.045"),
    (RACK1, "rod([S-.165,.2,T+b*.03],[S+.165,.2,T+b*.03],.003,'#9fb3c4',6))});"),
    (WASH0, "if(!winter)rvAs(RVPP,()=>{const L=['#ffffff','#f6e7a8'"),
    (WASH1, "col,false)}})});" + CLOSE),
    # reveal side
    ("lb:c.its.every(it=>it.c?.tg===RVLB)})}", "lb:c.its.every(it=>it.c?.tg===RVLB),up:c.its.every(it=>RVUP.has(it.c?.tg))})}"),
    ("const pose=(M,u,t,o)=>{const P=u.P;",
     "const pose=(M,u,t,o)=>{const P=u.P;/* [laundry] standing up in place about its own foot over its turn */if(u.up){const p=cl((t-u.k*S)/D);if(p<=0)return false;if(p>=1)return 2;const e=Math.max(.002,oc(p));"
     "o.makeTranslation(P.x,P.y,P.z).multiply(M.a.makeScale(1,e,1)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));return true}"),
]


def apply(t, v):
    for a, b in (V1 if v == 1 else V2):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, choices=[1, 2])
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in (1, 2):
            u = apply(t, v)
            assert u.count('\n') == t.count('\n') and u.count(CLOSE) == 1
        print('check ok', [1, 2])
        return
    if not a.variant or not a.o:
        sys.exit('give --variant 1|2 and -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()

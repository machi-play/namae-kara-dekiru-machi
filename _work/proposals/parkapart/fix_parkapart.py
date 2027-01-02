#!/usr/bin/env python3
"""[parkapart] a 児童公園 (the small fenced playground lot) never stands on the same open lawn as the 公園 landmark.

  python3 fix_parkapart.py --variant N [-o OUT] [--src index.html]   write the patched app to OUT (required; never the main app)
  python3 fix_parkapart.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  the open lawn round the 公園 (lawn on its level joined edge to edge to it; a tree does not part it, a street, a building,
               a level step, a field, a pond or paving does) takes no 児童公園: it goes on another lawn, or is left out

Every replacement is exact-once. The rule only says no to a lot inside the lot-use pick (its own random stream rng(seed^0xde45)) and in
[lotlevel]'s move (no random draw), so nothing else in the town moves; a town with no 公園 landmark lays out exactly as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# the lot-use block (step 7): its opening, where the lawn round the 公園 is worked out once
A_DEF = "the other lots stay open. In 7 a lot off the street faces the nearest street (its path) */{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],bare="
B_DEF = ("the other lots stay open. In 7 a lot off the street faces the nearest street (its path) */"
         "/* [parkapart] the open lawn round the 公園 landmark: lawn on its level joined edge to edge to it (a tree on it does not part it; a street, a building, a level step, a field, a pond or paving does). "
         "No 児童公園 goes on it, so the small park never stands on the big park's lawn; it goes on another lawn or is left out */"
         "const pkLawn=()=>{const L=new Set(),S=[],D=[[1,0],[-1,0],[0,1],[0,-1]],lawn=c=>!!c&&c.t==='grass'&&(!c.o||c.o.k==='t')&&!c.flw&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.rail&&!c.railCut&&!c.lkp&&!c.fallc&&!c.fore&&!c.fst&&!c.tana&&!c.sandFore,"
         "add=(c,a,b)=>{const n=C[c.i+a]?.[c.j+b];if(lawn(n)&&n.e===c.e&&!L.has(n)){L.add(n);S.push(n)}};"
         "all.forEach(c=>{if(c.o?.k==='lm'&&c.o.ref.lm==='park')D.forEach(d=>add(c,...d))});for(let i=0;i<S.length;i++)D.forEach(d=>add(S[i],...d));return L};"
         "{const PL=pkLawn(),D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],bare=")

# step 7's patch check: a 児童公園 (big===true; a 運動場 passes 1) is refused on that lawn
A_OK = "if(k>=m||a.n>=2||big&&a.big||"
B_OK = "if(k>=m||big===true&&PL.has(Q[0])||a.n>=2||big&&a.big||"

# [lotlevel]'s move: a 児童公園 is never moved on to that lawn either
A_MV = "spot=(k,c)=>{if(k!=='gnd')return bare(c)&&!c.use&&!c.uw&&!hu(c)&&(k==='park'?c.e<=2&&!hb(c,'b'):!hb(c,'lm'))"
B_MV = "spot=(k,c)=>{if(k!=='gnd')return bare(c)&&!c.use&&!c.uw&&!hu(c)&&(k==='park'?c.e<=2&&!hb(c,'b')&&!PL.has(c):!hb(c,'lm'))"
A_LL = "it holds the use's plots) */{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],bare=c=>!!c&&"
B_LL = "it holds the use's plots) */{const PL=pkLawn(),D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],bare=c=>!!c&&"

ANCHORS = (('def', A_DEF, B_DEF), ('ok', A_OK, B_OK), ('lotlevel', A_LL, B_LL), ('move', A_MV, B_MV))
VARIANTS = (0, 1)


def edits(v):
    return [] if v == 0 else [(a, b) for _, a, b in ANCHORS]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc, _ in ANCHORS:
            n = src.count(anc)
            print('%-9s %d' % (name, n))
            bad |= n != 1
        if bad:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    if not a.out:
        ap.error('-o OUT is required')
    if os.path.realpath(a.out) == os.path.realpath(MAIN) or os.path.realpath(a.out).startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write the main app: ' + a.out)
    out = apply(src, edits(a.variant))
    if out.count('\n') != src.count('\n'):
        raise SystemExit('line count changed')
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', a.out, len(out))


if __name__ == '__main__':
    main()

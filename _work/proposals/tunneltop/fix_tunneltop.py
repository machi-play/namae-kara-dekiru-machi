#!/usr/bin/env python3
"""[tunneltop] 山あいの道路トンネルの上：「トンネルの所が滑らかになっていない」(review 244_tunnel_top_block.png).

What it was: in a 山あい town the mountain is one curved height field over the open mountain cells (MSET), but the hill cell a road tunnel is bored
into (TUN) is kept out of it: it stays a square block at its own level (level 3, .9) with a flat top, and the field round it is drawn "up to at least
its top" or cut down beside it. Over the portal this reads as a square flat-topped plateau sticking out of the smooth slope. In the app (main) the
mountain round the foot is still stepped, so it is one terrace among others; with the curved foot (fix_mtfoot.py variant 1, with or without
fix_paddy.py variant 1) the slope comes down past it on every side and the block stands out, its cut faces in stone.

The fix: a road tunnel's hill cell in a 山あい town (bored, plain lawn or trees on it, no flight) joins the field (TOPC). The bore is still carved
(tunCarve) as a holed soil block, but only up to just under the portal's headwall top (yB = road + Hw - .02); the field covers it everywhere (never
lower than the line it meets the headwall at). Along the portal's face the field comes down to the headwall: exactly to the top of the turf wedge behind the coping (road + Ytop
+ .004, the wedge never pokes through), so the earth meets the headwall; how it rises from there is the variant. The field's cut faces on that cell
go down only to the block's top (the block's own faces, with the arched hole, carry on below). No trees within .45 of the face (the portal stays
clear). The headwall heights come from one helper (tunH) used by the portal and by the field. Every cell keeps its level (e).
Railway portals are not touched.

  --variant 1  斜面が坑門の天端へ下りる（自然な斜面、坑門の後ろに短い肩）
  --variant 2  坑口のまわりを広くなだらかに（肩を 2 倍に広げ、坑門が斜面のゆるいくぼみに収まる）
  --variant 3  尾根の鼻を抜ける（坑門の上から山が 1:0.9 で立ち上がり、両脇へ下がる）
  --variant 0  the app unchanged

Applies to the app alone (main) and on top of fix_mtfoot.py --variant 1 (with or without fix_paddy.py --variant 1 after it): the one anchor that
differs (where the field's height is settled) is found in exactly one of its two forms.

  python3 fix_tunneltop.py --variant N --src FILE -o OUT    write the patched app (never into /home/user/name-town/)
  python3 fix_tunneltop.py --check --src FILE               only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count.
"""
import argparse, json, os, sys

VARIANTS = [0, 1, 2, 3]
# R: the shoulder (cells) over which the slope leaves the headwall's top; g, f, cap: a rounded spur over the portal, rising at first g per cell into the hill
# and levelling off toward the hill cell's level + cap, falling away (f per cell squared) beyond the portal's ends (g 0: none)
P = {1: {'R': .6, 'g': 0, 'f': 0, 'cap': 0},
     2: {'R': 1.2, 'g': 0, 'f': 0, 'cap': 0},
     3: {'R': .4, 'g': 1.1, 'f': 1.2, 'cap': .3}}

HW_HEAD = "      let Hw=Math.max(crown+.1,Math.min(crown+.12,dh-.075));"
A_TB = "    const tunBuild=(emit,dh,rail,grassC,bore)=>{"
A_DECL = "let mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"
A_PIN = "PIN=MTN.filter(c=>!MSET.has(c)),SEAS="
A_SIDE = "o0=mine?Math.min(t0,edgeH(n,-a,-b,k)):-.3,o1=mine?Math.min(t1,edgeH(n,-a,-b,k+1)):-.3;"
A_DRAW = "if(MSET.has(c)){box(1,-.3-BOT,1,x0,BOT,z0,'#6c4a36');mtnCell(c);continue}"
A_TREE = "const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,"
A_TREE2 = "          if(h<FZ.forest){if(q()<.6||W)conifer("
# the field's height is settled: the app's own field (main) or the curved foot's (fix_mtfoot)
A_FLD_MAIN = "y=Math.max(y,lo);G[k]=y;return y}}"
A_FLD_FOOT = "y=pn>=0&&sOnly(ci,cj)?pn:Math.max(y,F,pn);"

N_DECL = A_DECL + (
    "/* [tunneltop] a road tunnel's hill in a 山あい town joins the mountain's field (TOPC): the bore is carved up to just under the headwall's top (TTOP), "
    "the field covers it and comes down to the headwall along each portal's face (TF: the face line, its height P and the block's top yB); TV the variant */"
    "const TOPC=new Set(),TF=[],TTOP=new Map(),TV=%s,"
    "tTake=()=>{if(!TV)return;TUN.forEach((e,n)=>{if(n.e<3||n.t!=='grass'||n.wet||n.pond||n.fld||n.tana||n.bsn||n.grv||n.rail||n.fallc||(n.o&&n.o.k!=='t')||STAIRS.has(n)||notchOf(n)||LSTAIR.some(({c,a,b})=>c===n||C[c.i+a]?.[c.j+b]===n))return;"
    "const R=tunBore(n);if(!R||R.S.some(q=>q.rail))return;let yb=1e9;R.S.forEach(q=>{const {Hw,Ytop}=tunH(topY(n)-q.yR,.12+TRR);yb=Math.min(yb,q.yR+Hw-.02);"
    "TF.push({n,a:q.a,b:q.b,f:q.a?n.i+(q.a<0?1:0):n.j+(q.b<0?1:0),s0:q.a?n.j:n.i,P:q.yR+Ytop+.004})});TTOP.set(n,yb);TOPC.add(n);MSET.add(n)})},"
    "/* a point's depth o into the hill from a face, how far it is along the face beyond its ends (ds), and its distance d from the face */"
    "tGeo=(f,ci,cj)=>{const al=f.a!==0,o=((al?ci:cj)-f.f)*(al?f.a:f.b),s=al?cj:ci,ds=Math.max(0,f.s0-s,s-f.s0-1);return {o,ds,d:Math.hypot(Math.max(0,o),ds)}},"
    "/* the field's height at a lattice point near a portal: brought down to the headwall along the face in a shoulder of radius R (and raised in a spur over the portal), "
    "never under the headwall's line on the hill cell (so it covers the block and the turf wedge), never under what a kept cell beside it asks for (kf) */"
    "tFix=(ci,cj,y,kf)=>{let on=false;TF.forEach(f=>{const {o,ds,d}=tGeo(f,ci,cj),n=f.n;if((o<-1e-6&&ds<=0)||d>=2.5)return;on=true;"
    "if(y>f.P)y=f.P+(y-f.P)*THREE.MathUtils.smoothstep(d,0,TV.R);if(TV.g&&o>=0){const H=topY(n)+TV.cap-f.P;y=Math.max(y,f.P+H*(1-Math.exp(-TV.g*o/H))-TV.f*ds*ds)}"
    "if(ci>n.i-1e-6&&ci<n.i+1+1e-6&&cj>n.j-1e-6&&cj<n.j+1+1e-6)y=Math.max(y,f.P)});return on?Math.max(y,kf):y},"
    "/* no tree right over the portal's face */"
    "tNoTree=(x,z)=>TF.some(f=>{const {o,ds,d}=tGeo(f,x+N/2,z+N/2);return !(o<0&&ds<=0)&&d<.45});")
N_PIN = "PIN=(tTake(),MTN.filter(c=>!MSET.has(c))),SEAS="
N_SIDE = "o0=mine?Math.min(t0,edgeH(n,-a,-b,k)):TOPC.has(c)?TTOP.get(c):-.3,o1=mine?Math.min(t1,edgeH(n,-a,-b,k+1)):TOPC.has(c)?TTOP.get(c):-.3;"
N_DRAW = ("if(MSET.has(c)){box(1,-.3-BOT,1,x0,BOT,z0,'#6c4a36');/* [tunneltop] a tunnel's hill in the field: its bore carved up to just under the headwall's top, the field over it */"
          "if(TOPC.has(c))tunCarve(c,TTOP.get(c),mtnSide(c));mtnCell(c);continue}")
N_TREE = A_TREE + "tnt=TOPC.size&&tNoTree(x,z),"
N_TREE2 = "          if(tnt)continue;if(h<FZ.forest){if(q()<.6||W)conifer("
N_FLD_MAIN = ("y=Math.max(y,lo);/* [tunneltop] near a portal: the kept cells' own floor here, not the mountain's (.9) */"
              "if(TOPC.size){let kf=-1;ti.forEach(i=>tj.forEach(j=>{const c=C[i]?.[j];if(c&&!MS.has(c)&&!isW(c))kf=Math.max(kf,topY(c)+(c.e>=3?0:.3))}));y=tFix(ci,cj,y,kf)}G[k]=y;return y}}")
N_FLD_FOOT = A_FLD_FOOT + "/* [tunneltop] */if(TOPC.size)y=tFix(ci,cj,y,pn);"


def hw_pairs(s):
    """the headwall's heights (Hw, Ytop) move into tunH, defined before tunBuild, so the field can use them too"""
    lines = [l for l in s.split('\n') if l.startswith(HW_HEAD)]
    if len(lines) != 1:
        return None
    L = lines[0]
    body = L.strip()
    assert body.endswith(';') and 'const Ytop=' in body
    return [(A_TB, "    /* [tunneltop] the headwall's top (Hw) and the turf wedge's top behind it (Ytop), over the road, for a hill dh above it: used by the portal and by the mountain's field */"
                   "const tunH=(dh,crown)=>{" + body + "return {Hw,Ytop}};" + A_TB.strip()),
            (L, "      const {Hw,Ytop}=tunH(dh,crown);")]


def tvjs(v):
    return '{' + ','.join('%s:%s' % (k, json.dumps(x)) for k, x in P[v].items()) + '}'


def edits(s, tv):
    """(anchor, replacement) pairs for source s; tv: the JS expression for TV"""
    fld = [(A_FLD_MAIN, N_FLD_MAIN)] if s.count(A_FLD_MAIN) else [(A_FLD_FOOT, N_FLD_FOOT)]
    hp = hw_pairs(s) or [(HW_HEAD, None)]
    return hp + [(A_DECL, N_DECL % tv), (A_PIN, N_PIN), (A_SIDE, N_SIDE), (A_DRAW, N_DRAW), (A_TREE, N_TREE), (A_TREE2, N_TREE2)] + fld


def page_tv(vs):
    """every variant in one file, chosen at load by window.__DEV: vs[i] the variant for __DEV = i (0: none)"""
    return '[%s][window.__DEV|0]' % ','.join('null' if not v else tvjs(v) for v in vs)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    a = p.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n0 = s.count('\n')
    bad = 0
    E = edits(s, tvjs(1))
    if s.count(A_FLD_MAIN) + s.count(A_FLD_FOOT) != 1:
        print('field anchor: %dx main form, %dx curved-foot form (need exactly one in all)' % (s.count(A_FLD_MAIN), s.count(A_FLD_FOOT)))
        bad = 1
    for o, n in E:
        c = s.count(o)
        print(f'{c}x {o[:80]!r}')
        bad |= c != 1 or n is None
    if bad:
        sys.exit('anchor mismatch')
    print('base:', 'the app (main)' if s.count(A_FLD_MAIN) else 'with the curved foot (fix_mtfoot)')
    if a.check:
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    if os.path.abspath(a.o).startswith('/home/user/name-town/'):
        sys.exit('never write the main app')
    if a.variant:
        for o, n in edits(s, tvjs(a.variant)):
            s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

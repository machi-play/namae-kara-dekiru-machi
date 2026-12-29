#!/usr/bin/env python3
"""[fuji] 藤 (wisteria): a larger, finer wisteria for towns whose name holds 藤.

  python3 fix_fuji.py --variant N --src index.html -o OUT.html   write the patched app to OUT (never to the main app)
  python3 fix_fuji.py --check [--variant N] [--src index.html]   only verify that every anchor is found exactly once (one variant, or all and the page); writes nothing

  --variant 0  the app unchanged (現在): small 藤 saplings in the plots, the field of plain lilac five-petal stars
  --variant 1  藤棚: the field is a wooden wisteria trellis with racemes hanging through its lattice; the plots grow one wisteria standard each
  --variant 2  スタンダード仕立て: the field grows four wisteria standards a plot; the plots one each
  --variant 3  白藤・紅藤まじり: the trellis of 1, each plot's plant purple, white or pink (as are the standards in the plots)
  --variant 4  藤棚だけ: the trellis of 1 in a natural mix (each trellis plot one plant; of a town's field plots one in five is white 白藤, as many
               pink うす紅藤, the rest purple ノダフジ, scattered by a hash of their place; under four plots all purple), and no wisteria in the flower plots:
               a 藤 town's plots get the flower main plants beside any other 一面の花畑 (flKind -> mkFLS().one: the season's first other flower,
               菜の花 in spring, and 藤 towns are always spring; the sector flower if the town has no field cell), at the same spots with the same
               seeds; flower() thins them by the town's flower (T.flk||fk), so they stand one for one where main's wisteria stood (菜の花 at
               every spot would crowd). The flowerK wisteria and its colours (FLC.fuji) go, as nothing draws them any more.
  --variant 5  区画は緑だけ: 4, but the plots that would have been 菜の花 get low clipped green shrubs (hedgeM 'round', no flowers) at the same
               kept spots; a shrub that would lean onto a step of the plot is left out
  --variant 6  区画をなくす: 4, but a 藤 town's leftover grass cells stay plain lawn (no flower plots at all)
  --variant 7  町じゅうの花を控えめに: 5, and in 藤 towns the spring trees are 葉桜 (the town trees' two blossom pinks become the two spring
               greens, the landmark and park trees' pink crowns become green); planters and pergolas stay as in main
  --variant 8  遠くからも紫: 6 (no plots), and the trellis reads purple from afar: a canopy of low mounds (lilac beads in the plant's colours
               and leaf-green beads, 8 x 8 a plot) lies over the lattice, the racemes in the holes by an open side hang longer (.17/.2 for .13/.16),
               and the purples are a little deeper (the white and pink, and the one-in-five mix, as in 4)

Every replacement is exact-once. Nothing new draws from the town's random stream, so every town lays out as before (in 4 only the plot plants change kind).
Order with fix_momo.py (its variant 3 makes the same two changes for 桃: flKind, and the thinning by T.flk||fk): every variant applies cleanly
after it (the flKind anchor is the part both leave alone; the thinning edit is skipped when fix_momo has already made it). fix_momo also applies
after 5 or 7, but not after 4, 6 or 8, which change its anchors, so the order to use is fix_momo first, then this script.
"""
import argparse, hashlib, os, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import fuji_body as J

MAIN = os.path.realpath('/home/user/name-town/index.html')

# the old wisteria template in flowerK
A_STD = "      if(k==='fuji'){/* wisteria standard: a twisted trunk, a canopy of pinnate leaves, long racemes of pea flowers paling from top to a deep violet tip */\n        const h=.24*s;home();let tx=0,tz=0;for(let i=0;i<4;i++){const nx=tx+(q()-.5)*.02,nz=tz+(q()-.5)*.02;rodL(tx,i*h/4,tz,nx,(i+1)*h/4,nz,.011-i*.0015,'#6b5446');tx=nx;tz=nz}\n        for(let i=0;i<5;i++){const a=rot+i*1.26;rodL(tx,h,tz,tx+Math.cos(a)*.07*s,h+.02*s,tz+Math.sin(a)*.07*s,.005,'#6b5446')}\n        for(let i=0;i<34;i++){const a=rot+i*2.39996,r=.085*s*Math.sqrt((i+.5)/34);leaf(.03*s,.012*s,-a+q(),.15+q()*.3,tx+Math.cos(a)*r,h+.025*s+q()*.015,tz+Math.sin(a)*r,{s:'point',c0:'#3f7f35',c1:'#7fb85a',cv:'#a0d080',nu:3,nv:2})}\n        const c=pc();for(let i=0;i<16;i++){const a=rot+i*2.39996+.4,r=.08*s*Math.sqrt((i+.5)/16),rx=tx+Math.cos(a)*r,rz=tz+Math.sin(a)*r,Lr=(.07+q()*.05)*s;\n          for(let f=0;f<9;f++){const t=f/8,fy=h+.012*s-t*Lr,fr=(.0085-.005*t)*s,cc=mix(mix(c,'#ffffff',.45),shade(c,.25),t);home();dot(fr,rx+Math.sin(f*2.1)*fr*.5,fy,rz+Math.cos(f*2.1)*fr*.5,cc,{flatShading:true,roughness:.6})}}home();return}\n"
# the field builder (the new helpers go just before it) and the single plant
A_FIELD = "    function fieldRows(x0,ty,z0,fk,sd,cc){"
A_FLOWER = "    function flower(x,y,z,col,sd,fd){const fk=fd||flKind(x,z);"
A_SHRUB, A_PLOTB = J.A_SHRUB, J.A_PLOTB
# v4: which flower a plot plant is (also as fix_momo v3 leaves it: '&&T.flk!=='momo')' follows), the plot thinning by the town's flower, the old colours
A_FLK = "    function flKind(x,z){if(T.flk"
A_THIN = ")$/.test(fk)&&sd%7>2)return;"
THIN = ")$/.test(T.flk||fk)&&sd%7>2)return;"
A_COL = "fuji:['#a98be6','#c3a8f2'],"
# v6: 'fuji' leaves the plot thinning list (no 藤 plot plant is drawn any more); the rest of that line as fix_momo v3 leaves it too
A_THINF = "|kiku|fuji|ume|"

VARIANTS = [0, 1, 2, 3, 4, 5, 6, 7, 8]


def V7(G=""):
    """v7's 葉桜: a flag set per build, read by the town's trees and the landmarks' trees"""
    return [(J.A_SEAS0, J.SEAS0), (J.A_SEAS1, J.SEAS1.format(G=G)), (J.A_TREEM, J.TREEM), (J.A_TREE, J.TREE),
            (J.A_PCROWN, J.PCROWN), (J.A_CROWN, J.CROWN)]


def edits(variant, page=False, src=''):
    """(anchor, replacement) pairs. page=True: variants 0, 4, 6 and 8 in one file, chosen at build time by window.__FJV (0 = the app as it is; there the
    thinning by T.flk||fk changes nothing, as a 藤 town's plot plants are fk 'fuji' in 0-3). src: the source, to see whether fix_momo v3 is in it."""
    if page:  # the page shows 0, 4, 6 and 8 (5 and 7 were not chosen)
        g = "&&FJk().V"
        helpers = J.fjk('page') + J.RAC + J.SPRAY + J.trellis('page')
        return [(A_FIELD, helpers + A_FIELD + J.FIELD.format(G=g)), (A_FLK, J.FLK_PAGE), (A_THIN, THIN),
                (A_PLOTB, J.PLOTB.format(G="!(T.flk==='fuji'&&FJk().V>5)"))]
    if variant == 0:
        return []
    field = J.FIELD.format(G="")
    if variant >= 4:  # the trellis only: the old flowerK wisteria and its colours go; then what the plots grow
        base = [(A_STD, ''), (A_COL, ''), (A_FIELD, J.fjk(variant) + J.RAC + J.SPRAY + J.trellis('v8' if variant == 8 else 'v4') + (J.SHRUB if variant in (5, 7) else '') + A_FIELD + field)]
        if variant == 4:
            return base + [(A_FLK, J.FLK)] + ([] if THIN in src else [(A_THIN, THIN)])
        if variant in (6, 8):
            return base + [(A_PLOTB, J.PLOTB.format(G="T.flk!=='fuji'")), (A_THINF, '|kiku|ume|')]
        return base + [(A_SHRUB, A_SHRUB + J.SHRUB_CALL.format(G=""))] + (V7() if variant == 7 else [])
    helpers = J.fjk(variant) + J.RAC + (J.STDFIELD if variant == 2 else J.SPRAY + J.trellis('v4'))
    return [(A_STD, J.STANDARD),
            (A_FIELD, helpers + A_FIELD + field),
            (A_FLOWER, A_FLOWER + J.PLOT.format(G=""))]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (must be exactly once): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(src.encode('utf-8')).hexdigest())
    if a.check:
        if a.variant is not None:
            apply(src, edits(a.variant, src=src))
            print(f'check ok: variant {a.variant}, every anchor found exactly once')
            return
        for v in VARIANTS[1:]:
            apply(src, edits(v, src=src))
        apply(src, edits(None, page=True))
        print('check ok: every anchor found exactly once (variants 1-8 and the page build)')
        return
    if a.variant is None or not a.out:
        raise SystemExit('give --variant N and -o OUT (or --check)')
    if os.path.realpath(a.out) == MAIN or os.path.realpath(a.out).startswith(os.path.dirname(MAIN) + os.sep):
        raise SystemExit('refusing to write into the main app folder: ' + a.out)
    out = apply(src, edits(a.variant, src=src))
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, 'written to', a.out, 'md5', hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

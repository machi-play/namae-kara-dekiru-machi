#!/usr/bin/env python3
"""[flowerslope] the 一面 flower field (fld) lies flat, or across one level step at most; never on the mountain slope (main app: name-town/index.html).

  python3 fix_flowerslope.py --variant N --src IN.html -o OUT.html   write the patched app (OUT must not be the main app)
  python3 fix_flowerslope.py --check [--src IN.html]                 only verify that every anchor is found exactly once and every variant applies; writes nothing

  --variant 1  平らか段差1つまで: a field on more than two levels, on a 山あい town's mountain (level 3+), or on a 丘の上 town's raised levels is laid out again
               from the flower plot that gives the best field on allowed levels (full size first, then off the hill, larger, fewer levels, nearest); it may shrink
  --variant 2  1 + 大きさはそのまま: where no flower plot gives the full size (or only on the hill), the field's own shape moves whole to the nearest open flat lawn
               (else lawn across one step); it never shrinks where such a place exists

Applies on main and after fix_plots.py --variant 5 (the field code it edits is the same in both). Only the field's own random stream (seed^0xf1e1d) changes,
and only in towns whose field breaks the rule; every other town is unchanged.
"""
import argparse, hashlib, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
JS = open(os.path.join(D, 'src', 'fs_field.js'), encoding='utf-8').read()
VDOC = {1: '', 2: '; where none gives its full size, the field\'s own shape moves whole to the nearest open flat lawn (else lawn across one step) instead'}
A0 = "    const moved=[];if(best){const own=c=>!!c&&(!!c.flw||c.t==='field'||c.t==='grass'&&!c.clear&&c.o?.k==='t'),G=[best],seen=new Set(G),"
A1 = "      G.sort((u,v)=>u.i-v.i||u.j-v.j).forEach(c=>{if(!c.flw){/* a tree standing inside the field moves elsewhere;"
A_FC = "if(T.fx.has('flowers')){const q=rng(T.seed^0xf1e1d),fc=all.filter(c=>c.flw);let best=null,bs=-1;"
ANCHORS = [A0, A1, A_FC]
MK = re.compile(r'/\*@2\*/(.*?)/\*@end\*/', re.S)


def js(v, page=False):
    """the field code for variant v, or (page) main and both variants behind window.__FSV (0 main, 1, 2)"""
    if page:
        s = MK.sub(lambda m: 'if(FSV===2){%s}' % m.group(1), JS).replace('/*@pg*/!fine(G)||up(G))', 'FSV&&(!fine(G)||up(G)))')
        s = s.replace('{const hi=e=>', '{const FSV=window.__FSV|0,hi=e=>', 1)
        return s.replace('@@V@@', VDOC[2] + ' (test page: window.__FSV 0 main / 1 / 2)')
    s = MK.sub(lambda m: m.group(1) if v == 2 else '', JS).replace('/*@pg*/', '')
    return s.replace('@@V@@', VDOC[v])


def edits(v, page=False):
    return [(A0, A1, js(v, page))]


def apply(t, e):
    for a, b, n in e:
        assert t.count(a) == 1 and t.count(b) == 1, ('anchor', a[:60], t.count(a), b[:60], t.count(b))
        i, j = t.index(a), t.index(b)
        assert i < j, 'cut order'
        t = t[:i] + n + t[j:]
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', default=MAIN); ap.add_argument('-o'); ap.add_argument('--variant', type=int, choices=[1, 2]); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(x[:70], t.count(x)) for x in ANCHORS if t.count(x) != 1]
    for x, n in bad:
        print('ANCHOR x%d: %s' % (n, x))
    if bad:
        sys.exit(1)
    if '[flowerslope]' in t:
        sys.exit('already patched ([flowerslope] found)')
    if a.check:
        for v in (1, 2):
            apply(t, edits(v))
        apply(t, edits(0, True))
        print('check ok: %d anchors, each exactly once; variants 1, 2 and the page build apply cleanly' % len(ANCHORS))
        return
    if not a.variant or not a.o:
        ap.error('--variant N and -o OUT are required to write')
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app: ' + MAIN)
    open(a.o, 'w', encoding='utf-8').write(apply(t, edits(a.variant)))
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

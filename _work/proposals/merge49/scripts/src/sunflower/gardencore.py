"""Shared part of the flower scripts (fix_sunflower.py, fix_hydrangea.py, ...): named flowers that grow as single plants instead of a field.
apply_core(t) adds the garden machinery once (a second flower script finds it there and only adds its own kind).
add_kind(t, flk, gdk, js) registers one flower: gdk is its GDK entry ({area: plots of the field kept as its garden, lb: its label, sf: also when 季 gives it}),
js the body of its kind (an object literal: at, n, draw). Every anchor must occur exactly once; anchors stay in place, so the scripts combine in any order."""
import os, sys
MAIN = '/home/user/name-town/index.html'
D = os.path.dirname(os.path.abspath(__file__))
MARK = '/* [garden] named flowers'

def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:80]))
    return t.replace(a, b)

def apply_core(t):
    if MARK in t:
        return t
    t = rep(t, "/* [winterflowers] a winter field rests",
            MARK + " that grow as single plants, not as a field: GDK flk -> {area: plots of the field kept as its garden (0: the town is laid out with no field), lb: what the name brings, sf: also the 季 flower} */\n"
            "const GDK={/*[garden flk]*/};\n/* [winterflowers] a winter field rests")
    a = "  if(!flk&&all.some(h=>h.e[4].sflk))flk={春:'nano',夏:'sun',秋:'cosmos',冬:'tsubaki'}[season];\n"
    t = rep(t, a, "  const flk0=flk;\n" + a +
            "  /* [garden] a flower that grows as single plants: no field, unless its garden takes the field's plots */const gk=GDK[flk]&&(flk0||GDK[flk].sf)?flk:null;if(gk&&!GDK[gk].area)fx.delete('flowers');\n")
    t = rep(t, "fx,flk,wfield,", "fx,flk,gk,wfield,")
    a = "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),"
    t = rep(t, a, "/* [garden] once the town is laid out, a garden that takes the field's plots keeps the GDK area of them nearest the field's first plot; the rest is lawn */"
            "if(T.gk){const F=all.filter(c=>c.fld),b=F[0]?.fld;F.sort((u,v)=>Math.hypot(u.i-b.i,u.j-b.j)-Math.hypot(v.i-b.i,v.j-b.j)||u.i-v.i||u.j-v.j).forEach((c,k)=>{if(k<(GDK[T.gk].area||0))c.gdA=1;delete c.fld;delete c.flw})}" + a)
    a = "else if(c.t==='grass'&&!c.o&&!c.pond&&!c.fallc&&!c.rail&&!ZPATH"
    t = rep(t, a, "else if(gdnSpots().has(c))gdnDraw(c,x0,ty,z0);\n      " + a)
    t = rep(t, "    function fieldRows(", open(D + '/js/core_render.js', encoding='utf-8').read() + "    function fieldRows(")
    t = rep(t, "T.flk&&/花畑/.test(h.e[3])?FLN[T.flk]", "T.gk&&/花畑/.test(h.e[3])?GDK[T.gk].lb:T.flk&&/花畑/.test(h.e[3])?FLN[T.flk]")
    return t

def add_kind(t, flk, gdk, js):
    t = apply_core(t)
    t = rep(t, "/*[garden flk]*/", "%s:%s,/*[garden flk]*/" % (flk, gdk))
    t = rep(t, "/*[garden kinds]*/", "%s:%s,/*[garden kinds]*/" % (flk, js))
    return t

def kind(t, flk, jsfile, V, sf=False):
    """one flower's variant V = {at, n, area, lb, draw, js2}: its kind from js/<jsfile> (@AT@, @N@, @DRAW@ filled in; js2: a file of more parts) and its GDK entry"""
    js = open(D + '/js/' + jsfile, encoding='utf-8').read()
    if V.get('js2'):
        # more parts of the kind for this variant only, from js/<js2>, set in before its draw
        js = rep(js, '      draw(', open(D + '/js/' + V['js2'], encoding='utf-8').read() + '      draw(')
    js = js.replace('@AT@', V['at']).replace('@N@', str(V.get('n', 1))).replace('@DRAW@', V['draw'])
    return add_kind(t, flk, "{area:%d,lb:'%s'%s}" % (V.get('area', 0), V['lb'], ',sf:1' if sf else ''), js)

def main(doc, apply, variants, extra=None):
    """the command line every flower script shares: --check | --variant N [--src IN] -o OUT (never the main file)"""
    import argparse
    p = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, default=1, choices=variants)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    for f, h in (extra or {}).items():
        p.add_argument('--' + f, action='store_true', help=h)
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    fl = {f: getattr(a, f) for f in (extra or {})}
    if a.check:
        for v in variants:
            apply(t, v, **fl)
        print('check ok', variants)
        return
    if not a.o or os.path.commonpath([os.path.realpath(a.o), os.path.dirname(MAIN)]) == os.path.dirname(MAIN):
        sys.exit('refusing: give -o OUT, never a file in the main app folder')
    open(a.o, 'w', encoding='utf-8').write(apply(t, a.variant, **fl))
    print('wrote', a.o)

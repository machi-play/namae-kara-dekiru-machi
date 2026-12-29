#!/usr/bin/env python3
"""[wintercamellia] fewer camellias outside the flower field in winter (main app: name-town/index.html).

  python3 fix_wintercamellia.py --variant N --src IN.html -o OUT.html   write the patched app (OUT must not be the main app)
  python3 fix_wintercamellia.py --check [--src IN.html]                 only verify that every anchor is found exactly once and that variants 1-3 apply; writes nothing

  --variant 1  常緑の低木中心: clipped azaleas in winter leaf and nandina with red berries; a camellia bush in about one bed in four
  --variant 2  正月の植え込み: ornamental cabbages (white / rose) in front, nandina and senryo behind; a camellia bush in about one bed in four
  --variant 3  休眠中の花壇: bark mulch and roses pruned for the winter; a camellia bush in about one bed in five

What changes: in a winter town, the flower beds outside the 一面 field that would all grow camellias (names with 椿 or 季, a season character over
another flower, or the clumps beside a field whose other flower is the camellia) are planted as the chosen variant; a camellia bush stays in some
beds (one in three when the name itself has 椿). The field itself is untouched (fix_winterflowers.py handles it; this applies before or after it,
any variant). Every bed draws from its own random stream, so every town lays out exactly as before; other seasons and other flowers are unchanged.
"""
import argparse, hashlib, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
PLOT = open(os.path.join(D, 'src', 'wc_plot.js'), encoding='utf-8').read()
KINDS = open(os.path.join(D, 'src', 'wc_kinds.js'), encoding='utf-8').read()
WK = {1: 4, 2: 4, 3: 5}
VLINE = {1: '1 常緑の低木中心 (January residential streets): clipped azaleas (ツツジ・サツキ) in winter leaf, nandina with red berries',
         2: '2 正月の植え込み (New Year beds at entrances and ward offices): ornamental cabbages (葉牡丹), nandina, senryo (千両)',
         3: '3 休眠中の花壇 (park rose beds in winter): bark mulch, roses cut back for the winter'}
CARDS = [[0, '現在', '冬の花壇の株がツバキばかり（雪＋夏の花・季・ツバキの名前の町は全部の花壇、ほかの町も花畑の横の株の半分ほど）。花畑は水仙郷（winterflowers 案1）を適用ずみ', ''],
         [1, '常緑の低木中心', '花壇はツツジ・サツキの刈り込み（冬の葉）と、赤い実の南天。ツバキは4つに1つの花壇に一株だけ', '1月の住宅街の前庭・植え込み'],
         [2, '正月の植え込み', '手前に葉牡丹（白と赤紫）を2列、後ろに南天と千両。ツバキは4つに1つの花壇に一株だけ', '正月の玄関先・区役所前の花壇'],
         [3, '休眠中の花壇', 'バークチップでマルチングした花壇に、冬に切り詰めたバラの株。ツバキは5つに1つの花壇に一株だけ', '冬の公園のバラ花壇（強剪定とマルチング）']]

A_PLOT = "      else if(c.flw&&!T.wfield){/* beside a thick field the other flowers grow in a few clumps"
A_FUNC = "    function flower(x,y,z,col,sd,fd){const fk=fd||flKind(x,z);"
A_TPL = ("        /* reuse: each kind is modelled once per variant (4 variants) and every plant is an instance of one, turned and scaled */\n"
         "        const v=sd%4,key=fk+'|'+v;let e=FLI.get(key);\n"
         "        if(!e){const parts=new Map();CAP=(g,c,o)=>{const kk=c+JSON.stringify(o)+STEMF;if(!parts.has(kk))parts.set(kk,{m:mat(c,o),g:[],stem:STEMF});parts.get(kk).g.push(clean(g))};\n"
         "          try{flowerK(fk,0,0,0,v*977+13)}finally{CAP=null}\n"
         "          e={parts:[...parts.values()].map(p=>({m:p.m,g:BGU.mergeGeometries(p.g,false),bare:p.stem})),list:[],lod:1};FLI.set(key,e)}\n"
         "        const r=rng(sd*7+3);")
A_KIND = "      if(k==='rose'){/* rose bush:"
ANCHORS = [A_PLOT, A_FUNC, A_TPL, A_KIND]


def js(v, page):
    """the new bed code and plant kinds: every variant behind window.__WCV for the test page, or only variant v"""
    p, k = PLOT, KINDS
    if page:
        p = p.replace('/*@on*/', '&&(window.__WCV|0)>0').replace('/*@wk*/', 'const WK=[0,%d,%d,%d][window.__WCV|0];' % (WK[1], WK[2], WK[3])).replace('/*@wcv*/', 'const WCV=window.__WCV|0;')
        for n in (1, 2, 3):
            p = p.replace('/*@%d*/' % n, 'if(WCV===%d)' % n).replace('/*@%dend*/' % n, '')
        p = p.replace('@@V@@', '\n       '.join(VLINE[n] for n in (1, 2, 3)))
        k = re.sub(r'/\*@K\d+\*/', '', k).replace('/*@Kend*/', '')
        return p, k
    p = p.replace('/*@on*/', '').replace('/*@wk*/', 'const WK=%d;' % WK[v]).replace('/*@wcv*/', '')
    for n in (1, 2, 3):
        if n == v:
            p = p.replace('/*@%d*/' % n, '').replace('/*@%dend*/' % n, '')
        else:
            p = re.sub(r'\n[^\n]*/\*@%d\*/.*?/\*@%dend\*/' % (n, n), '', p, flags=re.S)
    p = p.replace('@@V@@', VLINE[v])
    # only the plant kinds the chosen variant uses
    k = re.sub(r'\n?[^\n]*/\*@K(\d+)\*/.*?/\*@Kend\*/', lambda m: m.group(0) if str(v) in m.group(1) else '', k, flags=re.S)
    k = re.sub(r'/\*@K\d+\*/', '', k).replace('/*@Kend*/', '')
    return p, k


def edits(v, page=False):
    p, k = js(v, page)
    return [
        (A_PLOT, "      else if(c.flw&&!T.wfield&&wcOn(c))wcPlot(c,x0,ty,z0);" + A_PLOT[6:]),
        (A_FUNC, p + A_FUNC),
        (A_TPL, "        const e=flTpl(fk,sd%4),r=rng(sd*7+3);"),
        (A_KIND, k + A_KIND),
    ]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', default=MAIN); ap.add_argument('-o'); ap.add_argument('--variant', type=int, choices=[1, 2, 3]); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(x[:70], t.count(x)) for x in ANCHORS if t.count(x) != 1]
    for x, n in bad:
        print('ANCHOR x%d: %s' % (n, x))
    if bad:
        sys.exit(1)
    if 'wcPlot(' in t:
        sys.exit('already patched (wcPlot found)')
    if a.check:
        for v in (1, 2, 3):
            u = t
            for x, y in edits(v):
                assert u.count(x) == 1, x[:70]
                u = u.replace(x, y)
        print('check ok: %d anchors, each exactly once; variants 1-3 apply cleanly' % len(ANCHORS))
        return
    if not a.variant or not a.o:
        ap.error('--variant N and -o OUT are required to write')
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app: ' + MAIN)
    for x, y in edits(a.variant):
        assert t.count(x) == 1, x[:70]
        t = t.replace(x, y)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[winterflowers] the town's one 一面 flower field in winter (main app: name-town/index.html).

  python3 fix_winterflowers.py --variant N --src index.html -o OUT.html   write the patched app (OUT must not be the main app)
  python3 fix_winterflowers.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 1  水仙郷: the field shows Japanese daffodils in bloom on the snow (越前海岸・爪木崎の水仙郷)
  --variant 2  雪の下で休む花畑: snow-covered planted rows, dry stems and seed heads along them, straw mulch in the furrows (ファーム富田の冬の畝)
  --variant 3  早咲きの菜の花: early rapeseed coming up through thin snow (吾妻山公園・房総の早咲き菜の花)

What changes: in a winter town, the 一面 field whose flower is not one the name itself gives (a name with 椿 or 梅 keeps its own field) is drawn
as the chosen variant, and its label in the town card follows (スイセンの花畑 / 雪の下の花畑 / 菜の花畑). Nothing draws from the town's random
streams, so every town lays out exactly as before; other seasons and all other flowers are untouched.
"""
import argparse, hashlib, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
NEW = open(os.path.join(D, 'src', 'wf_new.js'), encoding='utf-8').read()
NAMES = {1: 'スイセンの花畑', 2: '雪の下の花畑', 3: '菜の花畑'}
CARDS = [[0, '現在', '冬でもツバキ・ウメ・白い花の星形の花が、雪の上に夏と同じように咲きそろう（夏の花の名前でも、雪の字があればツバキ）', ''],
         [1, '水仙郷', '冬に咲く日本水仙の畑に。青みのある細い葉の株から、白い花びらに黄色い副花冠の花がうつむきかげんに咲く', '越前海岸・爪木崎の水仙郷'],
         [2, '雪の下で休む花畑', '花は休み。畝が雪をかぶった白い列になり、去年の枯れ茎と種のついた穂先が並んで出て、溝に敷き藁がのぞく', 'ファーム富田（富良野）の冬の畝と敷き藁'],
         [3, '早咲きの菜の花', 'うすく積もった雪から、立ち気味の葉の株と黄色いつぼみの房が顔を出す', '吾妻山公園（二宮町）・房総の早咲き菜の花']]

A_CALL = "if(c.fld){if(nemoB())yield*nemoHill(c);else fieldRows(x0,ty,z0,fieldKind(),c.i*31+c.j*17,c)}"
A_FUNC = "    function fieldRows(x0,ty,z0,fk,sd,cc){"
A_FLOF = "const flowerOf=n=>{"
A_LAB = "  const lab0=h=>T.flk==='lotus'&&/花畑/.test(h.e[3])?'ハスの咲く池':"
ANCHORS = [A_CALL, A_FUNC, A_FLOF, A_LAB]


def js(v, page):
    """the new field code: every variant behind window.__WFV for the test page, or only variant v"""
    s = NEW
    if page:
        s = s.replace('/*@on*/', '&&(window.__WFV|0)>0').replace('/*@wfv*/', 'WFV=window.__WFV|0,')
        for n in (1, 2, 3):
            s = s.replace('/*@%d*/' % n, 'if(WFV===%d)' % n).replace('/*@%dend*/' % n, '')
        return s
    s = s.replace('/*@on*/', '').replace('/*@wfv*/', '')
    for n in (1, 2, 3):
        if n == v:
            s = s.replace('/*@%d*/' % n, '').replace('/*@%dend*/' % n, '')
        else:
            s = re.sub(r'\n[^\n]*/\*@%d\*/.*?/\*@%dend\*/' % (n, n), '', s, flags=re.S)
    # the header keeps only the chosen variant's lines
    s = re.sub(r'\n       ([123]) [^\n]*(\n         [^\n]*)?', lambda m: m.group(0) if int(m.group(1)) == v else '', s)
    return s


def edits(v, page=False):
    lab = ("['','" + "','".join(NAMES[n] for n in (1, 2, 3)) + "'][window.__WFV|0]") if page else "'" + NAMES[v] + "'"
    return [
        (A_CALL, "if(c.fld){if(nemoB())yield*nemoHill(c);else if(wfOn())winterField(x0,ty,z0,c.i*31+c.j*17,c);else fieldRows(x0,ty,z0,fieldKind(),c.i*31+c.j*17,c)}"),
        (A_FUNC, js(v, page) + A_FUNC),
        (A_FLOF, "/* [winterflowers] a winter field rests from its own flower unless the name itself gives a flower that blooms now (椿, 梅) */\n"
                 "const wfRest=T=>T.season==='冬'&&!(T.flk&&[T.A.n,T.B&&T.B.n].some(n=>n&&flowerOf(n)===T.flk));\n" + A_FLOF),
        (A_LAB, "  const wfL=wfRest(T)&&T.lay?.all.some(c=>c.fld)?" + lab + ":'',lab0=h=>wfL&&/花畑/.test(h.e[3])?wfL:T.flk==='lotus'&&/花畑/.test(h.e[3])?'ハスの咲く池':"),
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

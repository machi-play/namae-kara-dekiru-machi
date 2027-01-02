#!/usr/bin/env python3
"""[plots] flower plots read as planted, nothing loose on the lawn (main app: name-town/index.html).

  python3 fix_plots.py --variant N --src IN.html -o OUT.html   write the patched app (OUT must not be the main app)
  python3 fix_plots.py --check [--src IN.html]                 only verify that every anchor is found exactly once and that every variant applies; writes nothing

  --variant 1  花壇らしく囲う: every planted plot's plants in one square bed (.62) with low edging (brick / granite / timber by the town's palette) and soil
  --variant 2  数を減らしてまとめる: one planted plot in three keeps a small round bed, 4 plants (5 in a clump plot) close together; the others stay lawn
  --variant 3  家の前・道ぞいだけ: a planted plot on a street (else beside a house) keeps a soil strip along that side; plots inside the blocks stay lawn
  --variant 4  1 + 3: the strip of 3 with the edging and soil of 1
  --variant 5  区画は芝だけ: no flowers outside the 3×3 field. Every flower plot is lawn like any open lot (two grass tufts, none in winter); the clumps beside
               a field go too. The plot planting code (flower, flowerK and its petal shapes, inPlot, nemoPlot, the clumps, flKind and the unused carpet, the template
               capture CAP/STEMF) is removed with it. Includes the stairs guard.
  --variant 6  5 + a second 3×3 field of the same flower in a town named after a flower, where a site fits (main's own field rules; hash-picked site)
  --variant stairs  the guard alone on main: no plant of any kind (tuft, tree, plot flower, field blossom, nemophila) is drawn where its foot touches a flight
               of steps, its cheeks or its landing; only drawing is skipped, every random draw is still made

Variants 5, 6 and stairs are meant for main as it is (31d1...): apply them first, before fix_momo.py / fix_fuji.py (field edits only), and without fix_wintercamellia.py.

What changes: only the flower plots outside the 一面 field that grow plants (every plot in a town named after a flower, the few clumps beside a field
otherwise). Their plants keep their own random draws and are gathered into the bed (inPlot), so the layout and every other random stream are unchanged;
a plot with no bed is plain lawn (no plants, no grass tufts, as the clump-less plots already are). No plant is added anywhere.
Variants 1-4 work on main and after fix_wintercamellia.py (its winter beds go through inPlot too), fix_winterflowers.py, fix_momo.py and fix_fuji.py.
"""
import argparse, hashlib, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
BEDS = open(os.path.join(D, 'src', 'pl_beds.js'), encoding='utf-8').read()
STP = open(os.path.join(D, 'src', 'pl_stairs.js'), encoding='utf-8').read()
FLD2 = open(os.path.join(D, 'src', 'pl_field2.js'), encoding='utf-8').read()
VLINE = {1: '1 花壇らしく囲う (公園・前庭の花壇): one square bed per plot, low edging by the town\'s style and soil under the plants',
         2: '2 数を減らしてまとめる (住宅地の前庭): one plot in three keeps a small round bed with a few plants close together; the rest is lawn',
         3: '3 家の前・道ぞいだけ (住宅街の道ぞいの植え込み): a soil strip along the plot\'s street side (else its house side); plots inside a block are lawn',
         4: '4 = 1 + 3: the street-side strip, edged and with soil'}
NEW = ['5', '6', 'stairs']
CARDS = [[0, '現在', '花壇の株が区画いっぱいにばらばら（名前に花がある町は全部の区画、ほかは花畑の横の4〜5区画）', ''],
         [1, '花壇らしく囲う', '区画ごとに1つの四角い花壇。低い縁（町の色でれんが・御影石・枕木）と土の上に、同じ株をまとめる', '公園の花壇・前庭の花壇'],
         [2, '数を減らしてまとめる', '花壇は3区画に1つだけ、小さな丸い花壇に4株ほど寄せ植え。残りの区画は芝生のまま', '住宅地の前庭'],
         [3, '家の前・道ぞいだけ', '道に面した区画（なければ家の横）だけ、道ぞいに細長い植え込み。街区の内側の区画は芝生', '日本の住宅街の道ぞいの植え込み'],
         [4, '1 + 3', '道ぞいの細長い植え込みを、低い縁と土の花壇にする', '道ぞいの縁取り花壇']]
PCARDS = [[0, '現在', '花畑（3×3）の外にも、区画ごとに花の株がばらばら。階段の上にのる株もある', ''],
          [5, '区画は芝だけ', '花は3×3の花畑だけ。ほかの区画はふつうの空き地と同じ芝生（芝の株2つ、冬はなし）。階段の上には何も植えない', '公園の芝生広場'],
          [6, '5 + 花畑をもう1つ', '5に加えて、花の名の町では同じ花の3×3の花畑を、離れた平らな場所にもう1つ（場所がなければなし）', '国営ひたち海浜公園の花畑'],
          [7, '階段に植えない（単独）', '今のまま、階段・踊り場・そで壁にかかる株・芝・木だけを描かない', '公園の階段']]

# --- variants 5, 6 and the stairs guard ---
A_TREES = "    /* ---- trees (low-poly) ---- */\n"
G = [  # (anchor, replacement): every plant site asks onSteps before it draws; the random draws stay as they were
    ("for(let k=0;k<2;k++)cone(.03,.09,4,x0-.35+q()*.7,ty,z0-.35+q()*.7,shade(cc,.18));",
     "for(let k=0;k<2;k++){const tx=x0-.35+q()*.7,tz=z0-.35+q()*.7;if(!onSteps(tx,tz,.03))cone(.03,.09,4,tx,ty,tz,shade(cc,.18))}"),
    ("for(let k=0;k<5;k++)cone(.025,.06,4,x0-.4+q2()*.8,ty,z0-.4+q2()*.8,'#7a9a3a')",
     "for(let k=0;k<5;k++){const tx=x0-.4+q2()*.8,tz=z0-.4+q2()*.8;if(!onSteps(tx,tz,.025))cone(.025,.06,4,tx,ty,tz,'#7a9a3a')}"),
    ("if(!underCrown(CLs.map(([cx,cz])=>[cx,cz,.215]),x,z))cone(", "if(!underCrown(CLs.map(([cx,cz])=>[cx,cz,.215]),x,z)&&!onSteps(x,z,.02))cone("),
    ("if(!underCrown(UC,tx,tz))cone(.025,.06,4,tx,ty,tz,'#6aa04a')", "if(!underCrown(UC,tx,tz)&&!onSteps(tx,tz,.025))cone(.025,.06,4,tx,ty,tz,'#6aa04a')"),
    ("x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}\n", "x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}if(onSteps(x,z,.06))return;\n"),
    ("grid(.135,(x,z)=>put1(E[Math.floor(q()*3)],x,ty,z,q()*6.283,.85+q()*.35))",
     "grid(.135,(x,z)=>{const e=E[Math.floor(q()*3)],ry=q()*6.283,s=.85+q()*.35;if(!onSteps(x,z,.04))put1(e,x,ty,z,ry,s)})"),
    ("hs=NBk().h2(Math.round(x*1e4),Math.round(z*1e4));\n          e.list.push(", "hs=NBk().h2(Math.round(x*1e4),Math.round(z*1e4));\n          if(onSteps(x,z,.03))continue;e.list.push("),
    ("Math.sin(az)*tl));\n        const head=new THREE.Vector3(x,ty+h,z);e.list.push(", "Math.sin(az)*tl));if(onSteps(x,z,.03))continue;\n        const head=new THREE.Vector3(x,ty+h,z);e.list.push("),
    ("o.updateMatrix();e.list.push(o.matrix.clone());\n        e.cl.push(w<.035?new THREE.Color('#ffffff'):NB.col(px,pz).lerp(new THREE.Color(w<.3?'#ffffff':'#000000'),q()*.1))}}}",
     "o.updateMatrix();const bc=w<.035?new THREE.Color('#ffffff'):NB.col(px,pz).lerp(new THREE.Color(w<.3?'#ffffff':'#000000'),q()*.1);\n        if(!onSteps(px,pz,.02)){e.list.push(o.matrix.clone());e.cl.push(bc)}}}}"),
]
# 5, 6: a plot's lawn shows main's lawn-tuft draw, where in a few lots (2,10 and the like) the two tufts nearly coincide and their faces share planes: the second is left out
TUFT2 = "for(let k=0,px=1e9,pz=0;k<2;k++){const tx=x0-.35+q()*.7,tz=z0-.35+q()*.7;/* two tufts never stand in one another */if(Math.hypot(tx-px,tz-pz)>=.06&&!onSteps(tx,tz,.03))cone(.03,.09,4,tx,ty,tz,shade(cc,.18));px=tx;pz=tz}"
G_FLOWER = [(f, 'if(!onSteps(x0+fx,z0+fz,.1))' + f) for f in ("flower(x0+fx,ty,z0+fz,c.flw[0][2],c.i*31+c.j*17+k*3)", "flower(x0+fx,ty,z0+fz,fc,c.i*31+c.j*17+k)")]  # at the calls: fix_momo.py and fix_wintercamellia.py edit flower() itself
A_PLOT0, A_PLOT1 = "      else if(c.flw&&!T.wfield){/* beside a thick field", "      else if(c.t==='grass'&&!c.o&&!c.pond&&!c.fallc"
A_TUFT = "/* no grass tufts on the zoo's footpath, nor at the top or the foot of a flight of steps */"
A_FK0, A_FK1 = "    /* ---- flowers: stem, two leaves, five petals round a centre ---- */\n    /* named flowers: each kind has its own shape and colours */", "    /* the one 一面 field: soft planted rows"
A_NP0, A_NP1 = "    /* a clump plot: a small round carpet */", "    /* [winterflowers] the one 一面 field in winter"
A_FL0 = "    function flower(x,y,z,col,sd,fd){"
A_CAP = ["let CAP=null,STEMF=false,RVT=0;", "/* STEMF marks bare green stalks while a flower template is captured, so they can be thinned at low, far views */", "if(CAP){CAP(g,c,o);return}"]
A_NEMO = ["\n       the clump plots beside it become small round carpets. The hill", "so the reveal brings each field or plot down as one piece"]
A_LRET = "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
MKFLS = '''    /* ---- flowers: the 一面 field ---- */
    /* a town without a flower name: its one 一面 field grows one of up to three of its season's flowers, the one whose part of the town (three sectors round the centre, turned by the seed) the field lies in */
    var FLS_;function mkFLS(){return FLS_||(FLS_=(()=>{const L=[...(SFL[T.season]||SFL.春)],q=rng(T.seed^0x51f1);for(let i=L.length-1;i>0;i--){const j=Math.floor(q()*(i+1));[L[i],L[j]]=[L[j],L[i]]}const r={L:L.slice(0,3),a0:q()*Math.PI*2},sec=(x,z)=>{const n=r.L.length,a=((Math.atan2(z,x)-r.a0)%(Math.PI*2)+Math.PI*4)%(Math.PI*2);return r.L[Math.floor(a/(Math.PI*2)*n)%n]};
      const fc=T.lay.all.find(c=>c.fld);if(fc)r.fk=T.flk||(T.wfield?'white':0)||sec(WX(fc.fld.i)+.5,WX(fc.fld.j)+.5);return r})())}
    function fieldKind(){return mkFLS().fk}
'''
ANCH_NEW = [x for x, _ in G + G_FLOWER] + [A_TREES, A_PLOT0, A_PLOT1, A_TUFT, A_FK0, A_FK1, A_NP0, A_NP1, A_FL0, A_LRET] + A_CAP + A_NEMO


def stp(page):
    return STP.replace('/*@pg*/', "if(![5,6,7].includes(window.__PLV|0))return false;" if page else '')


def new_edits(v):
    """(kind, a, b, c): ('rep', old, new) or ('cut', start, end, new): the text from start up to end is replaced by new"""
    e = [('rep', x, y) for x, y in G]
    if v == 'stairs':
        return e + [('rep', x, y) for x, y in G_FLOWER] + [('rep', A_TREES, stp(False) + A_TREES)]
    e += [('cut', A_PLOT0, A_PLOT1, ''),
          ('rep', A_TUFT, "/* a flower plot outside the field is lawn like any open lot; no grass tufts on the zoo's footpath, nor at the top or the foot of a flight of steps */"),
          ('cut', A_FK0, A_FK1, MKFLS), ('cut', A_NP0, A_NP1, ''), ('cut', A_FL0, A_TREES, '\n'),
          ('rep', A_CAP[0], 'let RVT=0;'), ('rep', A_CAP[1], ''), ('rep', A_CAP[2], ''),
          ('rep', A_NEMO[0], '\n       The hill'), ('rep', A_NEMO[1], 'so the reveal brings the field down as one piece')]
    e.append(('rep', G[0][1], TUFT2))
    if v == '6':
        e.append(('rep', A_LRET, '\n' + FLD2 + '  ' + A_LRET))
    return e + [('rep', A_TREES, stp(False) + A_TREES)]  # after the cut that ends at A_TREES


def page_new():
    """the test page: cards 0 / 5 / 6 / 7 (= stairs) in one file, by window.__PLV; 5 and 6 skip the plot planting instead of removing its code"""
    e = [('rep', A_TREES, stp(True) + A_TREES)] + [('rep', x, y) for x, y in G + G_FLOWER]
    e.append(('rep', G[0][1], TUFT2.replace('if(Math.hypot(tx-px,tz-pz)>=.06&&', 'if((Math.hypot(tx-px,tz-pz)>=.06||![5,6].includes(window.__PLV|0))&&')))
    e.append(('rep', A_PLOT0, A_PLOT0.replace('!T.wfield)', '!T.wfield&&![5,6].includes(window.__PLV|0))')))
    e.append(('rep', A_LRET, '\n' + FLD2.replace('  if(T.flk){const F1', '  if(T.flk&&(window.__PLV|0)===6){const F1') + '  ' + A_LRET))
    return e


def apply_new(t, e):
    for k in e:
        if k[0] == 'rep':
            assert t.count(k[1]) == 1, ('anchor', k[1][:70], t.count(k[1]))
            t = t.replace(k[1], k[2])
        else:
            _, a, b, n = k
            assert t.count(a) == 1 and t.count(b) == 1, ('cut', a[:60], b[:60])
            i, j = t.index(a), t.index(b)
            assert i < j, ('cut order', a[:60])
            t = t[:i] + n + t[j:]
    return t


A_BEDS = "    /* a flower keeps inside its own plot: within .36 of the centre on any side that does not run on into another flower plot (never out over a pavement or kerb) */\n"
A_INP = "    function inPlot(c,dx,dz){const lim="
A_CELL = "if(c.fld){if(nemoB())yield*nemoHill(c);"
A_CLUMP = "for(let k=0;k<11;k++){const a=q()*6.283,rr=(.1+Math.sqrt(q())*.9)*.42;"
A_SPOTS = "else c.flw.forEach(([u,v,fc],k)=>{const [fx,fz]=inPlot(c,-.4+u*.8,-.4+v*.8);"
ANCHORS = [A_BEDS, A_INP, A_CELL, A_CLUMP, A_SPOTS]
MK = re.compile(r'/\*@(\d+)\*/(.*?)/\*@end\*/', re.S)


def js(v, page):
    """the bed code: every variant behind window.__PLV for the test page, or only variant v"""
    if page:
        s = MK.sub(lambda m: 'if(%s){%s}' % ('||'.join('PLV===%s' % d for d in m.group(1)), m.group(2)), BEDS)
        s = s.replace('/*@pg*/', 'const PLV=window.__PLV|0;window.__plL=L.map(c=>[c.i,c.j]);if(!PLV)return PLB_;').replace('/*@pv*/', 'const PLV=window.__PLV|0;')
        return s.replace('@@V@@', '\n       '.join(VLINE[n] for n in (1, 2, 3, 4)))
    s = MK.sub(lambda m: m.group(2) if str(v) in m.group(1) else '', BEDS)
    return s.replace('/*@pg*/', '').replace('/*@pv*/', '').replace('@@V@@', VLINE[v])


def edits(v, page=False):
    e = [(A_BEDS, js(v, page) + A_BEDS),
         (A_INP, "    function inPlot(c,dx,dz){const pb=plBeds().get(c);if(pb)return pb.at(dx,dz);const lim="),
         (A_CELL, "if(plotBed(c,x0,ty,z0)){/* [plots] left as lawn */}else " + A_CELL)]
    if page or v == 2:
        n5, n4 = ('(window.__PLV|0)===2?5:11', '(window.__PLV|0)===2?4:7') if page else ('5', '4')
        e += [(A_CLUMP, A_CLUMP.replace('k<11', 'k<' + n5).replace('{const a', '{/* [plots] a few plants close together */const a')),
              (A_SPOTS, A_SPOTS.replace('c.flw.forEach', 'c.flw.slice(0,%s)/* [plots] a few plants close together */.forEach' % n4))]
    return e


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', default=MAIN); ap.add_argument('-o'); ap.add_argument('--variant', choices=['1', '2', '3', '4'] + NEW); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(x[:70], t.count(x)) for x in ANCHORS + ANCH_NEW if t.count(x) != 1]
    for x, n in bad:
        print('ANCHOR x%d: %s' % (n, x))
    if bad:
        sys.exit(1)
    if 'function plBeds(' in t or 'function onSteps(' in t:
        sys.exit('already patched (plBeds or onSteps found)')
    if a.check:
        for v in (1, 2, 3, 4):
            u = t
            for x, y in edits(v):
                assert u.count(x) == 1, x[:70]
                u = u.replace(x, y)
        for v in NEW:
            apply_new(t, new_edits(v))
        apply_new(t, page_new())
        print('check ok: %d anchors, each exactly once; variants 1-6 and stairs apply cleanly' % len(ANCHORS + ANCH_NEW))
        return
    if not a.variant or not a.o:
        ap.error('--variant N and -o OUT are required to write')
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app: ' + MAIN)
    if a.variant in NEW:
        t = apply_new(t, new_edits(a.variant))
    else:
        for x, y in edits(int(a.variant)):
            assert t.count(x) == 1, x[:70]
            t = t.replace(x, y)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

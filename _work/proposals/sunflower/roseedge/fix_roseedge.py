#!/usr/bin/env python3
"""バラ園のふち (later_list 508): the rose garden of fix_rose.py --variant 3 had a raised edging on some sides of its walks and none on others. Each lot laid its
own walks: on a side that met the street, the next lot of the garden or the way in, the walks ran to the lot's edge with no edging; on every other side they stopped
4 cm (3 cm along z) short with an edging round them. So the edging broke off at every seam between lots, the walks stepped in and out at the inner corners (one lot
paved to its edge beside a lot that stopped short), and the way in from the street was the town's footpath with its own timber edging, wider, taller and laid in
30 cm pieces with gaps. Now the garden and its way in are paved by one rule (pave(): the walk is everything 4 cm in from the outline of the garden's lots, the
streets beside them and the way in, worked out the same on both sides of every seam), so the outline is one clean line, and either
  v1 ぐるりと囲う: a low edging (1 cm wide, 4 mm over the walk) all along that outline, round the inner corners, over the seams and down both sides of the way in, in one piece
     (参考: the edged walks of formal park rose gardens such as 神代植物公園 ばら園)
  v2 囲わない: no edging anywhere; the walk lies 4 mm over the lawn and meets it in one even line
     (参考: walks laid level with the lawn in western-style gardens such as 旧古河庭園)
The beds' own kerbs stay as they are. Stacks on fix_rose.py --variant 3 (applied first if the input does not have it yet).
usage: fix_roseedge.py --check [--src IN] | --variant 1|2 [--src IN] -o OUT   (never writes the main app's folder)"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(D))
import gardencore as G
import fix_rose

V = {1: dict(E='.01', HW='.01', HE='.014', KIND="!cov(u,v,M+E)||HO.some(r=>inR([r[0]-E,r[1]+E,r[2]-E,r[3]+E],u,v))?2:1",
             EDGE_DOC="v1 (ぐるりと囲う): an edging E wide along the whole outline, on the walk's side of it, 4 mm over the walk, and round the lawn left in a bed's place."),
     2: dict(E='0', HW='.004', HE='.004', KIND="1",
             EDGE_DOC="v2 (囲わない): no edging; the walk lies 4 mm over the lawn and meets it in one straight line.")}

def span(t, a, b, new):
    """replace the text from a to the end of b (each exactly once, b after a)"""
    for s in (a, b):
        if t.count(s) != 1:
            sys.exit('anchor x%d: %s' % (t.count(s), s[:80]))
    i = t.index(a)
    j = t.index(b)
    if j < i:
        sys.exit('anchor order: ' + b[:80])
    return t[:i] + new + t[j + len(b):]

def apply(t, v):
    if 'garden3(s,x0,ty,z0,q,P)' not in t:
        t = fix_rose.apply(t, 3)
    p = V[v]
    js = open(os.path.join(D, 'pave.js'), encoding='utf-8').read()
    for k in ('EDGE_DOC', 'E', 'HW', 'HE', 'KIND'):
        js = js.replace('@%s@' % k, p[k])
    # pave() joins the kind's parts, before garden3
    t = G.rep(t, "      /* the rose garden with its walks (after 神代植物公園", js + "      /* the rose garden with its walks (after 神代植物公園")
    t = G.rep(t, "/* the side (a,b) opens onto the street, the next lot of the garden or the way in to the garden (ZPATH from this lot), at the same height */",
              "/* the visitor's line down the middle walk runs on to the lot's end where the street, the next lot of the garden or the way in to the garden (ZPATH from this lot) is, at the same height */")
    t = G.rep(t, "XL=open(-1,0)?.5:.46,XR=open(1,0)?.5:.46,ZL=open(0,-1)?.5:.47,ZR=open(0,1)?.5:.47,", "ZL=open(0,-1)?.5:.46,ZR=open(0,1)?.5:.46,")
    t = span(t, "        /* the walks [u0,u1,v0,v1] from the lot's middle:", "put(g,k===1?'#dbc69e':'#a58262')});\n",
             "        /* the walks: everything round the beds, laid by pave() with the rest of the garden; lawn where a bed could not be laid */\n"
             "        K.pave(c,beds.map(e=>[e*.21-.128,e*.21+.128,-.358,.358]),[-1,1].filter(e=>!beds.includes(e)).map(e=>[e*.195-.105,e*.195+.105,-.3,.3]));\n")
    t = G.rep(t, "K.walker(x0,ty+.01,z0,", "K.walker(x0,ty+%s,z0," % p['HW'])
    # the way in: marked as the rose garden's, and paved by pave() instead of the town's footpath
    t = G.rep(t, "fin:false,fout:false,gate:false,end:q?null:0})", "fin:false,fout:false,gate:false,end:q?null:0,rose:1})")
    t = G.rep(t, "laid as the zoo's: the park paths'\n       真砂土 with its edging, on 4 cm into the pavement)", "paved\n       with the garden's own walks by its pave())")
    t = G.rep(t, "ZPATH.forEach(({c,e,x,fin,fout,gate,end})=>{const x0=WX(c.i)+.5",
              "ZPATH.forEach(({c,e,x,fin,fout,gate,end,rose})=>{/* [roseedge] the way in to the rose garden is paved with the garden */if(rose){gdnKinds().rose.pave(c);return}const x0=WX(c.i)+.5")
    return t

if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2])

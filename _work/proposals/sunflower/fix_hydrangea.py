#!/usr/bin/env python3
"""あじさい (later_list 299): a name's 紫陽花・あじさい brings hydrangea bushes, not a flower field.
v1: あじさいの道 - rows of bushes along the streets, the colour changing bush by bush (like 鎌倉・箱根 hydrangea paths)
v2: 生け垣のように - a hedge-like row of bushes along the side of a house
bushes about chest high: stems from the ground, broad toothed leaves in opposite pairs, flower heads that are balls of small four-petalled florets
--fill N (later_list 493 「てまりが細かすぎるのにくらべ、緑の球体がよく分からない」): the plain green ball in the middle of each bush
  0 as before; 1 葉の小山: no ball, the bush's body is a low mound of leaves laid round it from the foot up to the heads (as a real bush in leaf);
  2 葉を増やす: no ball, more and bigger opposite leaf pairs up every stem, so the leaves alone fill the bush
usage: fix_hydrangea.py --check | --variant 1|2 [--fill 0|1|2] [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
ROW = "gdnRow(s,x0,z0,.1,5,.64,.07).forEach(([x,z],k)=>K.bush(x,ty,z,P[(k+s.c.i+s.c.j)%5],q))"
V = {1: dict(at='road', n=3, lb='あじさいの道', draw=ROW), 2: dict(at='side', n=2, lb='庭先のあじさい', draw=ROW)}
BALL = "        put(new THREE.SphereGeometry(.05,10,7).scale(1,.7,1).translate(x,y+h*.5,z),'#24502a',{flatShading:false});\n"
MOUND = ("        /* [hydrleaf] no green ball: the bush's body is a low mound of leaves, as a real bush in leaf is: thirty leaves on a golden-angle spiral from its foot\n"
         "           up to under the heads, each pointing out and drooping more the lower it sits, the two greens in turn; smaller toward the top */\n"
         "        for(let i=0;i<30;i++){const u=.12+.8*(i+.5)/30,r=Math.sqrt(1-u*u),a=a0+i*2.39996;\n"
         "          this.leaf(x+Math.cos(a)*r*.022,y+h*(.1+.55*u),z+Math.sin(a)*r*.022,.05*(sp?.8:1)*(1-.25*u),-a,.4-.35*u,lc[i%2])}\n")
JOINTS = "[.3,.5,.7,.88].forEach((t,j)=>"
SIZE = "(.05-.012*t)*(sp?.8:1)"
def fill(t, f):
    js = open(G.D + '/js/hydr.js', encoding='utf-8').read()
    for a in (BALL, JOINTS, SIZE):
        if js.count(a) != 1:
            sys.exit('anchor x%d in hydr.js: %s' % (js.count(a), a[:60]))
    if f == 1:
        js = js.replace(BALL, MOUND)
    elif f == 2:
        js = js.replace(BALL, '').replace(JOINTS, "/* [hydrleaf] no green ball: seven leaf pairs up each stem, bigger, fill the bush */[.16,.28,.4,.52,.64,.76,.88].forEach((t,j)=>").replace(SIZE, "(.06-.014*t)*(sp?.8:1)")
    return js
def apply(t, v, f=0):
    # as G.kind, with the bush's js after --fill
    js = fill(t, f).replace('@AT@', V[v]['at']).replace('@N@', str(V[v]['n'])).replace('@DRAW@', V[v]['draw'])
    return G.add_kind(t, 'hydr', "{area:0,lb:'%s'}" % V[v]['lb'], js)
if __name__ == '__main__':
    if '--fill' in sys.argv:
        k = sys.argv.index('--fill'); f = int(sys.argv[k + 1]); del sys.argv[k:k + 2]
        if f not in (0, 1, 2):
            sys.exit('--fill 0|1|2')
    else:
        f = 0
    G.main(__doc__, lambda t, v: apply(t, v, f), [1, 2])

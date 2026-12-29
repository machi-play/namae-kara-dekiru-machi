#!/usr/bin/env python3
"""最初の案内の吹き出し (later_list 501: 「吹き出しの先が風車の塔ではなく、羽根の上の先あたりを指している」, 縦長の画面でも横長でも).
Cause: at a landmark's stop the opening guide framed the view on the landmark's outline (its solid parts, and for a part that has moved since the town
was made - a windmill's sails, a wheel - the whole ball it sweeps), and then pinned the card on the outline point highest on the stage. For a windmill that
point is the top of the sails' sweep ball: air above the tower, not the windmill. Which point is highest changes with the view the guide picks, and that
view depends on the stage's size, so the miss looked size dependent.
Fix:
 - the stop's dot is the highest point (as seen from the stop) of the landmark's parts that stand still (the windmill's tower and cap, the wheel's legs);
   the card still stands above the whole outline as framed (its keep-off point is the old highest point, the sweep's top), so it covers neither.
   A landmark with no moving part is pinned exactly as before
 - a card whose tail can not reach its dot (kept above a thing's box, or set low) gets a thin leader line from the tail's tip to the dot, as the bubbles of
   the name card's chips already have
usage: fix_guidepin2.py --check | [--src IN] -o OUT   (never writes inside /home/user/name-town/; IN defaults to the main file; any of the flower scripts' output works too)"""
import os, sys, argparse
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:80]))
    return t.replace(a, b)

def apply(t):
    # the outline keeps, beside its extreme points, the points of the parts that stand still (only when some part has moved)
    t = rep(t, "mv.forEach((V,pv)=>{const ct=pv.getWorldPosition(new THREE.Vector3());",
            "const P0=mv.size?P.slice():null;/* [guidepin2] the parts that stand still */mv.forEach((V,pv)=>{const ct=pv.getWorldPosition(new THREE.Vector3());")
    t = rep(t, "for(const p of P){const v=d.dot(p);if(v>m){m=v;q=p}}out.add(q)}return [...out]};",
            "for(const p of P){const v=d.dot(p);if(v>m){m=v;q=p}}out.add(q)}const R=[...out];R.st=P0&&P0.length?P0:null;return R};")
    # the stop's dot: the highest of those as seen from the stop; the card kept above the outline's highest point
    t = rep(t, "let A=B[0],ay=-1e9;for(const p of B){const y=E.copy(p).project(cam).y;if(y>ay){ay=y;A=p}}",
            "let A=B[0],ay=-1e9;for(const p of B){const y=E.copy(p).project(cam).y;if(y>ay){ay=y;A=p}}"
            "/* [guidepin2] */let A1=A;if(B.st){let y1=-1e9;for(const p of B.st){const y=E.copy(p).project(cam).y;if(y>y1){y1=y;A1=p}}}")
    t = rep(t, "return {it,P:best.P,g:2100,pt:()=>W.copy(A)}};",
            "const fp=()=>W.copy(A1);fp.bb=()=>new THREE.Box3(A.clone(),A.clone());return {it,P:best.P,g:2100,pt:fp}};")
    t = rep(t, "d.classList.toggle('dn',dn);\n      svg.innerHTML=`<circle cx=\"${q.x.toFixed(1)}\" cy=\"${q.y.toFixed(1)}\" r=\"${w<600?3.5:4}\"/>`}",
            "d.classList.toggle('dn',dn);\n      /* [guidepin2] a tail that does not reach the dot: a leader line from its tip */const lx=x+tx,ly=dn?y-G+2:y+bh+G-2,far=Math.hypot(q.x-lx,q.y-ly)>3;\n"
            "      svg.innerHTML=`<circle cx=\"${q.x.toFixed(1)}\" cy=\"${q.y.toFixed(1)}\" r=\"${w<600?3.5:4}\"/>`+(far?`<line x1=\"${q.x.toFixed(1)}\" y1=\"${q.y.toFixed(1)}\" x2=\"${lx.toFixed(1)}\" y2=\"${(dn?y:y+bh).toFixed(1)}\"/>`:'')}")
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t)
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('refusing: give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(TOWN) or o.startswith(os.path.realpath(TOWN) + os.sep):
        sys.exit('refusing: never write inside %s' % TOWN)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)

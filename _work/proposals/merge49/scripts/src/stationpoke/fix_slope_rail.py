#!/usr/bin/env python3
"""[slope-rail] the station's handrails on the way from the station house to the platform (issue 276: スロープの繋がり方が少しきれいじゃない).

  python3 fix_slope_rail.py [--src index.html] -o OUT   write the patched app (OUT must not be the main app)
  python3 fix_slope_rail.py --check [--src index.html]  only verify that every anchor occurs exactly once; writes nothing

Before: the ramp's rail was three straight rods: a sloped bar ending on a post at the top, a short level bar to a second post, and a
separate bar across the ramp's top end on two more posts, 2.5 cm away, so the rail broke at the corner and every end was a bar laid
on a post top (the stair's rail beside it the same: one bar between two post tops).
After (after the barrier-free guidelines for ramps and stairs): each rail is one continuous bent tube. It runs level for about 30 cm
(.0225) past the ramp's foot and past its top, turns the ramp's top corner in a 2 cm bend, runs along the top's open end on to the
platform and bends down to the floor at both ends; posts stand under it and stop inside it. The stair's rail does the same: level past
the bottom nosing and on to the platform, both ends bent down to the floor. Nothing else changes.
"""
import argparse, hashlib, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

A_RAILS = ("            [[-.262,.03,.0933],[-.262,-.05,PT]].forEach(([px,pz,py])=>rod(px,py,pz,px,py+.076,pz,.004,stl));rod(-.262,.1733,.03,-.262,.22,-.05,.004,stl);\n"
           "            [.02,.2,.4].forEach(px=>rod(px,hr(px),.1,px,hr(px)+.076,.1,.004,stl));rod(.02,hr(.02)+.08,.1,.37,PT+.08,.1,.004,stl);rod(.37,PT+.08,.1,.4,PT+.08,.1,.004,stl);\n"
           "            [.09,-.05].forEach(pz=>rod(.425,PT,pz,.425,PT+.076,pz,.004,stl));rod(.425,PT+.08,.09,.425,PT+.08,-.05,.004,stl);\n")
B_RAILS = ("            /* [slope-rail] each handrail is one bent tube (after barrier-free guidelines for ramps and stairs): it runs on unbroken, level for about 30 cm (.0225) past the ramp's foot\n"
           "               and top and past the stair's first and last nosing, turns corners in a bend (2 cm in plan, 1.2 cm elsewhere), and its ends bend down to the floor (1 mm into it);\n"
           "               P: the rail's centre line [x,y,z(,bend radius)]; posts [x,floor,z,top] stand on the floor and stop at the rail's centre, inside it */\n"
           "            const rail=(P,posts)=>{const V=P.map(p=>new THREE.Vector3(p[0],p[1],p[2])),cp=new THREE.CurvePath();let a=V[0];\n"
           "              for(let i=1;i<V.length-1;i++){const v=V[i],d0=v.clone().sub(V[i-1]),d1=V[i+1].clone().sub(v),r=Math.min(P[i][3]||.012,d0.length()/2,d1.length()/2),p0=v.clone().addScaledVector(d0.normalize(),-r),p1=v.clone().addScaledVector(d1.normalize(),r);\n"
           "                if(p0.distanceTo(a)>1e-6)cp.add(new THREE.LineCurve3(a,p0));cp.add(new THREE.QuadraticBezierCurve3(p0,v,p1));a=p1}\n"
           "              cp.add(new THREE.LineCurve3(a,V[V.length-1]));add(new THREE.TubeGeometry(cp,Math.ceil(cp.getLength()/.004),.004,8,false),stl,0,0,0,{flatShading:false});\n"
           "              posts.forEach(([px,py,pz,ty])=>rod(px,py,pz,px,ty,pz,.0035,stl))};\n"
           "            /* the stair's rail on its open side: level past the bottom nosing over the landing, up the nosings' line, level on to the platform */\n"
           "            rail([[-.262,FL-.001,.0725],[-.262,.1733,.0725],[-.262,.1733,.05],[-.262,.22,-.03],[-.262,.22,-.0925],[-.262,PT-.001,-.0925]],[[-.262,.0933,.03,.185],[-.262,PT,-.05,.22]]);\n"
           "            /* the ramp's rail on the house side: level past the foot over the landing, up the ramp, level past its top, round the corner and along the top's open end on to the platform */\n"
           "            rail([[-.0525,FL-.001,.1],[-.0525,FL+.08,.1],[-.03,FL+.08,.1],[.37,PT+.08,.1],[.425,PT+.08,.1,.02],[.425,PT+.08,-.0925],[.425,PT-.001,-.0925]],[[.2,hr(.2),.1,hr(.2)+.08],[.425,PT,.01,PT+.08]]);\n")


def edits():
    return [(A_RAILS, B_RAILS)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(x[:80], t.count(x)) for x, _ in edits() if t.count(x) != 1]
    if bad:
        for b in bad:
            print('anchor not exactly once:', b)
        sys.exit(1)
    if a.check:
        print('check ok: %d anchor(s), each exactly once' % len(edits()))
        return
    if not a.out or os.path.realpath(a.out) == MAIN:
        sys.exit('refusing to write the main app (%s): give -o with another path' % MAIN)
    for x, y in edits():
        t = t.replace(x, y)
    open(a.out, 'w', encoding='utf-8').write(t)
    print('wrote', a.out, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

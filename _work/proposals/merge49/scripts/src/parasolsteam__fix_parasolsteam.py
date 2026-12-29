#!/usr/bin/env python3
"""Two small fixes for 名前からできるまち (index.html), each on its own or together:
  parasol : the summer beach's parasols are up by day only; at dawn (朝), in the evening (夕方) and at night (夜) the beach is bare
            (海水浴場は夕方にパラソルを片づける). The parasol's colour is still drawn from the town's random stream, so the rest of the town stays the same.
  steam   : the onsen's hot water is a milky green-turquoise hot-spring colour (no longer the pale blue of the frozen ponds), in the open-air bath and
            the footbath, and keeps no snow; in winter the bath's 湯けむり is thick (雪見風呂): more and bigger puffs, rising higher, a warm grey-white,
            a little darker low down where it is dense, so it reads against the snow.
usage: fix_parasolsteam.py [--only parasol,steam] [--src IN] [-o OUT] [--check]
Every anchor must occur exactly once. --check verifies each part and both on --src and writes nothing."""
import argparse, itertools, os, sys

MAIN = '/home/user/name-town/index.html'

P = {}

P['parasol'] = [
    ("if(T.season==='夏'&&R()<.15&&!c.clear&&c.t==='sand')c.o={k:'umb',col:pick(R,['#ff5a3c','#2b6fff','#ffb400'])};return}",
     "if(T.season==='夏'&&R()<.15&&!c.clear&&c.t==='sand'){const col=pick(R,['#ff5a3c','#2b6fff','#ffb400']);"
     "/* the parasols are up by day only: put away by evening and not yet out at dawn (海水浴場は夕方にパラソルを片づける); the colour is drawn all the same, so the rest of the town is unchanged */"
     "if(T.time==='昼')c.o={k:'umb',col}}return}"),
]

P['steam'] = [
    # the bath's water: a hot-spring colour, and no snow on it
    ("{const bx=.59,bz=.28;/* the rocks' ring kept 2 cm clear of the path's snow banks */add(new THREE.CylinderGeometry(.3,.3,.012,28).scale(1,1,.75),"
     "new THREE.MeshStandardMaterial({color:night?'#4f7fb0':'#8fd6e0',roughness:.08,emissive:lit?'#2b5f90':'#000000',emissiveIntensity:lit?.5:0}),bx,.07,bz,{},false);",
     "{const bx=.59,bz=.28;/* the rocks' ring kept 2 cm clear of the path's snow banks; the hot water, a milky green-turquoise (乳白色がかった緑の湯), keeps no snow */add(new THREE.CylinderGeometry(.3,.3,.012,28).scale(1,1,.75),"
     "new THREE.MeshStandardMaterial({color:night?'#3f7f78':'#74bfa8',roughness:.08,emissive:lit?'#2b6660':'#000000',emissiveIntensity:lit?.5:0}),bx,.07,bz,{},false).userData.nosnow=1;"),
    # steam: thick in winter
    ("/* steam: soft puffs that rise, swell and fade */",
     "/* steam: soft puffs that rise, swell and fade; in winter (雪見風呂) thick: more and bigger puffs rising higher, a warm grey-white that is darker low down where it is dense, so it shows against the snow */"),
    ("const puffs=[];for(let q=0;q<10;q++){",
     "const [nP,rise,s0,s1,op]=winter?[22,.8,.16,.45,.9]:[10,.55,.12,.3,.55],puffs=[];for(let q=0;q<nP;q++){"),
    ("sp.position.set(bx+dx+(Math.sin(t*.001+o)*.04+wx*.22)*u,.09+u*.55,bz+dz+wz*.22*u);sp.scale.setScalar(.12+u*.3);sp.material.opacity=.55*Math.sin(u*Math.PI)}))}",
     "sp.position.set(bx+dx+(Math.sin(t*.001+o)*.04+wx*.22)*u,.09+u*rise,bz+dz+wz*.22*u);sp.scale.setScalar(s0+u*s1);sp.material.opacity=op*Math.sin(u*Math.PI);"
     "if(winter){const k=night?.72+u*.23:.42+u*.4;sp.material.color.setRGB(k,k*.985,k*.955)}}))}"),
    # the footbath's water: the same hot water, no snow
    ("wm=new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1});",
     "wm=new THREE.MeshStandardMaterial({color:'#74bfa8',roughness:.1});"),
    ("add(new THREE.BoxGeometry(.298,.014,.098),wm,-.5,FL+.009,.35,{},false);",
     "add(new THREE.BoxGeometry(.298,.014,.098),wm,-.5,FL+.009,.35,{},false).userData.nosnow=1;"),
]


def apply(h, parts):
    for k in parts:
        for a, b in P[k]:
            n = h.count(a)
            if n != 1:
                raise SystemExit(f'[{k}] anchor x{n}: {a[:80]!r}')
            h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', default=','.join(P))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    parts = [p for p in a.only.split(',') if p]
    bad = [p for p in parts if p not in P]
    if bad:
        sys.exit('unknown part(s): ' + ','.join(bad) + ' (choose from ' + ','.join(P) + ')')
    src = open(a.src, encoding='utf8').read()
    if a.check:
        n = 0
        for r in range(1, len(P) + 1):
            for sub in itertools.combinations(P, r):
                apply(src, sub)
                print('ok:', '+'.join(sub))
                n += 1
        print(f'ok: all {n} subsets apply exactly once')
        return
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf8').write(apply(src, parts))
    print('wrote', out, '+'.join(parts))


if __name__ == '__main__':
    main()

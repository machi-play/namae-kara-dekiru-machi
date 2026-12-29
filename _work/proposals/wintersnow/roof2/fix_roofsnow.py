#!/usr/bin/env python3
"""Winter snow on the houses' gable roofs for 名前からできるまち (index.html); replaces part 'roof' of ../fix_wintersnow.py.
The roof keeps its winter white (the gable triangles too, so no bare roof colour shows), and on each slope lies a soft slab of snow
with a rounded nose drooping a little past the eaves (its droop and reach wavering along the eave), a gently uneven top, ends
that run a little past the gables (by a wavering amount) and a crest over the ridge.
  --variant a : ぜんぶ雪       the roof is all white
  --variant b : 軒先だけのぞく  as a, plus a thin board of the roof's own colour along each eave, under the snow's nose:
                only an uneven sliver of it shows below the drooping snow
Works on main alone or together with fix_wintersnow.py's 'lines' and 'seams' parts (either order).
usage: fix_roofsnow.py --variant a|b [--src IN] [-o OUT] [--check]
Every anchor must occur exactly once. --check verifies both variants on --src and writes nothing."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
SNOW = "'#f6f9fc',{flatShading:false,roughness:.95}"

FN = (
    "  /* soft round canopy: a smooth sphere",
    "  /* winter: the snow on a gable roof, in prism()'s frame (ridge along x at height H, eaves at z=±W/2), q its random stream. On each slope a slab .03 thick lying on the roof"
    " (its underside 1 mm inside it, so no face lies on the roof's), cut plumb over the ridge so the two slopes' snow meets there in one crest; past the eave a soft rounded nose that"
    " droops a little (雪庇), its droop and reach wavering along the eave; the top gently uneven; at each gable it runs .008 to .018 past the roof (wavering along the slope, the same at"
    " the crest for both slopes). Rounded edges all round (bevel), smooth normals (shared vertices) */\n"
    "  const roofSnow=(L,W,H,q)=>{const th=Math.atan2(H,W/2),S=Math.hypot(W/2,H),t=.03,ov=.028,r=t/2,dr=.006,bs=.006,Ls=L+.016,sn=Math.sin(th),cs=Math.cos(th),sh=new THREE.Shape(),\n"
    "      SS=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},M=new THREE.Matrix4().makeBasis(new THREE.Vector3(0,-sn,cs),new THREE.Vector3(0,cs,sn),new THREE.Vector3(-1,0,0)).setPosition(Ls/2,H,0);\n"
    "    sh.moveTo(0,0);sh.lineTo(S,0);sh.lineTo(S+ov-r,-dr);sh.absarc(S+ov-r,r-dr,r,-Math.PI/2,Math.PI/2,false);sh.lineTo(-t*Math.tan(th),t);sh.closePath();\n"
    "    const slab=()=>{const P=[...Array(8)].map(()=>q()*6.283),wv=(v,a,b,i)=>.5+.3*Math.sin(v*a+P[i])+.2*Math.sin(v*b+P[i+1]);\n"
    "      let g=new THREE.ExtrudeGeometry(sh,{depth:Ls,steps:Math.ceil(Ls/.025),bevelEnabled:true,bevelThickness:.008,bevelSize:bs,bevelSegments:3,curveSegments:4});const p=g.attributes.position;\n"
    "      for(let k=0;k<p.count;k++){let x=p.getX(k),y=p.getY(k),z=p.getZ(k);const e=SS(S,S+ov,x),f=SS(0,.08,x);\n"
    "        y+=-.009*wv(z,13,31,0)*e+(y>t*.5?.004*f*Math.sin(x*15+P[4])*Math.sin(z*9+P[5]):0);x+=.01*(wv(z,9,27,2)-.5)*e;\n"
    "        if(z<1e-4)z-=.01*(.5+(wv(x,21,47,6)-.5)*f);else if(z>Ls-1e-4)z+=.01*(.5+(wv(x,19,43,5)-.5)*f);p.setXYZ(k,x,y,z)}\n"
    "      g.deleteAttribute('normal');g.deleteAttribute('uv');g=BGU.mergeVertices(g);g.computeVertexNormals();return g.translate(0,bs-.001,0).applyMatrix4(M)};\n"
    "    return BGU.mergeGeometries([slab(),slab().rotateY(Math.PI)],false)};\n"
    "  /* soft round canopy: a smooth sphere")

PUT = "put(TR(prism(Lr,Wr,Hr),x0,zt,z0,al?0:Math.PI/2),rf,DS);\n      /* the ridge cap"
SLAB = ("put(TR(prism(Lr,Wr,Hr),x0,zt,z0,al?0:Math.PI/2),rf,DS);\n"
        "      /* winter: a slab of snow on the white roof, over the ridge too */if(winter){put(TR(roofSnow(Lr,Wr,Hr,rng(o.ws^0x5e0f)),x0,zt,z0,al?0:Math.PI/2)," + SNOW + ");")
FASCIA = ("\n        /* the eaves' board in the roof's own colour, .04 deep, its top inside the roof and the snow: only a thin uneven sliver of it shows under the snow's nose */"
          "[-1,1].forEach(e=>put(TR(new THREE.BoxGeometry(Lr-.004,.04,.008).translate(0,-.018,e*(Wr/2-.002)),x0,zt,z0,al?0:Math.PI/2),o.roof))")
TAIL = "}\n      else/* the ridge cap"

V = {'a': [FN, (PUT, SLAB + TAIL)], 'b': [FN, (PUT, SLAB + FASCIA + TAIL)]}


def apply(h, v):
    for a, b in V[v]:
        n = h.count(a)
        if n != 1:
            raise SystemExit(f'[{v}] anchor x{n}: {a[:80]!r}')
        h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', choices=sorted(V), default='a')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf8').read()
    if a.check:
        for v in V:
            apply(src, v)
        print('ok: both variants apply exactly once')
        return
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf8').write(apply(src, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()

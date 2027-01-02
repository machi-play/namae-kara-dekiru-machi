#!/usr/bin/env python3
"""りんご園のりんごをりんごらしく (the apple orchard's apples look like apples).

Today every apple of the りんご園 is a 20-faced icosahedron in one flat colour. Here each one is a smooth round, a little squat (1.6 high for 2 across),
with a dimple at the top and at the bottom, a short stem in the top dimple and, on about a third of them, a small leaf at the stem; one side is flushed
toward yellow-green, the top a little lighter round the stem, the bottom a little darker, and each apple a shade lighter or darker than the next.
The colours go on per vertex, so all apples of a plot are still one merged batch (one draw), as the icosahedra were; a shape is built once per plot
and copied. It covers the apples (and the green summer fruit) on the trees, in the baskets on the ground, in the counter crates of the stand and in the
visitors' baskets, and with fix_applewalk 案1/案4 the apple in the picker's hand. Each apple still takes one draw from the plot's random numbers (its turn),
so nothing else in the town moves.
Placement: on the trees an apple sits with its centre .45 of its radius outside its crown clump (before: .08 of the clump's radius inside it, half sunk),
so it hangs on the crown and never floats; in a basket or a crate it sits with its lower third below the rim, the middle one of a ground basket on top.

usage: fix_applemesh.py --check [--src IN] | [--src IN] -o OUT    (never writes into /home/user/name-town/)
Applies to main (md5 8109f9c4...) and on top of any fix_applewalk.py variant (apply this one last: fix_applewalk's own anchors hold main's visitor basket)."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


# the shape (aT: body, stem, leaf, each non-indexed with normals), an apple's geometry (aG), one put into the plot's batch (apple) and one as a mesh of its own (aMesh)
HELP = ("ball=(x,y,z,r,col)=>put(ico(r,0).rotateY(q()*6.28).translate(x,y,z),col),",
        "ball=(x,y,z,r,col)=>put(ico(r,0).rotateY(q()*6.28).translate(x,y,z),col),"
        "/* [applemesh] an apple of radius r: a smooth round 1.6r high with a dimple at the top and the bottom, a stem and on about a third a leaf;"
        " the side toward +x flushed yellow-green, coloured per vertex (AMO), turned by yaw (whose digits also pick the leaf, the tilt and the shade) */"
        "AMO={vertexColors:true,flatShading:false,roughness:.55},"
        "aT=[new THREE.LatheGeometry([[0,-.6],[.38,-.79],[.8,-.62],[.99,-.2],[.97,.25],[.74,.68],[.36,.8],[0,.6]].map(([a,b])=>new THREE.Vector2(a,b)),8),"
        "new THREE.CylinderGeometry(.05,.08,.42,4,1,true).translate(0,.8,0).rotateZ(.18),"
        "(()=>{const g=new THREE.BufferGeometry(),L=[0,0,0,.6,0,0,.3,.03,-.16,0,0,0,.3,.03,.16,.6,0,0];g.setAttribute('position',new THREE.Float32BufferAttribute([...L,...[0,2,1,3,5,4].flatMap(i=>L.slice(i*3,i*3+3))],3));return g.rotateZ(.55).translate(.06,.96,0)})()]"
        ".map(g=>{g=g.index?g.toNonIndexed():g;g.deleteAttribute('uv');if(!g.attributes.normal)g.computeVertexNormals();return g}),"
        "AYG=new THREE.Color('#b8b648'),ASt=new THREE.Color('#5e4128'),ALf=new THREE.Color('#4f8a34'),"
        "aG=(r,col,yaw)=>{const h=Math.abs(Math.sin(yaw*12.9898+r*78.233)*43758.5453)%1,c0=new THREE.Color(col).multiplyScalar(.92+.16*h),cl=new THREE.Color(),"
        "G=aT.slice(0,h<.34?3:2).map((g,i)=>{g=g.clone();const p=g.attributes.position,a=new Float32Array(p.count*3);for(let v=0;v<p.count;v++){"
        "if(i===0){const x=p.getX(v),y=p.getY(v),s=Math.max(0,Math.min(1,(x+.15)/1.1));cl.copy(c0).lerp(AYG,.55*s*s+.3*Math.max(0,(y-.45)/.4)).multiplyScalar(.8+.2*Math.min(1,(y+.8)/1.2))}"
        "else cl.copy(i===1?ASt:ALf);cl.toArray(a,v*3)}g.setAttribute('color',new THREE.BufferAttribute(a,3));return g});"
        "return BGU.mergeGeometries(G).rotateX((h-.5)*.5).rotateY(yaw).scale(r,r,r)},"
        "apple=(x,y,z,r,col)=>put(aG(r,col,q()*6.28).translate(x,y,z),'#ffffff',AMO),"
        "aMesh=g=>{const m=new THREE.Mesh(g,mat('#ffffff',AMO));m.castShadow=m.receiveShadow=true;return m},")

# on the trees: the centre .45 of the apple's radius outside the clump, along the same way out from the clump's centre
TREE = ("ball(inX(fx,r),fy,inZ(fz,r),r,cols[f%cols.length])",
        "/* [applemesh] hung on the crown, not half sunk in it */const cl=CL[f%CL.length],o=(1+.45*r/cl[3])/.92;"
        "apple(inX(cl[0]+(fx-cl[0])*o,r),cl[1]+(fy-cl[1])*o,inZ(cl[2]+(fz-cl[2])*o,r),r,cols[f%cols.length])")

# the basket on the ground (rim at .035): four round the edge, their lower third below the rim, the fifth on top of them in the middle
GBASK = ("ball(x+Math.cos(a)*.024*(k?1:0),y0+.036,z+Math.sin(a)*.024*(k?1:0),.017,fc)",
         "apple(x+Math.cos(a)*.024*(k?1:0),y0+.035+(k?.007:.016),z+Math.sin(a)*.024*(k?1:0),.017,fc)")

# the stand's counter crates (top at .074)
CRATE = ("ball(cx+dx-.012,GY+.08,cz+dz,.014,fc[0]);ball(cx+dx+.012,GY+.08,cz+dz,.014,fc[1%fc.length])",
         "apple(cx+dx-.012,GY+.0815,cz+dz,.014,fc[0]);apple(cx+dx+.012,GY+.0815,cz+dz,.014,fc[1%fc.length])")

# a visitor's basket (rim at .066): main's figure is merged into the plot, fix_applewalk's is a group of meshes of its own
VBASK = [("ball(bx-.006,y0+.07,bz,.011,opt.bk);ball(bx+.007,y0+.069,bz+.004,.011,opt.bk)",
          "apple(bx-.006,y0+.07,bz,.011,opt.bk);apple(bx+.007,y0+.069,bz+.004,.011,opt.bk)"),
         ("M(ico(.011,0).rotateY(q()*6.28),opt.bk,.03,.07,.016);M(ico(.011,0).rotateY(q()*6.28),opt.bk,.043,.069,.02)",
          "g.add(aMesh(aG(.011,opt.bk,q()*6.28).translate(.03,.07,.016)));g.add(aMesh(aG(.011,opt.bk,q()*6.28).translate(.043,.069,.02)))")]

# fix_applewalk 案1/案4: the apple in the picker's hand
HAND = ("ap=new THREE.Mesh(ico(.009,0),mat(FC[0]))", "ap=aMesh(aG(.009,FC[0],0))")
PICKS = ('[applewalk 案1]', '[applewalk 案4]')


def apply(t):
    for a, b in (HELP, TREE, GBASK, CRATE):
        t = rep(t, a, b)
    vb = [x for x in VBASK if x[0] in t]
    if len(vb) != 1:
        sys.exit('visitor basket: %d of its forms found' % len(vb))
    t = rep(t, *vb[0])
    if any(m in t for m in PICKS):
        t = rep(t, *HAND)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        u = apply(t)
        assert u.count('\n') == t.count('\n') and 'ico(.011,0)' not in u and 'ico(.009,0)' not in u
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)


if __name__ == '__main__':
    main()

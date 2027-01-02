#!/usr/bin/env python3
"""Clean snow on the windmill: each part has an even layer with a crisp edge, or none; never a soft brown blotch.

Cause: the snow shader decides "sheltered or open" from a top-down height map of the town (applySnow: every static opaque
mesh is drawn into it from above, and each fragment blends a 4 x 4 block of its texels, so the edge of a shelter is soft over
a few centimetres). On the windmill the parts up at the cap (the cap's eave and its snow roll, the head block and its lid
running out under the eave, the windshaft stub) are drawn into that map, so they 'shelter' the door hood about a metre below:
its flat top gets a blurred, shadow-shaped hole in the snow where its brown wood shows through. The tower beside it softens the
hood's snow along the wall in the same way, and the low base softens the ground's snow around the foot.

Fix (windmill only): the windmill is not a roof over anything in the snow's height map. Its parts are built as meshes of their
own (in one group, so the footpath code still sees its steps) marked userData.noroof, the cap and the hub are marked too, and
applySnow leaves every noroof mesh out of the map. So each face of the mill gets snow by its slope alone: every flat top an even
layer up to a crisp edge, every steep face (and the red cap, which keeps none) nothing; the ground keeps its snow up to the foot.

Applies to main as it is now (it already holds fix_millsnow.py variant 1: the cap is a mesh of its own).
usage: fix_millsnowclean.py --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys

NAME_TOWN = '/home/user/name-town'

EDITS = [
    # applySnow: a mesh marked noroof is not drawn into the height map
    ("if(opaque&&!pp&&!dyn.has(o)&&o.visible&&v.y<top+4)o.layers.enable(5)",
     "if(opaque&&!pp&&!dyn.has(o)&&!o.userData.noroof&&o.visible&&v.y<top+4)o.layers.enable(5)"),
    # the mill: a put of its own, gathering its parts by colour into meshes of a group of its own
    ("const RW=Math.atan2(-T.wind[0],-T.wind[1]),wx=",
     "/* [millclean] the mill is no roof in the snow's height map (a part up at the cap would leave a soft hole in the snow on the door hood below): "
     "its parts are gathered by colour into meshes of its own group (the footpath still finds its steps), each marked noroof */"
     "const MG=new THREE.Group(),MP=new Map(),put=(g,c,o={})=>{const k=c+JSON.stringify(o);(MP.get(k)||MP.set(k,{c,o,g:[]}).get(k)).g.push(clean(g))};world.add(MG);"
     "const RW=Math.atan2(-T.wind[0],-T.wind[1]),wx="),
    # the window was a box() (the town's own batch): the same box through the mill's put
    ("box(.12,.14,.03,x+wx*.308,y+.72,z+wz*.308,'#5f789a',{},RW);/* [millwin]",
     "put(TR(new THREE.BoxGeometry(.12,.14,.03),x+wx*.308,y+.72+.07,z+wz*.308,RW),'#5f789a');/* [millwin]"),
    ("cp.userData.nosnow=1;world.add(cp);", "cp.userData.nosnow=cp.userData.noroof=1;world.add(cp);"),
    ("hub.traverse(m=>{m.castShadow=true});world.add(hub);rot.userData.mill=1;anim.push(t=>{rot.rotation.z=-t*.0008})}",
     "hub.traverse(m=>{m.castShadow=true;m.userData.noroof=1});world.add(hub);rot.userData.mill=1;anim.push(t=>{rot.rotation.z=-t*.0008});"
     "MP.forEach(({c,o,g})=>{const m=new THREE.Mesh(BGU.mergeGeometries(g,false),mat(c,o));m.castShadow=m.receiveShadow=true;m.userData.noroof=1;MG.add(m)})}"),
]


def apply(t):
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


def inside_name_town(p):
    r = os.path.realpath(p)
    return r == NAME_TOWN or r.startswith(NAME_TOWN + os.sep)


ap = argparse.ArgumentParser()
ap.add_argument('--src', required=True)
ap.add_argument('-o')
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
src = open(a.src, encoding='utf8').read()
if a.check:
    apply(src)
    print('check ok: every anchor matches once')
    sys.exit()
if not a.o:
    sys.exit('refusing: give -o OUT')
if inside_name_town(a.o):
    sys.exit('refusing: never write inside ' + NAME_TOWN)
open(a.o, 'w', encoding='utf8').write(apply(src))
print('wrote', a.o)

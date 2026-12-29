#!/usr/bin/env python3
"""[tsignal] issue 262: 「T字路の時、変なところにありすぎかも 信号機」(issues/335_tjunction_signal.png).

What is wrong: one signal per approach, its pole .58 past the junction's middle and .47 to the driver's left (the far-left corner, 左奥).
On the stem approach of a T-junction (突き当り) there is no road past the junction, so that spot is .08 inside the plot across the street:
the pole stands on the shop's own forecourt, under the awning (which reaches up to .555 from the plot's middle), and the head hangs in front of the shop.
Only the stem approach (no road straight ahead) changes; the two through approaches and every 4-way crossroads stay exactly as they are,
and nothing of the crosswalks, stop lines or the cars' stop logic is touched.

  --variant 1  左奥・縁石ぎわ: the stem's pole stays on the far-left corner (主信号 = 左奥) but stands on the corner slab of the junction's own
               footway, .04 behind the kerb (.41 past the middle, .45 left), in the kerb-side strip where street furniture goes;
               arm and head as before, the head facing the stem lane.
  --variant 2  突き当り正面: the pole stands at the kerb of the top-of-T footway straight ahead of the stem lane (.41 past, .2 left),
               the head on a bracket on the pole's face, no arm.
  --variant 3  手前左に共架: no pole on the top-of-T side at all; the stem's head is hung on a second, longer arm (.44) from the pole that
               already stands on the near-left corner for the through traffic (補助信号 position, one pole carrying two heads).
  --variant 0  the app unchanged

  python3 fix_tsignal.py --variant N [--src FILE] -o OUT    write the patched app (refuses to write into /home/user/name-town)
  python3 fix_tsignal.py --check [--src FILE]               only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count.
"""
import argparse, os, sys

VARIANTS = [0, 1, 2, 3]

OLD_POS = ("DIR.forEach(([hx,hz],d)=>{if(!link(c,opp(d)))return;const lx=hz,lz=-hx,px=cx+hx*.58+lx*.47,pz=cz+hz*.58+lz*.47,a=ax(d);"
           "/* the pole stands on the far-left kerb past the crossing, off the carriageway, and the arm reaches over the lane */")
OLD_POLE = "M3(new THREE.CylinderGeometry(.013,.017,.66,8).translate(0,.33,0),poleM,0,0,0,g);M3(SPH(.015,8,6),poleM,0,.66,0,g);"
OLD_ARM = "M3(new THREE.CylinderGeometry(.008,.009,.27,6).rotateZ(Math.PI/2),poleM,.135,.6,0,g);"
OLD_BRACE = "const br=M3(new THREE.CylinderGeometry(.005,.005,.12,5),poleM,.05,.555,0,g);br.rotation.z=-.95;"
OLD_HEAD = "const hd=new THREE.Group();hd.position.set(.21,.6,.012);g.add(hd);"
OLD_PED = "const ph=new THREE.Group();ph.position.set(0,.36,.024);g.add(ph);"

HEAD = "DIR.forEach(([hx,hz],d)=>{if(!link(c,opp(d)))return;const lx=hz,lz=-hx,st=!link(c,d),"

POS = {
    1: HEAD + "fa=st?.41:.58,la=st?.45:.47,px=cx+hx*fa+lx*la,pz=cz+hz*fa+lz*la,a=ax(d);"
         "/* the pole stands on the far-left kerb past the crossing, off the carriageway, and the arm reaches over the lane; on the stem of a T (no road ahead) "
         "that corner is the plot across the street, so there it stands on the junction's own corner slab, .04 behind the kerb, clear of the shop front and its awning */",
    2: HEAD + "fa=st?.41:.58,la=st?.2:.47,px=cx+hx*fa+lx*la,pz=cz+hz*fa+lz*la,a=ax(d);"
         "/* the pole stands on the far-left kerb past the crossing, off the carriageway, and the arm reaches over the lane; on the stem of a T (no road ahead) "
         "it stands at the kerb of the footway straight ahead of the stem's lane, clear of the shop front and its awning, and carries the head on its face */",
    3: HEAD + "fa=st?-.47:.58,la=st?.58:.47,px=cx+hx*fa+lx*la,pz=cz+hz*fa+lz*la,a=ax(d);"
         "/* the pole stands on the far-left kerb past the crossing, off the carriageway, and the arm reaches over the lane; on the stem of a T (no road ahead) "
         "the head hangs from a second, longer arm on the near-left pole the through traffic's signal already stands on, so nothing stands in front of the shops across */",
}
POLE3 = "if(!st){" + OLD_POLE + "}"
ARM2 = "if(!st){" + OLD_ARM + OLD_BRACE.replace("const br=", "const br=") + "}else M3(new THREE.BoxGeometry(.03,.03,.03),poleM,0,.6,.012,g);"
ARM3 = "M3(new THREE.CylinderGeometry(.008,.009,st?.44:.27,6).rotateZ(Math.PI/2),poleM,st?.22:.135,.6,0,g);"
HEAD2 = "const hd=new THREE.Group();hd.position.set(st?0:.21,.6,st?.04:.012);g.add(hd);"
HEAD3 = "const hd=new THREE.Group();hd.position.set(st?.38:.21,.6,.012);g.add(hd);"
PED3 = "if(st)return;" + OLD_PED


def edits(variant):
    base = [OLD_POS, OLD_POLE, OLD_ARM, OLD_BRACE, OLD_HEAD, OLD_PED]
    if variant == 0:
        return [(o, o) for o in base]
    if variant == 1:
        return [(OLD_POS, POS[1])]
    if variant == 2:
        # arm and brace go together in one guarded block: the brace line keeps its own line
        return [(OLD_POS, POS[2]), (OLD_ARM, "if(!st)" + OLD_ARM + "else M3(new THREE.BoxGeometry(.03,.03,.03),poleM,0,.6,.012,g);"),
                (OLD_BRACE, "if(!st){" + OLD_BRACE + "}"), (OLD_HEAD, HEAD2)]
    if variant == 3:
        return [(OLD_POS, POS[3]), (OLD_POLE, POLE3), (OLD_ARM, ARM3), (OLD_HEAD, HEAD3), (OLD_PED, PED3)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', default='/home/user/name-town/index.html')
    p.add_argument('-o')
    a = p.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n0 = s.count('\n')
    bad = 0
    for o, _ in edits(0):
        c = s.count(o)
        print(f'{c}x {o[:70]!r}')
        bad |= c != 1
    if bad:
        sys.exit('anchor mismatch')
    if a.check:
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    if os.path.realpath(a.o).startswith('/home/user/name-town/'):
        sys.exit('refusing to write into /home/user/name-town')
    for o, n in edits(a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

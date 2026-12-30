#!/usr/bin/env python3
"""[wheelpick] 「観覧車だけど、押すのが少しむずいかも 空白の所を押している判定で観覧車と判定されないことがある」: the Ferris wheel is thin spokes and rims with wide
gaps, and a tap in a gap went through to what lies behind. The wheel carries an unseen disc over its face now (it draws nothing and casts no shadow). A tap
that passes through the disc and then lands on nothing, or on the ground (a street, a lawn, the sea: within 6 cm of its cell's ground), counts as on the wheel;
a building, a tree or anything else that stands behind the wheel is still tapped through its gaps.
--always: every tap through the disc is on the wheel, whatever stands behind it.
usage: fix_wheelpick.py (--check | -o OUT) --src IN [--always]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--always', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("wh.userData.gond=gond;anim.push(t=>{const a=t*.00022;",
      "wh.userData.gond=gond;{/* [wheelpick] an unseen disc over the wheel's face: a tap in a gap between the spokes finds the wheel (kindAt) */const pk=new THREE.Mesh(new THREE.CircleGeometry(Rp+.1,28),new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:THREE.DoubleSide}));pk.userData.wpick=1;wh.add(pk)}anim.push(t=>{const a=t*.00022;"),
     ("let best=null,land=0;for(const [s,k] of sp)", "let best=null,land=0,wp=null;for(const [s,k] of sp)"),
     ("if(!vis)continue;if(o.material&&(o.material.opacity<.05||o.material.visible===false))continue;\n        if(best&&best.d<i.distance)break;",
      "if(!vis)continue;if(o.material&&(o.material.opacity<.05||o.material.visible===false))continue;\n        if(best&&best.d<i.distance)break;\n"
      "        /* [wheelpick] through the wheel's unseen disc: kept, and taken as the tap if what lies behind is only the ground (or nothing) */\n"
      "        if(o.userData.wpick){if(!wp)wp=i;continue}\n"
      "        if(wp){const lp=world.worldToLocal(i.point.clone()),N=T.lay.N,ii=Math.floor(lp.x+N/2),jj=Math.floor(lp.z+N/2),c=T.lay.all.find(q=>q.i===ii&&q.j===jj);if(!c||lp.y<c.e*.3+.06){const hw=hitAt(T,wp,cx,cy);if(hw){hw.i=wp;return hw}}wp=null}"),
     ("const h=hitAt(T,i,cx,cy);if(h===undefined)continue;if(!h)return null;land=1;h.i=i;return h}\n      if(best)return best;",
      "const h=hitAt(T,i,cx,cy);if(h===undefined)continue;if(!h)return null;land=1;h.i=i;return h}\n      if(wp){const hw=hitAt(T,wp,cx,cy);if(hw){hw.i=wp;return hw}}\n      if(best)return best;")]
if a.always:
    E[2] = (E[2][0], E[2][0] + "\n        /* [wheelpick] the wheel's unseen disc is the wheel */")
    E[1:2] = []
    E.pop()
    E[0] = (E[0][0], E[0][1].replace('pk.userData.wpick=1;', '').replace('(kindAt)', '(every tap through it is on the wheel)'))
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

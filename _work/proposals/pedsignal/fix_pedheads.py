#!/usr/bin/env python3
"""[pedheads] the pedestrian signal heads follow the Japanese layout (user, 12/31: "the pedestrian signal faces the wrong way";
"pedestrian signals are at both ends of a zebra crossing, aren't they?").
Before: every signal pole carried exactly one pedestrian head, facing back along its own street, whether or not a crossing ended
there; no head looked along a crossing, and at the top of a T a head showed its lamps to a pavement that just runs on.
Now every zebra crossing of a signalled junction has a head at each of its two ends, each seen from the opposite kerb, facing square
along the crossing, and showing the phase the walkers use for that crossing (people cross a street while its cars wait):
 - where a signal pole stands at the crossing's end (the left end, seen from the junction, of a street that cars also enter from
   opposite) the head hangs on that pole, 3.2 m up, held off it toward the road by two short arms (one above, one below), under the mast arm
 - at every other end a slim post of its own stands on the pavement right behind the end of the crossing, 1.1 m back from the kerb
   (about in line with the signal poles, behind the line people walk and clear of an umbrella on it), with the head on its top (its bottom 3 m up)
 - a pole whose street has no crossing at its foot (the stem of a T) carries no pedestrian head any more
 - one yellow push-button box on each pole or post that carries a head, on its side, where it was (2.3 m; fix_pedsignal_v2.py lowers it)
The head itself is built in one place (pedHead). No random draw is involved; cars, walkers and the zebras are untouched.
Replaces pedsignal/fix_pedturn.py (do not apply both).
  --out      (with --noposts) as on a real pole: one short arm sticks out of the pole toward the junction, square to the way the head
             faces, and the head hangs under its end, .03 clear of the pole, the pole on its left seen from the crossing; no push-button box
  --noposts  no stand-alone posts: a head only where a signal pole stands at the crossing's end, turned to face along the crossing
usage: fix_pedheads.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--noposts', action='store_true'); ap.add_argument('--out', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("const hoodG=new THREE.CylinderGeometry(.023,.023,.03,10,1,true,Math.PI/2,Math.PI).rotateX(Math.PI/2),",
      "/* [pedheads] pedHead: one pedestrian head in parent p (a pole's or a post's group) at x,y,z, turned rotY about the upright (0: it faces p's +z), its lamps (red over green) showing axis pa's walk phase; armG: the two arms that hold a head off a pole, behind it; postG: a post for a head where no pole stands */\n"
      "        const phG=new THREE.BoxGeometry(.042,.088,.028),lampG=new THREE.BoxGeometry(.03,.034,.004),armG=BGU.mergeGeometries([.03,-.03].map(v=>new THREE.BoxGeometry(.012,.008,.017).translate(0,v,-.0225))),btnG=new THREE.BoxGeometry(.03,.045,.022),postG=new THREE.CylinderGeometry(.008,.01,.3,6).translate(0,.15,0),\n"
      "          pedHead=(p,x,y,z,rotY,pa)=>{const ph=new THREE.Group();ph.position.set(x,y,z);ph.rotation.y=rotY;p.add(ph);M3(phG,bodyM,0,0,0,ph);[['r',.021],['g',-.021]].forEach(([k,yy])=>M3(lampG,LMAT['p'+pa+k],0,yy,.015,ph));return ph},\n"
      "          hoodG=new THREE.CylinderGeometry(.023,.023,.03,10,1,true,Math.PI/2,Math.PI).rotateX(Math.PI/2),"),
     ("DIR.forEach(([hx,hz],d)=>{if(!link(c,opp(d)))return;const lx=hz,lz=-hx,st=!link(c,d),fa=",
      "DIR.forEach(([hx,hz],d)=>{const lx=hz,lz=-hx,st=!link(c,d),/* [pedheads] zb: a zebra lies across this street (.64 out from the junction's middle, kerbs .37 either side); pa: the phase its walkers use, the other axis's; hp: this street's signal pole stands at the zebra's left end and carries that end's head */zb=nb(c,d)?.t==='road',pa=ax(d)==='i'?'j':'i',hp=link(c,opp(d))&&!st;\n"
      "          /* [pedheads] the zebra's other ends: a post on the pavement .11 behind the kerb, square behind the zebra's end (.07 behind the line people walk, so that one with an umbrella or a parasol still passes: .05 clear up to .25), facing along the zebra, the head on its top and the push-button box on its side toward the junction */\n"
      "          if(zb)[1,-1].forEach(s=>{if(s>0&&hp)return;const q=new THREE.Group();q.position.set(cx+hx*.64+lx*s*.48,y+.035,cz+hz*.64+lz*s*.48);q.rotation.y=Math.atan2(-lx*s,-lz*s);world.add(q);q.userData.rvStill=1;q.userData.signal=1;\n"
      "            M3(postG,poleM,0,0,0,q);pedHead(q,0,.344,0,0,pa);M3(btnG,btnM,-s*.019,.23,0,q).rotation.y=Math.PI/2});\n"
      "          if(!link(c,opp(d)))return;const fa="),
     ("M3(hoodG,hoodM,x,0,.032,hd)});\n"
      "          const ph=new THREE.Group();ph.position.set(0,.36,.024);g.add(ph);\n"
      "          M3(new THREE.BoxGeometry(.042,.088,.028),bodyM,0,0,0,ph);\n"
      "          [['r',.021],['g',-.021]].forEach(([k,yy])=>M3(new THREE.BoxGeometry(.03,.034,.004),LMAT['p'+a+k],0,yy,.015,ph));\n"
      "          M3(new THREE.BoxGeometry(.03,.045,.022),btnM,0,-.13,0,ph)})})}",
      "M3(hoodG,hoodM,x,0,.032,hd)});\n"
      "          /* [pedheads] the pole at the zebra's left end: its head faces across the street (the pole's +x, the mast arm's side), held .037 off the pole by the two arms; the push-button box stays on the pole's side */\n"
      "          if(hp){M3(armG,poleM,0,0,0,pedHead(g,.037,.36,0,Math.PI/2,pa));M3(btnG,btnM,0,.23,.024,g)}})})}")]
if a.noposts:
    # the user, after seeing a real junction: "a second pedestrian signal clutters it - no need to put them": heads only on the signal poles
    cutp = lambda x, s0, e0: x[:x.index(s0)] + x[x.index(e0) + len(e0):]
    E[0] = (E[0][0], E[0][1].replace(",postG=new THREE.CylinderGeometry(.008,.01,.3,6).translate(0,.15,0)", "").replace("(a pole's or a post's group)", "(a pole's group)").replace("; postG: a post for a head where no pole stands", ""))
    E[1] = (E[1][0], cutp(E[1][1], "          /* [pedheads] the zebra's other ends:", "M3(btnG,btnM,-s*.019,.23,0,q).rotation.y=Math.PI/2});\n"))
    if 'postG' in E[0][1] + E[1][1]:
        sys.exit('noposts: postG left')
if a.out:
    if not a.noposts:
        sys.exit('--out goes with --noposts')
    def sub(x, old, new):
        if x.count(old) != 1:
            sys.exit('out: x%d %s' % (x.count(old), old[:50]))
        return x.replace(old, new)
    n = sub(E[0][1], "armG=BGU.mergeGeometries([.03,-.03].map(v=>new THREE.BoxGeometry(.012,.008,.017).translate(0,v,-.0225))),btnG=new THREE.BoxGeometry(.03,.045,.022)", "armG=BGU.mergeGeometries([new THREE.BoxGeometry(.064,.008,.01).translate(.022,.056,0),new THREE.BoxGeometry(.008,.009,.008).translate(0,.0485,0)])")
    E[0] = (E[0][0], sub(n, "armG: the two arms that hold a head off a pole, behind it", "armG: the arm out of the pole (it runs along the head's +x, the head's own right) and the hanger under its end that holds the head"))
    n = sub(E[-1][1], "pedHead(g,.037,.36,0,Math.PI/2,pa));M3(btnG,btnM,0,.23,.024,g)}", "pedHead(g,0,.36,.066,Math.PI/2,pa))}")
    E[-1] = (E[-1][0], sub(n, "held .037 off the pole by the two arms; the push-button box stays on the pole's side", "hung under the end of one arm that leaves the pole toward the junction (the pole's +z), .03 clear of the pole; no push-button box"))
    E.append((",\n        btnM=mat('#e8c33a');['r','g']", ";['r','g']"))
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

#!/usr/bin/env python3
"""fix_xingpad.py: level crossings (踏切) of the town's railway (main merge48, md5 3486402fa2f80081e8dd4966133ddde5).

  1. 「緑色である必要ない。歩道と同じ白色で合わせる」: the walkway over a crossing (the ramp from the pavement's top up to the panels beside the track,
     on both kerbs and both sides of the track) was green; it is now the pavement's own colour, so the pavement runs on in one piece up to the rails
     (one material with the pavement: the same snow on it in winter). The white 外側線 between it and the lane stays.
  2. 「4隅においてくれない？」: a warning post and a barrier on all four corners (was two, diagonally opposite). Each arm covers its own half of the road
     (the two new ones the outgoing lanes); all four lower and rise together and their lamps flash together; an arm with a car's body under it
     (one driving off the crossing under the outgoing arm) waits up until the car is clear (cars are 14 cm high, the arm 12 cm over the road).
     So that people can walk past them, each corner's post stands at the kerb's edge (.382 from the road's centre) with its lamps, indicator and
     crossbuck hung toward the road, and the barrier machine is a slim box at the pavement's outer edge (.488): people walk between the two.
     The lamp beam now spans just the two lamps (it no longer reaches out past the post over the pavement).
  3. 「人も踏切をわたるようにしたい」: walkers take the pavements over a crossing (both sides of the road) as a crossing of their own (k 'x', rc: the cell):
     they wait at the cell's edge, outside the barrier, while the crossing warns (and .7 s after, as the cars), and set out only if they can be past the
     far barrier's line 1.5 s before the train's nose is within .5 of the road's centre (the cell's edge). Feet follow the pavement, the ramp and the panels
     (never down the kerb); the walk bends round the post. Cars do not wait for them (they are not on the carriageway).

  python3 fix_xingpad.py [--check] [--src IN] [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be under /home/user/name-town."""
import argparse, os, sys

MAIN = '/home/user/name-town/'

OLD_UNITS = (
    "/* crossing barriers on both kerbs: black-and-yellow posts, a signal with two red lamps and an arm that lowers while the train is near */\n"
    "                [[-1,1],[1,-1]].forEach(([e,f])=>{/* posts beyond the pavement's grade (it meets the pavement .28 from the track); by a tunnel mouth the post stands at .39 and its lamps hang 4 cm to the road side, clear of the portal */"
    "const ts=R.end==='tunnel'&&c===R.cells[R.cells.length-1]?sg:0,px=lx+e*(e===ts?.39:.40),hx=px-(e===ts?e*.04:0),pz=TZ+f*.30;RFwarn(px,hx,pz,f,topY(c)-y+.035,lx);\n"
    "                  /* the barrier machine stands on its own beside the warning post (outboard on the pavement; by a tunnel mouth tucked close to the post), the arm on a hub on its front, clear of the lamps; raised it stands at 88.8 deg beside them; lowered it covers the pavement and the entering lane to the centre line */"
    "const yb=topY(c)-y+.035,uh=e===ts?.024:.072,mw=e===ts?.02:.03,Lr=(e===ts?.39:.40)+uh,mx=px+e*uh;B(mw,.1,.06,'#f3c623',mx,yb,pz+f*.015);B(mw,.012,.06,'#1d1f24',mx,yb+.1,pz+f*.015);"
    "const arm=new THREE.Group();arm.position.set(mx,yb+.085,pz+f*.054);arm.userData.up=1.55;g.add(arm);const am=(geo,cc,ax,ay,az)=>{const m=new THREE.Mesh(geo,mat(cc));m.position.set(ax,ay,az);m.castShadow=true;arm.add(m)};"
    "am(new THREE.CylinderGeometry(.009,.009,.012,14).rotateX(Math.PI/2),'#1d1f24',0,0,-f*.003);am(new THREE.BoxGeometry(e===ts?.012:.016,e===ts?.02:.024,.012),'#4a4d52',e*(e===ts?.004:.0165),e===ts?-.0185:-.014,0);")
NEW_UNITS = (
    "/* crossing barriers on all four corners (each side of the road, both sides of the track): black-and-yellow posts, a signal with two red lamps and an arm that lowers while the train is near, over its own half of the road */\n"
    "                [[-1,1],[1,-1],[1,1],[-1,-1]].forEach(([e,f])=>{/* [xingpad] posts beyond the pavement's grade (it meets the pavement .28 from the track), at the kerb's edge (.382; by a tunnel mouth .39), the lamps hung 5 cm to the road side: people walk on the pavement outboard of them */"
    "const ts=R.end==='tunnel'&&c===R.cells[R.cells.length-1]?sg:0,pu=e===ts?.39:.382,px=lx+e*pu,hx=px-e*.05,pz=TZ+f*.30;RFwarn(px,hx,pz,f,topY(c)-y+.035,lx);\n"
    "                  /* the barrier machine: a slim box on its own beside the warning post (at the pavement's outer edge, .488, so people pass between the two; by a tunnel mouth tucked close to the post), the arm on a hub on its front, clear of the lamps; raised it stands at 88.8 deg beside them; lowered it covers the pavement and its half of the road to the centre line */"
    "const yb=topY(c)-y+.035,uh=e===ts?.024:.106,Lr=pu+uh,mx=px+e*uh;B(.02,.1,.06,'#f3c623',mx,yb,pz+f*.015);B(.02,.012,.06,'#1d1f24',mx,yb+.1,pz+f*.015);"
    "const arm=new THREE.Group();arm.position.set(mx,yb+.085,pz+f*.054);arm.userData.up=1.55;g.add(arm);const am=(geo,cc,ax,ay,az)=>{const m=new THREE.Mesh(geo,mat(cc));m.position.set(ax,ay,az);m.castShadow=true;arm.add(m)};"
    "am(new THREE.CylinderGeometry(.009,.009,.012,14).rotateX(Math.PI/2),'#1d1f24',0,0,-f*.003);/* the arm's heel, behind the hub (raised, it hangs under the hub, clear of the pavement) */am(new THREE.BoxGeometry(.016,.016,.012),'#4a4d52',e*.006,0,0);")

R = [
    # 1. the walkway: the pavement's colour
    ("  /* [xing2] after Japanese crossings: the raised pavement stops where the deck's grade meets its top (wp, before the barrier line); from there people cross at road grade on a coloured\n"
     "     walkway, marked off from the lane by a white 外側線 that runs on across the panels;",
     "  /* [xing2] after Japanese crossings: the raised pavement stops where the deck's grade meets its top (wp, before the barrier line); from there people cross at road grade on a\n"
     "     walkway of the pavement's own colour ([xingpad]), marked off from the lane by a white 外側線 that runs on across the panels;"),
    ("const WLK='#6e9c72',LIN=", "const WLK=PAV,LIN="),
    # 2. the lamp beam spans the two lamps
    ("G(new THREE.BoxGeometry(.13+sx,.026,.012).translate(0,0,.017),K,mx,yb+.19);",
     "G(new THREE.BoxGeometry(.13,.026,.012).translate(0,0,.017),K,hx,yb+.19);"),
    # 2. four corners
    (OLD_UNITS, NEW_UNITS),
    # 2. an arm stays up while a car is under it (the cars, shared as the crossing deck's height is: window.__rf*)
    ("yield;{const CARS=[],DIR=", "yield;{const CARS=window.__rfC=[],DIR="),
    ("const RFend=(xe,sg)=>{",
     "/* [xingpad] whether a car's body is under barrier arm o of the crossing at lx (on the arm's side of the road's centre line, its middle within 22 cm of the arm's line) */\n"
     "const RFun=(o,lx)=>{const q=o.position.clone().applyMatrix4(g.matrix),m=new THREE.Vector3(lx,0,TZ).applyMatrix4(g.matrix),ax=Math.cos(face),az=-Math.sin(face),qa=(q.x-m.x)*ax+(q.z-m.z)*az,qn=(q.z-m.z)*ax-(q.x-m.x)*az;\n"
     "  return (window.__rfC||[]).some(c=>{if(!c.car.visible)return false;const ca=(c.p.x-m.x)*ax+(c.p.z-m.z)*az,cn=(c.p.z-m.z)*ax-(c.p.x-m.x)*az;return ca*qa>0&&Math.abs(ca)<.5&&Math.abs(cn-qn)<.22})};\n"
     "const RFend=(xe,sg)=>{"),
    ("xg.forEach(o=>{const X=XC.find(q=>q.lx===o.userData.lx);if(o.isGroup){const cl=!!(X&&X.cl);",
     "xg.forEach(o=>{const X=XC.find(q=>q.lx===o.userData.lx);if(o.isGroup){const cl=!!(X&&X.cl)&&!RFun(o,X.lx);"),
    # 3. how long until the train's nose is at the crossing cell's edge (for walkers; looked at up to 20 s ahead)
    ("X.c.xw=w||t-(X.tu??-1e9)<700;X.c.xta=ta;",
     "X.c.xw=w||t-(X.tu??-1e9)<700;X.c.xta=ta;/* [xingpad] for walkers */X.c.xpa=1e9;for(let k=0;k<=200;k++)if(Math.abs(xAt(t+k*100)-X.lx)<tHL+.5){X.c.xpa=k*100;break}"),
    # 3. the crossing's pavements as walks
    ("        /* no walk reaches the island's edge: it ends 6 cm short of it */",
     "        /* [xingpad] over a level crossing: its two pavements (o: outward, so the walk bends out round the post), crossed as a crossing of their own (rc) */\n"
     "        L.all.forEach(c=>{if(!(c.t==='road'&&c.rail)||c.dir==='x')return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,al=c.dir==='i';[-1,1].forEach(s=>SG.push({p:al?[x0-.5,z0+s*PL]:[x0+s*PL,z0-.5],q:al?[x0+.5,z0+s*PL]:[x0+s*PL,z0+.5],k:'x',o:al?[0,s]:[s,0],c,rc:c}))});\n"
     "        /* no walk reaches the island's edge: it ends 6 cm short of it */"),
    ("s.k==='p'?yp:undefined,RW,HD,s.k==='p'", "s.k==='p'||s.rc?yp:undefined,RW,HD,s.k==='p'"),
    # 3. setting out over a level crossing: not while it warns, and off the track 1.5 s before the train is at the cell
    ("xOK=(s,t,w)=>{const g=sig(s.ax,t%SC);",
     "xOK=(s,t,w)=>{if(s.rc)return !s.rc.xw&&s.rc.xpa>(.87+(w.G?(w.G.m.length-1)*w.G.gap:0))/w.v+1500;const g=sig(s.ax,t%SC);"),
    ("let xf=1;if(w.s.k==='x'){", "let xf=1;if(w.s.k==='x'&&!w.s.rc){"),
    ("return w.s.k==='x'&&!w.xw&&xHit(p,w.s)", "return w.s.k==='x'&&!w.s.rc&&!w.xw&&xHit(p,w.s)"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN + 'index.html')
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    bad = [(o[:70], t.count(o)) for o, _ in R if t.count(o) != 1]
    if bad:
        sys.exit('anchors not exactly once: %r' % bad)
    for o, n in R:
        t = t.replace(o, n)
    if a.check:
        print('ok: %d anchors' % len(R))
        return
    out = os.path.abspath(a.out or sys.exit('need -o OUT'))
    if out.startswith(MAIN) or out == MAIN.rstrip('/'):
        sys.exit('refusing to write under ' + MAIN)
    open(out, 'w', encoding='utf-8').write(t)
    print('wrote', out)


main()

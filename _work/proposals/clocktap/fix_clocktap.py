#!/usr/bin/env python3
"""[clocktap] the clock tower's tap reaction becomes a 鳩時計 (cuckoo/pigeon clock): above each of its four dials, on the slope of the blue roof, stands a little
white dormer with a blue gable, a white frame round a dark doorway and a blue door hinged at its left; a low-poly white-grey pigeon waits inside on a gold perch,
hidden while the door is shut. A tap opens the door over the dial nearest the viewer: the pigeon slides out, bows three times, slides back in, and the door shuts
(about 3.3 s). The hands do not move: they keep the time the town was born, as its card says. No sound, no text.
  --variant 1  鳩が出てくる (the only variant)
usage: fix_clocktap.py [--variant 1] [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)"""
import sys, os, argparse, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--src', default='/home/user/name-town/index.html')
ap.add_argument('-o', '--out', default=None)
ap.add_argument('--variant', type=int, default=1, choices=[1])
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
src = open(a.src, encoding='utf-8').read()

EDITS = [
 # the faces, and over each a dormer with the pigeon's door
 ("[[0,1,0],[1,0,Math.PI/2],[0,-1,Math.PI],[-1,0,-Math.PI/2]].forEach(([a,b,ry])=>{const m=new THREE.Mesh(new THREE.CircleGeometry(.21,40),fm);m.userData.clockFace=T.time;m.position.set(x+a*.315,c0+.26,z+b*.315);m.rotation.y=ry;world.add(m)});",
  "/* [clocktap] over each dial, on the roof's slope (h above the eaves, w out from the axis, u across), a 鳩時計's dormer: a white box with a blue gable, a white frame round a dark doorway\n"
  "           and a blue door hinged at its left (3 mm inside the frame, 2 mm off the dark back); the pigeon (drawn 1.4x, so it reads from afar) waits inside on a gold perch that reaches back into the doorway, hidden while the door is shut. Its parts stand apart\n"
  "           by at least 2 mm wherever two faces look the same way, so nothing fights */\n"
  "        const Y0=c0+.6,DB=mat('#3f86cf'),PG=mat('#8f98a4'),PM=[[new THREE.BoxGeometry(.036,.004,.08).translate(0,-.002,-.012),mat('#d9b35a')]],PB=[[SPH(.016,7,5).scale(1,.85,1.45).translate(0,.014,0),mat('#e8eaee')],\n"
  "          [SPH(.0105,7,5).translate(0,.033,.017),PG],[new THREE.ConeGeometry(.0035,.01,5).rotateX(Math.PI/2).translate(0,.032,.031),mat('#e3a33a')],[new THREE.BoxGeometry(.016,.004,.018).rotateX(-.35).translate(0,.016,-.027),PG]];\n"
  "        [[0,1,0],[1,0,Math.PI/2],[0,-1,Math.PI],[-1,0,-Math.PI/2]].forEach(([a,b,ry])=>{const m=new THREE.Mesh(new THREE.CircleGeometry(.21,40),fm);m.position.set(x+a*.315,c0+.26,z+b*.315);m.rotation.y=ry;world.add(m);\n"
  "          const P=(u,w)=>[x+u*Math.cos(ry)+w*Math.sin(ry),z-u*Math.sin(ry)+w*Math.cos(ry)],bx=(W,H,D,u,h,w,c)=>{const [X,Z]=P(u,w);box(W,H,D,X,Y0+h,Z,c,{},ry)};\n"
  "          bx(.12,.125,.08,0,.08,.27,'#f8f4ec');bx(.13,.035,.03,0,.175,.32,tr);bx(.13,.018,.03,0,.082,.32,tr);[-1,1].forEach(e=>bx(.03,.075,.03,e*.05,.1,.32,tr));bx(.072,.077,.018,0,.099,.309,'#2a2622');\n"
  "          {const [X,Z]=P(0,.2725);put(TR(new THREE.CylinderGeometry(.098,.098,.145,3).rotateX(-Math.PI/2).scale(1,.45,1),X,Y0+.225,Z,ry),'#3f86cf')}\n"
  "          const G=new THREE.Group(),d=new THREE.Group(),bi=new THREE.Group(),k=new THREE.Group(),ms=(L,p)=>L.forEach(([g,q])=>p.add(new THREE.Mesh(g,q)));G.position.set(x,Y0,z);G.rotation.y=ry;\n"
  "          d.position.set(-.03,.1025,.324);d.add(new THREE.Mesh(new THREE.BoxGeometry(.064,.07,.008).translate(.032,.035,0),DB));bi.position.set(0,.105,.27);bi.visible=false;ms(PM,bi);ms(PB,k);k.scale.setScalar(1.4);bi.add(k);G.add(d,bi);world.add(G);\n"
  "          m.userData.coo={d,b:bi,k}});"),
 ("    /* 時計台: the hands sweep once round the face, quickly, and the bell's chime spreads from the top */\n"
  "    function rxClock(F){const fm=F[0].material;\n"
  "      rxGo(fm,()=>{const m0=fm.map,e0=fm.emissiveMap,[h,mi]=clockNow(F[0].userData.clockFace),put=t=>{if(fm.map!==m0&&fm.map!==t)fm.map.dispose();fm.map=t;if(e0)fm.emissiveMap=t};\n"
  "        return {t0:0,last:-1,f(dt,n){const a=(n-this.t0)/1000,D=1.8,u=Math.min(1,a/D),d=Math.round(60*u*u*(3-2*u));if(a>=D){put(m0);return false}if(d!==this.last){this.last=d;put(d?clockTex(h,(mi+d)%60):m0)}return true},end(){put(m0)}}},\n"
  "        (e,n)=>{if(!e.t0||n-e.t0>1800){e.t0=n;e.last=-1}});rxChime(F[0].parent===world?{getWorldPosition:v=>v.copy(F.reduce((s,f)=>s.add(f.getWorldPosition(rxV())),rxV()).multiplyScalar(1/F.length))}:F[0],.5,3,.55)}\n",
  "    /* 時計台 (as a 鳩時計): the little door over the dial nearest the viewer swings open, the pigeon slides out on its perch, bows three times, slides back in and the door shuts;\n"
  "       the hands keep the time the town was born. A tap while it is out is let be */\n"
  "    function rxClock(F){const c=rxWL(camera.position),{d,b,k}=F.reduce((p,f)=>rxWP(f).distanceTo(c)<rxWP(p).distanceTo(c)?f:p).userData.coo;\n"
  "      rxGo(d,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,o=rxSm(0,.4,a)*(1-rxSm(2.9,3.3,a)),s=rxSm(.3,.8,a)*(1-rxSm(2.35,2.85,a));\n"
  "          d.rotation.y=-Math.PI/2*o;b.visible=o>.05;b.position.z=.27+.105*s;k.rotation.x=a>.9&&a<2.25?.55*Math.sin(Math.PI*(a-.9)/.45)**2:0;return a<3.3},\n"
  "        end(){d.rotation.y=0;b.visible=false;b.position.z=.27;k.rotation.x=0}}),(e,n)=>{if(!e.t0)e.t0=n})}\n"),
 ("if(o.userData.clockFace!==undefined){", "if(o.userData.coo){"),
]

def apply(s):
    for old, new in EDITS:
        n = s.count(old)
        if n != 1:
            sys.exit('anchor count %d: %s' % (n, old[:90]))
        s = s.replace(old, new)
    return s

if a.check:
    apply(src)
    print('ok: all %d anchors found once in %s (md5 %s)' % (len(EDITS), a.src, hashlib.md5(src.encode('utf-8')).hexdigest()))
    sys.exit(0)
out = os.path.abspath(a.out or os.path.join(HERE, 'out_v1.html'))
if out.startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(apply(src))
print('wrote', out)

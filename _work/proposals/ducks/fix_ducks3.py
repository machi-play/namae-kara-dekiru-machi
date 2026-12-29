#!/usr/bin/env python3
"""Petting-farm / zoo duck pond: cute toy-like ducks (user: 「ちょっとリアルすぎて可愛くない」 about fix_ducks2's Pekin duck).
The motion is fix_ducks2's 案1 (each duck paddles on its own to a spot inside the pond, turning toward it gradually, rests
a few seconds, now and then dips its bill into the water or turns its head back to preen; ducks never pass through each
other); only the shape changes, in the town's own low-poly toy style (plain spheres and capsules, the app's part() material).
A duck's origin is on the water (the pond's top, y .075); about a third of the body is under it, as with fix_ducks2.
  A: rubber-duck style: a round chubby body with a little upturned tail point, a big round head (about half the body),
     a short wide bill, small dot eyes; white, so it still reads as a farm duck
  B: chick-like: almost two balls, a tiny bill, a tiny tail tuft, no neck to speak of
  C: picture-book: fix_ducks2's silhouette made simple: a rounder body with a small upturned tail, a short neck, a bigger
     head, a flat bill, no wing shapes
Tap card: a duck is found by its tag (userData.duck) instead of the old cone bill, and the cards no longer say the ducks
go round and round.
usage: fix_ducks3.py --variant A|B|C --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

A_SHAPE = ("const dk=[];for(let q=0;q<3;q++){const d=new THREE.Group();d.position.set(.45+q*.08,.075,.45+q*.05);g.add(d);"
           "part(d,SPH(.02,8,6).scale(1.3,.8,1),'#ffffff',0,.01,0);part(d,SPH(.012,8,6),'#ffffff',.02,.03,0);"
           "part(d,new THREE.ConeGeometry(.005,.015,5).rotateZ(-Math.PI/2),'#ff9f1c',.035,.03,0);dk.push(d)}")
A_MOTION = "anim.push(t=>dk.forEach((d,q)=>{const a=t*.0004+q*2.1;d.position.x=.52+Math.cos(a)*.13;d.position.z=.5+Math.sin(a)*.1;d.rotation.y=-a}))}"

# Per variant: a comment, then JS that builds one duck into group d. The head, bill and eyes go in group nk, which pivots at
# the base of the head (the motion nods it down to the water or turns it back over the body).
# dkEye(nk,r,x,y): two small black dots on a head of radius r centred at (x, y), half sunk into it, toward the front and sides.
SHAPES = {
    'A': ("white rubber-duck style: a round chubby body with a small upturned tail point, a big round head sitting right on it,"
          " a short wide orange bill and small dot eyes",
          "part(d,SPH(.024).scale(1.25,.85,1),W,0,.006,0);part(d,SPH(.012).scale(1.3,.7,.85),W,-.025,.017,0).rotation.z=-.6;"
          "nk.position.set(.01,.018,0);part(nk,SPH(.017),W,.004,.019,0);part(nk,SPH(.0085).scale(1.15,.45,1.2),O,.02,.016,0);dkEye(nk,.017,.004,.019);"),
    'B': ("chick-like: almost two balls, a tiny bill, a tiny tail tuft and no neck",
          "part(d,SPH(.025).scale(1.08,.9,1),W,0,.007,0);part(d,SPH(.0065).scale(1.4,.7,.8),W,-.026,.02,0).rotation.z=-.7;"
          "nk.position.set(.01,.022,0);part(nk,SPH(.0185),W,.003,.017,0);part(nk,SPH(.0055).scale(1.2,.5,1.1),O,.022,.014,0);dkEye(nk,.0185,.003,.017);"),
    'C': ("picture-book style: a rounder body with a small upturned tail, a short neck, a big head, a flat bill and no wing shapes",
          "part(d,SPH(.024).scale(1.45,.8,.95),W,0,.005,0);part(d,SPH(.011).scale(1.4,.6,.8),W,-.033,.015,0).rotation.z=-.7;"
          "nk.position.set(.021,.016,0);part(nk,new THREE.CapsuleGeometry(.0085,.012,4,12),W,.002,.009,0).rotation.z=-.2;"
          "part(nk,SPH(.0145),W,.006,.027,0);part(nk,SPH(.0075).scale(1.55,.42,1.05),O,.022,.024,0).rotation.z=-.08;dkEye(nk,.0145,.006,.027);"),
}
# Per variant: [nod down (rad), preen turn (rad), preen tilt (rad)]: how far the head goes, so a big head stays clear of the body and the water
POSE = {'A': (1.15, 2.3, .6), 'B': (1.3, 2.2, .65), 'C': (1.15, 2.3, .6)}


def B_SHAPE(v):
    note, body = SHAPES[v]
    return ("/* [ducks] cute white farm ducks (アヒル) in the town's toy style: %s. A duck's origin is on the water (the pond's top, y .075):"
            " about a third of the body is under it */"
            "const W='#fbfaf5',O='#f39a2e',dkEye=(nk,r,x,y)=>[-1,1].forEach(e=>part(nk,SPH(.0021,8,6),'#1b1b1b',x+r*.55,y+r*.36,e*r*.75)),dk=[];"
            "for(let q=0;q<3;q++){const d=new THREE.Group();d.position.set(.4+q*.12,.075,.42+q*.09);g.add(d);const nk=new THREE.Group();d.add(nk);"
            "%sd.userData.duck=1;d.userData.nk=nk;dk.push(d)}") % (note, body)


def B_MOTION(v):
    nod, turn, tilt = POSE[v]
    return (
        "/* [ducks] each duck paddles on its own: to a spot inside the pond (clear of the others; a duck about to bump another picks a new spot instead), turning toward it as it goes, then rests a while"
        " and picks another; resting, it now and then dips its bill into the water or turns its head back to preen */"
        "const st=dk.map((d,q)=>({x:d.position.x,z:d.position.z,h:q*2.1,tx:0,tz:0,w:q*1.3,lt:0,k:0,av:0,sp:0})),"
        "pick=s=>{for(let n=0;n<12;n++){const a=Math.random()*6.283,r=Math.sqrt(Math.random())*.14;s.tx=.52+Math.cos(a)*r;s.tz=.5+Math.sin(a)*r*.8;"
        "if(st.every(o=>o===s||Math.hypot(o.tx-s.tx,o.tz-s.tz)>.12&&Math.hypot(o.x-s.tx,o.z-s.tz)>.1))break}};st.forEach(pick);"
        "anim.push(t=>dk.forEach((d,q)=>{const s=st[q],dt=s.lt?Math.min(.1,(t-s.lt)/1000):0;s.lt=t;"
        "/* turning and speed both ease: the turn rate builds up and dies away (a capped, eased yaw rate), so a duck swings round in a smooth arc instead of snapping to its new course */"
        "let vt=0,at=0;if(s.w>0)s.w-=dt;else{const dx=s.tx-s.x,dz=s.tz-s.z,dl=Math.hypot(dx,dz);if(dl<.008){pick(s);s.w=3*(.5+Math.random())}"
        "else{const dh=((Math.atan2(-dz,dx)-s.h+Math.PI)%%6.283+6.283)%%6.283-Math.PI,cx=Math.cos(s.h),cz=-Math.sin(s.h);at=Math.max(-.7,Math.min(.7,dh*1.4));"
        "if(st.some(o=>o!==s&&Math.hypot(o.x-s.x,o.z-s.z)<.11&&(o.x-s.x)*cx+(o.z-s.z)*cz>0))pick(s);else vt=.022*Math.max(.15,Math.cos(dh))*Math.min(1,dl/.03)}}"
        "s.av+=(at-s.av)*Math.min(1,dt*1.6);s.h+=s.av*dt;s.sp+=(vt-s.sp)*Math.min(1,dt*1.2);s.x+=Math.cos(s.h)*s.sp*dt;s.z-=Math.sin(s.h)*s.sp*dt;"
        "st.forEach(o=>{if(o===s)return;const ex=s.x-o.x,ez=s.z-o.z,l=Math.hypot(ex,ez);if(l>0&&l<.095){const m=Math.min(.02,(.095-l)*dt*4)/l;s.x+=ex*m;s.z+=ez*m}});"
        "{const ex=(s.x-.52)/.18,ez=(s.z-.5)/.135,l=Math.hypot(ex,ez);if(l>1){s.x=.52+ex/l*.18;s.z=.5+ez/l*.135}}"
        "const b=s.w>0?Math.max(0,Math.sin(t*.0011+q*2.3))**3:0;s.k+=(b-s.k)*Math.min(1,dt*3);const nk=d.userData.nk;"
        "if(q%%2)nk.rotation.set(0,%s*s.k,-%s*s.k);else nk.rotation.set(0,0,-%s*s.k);"
        "d.position.set(s.x,.075+Math.sin(t*.0025+q*2)*.0012,s.z);d.rotation.y=s.h}))}") % (turn, tilt, nod)


# the tap card (callout): a duck is known by its tag rather than by the old cone bill, and the cards no longer say the ducks go round and round
TAP = [
    ("return n.ConeGeometry?['an_duck',A]:", "return A.userData.duck?['an_duck',A]:"),
    ("const D=top.children.filter(o=>o.isGroup&&o.children.length<=4&&o.children.some(m=>m.geometry&&m.geometry.type==='ConeGeometry')&&o.position.y<.12);",
     "const D=top.children.filter(o=>o.userData.duck);"),
]
CARD = [("'池のなかを、くるくるとまわるように泳いでいます。'", "'池のあちこちへのんびり泳いでは、ひと休み。ときどき水にくちばしを入れたり、羽をつくろったりしています。'"),
        ("'赤い大きな納屋があって、池ではアヒルがくるくると泳いでいます。'", "'赤い大きな納屋があって、池ではアヒルがのんびり泳いでいます。'")]


def apply(t, v):
    R = [(A_SHAPE, B_SHAPE(v)), (A_MOTION, B_MOTION(v))] + TAP + CARD
    for a, _ in R:
        if t.count(a) != 1:
            sys.exit('anchor x%d: %s' % (t.count(a), a[:60]))
    for a, b in R:
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', default='A', choices=sorted(SHAPES))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        [apply(t, v) for v in SHAPES]
        print('check ok')
        sys.exit()
    if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing: give -o, never the main file')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)

#!/usr/bin/env python3
"""Petting-farm / zoo duck pond: new ducks (user: 「こいつを変えたいって言わなかったっけ」) that also stop circling the rim
together like a carousel (later_list 273).
Shape (both variants): white farm ducks (アヒル, after the white Pekin / 合鴨): a boat-shaped body sitting low in the water with
the tail tip raised, folded wings, an S-curved neck into a rounded head, small dark eyes and a broad flat orange bill.
About half a sheep long. The group's origin is on the water surface (top of the pond disc, y .075); about a third of the
body is below it.
Motion (from fix_ducks.py): each duck paddles on its own to a spot inside the pond, turning toward it gradually and slowing
while it turns, rests, then picks another spot. Spots stay clear of the other ducks, a duck about to bump another turns off to a new spot, and ducks that
drift close are eased apart, so they never pass through each other. While resting a duck now and then dips its bill into the water or turns its
head back to preen.
  v1: unhurried paddling with short rests (a few seconds), like ducks on a park pond in the daytime
  v2: slower, with long rests, mostly floating in place (like ducks loafing on still water)
Tap card: a duck is found by its tag (userData.duck) instead of the old cone bill, so tapping still names it and the
ducks still swim away from the touch; the duck and farm cards no longer say the ducks go round and round.
usage: fix_ducks2.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

A_SHAPE = ("const dk=[];for(let q=0;q<3;q++){const d=new THREE.Group();d.position.set(.45+q*.08,.075,.45+q*.05);g.add(d);"
           "part(d,SPH(.02,8,6).scale(1.3,.8,1),'#ffffff',0,.01,0);part(d,SPH(.012,8,6),'#ffffff',.02,.03,0);"
           "part(d,new THREE.ConeGeometry(.005,.015,5).rotateZ(-Math.PI/2),'#ff9f1c',.035,.03,0);dk.push(d)}")
A_MOTION = "anim.push(t=>dk.forEach((d,q)=>{const a=t*.0004+q*2.1;d.position.x=.52+Math.cos(a)*.13;d.position.z=.5+Math.sin(a)*.1;d.rotation.y=-a}))}"

# a unit sphere bent into a shape: f(x,y,z) -> [x,y,z]; seams welded so the normals stay smooth
B_SHAPE = (
    "/* [ducks] white farm ducks (アヒル, after the white Pekin): a boat-shaped body sitting low with the tail tip raised, folded wings,"
    " an S-curved neck into a rounded head, small dark eyes and a broad flat orange bill; about half a sheep long."
    " A duck's origin is on the water (the pond's top, y .075): about a third of the body is under it */"
    "const bend=f=>{let b=SPH(1,24,16);b.deleteAttribute('normal');b.deleteAttribute('uv');b=BGU.mergeVertices(b);const p=b.attributes.position;"
    "for(let i=0;i<p.count;i++)p.setXYZ(i,...f(p.getX(i),p.getY(i),p.getZ(i)));b.computeVertexNormals();return b},"
    "dkBody=bend((x,y,z)=>{const r=Math.max(0,-x),f=Math.max(0,x),u=Math.max(0,r-.3);"
    "return [x*.037,(y<0?y*.8:y*(1-.3*r))*.017+2.4*u*u*.017*(1+.25*y)+.003,z*(1-.5*r*r)*(1-.15*f*f)*.021]}),"
    "dkWing=bend((x,y,z)=>{const r=Math.max(0,-x);return [x*.022,y*.0065*(1-.35*r)+.006*r*r,z*.004*(1-.3*r)]}),"
    "dkNeck=new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,0,0],[.006,.012,0],[.006,.022,0],[.01,.03,0]].map(v=>new THREE.Vector3(...v))),24,.0082,12),"
    "dk=[];"
    "for(let q=0;q<3;q++){const d=new THREE.Group();d.position.set(.4+q*.12,.075,.42+q*.09);g.add(d);"
    "part(d,dkBody,'#fbfaf5',0,0,0);[-1,1].forEach(e=>{const w=part(d,dkWing,'#ece7dc',-.006,.0128,e*.0125);w.rotation.set(-e*.38,-e*.22,-.1)});"
    "const nk=new THREE.Group();nk.position.set(.024,.012,0);d.add(nk);part(nk,dkNeck,'#fbfaf5',0,0,0);part(nk,SPH(.0115).scale(1.5,.8,1.15),'#fbfaf5',-.004,-.003,0);"
    "part(nk,SPH(.011).scale(1.22,1,.92),'#fbfaf5',.013,.036,0);"
    "part(nk,SPH(.008).scale(1.6,.36,.95),'#f39a2e',.0285,.0328,0).rotation.z=-.12;"
    "[-1,1].forEach(e=>part(nk,SPH(.0015,8,6),'#1b1b1b',.0195,.0394,e*.008));"
    "d.userData.duck=1;d.userData.nk=nk;dk.push(d)}")


def B_MOTION(spd, rest):
    return (
        "/* [ducks] each duck paddles on its own: to a spot inside the pond (clear of the others; a duck about to bump another picks a new spot instead), turning toward it as it goes, then rests a while"
        " and picks another; resting, it now and then dips its bill into the water or turns its head back to preen */"
        "const st=dk.map((d,q)=>({x:d.position.x,z:d.position.z,h:q*2.1,tx:0,tz:0,w:q*1.3,lt:0,k:0})),"
        "pick=s=>{for(let n=0;n<12;n++){const a=Math.random()*6.283,r=Math.sqrt(Math.random())*.14;s.tx=.52+Math.cos(a)*r;s.tz=.5+Math.sin(a)*r*.8;"
        "if(st.every(o=>o===s||Math.hypot(o.tx-s.tx,o.tz-s.tz)>.12&&Math.hypot(o.x-s.tx,o.z-s.tz)>.1))break}};st.forEach(pick);"
        "anim.push(t=>dk.forEach((d,q)=>{const s=st[q],dt=s.lt?Math.min(.1,(t-s.lt)/1000):0;s.lt=t;"
        "if(s.w>0)s.w-=dt;else{const dx=s.tx-s.x,dz=s.tz-s.z;if(Math.hypot(dx,dz)<.008){pick(s);s.w=%s*(.5+Math.random())}"
        "else{const dh=((Math.atan2(-dz,dx)-s.h+Math.PI)%%6.283+6.283)%%6.283-Math.PI;s.h+=dh*Math.min(1,dt*1.2);const v=%s*Math.max(0,Math.cos(dh)),cx=Math.cos(s.h),cz=-Math.sin(s.h);if(st.some(o=>o!==s&&Math.hypot(o.x-s.x,o.z-s.z)<.11&&(o.x-s.x)*cx+(o.z-s.z)*cz>0))pick(s);else{s.x+=cx*v*dt;s.z+=cz*v*dt}}}"
        "st.forEach(o=>{if(o===s)return;const ex=s.x-o.x,ez=s.z-o.z,l=Math.hypot(ex,ez);if(l>0&&l<.095){const m=Math.min(.02,(.095-l)*dt*4)/l;s.x+=ex*m;s.z+=ez*m}});"
        "{const ex=(s.x-.52)/.18,ez=(s.z-.5)/.135,l=Math.hypot(ex,ez);if(l>1){s.x=.52+ex/l*.18;s.z=.5+ez/l*.135}}"
        "const b=s.w>0?Math.max(0,Math.sin(t*.0011+q*2.3))**3:0;s.k+=(b-s.k)*Math.min(1,dt*3);const nk=d.userData.nk;"
        "if(q%%2)nk.rotation.set(0,2.4*s.k,-.55*s.k);else nk.rotation.set(0,0,-1.15*s.k);"
        "d.position.set(s.x,.075+Math.sin(t*.0025+q*2)*.0012,s.z);d.rotation.y=s.h}))}") % (rest, spd)


V = {1: (.022, 3), 2: (.013, 8)}

# the tap card (callout): a duck is now known by its tag rather than by the old cone bill, and the cards no longer say the ducks go round and round
TAP = [
    ("return n.ConeGeometry?['an_duck',A]:", "return A.userData.duck?['an_duck',A]:"),
    ("const D=top.children.filter(o=>o.isGroup&&o.children.length<=4&&o.children.some(m=>m.geometry&&m.geometry.type==='ConeGeometry')&&o.position.y<.12);",
     "const D=top.children.filter(o=>o.userData.duck);"),
]
CARD = {1: [("'池のなかを、くるくるとまわるように泳いでいます。'", "'池のあちこちへのんびり泳いでは、ひと休み。ときどき水にくちばしを入れたり、羽をつくろったりしています。'"),
            ("'赤い大きな納屋があって、池ではアヒルがくるくると泳いでいます。'", "'赤い大きな納屋があって、池ではアヒルがのんびり泳いでいます。'")],
        2: [("'池のなかを、くるくるとまわるように泳いでいます。'", "'池にぷかぷか浮かんで、ときどきゆっくり泳ぎます。水にくちばしを入れたり、羽をつくろったりもしています。'"),
            ("'赤い大きな納屋があって、池ではアヒルがくるくると泳いでいます。'", "'赤い大きな納屋があって、池ではアヒルがぷかぷか浮かんでいます。'")]}


def apply(t, v):
    R = [(A_SHAPE, B_SHAPE), (A_MOTION, B_MOTION(*V[v]))] + TAP + CARD[v]
    for a, _ in R:
        if t.count(a) != 1:
            sys.exit('anchor x%d: %s' % (t.count(a), a[:60]))
    for a, b in R:
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', type=int, default=1, choices=[1, 2])
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        [apply(t, v) for v in V]
        print('check ok')
        sys.exit()
    if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing: give -o, never the main file')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)

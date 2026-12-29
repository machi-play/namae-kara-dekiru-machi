#!/usr/bin/env python3
"""bridgelamp: the lamp on the bridge's newel posts (親柱, the diagonal pair of corners), in the bridge builder.
Today it is a thin dark stick, a cream box (#efe7d4) and a dark four-sided cap; in winter the snow shader whitens the cap, so it reads as a
white block on a stick, not as a lamp.
Here it is built after a real bridge lantern:
  * the ironwork (post on a base with a collar, a dark frame round the glass: corner bars and rims, a thin eave, the roof and a finial)
    is one mesh of its own, placed at the lamp, marked to keep no snow (as the lighthouse's lantern roof: the lamp's warmth), so frame,
    eave and roof stay dark in every season; in winter a thin cap of snow lies on the roof's upper part only;
  * the glass is a warm amber by day (no longer white on white); lit at dusk and night as before, its glow and the light pool unchanged.
In a two-person town the mesh goes with the bridge (the existing rvBr marking of the bridge cell's meshes); elsewhere it stays still in the
reveal, as the newel does (rvStill).
  variant 1 和風の灯具: a square 行灯-type lantern (Japanese stone bridges' newel lanterns): square post, straight glass with a middle rail,
            a wide low hipped roof and a 宝珠 on top.
  variant 2 洋風の灯具: a gas-lamp lantern (old European stone bridges; Yokohama / Kobe gas-lamp type): round post with base and collar,
            a funnel under a glass that widens upward, a steeper roof with a ball and spike, dark green iron.

  --variant N  1 (default) or 2      --check  verify every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read   -o DST   where to write (never into the main app's folder)"""
import sys, os

MAIN_DIR = '/home/user/name-town'

OLD = """              if(N.lamp&&s*e>0){/* a lamp on the newel, on the diagonal pair of corners */const [x,z]=P(u,nC),y=f(u)+N.h+(N.cap?.02:0);
                cyl(.008,.012,N.lamp,6,x,y,z,'#3b404b');put(TR(new THREE.BoxGeometry(.05,.06,.05),x,y+N.lamp+.03,z),lit?winLit:'#efe7d4',lit?emis:{});cone(.04,.03,4,x,y+N.lamp+.06,z,'#3b404b',{},Math.PI/4);"""

HEAD = """              if(N.lamp&&s*e>0){/* a lamp on the newel, on the diagonal pair of corners. [bridgelamp] %s
                   Its ironwork (post, base, collar, the frame round the glass, eave, roof, finial) is one mesh of its own at the lamp, marked to keep no snow (the lamp's warmth, as the lighthouse's lantern roof),
                   so it stays dark in every season; in winter a thin cap of snow lies on the roof's upper part only (its foot on the roof, a little steeper). The glass is warm amber by day; the light sits at its middle */
                const [x,z]=P(u,nC),y=f(u)+N.h+(N.cap?.02:0),h=N.lamp,I=[],iw=(g,y0)=>I.push(clean(g.translate(0,y0,0))),q=Math.PI/4;"""

TAIL = """
                const m=new THREE.Mesh(BGU.mergeGeometries(I),mat('%s'));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;m.userData.nosnow=1;if(!T.two)m.userData.rvStill=1;world.add(m);
                put(%s,lit?winLit:'%s',lit?emis:{});if(winter)cone(%s,x,y+h+%s,z,'#eef2f6',{},q);"""

V = {
    1: HEAD % "after the square 行灯-type lanterns on the newels of Japanese stone bridges: a square post on a base plate, a collar under the lantern; straight glass between corner bars and rims at the foot, the middle and the head; a wide low hipped roof over a thin eave, a 宝珠 on top." + """
                const bx=(w,y0,y1)=>iw(new THREE.BoxGeometry(w,y1-y0,w),(y0+y1)/2);bx(.036,0,.01);bx(.016,.01,h);bx(.028,h-.008,h);bx(.064,h,h+.007);bx(.064,h+.028,h+.032);bx(.064,h+.053,h+.06);bx(.09,h+.06,h+.066);
                [-1,1].forEach(a=>[-1,1].forEach(b=>iw(new THREE.BoxGeometry(.008,.046,.008).translate(a*.025,0,b*.025),h+.03)));iw(new THREE.ConeGeometry(.0622,.026,4).rotateY(q),h+.079);iw(SPH(.009,8,6),h+.098);iw(new THREE.ConeGeometry(.004,.012,6),h+.11);"""
        + TAIL % ('#2e3138', "TR(new THREE.BoxGeometry(.05,.05,.05),x,y+h+.03,z)", '#e6c682', '.0396,.0215,4', '.0755'),
    2: HEAD % "after the gas-lamp lanterns of old European stone bridges (and the gas-lamp street lights of Yokohama and Kobe): a round post on a base with a collar, a funnel under the lantern; glass widening upward between slanting corner bars, rims at the foot and the head; a steeper roof over a thin eave, a ball and a spike on top, in dark green iron." + """
                const R=Math.SQRT2,sq=(a0,a1,y0,y1)=>iw(new THREE.CylinderGeometry(a1*R,a0*R,y1-y0,4).rotateY(q),(y0+y1)/2),rd=(r0,r1,y0,y1)=>iw(new THREE.CylinderGeometry(r1,r0,y1-y0,8),(y0+y1)/2),up=new THREE.Vector3(0,1,0);
                rd(.024,.02,0,.014);rd(.011,.008,.014,h-.012);rd(.014,.014,h-.04,h-.034);sq(.008,.022,h-.012,h);sq(.026,.026,h,h+.007);sq(.033,.033,h+.053,h+.06);sq(.041,.041,h+.06,h+.065);
                [-1,1].forEach(a=>[-1,1].forEach(b=>{const d=new THREE.Vector3(a*.0055,.046,b*.0055);iw(new THREE.BoxGeometry(.007,d.length(),.007).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(up,d.normalize())).translate(a*.025,0,b*.025),h+.03)}));
                iw(new THREE.ConeGeometry(.058,.036,4).rotateY(q),h+.083);iw(SPH(.007,8,6),h+.103);iw(new THREE.ConeGeometry(.003,.016,6),h+.114);"""
        + TAIL % ('#2c3a34', "TR(new THREE.CylinderGeometry(.028*Math.SQRT2,.022*Math.SQRT2,.05,4),x,y+h+.03,z,q)", '#e2c27f', '.0339,.0261,4', '.0799'),
}


def main(a):
    src = dst = None; var = 1; check = False; i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src: sys.exit('--src is required')
    if var not in V: sys.exit('--variant must be 1 or 2')
    t = open(src, encoding='utf-8').read()
    R = [(OLD, V[var])]
    bad = [(o[:90], t.count(o)) for o, _ in R if t.count(o) != 1]
    if bad:
        for o, c in bad: print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(R)); return
    if not dst: sys.exit('-o is required')
    rd, md = os.path.realpath(dst), os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep): sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    for o, n in R: t = t.replace(o, n)
    open(dst, 'w', encoding='utf-8').write(t); print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])

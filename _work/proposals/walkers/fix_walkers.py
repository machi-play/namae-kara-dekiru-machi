#!/usr/bin/env python3
"""fix_walkers.py (issue 492): two fixes to the town's walkers (main merge48, md5 3486402fa2f80081e8dd4966133ddde5).

  1. 「人が持っている傘の大きさが小さい」: the umbrellas are drawn at a real one's size beside the figure (its head and shoulders, not its height:
     the figure is chunky, a real-sized canopy for its height looked like a hat on a stick).
     - the umbrella of a snowy day (冬): a dome of 8 panels .2 across at scale 1 (was a cone .12 across), about twice the shoulders
       (ref. a 65 cm 長傘, 1.1 m across, over a 45 cm wide adult), its rim a little over the head; upright in the right hand,
       its shaft clear of the head.
     - the summer parasol (日傘): canopy .15 across (was .11), the lace frill with it; a little smaller than the umbrella, as a real one (85 cm).
     - 傘かしげ (ref. the Edo manner of tilting one's umbrella away from someone passing): a canopy leans away from anyone it would touch within the
       next half second (another canopy, each leaning half; a head or hat as high as its rim), easing in and out; never in toward its own head (the shaft passes in front of the face
       or behind the head instead), never more than .45 of its rim's height over the hand.
  2. 「人は海の行き止まりの所は一番海の近くまで行かずにここらへんで引き返す」: at a street that ends at the sea or a river (its barrier), walkers no longer
     go to the pavement's very end at the water: each slows to its own turning spot 12-22 cm short of the end (1.2-2.2 m: level with the barrier or a
     little before it, different each time), stands 1.5-3.5 s looking out to the water, then turns round and walks back (a line of schoolchildren
     turns there as a line). Other dead ends (a tunnel's mouth, a bridge's head) are as before.

  python3 fix_walkers.py [--check] [--src IN] [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be under /home/user/name-town."""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__)) + '/'
MAIN = '/home/user/name-town/'

R = [
    # 1. the umbrella of a snowy day: its size is set in the figure (below)
    ("umb:T.fx.has('snow')&&R()<.6?['#e9eef2','#d84a3a','#3d6fb0','#f2c94c'][Math.floor(R()*4)]:null,r:.06}",
     "umb:T.fx.has('snow')&&R()<.6?['#e9eef2','#d84a3a','#3d6fb0','#f2c94c'][Math.floor(R()*4)]:null}"),
    # 1. the parasol's canopy and frill (its shaft and crook as before)
    ("const N=8,R=.055,H=.026,PW=1.7,SG=.0035,SC=.05,Y0=.1575,\n              F=.009,",
     "const N=8,R=.075,H=.034,PW=1.7,SG=.0045,SC=.05,Y0=.165,\n              F=.011,"),
    # 1. both held in a group about the hand, so the canopy can lean
    ("""if(o.umb){g.userData.umb=1;arms[1].rotation.x=-.75;
              /* a summer parasol in the hand, leant back and out a little over the shoulder */
              if(o.par){const m=part(PAR(o.umb),PM,.03*sc,.08*sc,.03*sc);m.scale.setScalar(sc);m.rotation.set(-.18,0,-.08)}else
              {part(new THREE.CylinderGeometry(.0025*sc,.0025*sc,.2*sc,5),mat('#5b5f66'),.03*sc,.17*sc,.03*sc);part(new THREE.ConeGeometry(o.r*sc,.035*sc,10,1,true),mat(o.umb,{side:THREE.DoubleSide}),.03*sc,.255*sc,.03*sc)}}""",
     """if(o.umb){g.userData.umb=1;arms[1].rotation.x=-.75;
              /* [umbrella] held in the right hand (u turns about it), its canopy at a real one's size beside the figure: about twice its shoulders across.
                 ub: u, its resting lean (bx, bz), the canopy's radius r, its rim L up the shaft from the hand, and lo: its rim's lowest point over the feet */
              const u=new THREE.Group();u.position.set(.03*sc,.08*sc,.03*sc);g.add(u);
              /* a summer parasol (85 cm across), leant back and out a little over the shoulder */
              if(o.par){part(PAR(o.umb),PM,0,0,0,u).scale.setScalar(sc);g.userData.ub={u,bx:-.18,bz:-.08,r:.078*sc,L:.165*sc,lo:.22*sc}}else
              /* an umbrella (ref. a 65 cm 長傘, 1.1 m across): a dome of 8 panels (a sphere's cap, .2 across, .045 deep), its rim a little over the head, upright in the hand (its shaft clear of the head) */
              {part(new THREE.CylinderGeometry(.0025*sc,.0025*sc,.21*sc,5),mat('#5b5f66'),0,.095*sc,0,u);part(new THREE.SphereGeometry(.133*sc,8,4,0,2*Math.PI,0,.846),mat(o.umb,{side:THREE.DoubleSide}),0,.06*sc,0,u);g.userData.ub={u,bx:0,bz:0,r:.1*sc,L:.148*sc,lo:.228*sc}}
              u.rotation.set(g.userData.ub.bx,0,g.userData.ub.bz)}"""),
    # 1. 傘かしげ, in the pose; 2. looking out to the water does not tip the figure back (as looking up at a cherry does)
    ("w.g.rotation.x=w.pz>0&&w.lk!==undefined?-.12:0;};",
     """w.g.rotation.x=w.pz>0&&w.lk!==undefined&&!w.ls?-.12:0;
            /* [umbrella] 傘かしげ (ref. the Edo manner of tilting one's umbrella away from someone passing): the canopy leans away from anyone it would touch within the next
               half second (another's canopy: each leans half; a head or a hat as high as its rim) and from the town's things at its height (cn, below), easing in and out over a quarter second, at most .45 of its rim's height over the hand */
            const ub=w.g.userData.ub;if(ub){const yc=Math.cos(w.yaw),ys=Math.sin(w.yaw),q=cn(w.x+.03*w.sc*(yc+ys),w.y,w.z+.03*w.sc*(yc-ys));let ax=0,az=0;for(let a=0;a<8;a++){const c=-Math.cos(a*Math.PI/4),n=-Math.sin(a*Math.PI/4),m=ub.r+.005-q[a]-ax*c-az*n;if(m>0){ax+=c*m;az+=n*m}}const vx=ys*w.cv,vz=yc*w.cv;
              for(const o of P){if(o===w||!o.g.visible)continue;const dx=o.x-w.x,dz=o.z-w.z,ob=o.g.userData.ub;if(dx*dx+dz*dz>.09||!ob&&o.sc*(o.wide?.213:.202)<ub.lo-.004)continue;
                const rx=Math.sin(o.yaw)*o.cv-vx,rz=Math.cos(o.yaw)*o.cv-vz,r2=rx*rx+rz*rz,t=r2>1e-12?Math.max(0,Math.min(500,-(dx*rx+dz*rz)/r2)):0,
                  nd=(ub.r+(ob?ob.r:(o.wide?.046:.032)*o.sc)+.004-Math.hypot(dx+rx*t,dz+rz*t))*(ob?.5:1),l=Math.hypot(dx,dz)||1;if(nd>0){ax-=dx/l*nd;az-=dz/l*nd}}
              const k=Math.min(1,dt/250);w.ux=(w.ux||0)+(ax-(w.ux||0))*k;w.uz=(w.uz||0)+(az-(w.uz||0))*k;const c=Math.cos(w.g.rotation.y),s=Math.sin(w.g.rotation.y);let lx=w.ux*c-w.uz*s,lz=w.ux*s+w.uz*c;
              /* (never in toward its own head, which is in from the hand: that part of the lean goes forward or back instead, so the shaft passes in front of the face or behind the head) */
              const hd=-(lx+lz)*Math.SQRT1_2;if(hd>0){const qx=lx+hd*Math.SQRT1_2,qz=lz+hd*Math.SQRT1_2,qd=qx*lx+qz*lz,f=qd>1e-12?Math.min(3,(lx*lx+lz*lz)/qd):0;lx=qx*f;lz=qz*f}
              const ml=Math.hypot(lx,lz),mx=.45*ub.L;if(ml>mx){lx*=mx/ml;lz*=mx/ml}ub.u.rotation.set(ub.bx+Math.asin(lz/ub.L),0,ub.bz-Math.asin(lx/ub.L))}};
        /* [umbrella] the room for a canopy about (x,z) at its height (16.5-23.5 cm over the feet: clear of a wall, a signal's head, a branch): in each of 8 ways, how far it is clear, out to 11 cm;
           on a 2 cm grid, worked out where first needed. A canopy leans away from each way, as far as it would reach into it (and 5 mm) */
        const CNC=new Map(),cn=(x,y,z)=>{const i=Math.round(x*50),j=Math.round(z*50),key=i+','+j+','+Math.round(y*50);let v=CNC.get(key);if(!v){x=i/50;z=j/50;
            v=Array.from({length:8},(_,a)=>{const c=Math.cos(a*Math.PI/4),n=Math.sin(a*Math.PI/4);let d=0;while(d<.11&&free(x+c*d,z+n*d,y+.109,.01,.126))d+=.01;return d});CNC.set(key,v)}return v};"""),
    ("if(w.pz>0){w.pz-=dt;go=false}else w.lk=undefined;",
     "if(w.pz>0){w.pz-=dt;go=false}else w.lk=w.ls=undefined;"),
    # 2. the pavements that run only to the end of a street at the water
    ("        const CN=nodes.filter(m=>(m.kd==='corner'||m.kd==='junc')&&m.e.some(e=>e.k==='p'));\n",
     """        const CN=nodes.filter(m=>(m.kd==='corner'||m.kd==='junc')&&m.e.some(e=>e.k==='p'));
        /* [seaend] a pavement that runs on (through middles) only to the end of a street at the sea or a river (by its barrier): se on each of its walks
           (d: the way toward that end, x: how far the end lies past the walk's own end that way) */
        nodes.forEach(m=>{const s=m.e[0];if(m.kd!=='end'||s.k!=='p')return;const o=s.A===m?s.B:s.A,l=Math.hypot(m.x-o.x,m.z-o.z),c=cOf(m.x+(m.x-o.x)/l*.12,m.z+(m.z-o.z)/l*.12);
          if(!c||c.t!=='sea'&&c.t!=='river')return;for(let e=s,n=m,x=0;e&&x<.5;){e.se={d:e.B===n?1:-1,x};x+=e.len;n=e.A===n?e.B:e.A;if(n.kd!=='mid')break;e=n.e.find(q=>q!==e&&q.k==='p')}});
"""),
    # 2. slowing to the turning spot, looking out to the water, turning back
    ("""            /* [considerate] two whose ways cross""",
     """            /* [seaend] going toward the end of a street at the water (on its own way, not giving way, backing off or going home): it slows over its last 6 cm to its own
               turning spot, 12-22 cm short of the end (1.2-2.2 m: level with the barrier or a little before it; set from its number and how many times it has come,
               not the town's dice), stands there 1.5-3.5 s looking out to the water and turns round (a line of schoolchildren turns there as a line, as soon as it can) */
            {const se=w.s.se;if(se&&se.d===w.d&&w.m==='net'&&!w.rt&&!w.yf&&w.yb===undefined&&!(w.gb&&w.gb.length)){if(w.sb===undefined){const f=(P.indexOf(w)*7919+(w.sn=(w.sn||0)+1)*104729)%1000/1000;w.sb=.12+.1*f;w.sp=1500+2000*f}
              const r=(w.d>0?w.s.len-w.u:w.u)+se.x-w.sb;if(r>.004)va=Math.min(va,Math.sqrt(Math.min(1,(r-.002)/.06)));
              else if(w.G?rev(w.G):(w.lk=Math.atan2((w.s.q[0]-w.s.p[0])*w.d,(w.s.q[1]-w.s.p[1])*w.d),w.ls=1,w.pz=w.sp,w.d=-w.d,w.hs=[],go=false,true))w.sb=undefined}}
            /* [considerate] two whose ways cross"""),
]


def apply(h):
    for a, b in R:
        n = h.count(a)
        if n != 1:
            raise SystemExit('anchor x%d: %r' % (n, a[:80]))
    for a, b in R:
        h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='only check that every anchor occurs exactly once')
    ap.add_argument('--src', default=D + 'index_3486.html')
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    h = apply(open(a.src, encoding='utf-8').read())
    if a.check:
        print('ok: %d anchors, each once, in %s' % (len(R), a.src))
        return
    if not a.out:
        sys.exit('give -o OUT')
    out = os.path.realpath(a.out)
    if out == MAIN.rstrip('/') or out.startswith(MAIN):
        sys.exit('refusing to write under ' + MAIN)
    open(out, 'w', encoding='utf-8').write(h)
    print('wrote', out)


if __name__ == '__main__':
    main()

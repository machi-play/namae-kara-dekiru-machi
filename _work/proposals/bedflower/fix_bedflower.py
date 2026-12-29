#!/usr/bin/env python3
"""bedflower: the fountain plaza's four large wooden flower beds (bedT2L, the sleeper beds of 案3 large).

  1. Spring to autumn: the green leaf mounds poked up through the blooms (the round leaf puffs stood taller than the
     flowers set on them, and the leaf under each flower leaning over the edge stood right through its centre).
     Now every leaf puff is kept with its faces, and each bloom is set down to rest on the highest leaf under it
     (its lowest petal just touching, never through and never hovering); the leaf under each leaning edge bloom
     sits just behind and under it, like a calyx.
  2. Winter: the pansy and viola rosettes kept a white snow cap with only a green rim; their leaves and stems now
     shed the snow (as a tended winter bed of pansies looks), the snow stays on the soil between them.

  --variant N  0 as now; 1 both fixes
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the file to read (or give it as the first argument)
  -o DST       where to write (required unless --check; never the main app)

usage: python3 fix_bedflower.py [--variant 1] [--check] --src SRC -o DST
Every replacement must match exactly once or nothing is written. With --variant 0 the output equals the input.
"""
import os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

def edits(v=1):
    if v == 0:
        return []
    E = []
    # 1a. the leaf carpet: each puff kept with its faces (GP) so the blooms can rest on it; the blooms wait in Q until every leaf is laid
    a = "hexPts(r,a,b,.022*s,(x,z)=>inside('box',x,z,a-.004,b-.004)).forEach(([x,z])=>{const rr=Math.min((.012+r()*.004)*s*.85,b*.9);P.put(pick(r,G),puff(ICO1,rr,.6,x,f(x,z)-rr*.1,z,r()*6))});"
    E.append((a,
        "/* every leaf puff is kept with its faces, so each bloom can be set down on the leaves under it: never through them, never above them */"
        "const GP=[],Q=[],leaf=(c,g)=>{const p=g.attributes.position,F=[],A=new THREE.Vector3(),B=new THREE.Vector3(),C=new THREE.Vector3();let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;"
        "for(let i=0;i<p.count;i+=3){A.fromBufferAttribute(p,i);B.fromBufferAttribute(p,i+1);C.fromBufferAttribute(p,i+2);const n=B.clone().sub(A).cross(C.clone().sub(A)).normalize();F.push([n.x,n.y,n.z,n.dot(A)]);"
        "[A,B,C].forEach(v=>{x0=Math.min(x0,v.x);x1=Math.max(x1,v.x);z0=Math.min(z0,v.z);z1=Math.max(z1,v.z)})}GP.push([x0,x1,z0,z1,F]);P.put(c,g)},"
        "top=(x,z)=>{let best=-Infinity;for(const [x0,x1,z0,z1,F] of GP){if(x<x0||x>x1||z<z0||z>z1)continue;let lo=-Infinity,hi=Infinity;"
        "for(const [nx,ny,nz,d] of F){const e=d-nx*x-nz*z;if(Math.abs(ny)<1e-9){if(e<0){hi=-Infinity;break}continue}if(ny>0)hi=Math.min(hi,e/ny);else lo=Math.max(lo,e/ny)}if(hi>=lo&&hi>best)best=hi}/* the sleepers' tops are under the blooms leaning over them */if((Math.abs(x)>a||Math.abs(z)>b)&&Math.abs(x)<w/2+.001&&Math.abs(z)<d/2+.001)best=Math.max(best,kh);return best},"
        "/* the height that sets a bloom (discT's outline, cupped, turned to dir) down on the highest leaf under its petals */"
        "seat=(n,inner,R,dir,x,y,z)=>{const q=new THREE.Quaternion().setFromUnitVectors(UP,dir),v=new THREE.Vector3(),m=n*4;let lift=-Infinity;"
        "for(let i=0;i<m;i++){const an=i/m*TAU,rr=inner+(1-inner)*Math.sqrt(Math.sin(Math.PI*(i%4)/4));for(const k of [0,.25,.5,.75,1]){const u=rr*k;"
        "v.set(Math.cos(an)*u*R,.0022*u*u,-Math.sin(an)*u*R).applyQuaternion(q);const t=top(x+v.x,z+v.z);if(t>-Infinity)lift=Math.max(lift,t+.0004-(y+v.y))}}return lift>-Infinity?y+lift:y};"
        "hexPts(r,a,b,.022*s,(x,z)=>inside('box',x,z,a-.004,b-.004)).forEach(([x,z])=>{const rr=Math.min((.012+r()*.004)*s*.85,b*.9);leaf(pick(r,G),puff(ICO1,rr,.6,x,f(x,z)-rr*.1,z,r()*6))});"))
    # 1b. the blooms over the mound wait (same random draws, same order)
    a = "if(r()<.05)return;const col=drift(x,z);bloom(P,col,EYE(col),5,R*(.9+r()*.2),x,f(x,z)+.006*s,z,tilt(r,.6),.5,R*.3)});"
    E.append((a, "if(r()<.05)return;const col=drift(x,z),RR=R*(.9+r()*.2);Q.push([col,RR,x,f(x,z)+.006*s,z,tilt(r,.6),R*.3])});"))
    # 1c. the edge blooms: the leaf goes just behind and under the bloom (its top touching the bloom's underside along its face), then every bloom is set down on the leaves
    a = ("P.put('#4a8b3b',puff(ICO0,R*.7,.7,x,kh+.002,z,r()*6));bloom(P,col,EYE(col),5,R*.9,x+p.nx*R*.2,kh+.006,z+p.nz*R*.2,new THREE.Vector3(p.nx*.8,1,p.nz*.8).normalize(),.5,R*.28)}\n"
         "});")
    E.append((a,
        "const dir=new THREE.Vector3(p.nx*.8,1,p.nz*.8).normalize(),bx=x+p.nx*R*.2,by=kh+.006,bz=z+p.nz*R*.2,lr=R*.7,lh=Math.sqrt(lr*lr*(dir.x*dir.x+dir.z*dir.z)+lr*lr*.49*dir.y*dir.y)+.0004;"
        "leaf('#4a8b3b',puff(ICO0,lr,.7,bx-dir.x*lh,by-dir.y*lh,bz-dir.z*lh,r()*6));Q.push([col,R*.9,bx,by,bz,dir,R*.28])}\n"
        "  Q.forEach(([col,RR,x,y,z,dir,er])=>bloom(P,col,EYE(col),5,RR,x,seat(5,.5,RR,dir,x,y,z),z,dir,.5,er));\n"
        "});"))
    # 2. winter: the pansy and viola leaves and stems shed the snow, which stays on the soil between the plants
    a = "},['#f7cf2e','#fbf7ee','#5b3f9e','#f39a2b']);"
    E.append((a, "},['#f7cf2e','#fbf7ee','#5b3f9e','#f39a2b','#3d6b37','#4a7a3f']);"))
    return E

def main(argv):
    v = 1; check = False; src = dst = None; i = 0
    while i < len(argv):
        x = argv[i]
        if x == '--variant': v = int(argv[i + 1]); i += 2; continue
        if x == '--src': src = argv[i + 1]; i += 2; continue
        if x == '-o': dst = argv[i + 1]; i += 2; continue
        if x in ('-h', '--help'): print(__doc__); return
        if x == '--check': check = True
        elif src is None: src = x
        else: sys.exit('too many arguments')
        i += 1
    if src is None or v not in (0, 1): sys.exit(__doc__)
    t = open(src, encoding='utf-8').read()
    E = edits(1)
    bad = [(a[:80], t.count(a)) for a, b in E if t.count(a) != 1]
    if bad:
        sys.exit('anchors not found exactly once: %r' % bad)
    if check:
        print('check ok: %d anchors, each exactly once' % len(E)); return
    if not dst: sys.exit('-o DST is required')
    if os.path.realpath(dst) == MAIN: sys.exit('refusing to write the main app; write a copy with -o')
    for a, b in edits(v):
        t = t.replace(a, b)
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, 'variant', v)

if __name__ == '__main__':
    main(sys.argv[1:])

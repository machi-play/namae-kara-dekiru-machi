# [merge49 copy] anchors A/B end before the last ';' (on merge48 the statement is followed by '}' instead of ';'); the edit is unchanged
# 266: the warm pool on the road at a tunnel mouth is too bright at dusk and at night.
#   v1: no pool in front of the mouth (as at a real tunnel, whose entrance lights are inside the bore); the pool under the crown and the lamps stay
#   v2: the pool in front of the mouth kept, smaller and at half the brightness
import argparse, hashlib, os
MAIN = '/home/user/name-town/index.html'
A = "const p=toW(0,0,info.D+.12);pool(p.x,p.y-.02,p.z,.62);const q=toW(0,info.crown-.06,info.D-.02);pool(q.x,p.y-.02,q.z,.38)"
B = {1: "const p=toW(0,0,info.D+.12);const q=toW(0,info.crown-.06,info.D-.02);pool(q.x,p.y-.02,q.z,.38)",
     2: "const p=toW(0,0,info.D+.12);pool(p.x,p.y-.02,p.z,.42,.5);const q=toW(0,info.crown-.06,info.D-.02);pool(q.x,p.y-.02,q.z,.38)"}
A2 = "const pool=(x,y,z,s)=>{if(!lit)return;const m=new THREE.Mesh(poolG,poolM);"
B2 = "const pool=(x,y,z,s,k=1)=>{if(!lit)return;const m=new THREE.Mesh(poolG,k<1?poolHalf():poolM);"
ap = argparse.ArgumentParser(); ap.add_argument('--variant', type=int, choices=[1, 2]); ap.add_argument('--check', action='store_true')
ap.add_argument('--src', default=MAIN); ap.add_argument('-o'); a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for x in (A, A2):
    n = t.count(x); print('anchor x%d' % n, x[:60])
    if n != 1: raise SystemExit(1)
if a.check: print('check ok'); raise SystemExit(0)
if not a.o or not a.variant: ap.error('--variant and -o')
if os.path.realpath(a.o).startswith('/home/user/name-town/'): raise SystemExit('refusing to write main')
t = t.replace(A, B[a.variant])
if a.variant == 2:
    t = t.replace(A2, "/* [tunpool] a half-bright pool (the tunnel mouth's), made once */let _ph=null;const poolHalf=()=>_ph||(_ph=Object.assign(poolM.clone(),{opacity:poolM.opacity*.5}));" + B2)
open(a.o, 'w', encoding='utf-8').write(t); print('variant', a.variant, 'md5', hashlib.md5(t.encode()).hexdigest())

#!/usr/bin/env python3
"""Zoo gate: the paw badge sat half sunk in the sign beam (centre .79, beam top .76); it now rests on the arch's crown above the beam.
The two gate leaves stand open wider (72 deg -> ANG)."""
import sys
ANG='1.48'
R=[
("add(new THREE.CylinderGeometry(.065,.065,.025,24).rotateX(Math.PI/2),'#3f8f45',0,.79,E);[1,-1].forEach(e=>{const f=new THREE.Mesh(new THREE.CircleGeometry(.058,24),pm);f.position.set(0,.79,E+e*.0130)",
 "/* the paw badge stands on the arch's crown, clear above the sign beam */add(new THREE.CylinderGeometry(.065,.065,.025,24).rotateX(Math.PI/2),'#3f8f45',0,BY,E);[1,-1].forEach(e=>{const f=new THREE.Mesh(new THREE.CircleGeometry(.058,24),pm);f.position.set(0,BY,E+e*.0130)"),
("const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.7});","const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.7}),BY=.865;"),
("h.position.set(e*.26,.03,E);h.rotation.y=e*1.25;","h.position.set(e*.26,.03,E);h.rotation.y=e*"+ANG+";/* the leaves stand wide open */"),
]
a=sys.argv[1:];src=a[0] if a and not a[0].startswith('-') else '/home/user/name-town/index.html'
out=a[a.index('-o')+1] if '-o' in a else src
if '--ang' in a:
    ANG=a[a.index('--ang')+1];R[2]=(R[2][0],"h.position.set(e*.26,.03,E);h.rotation.y=e*"+ANG+";/* the leaves stand wide open */")
s=open(src,encoding='utf-8').read()
for o,n in R:
    c=s.count(o)
    if c!=1:print('anchor count',c,o[:60]);sys.exit(1)
    s=s.replace(o,n)
print('OK',len(R))
if '--check' not in a:open(out,'w',encoding='utf-8').write(s)

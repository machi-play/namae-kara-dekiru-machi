#!/usr/bin/env python3
"""[schooldusk] 「学校の夕方だけど、明るすぎた」: at dusk every window of the school and its tower's strip were lit. The user's four proposals:
  --variant 1  no window is lit: all are a calm grey-blue glass
  --variant 2  only some classrooms are lit (ground and top floor: the left band; middle floor: the right band); the rest, the end windows and the tower's strip are the calm glass
  --variant 3  as 2, the light weaker (a third as strong, its colour a little greyed)
  --variant 4  as 3, and the school's walls, slabs and mullions a little darker at dusk
Works on the file with or without [schoolglass]. Night and day are unchanged.
usage: fix_schooldusk.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2, 3, 4])
a = ap.parse_args(); v = a.variant
t = open(a.src, encoding='utf-8').read()
lit = {2: "[winLit,emis]", 3: "[mix(winLit,'#8a8fa0',.3),{emissive:'#ffbf73',emissiveIntensity:.3,flatShading:true}]", 4: "[mix(winLit,'#8a8fa0',.3),{emissive:'#ffbf73',emissiveIntensity:.3,flatShading:true}]"}.get(v)
E = [("SG=night?[glass,{roughness:.2}]:[gl,go],",
      "SG=night?[glass,{roughness:.2}]:lit?/* [schooldusk] at dusk the windows are a calm grey-blue glass" + ("" if v == 1 else "; SGB: a band of classrooms (floor f, left or right of the entrance), some of them lit") + " */[mix(glass,'#555a66',.45),{roughness:.2}]:[gl,go],"
      + ("" if v == 1 else "SGB=(f,left)=>lit&&!night&&(f===1)!==left?" + lit + ":SG,"))]
if v > 1:
    A = "add(new THREE.BoxGeometry(w,.15,.012),SG[0],cx,y0+.15,fz+sg*.006,SG[1],false);"
    B = "glz(new THREE.BoxGeometry(w,.15,.012),6,1,cx,y0+.15,fz+sg*.006);"
    NA = "{const q=SGB(f,a<0);add(new THREE.BoxGeometry(w,.15,.012),q[0],cx,y0+.15,fz+sg*.006,q[1],false)}"
    E.append((A, NA) if t.count(A) == 1 else (B, "if(lit)" + NA + "else " + B))
if v == 4:
    E.append(("const wall='#fcf9f2',slab='#ece6dc',mul='#f4f0e8',gl=lit?winLit:'#8cc8f0',",
              "const DK=c=>lit&&!night?mix(c,'#3a3550',.16):c/* [schooldusk] a little darker at dusk */,wall=DK('#fcf9f2'),slab=DK('#ece6dc'),mul=DK('#f4f0e8'),gl=lit?winLit:'#8cc8f0',"))
    E.append(("add(new THREE.BoxGeometry(.34,TH,.18),'#f8f4ec',0,TH/2,tz-.05);", "add(new THREE.BoxGeometry(.34,TH,.18),DK('#f8f4ec'),0,TH/2,tz-.05);"))
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', v); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

#!/usr/bin/env python3
"""newtownglass (later_list 375, 「新しいビルって元々黒色だったっけ」): the new district's towers read as black slabs at dusk.
Cause: [newtowndark] gave the towers' glass (two finished towers, their lobbies and crowns, the rising tower's 3 glazed floors)
the colour of a window with its light off ('#2f3640', roughness .25) at dusk and at night, so with no lit windows the
curtain walls are near-black boxes behind the white fins.
By day nothing changes (same colours, same material). The podium shops, the crane and the rest of the town are untouched.
No random draw: the lit bays of 案2 come from a hash of their position, and their colour/emissive level keeps them out of the
town's "turn half the lit panes off" pass (that pass only takes the town's own lit-window colour at emissive >= .5).
  v1 案1: glass that reflects the evening sky. A vertical gradient (vertex colours, shared by every tower so they read as one sky):
          at dusk deep slate blue at the foot to a dusky mauve at the top (the sky's own colours), at night dark navy to a lighter navy,
          a little metalness and low roughness so the low sun and the moon draw a sheen; a faint sky-coloured fill so the shaded
          faces never go black. No lit windows.
  v2 案2: 案1 plus a sparse, fixed scatter of warm, subdued lit bays: a few part-floor strips and single bays (late interior
          fit-out), and on the rising tower part of the lowest glazed floor (the site office) and one bay above.
Usage: fix_ntglass.py --variant 1|2 --src IN -o OUT  |  fix_ntglass.py --check [--src IN]"""
import argparse, os, sys
MAIN = os.path.realpath('/home/user/name-town/index.html')

DEF_OLD = ("tG=lit?'#2f3640':'#78c0ea',tG2=lit?'#2f3640':'#93d0ef',tgo=lit?{roughness:.25}:go;/* [newtowndark] the towers' glass: dark at dusk and night (no one is in yet); the shops keep glass/go */")
DEF_NEW = ("tG='#78c0ea',tG2='#93d0ef',tgo=go,"
  "/* [newtownglass] the towers' glass (no one is in yet, the shops keep glass/go): by day light blue; at dusk and night it shows the sky it reflects, "
  "a gradient up the towers (all on one scale, so they read as one sky): at dusk deep slate blue at the foot to a dusky mauve at the top, at night dark navy to a lighter navy; "
  "a little metalness and low roughness for a sheen, a faint sky-coloured fill so a shaded face is never black */"
  "TGC=night?['#24335a','#4a6296']:['#45556f','#8f97b3'],TGO={vertexColors:true,roughness:.28,metalness:.22,emissive:night?'#1c2a4c':'#343a55',emissiveIntensity:.45},"
  "TB=(w,h,d,c,px,py,pz,sh)=>{if(!lit)return B(w,h,d,c,px,py,pz,tgo,sh);const ge=new THREE.BoxGeometry(w,h,d),ps=ge.attributes.position,c0=new THREE.Color(TGC[0]),c1=new THREE.Color(TGC[1]),k=new THREE.Color(),cl=[];"
  "for(let i=0;i<ps.count;i++){k.copy(c0).lerp(c1,Math.min(1,Math.max(0,(py+h/2+ps.getY(i)-.03)/1.7)));cl.push(k.r,k.g,k.b)}ge.setAttribute('color',new THREE.Float32BufferAttribute(cl,3));return add(ge,'#ffffff',px,py+h/2,pz,TGO,sh)}")
LIT_DEF = (
  ",/* [newtownglass 2] a few bays lit (late interior fit-out): warm and subdued, from a hash of the bay's position (no random draw), and below the level the town's "
  "pass that turns half the lit panes off takes (so nothing else changes); a bay is a thin panel 3 mm out from the glass, between the fins and the floor bands */"
  "LBM=lit?mat('#f1cf96',{emissive:'#ffbf73',emissiveIntensity:night?.42:.36,roughness:.6}):null,hs=a=>{const s=Math.sin(a)*43758.5453;return s-Math.floor(s)},"
  "LB=(w,h,d,x,y,z)=>{add(new THREE.BoxGeometry(w,h,d),LBM,x,y+h/2,z,{},false)}")
TOWER_OLD = "const an=CY(.006,.008,.22,5,'#c9ccd1',px+w*.2,.38+h,pz)};"
TOWER_NEW = ("const an=CY(.006,.008,.22,5,'#c9ccd1',px+w*.2,.38+h,pz);"
  "/* [newtownglass 2] each face's bays: one or two floors get a run of 2-3 lit bays, a few single bays elsewhere */"
  "if(lit)[[0,1],[1,0],[0,-1],[-1,0]].forEach(([sx,sz],fi)=>{const L=sx?d:w;for(let f=0;(f+1)*.14<=h;f++){const r=hs(px*91.7+pz*47.3+f*7.13+fi*3.71),q0=Math.floor(hs(r*311.7+f)*4);"
  "for(let q=0;q<6;q++){if(!(r<.2&&q>=q0&&q<q0+2+(r<.08?1:0))&&hs(px*13.1+pz*5.7+f*1.91+q*.77+fi*2.3)>=.045)continue;const u=-L/2+(q+.5)*L/6,bw=L/6-.022,y0=.2+f*.14+.024,bh=.11;"
  "if(sx)LB(.005,bh,bw,px+sx*(w/2+.0005),y0,pz+u);else LB(bw,bh,.005,px+u,y0,pz+sz*(d/2+.0005))}}})};")
RISE_OLD = "for(let f=0;f<3;f++){B(.46,fh-.02,.012,tG,bx,.2+f*fh+.13,bz+.21,tgo,false);B(.012,fh-.02,.42,tG,bx+.23,.2+f*fh+.13,bz,tgo,false)}"
RISE_NEW1 = "for(let f=0;f<3;f++){TB(.46,fh-.02,.012,tG,bx,.2+f*fh+.13,bz+.21,false);TB(.012,fh-.02,.42,tG,bx+.23,.2+f*fh+.13,bz,false)}"
RISE_NEW2 = (RISE_NEW1 +
  "/* [newtownglass 2] the rising tower: part of the lowest glazed floor lit (the site office) and one bay two floors up */"
  "if(lit){LB(.2,.08,.008,bx-.1,.2+.145,bz+.2145);LB(.008,.08,.12,bx+.2345,.2+.145,bz+.1);LB(.1,.08,.008,bx+.13,.2+2*fh+.145,bz+.2145)}")
TOWER_CALLS = [
  ("B(w-.04,.13,.012,tG,px,.03,pz+d/2+.006,tgo,false);B(w,h,d,gl,px,.2,pz,tgo);", "TB(w-.04,.13,.012,tG,px,.03,pz+d/2+.006,false);TB(w,h,d,gl,px,.2,pz);"),
  ("B(w*.7,.16,d*.7,gl,px,.2+h,pz,tgo);", "TB(w*.7,.16,d*.7,gl,px,.2+h,pz);"),
]

def edits(v):
    E = [(DEF_OLD, DEF_NEW + (LIT_DEF if v == 2 else '') + ';')] + TOWER_CALLS + [(RISE_OLD, RISE_NEW2 if v == 2 else RISE_NEW1)]
    if v == 2: E.append((TOWER_OLD, TOWER_NEW))
    return E

def apply(s, v):
    for a, b in edits(v):
        n = s.count(a)
        if n != 1: sys.exit(f'anchor x{n}: {a[:70]}')
        s = s.replace(a, b)
    return s

ap = argparse.ArgumentParser(); ap.add_argument('--variant', type=int, choices=[1, 2]); ap.add_argument('--src', default=MAIN); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); s = open(a.src, encoding='utf-8').read()
if a.check:
    for v in (1, 2): apply(s, v)
    print('check ok (variants 1, 2)'); sys.exit(0)
if not a.variant: sys.exit('give --variant 1|2')
if not a.o: sys.exit('refusing: give -o OUT')
o = os.path.realpath(a.o)
if o == MAIN or o.startswith(os.path.dirname(MAIN) + os.sep): sys.exit('refusing: -o must not be inside /home/user/name-town/')
open(o, 'w', encoding='utf-8').write(apply(s, a.variant)); print('wrote', o)

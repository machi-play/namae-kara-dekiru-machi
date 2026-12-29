#!/usr/bin/env python3
"""[traindoor] the station's train opens its doors on the platform side while it stands at the platform.
The stop is longer (7 s instead of 4 s; the run in and the run out are as before, so the route and the crossings' timing rules stay the same);
the doors start to open .8 s after the train has stopped, take .9 s, and are shut again .8 s before it starts. On the platform side each doorway
is a real opening in the body side: the leaf runs in its own plane 4 mm inside the skin and slides into the pocket behind it; behind the doorway
a shallow vestibule (floor, walls, ceiling; lit at dusk and night) closes the view into the car. The far side keeps its closed doors.
Where the line has no open end (buffer stops both sides) the train stands at the platform with its doors open.
  --variant 1  single-leaf door sliding toward the car's middle (the 165 series' own 1 m single-leaf doors)
  --variant 2  as 1, plus a red side lamp (車側灯) high on each car's side that lights while its doors are not shut (as on JNR-era cars)
  --variant 3  as 2, but bi-parting doors: two half leaves slide apart (as on commuter EMUs such as JR East's E235)
usage: fix_traindoor.py --variant N --src IN -o OUT | --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

# 1. the doors are drawn before the body's loft, so the doorways are known when the body side is made
A1 = "if(cabS>0)S.push(...nose(1));loft(S,cxc,V.cap);\n  /* sides: a door near each end, seven two-tier windows between, and a small window past each door on the side away from a cab */\n  [-.15,.15].forEach(x=>door(cxc,x,.026));for("
B1 = "if(cabS>0)S.push(...nose(1));\n  /* sides: a door near each end (drawn first: [traindoor] the platform side's doorways are cut out of the body's side), seven two-tier windows between, and a small window past each door on the side away from a cab */\n  [-.15,.15].forEach(x=>door(cxc,x,.026));loft(S,cxc,V.cap);for("

# 2. the loft leaves the doorways open on the platform side (+z) of the straight body
A2 = "const a=pt(A,sd*z0,y0),b=pt(A,sd*z1,y1),c=pt(B_,sd*z1,y1),d=pt(B_,sd*z0,y0);tri('b',a,b,c,HC[k],ref);tri('b',a,c,d,HC[k],ref)}})}"
B2 = ("/* [traindoor] on the platform side the straight body's flat side is drawn in cells round the doorways (HO), which stay open */"
      "if(sd>0&&z0===HW&&z1===HW&&A.w===1&&B_.w===1){const qx=[A.x,B_.x],qy=[y0,y1];HO.forEach(h=>{h.slice(0,2).forEach(v=>{if(v>A.x&&v<B_.x)qx.push(v)});h.slice(2).forEach(v=>{if(v>y0&&v<y1)qy.push(v)})});qx.sort((p,r)=>p-r);qy.sort((p,r)=>p-r);"
      "for(let ix=0;ix<qx.length-1;ix++)for(let iy=0;iy<qy.length-1;iy++){const xm=(qx[ix]+qx[ix+1])/2,ym=(qy[iy]+qy[iy+1])/2;if(HO.some(h=>xm>h[0]&&xm<h[1]&&ym>h[2]&&ym<h[3]))continue;"
      "const a=[qx[ix],qy[iy],HW],b=[qx[ix],qy[iy+1],HW],c=[qx[ix+1],qy[iy+1],HW],d=[qx[ix+1],qy[iy],HW];tri('b',a,b,c,HC[k],ref);tri('b',a,c,d,HC[k],ref)}continue}"
      "const a=pt(A,sd*z0,y0),b=pt(A,sd*z1,y1),c=pt(B_,sd*z1,y1),d=pt(B_,sd*z0,y0);tri('b',a,b,c,HC[k],ref);tri('b',a,c,d,HC[k],ref)}})}")

# 3. the door: far side as before; platform side a doorway, its moving leaf (or leaves) and the vestibule behind
A3 = ("const door=(cxc,x,w)=>{const A=cxc+x-w/2,B_=cxc+x+w/2,y0=.117,y1=.233,r=.0022;\n"
      "  bxS('b',A,B_,y0,y1,.0825,L1,V.doorLeaf);\n"
      "  bxS('b',A-r,A,y0-r,y1+r,.0825,L1,V.doorRing);bxS('b',B_,B_+r,y0-r,y1+r,.0825,L1,V.doorRing);bxS('b',A,B_,y1,y1+r,.0825,L1,V.doorRing);bxS('b',A,B_,y0-r,y0,.0825,L1,V.doorRing);\n"
      "  bxS('gl',A+.004,B_-.004,V.dw[0],V.dw[1],.086,L2,'#fff')};")
LEAF = {
    1: "/* one leaf, sliding toward the car's middle (keys L/G: the way it slides) */const s=x>0?-1:1;bx('L'+s,A,B_,y0,y1,.077,.0805,V.doorLeaf);bx('G'+s,A+.004,B_-.004,V.dw[0],V.dw[1],.0802,.0812,'#fff')",
    3: "/* two half leaves meeting in the middle with a .5 mm gap, sliding apart (keys L/G: the way each slides) */const M=(A+B_)/2;bx('L-1',A,M-.00025,y0,y1,.077,.0805,V.doorLeaf);bx('L1',M+.00025,B_,y0,y1,.077,.0805,V.doorLeaf);bx('G-1',A+.003,M-.002,V.dw[0],V.dw[1],.0802,.0812,'#fff');bx('G1',M+.002,B_-.003,V.dw[0],V.dw[1],.0802,.0812,'#fff')",
}
LAMP = ("\n  /* the side lamp (車側灯) high over each car's door toward +x on the platform side: a grey bezel through the skin and a red lens on it, lit while the car's doors are not shut */"
        "if(x>0){bx('b',cxc+x-.0055,cxc+x+.0055,.236,.244,.0845,.0875,'#c7ccd0');bx('lp',cxc+x-.0035,cxc+x+.0035,.2375,.2425,.087,.0895,'#fff')}")
def B3(v):
    return ("/* a door. Far side (-z): a dark frame ring (the door's outline, 2.2 mm) round an unpainted stainless leaf, both on the frame layer side by side (never on top of each other),\n"
            "   and the door window's glass on the glass layer. [traindoor] Platform side (+z): the same ring round a doorway cut out of the body side (HO); the leaf runs 4 mm inside the skin\n"
            "   (.077-.0805, clear of the window frames' backs at .0825) and slides into the pocket behind it; behind the doorway a vestibule box seen from inside (key in) */\n"
            "const door=(cxc,x,w)=>{const A=cxc+x-w/2,B_=cxc+x+w/2,y0=.117,y1=.233,r=.0022;HO.push([A,B_,y0,y1]);\n"
            "  bx('b',A,B_,y0,y1,-L1,-.0825,V.doorLeaf);" + LEAF[3 if v == 3 else 1] + ";\n"
            "  bxS('b',A-r,A,y0-r,y1+r,.0825,L1,V.doorRing);bxS('b',B_,B_+r,y0-r,y1+r,.0825,L1,V.doorRing);bxS('b',A,B_,y1,y1+r,.0825,L1,V.doorRing);bxS('b',A,B_,y0-r,y0,.0825,L1,V.doorRing);\n"
            "  bx('gl',A+.004,B_-.004,V.dw[0],V.dw[1],-L2,-.086,'#fff');\n"
            "  /* the vestibule: 3 mm wider than the doorway each side, floor and ceiling .5 mm outside it, its front at .082 (behind the ring's back), its back wall at .03; grey floor, pale ceiling, cream walls */"
            "{const g=new THREE.BoxGeometry(w+.006,.117,.052).toNonIndexed();g.translate(cxc+x,.175,.056);const F=['#d6cbb0','#d6cbb0','#f1ede2','#7e8286','#d6cbb0','#d6cbb0'].map(c=>new THREE.Color(c)),a=new Float32Array(108);for(let i=0;i<36;i++){const c=F[i/6|0];a[i*3]=c.r;a[i*3+1]=c.g;a[i*3+2]=c.b}g.deleteAttribute('uv');g.setAttribute('color',new THREE.BufferAttribute(a,3));(GE.in=GE.in||[]).push(g)}"
            + (LAMP if v >= 2 else "") + "};")

# 4. the doorway list
A4 = "const NTY=.023,Y0=.039,SC=1.2,HW=.085,YB=.10,L1=.0875,L2=.090,LT=[];"
B4 = "const NTY=.023,Y0=.039,SC=1.2,HW=.085,YB=.10,L1=.0875,L2=.090,LT=[],HO=[]/* [traindoor] the platform side's doorways [x0,x1,y0,y1] */;"

# 5. materials for the moving leaves, their glass, the vestibules and the side lamps
A5 = "gl:TM(lit?'#ffe3a8':'#2f3b47',lit?{emissive:'#ffbe6a',emissiveIntensity:.95,roughness:.35}:{roughness:.12,metalness:.25}),cg:TM('#1d2731',{roughness:.1,metalness:.3})};"
def B5(v):
    return (A5 + "\n/* [traindoor] the platform side's door leaves (L) and their glass (G) by the way they slide; the vestibules behind the doorways (in: their inside faces, lit at dusk and night)"
            + (", the side lamps' lenses (lp)" if v >= 2 else "") + " */"
            "[-1,1].forEach(s=>{MAT['L'+s]=MAT.b;MAT['G'+s]=MAT.gl});MAT.in=VC(Object.assign({side:THREE.BackSide,roughness:.8},lit?{emissive:'#ffcf8a',emissiveIntensity:.55}:{}));"
            + ("MAT.lp=TM('#6a1c1a',{emissive:'#ff2a1a',emissiveIntensity:0});" if v >= 2 else ""))

# 6. the merged meshes: the leaves remember the way they slide; the vestibules take the body's shadow
A6 = "const m=new THREE.Mesh(g,MAT[k]);m.castShadow=true;m.receiveShadow=k==='b';tr.add(m);"
B6 = "const m=new THREE.Mesh(g,MAT[k]);m.castShadow=k!=='in';m.receiveShadow=k==='b'||k==='in';if(/^[LG]/.test(k))m.userData.dk=+k.slice(1);tr.add(m);"

# 7. the timing: a 7 s stop; the doors' opening 0..1 from it; the anim sets the leaves (and the lamps)
A7 = "const W0=4000,PER=per+W0,from=oN?aN:aP,to=oP&&oN?aP:from,xAt=ms=>{if(!oN&&!oP)return 0;const m=((ms%PER)+PER)%PER;if(m<W0)return from;const u=(m-W0)/per;return u<.3?from*(1-Math.sin(u/.3*Math.PI/2)):u<.55?0:to*(1-Math.cos((u-.55)/.45*Math.PI/2))};"
def B7(v):
    sl = ".013" if v == 3 else ".026"
    lamp = "MAT.lp.emissiveIntensity=o>0?(lit?2.2:1.6):0;MAT.lp.color.set(o>0?'#ff5a46':'#6a1c1a');" if v >= 2 else ""
    return ("/* [traindoor] the run in (RI) and the run out (RO) as before, with a 7 s stop (DW) between; DOP: the doors' opening (0 shut, 1 open), from .8 s after the stop, over .9 s,\n"
            "   shut again .8 s before the start; always open where the line has no open end */\n"
            "          const W0=4000,RI=per*.3,DW=7000,RO=per*.45,PER=W0+RI+DW+RO,from=oN?aN:aP,to=oP&&oN?aP:from,xAt=ms=>{if(!oN&&!oP)return 0;const m=((ms%PER)+PER)%PER;if(m<W0)return from;const s=m-W0;return s<RI?from*(1-Math.sin(s/RI*Math.PI/2)):s<RI+DW?0:to*(1-Math.cos((s-RI-DW)/RO*Math.PI/2))};"
            "const DOP=ms=>{if(!oN&&!oP)return 1;const s=((ms%PER)+PER)%PER-W0-RI,e=u=>u<=0?0:u>=1?1:(1-Math.cos(u*Math.PI))/2;return Math.min(e((s-800)/900),e((DW-800-s)/900))},"
            "DMV=tr.children.filter(m=>m.userData.dk),TDR=o=>{DMV.forEach(m=>{m.position.x=m.userData.dk*" + sl + "*o});" + lamp + "};")
A8 = "anim.push(t=>{const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;TCL(t,x,xAt);"
B8 = "anim.push(t=>{const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;TCL(t,x,xAt);TDR(DOP(t));"


def apply(t, v):
    for o, n in ((A1, B1), (A2, B2), (A3, B3(v)), (A4, B4), (A5, B5(v)), (A6, B6), (A7, B7(v)), (A8, B8)):
        if t.count(o) != 1:
            sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
        t = t.replace(o, n)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--variant', type=int, choices=(1, 2, 3))
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2, 3):
        apply(t, v)
    print('check ok (variants 1-3)')
    sys.exit()
if not a.variant:
    sys.exit('give --variant 1|2|3')
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', o)

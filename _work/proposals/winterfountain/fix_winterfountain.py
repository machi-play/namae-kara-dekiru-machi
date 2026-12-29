#!/usr/bin/env python3
"""[winterfountain] the fountains in winter (Dec-Feb): the fountain square's two-tier fountain (landmark 'fountain') and the city hall's small
forecourt fountain. Until now both run all winter with the summer's blue water. Other seasons are unchanged.

  python3 fix_winterfountain.py --variant N --src IN -o OUT   write the patched app
  python3 fix_winterfountain.py --check [--src IN]            only verify every anchor of every variant is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  流れたまま: the jets keep running; the water takes a colder tone, a roll of snow lies on the lower basin's lip,
               a thin shelf of ice along the pool's still edge (the middle, where the sheet lands, stays open). After fountains kept running in winter
  --variant 2  凍った噴水: jets off, the water surfaces are ice (pale white-blue, glossy, with frost and cracks), a lumpy coat of ice over each
               basin's lip (snow on its top), icicles of every length all round under the upper lip, frozen curtains down the lower basin's
               wall, a cap of snow on the top. After the Fontaine de la Rotonde, Aix-en-Provence, frozen in February 2012
  --variant 3  止めて水を抜いた: jets off, the basins drained, a layer of snow lying in them, a cap of snow on the top. After Japanese park fountains
               stopped and drained for the winter
In 2 and 3 a tap on a fountain sends up no jet, and the cards say the fountain is frozen / resting.
"""
import argparse, os, sys

ROOT = os.path.realpath('/home/user/name-town')

# the fountain square: the water's material
A_WM = ("const stoneF='#cfc8ba',wM=new THREE.MeshStandardMaterial({color:night?'#4f7fd0':'#4fbdf0',transparent:true,opacity:.9,roughness:.05,metalness:.1,"
        "emissive:lit?'#2b5fb0':'#000000',emissiveIntensity:lit?.6:0});")
# the moving water (jets, sheet, sparkles, band, rings): from its comment to the end of the rings' block
A_JS = "        /* water: a central jet rising and splaying back into the upper bowl, which brims over in one sheet into the pool */\n"
A_JE = "rp.material.opacity=.5*Math.sin(Math.min(1,f*1.25)*Math.PI)*(1-f*.4)})}}\n"
# the top stem: winter's additions follow it
A_TOP = "CY(.028,.036,.1,10,stoneF,0,.47,0);\n"
# the tap on the fountain square
A_TAP = "if(k==='fountain'&&top.userData.rvLm){const l="
# the city hall's fountain: its water, its jet
A_HW = "B(2*R-.03,.037,2*R-.03,lit?'#3d6a86':'#7fc4e6',fx,.02,fz,{roughness:.1},false);"
A_HJ0 = "            const jm=new THREE.MeshStandardMaterial({color:'#e6f6ff',transparent:true,opacity:.6,roughness:.1}),jt="
A_HJ1 = "jt.position.y=.07+.075*u})};"
# the cards
A_CF = "fountain:{t:'噴水広場',l:['2段の噴水が、きらきら水を落とす広場です。','水面にひろがる波紋をながめていると、時間を忘れてしまいそう。']},"
A_CH = "hall_fountain:{t:'市役所前の噴水',l:['市役所の前の広場にある、小さな噴水。','待ち合わせの人や、ベンチでひと休みする人が、水の音を聞きながら過ごしています。']},"

WATER = ("new THREE.MeshStandardMaterial({color:night?'#4f7fd0':'#4fbdf0',transparent:true,opacity:.9,roughness:.05,metalness:.1,"
         "emissive:lit?'#2b5fb0':'#000000',emissiveIntensity:lit?.6:0})")
# a lumpy ring (a torus whose tube swells and thins round it, by at most a tenth), lying flat; sy squashes it
LUMP = ("const lump=(R,r,sy,k,s)=>{const t=new THREE.TorusGeometry(R,r,6,56).rotateX(Math.PI/2),p=t.attributes.position,q=rng(T.seed^s),f1=q()*6.28,f2=q()*6.28;"
        "for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),a=Math.atan2(z,x),cx=Math.cos(a)*R,cz=Math.sin(a)*R,f=1+.06*Math.sin(a*k+f1)+.04*Math.sin(a*(2*k-1)+f2);"
        "p.setXYZ(i,cx+(x-cx)*f,p.getY(i)*f*sy,cz+(z-cz)*f)}return t};")
# a cap of snow on the top stem (its rim just outside the stem's top edge)
CAP = "add(new THREE.SphereGeometry(.031,8,3,0,Math.PI*2,0,Math.PI/2).scale(1,.55,1),'#f4f7fa',0,.566,0,{},false);"
TAP_STILL = "if(k==='fountain'&&top.userData.rvLm){if(top.userData.still)return null;/* [winterfountain] a frozen or drained fountain sends up no jet */const l="
JS_OFF = "        if(!winter){/* [winterfountain] in winter the jets are off */\n" + A_JS

V = {
 1: [
  (A_WM, "const stoneF='#cfc8ba',wM=new THREE.MeshStandardMaterial({color:winter?(night?'#3f679f':'#5b9fc2'):night?'#4f7fd0':'#4fbdf0'/* [winterfountain] colder water in winter */,"
         "transparent:true,opacity:.9,roughness:.05,metalness:.1,emissive:lit?'#2b5fb0':'#000000',emissiveIntensity:lit?.6:0});"),
  (A_TOP, A_TOP + "        if(winter){/* [winterfountain] 冬も流したまま (after fountains kept running through the winter): a roll of snow on the lower basin's lip (the upper lip stays wet\n"
          "             under the falling sheet), and a thin shelf of ice along the pool's still edge, its inner edge ragged; open water in the middle where the sheet lands.\n"
          "             The shelf (.1205 to .1265) stands clear of the water (.121), the band and the rings (.1225, .1232), its outer edge sunk in the stone lip */\n"
          "          " + LUMP + "const q=rng(T.seed^0x1c1d),sh=new THREE.Shape(),ho=new THREE.Path();sh.absarc(0,0,.392,0,Math.PI*2,false);\n"
          "          for(let k=0;k<40;k++){const a=-k/40*Math.PI*2,r=.335+q()*.022;k?ho.lineTo(Math.cos(a)*r,Math.sin(a)*r):ho.moveTo(Math.cos(a)*r,Math.sin(a)*r)}sh.holes.push(ho);\n"
          "          add(new THREE.ExtrudeGeometry(sh,{depth:.006,bevelEnabled:false,curveSegments:48}).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({color:'#e3f0f7',roughness:.1,flatShading:true}),0,.1205,0,{},false);\n"
          "          add(lump(.405,.016,.55,7,0x1ce1),'#f3f6f9',0,.1395,0,{},false)}\n"),
  (A_HW, "B(2*R-.03,.037,2*R-.03,winter?(lit?'#36597a':'#6aa6c4'):lit?'#3d6a86':'#7fc4e6'/* [winterfountain] colder in winter */,fx,.02,fz,{roughness:.1},false);"),
  (A_CF, "fountain:{t:'噴水広場',l:[['!冬','2段の噴水が、きらきら水を落とす広場です。'],['!冬','水面にひろがる波紋をながめていると、時間を忘れてしまいそう。'],"
         "['冬','雪の日も、2段の噴水は休まず水を落としています。'],['冬','水盤のふちには雪がつもり、水ぎわには薄い氷がはっています。']]},"),
 ],
 2: [
  (A_WM, "const stoneF='#cfc8ba',wM=winter?/* [winterfountain] the water is ice: pale white-blue, glossy (no snow on it), with frost blown over it and a few white cracks */"
         "new THREE.MeshStandardMaterial({map:(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),q=rng(T.seed^0x1ce3);x.fillStyle='#a8d2e8';x.fillRect(0,0,128,128);"
         "for(let n=0;n<26;n++){const px=q()*128,py=q()*128,r=6+q()*22,gr=x.createRadialGradient(px,py,0,px,py,r);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(px-r,py-r,2*r,2*r)}"
         "x.strokeStyle='rgba(255,255,255,.6)';for(let n=0;n<9;n++){let px=q()*128,py=q()*128;x.beginPath();x.moveTo(px,py);for(let s=0;s<4;s++){px+=(q()-.5)*40;py+=(q()-.5)*40;x.lineTo(px,py)}x.stroke()}"
         "const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})(),roughness:.1,metalness:0,emissive:lit?'#3a5a85':'#000000',emissiveIntensity:lit?.3:0}):" + WATER + ";"),
  (A_JS, JS_OFF), (A_JE, A_JE[:-1] + "}\n"),
  (A_TOP, A_TOP + "        if(winter){/* [winterfountain] 凍った噴水 (after the Fontaine de la Rotonde, Aix-en-Provence, frozen in February 2012): a lumpy coat of ice over each basin's\n"
          "             stone lip (the snow lies on its top; it stands 3 mm or more clear of the stone everywhere), icicles of every length all round under the upper lip, frozen curtains\n"
          "             running down the lower basin's wall (flattened against it, leaning with its batter), a cap of snow on the top. Icicles and curtains are one merged mesh,\n"
          "             their tops sunk in the coat; the curtains end above the paving rings (.049) */\n"
          "          g.userData.still=1;" + LUMP + "const cM=new THREE.MeshStandardMaterial({color:'#c3e0ef',roughness:.3,flatShading:true});\n"
          "          add(lump(.405,.028,1,7,0x1ce1),cM,0,.122,0,{},false);add(lump(.19,.019,1,5,0x1ce2),cM,0,.478,0,{},false);" + CAP + "\n"
          "          const q=rng(T.seed^0x1c1c),G=[],ice=(a,r,y0,L,w,tp,sr,st,tl)=>G.push(new THREE.CylinderGeometry(w,w*tp,L,tp?6:5,1).translate(0,-L/2,0).scale(sr,1,st).rotateZ(tl).translate(r,y0,0).rotateY(a));\n"
          "          for(let n=0;n<72;n++)ice(n/72*Math.PI*2+q()*.07,.198,.474,.02+Math.pow(q(),2)*.09,.0035+q()*.0025,0,1,1,0);\n"
          "          /* the wall leans out 1 in 7 (r .42 at .10 to .43 at .03): each curtain (a flattened column narrowing to a quarter) leans with it, its axis 1.5 mm outside the wall, its foot at least .05 */\n"
          "          for(let n=0;n<64;n++)ice(n/64*Math.PI*2+q()*.05,.418,.125,.045+q()*.029,.009+q()*.007,.25,.45,1.5+q()*.8,Math.atan(1/7));\n"
          "          const m=new THREE.Mesh(BGU.mergeGeometries(G,false),new THREE.MeshStandardMaterial({color:'#c4e3f4',transparent:true,opacity:.82,roughness:.15,flatShading:true,"
          "emissive:lit?'#5a7fb0':'#000000',emissiveIntensity:lit?.35:0}));m.renderOrder=1;g.add(m)}\n"),
  (A_TAP, TAP_STILL),
  (A_HW, "B(2*R-.03,.037,2*R-.03,winter?'#b4d8ec'/* [winterfountain] ice in winter (glossy: no snow on it) */:lit?'#3d6a86':'#7fc4e6',fx,.02,fz,{roughness:.1},false);"),
  (A_HJ0, "            if(!winter){/* [winterfountain] the jet is off in winter */const jm=new THREE.MeshStandardMaterial({color:'#e6f6ff',transparent:true,opacity:.6,roughness:.1}),jt="),
  (A_HJ1, "jt.position.y=.07+.075*u})}};"),
  (A_CF, "fountain:{t:'噴水広場',l:[['!冬','2段の噴水が、きらきら水を落とす広場です。'],['!冬','水面にひろがる波紋をながめていると、時間を忘れてしまいそう。'],"
         "['冬','冬の寒さで、2段の噴水がまるごと凍りついた広場です。'],['冬','水盤のふちから、つららがすだれのように下がっています。']]},"),
  (A_CH, "hall_fountain:{t:'市役所前の噴水',l:['市役所の前の広場にある、小さな噴水。',['!冬','待ち合わせの人や、ベンチでひと休みする人が、水の音を聞きながら過ごしています。'],"
         "['冬','冬のあいだは水がこおって、噴水もお休みです。']]},"),
 ],
 3: [
  (A_WM, "const stoneF='#cfc8ba',wM=winter?mat('#f2f5f8',{roughness:.95})/* [winterfountain] drained for the winter: snow lies in the basins */:" + WATER + ";"),
  (A_JS, JS_OFF), (A_JE, A_JE[:-1] + "}\n"),
  (A_TOP, A_TOP + "        if(winter){/* [winterfountain] 止めて水を抜いた (after Japanese park fountains stopped and drained for the winter): no water, snow in the basins, a cap of snow on the top */\n"
          "          g.userData.still=1;" + CAP + "}\n"),
  (A_TAP, TAP_STILL),
  (A_HW, "B(2*R-.03,winter?.028:.037,2*R-.03,winter?'#f2f5f8'/* [winterfountain] drained in winter: a layer of snow */:lit?'#3d6a86':'#7fc4e6',fx,.02,fz,{roughness:winter?.95:.1},false);"),
  (A_HJ0, "            if(!winter){/* [winterfountain] the jet is off in winter */const jm=new THREE.MeshStandardMaterial({color:'#e6f6ff',transparent:true,opacity:.6,roughness:.1}),jt="),
  (A_HJ1, "jt.position.y=.07+.075*u})}};"),
  (A_CF, "fountain:{t:'噴水広場',l:[['!冬','2段の噴水が、きらきら水を落とす広場です。'],['!冬','水面にひろがる波紋をながめていると、時間を忘れてしまいそう。'],"
         "['冬','冬のあいだは水を止めて、2段の噴水はひと休みしています。'],['冬','水をぬいた水盤には、雪がふんわり積もっています。']]},"),
  (A_CH, "hall_fountain:{t:'市役所前の噴水',l:['市役所の前の広場にある、小さな噴水。',['!冬','待ち合わせの人や、ベンチでひと休みする人が、水の音を聞きながら過ごしています。'],"
         "['冬','冬のあいだは水をぬいて、噴水もお休みです。']]},"),
 ],
}


def patch(s, v):
    for a, b in V.get(v, []):
        n = s.count(a)
        if n != 1:
            sys.exit(f'variant {v}: anchor x{n}: {a[:70]!r}')
        s = s.replace(a, b)
    return s


ap = argparse.ArgumentParser()
ap.add_argument('--src', default=os.path.join(ROOT, 'index.html'))
ap.add_argument('-o')
ap.add_argument('--variant', type=int, default=2, choices=[0, 1, 2, 3])
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
s = open(a.src, encoding='utf8').read()
if a.check:
    for v in V:
        patch(s, v)
    print('check ok: variants', ', '.join(map(str, V)))
    sys.exit(0)
if not a.o:
    sys.exit('need -o OUT')
o = os.path.realpath(a.o)
if o == ROOT or o.startswith(ROOT + os.sep):
    sys.exit('refusing to write under ' + ROOT)
open(o, 'w', encoding='utf8').write(patch(s, a.variant))
print('wrote', o, 'variant', a.variant)

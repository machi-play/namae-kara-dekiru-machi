#!/usr/bin/env python3
"""[peddetail] More detail on the pedestrian signal head (after pedsignal/fix_pedheads.py; same placing):
a figure in each lamp (standing in the red, walking in the green; the figure glows brightest, the
ground round it dimly), a dark face panel behind the two lamps, and a small visor over each lamp.
Usage: fix_peddetail.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "LMAT['p'+a+k]=new THREE.MeshStandardMaterial({color:'#2b2e33',emissive:k==='r'?'#ff2a14':'#00c9a7',emissiveIntensity:0,roughness:.4})}));"
A2 = "['r','g'].forEach(k=>['i','j'].forEach(a=>{" + A
B = ".forEach(([k,yy])=>M3(lampG,LMAT['p'+pa+k],0,yy,.015,ph));return ph},"
TEX = ("/* [peddetail] the lamps' figures: white on a dim ground, used as the glow's map (30 x 34 mm lamp) */"
       "const pfT=(()=>{const mk=w=>{const c=document.createElement('canvas');c.width=60;c.height=68;const x=c.getContext('2d');x.fillStyle='#4a4a4a';x.fillRect(0,0,60,68);x.fillStyle=x.strokeStyle='#ffffff';x.lineCap='round';x.lineJoin='round';"
       "x.beginPath();x.arc(w?33:30,13,6.5,0,6.283);x.fill();const ln=(lw,...p)=>{x.lineWidth=lw;x.beginPath();x.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.stroke()};"
       "if(w){ln(9,32,25,29,40);ln(6,29,41,38,50,40,61);ln(6,29,41,22,51,15,59);ln(5,32,26,41,33,46,39);ln(5,31,26,22,31,18,38)}"
       "else{ln(12,30,26,30,40);ln(6,26.5,42,26.5,61);ln(6,33.5,42,33.5,61);ln(4.5,21,24,20,41);ln(4.5,39,24,40,41)}"
       "const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};return {r:mk(0),g:mk(1)}})();")
A_NEW = A.replace("emissiveIntensity:0,", "emissiveMap:pfT[k],emissiveIntensity:0,")
B_NEW = (".forEach(([k,yy])=>{M3(lampG,LMAT['p'+pa+k],0,yy,.015,ph);"
         "/* [peddetail] a visor over each lamp, out 14 mm from the face */M3(visG,bodyM,0,yy+.0187,.021,ph)});"
         "/* [peddetail] the dark face panel behind the lamps, 1.5 mm proud of the body */M3(faceG,backM,0,0,.0145,ph);return ph},"
         "visG=new THREE.BoxGeometry(.036,.003,.014),faceG=new THREE.BoxGeometry(.038,.082,.002),")
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for k in (A2, B):
        if t.count(k) != 1: sys.exit('anchor x%d: %s' % (t.count(k), k[:50]))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    t = t.replace(A2, TEX + A2.replace(A, A_NEW)).replace(B, B_NEW)
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()

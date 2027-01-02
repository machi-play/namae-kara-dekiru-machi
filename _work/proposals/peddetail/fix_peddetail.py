#!/usr/bin/env python3
"""[peddetail] The pedestrian signal head after the owner's reference picture of the two real kinds
(same placing; after pedsignal/fix_pedheads.py). Light grey housing, a black hood round each lamp
with a visor over it (--frame sets their shade); the figures (standing in the red, walking in the green) are traced from
that picture (masks.json).
--variant 1 (電球式, bulb): a coloured ground (red / pale blue-green) with a white figure; the unlit
            lamp keeps a dimmer shade of its own colour and its figure (not black)
--variant 2 (LED式): a black ground, only the figure glows (red / green); the unlit figure stays a visible grey
--variant 3 (電球式, brighter grounds for daylight): as 1, but the unlit lamps are lighter, the lit
            green is a deeper blue-green under its white figure, and the glow is halved so the
            lit colour is not washed out by day
--frame a: black rim round each lamp and black visor (default)
--frame b: dark grey rim and visor, the rim thinner
--frame c: a thin dark rim, the visor in the housing's own light grey
Usage: fix_peddetail.py --frame d: a thin mid-grey rim, the visor in the housing's grey (no dark parts)
--frame e: no rim to see (it is the housing's grey), the visor in the housing's grey
Usage: fix_peddetail.py --variant 1|2|3 [--frame a|b|c|d|e] --src IN (--check | -o OUT)"""
import argparse, json, os, sys
A = "LMAT['p'+a+k]=new THREE.MeshStandardMaterial({color:'#2b2e33',emissive:k==='r'?'#ff2a14':'#00c9a7',emissiveIntensity:0,roughness:.4})}));"
A2 = "['r','g'].forEach(k=>['i','j'].forEach(a=>{" + A
B = "M3(phG,bodyM,0,0,0,ph);[['r',.021],['g',-.021]].forEach(([k,yy])=>M3(lampG,LMAT['p'+pa+k],0,yy,.015,ph));return ph},"
C = "LMAT['p'+a+'g'].emissiveIntensity=on?1.1:0;LMAT['p'+a+'r'].emissiveIntensity=PS[a]==='r'?1.1:0})"
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'masks.json')))  # the four figures, traced from the owner's reference picture (96 x 96 bits each, by trace_masks.py; the standing figures made left-right symmetric, the fine gaps at the arms and legs cut in)
V = {1: dict(house='#c9cccd', fr=M['br'], fg=M['bg'], r=['#7c2b20', '#bb9d82', '#e8432a', '#f7dba4'], g=['#3d6f76', '#a9c5c8', '#8fdcea', '#ffffff']),
     3: dict(house='#c9cccd', fr=M['br'], fg=M['bg'], glow=.3, r=['#a83a2c', '#dcbc9e', '#f04a30', '#fff0c8'], g=['#4f8f98', '#c6dcde', '#2bbfd8', '#ffffff']),
     2: dict(house='#c9cccd', fr=M['lr'], fg=M['lg'], r=['#1d1f21', '#6c6762', '#121314', '#f4623c'], g=['#1d1f21', '#626b66', '#121314', '#86f0b8'])}
F = {'a': dict(rim='#17181b', rimW=11, visor='#17181b'), 'b': dict(rim='#5a5f64', rimW=7, visor='#6e7378'), 'c': dict(rim='#3a3d41', rimW=5, visor='#c9cccd'),
     'd': dict(rim='#a4a9ad', rimW=5, visor='#c9cccd'), 'e': dict(rim='#c9cccd', rimW=4, visor='#c9cccd')}
D = "const phG=new THREE.BoxGeometry(.042,.088,.028),lampG=new THREE.BoxGeometry(.03,.034,.004),"
D_NEW = "const phG=new THREE.BoxGeometry(.042,.088,.028),lampG=new THREE.PlaneGeometry(.036,.037)/* [peddetail] nearly square lamps, as the real ones: the face is a plane on the front of a black hood box, so the figure shows on the front only (never squeezed along the box's sides) */,hoodBG=new THREE.BoxGeometry(.036,.037,.004),"
def tex(v):
    return ("/* [peddetail] the lamps' faces, 144 x 148 px: per colour [unlit, lit, glow]; the glow is the lit face at .6 with black round it. The figures are 96 x 96 bit masks traced from the reference picture */"
            "LMAT.pfT=(()=>{const V=%s,"
            "man=(x,bits,fg)=>{const s=atob(bits),c=document.createElement('canvas');c.width=c.height=96;const y=c.getContext('2d'),d=y.createImageData(96,96),C=new THREE.Color(fg);"
            "for(let i=0;i<9216;i++)if(s.charCodeAt(i>>3)>>(7-(i&7))&1){d.data[i*4]=C.r*255;d.data[i*4+1]=C.g*255;d.data[i*4+2]=C.b*255;d.data[i*4+3]=255}y.putImageData(d,0,0);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(c,13,13,118,122)},"
            "mk=(bg,fg,bits,gl)=>{const c=document.createElement('canvas');c.width=144;c.height=148;const x=c.getContext('2d');x.fillStyle=gl?'#000000':V.rim;x.fillRect(0,0,144,148);if(gl)x.globalAlpha=V.glow||.6;"
            "/* the lens inside the black hood's rim */x.fillStyle=bg;x.beginPath();x.roundRect(V.rimW,V.rimW,144-2*V.rimW,148-2*V.rimW,12);x.fill();man(x,bits,fg);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};"
            "return {r:[mk(V.r[0],V.r[1],V.fr),mk(V.r[2],V.r[3],V.fr),mk(V.r[2],V.r[3],V.fr,1)],g:[mk(V.g[0],V.g[1],V.fg),mk(V.g[2],V.g[3],V.fg),mk(V.g[2],V.g[3],V.fg,1)],house:V.house,visor:V.visor,rim:V.rim}})();"
            ) % json.dumps(v)
A_NEW = "LMAT['p'+a+k]=new THREE.MeshStandardMaterial({color:'#ffffff',map:LMAT.pfT[k][0],emissive:'#ffffff',emissiveMap:LMAT.pfT[k][2],emissiveIntensity:0,roughness:.4})}));"
B_NEW = ("M3(phG,phM,0,0,0,ph);[['r',.021],['g',-.021]].forEach(([k,yy])=>{M3(hoodBG,rimM,0,yy,.015,ph);M3(lampG,LMAT['p'+pa+k],0,yy,.0173,ph);"
         "/* [peddetail] the black visor over each lamp, out 9 mm from the face */M3(visG,visM,0,yy+.0202,.0185,ph)});return ph},"
         "/* [peddetail] the head's own housing colour */phM=mat(LMAT.pfT.house,{roughness:.6}),visM=mat(LMAT.pfT.visor,{roughness:.6}),rimM=mat(LMAT.pfT.rim,{roughness:.6}),visG=new THREE.BoxGeometry(.038,.003,.009),")
C_NEW = ("{const G=LMAT['p'+a+'g'],Rd=LMAT['p'+a+'r'],ro=PS[a]==='r';G.emissiveIntensity=on?1.1:0;Rd.emissiveIntensity=ro?1.1:0;"
         "/* [peddetail] the face drawn lit or unlit */G.map=LMAT.pfT.g[+on];Rd.map=LMAT.pfT.r[+ro]}})")
def main():
    p = argparse.ArgumentParser(); p.add_argument('--variant', type=int, choices=[1, 2, 3], required=True); p.add_argument('--frame', choices=['a', 'b', 'c', 'd', 'e'], default='a'); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for k in (A2, B, C, D):
        if t.count(k) != 1: sys.exit('anchor x%d: %s' % (t.count(k), k[:50]))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    t = t.replace(A2, tex(dict(V[a.variant], **F[a.frame])) + A2.replace(A, A_NEW)).replace(B, B_NEW).replace(C, C_NEW).replace(D, D_NEW)
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()

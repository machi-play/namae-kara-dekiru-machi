#!/usr/bin/env python3
"""[heartbed] winter look of the carpet bed in the heart plaza (ハートの広場), landmark 'heart' -- round 2 (fine, dense, evenly packed).

  python3 fix_heartbed.py --variant N -o OUT [--src index.html]   write the patched app to OUT (never the main app)
  python3 fix_heartbed.py --check [--src index.html]              only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  葉ボタンの密植: small kale rosettes packed edge to edge in staggered rows, one colour per band (city-park emblem beds in January)
  --variant 2  葉ボタンとビオラ: kale in a grid with a small viola in every gap, both in the band's colour family (the usual Japanese winter mixed bed)
  --variant 3  葉ボタンと雪: the same dense kale rows as 1, with a thin even lace of snow left in the gaps between the plants after a light fall

Base: main md5 156a9f1a53265d6492d426f38a45003c. Spring, summer and autumn are pixel-identical (the flower texture keeps its random stream).
Every replacement is exact-once; nothing draws from the town's random stream.
"""
import argparse, hashlib, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')
D = os.path.dirname(os.path.abspath(__file__))

# --- anchors (main 156a9f1a; also present in e91d) ---
A_CMT = ("blossoms packed in, or in winter ornamental kale (葉ボタン, Japan's winter bedding plant): frilled rosettes with a little snow caught on the rim, "
         "on the side the snow came from, so the pattern still shows */\n")
A_LOOP = ("            for(let i=0;i<Math.round(150*dens);i++){const px=q()*S,py=q()*S,r=4.2+q()*2.4,c=cols[Math.floor(q()*cols.length)],rot=q()*6.28,k2=r*2.55;\n"
          "              if(!winter){wrap(px,py,(u,v)=>{x.fillStyle=mix(c,'#000000',.16);")
A_KALE = ("                x.fillStyle=mix(c,'#fff3c4',.55);x.beginPath();x.arc(u,v,r*.26,0,6.2832);x.fill()});continue}\n"
          "              wrap(px,py,(u,v)=>{x.fillStyle=mix(c,'#cfe0c8',.22);for(let k=0;k<9;k++){const a=rot+k*.698;x.beginPath();x.arc(u+Math.cos(a)*k2*.72,v+Math.sin(a)*k2*.72,k2*.42,0,6.2832);x.fill()}\n"
          "                x.fillStyle=c;x.beginPath();x.arc(u,v,k2*.62,0,6.2832);x.fill();x.fillStyle=mix(c,'#ffffff',.35);x.beginPath();x.arc(u,v,k2*.28,0,6.2832);x.fill();\n"
          "                x.strokeStyle='rgba(246,249,252,.95)';x.lineWidth=2.2;x.beginPath();x.arc(u,v,k2*1.02,3.6,5.3);x.stroke()})}\n")
A_TEX_END = "t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return new THREE.MeshStandardMaterial({map:t,color:'#ffffff',roughness:.9})};\n"
A_BANDS_2 = "            exF(shp(Q),Y0,.04+.006*i,winter?ptex('#6f8f68',[c,c,mix(c,'#ffffff',.2)],1.25,3.6,0x61+i):ptex('#4f8f3e',[c,c,c,mix(c,'#ffffff',.3)],3.4,6,0x51+i))});\n"

# common to every variant: ptex draws flowers only (its winter kale branch, the source of the mess, goes)
COMMON = [
    (A_LOOP, A_LOOP.replace(",k2=r*2.55;", ";").replace("if(!winter){wrap(", "wrap(")),
    (A_KALE, "                x.fillStyle=mix(c,'#fff3c4',.55);x.beginPath();x.arc(u,v,r*.26,0,6.2832);x.fill()})}\n"),
    (A_CMT, "blossoms packed in */\n"),
]

# the winter texture, built per variant (only what that variant uses is emitted)
HEAD = ("          const wtex=(c,seed)=>{const S=256,cv=document.createElement('canvas');cv.width=cv.height=S;const x=cv.getContext('2d'),q=rng(seed),O='#5d7f6e',\n"
        "              at=(px,py,R,f)=>{for(const ox of [-S,0,S])for(const oy of [-S,0,S]){const u=px+ox,v=py+oy;if(u+R>0&&u-R<S&&v+R>0&&v-R<S)f(u,v)}},\n"
        "              kale=(px,py,R)=>{const rot=q()*6.28;R*=.92+q()*.16;at(px,py,R,(u,v)=>{x.fillStyle='rgba(30,40,32,.3)';x.beginPath();x.arc(u+.8,v+1.2,R,0,6.2832);x.fill();\n"
        "                x.fillStyle=mix(c,O,.42);for(let k=0;k<9;k++){const a=rot+k*.6981;x.beginPath();x.arc(u+Math.cos(a)*R*.62,v+Math.sin(a)*R*.62,R*.38,0,6.2832);x.fill()}\n"
        "                x.fillStyle=mix(c,O,.18);for(let k=0;k<7;k++){const a=rot+.45+k*.8976;x.beginPath();x.arc(u+Math.cos(a)*R*.4,v+Math.sin(a)*R*.4,R*.3,0,6.2832);x.fill()}\n"
        "                x.fillStyle=c;x.beginPath();x.arc(u,v,R*.36,0,6.2832);x.fill();x.fillStyle=mix(c,'#ffffff',.38);x.beginPath();x.arc(u,v,R*.14,0,6.2832);x.fill()})}")
VIOLA = (",\n              viola=(px,py,R,vc)=>{const rot=q()*6.28;at(px,py,R,(u,v)=>{x.fillStyle=vc;for(let k=0;k<5;k++){const a=rot+k*1.2566;x.beginPath();x.arc(u+Math.cos(a)*R*.5,v+Math.sin(a)*R*.5,R*.5,0,6.2832);x.fill()}\n"
         "                x.fillStyle='#f4d24a';x.beginPath();x.arc(u,v,R*.22,0,6.2832);x.fill()})}")
TAIL = ("\n            const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(6,6);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;"
        "return new THREE.MeshStandardMaterial({map:t,color:'#ffffff',roughness:.9})};\n")
ROWS = lambda ground, rk: (";\n            x.fillStyle=" + ground + ";x.fillRect(0,0,S,S);\n"
        "            for(let j=0;j<10;j++)for(let i=0;i<10;i++)kale((i+(j%2)*.5)*25.6+(q()-.5)*5,j*25.6+(q()-.5)*5," + rk + ");")

CMT = {
    1: ("          /* in winter ornamental kale (葉ボタン, Japan's winter bedding plant), planted as in a city park's emblem bed in January: small rosettes packed edge to edge\n"
        "             in staggered rows (as fine as the summer flowers), each a ring of leaves toward the kale's blue-green, the band's colour at its heart and a paler eye; the bed is kept swept */\n"),
    2: ("          /* in winter the usual Japanese mixed bed: ornamental kale (葉ボタン) in a grid with a small viola (ビオラ) in every gap between four of them, both in the band's colour family,\n"
        "             as fine as the summer flowers; the bed is kept swept */\n"),
    3: ("          /* in winter ornamental kale (葉ボタン), small rosettes in staggered rows as fine as the summer flowers, after a light fall: the snow has slid off the leaves\n"
        "             and lies only as a thin, even lace in the gaps between the plants */\n"),
}
TEX = {
    1: HEAD + ROWS("mix(mix(c,O,.4),'#26372c',.3)", "14.6") + TAIL,
    2: HEAD + VIOLA + ";\n            x.fillStyle=mix(mix(c,O,.4),'#26372c',.3);x.fillRect(0,0,S,S);const vc={'#6e1f4a':'#6a2c7a','#d0679b':'#f2a6c8','#8e1a3e':'#c0283f','#efe9d8':'#fbf7ea'}[c];\n"
        "            for(let j=0;j<8;j++)for(let i=0;i<8;i++){kale(i*32+(q()-.5)*4,j*32+(q()-.5)*4,15.4);viola((i+.5)*32+(q()-.5)*3,(j+.5)*32+(q()-.5)*3,8.6,vc)}" + TAIL,
    3: HEAD + ROWS("mix(SNW,c,.06)", "13.6") + TAIL,
}


def VAR(v):
    return COMMON + [
        (A_TEX_END, A_TEX_END + CMT[v] + TEX[v]),
        (A_BANDS_2, A_BANDS_2.replace("ptex('#6f8f68',[c,c,mix(c,'#ffffff',.2)],1.25,3.6,0x61+i)", "wtex(c,0x61+i)")),
    ]


def apply(h, reps):
    for a, b in reps:
        n = h.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]!r}')
        h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3])
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=os.path.join(D, 'index_orig.html'))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('src md5', hashlib.md5(src.encode()).hexdigest())
    if a.check:
        for v in (1, 2, 3):
            apply(src, VAR(v))
        print('check ok: every anchor of variants 1-3 found exactly once')
        return
    if a.variant is None or not a.out:
        sys.exit('need --variant N and -o OUT (or --check)')
    out = os.path.realpath(a.out)
    if out == MAIN_DIR or out.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under the main app folder')
    h = src if a.variant == 0 else apply(src, VAR(a.variant))
    open(a.out, 'w', encoding='utf-8').write(h)
    print('variant', a.variant, '->', a.out, hashlib.md5(h.encode()).hexdigest())


if __name__ == '__main__':
    main()

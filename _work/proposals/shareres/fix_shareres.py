#!/usr/bin/env python3
"""[shareres] 「まちを送る」: the town in the picture looks low-resolution. Three ways to give it more pixels.

  python3 fix_shareres.py --src IN --variant 1|2|3 --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_shareres.py --src IN --variant 1|2|3 -o OUT       write the patched app

Why it looks coarse now (measured through the app's own button, 結愛＆陽翔 「結翔川町」):
  * the island's render is NOT the weak part: it is drawn 2160 px across (2115×1267 px of island, 4× MSAA, pixel ratio 1 whatever the
    device's is) and scaled DOWN to 851×510 px into the picture (×0.40, high-quality smoothing). Nothing is scaled up.
  * the picture itself is only 1080×1350 px, and the town gets 851×510 of them: a house is about 45 px, a person 6 px. A phone shows
    1080 px across 1170..1290 of its own pixels (scaled up a little), and the first pinch to look at the town shows the pixels.
So the pixels have to come from a larger picture; the town's render already has them.

The variants (rising size and cost; the layout, the words and every drawing routine stay as they are: the picture is drawn through a
scale, so type and shapes come out sharp at the larger size, and the town is scaled down less):
  1  the picture 1620×2025 px (×1.5): the town about 1280 px across, from the same render.
  2  the picture 2160×2700 px (×2): the town about 1700 px across, from the same render (still scaled down, ×0.8 in the example;
     never up: at worst ×0.92 for a very wide, flat town).
  3  as 2, and the town rendered larger for it (up to 2880 px across / 5.3 million pixels instead of 2160 / 3 million, within what the
     GPU takes) with the two sun shadow maps at 4096 instead of 2048 for the still.

Cost (headless, software GL, four runs side by side: relative only; 結翔川町, from the tap to the PNG): 0: 12.3 s, 1: 12.1 s, 2: 11.5 s,
3: 17.9 s. The PNG's encoding: 0.3 / 0.5 / 0.6 / 0.8 s; its size 1.0..1.3 / 1.8..2.7 / 3.0..4.5 / 3.0..4.5 MB. 1 and 2 add only the
larger 2D canvas (13 / 23 MB instead of 6); 3 also renders 1.78 times the pixels (about 5 instead of 2.8 million, each with its 4× MSAA
buffers and the 2D copies) and holds two 4096 shadow maps (about 134 MB instead of 34) while the still is taken.

Guards: if the larger picture cannot be made (no 2D context, or no PNG comes back), the picture is made again at 1080×1350 as before.
Variant 3: the larger render is used only for a larger picture, only within min(4096, MAX_RENDERBUFFER_SIZE, MAX_TEXTURE_SIZE), and
if the GPU does not give a drawing buffer of the asked size (it clamps it when memory is short) the town is drawn again at the size
used before; the shadow maps go back to their size (and the large ones are freed) as soon as the still is taken.
The stage is untouched: R3.s6lens puts the renderer's size and pixel ratio back as before; no random number is drawn.

Inserted code is marked /* [shareres] ... */. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'
SCALE = {'1': '1.5', '2': '2', '3': '2'}

# the sheet: the picture's canvas, K times 1080×1350, drawn through a scale; at 1 again if that fails
A_SHOW = ("const cv=s6Cv(1080,1350);s6Card(cv.getContext('2d'),1080,1350,S);\n"
          "  cv.toBlob(b=>{if(!b||S!==s6S)return;s6B=b;")
B_SHOW = ("/* [shareres] the picture %s times as large (%s px): drawn through a scale, so the layout's numbers stay 1080×1350; if that size cannot be made, as before */"
          "const put=k=>{const cv=s6Cv(1080*k,1350*k),c=cv.getContext('2d');if(!c){if(k>1)put(1);return}c.scale(k,k);s6Card(c,1080,1350,S);\n"
          "  cv.toBlob(b=>{if(S!==s6S)return;if(!b){if(k>1)put(1);return}s6B=b;")
A_SHOWEND = "im.src=s6U;$('s6p').replaceChildren(im)},'image/png')};\n"
B_SHOWEND = "im.src=s6U;$('s6p').replaceChildren(im)},'image/png')};put(%s)};\n"

# variant 3: the island's larger render
A_OK = "  R3.s6ok=()=>!!world&&!RV&&!PRE&&!R3.busy;\n"
B_OK = A_OK + "  /* [shareres] the largest side the GPU renders */R3.s6max=Math.min(renderer.capabilities.maxTextureSize,renderer.getContext().getParameter(renderer.getContext().MAX_RENDERBUFFER_SIZE));\n"
A_SIZE = "renderer.setPixelRatio(1);renderer.setSize(W,H,false);composer.setPixelRatio(1);composer.setSize(W,H);camera.aspect=FW/FH;"
B_SIZE = (A_SIZE + "/* [shareres] fit: the GPU gave a drawing buffer of that size; o.sh: the sun shadow maps that large for the still */"
          "L.fit=renderer.getContext().drawingBufferWidth===W&&renderer.getContext().drawingBufferHeight===H;"
          "const sm=sun.shadow.mapSize.x,shm=z=>[sun,sunN].forEach(l=>{if(l.shadow.mapSize.x!==z){l.shadow.mapSize.set(z,z);if(l.shadow.map){l.shadow.map.dispose();l.shadow.map=null}}});if(o.sh)shm(Math.min(o.sh,R3.s6max));")
A_DONE = "    L.done=()=>{hid.forEach(x=>x.visible=true);"
B_DONE = A_DONE + "/* [shareres] */shm(sm);"
A_CUT = "const cut=(w,h,o,th)=>{const L=R3.s6lens(w,h,o),"
B_CUT = "const cut=(w,h,o,th)=>{const L=R3.s6lens(w,h,o);/* [shareres] no buffer of that size: nothing drawn */if(!L.fit){L.done();return null}const "
A_ISLE = "const s6Isle=(W,H,lift)=>{"
B_ISLE = "const s6Isle=(W,H,lift,K)=>{"
A_BIG = ("Q=Math.min(2160/w,Math.sqrt(3e6/(w*h)),4096/Math.max(w,h)),\n"
         "    g=cut(Math.round(w*Q),Math.round(h*Q),{...o,vo:[W*Q,H*Q,X*Q,Y*Q]},Math.round(4*Q));\n"
         "  return {cv:g.cv,A:g.A,sx:g.x,sy:g.y,sw:g.w,sh:g.h,w:g.w/Q,h:g.h/Q,birds}};")
B_BIG = ("/* [shareres] the island drawn a px across at most, n pixels at most, with shadow maps of sh (0: as on the stage); for a larger picture (K > 1) a larger render,"
         " and the one used before if the GPU does not take it */"
         "big=(a,n,sh)=>{const Q=Math.min(a/w,Math.sqrt(n/(w*h)),Math.min(4096,R3.s6max)/Math.max(w,h)),"
         "g=cut(Math.round(w*Q),Math.round(h*Q),{...o,sh,vo:[W*Q,H*Q,X*Q,Y*Q]},Math.round(4*Q));return g&&{g,Q}},\n"
         "    {g,Q}=(K>1&&big(2880,5.3e6,4096))||big(2160,3e6,0);\n"
         "  return {cv:g.cv,A:g.A,sx:g.x,sy:g.y,sw:g.w,sh:g.h,w:g.w/Q,h:g.h/Q,birds}};")
A_CALL = "const I=s6Isle(1200,1100,th.lift),"
B_CALL = "const I=s6Isle(1200,1100,th.lift,/* [shareres] how many times 1080×1350 the picture is */c.getTransform().a),"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', required=True, choices=['1', '2', '3'])
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    k = SCALE[a.variant]
    px = '%d×%d' % (round(1080 * float(k)), round(1350 * float(k)))
    reps = [(A_SHOW, B_SHOW % (k, px)), (A_SHOWEND, B_SHOWEND % k)]
    if a.variant == '3':
        reps += [(A_OK, B_OK), (A_SIZE, B_SIZE), (A_DONE, B_DONE), (A_CUT, B_CUT), (A_ISLE, B_ISLE), (A_BIG, B_BIG), (A_CALL, B_CALL)]
    t = open(a.src, encoding='utf8').read()
    for old, new in reps:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor occurs %d times (must be 1): %r' % (n, old[:90]))
    if a.check:
        print('ok')
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    for old, new in reps:
        t = t.replace(old, new)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()

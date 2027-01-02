#!/usr/bin/env python3
"""[sharesnow] 「まちを送る」: in the picture of a SNOW town the marks beside the name give way to snow crystals.

  python3 fix_sharesnow.py --src IN --variant 1|2|3 --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharesnow.py --src IN --variant 1|2|3 -o OUT       write the patched app

A snow town is one for which the picture already draws its round flakes: T.fx.has('snow') && T.season==='冬' (the app's own condition
for falling snow), at any time of day. For such a town the marks beside the name (the day's and morning's rays, the dusk's and night's
small stars) are not drawn; white six-armed crystals stand in their place, the same left and right of the name. They are our own
drawing (canvas strokes with round ends: six arms, side branches, a hexagon round the middle), flat, no blur.
So that white shows on every sky: by day and in the morning a deeper-blue edge and a blue shadow set off down and to the right; at dusk
a warm brown shadow; at night plain white.

  --variant 1   one crystal each side, where the marks were (116 px across): arms, one pair of branches, the hexagon.
  --variant 2   a large and a small crystal each side (112 and 52 px; the small one above the large one, further out: below it the night's moon stands;
                in a dusk town with the first star 一番星 the small one is below instead), the large one richer (two pairs
                of branches) and both turned a little, mirrored left and right.
  --variant 3   variant 2, and three tiny crystals in the upper sky (left edge, right of the label, right edge); the round flakes
                above the foot of 「〜のまち」 are halved, so the title's sky is calmer.
In all three the round flakes keep off the crystals (as they already keep off the words), and the two sky things that stood in the
crystals' place move aside in a snow town: the shooting star's streak (満天の星) and, beside a name of three characters or more, 一番星.

Other towns: nothing changes (the code asks the snow condition first). No random number is drawn and the town is not touched: the
crystals' places follow from the name's width, as the marks' did.
Inserted code is marked /* [sharesnow] ... */. It applies on its own and together with fix_sharetitle.py (any variant),
fix_sharesky.py and fix_sharetags.py, in any order. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

# the crystals [x, y, radius, turn (rad), and with more than one design: rich] from the picture's width W and the name's width nw; l, r: the marks' corners moved out
AT = {
    '1': "[[l,y,58,0],[r,y,58,0]]",
    '2': "[[l,y,56,.16,1],[l-e,y+f,26,-.2,0],[r,y,56,-.16,1],[r+e,y+f,26,.2,0]]",
}
AT['3'] = AT['2'][:-1] + ",[40,262,15,.2,0],[W-236,50,13,-.1,0],[W-40,330,13,.3,0]]"
# the branches along an arm [place, length] as shares of the radius
BR = {'1': "[[.64,.27]]", '2': "(rich?[[.5,.3],[.76,.19]]:[[.64,.27]])"}
BR['3'] = BR['2']
THIN = {'1': "", '2': "", '3': "||y<L.whoY+24&&i%2"}
DOC3 = {'1': "", '2': "", '3': "; above the foot of 「〜のまち」 every second flake is left out"}

A_CARD = "T=S.T,th=S6TH[T.time]||S6TH.昼,sk=th.sky"
A_WHO = "/* whose town, between two thin lines */"
A_FLAKE = "if(inb(x,y,r+4))continue;if(T.time!=='夜')dot("
A_SNOW = "/* 雪: round soft flakes over the sky (white; at night the app's dimmer blue-white), none on the words */"
A_STAR1 = "/* 流れ星: a thin white streak down the top left corner, its tail fading behind its head */"
A_STAR2 = "c.lineTo(112,128);c.stroke();dot(112,128,8,'255,255,255',.95)}"
A_ESTAR = "c.drawImage(m,W-96-80,84-80,160,160)}"
A_SPARK = "/* [share6] short strokes (colour col) sparkling out from the corner (x,y) of the name"


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, v):
    rich = v != '1'
    TT = ",T" if rich else ""
    code = ("/* [sharesnow] a snow town's picture (the town the round flakes are drawn for): snow crystals beside the name instead of the marks.\n"
            "   s6SnowAt: the crystals [x, y, radius, turn%s] for" % (", rich" if rich else "") + " the picture's width and the name's width, the same left and right, where the marks stood;\n"
            "   S6SN: what sets the white off on each time's sky [shadow, edge] (none: null); s6Flake: one crystal, six arms with side branches and a hexagon round the middle */\n"
            "const s6Snowy=T=>T.fx.has('snow')&&T.season==='冬',\n"
            "  s6SnowAt=(W,nw" + (",T" if rich else "") + ")=>{const y=S6L.nameY-62,l=Math.max(128,W/2-nw/2+24)-58,r=Math.min(W-128,W/2+nw/2-24)+58"
            + (",/* the small ones above and further out (below, the night's moon stands); under the first star of a dusk town below */[e,f]=T.time==='夕方'&&T.cv.has('estar')?[14,98]:[40,-84]" if rich else "")
            + ";return " + AT[v] + "},\n"
            "  S6SN={昼:['rgba(52,118,196,.5)','#5a9ad6'],朝:['rgba(52,118,196,.5)','#5a9ad6'],夕方:['rgba(140,56,36,.4)',null],夜:[null,null]},\n"
            "  s6Flake=(c,x,y,R,rot," + ("rich," if rich else "") + "[sh,ed])=>{const w=Math.max(3.4,R*" + ("(rich?.105:.13)" if rich else ".13") + "),d=a=>[Math.cos(a)*R,Math.sin(a)*R],\n"
            "    path=()=>{c.beginPath();for(let k=0;k<6;k++){const a=k*Math.PI/3-Math.PI/2,[u,v]=d(a),[p,q]=d(a+Math.PI/3);c.moveTo(0,0);c.lineTo(u,v);c.moveTo(u*.3,v*.3);c.lineTo(p*.3,q*.3);\n"
            "      " + BR[v] + ".forEach(([t,n])=>[-1,1].forEach(s=>{const [e,f]=d(a+s*Math.PI/3);c.moveTo(u*t,v*t);c.lineTo(u*t+e*n,v*t+f*n)}))}};\n"
            "    [[sh,w,R*.08],[ed,w+5,0],['#fff',w,0]].forEach(([col,lw,o])=>{if(!col)return;c.save();c.translate(x+o,y+o*1.3);c.rotate(rot);c.lineCap=c.lineJoin='round';c.strokeStyle=col;c.lineWidth=lw;path();c.stroke();c.restore()})};\n")
    t = rep(t, A_SPARK, code + A_SPARK)
    t = rep(t, A_CARD, "T=S.T,th=(t=>/* [sharesnow] no marks beside a snow town's name */s6Snowy(T)?{...t,mk:null}:t)(S6TH[T.time]||S6TH.昼),sk=th.sky")
    t = rep(t, A_WHO, "/* [sharesnow] */if(s6Snowy(T))s6SnowAt(W,nw%s).forEach(f=>s6Flake(c,...f,S6SN[T.time]||S6SN.昼));\n  " % TT + A_WHO)
    t = rep(t, A_SNOW, A_SNOW[:-3] + "; [sharesnow] none on the crystals beside the name" + DOC3[v] + " */const sn=s6SnowAt(W,nw%s);" % TT)
    # the sky's two things that stood where the crystals stand now give way in a snow town; wide: a name of three characters or more
    t = rep(t, A_STAR1, A_STAR1 + "c.save();/* [sharesnow] in a snow town the streak keeps off the crystals: beside a wide name further right and up, beside a short one further left */"
            "if(s6Snowy(T))c.translate(...(nw>700?[50,-24]:[-90,0]));")
    t = rep(t, A_STAR2, A_STAR2[:-1] + ";c.restore()}")
    t = rep(t, A_ESTAR, "c.drawImage(m,W-96-80+ex,84-80+ey,160,160)}")
    t = rep(t, "if(T.time==='夕方'&&cv.has('estar')){/* 一番星, as the app draws it:", "if(T.time==='夕方'&&cv.has('estar')){/* [sharesnow] beside a snow town's wide name the star stands further left, clear of the crystals */"
            "const [ex,ey]=s6Snowy(T)&&nw>700?[-112,-20]:[0,0];/* 一番星, as the app draws it:")
    t = rep(t, A_FLAKE, "if(inb(x,y,r+4)||sn.some(([a,b,R])=>Math.hypot(x-a,y-b)<R+r+6)" + THIN[v] + ")continue;if(T.time!=='夜')dot(")
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', choices=['1', '2', '3'], required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read(), a.variant)
    if a.check:
        print('ok'); return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.abspath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')


main()

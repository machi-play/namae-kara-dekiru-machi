#!/usr/bin/env python3
"""「まちを送る」: the town's own sky in the picture that is sent, for the sky things the picture did not show yet.

  python3 fix_sharesky.py --src IN --check [--variant 0|1|2] [--comet 1|2] [--comethead 1|2|3] [--dipper 0|1|2|3]    verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharesky.py --src IN -o OUT [--variant 0|1|2] [--comet 1|2] [--comethead 1|2|3] [--dipper 0|1|2|3]     write the patched app

  --variant 0   the comet alone (the base change: everything else in the picture stays as it is now)
  --variant 1   the comet, and the modest clouds for a 雲 town (default)
  --variant 2   the comet, the bolder clouds for a 雲 town, and a dusk town's setting sun
  --dipper 0|1|2|3  where 北斗七星 (斗) stands: 0 as now (default: the largest figure that fits in open sky, which is beside the island);
                1 a little higher: beside the name on the right when it fits there; 2 as high as it goes: beside the label in the top
                right corner; 3 between 0 and 1: as 1, but the figure may shrink only to three quarters of the largest
                that fits, and it may stand in the sky right beside a short 「〜のまち」 line (so it stays large; it stays as in 0 where nothing higher is free at that size, as under a long line). With 1, 2 and 3 a smaller figure is taken only when it stands at least 40 px higher than a larger one (down to
                a figure of 200 where nothing larger is free); the shape and the Pole Star's place in it stay. It then also keeps clear of the
                fireworks and further from the marks beside the name, and the comet keeps clear of the figure's own box instead of the whole right half
  --comet 1|2  the comet's size, whatever the variant: 1 small, 2 up to about twice as long and
                brighter (default: 2 with --variant 2, else 1). Same search for its place
  --comethead 1|2|3  the round head at the comet's tip: 1 as it was (default), 2 its core 1.5 times as large, 3 twice (its glow 1.3 and
                1.6 times; the straight tail as wide as the core's middle where it leaves the head, thinning to its old width; the tails'
                length is unchanged). The place is searched with the head's own extent kept clear
  The comet's head stays inside the picture and well away from the island (60 px of sky between its glow and the island's outline);
  its tail may run off the picture's left or top edge.

  The moon (every variant): a night picture showed it unless the name asked for none (朔) or for 満天の星 without a moon. Now it is also
  left out when the sky holds a comet (彗) or the Big Dipper (斗) and the name does not bring the moon itself (三 = 三日月の夜, or
  anything that makes 月の夜: 月夜宵朧闇暗夢憂…); fix_sharefire.py adds the fireworks to that. A plain night keeps its moon. The
  comet and the Dipper keep clear of the moon only when it is drawn.

What was missing (the picture already shows fireworks, the starry sky, the Milky Way, the shooting star, the Big Dipper, the moon's
shape, the first star, snow, the rainbow and cloudless / broken-cloud skies):
  * ほうき星 (a name with 彗, at night): the app's sky has a comet, the picture had none.
  * 雲の流れる空 (a name with 雲, which keeps its clouds): the picture had the same two clouds as any town.
  * (variant 2 only) the setting sun of a dusk town: the app's sky has the sun's disc low in its glow, the picture only the warm colours.

Variant 1 (modest): a small comet (bright head, a thin straight bluish tail and a short curved cream tail, as the app's comet has them:
  tails up and to the left) in open sky; two more small clouds for a 雲 town (placed from the
  two clouds' own height, so they go down with them where the picture's title look lowers the clouds).
Variant 2 (bolder): the comet up to about twice as long and brighter ; a 雲 town's two clouds larger with four small ones round them;
  and a dusk town's sun, a pale orange disc in its glow low on the left, behind the island.

Everything is drawn before the words and the island, and the comet is only put where it is clear of the words, the marks beside the
name, the island, the moon, the fireworks and (with 斗) the right half where the Dipper stands (with --dipper 1|2: the Dipper's own box); if no such place exists it is left out.
Places follow from fixed formulas: no random number is drawn, the town itself is untouched. Towns without these sky things get the
same picture as before. Inserted code is marked /* [sharesky] ... */. Every anchor must occur exactly once in IN.
It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

# the comet's sizes: lengths tried (px, longest first), its brightness, its tails' width. Per variant: the clouds added for a 雲 town
COMETS = {'1': dict(len='[230,190,150]', a='.8', w='.13'), '2': dict(len='[430,360,300,240,180]', a='1', w='.17')}
# the head's sizes: its core, its glow
HEADS = {'1': ('1', '1'), '2': ('1.5', '1.3'), '3': ('2', '1.6')}
V = {
    '0': None,
    '1': dict(cloud="[84,L.cloudY-152,.3*L.cloudS],[W-78,L.cloudY-174,.28*L.cloudS]", big='1'),
    '2': dict(cloud="[84,L.cloudY-152,.36*L.cloudS],[W-78,L.cloudY-174,.32*L.cloudS],[330,L.cloudY-40,.34*L.cloudS],[W-350,L.cloudY-52,.3*L.cloudS]", big='1.18'),
}

A_CLS = ":[[120,L.cloudY,L.cloudS],[W-110,L.cloudY+20,.82*L.cloudS]],"
A_DRAW = "  cls.forEach(([x,y,s])=>s6Cloud(c,x,y,s,th.cl));\n"

COMET = r"""  if(n&&cv.has('comet')){/* [sharesky] ほうき星 (彗): its head and its tail up and to the left, as in the app; as long as fits in open sky, its tail cut by the picture's edge if need be
      (clear of the words, the marks beside the name, the island, the moon, the fireworks, and with 斗 the right half, the Dipper's), nearest the upper left (with 斗: the lower right); none if nothing fits */
    const u=[-.82,-.57],v=[-.57,.82],at=(x,y,l,s,w)=>[x+(u[0]*s+v[0]*w)*l,y+(u[1]*s+v[1]*w)*l],@DEFS@
      mk=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)]@FW@,
      /* a point off the picture's left or top edge is free: the tail may be cut there */ok=(x,y)=>x<0||y<0||x<W-24&&y<cy-20&&!inb(x,y,14)&&!(moon&&Math.hypot(x-(dip?104:W-104),y-306)<=110)&&!mk.some(m=>Math.abs(x-m)<90&&Math.abs(y-L.nameY+50)<80)&&!fw.some(([a,b,r])=>Math.hypot(x-a,y-b)<r)
        &&!(@DIPZ@)&&![[0,0],[14,0],[-14,0],[0,14],[0,-14]].some(([a,b])=>isle(x+a,y+b)),tg=dip?[W*.75,470]:[W*.24,400],@PTS@;
    let P=null;for(const l of @LEN@){for(let y=60;y<iy+ih*.55;y+=10)for(let x=40;x<W-40;x+=10){if(!far(x,y,l)||!pts.every(([s,w])=>ok(...at(x,y,l,s,w))))continue;
        const d=Math.hypot(x+u[0]*l*.5-tg[0],y+u[1]*l*.5-tg[1]);if(!P||d<P[3])P=[x,y,l,d]}if(P)break}
@DRAW@"""

FW = "fw=fx.has('fireworks')?[[150,L.whoY+150,150],[W-150,L.whoY+190,140],[W-100,92,90]]:[]"
# the Dipper's own search (replaced with --dipper 1|2), its clearance test, its fallback place, and the line before it
A_DIP = "let P=null;for(const u of [430,380,330,280,240]){for(let y=L.labelY+L.labelH+24;y<iy+ih*.45&&!P;y+=10)for(let x=W-30-.45*u;x>=30&&!P;x-=10)if(R.every(([a,b])=>ok(x+a*u,y+b*u)))P=[x,y,u];if(P)break}"
A_DOK = "ok=(x,y)=>x>24&&x<W-24&&y>24&&y<cy-20&&!inb(x,y,16)&&Math.hypot(x-104,y-306)>80"
A_DFB = "if(!P)P=[W-150,36,240];"
A_DVAR = "dip=n&&cv.has('dipper');"
# the moon: its condition where it is drawn, the Dipper's distance from it, and the one condition that replaces them
A_MOON = "  if(n&&!cv.has('nomoon')&&(!fx.has('stars')||cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3])))){/* the moon, cut"
A_DMOON = "Math.hypot(x-104,y-306)>80"
MOON = ("dip=n&&cv.has('dipper'),/* [sharesky] the moon is drawn as before when the name brings it (三, 月の夜); otherwise only when the sky holds nothing else of its own (no 満天の星 as before, and now no comet, no Dipper) */"
        "moon=n&&!cv.has('nomoon')&&(cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3]))||!fx.has('stars')&&!cv.has('comet')&&!dip)")
DIPPER = {'1': "L.nameY-60", '2': "24", '3': "L.nameY-60"}

# the comet: what the search needs (helper, the points kept clear) and the drawing
STYLE = ('mid=s=>.3*s*s,', "/* checked round the head and along the straight tail and the curved tail's outer edge */pts=[[-.1*@HG@,0],[0,.1*@HG@],[0,-.1*@HG@],...[...Array(11)].flatMap((_,i)=>[[i/10,0],[i/10,mid(i/10)+@W@*i/10]])],\n      /* the head keeps 60 px of sky between its glow and the island */far=(x,y,l)=>[1,.5].every(q=>[...Array(12)].every((_,k)=>!isle(x+Math.cos(k*Math.PI/6)*(l*.15*@HG@+60)*q,y+Math.sin(k*Math.PI/6)*(l*.15*@HG@+60)*q)))", "    if(P){const [x,y,l]=P,e=at(x,y,l,1,0),fade=(col,a)=>{const g=c.createLinearGradient(x,y,e[0],e[1]);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);return g};\n      /* the curved tail: eight fans, each narrower, so that it is soft at its edges and brightest along its middle */[1,.88,.76,.64,.52,.4,.28,.16].forEach(k=>{c.fillStyle=fade('255,240,204',.13*@A@);c.beginPath();c.moveTo(x,y);\n        for(let i=1;i<=12;i++)c.lineTo(...at(x,y,l,i/12,mid(i/12)+@W@*k*i/12));for(let i=12;i>=1;i--)c.lineTo(...at(x,y,l,i/12,mid(i/12)-@W@*.45*k*i/12));c.fill()});\n      /* the straight tail: as wide as the head's core where it leaves it, thin at its far end */c.fillStyle=fade('176,204,255',.75*@A@);c.beginPath();c.moveTo(...at(x,y,l,0,.008*@HC@));c.lineTo(...at(x,y,l,1,.008));c.lineTo(...at(x,y,l,1,-.008));c.lineTo(...at(x,y,l,0,-.008*@HC@));c.fill();\n      dot(x,y,l*.15*@HG@,'255,246,220',@A@);c.fillStyle='#fffdf6';c.beginPath();c.arc(x,y,l*.022*@HC@,0,7);c.fill()}}\n")

SUN = r"""  if(T.time==='夕方'){/* [sharesky] 夕日: the setting sun, a pale orange disc in its glow, low on the left (the app's west), behind the island */const x=128,y=cy-112,g=c.createRadialGradient(x,y,0,x,y,230),d=c.createRadialGradient(x,y,0,x,y,46);
    [[0,.7],[.3,.34],[1,0]].forEach(([s,a])=>g.addColorStop(s,`rgba(255,206,140,${a})`));c.fillStyle=g;c.fillRect(x-230,y-230,460,460);d.addColorStop(0,'#fff3cf');d.addColorStop(.55,'#ffdc98');d.addColorStop(1,'#ffc06e');c.fillStyle=d;c.beginPath();c.arc(x,y,46,0,7);c.fill()}
"""


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, variant, comet, dipper, head='1'):
    if '[sharefire]' in t:
        sys.exit('apply fix_sharesky.py before fix_sharefire.py (the illustrated fireworks take the comet\'s place from this script\'s code)')
    p, k = V[variant], COMETS[comet or ('2' if variant == '2' else '1')]
    defs, pts, draw = STYLE
    comet = COMET.replace('@DEFS@', defs).replace('@PTS@', pts).replace('@DRAW@', draw).replace('@LEN@', k['len']).replace('@A@', k['a']).replace('@W@', k['w']).replace('@HC@', HEADS[head][0]).replace('@HG@', HEADS[head][1])
    if dipper == '0':
        comet = comet.replace('@FW@', ',' + FW).replace('@DIPZ@', 'dip&&x>W/2&&y<iy+ih*.45')
    else:
        comet = comet.replace('@FW@', '').replace('@DIPZ@', 'dip&&x>dq[0]-30&&x<dq[2]+30&&y>dq[1]-30&&y<dq[3]+30')
        t = rep(t, A_DVAR, A_DVAR[:-1] + ",/* [sharesky] the fireworks' circles; the Dipper's box once it is placed */" + FW + ",dq=[];")
        t = rep(t, A_DOK, A_DOK + "&&!fw.some(([a,b,r])=>Math.hypot(x-a,y-b)<r)&&/* the whole of the marks beside the name */!mk.some(m=>Math.abs(x-m)<112&&Math.abs(y-L.nameY+60)<92)")
        t = rep(t, A_DIP, "let P=null;/* [sharesky] higher: searched from further up; a smaller figure only if it stands 40 px higher than a larger one */%sfor(const u of [430,380,330,280,240,200]){%slet F=null;"
                "for(let y=%s;y<iy+ih*.45&&!F;y+=10)for(let x=W-30-.45*u;x>=30&&!F;x-=10)if(R.every(([a,b])=>ok(x+a*u,y+b*u)))F=[x,y,u];if(F&&(!P||F[1]<P[1]-40))P=F}" % (('let m=0;', "/* no smaller than three quarters of the largest that fits */if(u<m*.75)break;", DIPPER[dipper]) if dipper == '3' else ('', '', DIPPER[dipper])))
        if dipper == '3':
            t = rep(t, "if(F&&(!P||F[1]<P[1]-40))P=F}", "if(F){m=m||u;if(!P||F[1]<P[1]-40)P=F}}")
            # the sky beside a short 「〜のまち」 line is free for the figure: the line's own width (from its length, generously) instead of the full-width box
            t = rep(t, A_DOK, A_DOK.replace("!inb(x,y,16)", "!box.slice(0,2).some(b=>x>b[0]-16&&x<b[2]+16&&y>b[1]-16&&y<b[3]+16)&&/* [sharesky] whose town: only as wide as the line is */!(Math.abs(x-W/2)<Math.min(390,[...(T.two?T.A.n+'＆'+T.B.n:T.A.n)].length*28+248)+16&&y>L.whoY-68&&y<L.whoY+34)"))
        t = rep(t, A_DFB, A_DFB + "dq.push(P[0],P[1],P[0]+.45*P[2],P[1]+.36*P[2]);")
    t = rep(rep(rep(t, "dip=n&&cv.has('dipper')", MOON), A_MOON, "  if(moon){/* the moon, cut"), A_DMOON, "!(moon&&Math.hypot(x-104,y-306)<=80)")
    if not p:
        return rep(t, A_DRAW, comet + A_DRAW)
    # a 雲 town: more clouds (variant 2: its two clouds larger too); other towns: the list as before
    cls = (":(k=>[[120,L.cloudY,L.cloudS*k],[W-110,L.cloudY+20,.82*L.cloudS*k],.../* [sharesky] 雲の流れる空 (雲): more clouds */(k>0?[%s]:[])])(T.hits.some(q=>q.src==='雲')?%s:0),"
           % (p['cloud'], p['big'])).replace('L.cloudS*k]', 'L.cloudS*(k||1)]')
    t = rep(t, A_CLS, cls)
    return rep(t, A_DRAW, comet + (SUN if variant == '2' else '') + A_DRAW)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', choices=sorted(V), default='1')
    ap.add_argument('--comet', choices=sorted(COMETS))
    ap.add_argument('--comethead', choices=sorted(HEADS), default='1')
    ap.add_argument('--dipper', choices=['0', '1', '2', '3'], default='0')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read(), a.variant, a.comet, a.dipper, a.comethead)
    if a.check:
        print('ok')
        return
    if not a.out:
        sys.exit('give -o OUT or --check')
    if os.path.realpath(a.out).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.out, 'w', encoding='utf8').write(t)
    print('wrote', a.out)


if __name__ == '__main__':
    main()

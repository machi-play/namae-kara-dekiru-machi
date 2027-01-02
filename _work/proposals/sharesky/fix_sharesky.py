#!/usr/bin/env python3
"""「まちを送る」: the town's own sky in the picture that is sent, for the sky things the picture did not show yet.

  python3 fix_sharesky.py --src IN --check [--variant 0|1|2] [--comet 1|2|3|4] [--dipper 0|1|2]    verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharesky.py --src IN -o OUT [--variant 0|1|2] [--comet 1|2|3|4] [--dipper 0|1|2]     write the patched app

  --variant 0   the comet alone (the base change: everything else in the picture stays as it is now)
  --variant 1   the comet, and the modest clouds for a 雲 town (default)
  --variant 2   the comet, the bolder clouds for a 雲 town, and a dusk town's setting sun
  --dipper 0|1|2  where 北斗七星 (斗) stands: 0 as now (default: the largest figure that fits in open sky, which is beside the island);
                1 a little higher: beside the name on the right when it fits there; 2 as high as it goes: beside the label in the top
                right corner. With 1 and 2 a smaller figure is taken only when it stands at least 40 px higher than a larger one (down to
                a figure of 200 where nothing larger is free); the shape and the Pole Star's place in it stay. It then also keeps clear of the
                fireworks and further from the marks beside the name, and the comet keeps clear of the figure's own box instead of the whole right half
  --comet 1|2|3|4  the comet's look and size, whatever the variant: 1 small and whole inside the picture, 2 up to about twice as long and
                brighter (default: 2 with --variant 2, else 1); 3 and 4: the same two sizes drawn flat, as an illustration (a round head:
                white core, pale cyan ring, one halo; five tapered streaks in white, pale sky and cyan fanning out up and to the left;
                three small sparkles), to go with the illustrated fireworks of fix_sharefire.py. Same search for its place

What was missing (the picture already shows fireworks, the starry sky, the Milky Way, the shooting star, the Big Dipper, the moon's
shape, the first star, snow, the rainbow and cloudless / broken-cloud skies):
  * ほうき星 (a name with 彗, at night): the app's sky has a comet, the picture had none.
  * 雲の流れる空 (a name with 雲, which keeps its clouds): the picture had the same two clouds as any town.
  * (variant 2 only) the setting sun of a dusk town: the app's sky has the sun's disc low in its glow, the picture only the warm colours.

Variant 1 (modest): a small comet, whole inside the picture (bright head, a thin straight bluish tail and a short curved cream tail, as the app's comet has them:
  tails up and to the left) in open sky; two more small clouds for a 雲 town (placed from the
  two clouds' own height, so they go down with them where the picture's title look lowers the clouds).
Variant 2 (bolder): the comet up to about twice as long and brighter (its fading tail may run off the left edge); a 雲 town's two clouds larger with four small ones round them;
  and a dusk town's sun, a pale orange disc in its glow low on the left, behind the island.

Everything is drawn before the words and the island, and the comet is only put where it is clear of the words, the marks beside the
name, the island, the moon, the fireworks and (with 斗) the right half where the Dipper stands (with --dipper 1|2: the Dipper's own box); if no such place exists it is left out.
Places follow from fixed formulas: no random number is drawn, the town itself is untouched. Towns without these sky things get the
same picture as before. Inserted code is marked /* [sharesky] ... */. Every anchor must occur exactly once in IN.
It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

# the comet's sizes: lengths tried (px, longest first), its brightness, its tails' width, how far left it may reach (size 2: its
# fading tail may run off the picture's left edge). Per variant: the clouds added for a 雲 town
COMETS = {'1': dict(len='[230,190,150]', a='.8', w='.13', x0='24', style='soft'), '2': dict(len='[430,360,300,240,180]', a='1', w='.17', x0='-400', style='soft'),
          '3': dict(len='[230,190,150]', a='', w='', x0='24', style='flat'), '4': dict(len='[430,360,300,240,180]', a='', w='', x0='-400', style='flat')}
V = {
    '0': None,
    '1': dict(cloud="[84,L.cloudY-152,.3*L.cloudS],[W-78,L.cloudY-174,.28*L.cloudS]", big='1'),
    '2': dict(cloud="[84,L.cloudY-152,.36*L.cloudS],[W-78,L.cloudY-174,.32*L.cloudS],[330,L.cloudY-40,.34*L.cloudS],[W-350,L.cloudY-52,.3*L.cloudS]", big='1.18'),
}

A_CLS = ":[[120,L.cloudY,L.cloudS],[W-110,L.cloudY+20,.82*L.cloudS]],"
A_DRAW = "  cls.forEach(([x,y,s])=>s6Cloud(c,x,y,s,th.cl));\n"

COMET = r"""  if(n&&cv.has('comet')){/* [sharesky] ほうき星 (彗): its head and its tail up and to the left, as in the app; as long as fits in open sky
      (clear of the words, the marks beside the name, the island, the moon, the fireworks, and with 斗 the right half, the Dipper's), nearest the upper left (with 斗: the lower right); none if nothing fits */
    const u=[-.82,-.57],v=[-.57,.82],at=(x,y,l,s,w)=>[x+(u[0]*s+v[0]*w)*l,y+(u[1]*s+v[1]*w)*l],@DEFS@
      mk=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)]@FW@,
      ok=(x,y)=>x>@X0@&&x<W-24&&y>24&&y<cy-20&&!inb(x,y,14)&&Math.hypot(x-(dip?104:W-104),y-306)>110&&!mk.some(m=>Math.abs(x-m)<90&&Math.abs(y-L.nameY+50)<80)&&!fw.some(([a,b,r])=>Math.hypot(x-a,y-b)<r)
        &&!(@DIPZ@)&&![[0,0],[14,0],[-14,0],[0,14],[0,-14]].some(([a,b])=>isle(x+a,y+b)),tg=dip?[W*.75,470]:[W*.24,400],@PTS@;
    let P=null;for(const l of @LEN@){for(let y=60;y<iy+ih*.55;y+=10)for(let x=40;x<W-40;x+=10){if(!pts.every(([s,w])=>ok(...at(x,y,l,s,w))))continue;
        const d=Math.hypot(x+u[0]*l*.5-tg[0],y+u[1]*l*.5-tg[1]);if(!P||d<P[3])P=[x,y,l,d]}if(P)break}
@DRAW@"""

FW = "fw=fx.has('fireworks')?[[150,L.whoY+150,150],[W-150,L.whoY+190,140],[W-100,92,90]]:[]"
# the Dipper's own search (replaced with --dipper 1|2), its clearance test, its fallback place, and the line before it
A_DIP = "let P=null;for(const u of [430,380,330,280,240]){for(let y=L.labelY+L.labelH+24;y<iy+ih*.45&&!P;y+=10)for(let x=W-30-.45*u;x>=30&&!P;x-=10)if(R.every(([a,b])=>ok(x+a*u,y+b*u)))P=[x,y,u];if(P)break}"
A_DOK = "ok=(x,y)=>x>24&&x<W-24&&y>24&&y<cy-20&&!inb(x,y,16)&&Math.hypot(x-104,y-306)>80"
A_DFB = "if(!P)P=[W-150,36,240];"
A_DVAR = "dip=n&&cv.has('dipper');"
DIPPER = {'1': "L.nameY-60", '2': "24"}

# the comet's two looks: what the search needs (helpers, the points kept clear) and the drawing
STYLE = {'soft': ('mid=s=>.3*s*s,', "/* checked along the straight tail and the curved tail's outer edge */pts=[...Array(11)].flatMap((_,i)=>[[i/10,0],[i/10,mid(i/10)+@W@*i/10]])", "    if(P){const [x,y,l]=P,e=at(x,y,l,1,0),fade=(col,a)=>{const g=c.createLinearGradient(x,y,e[0],e[1]);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);return g};\n      /* the curved tail: eight fans, each narrower, so that it is soft at its edges and brightest along its middle */[1,.88,.76,.64,.52,.4,.28,.16].forEach(k=>{c.fillStyle=fade('255,240,204',.13*@A@);c.beginPath();c.moveTo(x,y);\n        for(let i=1;i<=12;i++)c.lineTo(...at(x,y,l,i/12,mid(i/12)+@W@*k*i/12));for(let i=12;i>=1;i--)c.lineTo(...at(x,y,l,i/12,mid(i/12)-@W@*.45*k*i/12));c.fill()});\n      c.strokeStyle=fade('176,204,255',.75*@A@);c.lineWidth=l*.016;c.lineCap='round';c.beginPath();c.moveTo(x,y);c.lineTo(e[0],e[1]);c.stroke();\n      dot(x,y,l*.15,'255,246,220',@A@);c.fillStyle='#fffdf6';c.beginPath();c.arc(x,y,l*.022,0,7);c.fill()}}\n"),
         'flat': ("/* the flat comet's streaks [turned by (rad), length, half width at the head, colour], the main one last but one, a white one over it; its sparkles [along, across] */SK=[[-.26,.42,.016,'#bfe6ff'],[.16,.72,.03,'#6fd0e0'],[-.14,.6,.026,'#6fd0e0'],[0,1,.045,'#bfe6ff'],[.035,.55,.02,'#ffffff']],SP=[[.5,-.13],[.74,.12],[1.02,-.04]],", "/* checked at the head's halo, along every streak and at the sparkles */pts=[[0,0],[-.1,0],[0,.1],[0,-.1],...SK.flatMap(([q,f])=>[[f*Math.cos(q),f*Math.sin(q)],[f*.5*Math.cos(q),f*.5*Math.sin(q)]]),...SP]", "    if(P){const [x,y,l]=P;/* flat, as an illustration: tapered streaks fanning out from the head, pointed at the far end */SK.forEach(([q,f,w,cl])=>{c.fillStyle=cl;c.beginPath();c.moveTo(...at(x,y,l,-w*Math.sin(q),w*Math.cos(q)));c.lineTo(...at(x,y,l,f*Math.cos(q),f*Math.sin(q)));c.lineTo(...at(x,y,l,w*Math.sin(q),-w*Math.cos(q)));c.fill()});\n      /* small four-pointed sparkles along the tail, in the cream of the picture's stars */SP.forEach(([s,w],i)=>{const [X,Y]=at(x,y,l,s,w),r=l*(.04-.008*i);c.fillStyle='#fff6dc';c.beginPath();for(let k=0;k<8;k++){const f=k*Math.PI/4,d=k%2?r*.36:r;c.lineTo(X+Math.sin(f)*d,Y-Math.cos(f)*d)}c.fill()});\n      /* the head: one soft halo, a pale cyan ring, a white core */[[.1,'rgba(111,208,224,.3)'],[.066,'#a9ecf5'],[.044,'#ffffff']].forEach(([r,cl])=>{c.fillStyle=cl;c.beginPath();c.arc(x,y,l*r,0,7);c.fill()})}}\n")}

SUN = r"""  if(T.time==='夕方'){/* [sharesky] 夕日: the setting sun, a pale orange disc in its glow, low on the left (the app's west), behind the island */const x=128,y=cy-112,g=c.createRadialGradient(x,y,0,x,y,230),d=c.createRadialGradient(x,y,0,x,y,46);
    [[0,.7],[.3,.34],[1,0]].forEach(([s,a])=>g.addColorStop(s,`rgba(255,206,140,${a})`));c.fillStyle=g;c.fillRect(x-230,y-230,460,460);d.addColorStop(0,'#fff3cf');d.addColorStop(.55,'#ffdc98');d.addColorStop(1,'#ffc06e');c.fillStyle=d;c.beginPath();c.arc(x,y,46,0,7);c.fill()}
"""


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, variant, comet, dipper):
    if '[sharefire]' in t:
        sys.exit('apply fix_sharesky.py before fix_sharefire.py (the illustrated fireworks take the comet\'s place from this script\'s code)')
    p, k = V[variant], COMETS[comet or ('2' if variant == '2' else '1')]
    defs, pts, draw = STYLE[k['style']]
    comet = COMET.replace('@DEFS@', defs).replace('@PTS@', pts).replace('@DRAW@', draw).replace('@LEN@', k['len']).replace('@A@', k['a']).replace('@W@', k['w']).replace('@X0@', k['x0'])
    if dipper == '0':
        comet = comet.replace('@FW@', ',' + FW).replace('@DIPZ@', 'dip&&x>W/2&&y<iy+ih*.45')
    else:
        comet = comet.replace('@FW@', '').replace('@DIPZ@', 'dip&&x>dq[0]-30&&x<dq[2]+30&&y>dq[1]-30&&y<dq[3]+30')
        t = rep(t, A_DVAR, A_DVAR[:-1] + ",/* [sharesky] the fireworks' circles; the Dipper's box once it is placed */" + FW + ",dq=[];")
        t = rep(t, A_DOK, A_DOK + "&&!fw.some(([a,b,r])=>Math.hypot(x-a,y-b)<r)&&/* the whole of the marks beside the name */!mk.some(m=>Math.abs(x-m)<112&&Math.abs(y-L.nameY+60)<92)")
        t = rep(t, A_DIP, "let P=null;/* [sharesky] higher: searched from further up; a smaller figure only if it stands 40 px higher than a larger one */for(const u of [430,380,330,280,240,200]){let F=null;"
                "for(let y=%s;y<iy+ih*.45&&!F;y+=10)for(let x=W-30-.45*u;x>=30&&!F;x-=10)if(R.every(([a,b])=>ok(x+a*u,y+b*u)))F=[x,y,u];if(F&&(!P||F[1]<P[1]-40))P=F}" % DIPPER[dipper])
        t = rep(t, A_DFB, A_DFB + "dq.push(P[0],P[1],P[0]+.45*P[2],P[1]+.36*P[2]);")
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
    ap.add_argument('--dipper', choices=['0', '1', '2'], default='0')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read(), a.variant, a.comet, a.dipper)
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

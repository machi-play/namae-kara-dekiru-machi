#!/usr/bin/env python3
"""「まちを送る」: the town's own sky in the picture that is sent, for the sky things the picture did not show yet.

  python3 fix_sharesky.py --src IN --check [--variant 0|1|2] [--comet 1|2] [--comethead 1|2|3] [--firststar 0|1|2]    verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharesky.py --src IN -o OUT [--variant 0|1|2] [--comet 1|2] [--comethead 1|2|3] [--firststar 0|1|2]     write the patched app

  --variant 0   the comet alone (the base change: everything else in the picture stays as it is now)
  --variant 1   the comet, and the modest clouds for a 雲 town (default)
  --variant 2   the comet, the bolder clouds for a 雲 town, and a dusk town's setting sun
  北斗七星 (斗) stands where it was chosen for each kind of picture (figure [x, y, size] in the 1080-wide picture), instead of being
                searched: alone [856.3,346.2,394.2] (right, beside 「〜のまち」); with a comet [856.9,374.9,429.8]; with 満天の星
                [116.1,407.3,429.8] (left); a two-person town [864.5,401.9,429.8]. A picture of another kind takes the first of
                two-person / comet / 満天の星 / alone that applies (fireworks or a moon name do not change it). It is moved, by as little
                as clears them, only where one of its stars would lie on the label, the name or the island (a wide or tall town).
  --comet 1|2  the comet's size, whatever the variant: 1 small, 2 up to about twice as long and
                brighter (default: 2 with --variant 2, else 1). Same search for its place
  --comethead 1|2|3  the round head at the comet's tip: 1 as it was (default), 2 its core 1.5 times as large, 3 twice (its glow 1.3 and
                1.6 times; the straight tail as wide as the core's middle where it leaves the head, thinning to its old width; the tails'
                length is unchanged). The place is searched with the head's own extent kept clear
  The comet's head stays inside the picture and well away from the island (60 px of sky between its glow and the island's outline);
  its tail may run off the picture's left or top edge.

  --firststar 0|1|2  一番星 (一・壱, a dusk town): 0 the four-pointed sparkle as now (default); 1 a star mark: a five-pointed star with
                rounded points, flat, pale warm yellow with a cream heart on a soft halo, no companions; 2 the same a little larger
                with two short ray ticks. With 1 and 2 it stands where the sparkle stood, 14 px further right and 10 px higher beside
                a wide name (so that it does not touch the marks beside the name; a snow town's wide name: 84 px left instead of 112,
                clear of the label).

  The moon (every variant): a night picture showed it unless the name asked for none (朔) or for 満天の星 without a moon. Now it is also
  left out when the sky holds a comet (彗) or the Big Dipper (斗) and the name does not bring the moon itself (三 = 三日月の夜, or
  anything that makes 月の夜: 月夜宵朧闇暗夢憂…); fix_sharefire.py adds the fireworks to that. A plain night keeps its moon. The
  comet keeps clear of the moon only when it is drawn; the Dipper stands at its chosen place.

  The shooting star of 満天の星 (every variant) leaves the top left corner, where it ran into the marks beside the label: it is
  placed like the other sky things, in open sky beside the island's right shoulder just under 「〜のまち」 (left when the Dipper or the
  comet is on the right). Order of placement, so that results are stable: the Dipper, the comet, the shooting star, then the fireworks.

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
name, the island, the moon, the fireworks and the Dipper's own box; if no such place exists it is left out.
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
      (clear of the words, the marks beside the name, the island, the moon, the fireworks, the Dipper), nearest the upper left (the upper right when the Dipper is on the left); none if nothing fits */
    const u=[-.82,-.57],v=[-.57,.82],at=(x,y,l,s,w)=>[x+(u[0]*s+v[0]*w)*l,y+(u[1]*s+v[1]*w)*l],@DEFS@
      mk=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)],
      /* a point off the picture's left or top edge is free: the tail may be cut there */ok=(x,y)=>x<0||y<0||x<W-24&&y<cy-20&&!inb(x,y,14)&&!(moon&&Math.hypot(x-(dip?104:W-104),y-306)<=110)&&!mk.some(m=>Math.abs(x-m)<90&&Math.abs(y-L.nameY+50)<80)&&!fw.some(([a,b,r])=>Math.hypot(x-a,y-b)<r)
        &&!sq.some(b=>x>b[0]-30&&x<b[2]+30&&y>b[1]-30&&y<b[3]+30)&&![[0,0],[14,0],[-14,0],[0,14],[0,-14]].some(([a,b])=>isle(x+a,y+b)),tg=sq.some(b=>b[0]+b[2]<W)?[W*.76,400]:[W*.24,400],@PTS@;
    let P=null;for(const l of @LEN@){for(let y=60;y<iy+ih*.55;y+=10)for(let x=40;x<W-40;x+=10){if(!far(x,y,l)||!pts.every(([s,w])=>ok(...at(x,y,l,s,w))))continue;
        const d=Math.hypot(x+u[0]*l*.5-tg[0],y+u[1]*l*.5-tg[1]);if(!P||d<P[3])P=[x,y,l,d]}if(P)break}
@DRAW@"""

# the Dipper's own search with its clearance test and its fallback place (replaced by the chosen places)
A_DIP = ("      mk=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)],ok=(x,y)=>x>24&&x<W-24&&y>24&&y<cy-20&&!inb(x,y,16)&&Math.hypot(x-104,y-306)>80&&!mk.some(m=>Math.abs(x-m)<70&&Math.abs(y-L.nameY+50)<70)&&![[0,0],[14,0],[-14,0],[0,14],[0,-14]].some(([a,b])=>isle(x+a,y+b))&&!cls.some(([a,b,s])=>Math.abs(x-a)<150*s&&y>b-160*s&&y<b+12);\n"
         "    let P=null;for(const u of [430,380,330,280,240]){for(let y=L.labelY+L.labelH+24;y<iy+ih*.45&&!P;y+=10)for(let x=W-30-.45*u;x>=30&&!P;x-=10)if(R.every(([a,b])=>ok(x+a*u,y+b*u)))P=[x,y,u];if(P)break}\n"
         "    if(!P)P=[W-150,36,240];")
DIP = ("      /* [sharesky] where the figure stands [x,y,size], chosen for each kind of picture: a two-person town, with a comet, with 満天の星 (on the left), alone */"
       "D=T.two?[864.5,401.9,429.8]:cv.has('comet')?[856.9,374.9,429.8]:fx.has('stars')?[116.1,407.3,429.8]:[856.3,346.2,394.2],\n"
       "      fit=(x,y)=>R.every(([a,b])=>(([p,q])=>!isle(p,q)&&!box.slice(0,2).some(b=>p>b[0]&&p<b[2]&&q>b[1]&&q<b[3]))([x+a*D[2],y+b*D[2]]));\n"
       "    let P=D;/* moved, by as little as clears them, only where a star would lie on the label, the name or the island */if(!fit(D[0],D[1])){let d=1e9;for(let j=-30;j<=30;j++)for(let i=-30;i<=30;i++){const e=Math.hypot(i,j);"
       "if(e<d&&fit(D[0]+i*8,D[1]+j*8)){d=e;P=[D[0]+i*8,D[1]+j*8,D[2]]}}}\n"
       "    sq.push([P[0],P[1],P[0]+.45*P[2],P[1]+.36*P[2]]);")
FW = "fw=fx.has('fireworks')?[[150,L.whoY+150,150],[W-150,L.whoY+190,140],[W-100,92,90]]:[]"
# the moon: its condition where it is drawn, and the one condition that replaces it
A_MOON = "  if(n&&!cv.has('nomoon')&&(!fx.has('stars')||cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3])))){/* the moon, cut"
MOON = ("dip=n&&cv.has('dipper'),/* [sharesky] the moon is drawn as before when the name brings it (三, 月の夜); otherwise only when the sky holds nothing else of its own (no 満天の星 as before, and now no comet, no Dipper) */"
        "moon=n&&!cv.has('nomoon')&&(cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3]))||!fx.has('stars')&&!cv.has('comet')&&!dip),"
        "/* [sharesky] the fireworks' circles; what has been placed in the sky, as boxes (the Dipper, the comet); the shooting star's box */" + FW + ",sq=[],ss=[]")

# the comet: what the search needs (helper, the points kept clear) and the drawing
# 一番星: the sparkle's drawing (replaced with --firststar 1|2), and the star mark
A_FIRST = "/* 一番星, as the app draws it: a four-pointed sparkle with long tapering rays, a short diagonal cross, a warm halo and two tiny companions */\n    const S=512,m=s6Cv(S,S),g=m.getContext('2d'),o=S/2,hg=g.createRadialGradient(o,o,0,o,o,S*.32);hg.addColorStop(0,'rgba(255,244,200,.45)');hg.addColorStop(.25,'rgba(255,226,160,.14)');hg.addColorStop(1,'rgba(255,214,150,0)');g.fillStyle=hg;g.fillRect(0,0,S,S);\n    const spark=(x,y,l,rot,col)=>{g.save();g.translate(x,y);g.rotate(rot);g.fillStyle=col;g.beginPath();for(let k=0;k<4;k++){const a=k*Math.PI/2;g.lineTo(Math.cos(a)*l,Math.sin(a)*l);g.quadraticCurveTo(0,0,Math.cos(a+Math.PI/2)*l,Math.sin(a+Math.PI/2)*l)}g.closePath();g.fill();g.restore()};\n    g.shadowColor='rgba(255,230,160,.9)';g.shadowBlur=18;spark(o,o,S*.44,0,'#fff6d2');spark(o,o,S*.2,Math.PI/4,'#fffaf0');spark(o,o,S*.15,0,'#ffffff');g.shadowBlur=10;spark(o+S*.27,o+S*.2,S*.06,0,'#fff3c8');spark(o-S*.22,o+S*.3,S*.04,0,'#fff3c8');\n    c.drawImage(m,W-96-80+ex,84-80+ey,160,160)}\n"
FIRST = "/* [sharesky] 一番星 as a star mark: a five-pointed star with rounded points, flat, pale warm yellow with a cream heart, on a soft halo@TICKDOC@; beside a wide name a little further up and right (a snow town: less far left), clear of the marks and the label */\n    const [dx,dy]=ex?[28,0]:W/2+nw/2-24>W-180?[14,-10]:[0,0],x=W-96+ex+dx,y=84+ey+dy,R=@R@,hg=c.createRadialGradient(x,y,0,x,y,R*2.3),star=(r,cl)=>{c.fillStyle=c.strokeStyle=cl;c.lineJoin='round';c.lineWidth=r*.26;c.beginPath();\n      for(let k=0;k<10;k++){const a=k*Math.PI/5-Math.PI/2,d=k%2?r*.5:r;c.lineTo(x+Math.cos(a)*d,y+Math.sin(a)*d)}c.closePath();c.fill();c.stroke()};\n    hg.addColorStop(0,'rgba(255,246,208,.6)');hg.addColorStop(.45,'rgba(255,236,180,.2)');hg.addColorStop(1,'rgba(255,226,160,0)');c.fillStyle=hg;c.fillRect(x-R*2.3,y-R*2.3,R*4.6,R*4.6);star(R*.88,'#ffe9a0');star(R*.46,'#fffaf0')@TICK@}\n"
TICK = ";c.strokeStyle='#fff3c8';c.lineWidth=5;c.lineCap='round';[[-1,-1],[1,1]].forEach(([u,v])=>{c.beginPath();c.moveTo(x+u*R*.95,y+v*R*.95);c.lineTo(x+u*R*1.22,y+v*R*1.22);c.stroke()})"
# the shooting star of 満天の星: the old one in the top left corner (taken out; the stars' block is closed in its place), and the new one
A_STAR = ("    /* 流れ星: a thin white streak down the top left corner, its tail fading behind its head */c.save();/* [sharesnow] in a snow town the streak keeps off the crystals: beside a wide name further right and up, beside a short one further left */if(s6Snowy(T))c.translate(...(nw>700?[50,-24]:[-90,0]));const mg=c.createLinearGradient(236,40,112,128);mg.addColorStop(0,'rgba(255,255,255,0)');mg.addColorStop(1,'rgba(255,255,255,.95)');\n"
          "    c.strokeStyle=mg;c.lineWidth=3.2;c.lineCap='round';c.beginPath();c.moveTo(236,40);c.lineTo(112,128);c.stroke();dot(112,128,8,'255,255,255',.95);c.restore()}\n")
STAR = r"""  if(n&&fx.has('stars')){/* [sharesky] 流れ星: the same thin white streak (its tail fading behind its head), placed after the Dipper and the comet, in open sky: clear of the words, the marks or the
      snow crystals beside the name, the moon when it is drawn, the Dipper, the comet, the fireworks, the island; nearest the sky beside the island's right shoulder just under 「〜のまち」
      (the left one when the Dipper or the comet is on the right); a little shorter if need be; none if nothing fits */
    const sn=s6Snowy(T)?s6SnowAt(W,nw,T):[],mk=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)],
      ok=(x,y)=>x>20&&x<W-20&&y>20&&y<cy-20&&!inb(x,y,14)&&!(sn.length?sn.some(f=>Math.hypot(x-f[0],y-f[1])<f[2]+14):mk.some(m=>Math.abs(x-m)<112&&Math.abs(y-L.nameY+60)<92))&&!(moon&&Math.hypot(x-(dip?104:W-104),y-306)<90)
        &&!sq.some(b=>x>b[0]-20&&x<b[2]+20&&y>b[1]-20&&y<b[3]+20)&&!fw.some(([a,b,r])=>Math.hypot(x-a,y-b)<r)&&![[0,0],[14,0],[-14,0],[0,14],[0,-14]].some(([a,b])=>isle(x+a,y+b)),tg=[sq.some(b=>b[0]+b[2]>W)?W*.1:W*.9,L.whoY+85];
    let P=null;for(const k of [1,.85,.7]){for(let y=60;y<iy+ih*.5;y+=12)for(let x=30;x<W-30;x+=12){/* (x,y): the streak's middle; k: its length */if(![...Array(7)].every((_,i)=>ok(x+62*k*(i/3-1),y-44*k*(i/3-1))))continue;
        const d=Math.hypot(x-tg[0],y-tg[1]);if(!P||d<P[3])P=[x,y,k,d]}if(P)break}
    if(P){const [x,y,k]=P,a=[x+62*k,y-44*k],b=[x-62*k,y+44*k],mg=c.createLinearGradient(...a,...b);mg.addColorStop(0,'rgba(255,255,255,0)');mg.addColorStop(1,'rgba(255,255,255,.95)');
      c.strokeStyle=mg;c.lineWidth=3.2;c.lineCap='round';c.beginPath();c.moveTo(...a);c.lineTo(...b);c.stroke();dot(...b,8,'255,255,255',.95);ss.push(b[0],a[1],a[0],b[1])}}
"""

STYLE = ('mid=s=>.3*s*s,', "/* checked round the head and along the straight tail and the curved tail's outer edge */pts=[[-.1*@HG@,0],[0,.1*@HG@],[0,-.1*@HG@],...[...Array(11)].flatMap((_,i)=>[[i/10,0],[i/10,mid(i/10)+@W@*i/10]])],\n      /* the head keeps 60 px of sky between its glow and the island */far=(x,y,l)=>[1,.5].every(q=>[...Array(12)].every((_,k)=>!isle(x+Math.cos(k*Math.PI/6)*(l*.15*@HG@+60)*q,y+Math.sin(k*Math.PI/6)*(l*.15*@HG@+60)*q)))", "    if(P)sq.push([P[0]-P[2],P[1]-.8*P[2],P[0]+.2*P[2],P[1]+.3*P[2]]);\n    if(P){const [x,y,l]=P,e=at(x,y,l,1,0),fade=(col,a)=>{const g=c.createLinearGradient(x,y,e[0],e[1]);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);return g};\n      /* the curved tail: eight fans, each narrower, so that it is soft at its edges and brightest along its middle */[1,.88,.76,.64,.52,.4,.28,.16].forEach(k=>{c.fillStyle=fade('255,240,204',.13*@A@);c.beginPath();c.moveTo(x,y);\n        for(let i=1;i<=12;i++)c.lineTo(...at(x,y,l,i/12,mid(i/12)+@W@*k*i/12));for(let i=12;i>=1;i--)c.lineTo(...at(x,y,l,i/12,mid(i/12)-@W@*.45*k*i/12));c.fill()});\n      /* the straight tail: as wide as the head's core where it leaves it, thin at its far end */c.fillStyle=fade('176,204,255',.75*@A@);c.beginPath();c.moveTo(...at(x,y,l,0,.008*@HC@));c.lineTo(...at(x,y,l,1,.008));c.lineTo(...at(x,y,l,1,-.008));c.lineTo(...at(x,y,l,0,-.008*@HC@));c.fill();\n      dot(x,y,l*.15*@HG@,'255,246,220',@A@);c.fillStyle='#fffdf6';c.beginPath();c.arc(x,y,l*.022*@HC@,0,7);c.fill()}}\n")

SUN = r"""  if(T.time==='夕方'){/* [sharesky] 夕日: the setting sun, a pale orange disc in its glow, low on the left (the app's west), behind the island */const x=128,y=cy-112,g=c.createRadialGradient(x,y,0,x,y,230),d=c.createRadialGradient(x,y,0,x,y,46);
    [[0,.7],[.3,.34],[1,0]].forEach(([s,a])=>g.addColorStop(s,`rgba(255,206,140,${a})`));c.fillStyle=g;c.fillRect(x-230,y-230,460,460);d.addColorStop(0,'#fff3cf');d.addColorStop(.55,'#ffdc98');d.addColorStop(1,'#ffc06e');c.fillStyle=d;c.beginPath();c.arc(x,y,46,0,7);c.fill()}
"""


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, variant, comet, head='1', first='0'):
    if '[sharefire]' in t:
        sys.exit('apply fix_sharesky.py before fix_sharefire.py (the illustrated fireworks take the comet\'s place from this script\'s code)')
    p, k = V[variant], COMETS[comet or ('2' if variant == '2' else '1')]
    defs, pts, draw = STYLE
    comet = COMET.replace('@DEFS@', defs).replace('@PTS@', pts).replace('@DRAW@', draw).replace('@LEN@', k['len']).replace('@A@', k['a']).replace('@W@', k['w']).replace('@HC@', HEADS[head][0]).replace('@HG@', HEADS[head][1])
    t = rep(rep(t, A_DIP, DIP), A_STAR, "  }\n")
    comet += STAR
    if first != '0':
        t = rep(t, A_FIRST, FIRST.replace('@R@', '46' if first == '1' else '54').replace('@TICKDOC@', ', two short ray ticks beside it' if first == '2' else '').replace('@TICK@', TICK if first == '2' else ''))
    t = rep(rep(t, "dip=n&&cv.has('dipper')", MOON), A_MOON, "  if(moon){/* the moon, cut")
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
    ap.add_argument('--firststar', choices=['0', '1', '2'], default='0')
    ap.add_argument('--comethead', choices=sorted(HEADS), default='1')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read(), a.variant, a.comet, a.comethead, a.firststar)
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

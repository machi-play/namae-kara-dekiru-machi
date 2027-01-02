#!/usr/bin/env python3
"""「まちを送る」: the first star (dusk, 一・壱) as one big star that carries the picture.

  python3 fix_firststar.py --src IN --check     verify that every anchor occurs exactly once (prints ok)
  python3 fix_firststar.py --src IN -o OUT      write the patched app

The app's sparkle (four long rays, two tiny companions, 160 px) is replaced by a rounded five-pointed star, about 13 % of the
picture's width, in the top right corner at (W-104, 110): a cream star inside a pale yellow one, a strong warm glow, and a broad
faint trail of light sweeping down to the left behind it (drawn with the sky, under the island and the words). The same place for
every name; the old shift beside a snow town's wide name is gone. In these pictures nothing else decorates the name: the marks
beside it are not drawn (left and right), and a snow town keeps its crystals on the left only.

IN must have fix_sharesky.py as installed (--firststar 0) and [sharesnow]. Independent of fix_sharefire.py, fix_dippermoon.py and
fix_sharedupchip.py; any order. Every anchor must occur exactly once in IN. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

OLD = "  if(T.time==='夕方'&&cv.has('estar')){/* [sharesnow] beside a snow town's wide name the star stands further left, clear of the crystals */const [ex,ey]=s6Snowy(T)&&nw>700?[-112,-20]:[0,0];/* 一番星, as the app draws it: a four-pointed sparkle with long tapering rays, a short diagonal cross, a warm halo and two tiny companions */\n    const S=512,m=s6Cv(S,S),g=m.getContext('2d'),o=S/2,hg=g.createRadialGradient(o,o,0,o,o,S*.32);hg.addColorStop(0,'rgba(255,244,200,.45)');hg.addColorStop(.25,'rgba(255,226,160,.14)');hg.addColorStop(1,'rgba(255,214,150,0)');g.fillStyle=hg;g.fillRect(0,0,S,S);\n    const spark=(x,y,l,rot,col)=>{g.save();g.translate(x,y);g.rotate(rot);g.fillStyle=col;g.beginPath();for(let k=0;k<4;k++){const a=k*Math.PI/2;g.lineTo(Math.cos(a)*l,Math.sin(a)*l);g.quadraticCurveTo(0,0,Math.cos(a+Math.PI/2)*l,Math.sin(a+Math.PI/2)*l)}g.closePath();g.fill();g.restore()};\n    g.shadowColor='rgba(255,230,160,.9)';g.shadowBlur=18;spark(o,o,S*.44,0,'#fff6d2');spark(o,o,S*.2,Math.PI/4,'#fffaf0');spark(o,o,S*.15,0,'#ffffff');g.shadowBlur=10;spark(o+S*.27,o+S*.2,S*.06,0,'#fff3c8');spark(o-S*.22,o+S*.3,S*.04,0,'#fff3c8');\n    c.drawImage(m,W-96-80+ex,84-80+ey,160,160)}\n"
NEW = r"""  if(T.time==='夕方'&&cv.has('estar')){/* [firststar] 一番星: one big rounded five-pointed star in the top right corner (a cream star inside a pale yellow one), a warm glow round it and a broad faint trail of light
      sweeping down to the left behind it. It stands alone: these pictures have no marks beside the name (s6Card) and a snow town no crystals on its side (s6SnowAt) */
    const x=W-104,y=110,R=72,star=(r,col)=>{c.fillStyle=c.strokeStyle=col;c.lineWidth=r*.36;c.beginPath();for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,q=k%2?r*.46:r*.84;c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}c.closePath();c.fill();c.stroke()},
      tr=c.createLinearGradient(x,y,x-230,y+215),gl=c.createRadialGradient(x,y,0,x,y,R*3.2);tr.addColorStop(0,'rgba(255,246,212,.68)');tr.addColorStop(1,'rgba(255,244,205,0)');
    gl.addColorStop(0,'rgba(255,248,214,.95)');gl.addColorStop(.35,'rgba(255,236,176,.45)');gl.addColorStop(1,'rgba(255,224,150,0)');
    c.save();c.lineJoin='round';c.fillStyle=tr;c.beginPath();c.moveTo(x-R*.9,y-R*.7);c.quadraticCurveTo(x-190,y+50,x-260,y+245);c.quadraticCurveTo(x-80,y+185,x+R*.7,y+R*.9);c.closePath();c.fill();
    c.fillStyle=gl;c.fillRect(x-R*3.2,y-R*3.2,R*6.4,R*6.4);c.shadowColor='rgba(255,226,140,.9)';c.shadowBlur=26;star(R,'#ffefb0');c.shadowBlur=0;star(R*.56,'#fffefa');c.restore()}
"""
A_MK = '  s6Spark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],th.mk,th.sp,th.sw);s6Spark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],th.mk,th.sp,th.sw);\n'
B_MK = "  /* [firststar] no marks beside the name where the first star stands */if(!(T.time==='夕方'&&T.cv.has('estar'))){s6Spark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],th.mk,th.sp,th.sw);s6Spark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],th.mk,th.sp,th.sw)}\n"
A_SN = "/* the small ones above and further out (below, the night's moon stands); under the first star of a dusk town below */[e,f]=T.time==='夕方'&&T.cv.has('estar')?[14,98]:[40,-84];return [[l,y,56,.16,1],[l-e,y+f,26,-.2,0],[r,y,56,-.16,1],[r+e,y+f,26,.2,0]]},"
B_SN = "/* the small ones above and further out (below, the night's moon stands) */e=40,f=-84;return [[l,y,56,.16,1],[l-e,y+f,26,-.2,0],.../* [firststar] the right side is the first star's */(T.time==='夕方'&&T.cv.has('estar')?[]:[[r,y,56,-.16,1],[r+e,y+f,26,.2,0]])]},"


def rep(t, a, b):
    if t.count(a) != 1:
        sys.exit('anchor occurs %d times: %s' % (t.count(a), a[:70]))
    return t.replace(a, b)


def patch(t):
    return rep(rep(rep(t, OLD, NEW), A_MK, B_MK), A_SN, B_SN)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--check', action='store_true')
    g.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read())
    if a.check:
        print('ok')
        return
    if os.path.realpath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('wrote', a.o)


main()

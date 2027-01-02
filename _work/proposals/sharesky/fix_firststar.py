#!/usr/bin/env python3
"""「まちを送る」: the first star (dusk, 一・壱) as one big star that carries the picture.

  python3 fix_firststar.py --src IN --check     verify that every anchor occurs exactly once (prints ok)
  python3 fix_firststar.py --src IN -o OUT      write the patched app

The app's sparkle (four long rays, two tiny companions, 160 px) is replaced by a rounded five-pointed star, about 13 % of the
picture's width, in the top right corner at (W-104, 120): a white star inside a rounded pale yellow one, an orange glow, thin rays
and a curved trail sweeping down to the left behind it (drawn with the sky, under the island and the words). The same place for
every name; the old shift beside a snow town's wide name is gone. In these pictures nothing else decorates the name: the marks
beside it are not drawn (left and right), and a snow town keeps its crystals on the left only.

IN must have fix_sharesky.py as installed (--firststar 0) and [sharesnow]. Independent of fix_sharefire.py, fix_dippermoon.py and
fix_sharedupchip.py; any order. Every anchor must occur exactly once in IN. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

OLD = "  if(T.time==='夕方'&&cv.has('estar')){/* [sharesnow] beside a snow town's wide name the star stands further left, clear of the crystals */const [ex,ey]=s6Snowy(T)&&nw>700?[-112,-20]:[0,0];/* 一番星, as the app draws it: a four-pointed sparkle with long tapering rays, a short diagonal cross, a warm halo and two tiny companions */\n    const S=512,m=s6Cv(S,S),g=m.getContext('2d'),o=S/2,hg=g.createRadialGradient(o,o,0,o,o,S*.32);hg.addColorStop(0,'rgba(255,244,200,.45)');hg.addColorStop(.25,'rgba(255,226,160,.14)');hg.addColorStop(1,'rgba(255,214,150,0)');g.fillStyle=hg;g.fillRect(0,0,S,S);\n    const spark=(x,y,l,rot,col)=>{g.save();g.translate(x,y);g.rotate(rot);g.fillStyle=col;g.beginPath();for(let k=0;k<4;k++){const a=k*Math.PI/2;g.lineTo(Math.cos(a)*l,Math.sin(a)*l);g.quadraticCurveTo(0,0,Math.cos(a+Math.PI/2)*l,Math.sin(a+Math.PI/2)*l)}g.closePath();g.fill();g.restore()};\n    g.shadowColor='rgba(255,230,160,.9)';g.shadowBlur=18;spark(o,o,S*.44,0,'#fff6d2');spark(o,o,S*.2,Math.PI/4,'#fffaf0');spark(o,o,S*.15,0,'#ffffff');g.shadowBlur=10;spark(o+S*.27,o+S*.2,S*.06,0,'#fff3c8');spark(o-S*.22,o+S*.3,S*.04,0,'#fff3c8');\n    c.drawImage(m,W-96-80+ex,84-80+ey,160,160)}\n"
NEW = r"""  if(T.time==='夕方'&&cv.has('estar')){/* [firststar] 一番星: one big five-pointed star in the top right corner: a white star in a rounded pale yellow one, an orange glow, thin rays of light and a curved
      trail sweeping down to the left. It stands alone: these pictures have no marks beside the name (s6Card) and a snow town no crystals on its side (s6SnowAt) */
    const x=W-104,y=120,pt=(r,q,k)=>{const a=-Math.PI/2+k*Math.PI/5,d=k%2?r*q:r;return [x+Math.cos(a)*d,y+Math.sin(a)*d]},
      star=(r,q,w)=>{c.beginPath();for(let k=0;k<10;k++)c.lineTo(...pt(r,q,k));c.closePath();c.fill();if(w){c.lineWidth=w;c.stroke()}},
      fade=(r,a)=>{const g=c.createRadialGradient(x,y,30,x,y,r);g.addColorStop(0,`rgba(255,214,128,${a})`);g.addColorStop(1,'rgba(255,206,120,0)');return g},
      ray=(deg,w0,w1,l,a)=>{const t=deg*Math.PI/180,u=Math.cos(t),v=Math.sin(t);c.fillStyle=fade(l,a);c.beginPath();c.moveTo(x-v*w0,y+u*w0);c.lineTo(x+u*l-v*w1,y+v*l+u*w1);c.lineTo(x+u*l+v*w1,y+v*l-u*w1);c.lineTo(x+v*w0,y-u*w0);c.fill()},
      gl=c.createRadialGradient(x,y,20,x,y,175);
    c.save();c.lineJoin='round';gl.addColorStop(0,'rgba(255,208,112,1)');gl.addColorStop(.4,'rgba(255,204,108,.8)');gl.addColorStop(.62,'rgba(255,192,104,.3)');gl.addColorStop(1,'rgba(255,184,104,0)');c.fillStyle=gl;c.fillRect(x-175,y-175,350,350);
    for(const q of [[-90,6.5,6.5,175,.75],[-76,1,3,118,.6],[-69,1,2,125,.5],[-48,2,4.5,145,.95],[-29,2,4.5,145,.9],[0,1,2,120,.4],[45,1.5,1,140,.7],[131,2,2,125,.6],[159,8,14,205,.6],[212,1,3,112,.4]])ray(...q);
    {const g=c.createLinearGradient(x,y+45,x-158,y+186);g.addColorStop(0,'rgba(255,206,120,.95)');g.addColorStop(.5,'rgba(255,206,138,.55)');g.addColorStop(1,'rgba(255,206,150,0)');c.fillStyle=g;c.beginPath();c.moveTo(x-34,y+40);c.quadraticCurveTo(x-64,y+118,x-178,y+172);c.lineTo(x-172,y+222);c.quadraticCurveTo(x-22,y+160,x+32,y+44);c.fill()}
    c.shadowColor='rgba(226,120,40,.55)';c.shadowBlur=14;c.shadowOffsetY=5;{const g=c.createLinearGradient(x,y-70,x,y+62);g.addColorStop(0,'#fff0bd');g.addColorStop(1,'#ffdf92');c.fillStyle=c.strokeStyle=g}star(63.5,.54,15);c.shadowColor='transparent';star(63.5,.54,15);
    c.fillStyle='#ffffff';star(41,.47,0);c.restore()}
"""
A_MK = '  s6Spark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],th.mk,th.sp,th.sw);s6Spark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],th.mk,th.sp,th.sw);\n'
B_MK = "  /* [firststar] no marks beside the name where the first star stands */if(!(T.time==='夕方'&&T.cv.has('estar'))){s6Spark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],th.mk,th.sp,th.sw);s6Spark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],th.mk,th.sp,th.sw)}\n"
A_SN = "/* the small ones above and further out (below, the night's moon stands); under the first star of a dusk town below */[e,f]=T.time==='夕方'&&T.cv.has('estar')?[14,98]:[40,-84];return [[l,y,56,.16,1],[l-e,y+f,26,-.2,0],[r,y,56,-.16,1],[r+e,y+f,26,.2,0]]},"
B_SN = "/* the small ones above and further out (below, the night's moon stands) */e=40,f=-84;return [[l,y,56,.16,1],[l-e,y+f,26,-.2,0],.../* [firststar] the right side is the first star's */(T.time==='夕方'&&T.cv.has('estar')?[]:[[r,y,56,-.16,1],[r+e,y+f,26,.2,0]])]},"


A_FL = "if(inb(x,y,r+4)||sn.some("
B_FL = "if(/* [firststar] nor over the first star, its glow and its trail */T.time==='夕方'&&cv.has('estar')&&[[0,0,215],[-80,110,80],[-130,160,80],[-180,200,80]].some(([a,b,R])=>Math.hypot(x-W+104-a,y-120-b)<R+r)||inb(x,y,r+4)||sn.some("


def rep(t, a, b):
    if t.count(a) != 1:
        sys.exit('anchor occurs %d times: %s' % (t.count(a), a[:70]))
    return t.replace(a, b)


def patch(t):
    return rep(rep(rep(rep(t, OLD, NEW), A_MK, B_MK), A_SN, B_SN), A_FL, B_FL)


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

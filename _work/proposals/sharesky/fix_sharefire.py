#!/usr/bin/env python3
"""「まちを送る」: the fireworks of the picture that is sent, drawn as an illustration.

  python3 fix_sharefire.py --src IN --check [--variant 1|2|3]     verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharefire.py --src IN -o OUT [--variant 1|2|3]      write the patched app

The picture's three shells (a night town with fireworks: the same condition as before) were drawn like the app's 3D ones: glowing
points and fading tails, added onto the sky, at fixed places on the island's shoulders, partly behind the town. Here they are flat shapes in the picture's own colours
(warm yellow, coral, soft pink, pale sky blue, cream; no glow, no blur): rays as teardrops (thin at the centre, a fat round tip) and rings
of round dots, round an empty centre.

  --variant 1   ray bursts: each shell has a ring of long teardrop rays, a ring of short ones between them in a second colour, and a
                ring of dots outside in a third
  --variant 2   three kinds, like a sheet of stickers: a chrysanthemum of four rings of dots (left), a ray burst with a dotted ring
                at its heart (right), a small star burst of straight rays, long and short (top right)
  --variant 3   variant 1, with a thin wavy launch trail under each shell and a few tiny sparks round it (the most festive)

The shells never overlap the town: each is put in free sky, whole (its rays, dots, sparks and, in variant 3, its trail): clear of the
island's own outline as it is fitted into the picture (12 px), the label, the name, its marks, whose town it is, the moon, the shooting
star, the clouds, the card, the Big Dipper and the comet. Up to three shells, the first as large as fits (128 down to 64) anywhere beside the
island on the left, down to the card, the second (118 down to 54) beside its upper right, the third (66 down to 46) near the top middle; a shell for
which no place is free is left out (a big island or a long name may have two).
Nothing is random: the colours turn with the town's seed as before, and the sparks' places come from the share code's own hash. The
helper rgb(), which only the old shells used, is taken out. Works on the app with or without fix_sharesky.py; with both, apply
fix_sharesky.py FIRST (its comet's place is then handed to the shells; fix_sharesky.py refuses an app that already has these shells).
Inserted code is marked /* [sharefire] ... */. Every anchor must occur exactly once in IN. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

# the old shells, whole (replaced), and the helper only they used (removed)
OLD = "  if(n&&fx.has('fireworks')){/* 花火: three shells open behind the island's shoulders and in the top right corner (smaller beside a long name). Each ray runs out from the centre on a sphere\n      (the app's own spread), drooping as it burns; 菊: tails with a star at the tip that changes colour; 芯入り牡丹: stars without tails round a pale core; 冠菊: long golden tails that hang */\n    const FW=['#ffd27a','#6f9bff','#ff7aa8','#8dff9a','#ffb05c'],o=T.seed%5,K=56,far=W/2+nw/2+10>W-180,\n      rays=[...Array(K)].map((_,k)=>{const y=1-2*(k+.5)/K,r=Math.sqrt(1-y*y),a=k*2.399963+h(k,21);return [r*Math.cos(a),y,.92+.16*h(k,20)]}),\n      tail=(x0,y0,qx,qy,x1,y1,c0,c1,w)=>{const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,`rgba(${c0},0)`);g.addColorStop(.55,`rgba(${c0},.5)`);g.addColorStop(1,`rgba(${c1},.9)`);c.strokeStyle=g;c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(qx,qy,x1,y1);c.stroke()};\n    c.save();c.globalCompositeOperation='lighter';c.lineCap='round';\n    [[150,L.whoY+150,128,2,0],[W-150,L.whoY+190,118,3,1],[W-100,far?78:92,far?54:66,4,2]].forEach(([x,y,R,st,b])=>{const c1=rgb(FW[(b+o)%5]),c2=rgb(FW[(b+o+2)%5]);dot(x,y,R*.6,st===4?'255,195,94':c1,.16);\n      rays.forEach(([dx,dy,ln],k)=>{const r=R*ln;if(st===2){const x1=x+dx*r,y1=y+dy*r+.1*R;tail(x+dx*r*.14,y+dy*r*.14,x+dx*r*.6,y+dy*r*.6,x1,y1,'255,214,150',c1,2);dot(x1,y1,7,c2,.95)}\n        else if(st===3){if(k%3)dot(x+dx*r*.95,y+dy*r*.95+.05*R,8.5,c1,1);else dot(x+dx*r*.43,y+dy*r*.43,7,'255,240,200',.95)}\n        else if(k%2===0){const x1=x+dx*r*.95,y1=y+dy*r*.9+.5*R;tail(x+dx*r*.1,y+dy*r*.1,x+dx*r*.85,y+dy*r*.8,x1,y1,'255,195,94','255,179,71',1.8);dot(x1,y1,4.5,'255,220,150',.9)}})});\n    c.restore()}\n"
RGB = "    rgb=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)).join(','),\n"

HEAD = r"""  if(n&&fx.has('fireworks')){/* [sharefire] 花火, as an illustration: up to three shells in free sky round the island, never over the town, in flat colours that turn with the town's seed.
      drop: a teardrop ray from r0 to r1 at angle a, w its round tip's radius; rays: m of them round (x,y), from r0·R to r1·R; ring: m dots of radius d on the circle r; ph: turned by that part of a step */
    const FW=['#ffd766','#ff8f70','#ffb3c7','#a9dcff','#fff3d6'],o=T.seed%5,col=i=>FW[(i+o)%5],
      drop=(x,y,a,r0,r1,w,cl)=>{const u=Math.cos(a),v=Math.sin(a),tx=x+u*(r1-w),ty=y+v*(r1-w);c.fillStyle=cl;c.beginPath();c.moveTo(x+u*r0,y+v*r0);c.lineTo(tx-v*w,ty+u*w);c.arc(tx,ty,w,a+Math.PI/2,a-Math.PI/2,true);c.closePath();c.fill()},
      rays=(x,y,R,m,r0,r1,w,cl,ph)=>{for(let k=0;k<m;k++)drop(x,y,(k+ph)*2*Math.PI/m-Math.PI/2,r0*R,r1*R,w*R,cl)},
      ring=(x,y,r,m,d,cl,ph)=>{c.fillStyle=cl;for(let k=0;k<m;k++){const a=(k+ph)*2*Math.PI/m-Math.PI/2;c.beginPath();c.arc(x+Math.cos(a)*r,y+Math.sin(a)*r,d,0,7);c.fill()}},
      /* a ray burst: long rays, short ones between them, dots outside */burst=(x,y,R,m,b)=>{rays(x,y,R,m,.2,.88,.056,col(b),0);rays(x,y,R,m,.3,.62,.046,col(b+1),.5);ring(x,y,R*1.04,m,R*.042,col(b+2),.5)},
      /* free sky: inside the picture above the card, off the words, the marks beside the name, the moon, the shooting star, the clouds, what the sky already holds (skyq) and the island with 12 px round it */
      mkx=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)],free=(x,y)=>x>16&&x<W-16&&y>16&&y<cy-16&&!inb(x,y,12)&&!mkx.some(m=>Math.abs(x-m)<112&&Math.abs(y-L.nameY+60)<92)&&Math.hypot(x-(dip?104:W-104),y-306)>72&&!(fx.has('stars')&&x>96&&x<250&&y<142)
        &&!cls.some(([a,b,s])=>Math.abs(x-a)<150*s&&y>b-160*s&&y<b+12)&&!skyq.some(([a,b,e,f])=>x>a-16&&x<e+16&&y>b-16&&y<f+16)&&![[0,0],[12,0],[-12,0],[0,12],[0,-12]].some(([a,b])=>isle(x+a,y+b)),
      rim=[...Array(16)].map((_,k)=>[Math.cos(k*Math.PI/8),Math.sin(k*Math.PI/8)]),
      /* a shell of reach E fits at (x,y): free all over its disc@TRAILDOC@, and apart from the shells already placed */fits=(x,y,E,R)=>free(x,y)&&[1,.66,.33].every(q=>rim.every(([u,v])=>free(x+u*E*q,y+v*E*q)))@TRAIL@&&S.every(([a,b,r])=>Math.hypot(x-a,y-b)>E+r*@EK@+8),S=[];
    /* each shell [its sizes, largest first; where it would like to be (across the picture, down it); how far down it may go]: the largest that fits, nearest that place. The first, the large one, may stand
       anywhere beside the island, down to the card (the widest sky is below the island's shoulders); the other two stay up beside the town */
    [[[128,112,96,80,64],.16,iy+ih*.5,cy],[[118,100,84,68,54],.84,iy,iy+ih*.6],[[66,56,46],.5,iy,iy+ih*.6]].forEach(([Rs,tx,ty,ym])=>{for(const R of Rs){let B=null;const E=R*@EK@;for(let y=20+E;y<ym;y+=16)for(let x=20+E;x<W-16-E;x+=16){if(!fits(x,y,E,R))continue;
        const d=Math.hypot(x-W*tx,(y-ty)*1.5);if(!B||d<B[3])B=[x,y,R,d]}if(B){S.push(B);return}}});
"""
BODY = {
    '1': "    S.forEach(([x,y,R],b)=>burst(x,y,R,b?12:14,b))}\n",
    '2': r"""    S.forEach(([x,y,R],b)=>{if(!b){/* 菊 in dots: four rings, the dots larger outward, two colours in turn; a ring of tiny ones at its heart */[.3,.5,.72,.96].forEach((q,i)=>ring(x,y,R*q,18,R*(.026+.009*i),col(i%2),i%2*.5));ring(x,y,R*.14,10,R*.016,col(4),0)}
      else if(b===1){burst(x,y,R,12,1);ring(x,y,R*.13,9,R*.017,col(4),0)}
      else{/* a star burst: straight rays with round ends, long and short in turn, a dot beyond each short one */c.lineCap='round';c.lineWidth=R*.06;for(let k=0;k<16;k++){const a=k*Math.PI/8,u=Math.cos(a),v=Math.sin(a),r1=R*(k%2?.58:1);
        c.strokeStyle=col(k%2?3:2);c.beginPath();c.moveTo(x+u*R*.16,y+v*R*.16);c.lineTo(x+u*r1,y+v*r1);c.stroke()}ring(x,y,R*.82,8,R*.05,col(4),.5)}})}
""",
    '3': r"""    S.forEach(([x,y,R],b)=>{/* the launch trail: a thin wavy line under the shell */const y0=y+R*1.14,len=R*.8;c.strokeStyle=col(b+2);c.lineWidth=3.5;c.lineCap='round';c.beginPath();
      for(let i=0;i<=24;i++)c.lineTo(x+Math.sin(i/24*9)*5,y0+len*i/24);c.stroke();burst(x,y,R,b?12:14,b);
      /* tiny sparks round it */c.fillStyle=FW[4];for(let i=0;i<9;i++){const a=h(i,40+b)*2*Math.PI,r=R*(1.09+.04*h(i,50+b));c.beginPath();c.arc(x+Math.cos(a)*r,y+Math.sin(a)*r,2.2+2*h(i,60+b),0,7);c.fill()}})}
""",
}


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


# where the list of what the sky already holds is declared; where the Dipper's box and (after fix_sharesky.py) the comet's are known
A_VAR = "dip=n&&cv.has('dipper')"
A_DFB = "if(!P)P=[W-150,36,240];"
A_COMET = "    if(P){const [x,y,l]=P"


def patch(t, variant):
    tr = variant == '3'
    # a shell's reach, in its radius: the ring of dots (variant 3: the sparks)
    head = HEAD.replace('@EK@', '1.16' if tr else '1.09').replace('@TRAILDOC@', ' and along its trail' if tr else '').replace('@TRAIL@', '&&[.4,.7,1].every(q=>free(x,y+E+R*.8*q))' if tr else '')
    t = rep(rep(t, OLD, head + BODY[variant]), RGB, '')
    t = rep(t, A_VAR, A_VAR + ",/* [sharefire] what the sky already holds, as boxes: the fireworks keep off them */skyq=[]")
    t = rep(t, A_DFB, A_DFB + "skyq.push([P[0],P[1],P[0]+.45*P[2],P[1]+.36*P[2]]);")
    n = t.count(A_COMET)
    if n > 1:
        sys.exit('anchor occurs %d times (need at most 1): %r' % (n, A_COMET))
    # the comet of fix_sharesky.py, when the app has it: the box round its head and tail
    return t.replace(A_COMET, "    if(P)skyq.push([P[0]-P[2],P[1]-.8*P[2],P[0]+.12*P[2],P[1]+.3*P[2]]);\n" + A_COMET)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', choices=sorted(BODY), default='1')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read(), a.variant)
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

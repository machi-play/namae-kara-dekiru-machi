#!/usr/bin/env python3
"""「まちを送る」: the fireworks of the picture that is sent, drawn as an illustration.

  python3 fix_sharefire.py --src IN --check [--variant 1|2|3|5|7|8|9]     verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharefire.py --src IN -o OUT [--variant 1|2|3|5|7|8|9]      write the patched app

The picture's three shells (a night town with fireworks: the same condition as before) were drawn like the app's 3D ones: glowing
points and fading tails, added onto the sky, at fixed places on the island's shoulders, partly behind the town. Here they are flat shapes in the picture's own colours
(warm yellow, coral, soft pink, pale sky blue, cream; no glow, no blur), round an empty centre. All the shells of one picture have
the same shape; their sizes and colours differ. No launch trail.

  --variant 1   しずく形: a ring of long teardrop rays (thin at the centre, a fat round tip), short ones between them in a second
                colour, a ring of dots outside in a third (default)
  --variant 2   線: straight rays with round ends, long and short in turn in two colours, a dot beyond each short one
  --variant 3   点の輪: four rings of round dots, larger outward, two colours in turn, tiny dots at the heart
  --variant 5   先に星: thin rays with a small four-pointed star at each tip, short rays with a dot between them
  --variant 7   光る花火: rays of clearly different lengths (long and short in turn, each its own length) at slightly uneven angles,
                thin at the heart and a little thicker at their round tips, in a warm mix of yellow, pink and orange (which is which
                turns with the shell and the town's seed), each with a soft glow; a small bright heart; small sparks scattered
                beyond the tips. A spark is drawn only where the sky is free (not on or within 14 px of the words, the marks, the
                moon, the shooting star, the Dipper, the comet, the clouds, the island, nor in another shell); a shell with fewer
                than 6 sparks left has none. The small dots of a starry sky do not count. The two large shells may be larger here
                (up to 170 and 160). The glow is drawn under the island and the words. Angles, lengths and sparks come from the
                share code's own hash
  --variant 8   the layout and the look of the card mock-up: two big shells, one each side of the island just under 「〜のまち」
                (centres at 15% and 85% of the width, rays to 120 px, dots to 132), and a small one up left between the left shell
                and the town (34%, 56 px). A big shell: 16 long warm-yellow rays, a clear gap round the heart, thin there and a
                little thicker at their round ends; 16 shorter rays between them (left shell: pale blue-grey and pink in turn;
                right: pink); a small bright heart with a tiny glint; small dots in two rings at the tips; a soft glow on every ray
                and round the whole shell. The small one: pink rays in two lengths, a white heart, dots at the tips. Loose sparks
                further out follow variant 7's rule. Every shell stands whole in free sky, clear of the town, the words, the marks, the
                moon, the shooting star, the Dipper and the comet; the big pair keeps one height and one size, mirrored: shifted by
                the least that fits (steps of 16 px), else smaller, else left out. Its colours are fixed, not turned by the seed

  --variant 9   variant 8's shells, always up in the sky: a pair, or one alone (right side first) where a side is taken by the comet, the moon or the words

The shells never overlap the town: each is put in free sky, whole: clear of the
island's own outline as it is fitted into the picture (12 px), the label, the name, its marks, whose town it is, the moon, the shooting
star, the clouds, the card, the Big Dipper and the comet. Up to three shells, the first as large as fits (128 down to 64) anywhere beside the
island on the left, down to the card, the second (118 down to 54) beside its upper right, the third (66 down to 46) near the top middle; a shell for
which no place is free is left out (a big island or a long name may have two).
The moon: a night picture showed the moon unless the name asked for none (朔) or for 満天の星 without a moon. With fireworks it is now
drawn only when the name brings it (三 = 三日月の夜, or anything that makes 月の夜: 月夜宵朧闇暗夢憂…); the fireworks may use that sky.
Pictures without fireworks are unchanged by this script (after fix_sharesky.py, whose moon rule also covers the comet and the
Dipper, the fireworks are added to that rule).
Nothing is random: the colours turn with the town's seed as before (variants 1, 2, 3, 5: the five colours; 7: its three warm ones; 8: fixed colours). The
helper rgb(), which only the old shells used, is taken out. Works on the app with or without fix_sharesky.py; with both, apply
fix_sharesky.py FIRST (its comet's place is then handed to the shells; fix_sharesky.py refuses an app that already has these shells).
Inserted code is marked /* [sharefire] ... */. Every anchor must occur exactly once in IN. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

# the old shells, whole (replaced), and the helper only they used (removed)
OLD = "  if(n&&fx.has('fireworks')){/* 花火: three shells open behind the island's shoulders and in the top right corner (smaller beside a long name). Each ray runs out from the centre on a sphere\n      (the app's own spread), drooping as it burns; 菊: tails with a star at the tip that changes colour; 芯入り牡丹: stars without tails round a pale core; 冠菊: long golden tails that hang */\n    const FW=['#ffd27a','#6f9bff','#ff7aa8','#8dff9a','#ffb05c'],o=T.seed%5,K=56,far=W/2+nw/2+10>W-180,\n      rays=[...Array(K)].map((_,k)=>{const y=1-2*(k+.5)/K,r=Math.sqrt(1-y*y),a=k*2.399963+h(k,21);return [r*Math.cos(a),y,.92+.16*h(k,20)]}),\n      tail=(x0,y0,qx,qy,x1,y1,c0,c1,w)=>{const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,`rgba(${c0},0)`);g.addColorStop(.55,`rgba(${c0},.5)`);g.addColorStop(1,`rgba(${c1},.9)`);c.strokeStyle=g;c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(qx,qy,x1,y1);c.stroke()};\n    c.save();c.globalCompositeOperation='lighter';c.lineCap='round';\n    [[150,L.whoY+150,128,2,0],[W-150,L.whoY+190,118,3,1],[W-100,far?78:92,far?54:66,4,2]].forEach(([x,y,R,st,b])=>{const c1=rgb(FW[(b+o)%5]),c2=rgb(FW[(b+o+2)%5]);dot(x,y,R*.6,st===4?'255,195,94':c1,.16);\n      rays.forEach(([dx,dy,ln],k)=>{const r=R*ln;if(st===2){const x1=x+dx*r,y1=y+dy*r+.1*R;tail(x+dx*r*.14,y+dy*r*.14,x+dx*r*.6,y+dy*r*.6,x1,y1,'255,214,150',c1,2);dot(x1,y1,7,c2,.95)}\n        else if(st===3){if(k%3)dot(x+dx*r*.95,y+dy*r*.95+.05*R,8.5,c1,1);else dot(x+dx*r*.43,y+dy*r*.43,7,'255,240,200',.95)}\n        else if(k%2===0){const x1=x+dx*r*.95,y1=y+dy*r*.9+.5*R;tail(x+dx*r*.1,y+dy*r*.1,x+dx*r*.85,y+dy*r*.8,x1,y1,'255,195,94','255,179,71',1.8);dot(x1,y1,4.5,'255,220,150',.9)}})});\n    c.restore()}\n"
RGB = "    rgb=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)).join(','),\n"

HEAD = r"""  if(n&&fx.has('fireworks')){/* [sharefire] 花火, as an illustration: up to three shells round the island, under it and the words.
      shell(x,y,R,b): one shell of radius R at (x,y), b which shell it is; every shape's rays and rings stay within 1.1 R */
    const @COL@
@SHAPE@
      /* open: inside the picture above the card, off the words, the marks beside the name, the moon when it is drawn, the shooting star, the clouds, what the sky already holds; free: open, and off the island with 12 px round it */
      mkx=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)],open=(x,y)=>x>16&&x<W-16&&y>16&&y<cy-16&&!inb(x,y,12)&&!mkx.some(m=>Math.abs(x-m)<112&&Math.abs(y-L.nameY+60)<92)&&!(moon&&Math.hypot(x-(dip?104:W-104),y-306)<=72)@SSTAR@
        &&!cls.some(([a,b,s])=>Math.abs(x-a)<150*s&&y>b-160*s&&y<b+12)&&!@SKQ@.some(([a,b,e,f])=>x>a-16&&x<e+16&&y>b-16&&y<f+16),free=(x,y)=>open(x,y)&&![[0,0],[12,0],[-12,0],[0,12],[0,-12]].some(([a,b])=>isle(x+a,y+b)),
@PLACE@    S.forEach(([x,y,R],b)=>{shell(x,y,R,b);/* no snow on them */sq.push([x-R*1.1,y-R*1.1,x+R*1.1,y+R*1.1])})}
"""
# the five colours of variants 1 to 6, turning with the town's seed
COL = "o=T.seed%5,FW=['#ffd766','#ff8f70','#ffb3c7','#a9dcff','#fff3d6'],col=i=>FW[(i+o)%5],"
RING = "      ring=(x,y,r,m,d,cl,ph)=>{c.fillStyle=cl;for(let k=0;k<m;k++){const a=(k+ph)*2*Math.PI/m-Math.PI/2;c.beginPath();c.arc(x+Math.cos(a)*r,y+Math.sin(a)*r,d,0,7);c.fill()}},\n"
# each variant: the helpers it needs and its shell
SHAPE = {
    '1': "      /* drop: a teardrop ray from r0 to r1 at angle a, w its round tip's radius; rays: m of them, from r0·R to r1·R; ring: m dots of radius d on the circle r; ph: turned by that part of a step */\n"
         "      drop=(x,y,a,r0,r1,w,cl)=>{const u=Math.cos(a),v=Math.sin(a),tx=x+u*(r1-w),ty=y+v*(r1-w);c.fillStyle=cl;c.beginPath();c.moveTo(x+u*r0,y+v*r0);c.lineTo(tx-v*w,ty+u*w);c.arc(tx,ty,w,a+Math.PI/2,a-Math.PI/2,true);c.closePath();c.fill()},\n"
         "      rays=(x,y,R,m,r0,r1,w,cl,ph)=>{for(let k=0;k<m;k++)drop(x,y,(k+ph)*2*Math.PI/m-Math.PI/2,r0*R,r1*R,w*R,cl)},\n" + RING +
         "      /* しずく形: long rays, short ones between them, dots outside */shell=(x,y,R,b)=>{const m=b?12:14;rays(x,y,R,m,.2,.88,.056,col(b),0);rays(x,y,R,m,.3,.62,.046,col(b+1),.5);ring(x,y,R*1.04,m,R*.042,col(b+2),.5)},",
    '2': RING +
         "      /* 線: straight rays with round ends, long and short in turn, a dot beyond each short one */shell=(x,y,R,b)=>{c.lineCap='round';c.lineWidth=R*.06;for(let k=0;k<16;k++){const a=k*Math.PI/8,u=Math.cos(a),v=Math.sin(a),r1=R*(k%2?.6:1.04);\n"
         "        c.strokeStyle=col(b+k%2);c.beginPath();c.moveTo(x+u*R*.18,y+v*R*.18);c.lineTo(x+u*r1,y+v*r1);c.stroke()}ring(x,y,R*.84,8,R*.05,col(b+2),.5)},",
    '3': "      /* ring: m dots of radius d on the circle r, turned by ph of a step */\n" + RING +
         "      /* 点の輪: four rings of dots, larger outward, two colours in turn; tiny ones at the heart */shell=(x,y,R,b)=>{[.32,.54,.78,1.02].forEach((q,i)=>ring(x,y,R*q,b?16:18,R*(.03+.012*i),col(b+i%2),i%2*.5));ring(x,y,R*.13,8,R*.02,col(b+2),0)},",
    '5': RING +
         "      /* 先に星: thin rays, a four-pointed star at each tip; short rays with a dot between them */shell=(x,y,R,b)=>{const m=b?8:10;c.lineCap='round';c.lineWidth=R*.04;for(let k=0;k<2*m;k++){const a=k*Math.PI/m-Math.PI/2,u=Math.cos(a),v=Math.sin(a),r1=R*(k%2?.46:.8);\n"
         "        c.strokeStyle=col(b+k%2);c.beginPath();c.moveTo(x+u*R*.18,y+v*R*.18);c.lineTo(x+u*r1,y+v*r1);c.stroke();if(k%2)continue;const X=x+u*R*.94,Y=y+v*R*.94;c.fillStyle=col(b+2);c.beginPath();\n"
         "        for(let j=0;j<8;j++){const f=a+j*Math.PI/4,d=R*(j%2?.05:.15);c.lineTo(X+Math.cos(f)*d,Y+Math.sin(f)*d)}c.fill()}ring(x,y,R*.62,m,R*.04,col(b+1),.5)},",
    '8': "      /* drop: a teardrop ray from r0 to r1 at angle a, w its round tip's radius */\n"
         "      drop=(x,y,a,r0,r1,w,cl)=>{const u=Math.cos(a),v=Math.sin(a),tx=x+u*(r1-w),ty=y+v*(r1-w);c.fillStyle=cl;c.beginPath();c.moveTo(x+u*r0,y+v*r0);c.lineTo(tx-v*w,ty+u*w);c.arc(tx,ty,w,a+Math.PI/2,a-Math.PI/2,true);c.closePath();c.fill()},\n" +
         "      /* one shell of the mock-up (b: 0 the left big one, 1 the right big one, 2 the small one): a faint glow round it all; long rays [colour], short ones between them [colours in turn], each glowing; dots in two rings at the tips;\n"
         "         loose sparks further out, only those in free sky and not in another shell, none when fewer than 5 are left; a bright heart with a tiny glint */\n"
         "      shell=(x,y,R,b)=>{const Y='#ffd766',P='#ff8fc0',G='#b9c6e6',m=b<2?16:12,lg=b<2?Y:'#ff6fb5',sh=b?[P,'#ffb3d9']:[G,P],g=c.createRadialGradient(x,y,0,x,y,R*1.3);g.addColorStop(0,'rgba(255,214,130,.22)');g.addColorStop(1,'rgba(255,214,130,0)');\n"
         "        c.fillStyle=g;c.fillRect(x-R*1.3,y-R*1.3,R*2.6,R*2.6);c.save();c.shadowBlur=R*.3;for(let k=0;k<m;k++){const a=k*2*Math.PI/m-Math.PI/2,a2=a+Math.PI/m,q=sh[k%2];c.shadowColor=lg;drop(x,y,a,R*.19,R,R*.042,lg);c.shadowColor=q;drop(x,y,a2,R*.34,R*.76,R*.03,q);\n"
         "          [[.9,.024],[1.08,.018]].forEach(([f,d],i)=>{c.fillStyle=c.shadowColor=i?Y:q;c.beginPath();c.arc(x+Math.cos(a2)*R*f,y+Math.sin(a2)*R*f,R*d+1,0,7);c.fill()})}\n"
         "        const sp=[...Array(12)].map((_,i)=>{const a=h(i,100+b)*2*Math.PI,q=R*(1.16+.24*h(i,110+b));return [x+Math.cos(a)*q,y+Math.sin(a)*q,1.8+2*h(i,120+b)]}).filter(([p,q])=>[[0,0],[14,0],[-14,0],[0,14],[0,-14]].every(([e,f])=>free(p+e,q+f))\n"
         "          &&S.every(([e,f,r])=>e===x&&f===y||Math.hypot(p-e,q-f)>r*1.1+12));if(sp.length>4)sp.forEach(([p,q,d],i)=>{c.fillStyle=c.shadowColor=i%2?P:Y;c.beginPath();c.arc(p,q,d,0,7);c.fill()});\n"
         "        c.fillStyle='#fffdf6';c.shadowColor=b<2?Y:P;c.beginPath();c.arc(x,y,R*.05,0,7);c.fill();c.beginPath();for(let k=0;k<8;k++){const f=k*Math.PI/4,d=R*(k%2?.025:.09);c.lineTo(x+Math.cos(f)*d,y+Math.sin(f)*d)}c.fill();c.restore()},",
    '7': "      /* drop: a teardrop ray from r0 to r1 at angle a, w its round tip's radius */\n"
         "      drop=(x,y,a,r0,r1,w,cl)=>{const u=Math.cos(a),v=Math.sin(a),tx=x+u*(r1-w),ty=y+v*(r1-w);c.fillStyle=cl;c.beginPath();c.moveTo(x+u*r0,y+v*r0);c.lineTo(tx-v*w,ty+u*w);c.arc(tx,ty,w,a+Math.PI/2,a-Math.PI/2,true);c.closePath();c.fill()},\n" +
         "      /* 光る花火: long and short rays in turn, each its own length, at slightly uneven angles, glowing in a warm mix of yellow, pink and orange (wc); sparks beyond the tips, only those in free sky and\n"
         "         not in another shell, none when fewer than 6 are left; a small bright heart */\n"
         "      shell=(x,y,R,b)=>{const WM=['#ffd766','#ff9ec2','#ffa45c'],wc=i=>WM[(i+b+o)%3],m=b<2?22:16;c.save();c.shadowBlur=R*.18;for(let k=0;k<m;k++){const s=k%2,a=(k+(h(k,70+b)-.5)*.5)*2*Math.PI/m-Math.PI/2;\n"
         "          c.shadowColor=wc(s);drop(x,y,a,R*.1,R*(s?.4+.26*h(k,80+b):.8+.2*h(k,90+b)),R*(s?.02:.026),wc(s))}\n"
         "        const sp=[...Array(16)].map((_,i)=>{const a=h(i,100+b)*2*Math.PI,q=R*(1.1+.28*h(i,110+b));return [x+Math.cos(a)*q,y+Math.sin(a)*q,2+2.6*h(i,120+b)]}).filter(([p,q])=>[[0,0],[14,0],[-14,0],[0,14],[0,-14]].every(([e,f])=>free(p+e,q+f))\n"
         "          &&S.every(([e,f,r])=>e===x&&f===y||Math.hypot(p-e,q-f)>r*1.09+12));if(sp.length>5)sp.forEach(([p,q,d],i)=>{c.fillStyle=c.shadowColor=i%2?wc(2):'#fff3d6';c.beginPath();c.arc(p,q,d,0,7);c.fill()});\n"
         "        c.fillStyle='#fffdf6';c.shadowColor=wc(0);c.beginPath();c.arc(x,y,R*.04,0,7);c.fill();c.restore()},",
}

PLACE = "      rim=[...Array(16)].map((_,k)=>[Math.cos(k*Math.PI/8),Math.sin(k*Math.PI/8)]),\n      /* a shell of reach E fits at (x,y): free all over its disc, and apart from the shells already placed */fits=(x,y,E,R)=>free(x,y)&&[1,.66,.33].every(q=>rim.every(([u,v])=>free(x+u*E*q,y+v*E*q)))&&S.every(([a,b,r])=>Math.hypot(x-a,y-b)>E+r*1.09+8),S=[];\n    /* each shell [its sizes, largest first; where it would like to be (across the picture, down it); how far down it may go]: the largest that fits, nearest that place. The first, the large one, may stand\n       anywhere beside the island, down to the card (the widest sky is below the island's shoulders); the other two stay up beside the town */\n    [[[@S1@128,112,96,80,64],.16,iy+ih*.5,cy],[[@S2@118,100,84,68,54],.84,iy,iy+ih*.6],[[66,56,46],.5,iy,iy+ih*.6]].forEach(([Rs,tx,ty,ym])=>{for(const R of Rs){let B=null;const E=R*1.09;for(let y=20+E;y<ym;y+=16)for(let x=20+E;x<W-16-E;x+=16){if(!fits(x,y,E,R))continue;\n        const d=Math.hypot(x-W*tx,(y-ty)*1.5);if(!B||d<B[3])B=[x,y,R,d]}if(B){S.push(B);return}}});\n"
PLACE8 = r"""      rim=[[0,0],...[1.2,.8,.4].flatMap(q=>[...Array(16)].map((_,k)=>[Math.cos(k*Math.PI/8)*q,Math.sin(k*Math.PI/8)*q]))],S=[],
      /* a shell fits if its whole disc (rim, in R) is free sky, off the town and the words, and apart from the shells already placed */fits=(x,y,R)=>rim.every(([u,v])=>free(x+u*R,y+v*R))&&S.every(([a,b,r])=>Math.hypot(x-a,y-b)>(R+r)*1.1);
    /* each row [the shells' places across the picture, down it, their rays' length]: the big pair stands at one height, mirrored, in one size; shifted by the least that fits, else smaller. The small one only up beside the town: under a wide island the pair stands alone */
    [[[.15,.85],L.whoY+156,120],[[.34],L.whoY+96,56]].forEach(([xs,ty,R0])=>{for(let k=1;k>.36;k-=.08){const R=R0*k;let B=null;for(let j=-6;j<=(xs[1]?22:5);j++)for(let i=-6;i<=4;i++){const q=xs.map(x=>[x<.5?W*x+i*16:W*x-i*16,ty+j*16,R]),d=Math.hypot(i,j);
        if((!B||d<B[1])&&q.every(([x,y])=>fits(x,y,R)))B=[q,d]}if(B){S.push(...B[0]);return}}});
"""
# variant 9: variant 8's shells, always up in the sky over the town's shoulders
PLACE9 = PLACE8[:PLACE8.index("    /* each row")] + r"""    /* each row [the shells' places across the picture, down it, their rays' length], never below the town's shoulders: the big pair at one height, mirrored, in one size, shifted by the least that fits, else smaller; if a side is taken,
       one big shell alone (the right side first). The small one only beside a pair */
    for(const [xs,ty,R0,m] of [[[.15,.85],L.whoY+156,120,.6],[[.85],L.whoY+156,120,.5],[[.15],L.whoY+156,120,.5],[[.34],L.whoY+96,56,.5]]){if(S.length&&(xs[1]||xs[0]!==.34)||xs[0]===.34&&S.length<2)continue;
      for(let k=1;k>=m;k-=.08){const R=R0*k;let B=null;for(let j=-18;j<=5;j++)for(let i=-6;i<=9;i++){const q=xs.map(x=>[x<.5?W*x+(3-i)*16:W*x+(i-3)*16,ty+j*16,R]),d=Math.hypot(i-3,j);
        if((!B||d<B[1])&&q.every(([x,y])=>fits(x,y,R)))B=[q,d]}if(B){S.push(...B[0]);break}}}
"""


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


# without fix_sharesky.py: where the list of what the sky already holds is declared, and where the Dipper's box is known
A_VAR = "dip=n&&cv.has('dipper')"
A_DFB = "if(!P)P=[W-150,36,240];"
# the moon's condition: with fireworks it is drawn only when the name brings it (三, or something that makes 月の夜)
A_SKYFW = "fw=fx.has('fireworks')?[[150,L.whoY+150,150],[W-150,L.whoY+190,140],[W-100,92,90]]:[]"
A_SKYMOON = "||!fx.has('stars')&&!cv.has('comet')"
A_MOON = "  if(n&&!cv.has('nomoon')&&(!fx.has('stars')||cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3])))){/* the moon, cut"


SHAPE['9'] = SHAPE['8']


def patch(t, variant):
    sky = A_SKYMOON in t
    # the shooting star: where fix_sharesky.py put it, else its corner; what the sky holds: that script's list, else our own (the Dipper)
    head = HEAD.replace('@PLACE@', {'8': PLACE8, '9': PLACE9}.get(variant, PLACE)).replace('@SHAPE@', SHAPE[variant]).replace('@S1@', '170,150,' if variant == '7' else '').replace('@S2@', '160,140,' if variant == '7' else '').replace('@COL@', {'7': 'o=T.seed%5,'}.get(variant, '' if variant in '89' else COL)).replace('@SKQ@', 'sq' if sky else 'skyq').replace(
        '@SSTAR@', "&&!(ss.length&&x>ss[0]-16&&x<ss[2]+16&&y>ss[1]-16&&y<ss[3]+16)" if sky else "&&!(fx.has('stars')&&x>96&&x<250&&y<142)")
    if variant == '9':
        # the real width of 「〜のまち」 and its lines (the sky's own box for them is wider): the sky beside them is free for a shell
        t = rep(rep(t, "s6Sky(c,W,H,T,th,I,ix,iy,iw,ih,cy);", "s6Sky(c,W,H,T,th,I,ix,iy,iw,ih,cy,S.who);"), "const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy)=>", "const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy,who)=>")
        head = rep(rep(head, "!inb(x,y,12)", "!bx.some(b=>x>b[0]-12&&x<b[2]+12&&y>b[1]-12&&y<b[3]+12)"), "every shape's rays and rings stay within 1.1 R */\n    const ", "every shape's rays and rings stay within 1.1 R */\n    c.letterSpacing='6px';s6Fit(c,who+' のまち',900,th.tt&&th.tt.who?th.tt.who[0]:50,W-380);const ww=c.measureText(who+' のまち').width,wl=ww/2+26+Math.min(110,(W-ww)/2-60),/* the words as they stand, 「〜のまち」 with its lines at its real width */bx=[...box.slice(0,2),[W/2-wl,L.whoY-52,W/2+wl,L.whoY+18]];c.letterSpacing='0px';\n    const ")
    t = rep(rep(t, OLD, head), RGB, '')
    if sky:
        # the old shells' circles, which fix_sharesky.py keeps its sky things clear of: the new shells find their own free sky after them
        t = rep(t, A_SKYFW, "fw=/* [sharefire] no fixed shells any more */[]")
        # its moon condition, with the fireworks added
        return rep(t, A_SKYMOON, "||!fx.has('stars')&&/* [sharefire] nor fireworks */!fx.has('fireworks')&&!cv.has('comet')")
    t = rep(t, A_VAR, A_VAR + ",/* [sharefire] what the sky already holds, as boxes: the fireworks keep off them */skyq=[],/* [sharefire] the moon: as before, but a sky with fireworks has it only when the name brings it (三, 月の夜) */"
            "moon=n&&!cv.has('nomoon')&&(cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3]))||!fx.has('stars')&&!fx.has('fireworks'))")
    t = rep(t, A_MOON, "  if(moon){/* the moon, cut")
    return rep(t, A_DFB, A_DFB + "skyq.push([P[0],P[1],P[0]+.45*P[2],P[1]+.36*P[2]]);")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', choices=sorted(SHAPE), default='1')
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

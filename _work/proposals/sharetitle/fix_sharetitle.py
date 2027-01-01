#!/usr/bin/env python3
"""[sharetitle] 「まちを送る」: the town's name and 「〜のまち」 in the picture of a DAY town read weakly. Three ways to set them off.

  python3 fix_sharetitle.py --src IN --variant 1|2|3 --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharetitle.py --src IN --variant 1|2|3 -o OUT       write the patched app

Why it is weak now (measured on the picture as the app makes it, 結愛＆陽翔 「結翔川町」):
  * the navy letters themselves are dark enough (about 9:1 on the sky behind them), but everything round them is one pale blue: a white
    glow (75 % white at its middle, 460 px wide) lies exactly behind the name, so the sky is at its palest there and the words have no
    ground of their own; the eye gets no edge between "title" and "sky";
  * the yellow marks beside the name are the weakest thing in the picture: about 1.2:1 on that pale blue;
  * 「〜のまち」 is 50 px of 1350 (a third of the name), with 6 px letter-spacing and two rules 3 px thin: on a phone it is about 17 px.

The variants (all keep the blue family and the yellow marks; the coral label stays):
  1  deeper sky: a full mid blue behind the label, the name and 「〜のまち」 that fades out behind the town; the words (and the town's birds) WHITE, the words with a soft
     navy shadow; the marks a lighter yellow (bright on the blue), a little thicker.
  2  soft white haze: the sky a shade deeper at the top, and a wide feathered white oval (no edge) behind the name and 「〜のまち」
     instead of the round glow; the words navy with a thin stroke in their own colour (a touch heavier); the marks a deeper yellow with a
     golden edge.
  3  frosted band: a translucent white rounded band (62 % white, a fine white rim, a soft shadow below: the card's own style) across the
     title, the label sitting on its top edge; the words navy inside it; the marks the same yellow with a thin navy edge.
In all three 「〜のまち」 is 56 px instead of 50 and its rules 4 px instead of 3, and a day town's clouds stand 80 px lower, clear of
「〜のまち」, its rules and the band (now the left cloud's top reaches up beside 「〜のまち」; snow already keeps off the words, the birds stay below them).

Only the day's look (S6TH.昼) gets new values. The code that reads them is shared, and a time of day without them is drawn exactly as
before: morning, dusk and night pictures do not change (checked pixel for pixel).
Inserted code is marked /* [sharetitle] ... */. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

# the day's look per variant: its sky, its round glow, and the title's own values (see the comment put before S6TH below)
DAY = {
    '1': '"sky":["#86ccf4","#bfe4fa","#eaf7fe"],"ink":"#1d3766","halo":[255,255,255,0],'
         '"tt":{"top":["31,111,198",430,760],"ink":"#ffffff","sh":["rgba(12,40,96,.5)",14,4],"who":[56,4],"cloud":80},',
    '2': '"sky":["#6fbff1","#bfe4fa","#eaf7fe"],"ink":"#1d3766","halo":[255,255,255,0],'
         '"tt":{"oval":[262,600,250,0.96],"sw":0.018,"who":[56,4],"edge":["#e0a106",7],"cloud":80},',
    '3': '"sky":["#86ccf4","#bfe4fa","#eaf7fe"],"ink":"#1d3766","halo":[255,255,255,0.3],'
         '"tt":{"band":[71,396,0.62],"sw":0.012,"who":[56,4,100],"edge":["#1d3766",6],"cloud":80},',
}
SP = {'1': '"sp":"#ffe066","sw":14', '2': '"sp":"#ffc81e","sw":12', '3': '"sp":"#f7d548","sw":12'}

A_DAY = '"昼":{"sky":["#86ccf4","#bfe4fa","#eaf7fe"],"ink":"#1d3766","halo":[255,255,255,0.75],'
A_SP = '"lb":["#f2857a","#fff"],"mk":"ray","sp":"#f7d548","sw":12,"lift":null,"pal":{"navy":"#1d3766","pt":"#1d3766","pink":"#fcd7d3",'
A_TH = "  S6TH={"
A_SKYL = "const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy)=>{const L=S6L,fx=T.fx,"
A_SKY = "  s6Sky(c,W,H,T,th,I,ix,iy,iw,ih,cy);\n"
A_NAME = "c.fillStyle=th.ink;c.fillText(nt,W/2,L.nameY+nf*.36);"
A_MARK = ("s6Spark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],th.mk,th.sp,th.sw);"
          "s6Spark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],th.mk,th.sp,th.sw);")
A_WHOF = "s6Fit(c,wt,900,50,W-380)"
A_WHO = "c.fillStyle=th.ink;c.fillText(wt,W/2+3,L.whoY);"
A_RULE = "if(ll>24){c.fillStyle=th.ink;c.fillRect(W/2-ww/2-26-ll,L.whoY-17,ll,3);c.fillRect(W/2+ww/2+26,L.whoY-17,ll,3)}"
A_CARD = "const s6Card=(c,W,H,S)=>{"
A_LL = "const ll=Math.min(110,(W-ww)/2-60);"
A_BIRD = "L.whoY+24,th.ink)"

DOC = {
    '1': "top ([r,g,b], y1, y2): a deeper sky over the top, full down to y1 and gone at y2; ink: the words' and the birds' own colour; sh: the words' shadow [colour, blur, down]",
    '2': "oval ([y, rx, ry, a]): a feathered white oval behind the words; sw: a stroke in the words' colour, this share of their size; edge: the marks' edge [colour, width added]",
    '3': "band ([y0, y1, a]): a translucent white rounded band behind the words, as wide as the card; sw: a stroke in the words' colour, this share of their size; edge: the marks' edge [colour, width added]",
}
# what lies behind the title, drawn before the words
PLATE = {
    '1': "if(tt.top){const [col,y1,y2]=tt.top,g=c.createLinearGradient(0,0,0,y2);g.addColorStop(0,`rgba(${col},1)`);g.addColorStop(y1/y2,`rgba(${col},.86)`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(0,0,W,y2)}",
    '2': "if(tt.oval){const [y,rx,ry,a]=tt.oval,g=c.createRadialGradient(0,0,0,0,0,1);[[0,a],[.5,a*.88],[.78,a*.36],[1,0]].forEach(([s,k])=>g.addColorStop(s,`rgba(255,255,255,${k})`));c.save();c.translate(W/2,y);c.scale(rx,ry);c.fillStyle=g;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()}",
    '3': "if(tt.band){const [y0,y1,a]=tt.band,x=S6L.cardSide,p=()=>{c.beginPath();c.roundRect(x,y0,W-2*x,y1-y0,S6L.cardR)};/* its shadow only outside it, not under its glass */"
         "c.save();c.beginPath();c.rect(0,0,W,c.canvas.height);c.roundRect(x,y0,W-2*x,y1-y0,S6L.cardR);c.clip('evenodd');c.shadowColor='rgba(40,90,140,.22)';c.shadowBlur=30;c.shadowOffsetY=10;c.fillStyle='#fff';p();c.fill();c.restore();"
         "c.fillStyle=`rgba(255,255,255,${a})`;p();c.fill();c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=3;p();c.stroke()}",
}
# the words (the name, whose town): the look's ink, or the title's own; its shadow / its stroke
WORD = {
    '1': "(c,th,tt,s,x,y)=>{c.save();c.fillStyle=tt.ink||th.ink;if(tt.sh)[c.shadowColor,c.shadowBlur,c.shadowOffsetY]=tt.sh;c.fillText(s,x,y);c.restore()}",
    '2': "(c,th,tt,s,x,y,px)=>{c.save();c.fillStyle=c.strokeStyle=th.ink;if(tt.sw){c.lineWidth=px*tt.sw;c.lineJoin='round';c.strokeText(s,x,y)}c.fillText(s,x,y);c.restore()}",
}
WORD['3'] = WORD['2']
RULEINK = {'1': "tt.ink||th.ink", '2': "th.ink", '3': "th.ink"}
MARK = {
    '1': A_MARK,
    '2': ("[[Math.max(128,W/2-nw/2+24),[-128,-168]],[Math.min(W-128,W/2+nw/2-24),[-52,-12]]].forEach(([x,q])=>{/* [sharetitle] an edge: the same mark wider, below */"
          "if(tt.edge)s6Spark(c,x,L.nameY-42,q,th.mk,tt.edge[0],th.sw+tt.edge[1]);s6Spark(c,x,L.nameY-42,q,th.mk,th.sp,th.sw)});"),
}
MARK['3'] = MARK['2']


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, v):
    t = rep(t, A_DAY, '"昼":{' + DAY[v])
    t = rep(t, A_SP, A_SP.replace('"sp":"#f7d548","sw":12', SP[v]))
    t = rep(t, A_TH, "  /* [sharetitle] tt: the title's own look (a look without it: as before). " + DOC[v]
            + "; who: 「〜のまち」 [size, its rules' height%s]; cloud" % (", how near the picture's side the rules may come" if v == '3' else '') + ": the clouds this much lower */\n" + A_TH)
    t = rep(t, A_SKYL, "const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy)=>{const L=/* [sharetitle] */th.tt?{...S6L,cloudY:S6L.cloudY+th.tt.cloud}:S6L,fx=T.fx,")
    t = rep(t, A_CARD, "/* [sharetitle] what lies behind the title; and the title's words */\n"
            "const s6Plate=(c,W,tt)=>{" + PLATE[v] + "},\n  s6Word=" + WORD[v] + ";\n" + A_CARD + "const tt=(S6TH[S.T.time]||S6TH.昼).tt||{};")
    # the deeper sky lies under the sky's things (the clouds stay white), the oval and the band over them
    t = rep(t, A_SKY, "  s6Plate(c,W,tt);\n" + A_SKY if v == '1' else A_SKY + "  s6Plate(c,W,tt);\n")
    px = v != '1'   # the stroke goes by the words' size
    t = rep(t, A_NAME, "s6Word(c,th,tt,nt,W/2,L.nameY+nf*.36%s);" % (',nf' if px else ''))
    t = rep(t, A_MARK, MARK[v])
    t = rep(t, A_WHOF, ("const wf=" if px else "") + "s6Fit(c,wt,900,/* [sharetitle] */tt.who?tt.who[0]:50,W-380)")
    t = rep(t, A_WHO, "s6Word(c,th,tt,wt,W/2+3,L.whoY%s);" % (',wf' if px else ''))
    t = rep(t, A_RULE, "if(ll>24){const rh=tt.who?tt.who[1]:3;c.fillStyle=%s;c.fillRect(W/2-ww/2-26-ll,L.whoY-17-(rh-3),ll,rh);c.fillRect(W/2+ww/2+26,L.whoY-17-(rh-3),ll,rh)}" % RULEINK[v])
    if v == '3':   # the rules end inside the band
        t = rep(t, A_LL, "const ll=Math.min(110,(W-ww)/2-26-/* [sharetitle] */(tt.who?tt.who[2]:34));")
    if v == '1':   # on the deeper sky the birds are white like the words
        t = rep(t, A_BIRD, "L.whoY+24,/* [sharetitle] */tt.ink||th.ink)")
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

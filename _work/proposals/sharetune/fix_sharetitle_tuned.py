#!/usr/bin/env python3
"""[sharetitle] 「まちを送る」: the town's name and 「〜のまち」 in the picture of a DAY town, set off as tuned on the tuning page.

  python3 fix_sharetitle_tuned.py --src IN --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharetitle_tuned.py --src IN -o OUT       write the patched app

The look is the tuning page's readout
  形1 名前#ffffff 行#ffffff 太さ0.000 ふち0 かげ0.50 こさ0.00 (no haze) 空0.96 空下430 しるし0.57(#ffd138) しるしふち0
that is: a deeper sky (mid blue 31,111,198 at 96 %: .96 at the top, .86 of that at y 430, gone at y 760) behind the label, the name
and 「〜のまち」, fading out behind the town and lying under the clouds; the name, 「〜のまち」, its rules and the town's birds WHITE, the
words with a soft navy shadow (50 %, blur 14, 4 px down), no stroke, no edge; the marks beside the name #ffd138, 14 px wide, no edge;
the round white glow behind the name gone; 「〜のまち」 56 px instead of 50 and its rules 4 px instead of 3; a day town's clouds 80 px
lower, clear of 「〜のまち」 and its rules.

Only the day's look (S6TH.昼) gets new values. The code that reads them is shared, and a time of day without them is drawn exactly as
before: morning, dusk and night pictures do not change.
Inserted code is marked /* [sharetitle] ... */. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

A_DAY = '"昼":{"sky":["#86ccf4","#bfe4fa","#eaf7fe"],"ink":"#1d3766","halo":[255,255,255,0.75],'
A_SP = '"lb":["#f2857a","#fff"],"mk":"ray","sp":"#f7d548","sw":12,"lift":null,"pal":{"navy":"#1d3766","pt":"#1d3766","pink":"#fcd7d3",'
A_TH = "  S6TH={"
A_SKYL = "const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy)=>{const L=S6L,fx=T.fx,"
A_SKY = "  s6Sky(c,W,H,T,th,I,ix,iy,iw,ih,cy);\n"
A_NAME = "c.fillStyle=th.ink;c.fillText(nt,W/2,L.nameY+nf*.36);"
A_WHOF = "s6Fit(c,wt,900,50,W-380)"
A_WHO = "c.fillStyle=th.ink;c.fillText(wt,W/2+3,L.whoY);"
A_RULE = "if(ll>24){c.fillStyle=th.ink;c.fillRect(W/2-ww/2-26-ll,L.whoY-17,ll,3);c.fillRect(W/2+ww/2+26,L.whoY-17,ll,3)}"
A_CARD = "const s6Card=(c,W,H,S)=>{"
A_BIRD = "L.whoY+24,th.ink)"

# the day's look: no round glow, and the title's own values (see the comment put before S6TH)
DAY = ('"昼":{"sky":["#86ccf4","#bfe4fa","#eaf7fe"],"ink":"#1d3766","halo":[255,255,255,0],'
       '"tt":{"top":["31,111,198",430,760,0.96],"ink":"#ffffff","sh":["rgba(12,40,96,.5)",14,4],"who":[56,4],"cloud":80},')
DOC = ("  /* [sharetitle] tt: the title's own look (a look without it: as before). top ([r,g,b], y1, y2, a): a deeper sky over the top, a strong at the top, "
       ".86 of a at y1 and gone at y2; ink: the words', the rules' and the birds' own colour; sh: the words' shadow [colour, blur, down]; "
       "who: 「〜のまち」 [size, its rules' height]; cloud: the clouds this much lower */\n")
PLATE = ("const s6Plate=(c,W,tt)=>{if(tt.top){const [col,y1,y2,a]=tt.top,g=c.createLinearGradient(0,0,0,y2);g.addColorStop(0,`rgba(${col},${a})`);"
         "g.addColorStop(y1/y2,`rgba(${col},${.86*a})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(0,0,W,y2)}},\n")
WORD = "  s6Word=(c,th,tt,s,x,y)=>{c.save();c.fillStyle=tt.ink||th.ink;if(tt.sh)[c.shadowColor,c.shadowBlur,c.shadowOffsetY]=tt.sh;c.fillText(s,x,y);c.restore()};\n"


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t):
    t = rep(t, A_DAY, DAY)
    t = rep(t, A_SP, A_SP.replace('"sp":"#f7d548","sw":12', '"sp":"#ffd138","sw":14'))
    t = rep(t, A_TH, DOC + A_TH)
    t = rep(t, A_SKYL, "const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy)=>{const L=/* [sharetitle] */th.tt?{...S6L,cloudY:S6L.cloudY+th.tt.cloud}:S6L,fx=T.fx,")
    t = rep(t, A_CARD, "/* [sharetitle] what lies behind the title; and the title's words */\n" + PLATE + WORD
            + A_CARD + "const tt=(S6TH[S.T.time]||S6TH.昼).tt||{};")
    # the deeper sky lies under the sky's things: the clouds stay white
    t = rep(t, A_SKY, "  s6Plate(c,W,tt);\n" + A_SKY)
    t = rep(t, A_NAME, "s6Word(c,th,tt,nt,W/2,L.nameY+nf*.36);")
    t = rep(t, A_WHOF, "s6Fit(c,wt,900,/* [sharetitle] */tt.who?tt.who[0]:50,W-380)")
    t = rep(t, A_WHO, "s6Word(c,th,tt,wt,W/2+3,L.whoY);")
    t = rep(t, A_RULE, "if(ll>24){const rh=tt.who?tt.who[1]:3;c.fillStyle=tt.ink||th.ink;c.fillRect(W/2-ww/2-26-ll,L.whoY-17-(rh-3),ll,rh);c.fillRect(W/2+ww/2+26,L.whoY-17-(rh-3),ll,rh)}")
    # on the deeper sky the birds are white like the words
    t = rep(t, A_BIRD, "L.whoY+24,/* [sharetitle] */tt.ink||th.ink)")
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read())
    if a.check:
        print('ok'); return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.abspath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')


main()

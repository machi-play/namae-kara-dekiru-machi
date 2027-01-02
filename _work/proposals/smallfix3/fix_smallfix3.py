#!/usr/bin/env python3
"""[smallfix3] more small fixes from the user's review of 12/30:
  clouds   「雲が一か所に集まりすぎ」: the six clouds start a sixth of a turn apart, but the lower ones went round up to a third faster than the higher ones, so within a few
           minutes they caught each other up and bunched. Now all go round at one pace and keep their spacing; the start's jitter is halved (same draws).
  shop     「お店だけど、何屋さんかによって、カードを変える」: a tap on a shop gives the card of its kind (パン屋さん, 花屋さん, 本屋さん, 雑貨屋さん; the kind is the one its room is fitted as),
           each with a line of its own by day; at night (the shutter is down) one line for all four. Wording as the user gave it.
  beamgap  「灯台の夜の光の間隔を縮めて」: the lantern turns once in 4.2 s (was 7 s), so one of its two beams passes every 2.1 s (was 3.5 s)
  school   the school's card: the line 「階段の塔の時計は、町が生まれた時刻をさしています。」 is taken out, and its second line reads 「校庭にはサッカーゴールと鉄棒があって、休み時間は大にぎわいです。」 (the user's wording)
  jet2     (not in the default parts) the same jet, to twice its height (user, 12/31: 「元の高さの2倍ぐらいで」); use instead of jet
  jet      (not in the default parts) 市役所の噴水 on a tap rose to 5 times its height (「高くまで届き過ぎて不自然」): a lower version, 3.2 times
usage: fix_smallfix3.py (--check | -o OUT) --src IN [--part clouds]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
P = {
 'jet2': [("c:rxEase(a=>a<.5?4*Math.sin(Math.min(1,a/.4)*Math.PI/2):Math.max(0,4-6*(a-.5)**2),1.4,22),f(dt,n){const on=this.c.step(dt,n),u=on?this.c.c:0;rx(jt,'scale','y',u);",
          "c:rxEase(a=>a<.5?Math.sin(Math.min(1,a/.4)*Math.PI/2):Math.max(0,1-1.5*(a-.5)**2),1.4,22)/* [smallfix3] the jet rises to twice its height (was 5 times) */,f(dt,n){const on=this.c.step(dt,n),u=on?this.c.c:0;rx(jt,'scale','y',u);")],
 'jet': [("c:rxEase(a=>a<.5?4*Math.sin(Math.min(1,a/.4)*Math.PI/2):Math.max(0,4-6*(a-.5)**2),1.4,22),f(dt,n){const on=this.c.step(dt,n),u=on?this.c.c:0;rx(jt,'scale','y',u);",
          "c:rxEase(a=>a<.5?2.2*Math.sin(Math.min(1,a/.4)*Math.PI/2):Math.max(0,2.2-3.3*(a-.5)**2),1.4,22)/* [smallfix3] the jet rises to 3.2 times its height (was 5 times) */,f(dt,n){const on=this.c.step(dt,n),u=on?this.c.c:0;rx(jt,'scale','y',u);")],
 'shop': [("return sh&&p.y<c.e*.3+.45?'b_shop':'b_apt'}",
           "return sh&&p.y<c.e*.3+.45?/* [smallfix3] the shop's kind (the same draw as its room's and its light's) */'b_shop_'+['zakka','pan','hana','hon'][Math.floor(rng(b.ws^0x5a3e)()*4)]:'b_apt'}"),
          ("      b_shop:{t:'お店',l:[]},\n",
           "      b_shop:{t:'お店',l:[]},\n"
           "      b_shop_pan:{t:'パン屋さん',l:['焼きたてのパンがならぶ、町のパン屋さんです。',['!night','ガラスのむこうから、いいにおいがしてきそうです。'],['night','夜はシャッターを下ろして、明日の朝をまっています。']]},\n"
           "      b_shop_hana:{t:'花屋さん',l:['季節の花がならぶ、町の花屋さんです。',['!night','店先には、色とりどりの花がならんでいます。'],['night','夜はシャッターを下ろして、明日の朝をまっています。']]},\n"
           "      b_shop_hon:{t:'本屋さん',l:['棚いっぱいに本がならぶ、町の本屋さんです。',['!night','絵本や図鑑、まんがなど、いろいろな本があります。'],['night','夜はシャッターを下ろして、明日の朝をまっています。']]},\n"
           "      b_shop_zakka:{t:'雑貨屋さん',l:['かわいい小物がならぶ、町の雑貨屋さんです。',['!night','小さな贈りものを買いに、町の人がやってきます。'],['night','夜はシャッターを下ろして、明日の朝をまっています。']]},\n"),
          ("if(night&&/^(house|b_house|b_apt|b_shop)$/.test(k)){rxWindow(i);", "if(night&&/^(house|b_house|b_apt|b_shop(_\\w+)?)$/.test(k)){rxWindow(i);")],
 'beamgap': [("pv.userData.lbeam=bms;anim.push(t=>{pv.rotation.y=t*.0009;", "pv.userData.lbeam=bms;anim.push(t=>{pv.rotation.y=t*.0015/* [smallfix3] a beam passes every 2.1 s (was 3.5 s) */;")],
 'school': [("'校庭にはゴールと鉄棒があって、休み時間は大にぎわい。',['!tw','階段の塔の時計は、町が生まれた時刻をさしています。']]},", "'校庭にはサッカーゴールと鉄棒があって、休み時間は大にぎわいです。']},")],
 'clouds': [("const a0=k/6*Math.PI*2+q()*.7,rad=", "const a0=k/6*Math.PI*2+q()*.35/* [smallfix3] */,rad="),
            ("anim.push(t=>{const a=a0-t*.00002*/* the lower ones a little faster */(1.15-.3*(yy-ch)/1.4);g.position.x=",
             "anim.push(t=>{const a=a0-t*.00002/* [smallfix3] all at one pace, so they keep their spacing and never bunch */;g.position.x=")],
}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--part', default='clouds,shop,beamgap,school')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for k in a.part.split(','):
    for old, new in P[k]:
        if t.count(old) != 1:
            sys.exit('anchor %s x%d: %s' % (k, t.count(old), old[:50]))
        t = t.replace(old, new)
if a.check:
    print('ok', a.part); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

#!/usr/bin/env python3
"""[clockhour] 時計台のタップ (12/29: 「回っている途中に時刻を今に戻すのではなく、1時間後の時刻にする（少ししたら何気なく戻す）」).
Before: the minute hand swept once round in 1.8 s (the hour hand stood still) and the face snapped back to now.
Now the hands sweep on an hour, the hour hand moving with the minute hand, and stop there: the clock shows an hour from now. It stays so for 6 s, then only the hour hand
moves quietly back by its one hour (a twelfth of the face) over 1.4 s; the minute hand does not move, it already stands where it should (12/29: 「長針を一周させて戻るんじゃなくて少し動かすだけで戻る」). A tap while it is showing the later hour is left alone (the bell's chime still spreads).
usage: fix_clockhour.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("    /* 時計台: the hands sweep once round the face, quickly, and the bell's chime spreads from the top */\n",
  "    /* 時計台: the hands sweep on an hour (the hour hand with them) and stop there, an hour from now; after 6 s only the hour hand moves quietly back (the minute hand stays). The bell's chime spreads from the top ([clockhour]) */\n"),
 ("        return {t0:0,last:-1,f(dt,n){const a=(n-this.t0)/1000,D=1.8,u=Math.min(1,a/D),d=Math.round(60*u*u*(3-2*u));if(a>=D){put(m0);return false}if(d!==this.last){this.last=d;put(d?clockTex(h,(mi+d)%60):m0)}return true},end(){put(m0)}}},\n"
  "        (e,n)=>{if(!e.t0||n-e.t0>1800){e.t0=n;e.last=-1}});",
  "        return {t0:0,last:-1,f(dt,n){const a=(n-this.t0)/1000,D=1.8,HO=6,B=1.4,sm=u=>u*u*(3-2*u);if(a>=D+HO+B){put(m0);return false}\n"
  "            /* going: the minute hand once round, the hour hand on with it (d minutes on). Coming back: only the hour hand, a twelfth of an hour at a time; the minute hand already stands where it should */\n"
  "            const d=a<D?Math.round(60*sm(a/D)):60,k=a<D+HO?0:Math.round(12*sm((a-D-HO)/B)),key=d*100+k;\n"
  "            if(key!==this.last){this.last=key;put(k?clockTex(h+1-k/12,mi):d?clockTex(h+Math.floor((mi+d)/60),(mi+d)%60):m0)}return true},end(){put(m0)}}},\n"
  "        (e,n)=>{if(!e.t0||n-e.t0>9200){e.t0=n;e.last=-1}});"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

#!/usr/bin/env python3
"""[clockhour] 時計台のタップ (12/29: 「回っている途中に時刻を今に戻すのではなく、1時間後の時刻にする（少ししたら何気なく戻す）」).
Before: the minute hand swept once round in 1.8 s (the hour hand stood still) and the face snapped back to now.
Now a tap sweeps the hands on an hour, the hour hand moving with the minute hand, and they stop there. Every further tap (while it sweeps, while it stands, or while it is
turning back) adds another hour from where it is (12/29: 「連続で押されるとそこからも１時間ずつ動く」). Six seconds after the last sweep ends, with no more taps, only the hour hand
turns quietly back by all the hours it is ahead (1.4 s for one hour, at most 3 s); the minute hand does not move, it already stands where it should
(「長針を一周させて戻るんじゃなくて少し動かすだけで戻る」). The bell's chime spreads at every tap.
usage: fix_clockhour.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("    /* 時計台: the hands sweep once round the face, quickly, and the bell's chime spreads from the top */\n",
  "    /* 時計台: the hands sweep on an hour (the hour hand with them) and stop there, an hour on at every tap; 6 s after the last tap's sweep only the hour hand moves quietly back (the minute hand stays). The bell's chime spreads from the top ([clockhour]) */\n"),
 ("        return {t0:0,last:-1,f(dt,n){const a=(n-this.t0)/1000,D=1.8,u=Math.min(1,a/D),d=Math.round(60*u*u*(3-2*u));if(a>=D){put(m0);return false}if(d!==this.last){this.last=d;put(d?clockTex(h,(mi+d)%60):m0)}return true},end(){put(m0)}}},\n"
  "        (e,n)=>{if(!e.t0||n-e.t0>1800){e.t0=n;e.last=-1}});",
  "        /* ho: the hours the clock stands ahead of now; q, d: the minutes still to sweep in this run and those swept; a tap adds an hour (q += 60, also while it sweeps, holds or turns back).\n"
  "           Sweeping, the minute hand goes round and the hour hand on with it; 6 s after the last sweep ends only the hour hand turns quietly back by all it is ahead (the minute hand stands where it should) */\n"
  "        const show=(e,ho,dm)=>{const key=Math.round(ho*1200)+dm;if(key===e.last)return;e.last=key;put(key?clockTex(h+ho+Math.floor((mi+dm)/60),(mi+dm)%60):m0)},sm=u=>u*u*(3-2*u);\n"
  "        return {ph:'',ho:0,q:0,d:0,last:0,f(dt,n){if(this.ph==='go'){this.d=Math.min(this.q,this.d+dt*40);show(this,this.ho,Math.round(this.d));if(this.d>=this.q){this.ho+=this.q/60;this.q=this.d=0;this.ph='hold';this.th=n}}\n"
  "            else if(this.ph==='hold'){if(n-this.th>6000){this.ph='back';this.r0=this.ho;this.tb=n}}\n"
  "            else{const u=Math.min(1,(n-this.tb)/1000/Math.min(3,1.1+.3*this.r0));this.ho=this.r0-Math.round(12*this.r0*sm(u))/12;show(this,this.ho,0);if(u>=1){put(m0);return false}}return true},end(){put(m0)}}},\n"
  "        e=>{if(e.ph==='go')e.q+=60;else{e.ph='go';e.q=60;e.d=0}});"),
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

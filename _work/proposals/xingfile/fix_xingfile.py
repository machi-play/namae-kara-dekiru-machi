#!/usr/bin/env python3
"""[xingfile] 横断歩道: 向こうからも人が来ているときだけ一列で (12/29: 「２人分の幅しかないので、片方から２人、もう片方から１人が来たら、ぶつかってしまう」
「まだ２列で渡ってない？ 向こうからも人が来ているときだけ１列にする」).
A zebra crossing has room for 12 cm either side of its line. Each way has two lanes, 3.5 and 12 cm to the left of its way, so two cross abreast; the inner lanes of the
two ways are then only 7 cm apart, a bare 0.6-1.1 cm more than two people need to pass shoulder by shoulder (5.9-6.4 cm), and anyone not yet settled in a lane is in the way:
above all two who squeezed past each other at the kerb keep 7 cm aside from each other while within 20 cm, one on each side of the line, so one of them walks on the other way's half.
Now, while anyone is coming the other way on the crossing (out on it, or waiting at its far kerb), those out on it walk in one lane each way, 6 cm to the left of their
way (12 cm from the other way's): one who is beside another going its way, or less than 9 cm behind, eases its pace (down to half) and slides in behind, without stopping.
With nobody coming the other way two still cross abreast as before.
usage: fix_xingfile.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "let vf=1;if(w.s.k!=='x')for(const o of P){if(o===w||!o.g.visible||w.sq===o)continue;"
NEW = ("let vf=1;/* [xingfile] out on a crossing with anyone coming the other way on it (or waiting at its far kerb to): one lane each way, 6 cm to the left of its way; one beside another going its way\n"
       "               (of two abreast, the later in the list), or less than 9 cm behind, eases to as little as half its pace until it is behind, and slides in there\n"
       "               (and it no longer keeps aside from one going its way that it squeezed by at the kerb: that kept the two 14 cm apart, one of them on the other way's half) */\n"
       "            if(w.s.k==='x'&&!w.xw&&P.some(o=>o.g.visible&&o.s===w.s&&o.d!==w.d)){w.qo=.06;if(w.sq&&w.sq.s===w.s&&w.sq.d===w.d)w.sq=null;for(const o of P){if(o===w||!o.g.visible||o.s!==w.s||o.d!==w.d||o.xw||w.G&&o.G===w.G)continue;const a=(o.u-w.u)*w.d;\n"
       "              if(a>.09||a<-.005||a<=.005&&P.indexOf(o)>P.indexOf(w))continue;vf=Math.min(vf,Math.max(.5,Math.min(1,(a-.03)/.06)))}}\n"
       "            if(w.s.k!=='x')for(const o of P){if(o===w||!o.g.visible||w.sq===o)continue;")
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t.replace(OLD, NEW))

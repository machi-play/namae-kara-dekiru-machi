#!/usr/bin/env python3
"""[xingfile] 横断歩道は一列で (12/29: 「２人分の幅しかないので、片方から２人、もう片方から１人が来たら、ぶつかってしまう。いちれつになるように」).
On a zebra crossing each way had two lanes (3.5 and 12 cm to the left of its way), so two could cross abreast; with one coming the other way that made three across
a crossing that has room for two, and they ran into each other. Now each way has one lane (6 cm to the left of its way): those going the same way cross in
single file, one behind the other (the rule that nobody walks into the one ahead keeps them apart), and the two ways pass 12 cm apart.
usage: fix_xingfile.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = ("          /* a lane on a crossing (3.5 or 12 cm to the left of its way: two abreast 8.5 cm apart, and 7 cm from the other way's): the inner one, else the outer one, if nobody setting out that way at that end holds it */\n"
       "          lane=(w,s,d)=>{const h=P.filter(o=>o!==w&&o.s===s&&o.d===d&&(d>0?o.u:s.len-o.u)<.25).map(o=>o.qo);return [.035,.12].find(v=>!h.includes(v))??.035},\n")
NEW = ("          /* [xingfile] the lane on a crossing: one for each way, 6 cm to the left of its way (12 cm from the other way's), so those going the same way cross in single file and two ways always have room to pass */\n"
       "          lane=()=>.06,\n")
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

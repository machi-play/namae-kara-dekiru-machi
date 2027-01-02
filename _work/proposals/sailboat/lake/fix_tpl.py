#!/usr/bin/env python3
"""The lake's rowing boats (大きな湖＋桟橋・ボート, after 井の頭公園 and 芦ノ湖) drawn with more care (later_list 319: 「湖の船だけど、もう少し丁寧に書きたい」).
Both: rental rowboats after 井の頭公園 / 千鳥ヶ淵: cream hull with a raked pointed bow, a flat transom with the boat's number, a sheer rising to the bow and flared sides;
  a coloured gunwale cap; floor boards above the waterline; three thwarts; oarlocks; oars with blades. Up to three boats moored side by side, bows to the pier, oars shipped.
v1: two rowing boats out on the lake, half a lap apart, each with a rower pulling the oars (blades dip, sweep aft, come out feathered), surging a little on each stroke.
v2: as v1, but one of the two boats out is a swan boat (スワンボート, 井の頭公園 / 大濠公園) with two people pedalling it steadily.
usage: fix_lakeboat.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
OLD1=@@OLD1@@
OLD2=@@OLD2@@
NEW1=@@NEW1@@
SW=@@SW@@
NEW2=@@NEW2@@
C1=("with a boat tied at its end, rowing boats out on the water","with rowing boats moored side by side at it, boats out on the water")
C2=("rowing boats (one tied up at its end)","rowing boats (some moored side by side at it, two out on the lake)")
OUT={1:"[0,1].forEach(k=>rowBoat(0,0,0,BC[3-k],k?8:5,k*.5,way))",2:"{swanBoat(way);rowBoat(0,0,0,BC[3],8,.5,way)}"}
def apply(t,v):
    for a in (OLD1,OLD2,C1[0],C2[0]):
        if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a[:70]))
    n1=NEW1+('\n'+SW if v==2 else '')
    return t.replace(OLD1,n1).replace(OLD2,NEW2.replace('@@OUT@@',OUT[v])).replace(*C1).replace(*C2)
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in (1,2)];print('check ok');sys.exit()
if not a.o or a.o==MAIN or a.o.startswith('/home/user/name-town/'): sys.exit('refusing: give -o outside /home/user/name-town/')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

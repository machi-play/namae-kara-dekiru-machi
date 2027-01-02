#!/usr/bin/env python3
"""[gorgecorner] 橋のたもとの角で土が見える (user, on the town 滝 & 都: 「土が見えるのが気になる」).
Body: a bank's river wall stops .081 short of the cell's end where a bridge's end stands beside it, to leave room for the bridge's newel footing
(.501 to .54 out from the bank, .92 to 1 along it). The footing only reaches up to the street's kerb. Where the bank stands above that street
(a raised plot or a hill cut by the river beside the bridge's approach), the plot's own side face shows above the footing, between the river
wall's end (.419) and the street's retaining wall (.495): a strip of earth .076 wide, as tall as the bank stands over the street.
After: on such a bank the river wall's stone goes on behind the newel to the street wall, as a facing half a millimetre proud of the plot's side
(the newel and its lamp stand in front of it as before, .5 mm clear), from the river bed to 2 mm under the lawn's top. A bank level with its
street is untouched. No random draw is involved.
usage: fix_gorgecorner.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "[km,kp].forEach((k,m)=>{if(k===3)seg(m?.419:-.5,m?.5:-.419,.04,ty-.03,.019,.4895,'#8e877c')})})});"
NEW = ("[km,kp].forEach((k,m)=>{if(k===3){seg(m?.419:-.5,m?.5:-.419,.04,ty-.03,.019,.4895,'#8e877c');"
       "/* [gorgecorner] a bank that stands above the bridge's approach: the wall's stone goes on behind the newel to the street's retaining wall (a facing .5 mm proud of the plot's side, its end inside that wall), so no earth shows in the corner */"
       "if(topY(C[c.i+(m?1:-1)*p[0]][c.j+(m?1:-1)*p[1]])<ty-.05)seg(m?.4185:-.4975,m?.4975:-.4185,ty+.178,-.18,.001,.5,'#a8a196')}})})});")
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

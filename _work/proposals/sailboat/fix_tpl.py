#!/usr/bin/env python3
"""帆船のうかぶ海 (fx 'boats'): the sailboats sail, rock less and are drawn with more care (later_list 315: 「帆船は走っててほしいかも あと、揺れすぎ また、もう少し丁寧に描いて」).
Model (both): a family cruising sloop after the 20-25 ft boats off Japanese marinas (Yamaha 21/25): raked pointed bow, sheer, raked transom with a hung rudder and tiller,
  sheer stripe, dark boot stripe and antifouling; trunk cabin with windows; cockpit; mast with spreaders, stays and shrouds; boom; cambered mainsail and jib with a belly to leeward
  (set and trimmed under way, furled at anchor); subdued navigation lights (sidelights and sternlight under way, a white anchor light at the masthead) at 夕方 and 夜.
Rocking (both): heave with the swell, only a little of its slope, a slow roll/pitch of a degree or two; under way a steady heel of up to ~3 degrees to leeward.
v1 (after a marina's Sunday afternoon: a couple of boats out, the rest on their moorings): one or two boats sail long loops offshore, beating up in tacks when a leg lies into the wind, leaving a faint wake; the others lie at anchor.
v2 (after a club race day / a sailing school: everyone out): every boat sails, each on a shorter lane of its own (up to 3.8 long, so more of them find room) at a speed of its own; one that finds no room lies at anchor.
On a fireworks night every boat lies at anchor (the fireworks' boats keep clear of the berths as now).
usage: fix_sailboat.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
OLD=@@OLD@@
NEW=@@NEW@@
POL={1:'One or two of them are under way on long loops offshore; the others lie at anchor.',2:'Every boat is under way, each on a lane of its own at a speed of its own; one that finds no room lies at anchor.'}
NS={1:'Math.min(2,boats.length-1)',2:'boats.length'}
SP={1:'.085',2:'.06+.05*fr(ph*7.7)'}
LH={1:'3.5',2:'1.9'}
WA="if(best){const B={c:best.c,h:best.h},po=t=>"
WB="if(best){/* its run, for the sailboats to keep clear of */L.whr={x:best.c.x,z:best.c.z,h:best.h,a0:tx0*best.tr-hl,a1:tx1*best.tr+hl,hw};const B={c:best.c,h:best.h},po=t=>"
def apply(t,v):
    for a in (OLD,WA):
        if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a[:70]))
    return t.replace(OLD,NEW.replace('@@POLICY@@',POL[v]).replace('@@NSAIL@@',NS[v]).replace('@@SPEED@@',SP[v]).replace('@@LHALF@@',LH[v])).replace(WA,WB)
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in (1,2)];print('check ok');sys.exit()
if not a.o or a.o==MAIN or a.o.startswith('/home/user/name-town/'): sys.exit('refusing: give -o outside /home/user/name-town/')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

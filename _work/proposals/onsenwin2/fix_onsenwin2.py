#!/usr/bin/env python3
"""温泉街の旅館の窓 2 (later_list 281 + 391): other ground floors for the inn. Main already has 案3 (upstairs 虫籠窓: thick white plaster bars over a dark pane that glows at dusk,
on the front and the two ends; no windows at the back on either floor; 連子 slats over shoji on the ground floor's ends and front). This replaces only the ground floor's front:
  B 格子戸と出格子 : a low, wide projecting lattice (出格子) in each bay either side of the entrance, a shoji behind it showing warm light at dusk (Kyoto machiya / inns)
  C 腰板と格子のガラス戸: dark wainscot (腰板) along the bottom of each bay, wide sliding glass doors with thin timber lattice above it, the lobby lit warm at dusk (Kinosaki inns)
  D 縁台と簾       : 連子格子 windows as now, bamboo blinds (簾) hung under the eaves in the outer bays, a wooden bench (縁台) beside the entrance (onsen-town inn fronts)
The entrance (noren, doors, lanterns, step) is not touched; nothing reaches into the posts, lanterns, noren or step.
usage: fix_onsenwin2.py --variant B|C|D [--src IN] -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
# on main (merge48 on) the inn's windows are already 案3 with the back wall plain (this script's former variant A); its ground-floor front is this one line
A = "          /* 案3のまま: 連子格子 windows on the front too */front(0,ren);"

V = {
'B': ("          /* 格子戸と出格子 (the ground floor of a Kyoto machiya or inn): in each bay a low, wide lattice bay (出格子) .2 across and 4 cm out, from .055 to .21, over a shoji that glows warm at dusk;\n"
      "             a sill board, two side boards, a head board, fifteen slats across the front and a rail behind them; its foot stays 5 mm above the step's top, its head 6 mm under the lanterns' caps */\n"
      "          front(0,(u,W)=>{win(DW,pm(sj,'#ffffff','#ffd9a0'),.17,.12,u,.135,W,.01,.007);wb(DW,.2,.012,-.0045,.042,u,.061,W);wb(DW,.2,.01,-.0045,.046,u,.205,W);[-1,1].forEach(e=>wb(DW,.008,.133,-.0045,.04,u+e*.096,.1335,W));\n"
      "            for(let i=-7;i<=7;i++)wb(DW,.006,.133,.032,.038,u+i*.0122,.1335,W);wb(DW,.186,.006,.025,.031,u,.18,W)});"),
'C': ("          /* 腰板と格子のガラス戸 (an inn's lobby front, as at Kinosaki): in each bay, from post to post (3 mm clear), dark wainscot (腰板) with battens to .09 under a cap rail,\n"
      "             then two sliding glass doors with a thin timber lattice, on two tracks, up to a head rail at .21–.22 (6 mm under the lanterns' caps, behind them); the lobby behind stays lit warm at dusk */\n"
      "          const gl=pm(tx(x=>{x.fillStyle='#ffffff';x.fillRect(0,0,64,64);x.fillStyle='#6a4a32';[16,32,48].forEach(i=>x.fillRect(i-1,0,2,64));[21,42].forEach(i=>x.fillRect(0,i-1,64,2))}),'#8f9a9e','#ffdcaa');\n"
      "          front(0,(u,W)=>{wb(DW,.21,.06,-.0045,.008,u,.06,W);for(let i=-3;i<=3;i++)wb(DW,.006,.06,.008,.011,u+i*.03,.06,W);wb(DW,.21,.008,-.0045,.013,u,.094,W);\n"
      "            [-1,1].forEach(e=>win(DW,gl,.106,.112,u+e*.052,.154,W,.007,e<0?.006:.0095));wb(DW,.21,.01,-.0045,.01,u,.215,W)});"),
'D': ("          /* 縁台と簾 (an onsen-town inn's eaves): 連子格子 windows; in the outer bays a bamboo blind (簾) hangs from a rail under the lower roof (.308, below its .31 soffit) to halfway down the window (a bamboo bar along its foot),\n"
      "             3 cm out of the wall, in front of the posts (.017 out) and well away from the lanterns, which hang in the inner bays */\n"
      "          front(0,ren);const su=tx(x=>{x.fillStyle='#d8bf8c';x.fillRect(0,0,64,64);x.fillStyle='#a8875a';for(let i=0;i<64;i+=3)x.fillRect(0,i,64,1);x.fillStyle='#6b4a2a';[14,49].forEach(i=>x.fillRect(i,0,2,64))});\n"
      "          [-1,1].forEach(e=>{const u=e*.48,W=WF[0];add(new THREE.BoxGeometry(.2,.175,.003),new THREE.MeshStandardMaterial({map:su,roughness:.9}),u,.2175,-.2+.0295,{},false);wb(DW,.21,.005,.026,.033,u,.3055,W);wb(DW,.204,.005,.027,.032,u,.1315,W)});\n"
      "          /* the 縁台: a low wooden bench (seat at a sitter's height) beside the entrance, just out from under the eaves, clear of the step, the path's edge and the lanterns, a red felt cloth on it */\n"
      "          {const bx=.27,bz=-.115;B(.16,.008,.05,'#8a5a38',bx,.072,bz);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>B(.008,.042,.008,'#6b4428',bx+a*.07,.03,bz+b*.018));[-1,1].forEach(e=>B(.136,.006,.006,'#6b4428',bx,.045,bz+e*.018));B(.1,.002,.046,'#b8352d',bx,.08,bz)}"),
}


def apply(t, v):
    n = t.count(A)
    if n != 1:
        sys.exit('anchor x%d' % n)
    return t.replace(A, V[v])


p = argparse.ArgumentParser()
p.add_argument('--variant', default='B', choices=sorted(V))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in V:
        apply(t, v)
    print('check ok')
    sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o outside /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)

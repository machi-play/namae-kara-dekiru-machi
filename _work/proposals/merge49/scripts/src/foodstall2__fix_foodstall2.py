#!/usr/bin/env python3
"""The FOOD stall at the open-air stage (野外ステージ): tidier small props on its counter, and 「ポップコーン」 on the popcorn machine.
User: 「ポップコーンが雑なんじゃなくて、ケチャップの容器とかが雑だった」 and 「マシンの上にも何か書いてほしい」.
The canopy (with its FOOD board), the counter, the popcorn machine and the stallholder stay as they are. Every variant:
  - the yellow board on top of the popcorn machine reads 「ポップコーン」 (red on yellow) from the front and from the back
    (two single-sided boards back to back in place of the plain yellow box: nothing coplanar); the right bulb hangs a little to the left
    (x .76 -> .715, over the popcorn cups) so it no longer covers that board from the front;
  - ketchup and mustard as squeeze bottles (tapered body, shoulder, cap, nozzle) standing in a wire caddy, not two bare cylinders;
  - popcorn cups as tapered red-and-white striped paper cups, the popcorn heaped just above the rim, sized to the stallholder's hand;
  - the drinks as paper cups with a lid and a straw.
  v1 the above.
  v2 v1 plus a napkin holder by the machine and a small menu stand 「ポップコーン」「ホットドッグ」 at the counter's left end.
  v3 v2 plus the hot-dog tray tidied: a steel tray with a low rim and a paper liner, four hot dogs sized to the hand
     (each sausage just longer than its bun, a line of mustard on top).
usage: fix_foodstall2.py --variant 1|2|3 [--src IN] -o OUT  |  fix_foodstall2.py --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

PROPS_OLD = ("/* ホットドッグ・ポップコーンの売店: a popcorn machine, hot dogs on a tray, ketchup and mustard, popcorn tubs and paper cups */"
             "bx(.085,.006,.06,'#c9ccd1',.6,.14,.66);[.643,.66,.677].forEach(z=>{F(new THREE.CapsuleGeometry(.0075,.03,3,8).rotateZ(Math.PI/2),'#e0a458',.6,.1535,z);"
             "F(new THREE.CapsuleGeometry(.0045,.042,3,6).rotateZ(Math.PI/2),'#b5452b',.6,.1595,z)});"
             "cy(.0055,.0055,.03,'#d7263d',.515,.14,.715);cy(.0055,.0055,.03,'#ffd23f',.53,.14,.715);"
             "[.69,.72].forEach(x=>{cy(.011,.009,.026,'#d7263d',x,.14,.72);dome(.011,.8,'#fff0b8',x,.166,.72)});"
             "[.56,.585].forEach(x=>cy(.01,.008,.024,'#f4f1ea',x,.14,.715));")
TRAY_OLD = PROPS_OLD[PROPS_OLD.index("bx(.085"):PROPS_OLD.index("cy(.0055")]
PLATE_OLD = "bx(.058,.016,.003,'#ffd23f',X,.257,Z+.026);"
PLATE_NEW = ("/* [foodstall2] the board on top of the machine reads ポップコーン, front and back: two single-sided boards back to back (3 mm apart, each seen only from its own side) */"
             "sign('ポップコーン','#ffd23f','#d7263d',.058,.016,X,.265,Z+.0275);sign('ポップコーン','#ffd23f','#d7263d',.058,.016,X,.265,Z+.0245,Math.PI);")
BULB_OLD = "[.56,.76].forEach(x=>{cy(.0015,.0015,.118,'#2b2e36',x,.27,.735,5);"
BULB_NEW = "/* [foodstall2] the right bulb hangs left of the popcorn machine, so it no longer hides the machine's board from the front */[.56,.715].forEach(x=>{cy(.0015,.0015,.118,'#2b2e36',x,.27,.735,5);"
MERGE_OLD = "FM.forEach((gs,c)=>add(BGU.mergeGeometries(gs.map(g=>g.index?g.toNonIndexed():g)),c,0,0,0))"
MERGE_NEW = ("/* a colour with an 's' after it is smooth-shaded (the round bottles and cups) */"
             "FM.forEach((gs,c)=>{const sm=c.length>7;add(BGU.mergeGeometries(gs.map(g=>g.index?g.toNonIndexed():g)),sm?c.slice(0,7):c,0,0,0,sm?{flatShading:false}:undefined)})")

# helpers on the counter (top .14): a squeeze bottle, a wire caddy holding two, a striped popcorn cup heaped with popcorn, a drink with lid and straw
HELP = ("const bt=(x,z,c,cc,y)=>{cy(.004,.0046,.016,c+'s',x,y,z,12);cy(.0016,.004,.0045,c+'s',x,y+.016,z,12);cy(.0021,.0021,.0035,cc+'s',x,y+.0205,z,12);cy(.0004,.0015,.006,cc+'s',x,y+.024,z,8)},"
        "caddy=(x,z)=>{bx(.025,.003,.013,'#9aa0a8',x,.14,z);[-1,1].forEach(e=>bx(.0015,.03,.0015,'#9aa0a8',x+e*.0112,.143,z-.0058));bx(.024,.0015,.0015,'#9aa0a8',x,.1715,z-.0058);"
        "bt(x-.0055,z,'#c8102e','#9e0c24',.143);bt(x+.0055,z,'#f2c400','#d29c00',.143)},"
        "pc=(x,z)=>{const rt=.0085,rb=.0065,h=.02,y=.14;for(let i=0;i<8;i++)F(new THREE.CylinderGeometry(rt,rb,h,2,1,true,i*Math.PI/4,Math.PI/4),i%2?'#fbf7efs':'#d7263ds',x,y+h/2,z);"
        "const R=rt-(rt-rb)*.002/h-.0001,b=y+h-.002;dome(R,.75,'#fff0b8s',x,b,z,12);[0,2.1,4.2].forEach(a=>ball(.0022,'#fff6d2',x+Math.cos(a)*.004,b+.75*Math.sqrt(R*R-.000016)-.0008,z+Math.sin(a)*.004))},"
        "dk=x=>{cy(.0068,.0055,.019,'#f4f1eas',x,.14,.722,12);cy(.0071,.0071,.0018,'#e3ded4s',x,.159,.722,12);cy(.0006,.0006,.013,'#d7263d',x+.002,.159,.722,5)};")
POPS = "pc(.695,.722);pc(.716,.722);"
V1 = ("/* [foodstall2] ホットドッグ・ポップコーンの売店: hot dogs on a tray; ketchup and mustard squeeze bottles in a wire caddy; striped popcorn cups; drinks with lids and straws */"
      + HELP + TRAY_OLD + "caddy(.52,.722);" + POPS + "dk(.56);dk(.585);")
NAPMENU = ("/* a napkin holder beside the machine */bx(.016,.003,.01,'#c9ccd1',.823,.14,.722);[-1,1].forEach(e=>bx(.0015,.016,.01,'#c9ccd1',.823+e*.007,.143,.722));bx(.012,.014,.008,'#ffffff',.823,.143,.722);"
           "/* a small menu stand at the left end: a wooden foot and a board leaning back a little, two lines on its face, plain on its back */"
           "bx(.044,.004,.012,'#8a6a4a',.503,.14,.722);{const t=-.2,u=[Math.cos(t),Math.sin(t)],cyy=.144+.015*u[0],cz=.719;"
           "[['ポップコーン',.0075],['ホットドッグ',-.0075]].forEach(([s,o])=>{const m=sign(s,'#2f3a33','#ffffff',.04,.015,.503,cyy+o*u[0],cz+o*u[1]);m.rotation.x=t});"
           "const k=sign('','#2f3a33','#2f3a33',.04,.03,.503,cyy+.002*u[1],cz-.002*u[0],Math.PI);k.rotation.x=t}")
V2 = ("/* [foodstall2] ホットドッグ・ポップコーンの売店: hot dogs on a tray; ketchup and mustard squeeze bottles in a wire caddy; striped popcorn cups; drinks with lids and straws; a napkin holder and a menu stand */"
      + HELP + TRAY_OLD + "caddy(.535,.722);" + POPS + "dk(.565);dk(.588);" + NAPMENU)
TRAY3 = ("/* the hot-dog tray: steel with a low rim and a paper liner, four hot dogs sized to the hand, each sausage a little longer than its bun, a line of mustard on top */"
         "bx(.071,.003,.052,'#c9ccd1',.6,.14,.66);[-1,1].forEach(e=>{bx(.075,.007,.002,'#c9ccd1',.6,.14,.66+e*.027);bx(.002,.007,.052,'#c9ccd1',.6+e*.0365,.14,.66)});bx(.069,.0006,.05,'#f4efe2',.6,.143,.66);"
         "[.642,.654,.666,.678].forEach(z=>{F(new THREE.CapsuleGeometry(.0058,.022,3,8).rotateZ(Math.PI/2),'#e0a458s',.6,.1494,z);F(new THREE.CapsuleGeometry(.0034,.03,3,8).rotateZ(Math.PI/2),'#b5452bs',.6,.153,z);"
         "F(new THREE.CapsuleGeometry(.0008,.024,2,5).rotateZ(Math.PI/2),'#f2c400s',.6,.1568,z)});")
V3 = ("/* [foodstall2] ホットドッグ・ポップコーンの売店, everything on the counter sized to the stallholder's hands and resting on the counter: the hot-dog tray; ketchup and mustard squeeze bottles in a wire caddy; striped popcorn cups; drinks with lids and straws; a napkin holder and a menu stand */"
      + HELP + TRAY3 + "caddy(.535,.722);" + POPS + "dk(.565);dk(.588);" + NAPMENU)
VAR = {1: V1, 2: V2, 3: V3}


def patch(h, v):
    for o in (PROPS_OLD, PLATE_OLD, MERGE_OLD, BULB_OLD):
        if h.count(o) != 1:
            raise ValueError(f'anchor x{h.count(o)} (want 1): {o[:70]}')
    if '[foodstall2]' in h:
        raise ValueError('already applied')
    return h.replace(PROPS_OLD, VAR[v]).replace(PLATE_OLD, PLATE_NEW).replace(MERGE_OLD, MERGE_NEW).replace(BULB_OLD, BULB_NEW)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--variant', type=int, choices=sorted(VAR))
    a.add_argument('--check', action='store_true')
    a.add_argument('--src', default=MAIN)
    a.add_argument('-o', '--out')
    x = a.parse_args()
    h = open(x.src, encoding='utf8').read()
    if x.check:
        for v in VAR:
            try:
                patch(h, v)
            except ValueError as e:
                sys.exit(f'fix_foodstall2 v{v}: {e}')
        print('fix_foodstall2: all variants apply cleanly to', x.src)
        return
    if not x.variant or not x.out:
        a.error('--variant and -o are needed (or --check)')
    out = os.path.realpath(x.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('fix_foodstall2: refusing to write under /home/user/name-town')
    try:
        n = patch(h, x.variant)
    except ValueError as e:
        sys.exit(f'fix_foodstall2: {e}')
    open(out, 'w', encoding='utf8').write(n)
    print('fix_foodstall2: variant', x.variant, '->', out)


if __name__ == '__main__':
    main()

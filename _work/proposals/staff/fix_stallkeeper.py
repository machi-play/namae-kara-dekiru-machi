#!/usr/bin/env python3
"""[staff] The FOOD stall's keeper at the open-air stage (野外ステージ) (later_list 399 「FOODのところには、店員は置かないの？」, 401 「夏祭り以外の可能性もあることに考慮はしておく」).
Applies on top of fix_foodstall.py --variant N (the same N here): one stallholder stands behind the counter on a duckboard, facing the customers,
the town's own figure (person: capsule body, sphere head, the stage band's scale) with arms, dressed for the stall and the season (ref: 屋台・売店の店主):
  the counter is made as deep as a real stall's (about 90 cm) so there is room behind it, and the food on it is laid out again on the shallower top;
  the roof, its FOOD board, the posts and the back wall stand .06 higher (event-tent eaves), so the board does not hide the keeper's head from the usual view.
  v1 焼きそば・たこ焼き: turns the yakisoba with a spatula (ヘラ) over the griddle
  v2 ホットドッグ・ポップコーン: a 売店 uniform (cap and apron in the stall's red), tongs over the hot dogs
  v3 かき氷・ラムネ: holds out a cup of shaved ice
Dress by the town's season and fireworks: in summer, or on a town with fireworks, a 法被 and a twisted towel headband (v1, v3; v2 keeps its uniform with a towel round the neck);
in spring and autumn a samue-like top and a head cloth (v1) or a shirt, apron and cap (v2, v3); in winter a padded jacket and a knit cap with an apron over it.
The only motion is a slow turn of the right hand (a few degrees, a 4-second swing). At dusk and at night the stall's two bulbs light the keeper softly (a faint warm glow, no new light).
Nothing draws from the town's random stream.
usage: fix_stallkeeper.py --variant 1|2|3 --src FOODSTALL_OUT -o OUT  |  fix_stallkeeper.py --check [--src FOODSTALL_OUT]"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from staff_helper import put_helper, refuse_out
MAIN = '/home/user/name-town/index.html'
FS = '/home/user/proposals/foodstall/fix_foodstall.py'
ns = {}
exec(open(FS, encoding='utf8').read().split('\ndef apply')[0], ns)  # A, COMMON, FOOD, TAIL of the food-stall proposal
FOOD0 = ns['FOOD']
# the counter only as deep as a real stall's, and the roof, its name board, the posts and the back wall .06 higher (the eaves of an event tent, about 2.6 m):
# under the old roof the board hid the keeper's head from the usual view (from 30° above, the board's foot was at the keeper's chin)
STALL = [
 ("B(.36,.14,.24,'#fbf7ef',.66,0,.62);/* back wall and posts reach right up into the sloping roof (its underside is .343 over the wall, .32 over the posts): no gap under it */B(.36,.348,.025,'#fbf7ef',.66,0,.505);",
  "/* [staff] the counter only as deep as a real stall's (about 90 cm), so the keeper stands behind it on a duckboard laid on the ground; the roof, its board, the posts and the back wall\n"
  "           stand .06 higher than before (the eaves of an event tent), so the board no longer hides the keeper's head from the usual view */"
  "B(.36,.14,.12,'#fbf7ef',.66,0,.68);B(.34,.008,.1,'#9a7a56',.66,.03,.5685,{},false);"
  "/* back wall and posts reach right up into the sloping roof (its underside is .403 over the wall, .38 over the posts): no gap under it */B(.36,.408,.025,'#fbf7ef',.66,0,.505);"),
 ("[-.19,.19].forEach(dx=>B(.018,.326,.018,'#8a6a4a',.66+dx,0,.752));", "[-.19,.19].forEach(dx=>B(.018,.386,.018,'#8a6a4a',.66+dx,0,.752));"),
 ("'#ff5a3c',.66,.34,.62);aw.rotation.x=.1;", "'#ff5a3c',.66,.4,.62);aw.rotation.x=.1;"),
 ("cy(.0015,.0015,.058,'#2b2e36',x,.27,.735,5)", "cy(.0015,.0015,.118,'#2b2e36',x,.27,.735,5)"),
]
# the food laid out again on the shallower counter (z .62 to .74, top .14); the keeper's own spatula, tongs or cup is in the hand
FOOD1 = {
 1: ("/* 焼きそば・たこ焼きの屋台: a griddle with a heap of yakisoba (cabbage and red ginger on it) and a spatula laid by it, a takoyaki plate, white packs and boats, drinks */"
     "bx(.13,.012,.09,'#2b2e36',.57,.14,.675);dome(.032,.7,'#b97835',.555,.152,.675,12);bx(.006,.003,.035,'#c9ccd1',.628,.152,.66);"
     "[[-.016,-.006,'#7fb24a'],[.01,.01,'#7fb24a'],[.017,-.01,'#7fb24a'],[-.004,.014,'#e0475b'],[.006,-.008,'#e0475b']].forEach(([dx,dz,c])=>bx(.008,.006,.008,c,.555+dx,.152+.0224*Math.sqrt(1-(dx/.032)**2-(dz/.032)**2)-.004,.675+dz));"
     "bx(.07,.014,.05,'#2b2e36',.68,.14,.67);for(let i=0;i<3;i++)for(let j=0;j<2;j++)ball(.0085,'#a8642e',.66+i*.02,.158,.658+j*.024);"
     "bx(.05,.022,.036,'#ffffff',.785,.14,.71);bx(.04,.016,.03,'#e3c48f',.785,.14,.65);"
     "[['#ff8c2a',.645],['#7ac943',.675],['#f4f1ea',.705]].forEach(([c,z])=>cy(.01,.008,.024,c,.7375,.14,z));\n"),
 2: ("/* ホットドッグ・ポップコーンの売店: a popcorn machine, hot dogs on a tray, ketchup and mustard, popcorn tubs and paper cups */"
     "bx(.07,.018,.055,'#d7263d',.77,.14,.68);bx(.064,.05,.05,'#ffe08a',.77,.158,.68);bx(.072,.012,.058,'#d7263d',.77,.208,.68);"
     "bx(.085,.006,.06,'#c9ccd1',.6,.14,.66);[.643,.66,.677].forEach(z=>{F(new THREE.CapsuleGeometry(.0075,.03,3,8).rotateZ(Math.PI/2),'#e0a458',.6,.1535,z);F(new THREE.CapsuleGeometry(.0045,.042,3,6).rotateZ(Math.PI/2),'#b5452b',.6,.1595,z)});"
     "cy(.0055,.0055,.03,'#d7263d',.515,.14,.715);cy(.0055,.0055,.03,'#ffd23f',.53,.14,.715);"
     "[.69,.72].forEach(x=>{cy(.011,.009,.026,'#d7263d',x,.14,.72);dome(.011,.8,'#fff0b8',x,.166,.72)});"
     "[.56,.585].forEach(x=>cy(.01,.008,.024,'#f4f1ea',x,.14,.715));\n"),
 3: ("/* かき氷・ラムネの屋台: an ice shaver over a cup, shaved-ice cups with strawberry, melon, blue Hawaii and lemon syrup, syrup bottles, bottles of ramune and juice in an ice tub */"
     "bx(.05,.01,.055,'#d7263d',.7,.14,.6725);bx(.012,.058,.012,'#d7263d',.7,.15,.652);bx(.05,.012,.055,'#d7263d',.7,.208,.6725);bx(.03,.03,.03,'#e6f6ff',.7,.178,.68);cy(.009,.007,.014,'#ffffff',.7,.15,.685);"
     "[['#ff4d6d',.55],['#6fd35a',.58],['#4aa8ff',.61],['#ffe14d',.64]].forEach(([c,x])=>{cy(.011,.008,.016,'#ffffff',x,.14,.71);dome(.013,1.1,c,x,.156,.71)});"
     "[['#ff4d6d',.53],['#6fd35a',.55],['#4aa8ff',.57]].forEach(([c,x])=>{cy(.0065,.0065,.03,c,x,.14,.655);cy(.003,.004,.01,c,x,.17,.655)});"
     "bx(.09,.022,.06,'#2b86c5',.79,.14,.665);bx(.084,.006,.054,'#e3f4ff',.79,.162,.665);"
     "[[-.028,-.014,'#8fd6e8'],[-.008,.012,'#8fd6e8'],[.012,-.012,'#ff8c2a'],[.03,.012,'#8fd6e8'],[-.03,.014,'#ff8c2a']].forEach(([dx,dz,c])=>cy(.0055,.0055,.04,c,.79+dx,.15,.665+dz));\n"),
}
# fix_foodstall --variant 4 (variant 2 with the finer popcorn machine): the same stall and keeper as 2, the machine moved back with the shallower counter
OLD2 = "bx(.07,.018,.055,'#d7263d',.77,.14,.68);bx(.064,.05,.05,'#ffe08a',.77,.158,.68);bx(.072,.012,.058,'#d7263d',.77,.208,.68);"
assert FOOD1[2].count(OLD2) == 1 and ns['POP'].count('Z=.58') == 1
FOOD1[4] = FOOD1[2].replace(OLD2, '')[:-1] + ns['POP'].replace('Z=.58', 'Z=.68') + '\n'
SIGN = "sign('FOOD','#ff5a3c','#ffffff',.3,.065,.66,.33,.772);"
SIGN1 = "sign('FOOD','#ff5a3c','#ffffff',.3,.065,.66,.39,.772);"
# the keeper: x along the counter, what the right hand holds (in the hand's upright frame: y up, z toward the customers), the clothes by season
KEEP = {
 1: (".64", "/* a spatula (ヘラ): a wooden grip, a steel shank down to the blade just over the griddle */"
            "H(new THREE.CylinderGeometry(.0028,.0028,.014,6).rotateX(Math.PI/2),'#8a5a3a',0,.002,.006);"
            "H(new THREE.CylinderGeometry(.0012,.0012,.026,5).rotateX(Math.PI/2+.32),'#c9ccd1',0,-.003,.024);H(new THREE.BoxGeometry(.016,.002,.016),'#d9dce0',0,-.008,.042)",
     "fest?{top:'#26365e',hp:'#f4f1ea',sl:1,hat:'hachi'}:winter?{top:'#5b4a3a',puff:1,ap:'#2f3542',hat:'knit',hc:'#a33a3a'}:{top:'#4b5a74',hp:'#36405a',hat:'wrap'}"),
 2: (".64", "/* tongs over the hot dogs */[-1,1].forEach(e=>H(new THREE.CylinderGeometry(.0012,.0012,.034,5).rotateX(Math.PI/2).rotateY(e*.06),'#c9ccd1',e*.0012,.004,.017))",
     "winter?{top:'#2f3a4f',puff:1,ap:'#d7263d',hat:'knit',hc:'#d7263d'}:{top:'#f4f1ea',sl:T.season==='夏'?1:0,tw:T.season==='夏'?1:0,ap:'#d7263d',hat:'cap',hc:'#d7263d'}"),
 3: (".6", "/* a cup of shaved ice held out to a customer */H(new THREE.CylinderGeometry(.009,.007,.014,10),'#ffffff',0,.016,.004);H(SPH(.0105,10,6,0,Math.PI*2,0,Math.PI/2).scale(1,1.1,1),'#ff4d6d',0,.023,.004)",
     "fest?{top:'#3d8fd0',hp:'#f4f1ea',sl:1,hat:'hachi'}:winter?{top:'#5a6b7d',puff:1,ap:'#2b86c5',hat:'knit',hc:'#e9e4da'}:{top:'#f4f1ea',ap:'#2b86c5',hat:'cap',hc:'#2b86c5'}"),
}
KEEP[4] = KEEP[2]


def keeper(v):
    x, prop, wear = KEEP[v]
    return ("{/* [staff] the stallholder behind the counter, facing the customers, standing on the duckboard (top .038): dressed by the season (a 法被 and a towel headband only in summer or\n"
            "           on a town with fireworks; a padded jacket and a knit cap in winter), the right arm over the counter with what the stall uses, the left hand resting at the side;\n"
            "           only the right hand turns, slowly. At dusk and at night the stall's bulbs light the keeper softly */\n"
            "          const fest=T.season==='夏'||T.fx.has('fireworks'),k=staff(g," + x + ",.01,.575,0,.95,Object.assign(" + wear + ",{ra:[1.05,1.75,0],la:[.26,.44,.1],glow:lit?(night?.16:.09):0})),hu=k.userData.hand,wr=k.userData.wrist,\n"
            "            H=(geo,c,x,y,z)=>{const m=new THREE.Mesh(geo,mat(c,{flatShading:false}));m.position.set(x,y,z);m.castShadow=true;hu.add(m)};\n"
            "          " + prop + ";\n"
            "          anim.push(t=>{wr.rotation.y=.22*Math.sin(t*.0016)})}\n"
            "        ")


def apply(t, v):
    t = put_helper(t)
    for a, b in STALL + [(FOOD0[v], FOOD1[v]), (SIGN, keeper(v) + SIGN1)]:
        if t.count(a) != 1:
            raise SystemExit('variant %d: anchor x%d: %s' % (v, t.count(a), a[:70]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', type=int, default=1, choices=sorted(KEEP))
    p.add_argument('--src', help='the output of fix_foodstall.py --variant N (the same N); with --check alone, main + each fix_foodstall variant')
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    if a.check:
        if a.src:
            t = open(a.src, encoding='utf8').read()
            vs = [v for v in KEEP if FOOD0[v] in t]
            if len(vs) != 1:
                raise SystemExit('--src is not a fix_foodstall output')
            apply(t, vs[0]); print('check ok (variant %d)' % vs[0])
        else:
            m = open(MAIN, encoding='utf8').read()
            fa = ns['A']
            if m.count(fa) != 1:
                raise SystemExit('main: fix_foodstall anchor x%d' % m.count(fa))
            for v in KEEP:
                apply(m.replace(fa, ns['COMMON'] + FOOD0[v] + ns['TAIL']), v)
            print('check ok (main + fix_foodstall 1-4)')
        sys.exit()
    refuse_out(a.o, MAIN)
    if not a.src:
        raise SystemExit('give --src: the output of fix_foodstall.py --variant %d' % a.variant)
    t = open(a.src, encoding='utf8').read()
    if FOOD0[a.variant] not in t:
        raise SystemExit('--src is not fix_foodstall --variant %d' % a.variant)
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)

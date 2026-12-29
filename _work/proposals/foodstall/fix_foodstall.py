#!/usr/bin/env python3
"""The FOOD stall at the open-air stage (野外ステージ): its front posts and food on its counter (later_list 288, 289).
288 「急に細くなっている」: each front post stood half inside the counter's front face, so below the counter top only
    half of it showed and it looked thinner there. Now each post is one square timber of the same size from the
    ground into the roof, standing just outside the counter's front corner; the roof is a little wider to cover it.
289 「FoodのところになにかFoodを置いてみた案」: food on the counter, after real Japanese stalls, plus two bare bulbs
    under the roof (lit at dusk and at night, no extra light source).
  v1 焼きそば・たこ焼きの屋台 (夏祭り): a griddle with yakisoba and spatulas, a takoyaki plate, white packs, boats, drinks
  v2 ホットドッグ・ポップコーンの売店 (球場・公園): a popcorn machine, hot dogs on a tray, ketchup and mustard, cups
  v3 かき氷・ラムネの屋台 (海辺・夏祭り): an ice shaver, shaved-ice cups with syrups, syrup bottles, bottles in an ice tub
  v4 v2 with a finer popcorn machine: glass case on red corner posts, popcorn heaped inside, a hanging steel kettle, red top and sign board
usage: fix_foodstall.py --variant 1|2|3|4 [--src IN] -o OUT  |  fix_foodstall.py --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
A = ("B(.36,.14,.24,'#fbf7ef',.66,0,.62);/* back wall and posts reach right up into the sloping roof (its underside is .343 over the wall, .32 over the posts): no gap under it */"
     "B(.36,.348,.025,'#fbf7ef',.66,0,.505);[-.165,.165].forEach(dx=>CY(.009,.009,.326,6,'#8a6a4a',.66+dx,0,.735));\n"
     "        const aw=add(new THREE.BoxGeometry(.4,.018,.3),'#ff5a3c',.66,.34,.62);aw.rotation.x=.1;")
COMMON = ("B(.36,.14,.24,'#fbf7ef',.66,0,.62);/* back wall and posts reach right up into the sloping roof (its underside is .343 over the wall, .32 over the posts): no gap under it */"
          "B(.36,.348,.025,'#fbf7ef',.66,0,.505);"
          "/* [foodstall] each front post is one square timber of one size from the ground into the roof, just outside the counter's front corner (not half inside the counter, which made it look thinner below the counter top) */"
          "[-.19,.19].forEach(dx=>B(.018,.326,.018,'#8a6a4a',.66+dx,0,.752));\n"
          "        const aw=add(new THREE.BoxGeometry(.42,.018,.3),'#ff5a3c',.66,.34,.62);aw.rotation.x=.1;\n"
          "        {/* [foodstall] food on the counter (top at .14), one mesh per colour; two bare bulbs hang from the roof on short cords and glow at dusk and at night */"
          "const FM=new Map(),F=(geo,c,x,y,z)=>{if(!FM.has(c))FM.set(c,[]);FM.get(c).push(geo.translate(x,y,z))},"
          "bx=(w,h,d,c,x,y,z)=>F(new THREE.BoxGeometry(w,h,d),c,x,y+h/2,z),"
          "cy=(rt,rb,h,c,x,y,z,n=8)=>F(new THREE.CylinderGeometry(rt,rb,h,n),c,x,y+h/2,z),"
          "dome=(r,sy,c,x,y,z,n=8)=>F(new THREE.SphereGeometry(r,n,4,0,Math.PI*2,0,Math.PI/2).scale(1,sy,1),c,x,y,z),"
          "ball=(r,c,x,y,z)=>F(new THREE.SphereGeometry(r,8,6),c,x,y,z);\n"
          "          [.56,.76].forEach(x=>{cy(.0015,.0015,.058,'#2b2e36',x,.27,.735,5);add(new THREE.SphereGeometry(.011,10,8),lit?winLit:'#eef1f5',x,.262,.735,lit?emis:{},false)});\n"
          "          ")
FOOD = {
 1: ("/* 焼きそば・たこ焼きの屋台: a griddle with a heap of yakisoba (cabbage and red ginger on it) and two spatulas, a takoyaki plate, white packs and boats, drinks */"
     "bx(.15,.012,.09,'#2b2e36',.585,.14,.625);dome(.032,.7,'#b97835',.57,.152,.625,12);bx(.006,.003,.035,'#c9ccd1',.622,.152,.62);bx(.006,.003,.035,'#c9ccd1',.634,.152,.63);"
     "[[-.016,-.006,'#7fb24a'],[.01,.01,'#7fb24a'],[.017,-.01,'#7fb24a'],[-.004,.014,'#e0475b'],[.006,-.008,'#e0475b']].forEach(([dx,dz,c])=>bx(.008,.006,.008,c,.57+dx,.152+.0224*Math.sqrt(1-(dx/.032)**2-(dz/.032)**2)-.004,.625+dz));"
     "bx(.07,.014,.05,'#2b2e36',.7,.14,.625);for(let i=0;i<3;i++)for(let j=0;j<2;j++)ball(.0085,'#a8642e',.68+i*.02,.158,.613+j*.024);"
     "bx(.05,.022,.036,'#ffffff',.79,.14,.7);bx(.04,.016,.03,'#e3c48f',.79,.14,.63);"
     "[['#ff8c2a',.54],['#7ac943',.565],['#f4f1ea',.59]].forEach(([c,x])=>cy(.01,.008,.024,c,x,.14,.715));\n"),
 2: ("/* ホットドッグ・ポップコーンの売店: a popcorn machine, hot dogs on a tray, ketchup and mustard, popcorn tubs and paper cups */"
     "bx(.07,.018,.055,'#d7263d',.77,.14,.58);bx(.064,.05,.05,'#ffe08a',.77,.158,.58);bx(.072,.012,.058,'#d7263d',.77,.208,.58);"
     "bx(.085,.006,.06,'#c9ccd1',.6,.14,.66);[.643,.66,.677].forEach(z=>{F(new THREE.CapsuleGeometry(.0075,.03,3,8).rotateZ(Math.PI/2),'#e0a458',.6,.1535,z);F(new THREE.CapsuleGeometry(.0045,.042,3,6).rotateZ(Math.PI/2),'#b5452b',.6,.1595,z)});"
     "cy(.0055,.0055,.03,'#d7263d',.52,.14,.6);cy(.0055,.0055,.03,'#ffd23f',.535,.14,.6);"
     "[.69,.72].forEach(x=>{cy(.011,.009,.026,'#d7263d',x,.14,.705);dome(.011,.8,'#fff0b8',x,.166,.705)});"
     "[.53,.555].forEach(x=>cy(.01,.008,.024,'#f4f1ea',x,.14,.715));\n"),
 3: ("/* かき氷・ラムネの屋台: an ice shaver over a cup, shaved-ice cups with strawberry, melon, blue Hawaii and lemon syrup, syrup bottles, bottles of ramune and juice in an ice tub */"
     "bx(.05,.01,.055,'#d7263d',.7,.14,.5725);bx(.012,.058,.012,'#d7263d',.7,.15,.552);bx(.05,.012,.055,'#d7263d',.7,.208,.5725);bx(.03,.03,.03,'#e6f6ff',.7,.178,.58);cy(.009,.007,.014,'#ffffff',.7,.15,.585);"
     "[['#ff4d6d',.55],['#6fd35a',.58],['#4aa8ff',.61],['#ffe14d',.64]].forEach(([c,x])=>{cy(.011,.008,.016,'#ffffff',x,.14,.71);dome(.013,1.1,c,x,.156,.71)});"
     "[['#ff4d6d',.53],['#6fd35a',.55],['#4aa8ff',.57]].forEach(([c,x])=>{cy(.0065,.0065,.03,c,x,.14,.54);cy(.003,.004,.01,c,x,.17,.54)});"
     "bx(.09,.022,.06,'#2b86c5',.765,.14,.665);bx(.084,.006,.054,'#e3f4ff',.765,.162,.665);"
     "[[-.028,-.014,'#8fd6e8'],[-.008,.012,'#8fd6e8'],[.012,-.012,'#ff8c2a'],[.03,.012,'#8fd6e8'],[-.03,.014,'#ff8c2a']].forEach(([dx,dz,c])=>cy(.0055,.0055,.04,c,.765+dx,.15,.665+dz));\n"),
}
# v4 = v2 with a finer popcorn machine (user 12/21: 「ポップコーンを作るマシンがもう少し細かくあってほしい」), after the countertop machines at
# ballparks and cinemas: a red cabinet with a little door, a glass case on four red corner posts with popcorn heaped on its steel floor and a scoop in it,
# a steel kettle hanging from the top on its shaft with popcorn over its rim, and a red top with a gold trim and a yellow sign board
POP = ("/* [popcorn] the popcorn machine (after the countertop machines at ballparks and cinemas): a red cabinet with a door and knob; a steel floor with popcorn "
       "(small kernels over a low bed of them) heaped higher at the back and a steel scoop in it; four red corner posts; a glass case; a steel kettle hanging on its shaft, full of popcorn showing just over its rim (inside it, never through it); "
       "a red top with a gold trim and a yellow sign board */"
       "{const X=.77,Z=.58,h=i=>{const s=Math.sin(i*12.9898+4.1)*43758.5453;return s-Math.floor(s)};"
       "bx(.074,.03,.058,'#d7263d',X,.14,Z);bx(.04,.018,.002,'#b81f33',X,.146,Z+.03);ball(.0022,'#e8c35a',X+.014,.155,Z+.0312);"
       "bx(.07,.004,.054,'#c9ccd1',X,.17,Z);"
       "bx(.06,.005,.046,'#fbeec0',X,.174,Z);for(let i=0;i<190;i++){const u=(h(i)-.5)*.06,w=(h(i+999)-.5)*.046,t=.004+.014*(.5-w/.046)*(1-Math.abs(u)/.045)*h(i+7);ball(.0023,h(i+31)<.3?'#ffe7a0':'#fff6d2',X+u,.174+t,Z+w)}"
       "bx(.004,.022,.012,'#c9ccd1',X-.018,.176,Z+.008);"
       "[-1,1].forEach(a=>[-1,1].forEach(b=>bx(.005,.0695,.005,'#d7263d',X+a*.0335,.1745,Z+b*.0255)));"
       "cy(.0013,.0013,.018,'#c9ccd1',X,.226,Z,5);cy(.015,.011,.014,'#c9ccd1',X,.212,Z,12);cy(.0155,.0155,.002,'#9aa0a8',X,.225,Z,12);"
       "cy(.0142,.0142,.001,'#fbeec0',X,.2262,Z,12);for(let k=0;k<12;k++){const a=k*2.39996,r=k<3?.003:.0065+.0025*h(k+60);ball(.0023,'#fff6d2',X+Math.cos(a)*r,.2275+.0012*h(k+50),Z+Math.sin(a)*r)}"
       "bx(.082,.003,.064,'#e8c35a',X,.244,Z);bx(.08,.01,.062,'#d7263d',X,.247,Z);bx(.058,.016,.003,'#ffd23f',X,.257,Z+.026);"
       "add(new THREE.BoxGeometry(.066,.0685,.05),'#e6f4ff',X,.209,Z,{transparent:true,opacity:.22,roughness:.08,depthWrite:false},false)}")
OLDPOP = "bx(.07,.018,.055,'#d7263d',.77,.14,.58);bx(.064,.05,.05,'#ffe08a',.77,.158,.58);bx(.072,.012,.058,'#d7263d',.77,.208,.58);"
assert FOOD[2].count(OLDPOP) == 1
FOOD[4] = FOOD[2].replace(OLDPOP, "")[:-1] + POP + "\n"

TAIL = "          FM.forEach((gs,c)=>add(BGU.mergeGeometries(gs.map(g=>g.index?g.toNonIndexed():g)),c,0,0,0))}\n        "


def apply(t, v):
    if t.count(A) != 1:
        sys.exit('anchor x%d' % t.count(A))
    return t.replace(A, COMMON + FOOD[v] + TAIL)


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=sorted(FOOD))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    [apply(t, v) for v in FOOD]
    print('check ok')
    sys.exit()
if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN) or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o, never the main app')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)

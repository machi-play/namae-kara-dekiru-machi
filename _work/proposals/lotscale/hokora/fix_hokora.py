#!/usr/bin/env python3
"""祠をていねいに (the wayside shrine on an open lot, drawn with care), on top of fix_lotscale.py --variant 1 output, or main itself since lotscale v1 was merged (its torii already walk-through size).
Sizes against the town's people (1 = 10 m; a person 1.6-1.8 m, the torii 2.3 m to its 島木):
  stone base : three dressed tiers (1.9-2.0 m, 1.6 m, 1.2 x 1.0 m; 22, 20, 28 cm high), each with a lighter cap band 2 mm proud of its face
  縁 (stand) : a 1.0 x 0.88 m plank floor on six square legs on the top tier, a little wooden step at its front
  body (v1, v3): 切妻 with its gable to the front (after the reference sheet ref_user486/487): 64 x 50 cm light-tan board walls
               between a 土台 and a 頭貫, corner posts proud of them, latticed double doors (格子戸) on a dark ground (faintly warm at
               dusk and night) with a white paper slip over them; a porch of two free posts at the floor's front with a beam and ties;
               a solid gable with a 束 at each end, beam ends under the eaves; the roof two 8 cm slopes (pitch .6) 30 cm past the walls
               at the sides, from 16 cm behind the back wall to 13 cm before the porch posts, and a ridge cap
  body (v2)  : 72 x 56 cm, 66 cm to the eaves, corner posts proud of the walls, a 長押 over the doors, latticed double doors (格子戸) on a dark ground;
               roof 流造: the ridge over the body's middle, the back slope ending 14 mm past the wall, the front slope going on past the doors as a
               shallower 向拝 over the 縁 on two posts with a beam between them; a ridge cap and three 鰹木 (and the old four-post 縁)
  賽銭箱     : 44 x 24 cm, 26 cm high, on the second tier's front ledge, slats on top
  path       : five dressed 敷石 from under the torii to the base (the outer stepping stones to the street stay)
  lanterns   : a pair of 石灯籠 (1.1 m) either side of the path; at dusk and night the 火袋's core glows warm orange through its openings
               (the town's lamp light, dimmer at dusk; a small bloom round it, a faint pool on the ground at its foot), the stone stays grey
  torii      : black 根巻 at the pillars' feet
v2 (稲荷ふう): the 流造 body, plus a pair of white stone foxes (red よだれかけ) on plinths before the base, turned a little toward the path,
               and a しめ縄 with 紙垂 under the torii's 貫 and across the 向拝
v3 (紙垂だけ): as v1, plus white 紙垂 only (no foxes, no しめ縄): three under the torii's 貫 and two under the porch beam,
               each row hung straight down from a thin straight rope whose ends go into the pillars / posts
Everything joins the town's colour batches (merged; snow settles on the roofs, tiers and lantern caps as on the rest of the town;
the lit 火袋 is emissive, so it stays clear). Exact-once anchors; refuses to write under /home/user/name-town.
usage: fix_hokora.py --variant 1|2|3 --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# the whole 祠 block as fix_lotscale.py --variant 1 (or 2) leaves it (its torii line is lotscale's T1)
OLD = ("  if(u.k==='hok'){/* 祠 (a wayside shrine: a little wooden shrine with a gable roof on a two-step stone base, a small red torii before it, a 石灯籠 at the side, in a square of gravel, stepping stones to the path) */\n"
"    Bx(.5,.008,.5,0,0,-.02,'#d2cdc2',false);Bx(.17,.025,.15,0,.008,-.15,'#a29c91');Bx(.13,.025,.11,0,.033,-.15,'#aaa498');Bx(.08,.075,.065,0,.058,-.155,'#a5764c');Bx(.05,.05,.004,0,.068,-.1205,'#6e4b30',false);\n"
"    put(at(prism(.13,.11,.045),0,.133,-.155),'#5a4636');Bx(.14,.008,.01,0,.176,-.155,'#4a3a2c');\n"
"    [-1,1].forEach(e=>Cy(.009,.222,8,e*.08,.008,.08,'#d9442f'));Bx(.23,.016,.026,0,.23,.08,'#d9442f');Bx(.25,.01,.03,0,.246,.08,'#2b2e36');Bx(.19,.01,.018,0,.19,.08,'#d9442f');\n"
"    Bx(.04,.015,.04,.17,.008,-.08,'#9d978c');Cy(.009,.05,8,.17,.023,-.08,'#a7a195');Bx(.035,.012,.035,.17,.073,-.08,'#9d978c');Bx(.026,.025,.026,.17,.085,-.08,'#b3ada1');\n"
"    put(at(new THREE.ConeGeometry(.03,.022,4).rotateY(Math.PI/4).translate(0,.011,0),.17,.11,-.08),'#9d978c');Sp(.006,.17,.134,-.08,'#9d978c');\n"
"    Bx(.06,.006,.05,0,.008,.17,'#b8b2a6',false);[.3,.4].forEach(t=>Bx(.06,.008,.05,0,0,t,'#b8b2a6',false));return true}\n")

HEAD = {1: "  if(u.k==='hok'){/* [hokora] 祠 (a wayside shrine, 町なかの小さな祠: a small 切妻 wooden shrine (its gable to the front, a porch on two posts) with latticed doors on a wooden stand, on three dressed stone tiers; a 賽銭箱 before it; a red torii a person walks under; a pair of 石灯籠 lit at night; dressed 敷石 from the torii to the base, in a square of gravel, stepping stones to the path) */\n",
        3: "  if(u.k==='hok'){/* [hokora] 祠 (a wayside shrine, 町なかの小さな祠: a small 切妻 wooden shrine (its gable to the front, a porch on two posts) with latticed doors on a wooden stand, on three dressed stone tiers; a 賽銭箱 before it; a red torii a person walks under; white 紙垂 on thin ropes under the torii's 貫 and the 向拝; a pair of 石灯籠 lit at night; dressed 敷石 from the torii to the base, in a square of gravel, stepping stones to the path) */\n",
        2: "  if(u.k==='hok'){/* [hokora] 祠 (a wayside 稲荷: a small 流造 wooden shrine with latticed doors on a wooden stand, on three dressed stone tiers; a 賽銭箱 before it; a red torii a person walks under, with a しめ縄 and 紙垂; a pair of white stone foxes and a pair of 石灯籠 lit at night; dressed 敷石 from the torii to the base, in a square of gravel, stepping stones to the path) */\n"}

BODY_PRE = (
"    /* ext(P,L): a convex outline P ([t,y] points, in order) in the lot's frame, made solid across s from -L/2 to L/2 (each face turned outward) */\n"
"    const ext=(P,L)=>{const v=[],n=P.length,ct=P.reduce((a,p)=>a+p[0],0)/n,cy=P.reduce((a,p)=>a+p[1],0)/n,Q=(p,x)=>[x,p[1],p[0]],tri=(a,b,c)=>{const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;\n"
"        v.push(...(nx*(a[0]+b[0]+c[0])/3+ny*((a[1]+b[1]+c[1])/3-cy)+nz*((a[2]+b[2]+c[2])/3-ct)<0?[a,c,b]:[a,b,c]).flat())};\n"
"      [-L/2,L/2].forEach(x=>{for(let k=1;k<n-1;k++)tri(Q(P[0],x),Q(P[k],x),Q(P[k+1],x))});for(let k=0;k<n;k++){const a=P[k],b=P[(k+1)%n];tri(Q(a,-L/2),Q(b,-L/2),Q(b,L/2));tri(Q(a,-L/2),Q(b,L/2),Q(a,L/2))}\n"
"      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.computeVertexNormals();return g};\n"
"    const g=.008,ST='#a29c90',SC='#bcb6aa',WD='#a5764c',WP='#7d5536',WF='#8a6240',RF='#4c4037',RD='#352b24';\n"
"    Bx(.5,g,.5,0,0,-.02,'#d2cdc2',false);\n"
"    /* the stone base: three dressed tiers, each a face and a lighter cap band 2 mm proud of it (the next tier stands on the cap) */\n"
"    [[.2,.2,-.14,g,.022],[.16,.16,-.15,.03,.02],[.12,.1,-.165,.05,.028]].forEach(([w,d,t,y,h])=>{Bx(w,h-.005,d,0,y,t,ST);Bx(w+.004,.005,d+.004,0,y+h-.005,t,SC)});\n")

# the shrine as v2 (fix_hokora.py --variant 2) has it: 流造, its 縁, the 向拝 (py: its posts' tops)
BODY_NAGARE = (
"    /* the 縁: a wooden floor on four short posts on the top tier (.078), a little step at its front */\n"
"    [-1,1].forEach(a=>[-1,1].forEach(b=>Cy(.004,.012,6,a*.044,.078,-.165+b*.038,WP,false)));Bx(.1,.006,.088,0,.09,-.165,WF);Bx(.036,.009,.01,0,.078,-.119,WF,false);\n"
"    /* the body (walls and the gable ends in one): 72 x 56 cm, the eaves line at .162, the ridge line under the roof at .1788 */\n"
"    const X=(P,L,col,cast=true)=>put(at(ext(P,L),0,0,0),col,{},cast),tb=-.208,tf=-.152,tr=-.18,ey=.162,k1=.6,k2=.32,th=.007,Ry=ey+th+k1*(tr-tb),te=-.112,yw=Ry-k1*(tr-tf),uy=t=>yw-k2*(t-tf)-th;\n"
"    X([[tb,.096],[tf,.096],[tf,ey],[tr,Ry-th],[tb,ey]],.072,WD);\n"
"    /* corner posts proud of the walls, a 長押 over the doors */[-1,1].forEach(a=>[tb,tf].forEach(t=>Bx(.009,.066,.009,a*.0365,.096,t,WP)));Bx(.09,.006,.01,0,.152,-.151,WP);\n"
"    /* the latticed double doors (格子戸): a dark ground, the frame and middle stile, then the lattice (its uprights and rails at two depths) */\n"
"    Bx(.054,.048,.003,0,.1,-.1515,'#2e2219',false);Bx(.058,.004,.004,0,.146,-.149,WP,false);Bx(.058,.004,.004,0,.1,-.149,WP,false);[-1,0,1].forEach(a=>Bx(a?.004:.0035,.048,.004,a*.0275,.1,-.149,WP,false));\n"
"    [-1,1].forEach(a=>[.0055,.011,.0165,.022].forEach(s=>Bx(.0018,.042,.003,a*s,.103,-.1495,'#c08f5c',false)));[.114,.124,.134].forEach(y=>Bx(.054,.0018,.0025,0,y,-.1497,'#c08f5c',false));\n"
"    /* the 流造 roof: the back slope, the front slope over the doors, then the shallower 向拝 out over the 縁; .11 across (the gables' overhang 19 mm) */\n"
"    const RL=.11;X([[tb-.014,Ry-k1*(tr-tb+.014)],[tr,Ry],[tr,Ry-th],[tb-.014,Ry-k1*(tr-tb+.014)-th]],RL,RF);X([[tr,Ry],[tf,yw],[tf,yw-th],[tr,Ry-th]],RL,RF);X([[tf,yw],[te,uy(te)+th],[te,uy(te)],[tf,yw-th]],RL,RF);\n"
"    /* the ridge cap and three 鰹木 lying across it */Bx(RL+.008,.008,.012,0,Ry-.003,tr,RD);[-.03,0,.03].forEach(s=>put(at(new THREE.CylinderGeometry(.0035,.0035,.018,6).rotateX(Math.PI/2),s,Ry+.0075,tr),RD));\n"
"    /* the 向拝's two posts on the 縁 and the beam between them (the posts' tops 3 mm into the roof) */const py=uy(-.1215)+.003;[-1,1].forEach(a=>Bx(.007,py-.096,.007,a*.034,.096,-.125,WP));Bx(.068,.005,.006,0,py-.012,-.125,WP);\n")

# the shrine of --variant 1 and 3: 切妻 with the gable to the front and a porch on two posts (yr: the height of a rope between the porch posts)
BODY_KIRI = (
"    /* the 縁: a plank floor on six square legs on the top tier (.078), a little step at its front */\n"
"    [-1,1].forEach(a=>[-.2,-.165,-.13].forEach(t=>Bx(.008,.012,.008,a*.044,.078,t,WP,false)));Bx(.1,.008,.088,0,.09,-.165,WF);Bx(.036,.009,.01,0,.078,-.119,WF,false);\n"
"    /* the body (切妻, the gable toward the torii): 64 x 50 cm plain board walls (light tan) from the floor (FT) into the 頭貫, a 土台 at their foot, corner posts proud of them;\n"
"       the roof: k its pitch, th its thickness, yU(s) its underside, RW its eaves' half width (30 cm past the walls), the ridge over the gables' tops (.158 at the walls' sides) */\n"
"    const FT=.098,TN='#ddb07a',tf=-.15,k=.6,th=.008,Ry=.158+th+k*.037,yU=s=>Ry-th-k*Math.abs(s),RW=.062,yr=.142,XS=(P,L,tc,col)=>put(at(ext(P,L).rotateY(Math.PI/2).translate(0,0,tc),0,0,0),col);\n"
"    Bx(.064,.054,.05,0,FT,-.175,TN);Bx(.074,.007,.06,0,FT,-.175,WD);Bx(.074,.008,.06,0,.15,-.175,WD);[-1,1].forEach(a=>[-.2,tf].forEach(t=>Bx(.009,.056,.009,a*.034,FT,t,WD)));\n"
"    /* the two gables (one solid through the body, its sloped faces 3 mm up inside the roof), a 束 on each, three beam ends under each eave */\n"
"    XS([[-.037,.154],[.037,.154],[.037,yU(.037)+.003],[0,yU(0)+.003],[-.037,yU(.037)+.003]],.05,-.175,WD);[tf+.001,-.201].forEach(t=>Bx(.006,.018,.004,0,.158,t,WP));\n"
"    [-1,1].forEach(a=>[-.2,-.175,tf].forEach(t=>Bx(.007,.006,.006,a*.0405,.15,t,WP)));\n"
"    /* the lattice doors (格子戸): a dark ground (a faint warm light behind them at dusk and night), the frame and middle stile, the lattice (uprights and rails at two depths), a white paper slip on the 頭貫 */\n"
"    put(at(new THREE.BoxGeometry(.052,.044,.002).translate(0,.022,0),0,.105,-.1495),lit?'#3a2414':'#2e2219',lit?Object.assign({},lampE,{emissiveIntensity:lampE.emissiveIntensity*.3}):{},false);\n"
"    [.105,.145].forEach(y=>Bx(.056,.004,.004,0,y,-.1478,WP,false));[-1,0,1].forEach(a=>Bx(.004,.044,.004,a*.026,.105,-.1478,WP,false));\n"
"    [-1,1].forEach(a=>[.0065,.013,.0195].forEach(s=>Bx(.0018,.036,.003,a*s,.109,-.1478,'#c08f5c',false)));[.118,.127,.136].forEach(y=>Bx(.05,.0018,.002,0,y,-.148,'#c08f5c',false));Bx(.006,.007,.001,-.013,.1505,-.1445,'#f7f5ef',false);\n"
"    /* the porch: two free posts at the 縁's front (their tops into the roof), a beam between them (its ends 3 mm past them), a tie from each back to the body */\n"
"    [-1,1].forEach(a=>{Bx(.007,.067,.007,a*.034,FT,-.125,WD);Bx(.006,.006,.022,a*.034,.146,-.137,WD)});Bx(.081,.006,.007,0,.146,-.125,WD);\n"
"    /* the roof: two slopes 8 cm thick, from 16 cm behind the back wall to 13 cm before the porch posts, 30 cm past the side walls, and the ridge cap */\n"
"    XS([[0,Ry],[RW,Ry-k*RW],[RW,Ry-k*RW-th],[0,Ry-th]],.104,-.164,RF);XS([[0,Ry],[0,Ry-th],[-RW,Ry-k*RW-th],[-RW,Ry-k*RW]],.104,-.164,RF);Bx(.012,.008,.108,0,Ry-.0045,-.164,RD);\n")

BODY_POST = (
"    /* the 賽銭箱 on the second tier's front ledge, slats on top */Bx(.044,.026,.024,0,.05,-.093,'#7a5232');[-.0985,-.093,-.0875].forEach(t=>Bx(.04,.003,.003,0,.076,t,'#4a3322',false));\n"
"    /* the torii (lotscale's walk-through size), black 根巻 at the pillars' feet */\n"
"    [-1,1].forEach(e=>{Cy(.009,.222,8,e*.08,g,.08,'#d9442f');Cy(.0115,.016,8,e*.08,g,.08,'#2b2e36')});Bx(.23,.016,.026,0,.23,.08,'#d9442f');Bx(.25,.01,.03,0,.246,.08,'#2b2e36');Bx(.19,.01,.018,0,.19,.08,'#d9442f');\n"
"    /* the 敷石: five dressed stones from the base to past the torii, then the stepping stones to the street */\n"
"    for(let k=0;k<5;k++)Bx(.06,.006,.04,0,g,-.016+k*.048,k%2?'#c4beb2':'#b8b2a6',false);[.3,.4].forEach(t=>Bx(.06,.008,.05,0,0,t,'#b8b2a6',false));\n"
"    /* a pair of 石灯籠 either side of the path: foot, shaft, 中台, the 火袋 (four stone corner posts and a lintel round the light), a four-sided cap and its 宝珠.\n"
"       At dusk and night the light is inside the 火袋: its core glows a warm orange through the four openings (the town's lamp light, dimmer at dusk), the stone round it stays grey,\n"
"       a small soft glow (the town's glow, 45 cm across) sits on the 火袋, moved each frame 20 cm toward the eye so that its own stone posts never cut it into a flat disc\n"
"       while anything really in front (the shrine, the torii) still hides it, and a faint warm pool lies on the ground round its foot.\n"
"       pool() lays its light .022 over the y it is given (a street's top): given ty-.008 it lies on the 敷石' tops */\n"
"    [-1,1].forEach(e=>{const s=e*.112,t=-.012;Bx(.034,.01,.034,s,g,t,'#a39d91');Cy(.0075,.046,8,s,g+.01,t,'#aaa498');Bx(.03,.008,.03,s,.064,t,'#a39d91');\n"
"      [-1,1].forEach(a=>[-1,1].forEach(b=>Bx(.006,.024,.006,s+a*.0095,.072,t+b*.0095,'#aaa498')));Bx(.025,.003,.025,s,.093,t,'#aaa498');\n"
"      put(at(new THREE.BoxGeometry(.016,.02,.016).translate(0,.01,0),s,.073,t),lit?'#ffb866':'#5b554c',lit?Object.assign({},lampE,{emissive:'#ff9a3c'}):{},false);\n"
"      put(at(new THREE.ConeGeometry(.03,.02,4).rotateY(Math.PI/4).translate(0,.01,0),s,.096,t),'#a39d91');Sp(.0055,s,.1185,t,'#a39d91');const [x,z]=W(s,t);pool(x,ty-.008,z,.13);\n"
"      const sp=glow(x,ty+.083,z,.045);if(sp){const G0=sp.position.clone(),E=new THREE.Vector3();sp.onBeforeRender=(r,sc,cam)=>{world.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(G0).normalize();sp.position.copy(G0).addScaledVector(E,.02);sp.updateMatrixWorld()}}});\n")
FOX = (
"    /* 稲荷: a pair of white stone foxes (red よだれかけ) on plinths before the base, turned a little toward the path, each made in its own frame (facing +t) */\n"
"    [-1,1].forEach(e=>{const s=e*.062,t=-.016,r=-e*.35;Bx(.03,.02,.034,s,g,t,ST);Bx(.034,.005,.038,s,g+.02,t,SC);const P=[],F=(geo,x,y,z,c)=>P.push([geo.translate(x,y,z),c]),y0=g+.025;\n"
"      F(new THREE.BoxGeometry(.016,.026,.02),0,y0+.013,-.004,'#ece8de');F(new THREE.BoxGeometry(.013,.012,.015),0,y0+.031,.001,'#ece8de');F(new THREE.BoxGeometry(.007,.006,.01),0,y0+.03,.012,'#ece8de');\n"
"      [-1,1].forEach(a=>F(new THREE.ConeGeometry(.0035,.009,4),a*.0042,y0+.041,0,'#ece8de'));F(new THREE.BoxGeometry(.006,.028,.006).rotateX(-.35),0,y0+.019,-.016,'#ece8de');F(new THREE.BoxGeometry(.015,.008,.003),0,y0+.018,.0067,'#d9442f');\n"
"      P.forEach(([geo,c])=>put(at(geo,s,0,t,r),c,{},false))});\n")

# the しめ縄 of v2: its comment, the papers (shared with v3), then the thick sagging rope
SHIME_C = "    /* the しめ縄 under the torii's 貫 (its ends tied into the pillars) and across the 向拝, with 紙垂 (white zigzag papers) */\n"
SHIDE = "    const SH='#d9c58c',KS='#f7f5ef',shide=(s,y,t)=>[[0,0,.0012],[.002,-.008,.0015],[-.001,-.016,.0018]].forEach(([d,h,w])=>Bx(.006,.0095,w,s+d,y+h-.0095,t,KS,false));\n"
SHIME = (
"    rod([-.0745,.182,.08],[0,.174,.08],.0045,SH,6);rod([0,.174,.08],[.0745,.182,.08],.0045,SH,6,.3);[-.04,0,.04].forEach(s=>shide(s,.174+.008*Math.abs(s)/.0745,.08));\n"
"    {const y=py-.017;rod([-.033,y,-.125],[0,y-.004,-.125],.003,SH,6);rod([0,y-.004,-.125],[.033,y,-.125],.003,SH,6,.3);[-.017,.017].forEach(s=>shide(s,y-.002,-.125))}\n")

# v3: 紙垂 only, each row on a thin straight rope (its ends 3.5 mm into the torii pillars and 2.5 mm into the 向拝 posts)
THIN_C = "    /* 紙垂 under the torii's 貫 and under the porch beam, each row hung on a thin straight rope (no しめ縄): three under the torii, two at the shrine */\n"
THIN = ("    rod([-.0745,.184,.08],[.0745,.184,.08],.0015,SH,6);[-.04,0,.04].forEach(s=>shide(s,.184,.08));\n"
"    rod([-.033,yr,-.125],[.033,yr,-.125],.0012,SH,6);[-.017,.017].forEach(s=>shide(s,yr,-.125));\n")

TAIL = "    return true}\n"

def new(v):
    return HEAD[v] + BODY_PRE + (BODY_NAGARE if v == 2 else BODY_KIRI) + BODY_POST + {1: '', 2: FOX + SHIME_C + SHIDE + SHIME, 3: THIN_C + SHIDE + THIN}[v] + TAIL

def apply(t, v):
    n = t.count(OLD)
    if n != 1:
        sys.exit('anchor x%d: the 祠 block as fix_lotscale.py --variant 1 leaves it' % n)
    return t.replace(OLD, new(v))

p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=[1, 2, 3])
p.add_argument('--src', required=True)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    [apply(t, v) for v in (1, 2, 3)]
    print('check ok')
    sys.exit()
if not a.o:
    sys.exit('give -o OUT')
if os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing to write under /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)

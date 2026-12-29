#!/usr/bin/env python3
"""A shop's ground floor is the shop on every side (the user's 「店の中が付いているのに電気がついていない」: a corner bakery at dusk, its room lit behind the glass,
the window on the side wall of the same ground floor dark). Needs main with fix_shop3d.py (案L いろいろ) in it (main from merge48 on).

Cause: building() draws every window of every storey with its own random light (45 % at dusk, 20 % at night), the shop's ground floor included;
only the shop front itself follows the shop (open and lit by day and at dusk, shutter down and dark at night).

  1  横の窓      the ground-floor windows of a shop building (side and back walls) follow the shop: lit at dusk while the shop is open, dark at night when its shutter is down,
                 day glass by day. The floors above keep their own random lights. The random stream is drawn as before, so nothing else in the town changes.
                 The 商店街's shops (open and lit at dusk and at night) keep their ground-floor windows on the outer side and at the back end lit: the landmarks'
                 night pass, which darkens about half of their lit panes, leaves those alone.
  2  店ごとの明かり  1, and each kind of shop has its own light, in its room, on its side windows and in its fixtures (after the lights of real shops at dusk):
                 パン屋 warm golden bulbs (電球色) under rattan pendant shades; 花屋 a clean, slightly cool white from slim white linear pendants, its flower cooler brighter;
                 本屋 calm neutral white (昼白色) from long suspended tube lights over the shelves; 雑貨屋 warm Edison bare bulbs at different heights with pools of light.
                 Each shop is a little brighter or dimmer than the next (three steps). The 商店街's shops get the same kind of light colours on their lit back walls
                 (bread and café warm, wagashi and tea soft warm, book neutral, flower / veg / fish / drug / electric a clean white).
usage: fix_shopside.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'

# --- 1: the shop's ground-floor windows follow the shop ---
W0="          WS.win(at,n,u,y0+f*fh+fh*.3,r()<(o.lv?.5:night?.2:.45));\n"
W1=("          {const on=r()<(o.lv?.5:night?.2:.45);/* [shopside] a shop's ground floor is the shop on every side: its windows are lit while the shop is open and lit (dusk) and dark when its shutter is down (night),"
    " whatever the floors above do (they keep their own random light; the draw is made as before, so nothing else moves) */\n"
    "            WS.win(at,n,u,y0+f*fh+fh*.3,o.shop&&f===0?!night:onLC)}\n")

# --- 1 also: the 商店街's shops are open and lit at dusk and at night, but the night pass on landmarks darkens about half the lit panes, their ground-floor windows
#     (the outer side of each shop and the back end) included; those belong to the shops and stay lit with them
X0="add(new THREE.BoxGeometry(.012,.08,.1),glass,x1+e*.008,.15,pz+s*.12,gO,false)})"
X1="add(new THREE.BoxGeometry(.012,.08,.1),glass,x1+e*.008,.15,pz+s*.12,gO,false).userData.allLit=1/* [shopside] a shop's ground-floor window: lit with the shop */})"
X2="add(new THREE.BoxGeometry(.1,.08,.012),glass,cx+s*.15,wy+.04,bz-.008,gO,false)})}"
X3="add(new THREE.BoxGeometry(.1,.08,.012),glass,cx+s*.15,wy+.04,bz-.008,gO,false).userData.allLit=1/* [shopside] the end shop's ground floor at the back */})}"

# --- 2: each kind of shop has its own light ---
P0="const pane=(on,W,H,at,n,u,y,cx,cy)=>{"
P1="const pane=(on,W,H,at,n,u,y,cx,cy,LC)=>{"
P2="wput(P,on&&lit?winLit:glass,on&&lit?emis:{roughness:.25},at,n,u,y)};"
P3="wput(P,on&&lit?(LC?LC[0]:winLit):glass,on&&lit?(LC?LC[1]:emis):{roughness:.25},at,n,u,y)};"
P4="win:(at,n,u,zz,on)=>{"
P5="win:(at,n,u,zz,on,LC)=>{"
P6="pane(on,W,H,at,n,u,zz,al&&.0035,!al&&[H*.5-.005,H*.5+.005])},"
P7="pane(on,W,H,at,n,u,zz,al&&.0035,!al&&[H*.5-.005,H*.5+.005],LC)},"
S0="const door=doorOf(c),WS=wnHouse(o);"
S1=("const door=doorOf(c),WS=wnHouse(o),/* [shoplight] the shop's kind (the same draw as its room's) and how bright it is against its neighbours (three steps);"
    " its side windows glow in the kind's light: [pane, emissive] */SK=o.shop?{k:['zakka','pan','hana','hon'][Math.floor(rng(o.ws^0x5a3e)()*4)],e:[.9,1,1.1][Math.floor(rng(o.ws^0x51de)()*3)]}:null,"
    "SKW=SK&&{zakka:['#ffe0b0','#ffb870'],pan:['#ffd394','#ffa548'],hana:['#e8eff6','#cbd8e6'],hon:['#fff6e8','#efe2c8']}[SK.k],"
    "SLC=SK&&[SKW[0],{emissive:SKW[1],emissiveIntensity:+((night?1.2:.85)*SK.e).toFixed(2),flatShading:true}];")
R0="function shopRoom(kind,q,fx,fz,th,y0,hx,D,H,E){"
R1="function shopRoom(kind,q,fx,fz,th,y0,hx,D,H,E,SE=1){"
K0="zakka:['#a77c55','#efe4d2','#ffe9c8','#7a5434'],pan:['#b98a5e','#f3e3c6','#ffdcae','#7a5434'],hana:['#9a9f9c','#e4ece6','#f4f7ff','#cfc3ae'],hon:['#7e5f42','#eadcc0','#ffe2bc','#5a3a26']"
K1="zakka:['#a77c55','#efe4d2','#ffdcaa','#7a5434'],pan:['#b98a5e','#f3e3c6','#ffcf8c','#7a5434'],hana:['#9a9f9c','#e4ece6','#f1f6ff','#cfc3ae'],hon:['#7e5f42','#eadcc0','#fff5e6','#5a3a26']"
L0="LS=[[-(hx+.09)/2,H-.075,-D*.5],[(hx+.09)/2,H-.075,-D*.5]].concat(kind==='hana'?[]:[[0,H-.075,zb+.075]]),"
L1=("/* [shoplight] where each kind's lights hang (they also make the pools of light): 本屋 long tubes on two rows over the shelves, 花屋 slim white linear pendants,"
    " 雑貨屋 bare bulbs at different heights, パン屋 shaded pendants over the tables and the counter; LA the room's even light, LP how strong the pools are */"
    "LS=kind==='hon'?[.3,.7].map(f=>[0,H-.045,-D*f]):kind==='hana'?[.28,.66].map(f=>[0,H-.05,-D*f]):"
    "kind==='zakka'?[[-hx*.62,H-.06,-D*.42],[-hx*.22,H-.09,-D*.62],[hx*.2,H-.068,-D*.36],[hx*.6,H-.095,-D*.6],[0,H-.075,zb+.075]]:[[-(hx+.09)/2,H-.07,-D*.45],[(hx+.09)/2,H-.07,-D*.45],[0,H-.075,zb+.075]],"
    "LA={hon:.3,hana:.32,zakka:.1,pan:.16}[kind],LP={hon:.4,hana:.35,zakka:1,pan:.85}[kind],")
V0="let v=.16+.18*(1+z/D);LS.forEach(([a,b,c])=>{v+=.8*Math.exp(-((x-a)**2+(y-b)**2+(z-c)**2)/.02)});"
V1="let v=LA+.18*(1+z/D);LS.forEach(([a,b,c])=>{v+=LP*Math.exp(-((kind==='hon'||kind==='hana'?0:(x-a)**2)+(y-b)**2+(z-c)**2)/.02)});/* a linear light's pool runs across the room */"
F0="LS.forEach(([a,b,c])=>{bx(a-.0012,a+.0012,b+.01,H,c-.0012,c+.0012,'#2b2b2b','flrk');gm(new THREE.CylinderGeometry(.008,.02,.018,8),kind==='hana'?'#e9edf0':'#c99a4e',a,b+.009,c);gm(new THREE.SphereGeometry(.008,6,4),'#fff6e0',a,b-.002,c,1.7)});"
F1=("/* [shoplight] each kind's own fixtures (one batch with the room; the bright parts carry their own light) */"
    "if(kind==='hon')LS.forEach(([a,b,c])=>{[-1,1].forEach(e=>bx(e*hx*.6-.0008,e*hx*.6+.0008,b+.006,H,c-.0008,c+.0008,'#2b2b2b','flrk'));"
    "bx(-hx*.78,hx*.78,b,b+.008,c-.009,c+.009,'#e3e5e7','tflrk');bx(-hx*.76,hx*.76,b-.003,b,c-.006,c+.006,'#fffaf0','bflr',1.5)});"
    "else if(kind==='hana')LS.forEach(([a,b,c])=>{[-1,1].forEach(e=>bx(e*hx*.55-.0008,e*hx*.55+.0008,b+.004,H,c-.0008,c+.0008,'#c9ccd0','flrk'));"
    "bx(-hx*.7,hx*.7,b,b+.005,c-.005,c+.005,'#f7f8fa','tflrk');bx(-hx*.69,hx*.69,b-.002,b,c-.004,c+.004,'#f2f7ff','bflr',1.6)});"
    "else if(kind==='zakka')LS.forEach(([a,b,c])=>{bx(a-.0009,a+.0009,b+.012,H,c-.0009,c+.0009,'#2b2b2b','flrk');gm(new THREE.CylinderGeometry(.0045,.0045,.008,8),'#9a7a3a',a,b+.008,c);"
    "gm(new THREE.SphereGeometry(.0075,8,6).scale(1,1.35,1),'#ffd28a',a,b,c,1.9)});"
    "else LS.forEach(([a,b,c])=>{bx(a-.0012,a+.0012,b+.016,H,c-.0012,c+.0012,'#2b2b2b','flrk');gm(new THREE.CylinderGeometry(.009,.026,.022,10,1,true),'#b5823f',a,b+.005,c);"
    "gm(new THREE.CylinderGeometry(.004,.009,.006,10),'#7a5434',a,b+.019,c);gm(new THREE.TorusGeometry(.026,.0018,4,12).rotateX(Math.PI/2),'#8a5d2a',a,b-.006,c);"
    "gm(new THREE.SphereGeometry(.009,8,6),'#ffe2a8',a,b-.003,c,1.8)});")
C0="'#eaf6ff','f',1.05)"
C1="'#eaf6ff','f',1.3)"
G0="      put(g.rotateY(th).translate(fx,y0,fz),'#000000',{vertexColors:true"
G1="      if(SE!==1){const a=g.attributes.color.array;for(let i=0;i<a.length;i++)a[i]*=SE}/* [shoplight] this shop a step brighter or dimmer */\n"+G0
Q0="shopRoom(['zakka','pan','hana','hon'][Math.floor(q()*4)],q,fx,fz,Math.atan2(n[0],n[1]),y0,SR.RW-.004,SR.RD-.004,SR.RH-.004,lit?1.15:.55)"
Q1="shopRoom((q(),SK.k),q,fx,fz,Math.atan2(n[0],n[1]),y0,SR.RW-.004,SR.RD-.004,SR.RH-.004,lit?1.15:.55,SK.e)"
A0="PX(p,-OW,OW,.03,.23,-R,zb,'#f3ebdc',lit?{emissive:'#ffd39a',emissiveIntensity:.95}:{});PX(p,-OW+.0003,OW-.0003,.03,.033,zb,-.021,'#d6cfc2',lit?{emissive:'#ffd39a',emissiveIntensity:.35}:null,false);"
A1=("/* [shoplight] each shop's own light on its lit back wall: bread and café warm, wagashi and tea soft warm, book neutral, flower, veg, fish, drug and electric a clean white */"
    "const AL={bread:'#ffc47e',cafe:'#ffbf78',wagashi:'#ffd9a4',tea:'#ffd39a',zakka:'#ffcf94',book:'#fff0d8',flower:'#eef4ff',veg:'#fff6e6',fish:'#f2f6fb',drug:'#f4f8ff',denki:'#f0f5ff'}[type]||'#ffd39a',"
    "AE={cafe:.85,wagashi:.9,veg:1.05,fish:1.05,denki:1.1,drug:1.1}[type]||.95;"
    "PX(p,-OW,OW,.03,.23,-R,zb,'#f3ebdc',lit?{emissive:AL,emissiveIntensity:AE}:{});PX(p,-OW+.0003,OW-.0003,.03,.033,zb,-.021,'#d6cfc2',lit?{emissive:AL,emissiveIntensity:.35}:null,false);")

def rep(t,a,b):
    if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a[:70]))
    return t.replace(a,b)
def apply(t,v):
    if '[shop3d]' not in t: sys.exit('needs main + fix_shop3d.py first')
    t=rep(t,W0,W1.replace('onLC','on,SLC' if v=='2' else 'on'))
    t=rep(rep(t,X0,X1),X2,X3)
    if v=='1': return t
    for a,b in ((P0,P1),(P2,P3),(P4,P5),(P6,P7),(S0,S1),(R0,R1),(K0,K1),(L0,L1),(V0,V1),(F0,F1),(C0,C1),(G0,G1),(Q0,Q1),(A0,A1)): t=rep(t,a,b)
    # the window line passes the shop's light only on its ground floor
    return t.replace("o.shop&&f===0?!night:on,SLC)}","o.shop&&f===0?!night:on,o.shop&&f===0?SLC:null)}")
p=argparse.ArgumentParser();p.add_argument('--variant',default='1',choices=['1','2']);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in '12'];print('check ok');sys.exit()
if not a.o: sys.exit('refusing: give -o')
if os.path.realpath(a.o).startswith('/home/user/name-town'): sys.exit('refusing to write under /home/user/name-town')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

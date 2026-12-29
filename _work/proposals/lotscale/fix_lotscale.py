#!/usr/bin/env python3
"""空き地の使い道: bring the too-small pieces up to real size against the town's own people and cars (later_list 295).
The town is drawn at 1 = 10 m (people 1.6-2.0 m, cars 3.6 m long, a road cell 10 m). Measured at that scale, the parking stalls,
bicycles, bus stop and clothes-drying poles are already real size; four things are not:
  祠: the torii is 1.6 m high and 1.1 m between its pillars, lower than a person (a small torii before a 祠 is about 2.5 m)
  児童公園: the slide's platform is 1.3 m (real 1.5-2 m), the sandbox 2.4 m (real 3-4 m), the swing frame 2.1 m with seats at 55 cm (real 2.3-2.5 m, seats 35-45 cm)
  運動場: the backstop is 4.7 m high with 3.2 m wings (a neighbourhood ground's backstop is 6 m or more)
  自転車置き場: the bicycles are real size (1.75 m, 64 cm wheels) but five stand in an 8 m cycle port (a rack puts one every 60-75 cm)
v1: those four at real size, the park's three pieces rearranged inside its own fence
v2: as v1, but the park keeps fewer pieces at full size: a 1.9 m slide and a 2.5 m swing with the bench, no sandbox
usage: fix_lotscale.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'

# 祠: the torii (a person passes under its 貫 at 1.9 m; 1.4 m between the pillars)
T0="[-1,1].forEach(e=>Cy(.006,.13,8,e*.055,.008,.08,'#d9442f'));Bx(.16,.012,.02,0,.138,.08,'#d9442f');Bx(.17,.006,.022,0,.15,.08,'#2b2e36');Bx(.12,.008,.016,0,.105,.08,'#d9442f');"
T1="[-1,1].forEach(e=>Cy(.009,.222,8,e*.08,.008,.08,'#d9442f'));Bx(.23,.016,.026,0,.23,.08,'#d9442f');Bx(.25,.01,.03,0,.246,.08,'#2b2e36');Bx(.19,.01,.018,0,.19,.08,'#d9442f');"

# 児童公園: comment, swings, slide and sandbox
PC0="swings, a slide, a sandbox and a bench on a little paving) */"
PC={1:"swings, a slide, a sandbox and a bench on a little paving; each piece at the size of the real thing beside the town's people) */",
    2:"a full-size slide and swings and a bench on a little paving: fewer pieces, each at the size of the real thing beside the town's people) */"}
P0="/* swings (ブランコ): an A-frame, two seats on chains */\n    {const S=-.2,T=-.25;[-1,1].forEach(e=>[-1,1].forEach(b=>rod([S+e*.13,.21,T],[S+e*.13,g,T+b*.08],.006,'#d9442f',6,b>0?Math.PI/6:0)));rod([S-.145,.21,T],[S+.145,.21,T],.007,'#d9442f',6);\n      [-1,1].forEach(e=>{const s=S+e*.055,[x,z]=W(s,T),o=new THREE.Group(),sw=new THREE.Group();o.position.set(x,ty+.206,z);o.rotation.y=ry;o.add(sw);sw.userData.swing=2;world.add(o);\n        [-1,1].forEach(b=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0015,.0015,.146,4),mat('#8a8f96'));m.position.set(b*.018,-.073,0);m.receiveShadow=true;sw.add(m)});\n        const st=new THREE.Mesh(new THREE.BoxGeometry(.05,.006,.026),mat('#f2c230'));st.position.y=-.148;st.receiveShadow=true;sw.add(st)})}\n    /* the slide (すべり台): a platform on four legs with a rail, a ladder at the back, the chute down toward the front */\n    {const S=.2,T=-.22;Bx(.07,.01,.07,S,.13,T,'#3f86c9');[-1,1].forEach(a=>[-1,1].forEach(b=>Cy(.005,.125,6,S+a*.026,g,T+b*.026,'#3f86c9',false)));\n      [-1,1].forEach(e=>rod([S+e*.032,.14,T-.032],[S+e*.032,.176,T-.032],.004,'#3f86c9',6));rod([S-.036,.18,T-.032],[S+.036,.18,T-.032],.004,'#3f86c9',6);\n      [-1,1].forEach(e=>rod([S+e*.025,g,T-.11],[S+e*.025,.14,T-.035],.004,'#3f86c9',6));for(let k=1;k<5;k++){const f=k/5;rod([S-.025,g+(.14-g)*f,T-.11+.075*f],[S+.025,g+(.14-g)*f,T-.11+.075*f],.003,'#f2c230',5)}\n      const L=Math.hypot(.125,.22),a=Math.atan2(.125,.22),ch=(w,h,s,y,col)=>put(at(new THREE.BoxGeometry(w,h,L).rotateX(a).translate(0,y,0),S+s,(.13+g)/2,T+.035+.11),col,{},false);\n      {/* [parktrunk] the bed keeps no snow: a mesh of its own */const m=new THREE.Mesh(at(new THREE.BoxGeometry(.06,.008,L).rotateX(a).translate(0,.004,0),S,(.13+g)/2,T+.035+.11),mat('#f2c230'));m.receiveShadow=true;m.userData.nosnow=1;world.add(m)}[-1,1].forEach(e=>ch(.008,.024,e*.034,.014,'#e0402f'))}\n    /* the sandbox (砂場): a timber frame round the sand */\n    {const S=-.2,T=.17;[-1,1].forEach(e=>{Bx(.24,.03,.02,S,g,T+e*.11,'#b5824e',false);Bx(.02,.028,.2,S+e*.11,g,T,'#a8774a',false)});Bx(.2,.02,.2,S,g,T,'#ecdcb0',false)}\n"
# each variant: the swing's top bar H, half-span w and leg spread b; the slide's size K (against the old 1.3 m one) and place T
SW={1:('2.4',".24",".15",".09"),2:('2.5',".25",".165",".1")}
SL={1:('1.7',"1.3"),2:('1.9',"1.45")}
def park(v):
    m,H,w,b=SW[v];ms,K=SL[v]
    s=("/* swings (ブランコ): an A-frame (top bar %s m), two seats on chains at 40 cm */\n"%m+
    "    {const S=-.2,T=-.27,H=%s,w=%s;[-1,1].forEach(e=>[-1,1].forEach(b=>rod([S+e*w,H,T],[S+e*w,g,T+b*%s],.007,'#d9442f',6,b>0?Math.PI/6:0)));rod([S-w-.015,H,T],[S+w+.015,H,T],.008,'#d9442f',6);\n"%(H,w,b)+
    "      [-1,1].forEach(e=>{const s=S+e*.06,[x,z]=W(s,T),o=new THREE.Group(),sw=new THREE.Group(),cl=H-.046;o.position.set(x,ty+H-.005,z);o.rotation.y=ry;o.add(sw);sw.userData.swing=2;world.add(o);\n"
    "        [-1,1].forEach(b=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0015,.0015,cl,4),mat('#8a8f96'));m.position.set(b*.02,-cl/2,0);m.receiveShadow=true;sw.add(m)});\n"
    "        const st=new THREE.Mesh(new THREE.BoxGeometry(.05,.006,.026),mat('#f2c230'));st.position.y=.043-H;st.receiveShadow=true;sw.add(st)})}\n"
    "    /* the slide (すべり台): a platform (%s m up) on four legs with a rail, a ladder at the back, the chute down toward the front */\n"%ms+
    "    {const S=.2,T=-.24,K=%s,P=g+.122*K;Bx(.07*K,.01*K,.07*K,S,P,T,'#3f86c9');[-1,1].forEach(a=>[-1,1].forEach(b=>Cy(.005*K,.125*K,6,S+a*.026*K,g,T+b*.026*K,'#3f86c9',false)));\n"%K+
    "      [-1,1].forEach(e=>rod([S+e*.032*K,P+.01*K,T-.032*K],[S+e*.032*K,P+.046*K,T-.032*K],.004*K,'#3f86c9',6));rod([S-.036*K,P+.05*K,T-.032*K],[S+.036*K,P+.05*K,T-.032*K],.004*K,'#3f86c9',6);\n"
    "      [-1,1].forEach(e=>rod([S+e*.025*K,g,T-.11*K],[S+e*.025*K,P+.01*K,T-.035*K],.004*K,'#3f86c9',6));for(let k=1;k<6;k++){const f=k/6;rod([S-.025*K,g+(P+.01*K-g)*f,T-.11*K+.075*K*f],[S+.025*K,g+(P+.01*K-g)*f,T-.11*K+.075*K*f],.003*K,'#f2c230',5)}\n"
    "      const L=Math.hypot(.125,.22)*K,a=Math.atan2(.125,.22),ch=(w,h,s,y,col)=>put(at(new THREE.BoxGeometry(w,h,L).rotateX(a).translate(0,y,0),S+s,(P+g)/2,T+.145*K),col,{},false);\n"
    "      {/* [parktrunk] the bed keeps no snow: a mesh of its own */const m=new THREE.Mesh(at(new THREE.BoxGeometry(.06*K,.008,L).rotateX(a).translate(0,.004,0),S,(P+g)/2,T+.145*K),mat('#f2c230'));m.receiveShadow=true;m.userData.nosnow=1;world.add(m)}[-1,1].forEach(e=>ch(.008,.024,e*.034*K,.014,'#e0402f'))}\n")
    if v==1:s+=("    /* the sandbox (砂場, 3 m square): a timber frame round the sand */\n"
    "    {const S=-.2,T=.1;[-1,1].forEach(e=>{Bx(.34,.03,.02,S,g,T+e*.16,'#b5824e',false);Bx(.02,.028,.3,S+e*.16,g,T,'#a8774a',false)});Bx(.3,.02,.3,S,g,T,'#ecdcb0',false)}\n")
    return s

# 運動場: the backstop 6 m high, wings 4 m
G0=("const P3=[[-.88,-.56],[-.88,-.88],[-.56,-.88]];P3.forEach(([s,t])=>GC(.009,.47,s,y1,t,'#7d858d'));\n"
"    [[[-.88,-.88],[-.88,-.56]],[[-.88,-.88],[-.56,-.88]]].forEach(([a,b],i)=>{const along=a[0]===b[0],L=.32,m=[(a[0]+b[0])/2,(a[1]+b[1])/2];/* the two sides' rails and top bars at different heights, so they never meet in the corner */\n"
"      for(let k=0;k<7;k++)GB(along?.003:L,.003,along?L:.003,m[0],y1+.06+k*.06-i*.03,m[1],'#9aa1a8');for(let k=1;k<8;k++){const v=-.16+k*.04;GB(.003,.42,.003,along?m[0]+.0085:m[0]+v,y1+.03,along?m[1]+v:m[1]+.0085,'#9aa1a8')}\n"
"      GB(along?.008:L,.008,along?L:.008,m[0],y1+.45-i*.01,m[1],'#7d858d')});")
G1=("const P3=[[-.88,-.48],[-.88,-.88],[-.48,-.88]];P3.forEach(([s,t])=>GC(.011,.6,s,y1,t,'#7d858d'));\n"
"    [[[-.88,-.88],[-.88,-.48]],[[-.88,-.88],[-.48,-.88]]].forEach(([a,b],i)=>{const along=a[0]===b[0],L=.4,m=[(a[0]+b[0])/2,(a[1]+b[1])/2];/* the two sides' rails and top bars at different heights, so they never meet in the corner */\n"
"      for(let k=0;k<9;k++)GB(along?.003:L,.003,along?L:.003,m[0],y1+.06+k*.06-i*.03,m[1],'#9aa1a8');for(let k=1;k<10;k++){const v=-.2+k*.04;GB(.003,.55,.003,along?m[0]+.0085:m[0]+v,y1+.03,along?m[1]+v:m[1]+.0085,'#9aa1a8')}\n"
"      GB(along?.008:L,.008,along?L:.008,m[0],y1+.58-i*.01,m[1],'#7d858d')});")
GC0="a backstop net in the far corner, a low fence open toward the street); drawn from its first lot */"
GC1="a backstop net 6 m high in the far corner, a low fence open toward the street); drawn from its first lot */"

# 自転車置き場: a bicycle every 75 cm along the rack, every other one set 20 cm forward so the handlebars pass
B0="four or five bicycles (two wheels with hubs, a diamond frame, fork, handlebar, saddle; a basket on some) nosed into it */"
B1="a bicycle every 75 cm along it, every other one 20 cm forward so the handlebars pass, some places free (two wheels with hubs, a diamond frame, fork, handlebar, saddle; a basket on some), nosed into it */"
BB0="[-.28,-.14,0,.14,.28].forEach(S=>{if(q()<.25)return;const col=['#e0402f','#3f86c9','#2b8a6e','#e8e8e8','#f2c230'][Math.floor(q()*5)],c=-.225,y=.01+.0355,"
BB1="[-.3,-.225,-.15,-.075,0,.075,.15,.225,.3].forEach((S,k)=>{if(q()<.25)return;const col=['#e0402f','#3f86c9','#2b8a6e','#e8e8e8','#f2c230'][Math.floor(q()*5)],c=-.225+k%2*.02,y=.01+.0355,"

def pairs(v):return [(T0,T1),(PC0,PC[v]),(P0,park(v)),(G0,G1),(GC0,GC1),(B0,B1),(BB0,BB1)]
def apply(t,v):
    for a,b in pairs(v):
        n=t.count(a)
        if n!=1:sys.exit('anchor x%d: %s'%(n,a[:70]))
        t=t.replace(a,b)
    return t
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check:[apply(t,v) for v in (1,2)];print('check ok');sys.exit()
if not a.o or os.path.realpath(a.o)==os.path.realpath(MAIN):sys.exit('refusing: give -o OUT, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

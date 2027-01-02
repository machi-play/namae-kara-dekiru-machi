#!/usr/bin/env python3
"""温泉街の窓 (later_list 281): new windows for the hot-spring inn, after real onsen ryokan fronts.
The inn's windows were plain brown picture frames round a flat cream pane. Each variant rebuilds every window
(front, back and ends, both floors) as a timber frame round a paper pane; the frames and lattices are merged
into one mesh per colour, and every pane stays its own box so the app's night pass still leaves about half dark.
v1 出格子と障子 : a projecting dark lattice bay (出格子) over each ground-floor shoji, wide shoji upstairs (Kyoto-style inns of Arima / Kinosaki)
v2 欄干とガラス戸: a wooden railing (欄干) on the lower roof's ledge, glazed sliding doors upstairs, shoji with kickboards below (Ginzan Onsen)
v3 虫籠窓と連子格子: low plastered slotted windows (虫籠窓) upstairs, dark vertical slats (連子) over the ground-floor shoji (Shibu Onsen, Narai-juku)
usage: fix_onsenwin.py --variant 1|2|3 --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
A = ("for(let f=0;f<2;f++)for(let q=-2;q<=2;q++)if(q||f){/* on the upper floor's own front (it stands .03 back): no frame floats off its wall; each pane is deeper than its frame, 4 mm proud of it and its back 2 mm into the wall, so no face of the two shares a plane */\n"
     "          const zf=f?-.227:-.197;add(new THREE.BoxGeometry(.16,.12,.006),wd,q*.24,.12+f*.33,zf,{},false);add(new THREE.BoxGeometry(.14,.1,.012),lit?winLit:'#e8dcc4',q*.24,.12+f*.33,zf+.001,lit?emis:{},false)}\n"
     "        /* windows at the back and the ends too, on both floors */for(let f=0;f<2;f++){const zb=f?-.675:-.705,xs=f?.605:.655,y=.12+f*.33;for(let q=-2;q<=2;q++){add(new THREE.BoxGeometry(.16,.12,.008),wd,q*.24,y,zb+.002,{},false);add(new THREE.BoxGeometry(.14,.1,.014),lit?winLit:'#e8dcc4',q*.24,y,zb+.002,lit?emis:{},false)}/* the pane 3 mm beyond its frame both outside and inside the wall */[-1,1].forEach(e=>{add(new THREE.BoxGeometry(.008,.12,.16),wd,e*(xs-.002),y,-.45,{},false);add(new THREE.BoxGeometry(.014,.1,.14),lit?winLit:'#e8dcc4',e*(xs-.002),y,-.45,lit?emis:{},false)})}")

# shared: the walls, a box on a wall, a paper texture, a pane material, a pane, a framed window, every window of a floor
HEAD = ("\n        /* the windows: timber frames round paper (shoji) panes. A wall is [turn, x, z] (front, back, the two ends; ground floor, upper floor); wb puts a box on one, u along it, v up, n out of it.\n"
        "           Each pane is a box 2 mm into the wall and 4 mm out, its own mesh (so the night pass can leave about half of them dark), running 3 mm in under its frame; the frame is 4.5 mm into the wall and 7 mm or more out, so no face of the two shares a plane.\n"
        "           The frames and lattices of all the windows are merged into one mesh per colour. */\n"
        "        {const FR=[],LT=[],WF=[[0,0,-.2],[0,0,-.23]],WB=[[Math.PI,0,-.7],[Math.PI,0,-.67]],WE=e=>[[e*Math.PI/2,e*.65,-.45],[e*Math.PI/2,e*.6,-.45]],\n"
        "            wb=(L,w,h,n0,n1,u,v,[r,x,z])=>L.push(new THREE.BoxGeometry(w,h,n1-n0).translate(u,v,(n0+n1)/2).rotateY(r).translate(x,0,z)),\n"
        "            tx=f=>{const c=document.createElement('canvas');c.width=c.height=64;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t},\n"
        "            pm=(t,c)=>new THREE.MeshStandardMaterial(Object.assign({map:t,color:lit?winLit:c,roughness:.8},lit?{emissive:emis.emissive,emissiveIntensity:emis.emissiveIntensity,emissiveMap:t}:{})),\n"
        "            pane=(m,w,h,u,v,[r,x,z])=>{add(new THREE.BoxGeometry(w,h,.006),m,x+u*Math.cos(r)+.001*Math.sin(r),v,z-u*Math.sin(r)+.001*Math.cos(r),{},false).rotation.y=r},\n"
        "            /* a frame of width s, n1 out: two stiles the full height, head and sill between them */win=(L,m,w,h,u,v,W,s,n1)=>{[-1,1].forEach(e=>{wb(L,s,h,-.0045,n1,u+e*(w-s)/2,v,W);wb(L,w-2*s,s,-.0045,n1,u,v+e*(h-s)/2,W)});pane(m,w-2*s+.006,h-2*s+.006,u,v,W)},\n"
        "            /* every window of a floor: four (ground) or five (upper) at the front, five at the back, one on each end */all=(f,fn)=>{for(let q=-2;q<=2;q++){if(q||f)fn(q*.24,WF[f]);fn(q*.24,WB[f])}[-1,1].forEach(e=>fn(0,WE(e)[f]))};\n")
TAIL = "}"

V = {
1: ("          /* 案1 出格子と障子 (the lattice bays of Kyoto-style inns, as at Arima and Kinosaki): a dark lattice box stands out in front of each paper window on the ground floor; upstairs wide shoji */\n"
    "          const sj=pm(tx(x=>{x.fillStyle='#f3ecdc';x.fillRect(0,0,64,64);x.fillStyle='#b59c78';for(let i=1;i<4;i++)x.fillRect(i*16-1,0,2,64);for(let i=1;i<3;i++)x.fillRect(0,Math.round(i*64/3)-1,64,2)}),'#ffffff');\n"
    "          all(0,(u,W)=>win(FR,sj,.16,.12,u,.12,W,.012,.007));all(1,(u,W)=>win(FR,sj,W===WF[1]?.19:.16,W===WF[1]?.13:.12,u,.45,W,.012,.007));\n"
    "          /* the 出格子: head and sill boards and two sides, 2 mm clear of the window frame, standing 3.2 cm out; nine slats across the front between head and sill */\n"
    "          for(let q=-2;q<=2;q++)if(q){const u=q*.24,W=WF[0];[-1,1].forEach(e=>{wb(LT,.184,.012,-.0045,.032,u,.12+e*.068,W);wb(LT,.01,.124,-.0045,.032,u+e*.087,.12,W)});for(let i=-4;i<=4;i++)wb(LT,.006,.124,.022,.03,u+i*.0165,.12,W)}\n"
    "          add(BGU.mergeGeometries(FR),wd,0,0,0,{},false);add(BGU.mergeGeometries(LT),'#4e2f1d',0,0,0,{},false)"),
2: ("          /* 案2 欄干とガラス戸 (the wooden balconies of Ginzan Onsen's inns): upstairs glazed sliding doors with shoji behind them and a wooden railing in front, on the ledge of the lower roof; downstairs shoji over wooden kickboards */\n"
    "          const gd=pm(tx(x=>{x.fillStyle='#efe7d6';x.fillRect(0,0,64,64);x.fillStyle='#5a3a24';[[0,0,64,3],[0,61,64,3],[0,0,3,64],[61,0,3,64],[30,0,4,64],[15,0,2,64],[47,0,2,64],[0,21,64,2],[0,41,64,2]].forEach(r=>x.fillRect(...r))}),'#ffffff'),\n"
    "            sk=pm(tx(x=>{x.fillStyle='#f3ecdc';x.fillRect(0,0,64,44);x.fillStyle='#b59c78';for(let i=1;i<4;i++)x.fillRect(i*16-1,0,2,44);x.fillRect(0,21,64,2);x.fillStyle='#8a5a38';x.fillRect(0,44,64,20);x.fillStyle='#6a4228';x.fillRect(0,44,64,3)}),'#ffffff');\n"
    "          all(0,(u,W)=>win(FR,sk,.16,.12,u,.12,W,.012,.007));all(1,(u,W)=>win(FR,gd,W===WF[1]?.2:.16,W===WF[1]?.15:.12,u,.45,W,.012,.007));\n"
    "          /* the 欄干 on the lower roof's ledge (top .34), 4 cm out from the upper front: a sill rail on the ledge, a hand rail, balusters between them, a post and a return back to the wall at each end (its end on the wall's face, its foot on the ledge only) */\n"
    "          {const W=WF[1];wb(LT,1.2,.008,.034,.046,0,.344,W);wb(LT,1.2,.008,.032,.048,0,.416,W);for(let i=-19;i<=19;i++)wb(LT,.005,.064,.037,.043,i*.03,.38,W);\n"
    "            [-1,1].forEach(e=>{wb(LT,.012,.064,.034,.046,e*.594,.38,W);wb(LT,.012,.008,0,.032,e*.594,.416,W);wb(LT,.012,.008,0,.034,e*.594,.344,W)})}\n"
    "          add(BGU.mergeGeometries(FR),'#5a3a24',0,0,0,{},false);add(BGU.mergeGeometries(LT),wd,0,0,0,{},false)"),
3: ("          /* 案3 虫籠窓と連子格子 (the old fronts of Shibu Onsen and post towns such as Narai-juku): upstairs low plastered slots (虫籠窓), thick white bars over a dark room that glows at night; downstairs dark vertical slats (連子) over shoji */\n"
    "          const PL=[],sj=pm(tx(x=>{x.fillStyle='#f3ecdc';x.fillRect(0,0,64,64);x.fillStyle='#b59c78';x.fillRect(0,31,64,2)}),'#ffffff'),dk=pm(undefined,'#4a3a2e');\n"
    "          /* 連子: seven slats inside each ground-floor frame, standing on the pane, between head and sill */all(0,(u,W)=>{win(FR,sj,.16,.12,u,.12,W,.012,.007);for(let i=-3;i<=3;i++)wb(LT,.007,.096,.004,.0095,u+i*.017,.12,W)});\n"
    "          /* 虫籠窓: a plaster surround and six plaster bars over a dark pane */all(1,(u,W)=>{win(PL,dk,.2,.09,u,.45,W,.014,.008);for(let i=0;i<6;i++)wb(PL,.014,.062,.004,.008,u-.086+.0126*(i+1)+.014*(i+.5),.45,W)});\n"
    "          add(BGU.mergeGeometries(FR),'#4e2f1d',0,0,0,{},false);add(BGU.mergeGeometries(LT),'#4e2f1d',0,0,0,{},false);add(BGU.mergeGeometries(PL),'#f1ead9',0,0,0,{},false)"),
}


def apply(t, v):
    n = t.count(A)
    if n != 1:
        sys.exit('anchor x%d' % n)
    return t.replace(A, HEAD + V[v] + TAIL)


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=sorted(V))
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
if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN):
    sys.exit('refusing: give -o, never the main file')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)

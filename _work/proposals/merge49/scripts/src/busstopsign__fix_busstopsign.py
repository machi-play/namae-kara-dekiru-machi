#!/usr/bin/env python3
"""[busstopsign] the bus stop's pole sign (バス停の標識), in the バス停 lot (「通りぞいの空き地に」) and at the station forecourt's stop.

  python3 fix_busstopsign.py --variant N --src IN -o OUT   write the patched app
  python3 fix_busstopsign.py --check [--src IN]            only verify every anchor of every variant is found exactly once; writes nothing

  --variant 0  the app unchanged (現在: a thin pole, a round red-rimmed disc, a small white panel, a small round foot)
  --variant 1  都市の路線バス (移動式の標識): a round concrete weight, a pole, a timetable box at eye height, a round plate with a coloured
               ring, a bus pictogram and the stop's name in a band
  --variant 2  地方の路線バス: a square concrete block, a plain pole, a tall name board (bus mark over the name written top to bottom),
               a faded timetable board under a little tin hood
  --variant 3  新しい都市の停留所: a slim flat column on a steel foot plate, a thick round head and a timetable panel, both lit from
               inside at dusk and night

The sign is one group (busSign), built at its foot facing +z (the street): in the lot at the same spot as before (s -.33, t .44, on the
paved strip, 4 cm inside its street edge, clear of the shelter), at the station on the same spot as the old stop. The plates' faces are
the caps of their own solids (the disc's caps, the boxes' front faces), so no lettering plane lies on a plate. Nothing here draws from
the town's random streams.
"""
import argparse, os, sys

ROOT = '/home/user/name-town'

# where the builder goes: before the lot drawer (the station is drawn later in the same build)
A_DEF = "let DNTX=null;\n"
# the lot's sign: foot, pole, disc (rim and face) and the small panel
A_LOT = ("Bx(.96,.018,.2,0,0,.38,'#cfccc4',false);Cy(.022,.016,8,-.33,.018,.44,'#a9a49a');Cy(.006,.266,8,-.33,.034,.44,'#9aa3ab');\n"
         "    put(at(new THREE.CylinderGeometry(.034,.034,.006,16).rotateX(Math.PI/2).translate(0,.29,0),-.33,0,.44),'#d9442f');put(at(new THREE.CylinderGeometry(.027,.027,.014,16).rotateX(Math.PI/2).translate(0,.29,0),-.33,0,.44),'#ffffff');\n"
         "    Bx(.04,.06,.006,-.33,.14,.448,'#f4f2ea',false);")
N_LOT = ("Bx(.96,.018,.2,0,0,.38,'#cfccc4',false);/* [busstopsign] the 標識, named after the town */{const [x,z]=W(-.33,.44);busSign(world,x,ty+.018,z,ry,T.name||'')}\n"
         "    ")
# the station forecourt's stop
A_STN = ("stop=(bx,zp,yp)=>{CY(.006,.006,.23,6,'#9aa0a6',bx,yp,zp);/* the pole stands 1 mm behind the disc: its top ends hidden behind it */"
         "add(new THREE.CylinderGeometry(.035,.035,.008,16).rotateX(Math.PI/2),'#2b6fff',bx,yp+.22,zp+.011,{},false);sign('バス','#2b6fff','#ffffff',.05,.03,bx,yp+.22,zp+.018)},")
N_STN = ("/* [busstopsign] the same 標識 as the town's バス停, named after the station */"
         "stop=(bx,zp,yp)=>busSign(g,bx,yp,zp,0,(window.__sfName||(T.A.first&&T.A.first!=='駅'?T.A.first:'中央'))+'駅前'),")

COMMON = r"""/* [busstopsign] a bus stop's 標識 (バス停留所の標識): busSign(p,x,y,z,ry,nm) adds it to p as one group, its foot at (x,y,z), turned ry, its faces toward +z (the street); nm: the stop's name.
   Sizes in the town's scale (1 = 10 m). Lettering is drawn on canvases and is the face of its own solid (a disc's caps, a box's front), never a plane laid on a plate */
const busSign=(p,x,y,z,ry,nm)=>{const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);
  const M=(geo,m,px,py,pz)=>{const o=new THREE.Mesh(geo,m);o.position.set(px,py,pz);o.castShadow=o.receiveShadow=true;g.add(o);return o},
    TX=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');f(x,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t},
    /* one line of text, shrunk to fit w */FIT=(x,s,cx,cy,w,fs,col)=>{x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';do{x.font=`bold ${fs}px sans-serif`}while(x.measureText(s).width>w&&--fs>8);x.fillText(s,cx,cy)},
    /* the bus pictogram: a body with a row of windows, two wheels */BUS=(x,cx,cy,w,c,bg)=>{const h=w*.56;x.fillStyle=c;x.beginPath();x.roundRect(cx-w/2,cy-h/2,w,h,w*.12);x.fill();x.fillStyle=bg;for(let k=0;k<4;k++)x.fillRect(cx-w*.42+k*w*.215,cy-h*.34,w*.17,h*.36);x.fillRect(cx-w*.46,cy+h*.2,w*.92,h*.07);
      [-.28,.28].forEach(e=>{x.fillStyle=bg;x.beginPath();x.arc(cx+e*w,cy+h/2,w*.13,0,7);x.fill();x.fillStyle=c;x.beginPath();x.arc(cx+e*w,cy+h/2,w*.085,0,7);x.fill()})},
    /* a round plate: its rim in m, both caps showing face (the cap's uv laid flat, read the right way round from each side) */DISC=(r,d,m,face,py)=>{const q=new THREE.CylinderGeometry(r,r,d,28).rotateX(Math.PI/2),P=q.attributes.position,N=q.attributes.normal,U=q.attributes.uv;
      for(let i=0;i<P.count;i++)if(Math.abs(N.getZ(i))>.5)U.setXY(i,N.getZ(i)*P.getX(i)/(2*r)+.5,P.getY(i)/(2*r)+.5);return M(q,[m,face,face],0,py,0)};
"""

V = {
 1: COMMON + r"""  /* 1 都市の路線バス (移動式の標識, after city-bus stops): a round concrete weight with an iron collar, a painted pole, a timetable box at eye height (1.25-1.75 m),
     on top a 62 cm round plate: a ring in the line's green, a bus pictogram, the stop's name in a band across it */
  const R='#2f8a4e',fr=mat('#3a4048'),
    F=TX(256,256,x=>{x.fillStyle=R;x.beginPath();x.arc(128,128,128,0,7);x.fill();x.fillStyle='#ffffff';x.beginPath();x.arc(128,128,108,0,7);x.fill();BUS(x,128,84,104,R,'#ffffff');x.fillStyle=R;x.fillRect(12,142,232,50);FIT(x,nm,128,168,196,40,'#ffffff')}),
    TT=TX(128,192,(x,w,h)=>{x.fillStyle='#ffffff';x.fillRect(0,0,w,h);x.fillStyle=R;x.fillRect(0,0,w,34);FIT(x,'時刻表',64,18,104,26,'#ffffff');x.fillStyle='#8f989f';for(let k=0;k<9;k++){x.fillRect(10,46+k*15,22,8);for(let j=0;j<4;j++)x.fillRect(42+j*20,47+k*15,12,6)}});
  M(new THREE.CylinderGeometry(.026,.028,.016,20),mat('#b3aea4'),0,.008,0);M(new THREE.CylinderGeometry(.01,.012,.008,12),fr,0,.02,0);
  /* the pole's top ends inside the plate (it is thinner than the plate is thick) */M(new THREE.CylinderGeometry(.0042,.0042,.212,10),mat('#c9ced3'),0,.128,0);
  DISC(.031,.009,mat(R),new THREE.MeshStandardMaterial({map:F,roughness:.5}),.255);
  /* the box's back face 1 mm inside the pole */M(new THREE.BoxGeometry(.034,.05,.007),[fr,fr,fr,fr,new THREE.MeshStandardMaterial({map:TT,roughness:.35}),fr],0,.15,.0067);return g};
""",
 2: COMMON + r"""  /* 2 地方の路線バス (after small-town and country stops): a square concrete block, a plain galvanised pole, a tall white name board (the bus mark on an orange head,
     the stop's name written top to bottom), a faded timetable board under a little tin hood that keeps the rain off */
  const R='#d9772b',ed=mat('#e6e3da'),pc=mat('#8d8a84'),
    F=TX(128,224,(x,w,h)=>{x.fillStyle='#fbfaf4';x.fillRect(0,0,w,h);x.fillStyle=R;x.fillRect(0,0,w,62);BUS(x,64,28,80,'#ffffff',R);const s=[...nm].slice(0,6),fs=Math.min(44,Math.floor((h-80)/s.length));
      x.fillStyle='#2b2e36';x.textAlign='center';x.textBaseline='middle';x.font=`bold ${fs}px sans-serif`;s.forEach((c,k)=>x.fillText(c,64,76+fs*(k+.5)));x.strokeStyle=R;x.lineWidth=6;x.strokeRect(3,3,w-6,h-6)}),
    TT=TX(96,112,(x,w,h)=>{x.fillStyle='#e9dfc2';x.fillRect(0,0,w,h);FIT(x,'時刻表',48,13,80,18,'#7a705e');x.fillStyle='#aba18a';for(let k=0;k<6;k++){x.fillRect(8,30+k*13,16,6);for(let j=0;j<3;j++)x.fillRect(32+j*20,31+k*13,12,5)}
      /* sun-faded toward the bottom */const gr=x.createLinearGradient(0,h*.45,0,h);gr.addColorStop(0,'rgba(160,140,100,0)');gr.addColorStop(1,'rgba(160,140,100,.35)');x.fillStyle=gr;x.fillRect(0,0,w,h)}),
    bd=mat('#6f665a'),pm=new THREE.MeshStandardMaterial({map:F,roughness:.6});
  M(new THREE.BoxGeometry(.042,.024,.042),mat('#a49f92'),0,.012,0);M(new THREE.CylinderGeometry(.0038,.0038,.22,8),pc,0,.134,0);
  /* the boards stand on the pole's street side, their backs .2 mm inside it; the pole's top (24.4) under the name board's (24.8) */
  M(new THREE.BoxGeometry(.034,.06,.004),[ed,ed,ed,ed,pm,pm],0,.218,.0056);
  M(new THREE.BoxGeometry(.03,.038,.003),[bd,bd,bd,bd,new THREE.MeshStandardMaterial({map:TT,roughness:.9}),bd],0,.13,.0051);M(new THREE.BoxGeometry(.036,.003,.014),mat('#7d8288'),0,.1505,.0106);return g};
""",
 3: COMMON + r"""  /* 3 新しい都市の停留所 (after newer city stops with a lit timetable, 内照式): a slim flat column on a steel foot plate, a thick round head (the sign lit from inside)
     and a tall timetable panel at eye height; at dusk and night both faces glow softly (a lamp's light: the night pass leaves it on) */
  const R='#1f6aa5',dk=mat('#3d444c'),lt=o=>new THREE.MeshStandardMaterial(Object.assign({map:o,roughness:.4},lit?{emissive:'#ffffff',emissiveMap:o,emissiveIntensity:night?.8:.55,name:'lamp'}:{})),
    F=TX(256,256,x=>{x.fillStyle=R;x.beginPath();x.arc(128,128,128,0,7);x.fill();x.fillStyle='#ffffff';x.beginPath();x.arc(128,128,112,0,7);x.fill();BUS(x,128,92,118,R,'#ffffff');FIT(x,nm,128,178,170,38,'#1f2a36')}),
    TT=TX(128,256,(x,w,h)=>{x.fillStyle='#ffffff';x.fillRect(0,0,w,h);x.fillStyle=R;x.fillRect(0,0,w,36);FIT(x,'時刻表',64,19,104,26,'#ffffff');x.fillStyle='#6b7480';for(let k=0;k<12;k++){x.fillRect(10,48+k*16,20,8);for(let j=0;j<4;j++)x.fillRect(40+j*20,49+k*16,13,6)}});
  M(new THREE.BoxGeometry(.034,.004,.024),dk,0,.002,0);/* the column's top ends inside the head */M(new THREE.BoxGeometry(.02,.204,.01),dk,0,.106,0);
  DISC(.03,.012,mat('#e9ecef'),lt(F),.232);/* the panel's back face .5 mm inside the column */M(new THREE.BoxGeometry(.03,.064,.008),[dk,dk,dk,dk,lt(TT),dk],0,.125,.0085);return g};
""",
}
VARIANTS = [0] + sorted(V)


def edits(v):
    if v == 0:
        return []
    return [(A_DEF, A_DEF + V[v]), (A_LOT, N_LOT), (A_STN, N_STN)]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            sys.exit('anchor found %d times: %r' % (n, a[:90]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=os.path.join(ROOT, 'index.html'))
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in VARIANTS:
            apply(src, edits(v))
        print('ok: every anchor found once, variants', VARIANTS)
        return
    if a.variant is None or not a.out:
        ap.error('--variant N and -o OUT are needed (or --check)')
    out = os.path.realpath(a.out)
    if out == ROOT or out.startswith(ROOT + os.sep):
        sys.exit('refusing to write under ' + ROOT)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()

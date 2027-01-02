#!/usr/bin/env python3
"""[schoolgate] the elementary school (小学校) landmark: its entrance under the clock tower, and three looks for the whole school.

  python3 fix_schoolgate.py --variant N [--src index.html] [-o OUT]   write the patched app (default OUT: the source, in place)
  python3 fix_schoolgate.py --check [--src index.html]                only verify that every anchor occurs exactly once; writes nothing

Every variant fixes the two remarks on the entrance:
  - the entrance canopy (0.5 wide) reached past the tower over the ground-floor windows beside it: the canopy is now 0.4 wide and the
    window bands stop 0.24 from the middle on every floor and both long faces, so the canopy is clear of them by 4 cm;
  - the bar across the top of the glass doors (the transom bar) showed as a bare stick, because the canopy sat just above it and hid the
    transom glass: the canopy is raised (underside .2575, was .2075) and the doors made taller, so the transom glass shows above the bar
    (variants 1, 2), or the doors are full-height glass with no transom bar (variant 3). The tower's glass strip now starts above the canopy.
The windows are drawn the same way on every floor and face (pane width about .1, the end windows matching the long bands), with no two
parts sharing a face plane.

  --variant 0  the app unchanged (現在); with --lights and/or --entrance only those changes, on today's school
  --entrance   (for --variant 0; built into 1-3) only the entrance fixes above on today's school: the canopy .4 wide on posts at +-.18, its
               underside at .2575; the window bands stop at +-.24; the doors .2 tall with the transom bar at .75; the tower strip from .3.
               Nothing else (no 朝礼台, the end-wall windows as today). The user's choice: --variant 0 --lights --entrance
  --lights     (alias --nightdark; for --variant 0, built into 1-3) the school's lights: at night none at all (every window, the tower's
               glass strip and the entrance doors are plain night glass, the app's unlit-window colour; the clock face has no glow, it never
               had one); at dusk every window on every face and floor and the tower's strip are lit, the entrance doors are not.
  --variant 1  昭和の鉄筋校舎: the post-war RC block as now, tidied (entrance fixed, side windows matching the bands), a 朝礼台 in the yard
  --variant 2  平成の校舎: a balcony with a solid parapet along the yard face on every upper floor and a sunshade over the top floor,
               a fence round the roof, the 朝礼台
  --variant 3  木の新しい校舎と体育館: vertical wood louvres on the window bands, a wooden entrance canopy over full-height glass doors,
               a gym (体育館) in the yard's right back corner joined to the block by a covered walkway (渡り廊下), the 朝礼台
The football goals, the track lines, the iron bars, the fence, the gate and the trees in the yard are left as they are in every variant.
autoDoor gets an optional transom ratio (default .8, as before), so the other landmark that uses it draws exactly as before.
"""
import argparse, sys

VARIANTS = (0, 1, 2, 3)

# ---- anchors (main as of e91d0135) ----
A_DOOR_SIG = "    function autoDoor(B,w,h,px,py,pz){const fr='#48505a',"
B_DOOR_SIG = "    function autoDoor(B,w,h,px,py,pz,tr=.8/* the transom bar's height as a share of the door's, 0 for none */){const fr='#48505a',"
A_DOOR_TR = "B(w,.01,.016,fr,px,py+h*.8,pz+.012,{},false);"
B_DOOR_TR = "if(tr)B(w,.01,.016,fr,px,py+h*tr,pz+.012,{},false);"

A_CONST = "const wall='#fcf9f2',slab='#ece6dc',mul='#f4f0e8',gl=lit?winLit:'#8cc8f0',go=lit?emis:{roughness:.18,metalness:.1},BZ=-.56,BD=.42,BW=1.78,FH=.3;"
B_CONST = (A_CONST[:-1] + ",\n          /* [schoolgate] the school's lights: at night none at all (every window, the tower's glass strip and the entrance doors are plain night glass);"
           " at dusk every window and the tower's strip are lit, but not the entrance doors */\n"
           "          SG=night?[glass,{roughness:.2}]:[gl,go],SGD=(c,o)=>lit&&c===winLit?[glass,{roughness:.05,metalness:.3}]:[c,o];"
           "if(lit)g.userData.allLit=1;/* so the town's dusk/night step that turns about half of a landmark's lit panes off leaves the school's on */")
# --nightdark on today's school (no redesign): the glass of the bands, the end walls' windows, the tower strip and the doors
NIGHT0 = [
  ("              add(new THREE.BoxGeometry(w,.15,.012),gl,cx,y0+.15,fz+sg*.006,go,false);\n",
   "              add(new THREE.BoxGeometry(w,.15,.012),SG[0],cx,y0+.15,fz+sg*.006,SG[1],false);\n"),
  ("        [-1,1].forEach(sx=>{for(let f=0;f<3;f++)add(new THREE.BoxGeometry(.012,.12,.16),gl,sx*(BW/2+.004),.19+f*FH,BZ,go,false)});\n",
   "        [-1,1].forEach(sx=>{for(let f=0;f<3;f++)add(new THREE.BoxGeometry(.012,.12,.16),SG[0],sx*(BW/2+.004),.19+f*FH,BZ,SG[1],false)});\n"),
  ("        add(new THREE.BoxGeometry(.08,3*FH-.15,.012),gl,0,.2+(3*FH-.15)/2,tz+.046,go,false);\n",
   "        add(new THREE.BoxGeometry(.08,3*FH-.15,.012),SG[0],0,.2+(3*FH-.15)/2,tz+.046,SG[1],false);\n"),
  ("        autoDoor((w,h,d,c,px,py,pz,o,sh)=>add(new THREE.BoxGeometry(w,h,d),c,px,py+h/2,pz,o,sh),.22,.17,0,.02,tz+.04);\n",
   "        autoDoor((w,h,d,c,px,py,pz,o,sh)=>{const [c2,o2]=SGD(c,o);add(new THREE.BoxGeometry(w,h,d),c2,px,py+h/2,pz,o2,sh)},.22,.17,0,.02,tz+.04);\n")]

# --entrance on today's school (no redesign): only the entrance fixes of variants 1/2 (canopy .4 wide on posts at +-.18, raised to an underside
# at .2575; the window bands stop at +-.24 on every floor and both long faces; the doors .2 tall with the transom bar at .75 of their height,
# so the transom glass shows; the tower's glass strip starts at .3, above the canopy). Works with or without --lights (applied after it).
ENTRANCE0 = [
  ("[[-BW/2+.08,-.2],[.2,BW/2-.08]]", "[[-BW/2+.08,-.24],[.24,BW/2-.08]]/* [schoolgate] the bands stop clear of the entrance canopy */"),
  ("new THREE.BoxGeometry(.08,3*FH-.15,.012)", "new THREE.BoxGeometry(.08,3*FH-.25,.012)"),
  ("0,.2+(3*FH-.15)/2,tz+.046", "0,.3+(3*FH-.25)/2,tz+.046"),
  ("        add(new THREE.BoxGeometry(.5,.025,.2),'#bfb9ae',0,.22,tz+.13);[-.22,.22].forEach(px=>add(new THREE.CylinderGeometry(.012,.012,.21,8),'#9aa0a8',px,.105,tz+.21));\n",
   "        /* [schoolgate] a canopy a little wider than the tower, clear of the window bands, its underside at .2575 so the doors' transom glass shows under it; the posts start inside the yard's ground */\n"
   "        add(new THREE.BoxGeometry(.4,.025,.2),'#bfb9ae',0,.27,tz+.13);[-.18,.18].forEach(px=>add(new THREE.CylinderGeometry(.012,.012,.2525,8),'#9aa0a8',px,.13625,tz+.21));\n"),
  (".22,.17,0,.02,tz+.04);", ".22,.2,0,.02,tz+.04,.75);")]

A_SCHOOL = (
"        [1,-1].forEach(sg=>{const fz=BZ+sg*(BD/2);\n"
"          for(let f=0;f<3;f++){const y0=.04+f*FH;\n"
"            if(f)add(new THREE.BoxGeometry(BW+.02,.03,.06),slab,0,y0,fz+sg*.025);\n"
"            [[-BW/2+.08,-.2],[.2,BW/2-.08]].forEach(([a,b])=>{const w=b-a,cx=(a+b)/2;\n"
"              add(new THREE.BoxGeometry(w,.15,.012),gl,cx,y0+.15,fz+sg*.006,go,false);\n"
"              add(new THREE.BoxGeometry(w,.014,.02),mul,cx,y0+.075,fz+sg*.01,{},false);add(new THREE.BoxGeometry(w,.014,.02),mul,cx,y0+.225,fz+sg*.01,{},false);\n"
"              for(let u=0;u<=6;u++)add(new THREE.BoxGeometry(.014,.15,.02),mul,a+w*u/6,y0+.15,fz+sg*.01,{},false)})}});\n"
"        [-1,1].forEach(sx=>{for(let f=0;f<3;f++)add(new THREE.BoxGeometry(.012,.12,.16),gl,sx*(BW/2+.004),.19+f*FH,BZ,go,false)});\n"
"        /* stair tower with clock */\n"
"        const TH=3*FH+.32,tz=BZ+BD/2+.02;add(new THREE.BoxGeometry(.34,TH,.18),'#f8f4ec',0,TH/2,tz-.05);add(new THREE.BoxGeometry(.38,.05,.22),'#c4beb3',0,TH+.025,tz-.05);\n"
"        add(new THREE.BoxGeometry(.08,3*FH-.15,.012),gl,0,.2+(3*FH-.15)/2,tz+.046,go,false);\n"
"        add(new THREE.CylinderGeometry(.13,.13,.02,32).rotateX(Math.PI/2),'#c9a24f',0,TH-.15,tz+.046,{metalness:.4,roughness:.4},false);\n"
"        const cf=new THREE.Mesh(new THREE.CircleGeometry(.115,32),new THREE.MeshStandardMaterial({map:clockTex(...clockNow(T.time)),roughness:.55}));cf.position.set(0,TH-.15,tz+.057);g.add(cf);\n"
"        /* entrance canopy and doors */\n"
"        add(new THREE.BoxGeometry(.5,.025,.2),'#bfb9ae',0,.22,tz+.13);[-.22,.22].forEach(px=>add(new THREE.CylinderGeometry(.012,.012,.21,8),'#9aa0a8',px,.105,tz+.21));\n"
"        autoDoor((w,h,d,c,px,py,pz,o,sh)=>add(new THREE.BoxGeometry(w,h,d),c,px,py+h/2,pz,o,sh),.22,.17,0,.02,tz+.04);\n")

# ---- the new school code, per variant ----
# windows: a band is glass (z +.003..+.011 off the wall), a sill and a head bar (z 0..+.022) and mullions about every .1 (z +.006..+.017),
# or in variant 3 vertical wood louvres (z +.006..+.036, twice as many, floor slab to floor slab) in the mullions' places; the end windows are the same in small (three mullions).
WIN = r'''        /* [schoolgate] the window bands, the same on every floor and both long faces: they stop .24 from the middle, clear of the entrance canopy;
           glass a little back from the sill and head bars, mullions (or wood louvres) about every .1; the end walls' windows are the same, small */
        const B3=(w,h,d)=>new THREE.BoxGeometry(w,h,d),WD='#b98a5c',FIN=__FIN__;
        const band=(fz,sg,y0,a,b)=>{const w=b-a,cx=(a+b)/2,n=Math.round(w/.1);add(B3(w-.006,.15,.008),SG[0],cx,y0+.15,fz+sg*.007,SG[1],false);
          [.075,.225].forEach(h=>add(B3(w,.014,.022),mul,cx,y0+h,fz+sg*.011,{},false));
          if(FIN){const y1=y0>.6?.94:y0+.285,yb=y0+.015;for(let u=0;u<=2*n;u++)add(B3(.01,y1-yb,.03),WD,a+w*u/(2*n),(yb+y1)/2,fz+sg*.021,{},false)}
          else for(let u=0;u<=n;u++)add(B3(.014,.156,.011),mul,a+w*u/n,y0+.15,fz+sg*.0115,{},false)};
        [1,-1].forEach(sg=>{const fz=BZ+sg*(BD/2);
          for(let f=0;f<3;f++){const y0=.04+f*FH;
            __SLAB__
            [[-BW/2+.08,-.24],[.24,BW/2-.08]].forEach(([a,b])=>band(fz,sg,y0,a,b))}});
        [-1,1].forEach(sx=>{const x0=sx*BW/2;for(let f=0;f<3;f++){const y0=.04+f*FH;add(B3(.008,.15,.154),SG[0],x0+sx*.007,y0+.15,BZ,SG[1],false);
          [.075,.225].forEach(h=>add(B3(.022,.014,.16),mul,x0+sx*.011,y0+h,BZ,{},false));[-.08,0,.08].forEach(dz=>add(B3(.011,.156,.014),mul,x0+sx*.0115,y0+.15,BZ+dz,{},false))}});
        /* stair tower with clock; its glass strip starts above the entrance canopy */
        const TH=3*FH+.32,tz=BZ+BD/2+.02;add(new THREE.BoxGeometry(.34,TH,.18),'#f8f4ec',0,TH/2,tz-.05);add(new THREE.BoxGeometry(.38,.05,.22),'#c4beb3',0,TH+.025,tz-.05);
        add(B3(.08,3*FH-.25,.012),SG[0],0,.3+(3*FH-.25)/2,tz+.046,SG[1],false);
        add(new THREE.CylinderGeometry(.13,.13,.02,32).rotateX(Math.PI/2),'#c9a24f',0,TH-.15,tz+.046,{metalness:.4,roughness:.4},false);
        const cf=new THREE.Mesh(new THREE.CircleGeometry(.115,32),new THREE.MeshStandardMaterial({map:clockTex(...clockNow(T.time)),roughness:.55}));cf.position.set(0,TH-.15,tz+.057);g.add(cf);
        /* the entrance (昇降口): a canopy a little wider than the tower (clear of the window bands), its underside at .2575, on two posts; the glass doors under it */
        add(B3(.4,.025,.2),__CC__,0,.27,tz+.13);[-.18,.18].forEach(px=>add(new THREE.CylinderGeometry(.012,.012,.2525,8),__PC__,px,.13625,tz+.21))/* from inside the yard's ground, not level with its underside */;
        autoDoor((w,h,d,c,px,py,pz,o,sh)=>{const [c2,o2]=SGD(c,o);add(B3(w,h,d),c2,px,py+h/2,pz,o2,sh)},.22,__DH__,0,.02,tz+.04,__TR__);
        /* the 朝礼台 (morning-assembly stand) at the yard's back edge, right of the entrance walk, facing the yard: a steel deck on four legs, two steps behind */
        {const S='#8d959c';add(B3(.2,.012,.12),S,.36,.126,-.19);[.272,.448].forEach(px=>[-.238,-.142].forEach(pz=>add(B3(.012,.105,.012),S,px,.0675,pz)));
          add(B3(.08,.045,.06),S,.36,.0375,-.28);add(B3(.07,.035,.036),S,.36,.0725,-.262);add(B3(.2,.05,.004),'#6f8a78',.36,.095,-.134)/* the front skirt */}
'''

SLAB_STD = "if(f)add(B3(BW+.02,.03,.06),slab,0,y0,fz+sg*.025);"

V2_EXTRA = r'''        /* [schoolgate 2] balconies on the yard face: on each upper floor a slab out .085 with a solid parapet (腰壁), from the tower to the block's ends;
           the top floor gets a sunshade (庇) the same depth; a fence round the roof (posts about every .12, two rails) */
        {const FZ=BZ+BD/2;[-1,1].forEach(s=>{[1,2].forEach(f=>{const y0=.04+f*FH;add(B3(.73,.03,.09),slab,s*.535,y0,FZ+.04);add(B3(.72,.075,.012),wall,s*.535,y0+.0525,FZ+.074)});
          add(B3(.73,.02,.09),slab,s*.535,.9,FZ+.04)});
          const RX=.85,RZ=.17,RC='#aab2ba',post=(px,pz)=>add(B3(.012,.075,.012),RC,px,1.0425,BZ+pz,{},false);
          [-RZ,RZ].forEach(pz=>{for(let u=0;u<=14;u++)post(-RX+2*RX*u/14,pz);[1.045,1.074].forEach(py=>add(B3(2*RX,.006,.006),RC,0,py,BZ+pz,{},false))});
          [-RX,RX].forEach(px=>{for(let u=1;u<3;u++)post(px,-RZ+2*RZ*u/3);[1.045,1.074].forEach(py=>add(B3(.006,.006,2*RZ-.012),RC,px,py,BZ,{},false))})}
'''

V3_EXTRA = r'''        /* [schoolgate 3] the gym (体育館) in the yard's right back corner, its long face to the yard: a high window band behind wood louvres, a low
           pitched metal roof, glass doors on the side toward the entrance walk; a covered walkway (渡り廊下) from the block to the gym's back */
        {const X0=.5,X1=.93,Z0=-.2,Z1=.15,H=.34,ZC=(Z0+Z1)/2;add(B3(X1-X0,H-.005,Z1-Z0),wall,(X0+X1)/2,(H+.005)/2,ZC);
          const sh=new THREE.Shape();sh.moveTo(Z0-.025,H);sh.lineTo(Z1+.025,H);sh.lineTo(ZC,H+.07);sh.closePath();const rg=new THREE.ExtrudeGeometry(sh,{depth:X1-X0+.03,bevelEnabled:false});rg.rotateY(-Math.PI/2);
          add(rg,'#7f8a93',X1+.015,0,0);
          add(B3(X1-X0-.04,.08,.008),SG[0],(X0+X1)/2,.27,Z1+.007,SG[1],false);for(let u=0;u<=13;u++)add(B3(.01,.116,.016),WD,X0+.02+(X1-X0-.04)*u/13,.271,Z1+.019,{},false);
          add(B3(X1-X0-.04,.012,.024),WD,(X0+X1)/2,.207,Z1+.012,{},false);
          autoDoor((w,h,d,c,px,py,pz,o,sh)=>{const [c2,o2]=SGD(c,o);add(B3(d,h,w),c2,X0-(pz-Z0-.15),py+h/2,Z0+.15-px,o2,sh)},.12,.15,0,.02,Z0+.15,0);
          add(B3(.12,.02,.16),'#dcd5c8',.72,.3,-.275);
          [.672,.768].forEach(px=>add(new THREE.CylinderGeometry(.008,.008,.28,8),'#5b6066',px,.15,-.275));}
'''
# the gym's door: autoDoor draws facing +z in its own frame; here it is turned to face -x by swapping the box's x and z (all its parts are boxes)

def school_js(v):
    if v == 1:
        return WIN.replace('__FIN__', '0').replace('__SLAB__', SLAB_STD).replace('__CC__', "'#bfb9ae'").replace('__PC__', "'#9aa0a8'").replace('__DH__', '.2').replace('__TR__', '.75')
    if v == 2:
        return WIN.replace('__FIN__', '0').replace('__SLAB__', "if(f&&sg<0)add(B3(BW+.02,.03,.06),slab,0,y0,fz+sg*.025);").replace('__CC__', "'#bfb9ae'").replace('__PC__', "'#9aa0a8'").replace('__DH__', '.2').replace('__TR__', '.75') + V2_EXTRA
    if v == 3:
        return WIN.replace('__FIN__', '1').replace('__SLAB__', SLAB_STD).replace('__CC__', 'WD').replace('__PC__', "'#5b6066'").replace('__DH__', '.21').replace('__TR__', '0') + V3_EXTRA
    raise ValueError(v)


def night0():
    t = A_SCHOOL
    for a, b in NIGHT0:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    return t


def edits(v, page=False, nightdark=False, entrance=False):
    """the (old, new) pairs; with page=True every variant goes in, chosen at build time by window.__SGV
    (0 = the old code, 4 = the old code with --nightdark)"""
    if page:
        body = "        if((window.__SGV|0)===0){\n" + A_SCHOOL + "        }\n" + "        else if(window.__SGV===4){\n" + night0() + "        }\n"
        for k in (1, 2, 3):
            body += "        else if(window.__SGV===%d){\n%s        }\n" % (k, school_js(k))
        # the tower's tz is used further down (the path); hoist it out of the blocks
        body = "        const tz=BZ+BD/2+.02;\n" + body.replace("const TH=3*FH+.32,tz=BZ+BD/2+.02;", "const TH=3*FH+.32;")
        return [(A_CONST, B_CONST), (A_DOOR_SIG, B_DOOR_SIG), (A_DOOR_TR, B_DOOR_TR), (A_SCHOOL, body)]
    if v == 0:
        return ([(A_CONST, B_CONST)] + NIGHT0 if nightdark else []) + ([(A_DOOR_SIG, B_DOOR_SIG), (A_DOOR_TR, B_DOOR_TR)] + ENTRANCE0 if entrance else [])
    return [(A_CONST, B_CONST), (A_DOOR_SIG, B_DOOR_SIG), (A_DOOR_TR, B_DOOR_TR), (A_SCHOOL, school_js(v))]


def apply(src, ed):
    """in order; each anchor must occur exactly once at its turn (all in memory, so nothing is written if one fails)"""
    for a, b in ed:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--entrance', action='store_true', help='with --variant 0: only the entrance fixes on today\'s school (built into 1-3)')
    ap.add_argument('--lights', '--nightdark', dest='nightdark', action='store_true', help='with --variant 0: only the lights change on today\'s school (the variants 1-3 have it built in)')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for name, anc in [('colours', A_CONST), ('autoDoor', A_DOOR_SIG), ('transom', A_DOOR_TR), ('school', A_SCHOOL)] + [('night%d' % i, a) for i, (a, b) in enumerate(NIGHT0)] + [('entr%d' % i, a) for i, (a, b) in enumerate(ENTRANCE0)]:
            n = src.count(anc); print('%-9s %d' % (name, n)); ok &= n == 1
        if not ok:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src); return
    if a.variant is None:
        ap.error('--variant N or --check')
    dst = a.out or a.src
    if dst.startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write into /home/user/name-town/ (the main app); use -o')
    if a.variant and (a.nightdark or a.entrance):
        ap.error('--lights/--entrance are for --variant 0 (variants 1-3 have both built in)')
    out = apply(src, edits(a.variant, nightdark=a.nightdark, entrance=a.entrance))
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '+lights' if a.nightdark else '', '+entrance' if a.entrance else '', '->', dst, len(out))


if __name__ == '__main__':
    main()

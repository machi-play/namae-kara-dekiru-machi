#!/usr/bin/env python3
"""[stationdoor] the station's back door (裏口: from the station house out to the platform), three designs to choose from (「駅の扉が違和感」).

  python3 fix_stationdoor.py --variant 1|2|3 [--src IN] -o OUT    write the patched app (never under /home/user/name-town)
  python3 fix_stationdoor.py --variant 1|2|3 [--src IN] --check   only verify that the anchor occurs exactly once; writes nothing

Order: main, then fix_stationpoke.py --part roof,slope (approved, merge49), then this:
  fix_stationpoke.py --part roof,slope -o A.html  then  fix_stationdoor.py --src A.html --variant N -o B.html
The anchor is the original back door; on a source with stationpoke's door part too, that door is replaced instead (the result is the same).
Exactly one of the two must be there, once.

What was wrong with the back door (both the original and stationpoke's framed glass pair): it was 15 cm high, the height of the town's people (16 cm,
1 = 10 m) and lower than the station's own front doors (19 cm under a transom) and the landmarks' doors (autoDoor, 19-20 cm), so a person standing on the
landing was as tall as the door; and 14 cm wide, nearly square. stationpoke's glass showed the front hall's picture (a dark grey hall by day with ceiling
lights), so by day it read as a dark hole in the pale wall. Every design here is about 2 m high (20 cm; 19.5 cm for the wooden one) with leaves of about
0.9 m (9 cm), on the landing's floor (FL), its parts standing out of the wall by at most 2 cm (the wooden canopy excepted: 7 cm), clear of the IC-card
post and of both rails.

  1 木の引き戸 (after the wooden station houses of small local lines, e.g. 小湊鐵道's 上総鶴舞駅): a pair of wooden sliding doors (引き違い) in a wooden
    frame on a sill, each leaf glazed in six small panes over a wooden kick panel, a pull on its jamb side; a small canopy (庇) on two struts over it,
    the station roof's colour (white under snow). Pale glass by day, the lit hall at dusk and night.
  2 自動ドア (after the aluminium automatic sliding doors of rebuilt small stations): two full-height glass leaves in slim aluminium frames meeting in
    the middle, no handles, an aluminium header (the door engine's cover), a yellow 「出口」 sign on it, a dark mat on the landing.
  3 職員用の扉 (after the staff doors on platforms): one painted steel door in a steel frame, a small wired-glass window at eye height, a lever handle and
    a kick plate, a small wall lamp over it, lit at dusk and night; its glow is moved toward the eye by its own radius when seen from the door's side
    (so the wall does not cut it), and stays at the lamp, hidden by the wall, from behind.
"""
import argparse, hashlib, importlib.util, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')
MAIN = os.path.join(MAIN_DIR, 'index.html')
STATIONPOKE = '/home/user/proposals/stationpoke/fix_stationpoke.py'


def stationpoke():
    spec = importlib.util.spec_from_file_location('fix_stationpoke', STATIONPOKE)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# shared by the three designs: the door's centre (DX), the wall's face (BZ, the outside is -z), the landing's floor (FL);
# glass: pale by day, the lit hall at dusk and night (a lamp material, so the night pass never switches it off)
HEAD = ("const DX=-.15,GL=lit?winLit:'#bcd0dc',GO=lit?Object.assign({},emis,{name:'lamp'}):{roughness:.12,metalness:.15},"
        "pane=(w,h,px,py,pz)=>sAdd('back door glass',new THREE.BoxGeometry(w,h,.002),GL,px,py+h/2,pz,GO,false);")

V1 = ("/* [stationdoor 1] the back door: a pair of wooden sliding doors (木の引き戸, after the wooden station houses of small local lines) in a wooden"
      " frame on a sill, each leaf six small panes over a wooden kick panel, a pull on its jamb side; a small canopy (庇) on two struts over it */"
      "{" + HEAD +
      "const OW=.17,OH=.195,WD='#7b5a3d',WK='#664a32';"
      "sfFrame('back door frame',DX,FL,OW,OH,BZ-.012,.008,.012,WD,{noBottom:true});sB('back door sill',OW+.016,.004,.016,WK,DX,FL,BZ-.008,{},false);"
      "/* the leaves: 9 cm each, overlapping 1 cm in the middle, the left one in the outer track */"
      "[[-1,BZ-.0095],[1,BZ-.005]].forEach(([s,z])=>{const cx=DX+s*.04,LW=.09,y0=FL+.004,H=OH-.004,KP=.045,gy=y0+KP,gh=H-KP-.008;"
      "pane(LW-.016,gh,cx,gy,z);sB('back door leaf',LW-.016,KP,.004,WD,cx,y0,z,{},false);"
      "[-1,1].forEach(e=>sB('back door leaf',.008,H,.004,WD,cx+e*(LW/2-.004),y0,z,{},false));sB('back door leaf',LW-.016,.008,.004,WD,cx,y0+H-.008,z,{},false);"
      "sB('back door leaf',.0035,gh,.003,WD,cx,gy,z-.001,{},false);[1,2].forEach(k=>sB('back door leaf',LW-.016,.0035,.003,WD,cx,gy+gh*k/3-.00175,z-.001,{},false));"
      "sB('back door pull',.003,.016,.002,'#2d2620',cx+s*(LW/2-.004),FL+.09,z-.0025,{},false)});"
      "/* the canopy: a board sloping out and down, 7 cm deep (inside the landing), on two struts from the wall */"
      "const CY0=FL+OH+.022;sB('back door canopy',OW+.05,.007,.072,winter?'#e9edf1':'#5b6470',DX,CY0,BZ-.034,{},true).rotation.x=-.14;"
      "sB('back door canopy',OW+.052,.011,.004,WK,DX,CY0-.0045,BZ-.0705,{},false);"
      "/* the struts beside the frame */[-1,1].forEach(e=>sRod('back door canopy',DX+e*(OW/2+.016),CY0-.05,BZ,DX+e*(OW/2+.016),CY0-.002,BZ-.05,.0022,WK))}")

V2 = ("/* [stationdoor 2] the back door: an aluminium automatic sliding door (自動ドア, after rebuilt small stations): two full-height glass leaves meeting in the"
      " middle, no handles, the door engine's aluminium header, a yellow 「出口」 sign on it, a mat on the landing */"
      "{" + HEAD +
      "const OW=.17,OH=.2,AL='#b9bfc6',AM={metalness:.5,roughness:.35};"
      "sfFrame('back door frame',DX,FL,OW,OH,BZ-.012,.007,.012,AL,Object.assign({noBottom:true},AM));"
      "[-1,1].forEach(s=>{const cx=DX+s*OW/4,LW=OW/2,z=BZ-.006;pane(LW-.01,OH-.016,cx,FL+.008,z+.001);"
      "sB('back door leaf',.005,OH,.005,AL,cx-s*(LW/2-.0025),FL,z,AM,false);sB('back door leaf',.005,OH,.005,AL,cx+s*(LW/2-.0025),FL,z,AM,false);"
      "sB('back door leaf',LW-.01,.008,.005,AL,cx,FL,z,AM,false);sB('back door leaf',LW-.01,.008,.005,AL,cx,FL+OH-.008,z,AM,false)});"
      "/* the header: the door engine's cover over the frame, the sign on its face */"
      "const HY=FL+OH+.007;sB('back door header',OW+.03,.026,.018,AL,DX,HY,BZ-.009,AM,true);"
      "{const tx=sfTex(.054,.018,(x,W,H)=>{x.fillStyle='#f2c200';x.fillRect(0,0,W,H);sfT(x,'door sign','出口',W/2,H*.54,H*.78,W*.84,'#16181c',SFG,'700','center',.08)},4096,SFG);"
      "sfFace('back door sign',tx,.054,.018,DX,HY+.013,BZ-.0205,Math.PI,sfLit('box'))}"
      "/* the mat between the tactile blocks and the door */sB('back door mat',.15,.003,.022,'#4a4f57',DX,FL,BZ-.0245,{roughness:.95},false)}")

V3 = ("/* [stationdoor 3] the back door: a staff door (職員用の扉, after the steel doors on platforms): one painted steel door in a steel frame, a small"
      " wired-glass window at eye height, a lever handle, a kick plate; a small wall lamp over it, lit at dusk and night */"
      "{" + HEAD +
      "const LW=.09,OH=.2,FR='#7f868d',DC='#c9cdc4';"
      "sfFrame('back door frame',DX,FL,LW,OH,BZ-.01,.007,.01,FR,{noBottom:true,metalness:.3,roughness:.5});"
      "sB('back door leaf',LW,OH,.004,DC,DX,FL,BZ-.004,{roughness:.55},false);sB('back door kick plate',LW-.008,.018,.002,'#d7dadd',DX,FL+.003,BZ-.0065,{metalness:.6,roughness:.3},false);"
      "/* the window: 3 by 4.5 cm, its foot at 1.25 m */pane(.03,.045,DX,FL+.125,BZ-.0055);sfFrame('back door window',DX,FL+.125,.03,.045,BZ-.007,.003,.003,FR,{metalness:.3,roughness:.5});"
      ""
      "/* the lever handle on the side away from the hinges, its rose on the leaf */sAdd('back door handle',new THREE.CylinderGeometry(.005,.005,.003,12).rotateX(Math.PI/2),'#d9dcdf',DX+.032,FL+.095,BZ-.0055,{metalness:.6,roughness:.3},false);"
      "sB('back door handle',.018,.003,.003,'#d9dcdf',DX+.025,FL+.0935,BZ-.0085,{metalness:.6,roughness:.3},false);"
      "/* the lamp: a small box on the wall over the door, its face frosted white, lit at dusk and night */"
      "const LY=FL+OH+.016;sB('back door lamp',.026,.02,.014,'#4a5058',DX,LY,BZ-.007,{},false);"
      "sB('back door lamp',.02,.014,.004,lit?winLit:'#eef0f1',DX,LY+.003,BZ-.0155,lit?Object.assign({},emis,{name:'lamp'}):{},false);"
      "if(lit){/* its glow: a flat sprite facing the eye; just before it is drawn it is moved toward the eye by its radius when the eye is on the door's side"
      " (so the wall does not cut it), and stays at the lamp, hidden by the wall, from behind */"
      "const sp=new THREE.Sprite(glowMat),G0=new THREE.Vector3(DX,LY+.01,BZ-.02),E=new THREE.Vector3(),R=night?.05:.035;sp.scale.setScalar(R*2);sp.position.copy(G0);g.add(sp);sfTag(sp,'back door lamp');"
      "sp.onBeforeRender=(r,s,cam)=>{g.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(G0).normalize();"
      "sp.position.copy(G0).addScaledVector(E,R*THREE.MathUtils.smoothstep(-E.z,-.15,.2));sp.updateMatrixWorld()}}}")

VARIANTS = {'1': V1, '2': V2, '3': V3}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--variant', required=True, choices=sorted(VARIANTS))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest(), 'variant', a.variant)
    sp = stationpoke()
    hits = [x for x in (sp.A_DOOR, sp.B_DOOR) if x in t]
    if len(hits) != 1 or t.count(hits[0]) != 1:
        sys.exit('anchor: the original back door x%d, stationpoke\'s back door x%d (exactly one of them, once)' % (t.count(sp.A_DOOR), t.count(sp.B_DOOR)))
    print('anchor:', "stationpoke's back door" if hits[0] == sp.B_DOOR else 'the original back door')
    out = t.replace(hits[0], VARIANTS[a.variant])
    if a.check:
        print('check ok')
        return
    if not a.out:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.out)
    if o == MAIN_DIR or o.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under %s: give -o with another path' % MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(out)
    print('wrote', o, 'md5', hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

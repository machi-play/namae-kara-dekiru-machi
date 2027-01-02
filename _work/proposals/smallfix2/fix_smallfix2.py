#!/usr/bin/env python3
"""[smallfix2] small fixes from the user's review of 12/30 (apply after stationclear/fix_stationclear.py):
  label    「灯」→ 灯台と町のあかり: in the morning and by day the town's lights are not on, so the label reads 灯台 only
  clock    the clock tower's card: the user's wording (first line and the three lines by time of day)
  chime    the clock tower's tap: the three rings of sound cut through the tower (「建物の中をこの円が貫通している」); instead each clock face glows softly three times, a halo standing just off the face
  beam     the lighthouse's tap at night was plain (「地味」): the beam goes twice round in 4 s (was once in 1.7 s), much brighter (.8, was .3), and ends in a larger flash
  exit     the station's way out to the platform has no door (「出口に扉がいらないかも」): an open doorway under the 出口 sign; the frame and the sign stay
usage: fix_smallfix2.py (--check | -o OUT) --src IN [--part label,clock,chime,beam,exit]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
P = {
 'label': [("lab0=h=>wfL&&/花畑/.test(h.e[3])?wfL:",
            "lab0=h=>/* [smallfix2] by day the town's lights are off: the lighthouse alone */h.e[3]==='灯台と町のあかり'&&(T.time==='朝'||T.time==='昼')?'灯台':wfL&&/花畑/.test(h.e[3])?wfL:")],
 'clock': [("l:['青い屋根に金のふちの時計をのせた、町の時計台です。',['noon','じつはこの針、あなたの町が生まれたときの時刻をさしたまま、ずっと町を見守っているのです。'],['tw','じつはこの長い針、あなたの町が生まれたときの「分」をさしているのです。'],['night','夜には文字盤と窓にあかりがともって、帰り道の目じるしになります。']]",
            "l:['青い屋根に金の時計をのせた、町の時計台です。',['noon','じつはこの時計、あなたの町が生まれたときの時刻をさしたまま、ずっと町を見守っているのです。'],['tw','長い針が指す時刻には、あなたの町が生まれた瞬間が隠されています。'],['night','夜には時計にあかりがともって、帰り道の目じるしになります。']]")],
 'chime': [("rxChime(F[0].parent===world?{getWorldPosition:v=>v.copy(F.reduce((s,f)=>s.add(f.getWorldPosition(rxV())),rxV()).multiplyScalar(1/F.length))}:F[0],.5,3,.55)}",
            "/* [smallfix2] the chime: each face glows softly three times (a halo 1.2 cm off the face, outward from the tower's middle), no rings through the tower */{const c=F.reduce((s,f)=>s.add(rxWP(f)),rxV()).multiplyScalar(1/F.length),bong=a=>.8*Math.max(...[0,.55,1.1].map(k=>Math.exp(-(((a-.25-k)/.2)**2))));"
            "F.forEach(f=>{const p=rxWP(f),d=p.clone().sub(c).setY(0);if(d.lengthSq()>1e-8)p.add(d.normalize().multiplyScalar(.012));f.geometry.computeBoundingSphere();rxGlow(world,p,'#ffe9b0',f.geometry.boundingSphere.radius*3,bong,1.9)})}}"),
           ("The bell's chime spreads from the top ([clockhour]) */", "The bell's chime: the faces glow three times ([clockhour], [smallfix2]) */")],
 'beam': [("s.renderOrder=4;s.position.copy(pv.position);pv.parent.add(s);return s})()),D=1.7;", "s.renderOrder=4;s.position.copy(pv.position);pv.parent.add(s);return s})()),D=4/* [smallfix2] twice round, slowly enough to follow */;"),
          ("rx(pv,'rotation','y',a<D?Math.PI*2*u*u*(3-2*u):0);const fl=Math.exp(-(((a-D)/.2)**2));sp.visible=fl>.01;sp.material.opacity=fl;sp.scale.setScalar(.45+1.2*fl);",
           "rx(pv,'rotation','y',a<D?Math.PI*4*u*u*(3-2*u):0);const fl=Math.exp(-(((a-D)/.25)**2));sp.visible=fl>.01;sp.material.opacity=fl;sp.scale.setScalar(.6+2.2*fl);"),
          ("(pv.userData.lbeam||[]).forEach(m=>rx(m,'material','opacity',.3*Math.sin(Math.PI*Math.min(1,a/(D+.5)))));", "(pv.userData.lbeam||[]).forEach(m=>rx(m,'material','opacity',.8*Math.sin(Math.PI*Math.min(1,a/(D+.5)))));"),
          ("/* 灯台: the light sweeps once round, quickly and smoothly, and flashes bright as it comes back */", "/* 灯台: the light sweeps twice round, smoothly, brighter than it stands, and flashes wide as it comes back ([smallfix2]) */")],
 'exit': [("{const DX=LBD[0],/* [stationclear] clear glass (the front doors'), turned to face the platform, over the opening into the hall */pane=(w,h,px,py,pz)=>{sfGlass('back door glass',w,h,px,py+h/2,pz).rotation.y=Math.PI};const OW=LBD[1],",
           "{const DX=LBD[0],/* [smallfix2] an open doorway: no leaves, no glass */OW=LBD[1],"),
          ("[-1,1].forEach(s=>{const cx=DX+s*OW/4,LW=OW/2,z=BZ-.006;pane(LW-.01,OH-.016,cx,FL+.008,z+.001);sB('back door leaf',.005,OH,.005,AL,cx-s*(LW/2-.0025),FL,z,AM,false);sB('back door leaf',.005,OH,.005,AL,cx+s*(LW/2-.0025),FL,z,AM,false);sB('back door leaf',LW-.01,.008,.005,AL,cx,FL,z,AM,false);sB('back door leaf',LW-.01,.008,.005,AL,cx,FL+OH-.008,z,AM,false)});/* the header: the door engine's cover over the frame, the sign on its face */",
           "/* the header: a box over the frame, the sign on its face */"),
          ("/* [stationdoor 2] the back door: an aluminium automatic sliding door (自動ドア, after rebuilt small stations): two full-height glass leaves meeting in the middle, no handles, the door engine's aluminium header, a yellow 「出口」 sign on it, a mat on the landing */",
           "/* [stationdoor 2, smallfix2] the way out to the platform: an open doorway in an aluminium frame, a header over it with a yellow 「出口」 sign, a mat on the landing */")],
}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--part', default=','.join(P))
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for k in a.part.split(','):
    for old, new in P[k]:
        if t.count(old) != 1:
            sys.exit('anchor %s x%d: %s' % (k, t.count(old), old[:50]))
        t = t.replace(old, new)
if a.check:
    print('ok', a.part); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

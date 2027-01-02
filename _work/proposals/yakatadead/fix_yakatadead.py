#!/usr/bin/env python3
"""[yakatadead] remove the 迫力ある屋形船 launch boat that can never be built (later 178).

Why it never runs (fireworks, one shell b):
    const NL = site && isW(site) ? FWlaunch(site) : null, ...
    if(NL) burst.userData.pad = NL.pad;
    else if(site){ const w = isW(site), pg = ...; if(w){ ...yakatabune + mortars + fireworker... } ... }
FWlaunch always returns an object (a water site picked by FWpick always has its pose in FWsel), so a water
site always takes the `if(NL)` branch.  In the `else if(site)` branch the site is therefore never water:
w === false, and the yakatabune with its mortar rack, deck plank and fireworker is dead code.
With it go what only it used: w itself (w?1:.7 -> .7, w?.046:.05 -> .05, if(!w) -> always, the boat's
along-the-water turn, pg.userData.w / rvStill), the pads' bobbing on userData.w (always false), and in
mkYB the defaults light=true/fx=false (only the dead call used them; the spectator boats always pass fx=true).

  python3 fix_yakatadead.py --check --src IN.html
  python3 fix_yakatadead.py --src IN.html -o OUT.html     (refuses to write into /home/user/name-town/)

Every replacement is exact-once.  The output renders identically (nothing that runs is changed).
"""
import argparse, hashlib, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')

# the dead block: from the land/water branch head up to (not including) the mortar-rack line
S = "else if(site){const w=isW(site),pg=new THREE.Group();if(w){"
E = "          if(!w)for(let k=0;k<6;k++)"
NEW_HEAD = "else if(site){const pg=new THREE.Group();/* on land: a low wooden stand under a rack of mortar tubes */\n          pg.add(new THREE.Mesh(TR(new THREE.BoxGeometry(.3,.05,.22),0,0,0),mat('#6b5a44')));\n"

EDITS = [
  # mkYB: only the spectator boats call it, always with fx on
  ("/* the yakatabune, as a function: the spectator boats (fx: their thin parts kept off each other's planes; light: only the first carries the lantern light) */const mkYB=(light=true,fx=false)=>{",
   "/* the yakatabune, as a function: the spectator boats (their thin parts kept off each other's planes; light: only the first carries the lantern light) */const mkYB=light=>{"),
  ("new THREE.BoxGeometry(cx1-cx0,fx?.037:.04,.006),(cx0+cx1)/2,dy+(fx?.0215:.02),sd*hw)",
   "new THREE.BoxGeometry(cx1-cx0,.037,.006),(cx0+cx1)/2,dy+.0215,sd*hw)"),
  ("new THREE.BoxGeometry(cx1-cx0+(fx?.024:.02),.014,fx?.012:.014)",
   "new THREE.BoxGeometry(cx1-cx0+.024,.014,.012)"),
  ("new THREE.BoxGeometry(fx?.012:.014,.014,hw*2-(fx?.012:0))",
   "new THREE.BoxGeometry(.012,.014,hw*2-.012)"),
  ("new THREE.BoxGeometry(.006,fx?.037:.04,hw*2-(fx?.006:0)),x,dy+(fx?.0215:.02),0)",
   "new THREE.BoxGeometry(.006,.037,hw*2-.006),x,dy+.0215,0)"),
  ("new THREE.BoxGeometry(RL-(fx&&sd>0?.016:0),.016,rw)",
   "new THREE.BoxGeometry(RL-(sd>0?.016:0),.016,rw)"),
  ("g.translate(x+(fx?(x<0?.004:-.004):0),dy+ph+.005,0);",
   "g.translate(x+(x<0?.004:-.004),dy+ph+.005,0);"),
  ("mkYB(!k,true)", "mkYB(!k)"),
  # pads never bob: userData.w was false for every pad
  ("{userData:{f:fl,w:false},", "{userData:{f:fl},"),
  ("pad.userData.f.scale.setScalar(.75);if(pad.userData.w)pad.position.y=y0+Math.sin(t*.0018+ph*9)*.01}",
   "pad.userData.f.scale.setScalar(.75)}"),
  # the land rack: w is false
  ("          if(!w)for(let k=0;k<6;k++){const tx=-.15+(k%3)*.15,tz=(k<3?-1:1)*.06;pg.add(new THREE.Mesh(TR(new THREE.CylinderGeometry(.025,.025,.09,8),tx*(w?1:.7),w?.046:.05,tz),mat('#2b2a2e')))}",
   "          for(let k=0;k<6;k++){const tx=-.15+(k%3)*.15,tz=(k<3?-1:1)*.06;pg.add(new THREE.Mesh(TR(new THREE.CylinderGeometry(.025,.025,.09,8),tx*.7,.05,tz),mat('#2b2a2e')))}"),
  ("pg.position.set(sx,y0,sz);/* the boat lies along the water: its length runs into a neighbouring water cell (along a river, or out to sea) */{const wd=[[1,0,0],[-1,0,Math.PI],[0,1,-Math.PI/2],[0,-1,Math.PI/2]].filter(([a,b])=>{const n=C[site.i+a]?.[site.j+b];return n&&isW(n)});/* only a water cell inside the island: a neighbour past the edge would carry the bow out over the side */pg.rotation.y=w&&wd.length?wd[(site.i+site.j)%wd.length][2]:(site.i*.7+site.j*1.3)%3}world.add(pg);pg.userData.f=flash;pg.userData.w=w;if(w)pg.userData.rvStill=1;burst.userData.pad=pg}",
   "pg.position.set(sx,y0,sz);pg.rotation.y=(site.i*.7+site.j*1.3)%3;world.add(pg);pg.userData.f=flash;burst.userData.pad=pg}"),
]
BLOCK_SHA = 'f6fb0dd7620caa3ad16822e6a66b5c2b4d74ecf7b4ca71f6bb800d7660fe9192'


def block(t):
    assert t.count(S) == 1, 'start anchor x%d' % t.count(S)
    assert t.count(E) == 1, 'end anchor x%d' % t.count(E)
    i, j = t.index(S), t.index(E)
    assert i < j
    return i, j


def apply(t):
    i, j = block(t)
    sha = hashlib.sha256(t[i:j].encode('utf-8')).hexdigest()
    assert sha == BLOCK_SHA, 'the dead yakatabune block is not the expected one: ' + sha
    blk = t[i:j]
    assert 'mkYB()' in blk and 'fireworker' in blk and "else pg.add(new THREE.Mesh(TR(new THREE.BoxGeometry(.3,.05,.22)" in blk
    t = t[:i] + NEW_HEAD + t[j:]
    for o, n in EDITS:
        c = t.count(o)
        assert c == 1, 'anchor x%d: %s' % (c, o[:80])
        t = t.replace(o, n)
    i = t.index('const mkYB=')
    assert 'fx' not in t[i:t.index('const lanM=', i)], 'fx left in mkYB'
    for w in ('mkYB()', 'userData.w', 'fireworker', 'isW(site),pg'):
        assert w not in t, w
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    out = apply(t)
    if a.check:
        print('check ok: dead block + %d anchors, each exactly once; %d chars removed' % (len(EDITS), len(t) - len(out)))
        return
    if not a.o:
        sys.exit('give -o')
    o = os.path.realpath(a.o)
    if o == MAIN_DIR or o.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write into /home/user/name-town/: ' + a.o)
    open(a.o, 'w', encoding='utf-8').write(out)
    print('wrote', a.o, hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

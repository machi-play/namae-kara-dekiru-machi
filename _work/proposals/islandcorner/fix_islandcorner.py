#!/usr/bin/env python3
"""[islandcorner] the edge of a raised level (土地の段差の縁): the pale top band and the brown earth under it as one flush face.

Before: on a hill step (level 2 and up, not in 山あい) every plot's edge over lower ground got a "turf lip" (turfAt): a strip of
lawn colour (snow-grey in winter), .05 thick and .106 high, standing 3 cm out past the plot's earth face and 4 mm under its top,
"rolling over the edge". So the top band stood proud of the brown wall as a ledge (「段差」: the two parts not meeting in one face),
and at an outer corner each side's strip ran on only 1 cm round the corner, so the two strips left a 2 x 2 cm notch at the very
corner (the vertical seam) and overlapped inside it. The waterfall's pond cells had the same strip along their banks.
After (案1): no lip anywhere. The plot's own top slab (lawn / snow, .08) and its earth body (brown) are one box each per cell with the
same footprint, so the bank is one flat face, pale band over brown, and an outer corner is one box corner (as 山あい's terraces
already are). The pond banks are the pond ground's own sides (top band, then earth), also flush.
Also, where they are in the source (each exact-once when present):
  - [capflicker] (merge49): a notch's back wall beside a lower plot ran on to the lip's outer line (3.25 / 3.5 cm past the edge);
    with no lip it runs on to the bank's face instead: the wall 2.5 mm past the plot's edge, its coping 5 mm.
  - landing/fix_landing.py --tail earth (踊り場 案6): its edit of the lip's end is dropped with the lip; the earth fill's end already
    lies in the plane of the bank's face, so the bank reads as one with it.
  - the tunnel headwall's height no longer keeps clear of the lip's levels (dh-.11), which no longer exist.

usage: fix_islandcorner.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html; never writes under it)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

LIP_HEAD = ("      /* turf rolls over the edge of a hill step: one lip along the whole bank (each piece meets the next end to end, set 2.5 mm along so the joint is off the cell's edge); against a stone wall's end it stops inside the wall, at a stair notch\n"
            "         at the notch's edge; elsewhere it runs on a centimetre, round the corner */\n"
            "      [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(!turfAt(c,a,b))return;const en=s=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return NT&&NT[0]===(a?0:s)&&NT[1]===(a?s:0)")
LIP_MID = ("?-NOTD-.004/* [lookoutway] (later_list 283) its own stair notch on that side: the lip stops inside the notch's back wall instead of running on over the notch */:")
LIP_MID_EARTH = ("?(eTail(c,a+b)?-.008:-NOTD-.004)/* [lookoutway] (later_list 283) its own stair notch on that side: the lip stops inside the notch's back wall instead of running on over the notch; "
                 "where the notch is filled with the plot's ground beyond the porch (eTail) it runs on along that to 1 mm behind the landing's face */:")
LIP_TAIL = ("!m?.01:turfAt(m,a,b)&&Math.abs(topY(m)-ty)<.005?s*.0025:nbOf(m,a,b)?0:wallAt(m,a,b)?-.0015:.01},e0=en(-1),e1=en(1),tl=1+e0+e1,ts=(e1-e0)/2;\n"
            "        box(a?.05:tl,.106,a?tl:.05,x0+a*.505+(a?0:ts),ty-.11,z0+b*.505+(a?ts:0),mix(cc,'#3f6b35',.18),GO(c),0,false)});\n")
LIP_NEW = ("      /* [islandcorner] no lip over the edge of a hill step: the plot's top slab and its earth body share one footprint, so the bank is one flat face,\n"
           "         the lawn's (snow's) band over the earth, and an outer corner is one clean corner */\n")

REQ = [
    # turfAt is gone with the lip
    ("does not carry the strip on;\n       turfAt: a grass lip rolls over the edge of a hill step there (not over a stone wall, whose coping covers the edge, nor into a notch) */\n",
     "does not carry the strip on */\n"),
    (",\n      turfAt=(c,a,b)=>{const n=c&&C[c.i+a]?.[c.j+b];return !!n&&T.ter!=='山あい'&&c.e>=2&&!isW(c)&&!c.wet&&c.t!=='road'&&(c.t!=='plaza'||LG(c))&&topY(n)<=topY(c)-.1&&!nbOf(c,a,b)&&!wallAt(c,a,b)};\n",
     ";\n"),
    # the waterfall pond's banks
    ("        /* turf rolls over the terrace edge as on every hill step, broken only where the water cuts through */\n"
     "        if(T.ter!=='山あい'&&q.e>=2)[[1,0],[-1,0],[0,1],[0,-1]].forEach(([u,v])=>{const m=C[q.i+u]?.[q.j+v];if(!m||topY(m)>ty-.1)return;let k0=null;\n"
     "          for(let k=0;k<=M;k++){const i=u===1?M:u===-1?0:k,j=v===1?M:v===-1?0:k,dry=Hs[j*(M+1)+i]<.003&&k<M;if(dry&&k0===null)k0=k;if(!dry&&k0!==null){const s0=k0/M-.5-(k0?0:.01),s1=Math.min(.51,(k-(k===M?0:.5))/M-.5+(k===M?.01:0)),L2=s1-s0,mid=(s0+s1)/2;\n"
     "              box(u?.05:L2,.106,u?L2:.05,x0+u*.505+(u?0:mid),ty-.11,z0+v*.505+(u?mid:0),mix(capC(q),'#3f6b35',.18),GO(q),0,false);k0=null}}});\n",
     ""),
    # the tunnel headwall: the lip's levels are gone
    ("/* never level with the hill's soil top (dh-.08) or its turf lip (dh-.11): no shared planes */[dh-.08,dh-.11,dh-.08+.03,dh-.11+.03].forEach(",
     "/* never level with the hill's soil top (dh-.08): no shared planes */[dh-.08,dh-.08+.03].forEach("),
]

# present only on builds that carry another fix (count 0 or 1)
OPT = [
    ("capflicker",
     "/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: [capflicker] it runs on to the outer line of the plot's turf lip (3 cm past the edge), the wall 2.5 mm past it"
     " and its coping 2.5 mm past the wall's end (as it overhangs the wall's face), so the lip runs into the wall's back under the coping and no two ends lie in one plane;"
     " where the lower plot is lower than the street (no ground for the wall's foot) the coping stops 2.5 mm inside the edge and the wall 5 mm */"
     ",fl=s=>topY(C[c.i+(a?0:s)][c.j+(a?s:0)])>=tn-.03,e0=on(-1,NB)?-.0025:lo(-1)?(fl(-1)?.0325:-.005):.003,e1=on(1,NB)?.0025:lo(1)?(fl(1)?.0325:-.005):.003"
     ",f0=on(-1,NB)?.0025:lo(-1)?(fl(-1)?.035:-.0025):.006,f1=on(1,NB)?-.0025:lo(1)?(fl(1)?.035:-.0025):.006",
     "/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: [capflicker] [islandcorner] it runs on to the plane of the plot's bank (its edge), the wall 2.5 mm past it"
     " and its coping 2.5 mm past the wall's end (as it overhangs the wall's face), so the wall's end stands in line with the bank and no two ends lie in one plane;"
     " where the lower plot is lower than the street (no ground for the wall's foot) the coping stops 2.5 mm inside the edge and the wall 5 mm */"
     ",fl=s=>topY(C[c.i+(a?0:s)][c.j+(a?s:0)])>=tn-.03,e0=on(-1,NB)?-.0025:lo(-1)?(fl(-1)?.0025:-.005):.003,e1=on(1,NB)?.0025:lo(1)?(fl(1)?.0025:-.005):.003"
     ",f0=on(-1,NB)?.0025:lo(-1)?(fl(-1)?.005:-.0025):.006,f1=on(1,NB)?-.0025:lo(1)?(fl(1)?.005:-.0025):.006"),
    ("landing earth",
     "; the plot's turf lip on that side runs on along it to 1 mm behind the landing's face instead of stopping at the notch's back wall, so the bank reads as one, with no stone end */",
     ", so the bank reads as one, with no stone end */"),
]


def apply(t):
    log = []
    i = t.find(LIP_HEAD)
    if i < 0 or t.count(LIP_HEAD) != 1:
        sys.exit('lip: head x%d' % t.count(LIP_HEAD))
    for k, mid in (('main', LIP_MID), ('landing earth', LIP_MID_EARTH)):
        blk = LIP_HEAD + mid + LIP_TAIL
        if t.count(blk) == 1:
            t = t.replace(blk, LIP_NEW)
            log.append('lip (%s form)' % k)
            break
    else:
        sys.exit('lip: block in neither known form')
    for a, b in REQ:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:90]))
        t = t.replace(a, b)
    log.append('turfAt, pond lip, tunnel levels')
    for k, a, b in OPT:
        n = t.count(a)
        if n > 1:
            sys.exit('%s: anchor x%d' % (k, n))
        if n:
            t = t.replace(a, b)
            log.append(k)
    if 'turfAt' in t or '.106,a?tl:.05' in t:
        sys.exit('a lip is left')
    return t, log


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t, log = apply(open(a.src, encoding='utf8').read())
    if a.check:
        print('check ok:', ', '.join(log))
        sys.exit()
    nt = os.path.realpath('/home/user/name-town')
    if not a.o or os.path.realpath(a.o) == nt or os.path.realpath(a.o).startswith(nt + os.sep):
        sys.exit('refusing: give -o, never under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o, '|', ', '.join(log))

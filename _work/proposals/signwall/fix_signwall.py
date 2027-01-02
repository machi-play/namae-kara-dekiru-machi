#!/usr/bin/env python3
"""[signwall] two fixes, based on main 3ff60120 (exact-once anchors; nothing draws from the town's random stream).

Task 1  新しいビルの工事: the 工事中 sign sat on the thin front hoarding, right behind the shop podium, so from the street it is hidden
        and from above it shows only as a yellow sliver. The sign moves to a wall that faces the viewer; the hoarding itself stays
        (it closes the site off between the podium and the tower) as a plain white panel.
  --t1 0  unchanged
  --t1 1  足場の横断幕: the sign hung on the scaffold sheet at the top of the rising tower, facing the street over the podium,
          on a white backing board (after the banners and 工事看板 hung on Japanese building scaffolds)
  --t1 2  仮囲いの工事看板: the sign on the outer face of the side hoarding (仮囲い), toward its street end
          (after the 工事看板 hung on Japanese site hoardings)

Task 2  ハートの広場: at the heart's cleft the band's round flowering bush is bent through the cusp (bend() has no mitre for the hedge),
        so one bush is smeared into a flat-faced wedge and one flower's petals and centre into two long white bars and a yellow bar.
  --t2 0  unchanged
  --t2 1  the hedge runs stop short of the cleft on both sides (the stone band shows there, as at the heart's point)
  --t2 2  as 1, and one round flowering bush (玉仕立て, 10 cm), unbent, sits in the dip of the cleft, inside the stone band with 8 mm or more to spare

  python3 fix_signwall.py --t1 N --t2 M [--src index.html] -o OUT     write the patched app (never into /home/user/name-town/)
  python3 fix_signwall.py --check [--src index.html]                   verify every anchor occurs exactly once; writes nothing
"""
import argparse, os, sys

# ---- task 1: the newtown site sign ----
A1 = ("        /* hoarding on the street side with the site sign, workers, stacked rebar */\n"
      "        B(.6,.16,.015,'#f4f4f4',bx,.03,bz+.4);sign('工事中','#ffc93c','#1f1d2b',.24,.07,bx,.11,bz+.41);\n")
T1 = {
  1: ("        /* hoarding on the street side (behind the podium, closing the site off), workers, stacked rebar */\n"
      "        B(.6,.16,.015,'#f4f4f4',bx,.03,bz+.4);\n"
      "        /* [signwall] the site sign (工事中) hung on the scaffold sheet at the top of the rising tower, where it faces the street over the podium (after the banners on Japanese scaffolds):\n"
      "           a white backing board 2.5 mm off the sheet's face (bz+.248), the sign 2.5 mm in front of the board */\n"
      "        {const sy=.2+(nf-2)*fh+.11+fh*.9,sz=bz+.248;B(.33,.1,.004,'#f4f4f4',bx,sy-.05,sz+.0045);sign('工事中','#ffc93c','#1f1d2b',.32,.09,bx,sy,sz+.009)}\n"),
  2: ("        /* hoarding on the street side (behind the podium, closing the site off), workers, stacked rebar */\n"
      "        B(.6,.16,.015,'#f4f4f4',bx,.03,bz+.4);\n"
      "        /* [signwall] the site sign (工事中) on the outer face of the side hoarding (x .96, y .03-.13), toward its street end, 2.5 mm off the panel (after the 工事看板 on Japanese site hoardings) */\n"
      "        sign('工事中','#ffc93c','#1f1d2b',.3,.075,.9625,.08,-.2,Math.PI/2);\n"),
}

# ---- task 2: the heart's hedge band at the cleft ----
A2 = ("            const hi=P.map(p=>-(p.y-OZ)>.18*SC);let k0=0;for(let k=1;k<=P.length;k++){if(k===P.length||hi[k]!==hi[k0]){const sub=P.slice(k0,Math.min(P.length,k+1));if(sub.length>2){"
      "const sl=sub.reduce((s2,p,i)=>i?s2+p.distanceTo(sub[i-1]):0,0);const hm=hedgeM(sl,hi[k0]?.11:.1,.11,hi[k0],hi[k0]?'round':'box');"
      "const m=new THREE.Mesh(bend(winter?hwFit(hm.geometry,sl):hm.geometry.clone(),sub,.158),hm.material);m.castShadow=m.receiveShadow=true;g.add(m)}k0=k}}})}")
_runs = ("            /* [signwall] no bush is bent through the cusp at the cleft (it would be smeared across it): the rows stop 5 cm either side of the heart's axis there (kind 2: left out) */\n"
         "            const hi=P.map(p=>Math.abs(p.x)<.05&&p.y<OZ?2:-(p.y-OZ)>.18*SC?1:0);let k0=0;for(let k=1;k<=P.length;k++){if(k===P.length||hi[k]!==hi[k0]){const sub=P.slice(k0,Math.min(P.length,k+1)),up=hi[k0]===1;if(hi[k0]<2&&sub.length>2){"
         "const sl=sub.reduce((s2,p,i)=>i?s2+p.distanceTo(sub[i-1]):0,0);const hm=hedgeM(sl,up?.11:.1,.11,up,up?'round':'box');"
         "const m=new THREE.Mesh(bend(winter?hwFit(hm.geometry,sl):hm.geometry.clone(),sub,.158),hm.material);m.castShadow=m.receiveShadow=true;g.add(m)}k0=k}}})")
T2 = {
  1: _runs + "}",
  2: _runs + ";\n"
     "          /* [signwall] one round flowering bush (玉仕立て), unbent, in the dip of the cleft where the rows stop: 10 cm across, set 3 cm into the dip from the band's centre line,\n"
     "             where the band (15 cm wide, mitred at the axis) holds a circle of 7.5 cm radius 8 mm in from its edges, so the bush stays inside the stone on every side */\n"
     "          {const hm=hedgeM(.1,.1,.1,true,'round');hm.position.set(0,.158,-.3*SC+OZ-.03);g.add(hm)}}",
}

NAMEOK = os.path.realpath('/home/user/name-town')


def edits(t1, t2):
    out = []
    if t1:
        out.append((A1, T1[t1]))
    if t2:
        out.append((A2, T2[t2]))
    return out


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            sys.exit(f'anchor found {n} times (need 1): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index_orig.html'))
    ap.add_argument('-o', '--out')
    ap.add_argument('--t1', type=int, default=0, choices=[0, 1, 2])
    ap.add_argument('--t2', type=int, default=0, choices=[0, 1, 2])
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for name, anc in (('task1 newtown sign', A1), ('task2 heart hedge', A2)):
            print(f'{name}: anchor x{src.count(anc)}')
        bad = [x for x in (A1, A2) if src.count(x) != 1]
        for t1 in (0, 1, 2):
            for t2 in (0, 1, 2):
                apply(src, edits(t1, t2))
        print('OK' if not bad else 'FAIL')
        sys.exit(1 if bad else 0)
    if not a.out:
        sys.exit('give -o OUT')
    out = os.path.realpath(a.out)
    if out == NAMEOK or out.startswith(NAMEOK + os.sep):
        sys.exit('refusing to write into /home/user/name-town/ (main app)')
    res = apply(src, edits(a.t1, a.t2))
    open(out, 'w', encoding='utf-8').write(res)
    print(f'wrote {out} (t1={a.t1}, t2={a.t2}, {len(res)} chars)')


if __name__ == '__main__':
    main()

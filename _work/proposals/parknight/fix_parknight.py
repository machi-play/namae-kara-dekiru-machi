#!/usr/bin/env python3
"""[parknight] At night nobody goes into a park.

What was wrong: at night (T.time 夜) the town's walkers still used a park's footpath. One "visitor" was placed on the way up the footpath of each of the
first two landmarks when the town was made, and any walker passing a footpath's foot turned up it four times in ten and strolled about the grounds
(two to four stops, longer under a cherry). So a night town with 子どもが遊ぶ公園 had people walking round the dark park.
(児童公園, the small street-lot park, was already empty at night: its children and the parent on its bench are made by day only.)

What the fix does, at night only (morning, day and dusk are as they were):
  - the footpath of the landmark 'park' (子どもが遊ぶ公園) is marked shut. (見晴らし公園, 'lookout', has no footpath of the walkers' net: it faces its gate
    with no forecourt, faceOf gives d 0, so nobody walks into it at any hour and there is nothing to shut);
  - a walker at the foot of a shut footpath does not turn up it: it walks on along the pavement or over a crossing, as it does the other six times in ten;
  - the visitor that would have started on a shut footpath starts out of sight instead and comes into the streets the way anyone who has been away does
    (out of a front door, or fading in a few steps from a corner), so the town has as many people as before.
Other landmarks' footpaths (temple, castle, fountain square, zoo, ...) are left open.
No draw is added, removed or reordered: the visitor is made with the same draws, and the walker's draw for "turn up the footpath?" is still taken before the
footpath is refused. (After the first refusal the walkers' own stream goes on differently, as it does whenever a walker takes another way; it is read by nothing else.)
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_parknight.py --check --src IN  |  fix_parknight.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
REPL = [
    # a park's footpath is shut at night
    ("SG.push({p:al?[x+e,z]:[x,z+e],q:a.W(uc,a.fp),k:'l',c:r,lot:a})});",
     "SG.push({p:al?[x+e,z]:[x,z+e],q:a.W(uc,a.fp),k:'l',c:r,lot:a,/* [parknight] shut: nobody goes into a park at night */shut:night&&a.R.lm==='park'})});"),
    # the visitor of a shut footpath starts away
    ("WS.filter(s=>s.k==='l').slice(0,2).forEach(l=>{const o=dress();const w=add(l,l.len*.3,1,fig(o.coat?CW[Math.floor(R()*CW.length)]:CC[Math.floor(R()*CC.length)],.76+R()*.08,o),(.1275+R()*.0375)/1000);w.wide=o.hat||o.umb;});",
     "WS.filter(s=>s.k==='l').slice(0,2).forEach(l=>{const o=dress();const w=add(l,l.len*.3,1,fig(o.coat?CW[Math.floor(R()*CW.length)]:CC[Math.floor(R()*CC.length)],.76+R()*.08,o),(.1275+R()*.0375)/1000);w.wide=o.hat||o.umb;"
     "/* [parknight] (made with the same draws; where the footpath is shut it starts away, and comes back into the streets at a door or a corner as the others do) */if(l.shut){w.m='gone';w.g.visible=false;w.tin=0}});"),
    # nobody turns up a shut footpath
    ("const p0=o.filter(s=>s.k!=='x'&&(s.k!=='l'||!w.home&&R()<.4)),",
     "const p0=o.filter(s=>s.k!=='x'&&(s.k!=='l'||!w.home&&R()<.4&&!s.shut/* [parknight] (asked after the draw, so the draws are as they were) */)),"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    for old, new in REPL:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor found %d times (need 1): %s' % (n, old[:90]))
        t = t.replace(old, new)
    if a.check:
        print('ok: %d anchors, each found once' % len(REPL))
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()

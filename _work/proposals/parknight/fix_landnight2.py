#!/usr/bin/env python3
"""[landnight2] A proposal, in two variants: at night nobody goes into the library (図書館) or the building site (工事中のビル, the landmark 'newtown') either.
Goes on top of [parknight] and [landnight] (park, temple, castle, fountain square already shut at night).

How it is today, at night (T.time 夜): the walkers still turn up the footpath of the library and of the new district, and one "visitor" may start on it.
The library keeps its one fixed person, the reader on the round bench under the forecourt's tree. The building site keeps its four workers in helmets
(two by the hoarding, one slinger by the material yard, one on the rising tower's top floor), and the tower crane goes on carrying floor pieces from the
yard to the top floor every 30 seconds, all night, its cab lit.

--variant 1: the walkers only. The two footpaths are shut at night by the mark [parknight] reads ('library' and 'newtown' join the list [landnight] made).
  So, exactly as at the park: a walker at the foot of a shut footpath walks on along the pavement or over a crossing (its draw for "turn up the footpath?"
  is still taken first), and the visitor that would have started on it is made with the same draws but starts out of sight and comes into the streets at a
  front door or a corner. The town has as many people as before. The reader, the workers and the crane are as they are today.
--variant 2: variant 1, and at night the site is closed and the library's bench is empty:
  - the reader is not made (the bench and the tree stay; she held nothing);
  - the four workers are not made (they held nothing; the rebar, the stacked floor pieces and the hoarding stay);
  - the crane is parked: its cycle stands at its start, the jib over the yard, the hook drawn up and empty, the yard's stack whole, nothing on the top floor;
  - the crane's cab is dark (nobody is in it); the red light at the crane's top goes on blinking;
  - the two cards that say the crane is working (新しいビルの工事, タワークレーン) get a night line through the cards' own ['night', ...] rows.
  The figures are made with no draw of the town's random streams, so leaving them out moves no draw.
Morning, day and dusk are as they were in both variants. No draw is added, removed or reordered.
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_landnight2.py --variant 1|2 --check --src IN  |  fix_landnight2.py --variant 1|2 --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
WALK = [
    # the two footpaths are shut at night
    ("[landnight] nor up to the temple, the castle or the fountain square */shut:night&&['park','temple','castle','fountain'].includes(a.R.lm)})});",
     "[landnight] nor up to the temple, the castle or the fountain square; [landnight2] nor into the library or the building site */shut:night&&['park','temple','castle','fountain','library','newtown'].includes(a.R.lm)})});"),
]
CLOSED = [
    # the library's reader
    ("sitter(PX+.02,ST,PZ+.171,'#e2683c',.8,0,.047)}",
     "/* [landnight2] at night the bench is empty */if(!night)sitter(PX+.02,ST,PZ+.171,'#e2683c',.8,0,.047)}"),
    # the site's two slingers
    ("CV.men.forEach(([px,pz,top])=>{const w=person(",
     "/* [landnight2] at night the site is closed: no slingers */if(!night)CV.men.forEach(([px,pz,top])=>{const w=person("),
    # the two workers by the hoarding
    ("[[bx-.2,bz+.3],[bx-.08,bz+.33]].forEach(([px,pz])=>{const w=person(",
     "/* [landnight2] nor the two workers by the hoarding */if(!night)[[bx-.2,bz+.3],[bx-.08,bz+.33]].forEach(([px,pz])=>{const w=person("),
    # the crane is parked
    ("anim.push(t=>{const s=t/1000,c=((s%CT)+CT)%CT,",
     "anim.push(t=>{const s=/* [landnight2] at night the crane is parked at the cycle's start: the jib over the yard, the hook up and empty, the stack whole */night?0:t/1000,c=((s%CT)+CT)%CT,"),
    # its cab is dark
    ("put([bxg(w-.006,.04,d-.006,x,.098,z)],lit?mat(winLit,emis):mat('#3c4852',{roughness:.35}))}",
     "put([bxg(w-.006,.04,d-.006,x,.098,z)],lit&&!night/* [landnight2] at night nobody is in the cab: its glass is dark */?mat(winLit,emis):mat('#3c4852',{roughness:.35}))}"),
    # the cards that say the crane is working
    ("newtown:{t:'新しいビルの工事',l:['この町は、まだまだ大きくなっているところ。','タワークレーンが資材をつり上げてはそっと下ろし、休まず工事をつづけています。']},",
     "newtown:{t:'新しいビルの工事',l:['この町は、まだまだ大きくなっているところ。',['!night','タワークレーンが資材をつり上げてはそっと下ろし、休まず工事をつづけています。'],/* [landnight2] */['night','夜は工事もお休み。タワークレーンも止まって、朝を待っています。']]},"),
    ("crane:{t:'タワークレーン',l:['工事中のビルの上に立つ、タワークレーンです。','床の板をひとつずつつり上げては、いちばん上の階へそっと下ろしています。']},",
     "crane:{t:'タワークレーン',l:['工事中のビルの上に立つ、タワークレーンです。',['!night','床の板をひとつずつつり上げては、いちばん上の階へそっと下ろしています。'],/* [landnight2] */['night','夜のあいだは止まっていて、てっぺんの赤いあかりだけが、ついたり消えたりしています。']]},"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', required=True, choices=['1', '2'])
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    repl = WALK + (CLOSED if a.variant == '2' else [])
    t = open(a.src, encoding='utf8').read()
    for old, new in repl:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor found %d times (need 1): %s' % (n, old[:90]))
        t = t.replace(old, new)
    if a.check:
        print('ok: variant %s, %d anchors, each found once' % (a.variant, len(repl)))
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()

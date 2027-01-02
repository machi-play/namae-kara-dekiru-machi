#!/usr/bin/env python3
# [merge49 copy] = ../trackends/fix_trackends.py.bak1 (the 案1 version decided 12/23, as it was before the trackends agent began a bridge redesign at 14:16 on 12/27); unchanged
"""fix_trackends.py: every station line's ends go somewhere believable.

Rule: each end of a station's track either
  (a) enters a tunnel portal in a hill (kept as it is),
  (b) stops at a buffer stop (車止め) just beyond the platform's end, at a terminus (kept: the plot's own stop, .2 past the platform), or
  (c) leaves the island the way the streets do: it runs on to the island's edge and is cut off there with it
      (on land as now; over water on a low plate-girder bridge on piers).
A line that had no way out (a buffer stop at both ends: the station beside a river or the sea that runs along the line)
now leaves on a low bridge over that water to the island's edge; the other side becomes the terminus (its stretch into town is taken up,
the cells left as plain ground, a street there an ordinary street again). The train runs in over the bridge, stops and runs back out.
Done after every random draw of the layout, so nothing else in the town moves.

  --variant 1   (案1: terminus + tunnel where there is high ground, else a bridge off the island; the only variant)
  --check       verify every anchor occurs exactly once in --src, write nothing
  --src IN -o OUT
"""
import argparse, hashlib, pathlib, sys

LAYOUT_A = "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
LAYOUT_B = ("/* [trackends] a station line with no way out (a buffer stop at both ends: the station stands beside a river or the sea running along its line) leaves the island on a low bridge "
            "over that water: from the side whose row runs on over plain ground (nothing on it but a tree) and then only water to the island's edge (the shorter, if both), the line runs on to the edge, "
            "the water cells on a plate-girder bridge on piers (c.railW); the other side becomes the terminus, its stretch into town taken up (left as plain ground, a street there an ordinary street). "
            "Here, after every random draw of the layout, so nothing else in the town changes */"
            "all.forEach(c=>{const RL=c.o?.k==='lm'&&c.o.ref.rail;if(!RL||RL.xw)return;RL.xw=1;if(RL.neg.end!=='buffer'||RL.pos.end!=='buffer')return;"
            "const ax=[Math.round(Math.cos(RL.r)),Math.round(-Math.sin(RL.r))],az=[Math.round(Math.sin(RL.r)),Math.round(Math.cos(RL.r))],st=all.filter(q=>q.o?.ref===c.o.ref),"
            "i0=Math.min(...st.map(q=>q.i)),j0=Math.min(...st.map(q=>q.j)),back=st.filter(q=>(q.i-i0-.5)*az[0]+(q.j-j0-.5)*az[1]<0),"
            "wet=q=>(q.t==='river'||q.t==='sea')&&!q.rail&&!q.o&&!q.fallc,"
            "dry=q=>(q.t==='grass'||q.t==='sand')&&q.e===c.e&&!q.rail&&!q.railCut&&(!q.o||q.o.k==='t')&&!q.use&&!q.fld&&!q.pond&&!q.wet&&!q.bsn&&!q.grv&&!q.fallc&&!q.tana&&!q.fore&&!q.fst&&!q.flw&&!q.lkp,"
            "way=(R,sg)=>{let p=R.cells.length?R.cells[R.cells.length-1]:back.reduce((m,q)=>sg*(q.i*ax[0]+q.j*ax[1])>sg*(m.i*ax[0]+m.j*ax[1])?q:m);const add=[];let w=0;"
            "for(;;){const q=C[p.i+sg*ax[0]]?.[p.j+sg*ax[1]];if(!q)return w?add:null;if(wet(q))w=1;else if(w||!dry(q))return null;add.push(q);p=q}},"
            "W=[[RL.neg,-1],[RL.pos,1]].map(([R,sg])=>({R,a:way(R,sg)})).filter(o=>o.a);if(!W.length)return;"
            "const o=W.reduce((m,v)=>v.R.cells.length+v.a.length<m.R.cells.length+m.a.length?v:m),T2=o.R===RL.neg?RL.pos:RL.neg;"
            "o.a.forEach(q=>{q.rail=1;if(q.t==='river'||q.t==='sea')q.railW=1;else{q.clear=true;q.o=null}o.R.cells.push(q)});o.R.end='edge';"
            "T2.cells.forEach(q=>{q.rail=0;q.railCut=1});T2.cut=(T2.cut||0)+T2.cells.length;T2.cells=[];T2.end='buffer'});"
            + LAYOUT_A)

RIVER_A = ("else if(c.t==='river'){/* a through plate-girder bridge: the girders stand beside the track above the deck instead of hanging below it, so the river runs clear under the deck */"
           "B(1,.03,.36,'#7d858f',lx,.01,TZ);[-1,1].forEach(e=>B(1,.085,.02,'#4f7da6',lx,.015,TZ+e*.185));track(x0,x1,.04)}")
RIVER_B = ("else if(c.t==='river'||c.railW){/* a through plate-girder bridge: the girders stand beside the track above the deck instead of hanging below it, so the river runs clear under the deck */"
           "B(1,.03,.36,'#7d858f',lx,.01,TZ);[-1,1].forEach(e=>B(1,.085,.02,'#4f7da6',lx,.015,TZ+e*.185));track(x0,x1,.04);"
           "/* [trackends] along the water to the island's edge: each span rests on a concrete pier in the middle of its cell, down into the bed, with the overhead line's mast on the pier just outside the girder (2 cm further out than on land, clear of it) */"
           "if(c.railW){B(.09,.36,.5,'#a8a398',lx,-.35,TZ);CY(.012,.014,.49,8,stl,lx,.01,TZ-.22,SM);add(new THREE.BoxGeometry(.012,.012,.28),stl,lx,.5,TZ-.09,SM);rod(lx,.43,TZ-.22,lx,.5,TZ-.1,.004,stl);RFmast(lx)}}")

REPS = {1: [(LAYOUT_A, LAYOUT_B), (RIVER_A, RIVER_B)]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, default=1, choices=sorted(REPS))
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = pathlib.Path(a.src).read_text(encoding='utf8')
    bad = [o[:70] for o, _ in REPS[a.variant] if t.count(o) != 1]
    for o, n in REPS[a.variant]:
        if t.count(n) and n != o:
            bad.append('already applied: ' + o[:50])
    print('src', a.src, 'md5', hashlib.md5(t.encode('utf8')).hexdigest())
    if bad:
        sys.exit('anchors not exactly once: ' + ' | '.join(bad))
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(REPS[a.variant]))
        return
    if not a.out:
        sys.exit('-o OUT needed')
    out = pathlib.Path(a.out).resolve()
    if str(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in REPS[a.variant]:
        t = t.replace(o, n)
    out.write_text(t, encoding='utf8')
    print('wrote', out)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""山あい: the mountain foot's retaining wall stops at a tunnel portal instead of standing up through its corner
(review: 神 5月, 「石垣がトンネルを突き抜けている」: at the portal's upper corner the end of the wall that runs along the street stuck out over the headwall).
What it was: since [mtroad] the wall beside a mountain cell follows the slope's edge. At a portal that edge climbs to the turf behind the headwall (up to 15 cm over the headwall's
top), and the wall and its coping ran on along the headwall's end to the hill's face, so their last 15 cm stood up over the portal's coping.
Now, where the street the wall stands on runs into a portal at the wall's end:
  the wall with its coping ends 1 mm inside the front of the portal's coping; there its coping's top is at most 3 mm under the portal coping's top (it slopes down to that
  over its last piece where the ground is higher);
  where the portal's top is one stone slab ([portaltop2], and fix_portaltop.py for the mountain's hills) the wall's coping ends at the slab's front, its top level with
  the slab's (where the slab stands over the ground there, the wall rises to it as a wing wall, .45 in 1), and the slab's end is carried 8 mm out to the wall coping's back, so the coping butts a slab end of its own
  width: the two in one line, no step and no slot of ground beside the slab;
  from there to the hill's face only the wall's body runs on, as an ordinary wall's does (its face runs into the mouth, 1 mm outside a walkway's lining), but low: under the
  portal's coping, and behind it just under the line of the turf that rises behind the headwall (4 mm), so nothing of it stands over the portal.
The mountain walls are drawn after the portals are built (they were drawn cell by cell, before some of them); walls of ordinary blocks are untouched.
Only the drawing changes: no random draw is added, removed or moved, the layout is as it was.
Applies after fix_mtroad.py.
usage: fix_mtportal.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_DEC = "yield;{const isRoad=q=>q&&(q.t==='road'||q.t==='bridge'),stone='#bdb5a8',cope='#9d958a';"
B_DEC = "const MTW=[];/* [mtportal] the mountain walls, drawn once every portal is built */" + A_DEC
A_RET = "return {D,oF,oB,lampO,crown,Hw,r,hs,oK,kM,endC:colF(oB,0,hs)}};"
B_RET = "return {D,oF,oB,lampO,crown,Hw,Ytop,r,hs,oK,kM,endC:colF(oB,0,hs)}};"
A_PUSH = "/* [tunnelwalk] with a walkway */wk:!!wk},info))};"
B_PUSH = "/* [tunnelwalk] with a walkway */wk:!!wk,/* [mtportal] */flat},info))};"
A_HEAD = "if(MT){const H=mtnEdge(c,a,b),n=H.length-1,SL=(u0,u1,w0,w1,p0,p1,t0,t1,col)=>{"
B_HEAD = "if(MT)MTW.push(()=>{const H=mtnEdge(c,a,b),nk=H.length-1,SL=(u0,u1,w0,w1,p0,p1,t0,t1,col)=>{"
A_LOOP = ("for(let k=0;k<n;k++){const u0=k/n-.5,u1=(k+1)/n-.5,z=k===n-1;SL(u0-(k?0:e0),u1+(z?e1:0),wi,wo,tn-.035,tn-.035,H[k]-.01,H[k+1]-.01,stone);"
          "SL(u0-(k?0:f0),u1+(z?f1:0),ci,co,H[k]-.03-ce,H[k+1]-.03-ce,H[k]+.01+ce,H[k+1]+.01+ce,cope)}}else{")
B_LOOP = ("/* [mtportal] gE: the ground's line along the edge; PO: the portal the street runs into at the stretch's first and last end; U: where the wall and its coping end, 1 mm inside the front of the portal's coping (at its front where the portal's top is a stone slab); "
          "pts, T: the pieces' ends (the lattice points between) and the ground there, at a portal at most 13 mm under its coping's top (at a slab the height that brings the wall coping's top level with the slab's; toward a slab that stands over the ground the wall rises to it as a wing wall, .45 in 1, never under the ground's line) */"
          "const gE=u=>{const t=(u+.5)*nk,k=Math.min(nk-1,Math.max(0,Math.floor(t)));return H[k]+(H[k+1]-H[k])*(t-k)},PO=[-1,1].map(s=>TUNP.find(p=>p.c===n&&p.a===(a?0:s)&&p.b===(a?s:0))),"
          "U=[-1,1].map((s,q)=>PO[q]?s*((PO[q].flat?.486:.487)-PO[q].D):s*.5),pts=[U[0]];for(let k=1;k<nk;k++){const u=k/nk-.5;if(u>U[0]+.01&&u<U[1]-.01)pts.push(u)}pts.push(U[1]);"
          "const T=pts.map((u,i)=>{const P=i?i===pts.length-1&&PO[1]:PO[0];return P?P.flat?tn+P.Hw+.018-ce:Math.min(gE(u),tn+P.Hw+.015-ce):Math.max(gE(u),...PO.map((Q,q)=>Q&&Q.flat?tn+Q.Hw+.018-ce-.45*Math.abs(u-U[q]):0))});RVT=1;"
          "for(let i=0;i+1<pts.length;i++){const x=i||PO[0]?0:1,z=i+2<pts.length||PO[1]?0:1;SL(pts[i]-x*e0,pts[i+1]+z*e1,wi,wo,tn-.035,tn-.035,T[i]-.01,T[i+1]-.01,stone);"
          "SL(pts[i]-x*f0,pts[i+1]+z*f1,ci,co,T[i]-.03-ce,T[i+1]-.03-ce,T[i]+.01+ce,T[i+1]+.01+ce,cope)}"
          "/* beside the portal the wall's body alone runs on to 3 mm past the hill's face: under the portal's coping (to 2 mm inside its back), then 4 mm under the turf that rises behind it (level under a coping that runs back into the hill); never over the ground's line */"
          "[-1,1].forEach((s,q)=>{const P=PO[q];if(!P)return;const ub=s*(.573-P.D),ue=s*(.5+(q?e1:e0)),yc=tn+P.Hw-.012,yt=tn+P.Hw+.028,lo=(u,y)=>Math.min(gE(u)-.01,y),"
          "seg=(u0,y0,u1,y1,w0,w1,p,col)=>s>0?SL(u0,u1,w0,w1,p,p,y0,y1,col):SL(u1,u0,w0,w1,p,p,y1,y0,col);"
          "/* beside a stone slab the slab itself is carried out to the wall coping's back (8 mm, in the slab's stone, from its front to its back in the hill), so the coping runs into a slab end as wide as it is */"
          "if(P.flat){seg(U[q],lo(U[q],yc),ue,lo(ue,yc),wi,wo,tn-.035,stone);seg(U[q],yt,s*.512,yt,ci,.505,yc-.008,'#bdb6aa')}"
          "else{seg(U[q],lo(U[q],yc),ub,lo(ub,yc),wi,wo,tn-.035,stone);seg(ub,lo(ub,tn+P.Hw+.016),ue,lo(ue,tn+P.Ytop-.004),wi,wo,tn-.035,stone)}});RVT=0});else{")
A_RUN = "yield;RVT=1;LSTAIR.forEach(f=>{const {c,a,b}=f,o=f.o||0,n=C[c.i+a]?.[c.j+b];if(!n)return;"
B_RUN = "MTW.forEach(f=>f());" + A_RUN
PAIRS = [(A_DEC, B_DEC), (A_RET, B_RET), (A_PUSH, B_PUSH), (A_HEAD, B_HEAD), (A_LOOP, B_LOOP), (A_RUN, B_RUN)]

def patch(t):
    if '[mtportal]' in t:
        sys.exit('already applied')
    if '[mtroad]' not in t:
        sys.exit('refusing: apply fix_mtroad.py first')
    for a, b in PAIRS:
        n = t.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]}')
        t = t.replace(a, b)
    return t

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print('ok: %d anchors, each exactly once' % len(PAIRS)); return
    if not a.o:
        sys.exit('-o OUT needed')
    if os.path.realpath(a.o).startswith(MAIN + os.sep):
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)

if __name__ == '__main__':
    main()

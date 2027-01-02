#!/usr/bin/env python3
"""[later_rail] later_list 41+55, 28, 5, 69 and 70 (the railway, tunnel and level-crossing items left for later).

  python3 fix_later_rail.py [--part 41,28,5,69,70] [--variant 1] [--lead 3] [--arrow amber] [-o OUT] [--src index.html]   write the patched app (default OUT: the source, in place)
  python3 fix_later_rail.py --check [--part ...] [--src index.html]                       only verify that every anchor is found exactly once; writes nothing

  --part 41  (41+55) a level crossing never stands in a tunnel mouth: where the line meets a hill right behind a street it crosses, the hill's first
             cell is dug down to the line as a cutting (切通し) and the portal (with its headwall, name plate, overhead-line hangers) stands one cell
             further in. The crossing becomes an ordinary crossing (posts, barriers, pavements as at any other); the retaining wall that stood in the
             old mouth goes with the step it faced. No flight of steps (between levels, or from a door over a drop) lands on the line any more
             (it did in 6 of the 165 station towns, onto the track or a crossing). Affects 旅7・旅9・駅真6・山坂7・優駅3 (and any other town where it happens).
  --part 28  the line leaves the station toward the nearer way out: into a tunnel if one end meets a hill, else to the island's edge; when both
             ends reach the edge (or both a tunnel) the shorter run wins (it was the longer). The other end keeps its buffer stop at the plot.
  --part 5   a road tunnel's road markings follow the town's streets: the white dashed centre line (.3 long, .05 wide, one per cell, as on every
             street) runs on into the bore; no yellow centre line or white edge lines inside or in front of the portal.
  --part 69  a working train-direction indicator (列車進行方向指示器) under each warning post's lamps: the box keeps its size and place, its two arrows become
             lamps behind dark lenses; while the crossing warns, the arrow of the way the train runs (進行方向) lights, both if trains come both ways,
             all dark when idle; steady (not flashing), emissive like the red lamps so it glows at night. --arrow amber (default) or white.
  --part 70  the crossing warns only as long as it must: from --lead s (default 2.8) before the train's front reaches the road (it was: while the train
             was within 1.2 cells or would be within 6 s, on average 6.2 s before and up to 7 s after), gates start down .6 x lead after the warning starts and rise
             as soon as the last car has cleared; cars wait .7 s more for the arms; a car already past the stop line drives on; a car may follow one that is
             .62 into the cell beyond the crossing and still driving forward (was .95). A car also stops at the line when the train will reach the road
             before it could be off the track (about 2.9 s from the line) with .4 s to spare, even a moment before the alarm starts: so 2.8 (the chosen
             lead) keeps every car clear. Without that rule 2.8 is not safe by construction: the last car over the line needs about 2.91 s to be off
             the track and 1.74 s to be past its arm (the gates start down at 1.68 s), against at most about 2.87 s before the train's nose reaches it.
  (default: all five parts; 69 and 70 also add the train's half length, tHL, which both use)
  --variant  0 = the app unchanged (現在), 1 = the fix (default). The test page holds them behind window.__LRV / __LRT (lead s) / __LRW (white arrows).

Every old string is replaced exactly once. Parts 41 and 28 change the town plan of station towns (the line's cells); parts 5 and 69 draw nothing random;
70 changes only timing (no geometry).
"""
import argparse, os, sys

# ---- 28: which way the line leaves the station ----
A28 = ("let neg=run(-1),pos=run(1);/* a terminus: the line goes on one way only (into the tunnel if there is one, else the longer way); the other side ends at the station */"
       "if((neg.end==='tunnel')!==(pos.end==='tunnel')?pos.end==='tunnel':pos.cells.length>=neg.cells.length)neg={cells:[],end:'buffer'};else pos={cells:[],end:'buffer'};")
C28_OLD = "(neg.end==='tunnel')!==(pos.end==='tunnel')?pos.end==='tunnel':pos.cells.length>=neg.cells.length"
C28_NEW = "kn!==kp?kp>kn:kp?pos.cells.length<=neg.cells.length:pos.cells.length>=neg.cells.length"
def b28(page):
    cond = ("window.__LRV?(" + C28_NEW + "):(" + C28_OLD + ")") if page else C28_NEW
    return ("let neg=run(-1),pos=run(1);/* a terminus: the line goes on one way only, the nearer way out of town: into the tunnel if one end meets a hill, else out to the island's edge; "
            "when both ends get out (both to the edge, or both into a tunnel) the shorter run, so the line never takes the long way round; with neither, the longer run to its buffer stop. The other side ends at the station */"
            "{const rk=R=>R.end==='tunnel'?2:R.end==='edge'?1:0,kn=rk(neg),kp=rk(pos);if(" + cond + ")neg={cells:[],end:'buffer'};else pos={cells:[],end:'buffer'}}")

# ---- 41 (+55): the portal one cell back from a crossing ----
A41 = "    while(k&&R.cells[k-1].t==='river')k--;R.cells.slice(k).forEach(q=>{q.rail=0;q.railCut=1});R.cut=R.cells.length-k;R.cells=R.cells.slice(0,k);R.end='buffer'})});\n"
P41 = ("  /* nor a crossing in a tunnel mouth: where the line meets a hill right behind a street it crosses, the hill's first cell (plain lawn, nothing built into it, no other street at its sides) is dug\n"
       "     down to the line's level as a cutting (切通し) and the portal stands in the next cell of the hill, one cell back from the crossing; the house, tree or lamp on that cell goes, the higher ground\n"
       "     either side stays as a bank. So the crossing is an ordinary one and no retaining wall of the street stands in the mouth. Here too, after every random draw */\n"
       "  all.forEach(c=>{const RL=c.o?.k==='lm'&&c.o.ref.rail;if(!RL||RL.xt2)return;RL.xt2=1;const ax=[Math.round(Math.cos(RL.r)),Math.round(-Math.sin(RL.r))];[[RL.neg,-1],[RL.pos,1]].forEach(([R,sg])=>{const p=R.cells[R.cells.length-1];if(R.end!=='tunnel'||!p||p.t!=='road')return;\n"
       "    const at=(c,k)=>C[c.i+k*sg*ax[0]]?.[c.j+k*sg*ax[1]],q=at(p,1),q2=at(p,2),sd=q&&[[ax[1],ax[0]],[-ax[1],-ax[0]]].map(([a,b])=>C[q.i+a]?.[q.j+b]);\n"
       "    if(!q||!q2||q.t!=='grass'||q.o?.k==='lm'||q.pond||q.fld||q.grv||q.wet||q.bsn||q.fallc||isW(q2)||q2.e<=p.e||sd.some(n=>n&&(n.t==='road'||n.t==='bridge')))return;\n"
       "    q.e=p.e;q.o=null;q.clear=true;q.rail=1;R.cells.push(q)})});\n")
def b41(page):
    return A41 + (P41.replace("  all.forEach(c=>{const RL=", "  if(window.__LRV)all.forEach(c=>{const RL=", 1) if page else P41)

# ---- 5: road tunnel markings as on the town's streets ----
A5 = "      if(!rail){const o1=D+.14;[-1,1].forEach(s=>emit('#ece8dd',bx(s*.272-.0045,s*.272+.0045,-.003,.001,oB+.012,o1)));emit('#f2c84b',bx(-.006,.006,-.003,.001,oB+.012,D+.2))}"
N5 = ("      /* markings: the town's own white dashed centre line (a dash .3 long and .05 wide at the middle of every cell, standing .004 proud of the asphalt as on the streets) runs on into the bore:\n"
      "         the hill cell's dash, cut at the dead end's wall; through a hill each portal lays its half. No edge lines and no yellow line, so the street reads the same up to and inside the tunnel */\n"
      "      if(!rail){const a=thru?-.5:Math.max(-.65,oB+.012),b=-.35;if(b-a>.01)emit('#fbfaf5',bx(-.025,.025,-.003,.004,a,b))}")
def b5(page):
    return ("      if(!rail){if(!window.__LRV){const o1=D+.14;[-1,1].forEach(s=>emit('#ece8dd',bx(s*.272-.0045,s*.272+.0045,-.003,.001,oB+.012,o1)));emit('#f2c84b',bx(-.006,.006,-.003,.001,oB+.012,D+.2))}\n"
            "      else{const a=thru?-.5:Math.max(-.65,oB+.012),b=-.35;if(b-a>.01)emit('#fbfaf5',bx(-.025,.025,-.003,.004,a,b))}}") if page else N5

# ---- 41: no flight of steps lands on the line (a cutting's banks, a terrace beside the track) ----
A41s = "if(!nb.get(p)||!nb.get(q)||rd(c)||bld(n)||c.o?.k==='b')return;"
def b41s(page):
    return "if(!nb.get(p)||!nb.get(q)||rd(c)||bld(n)||c.o?.k==='b'" + ("||window.__LRV&&(c.rail||n.rail)" if page else "||c.rail||n.rail/* never onto the railway line */") + ")return;"
A41d = "const [a,b]=doorOf(c),n=C[c.i+a]?.[c.j+b];if(!n||isW(n)||n.t==='bridge'||n.bsn)return;"
def b41d(page):
    return "const [a,b]=doorOf(c),n=C[c.i+a]?.[c.j+b];if(!n||isW(n)||n.t==='bridge'||n.bsn" + ("||window.__LRV&&n.rail" if page else "||n.rail") + ")return;"


# ---- 69: a working train-direction indicator (列車進行方向指示器) under the lamps ----
A69a = ("G(new THREE.BoxGeometry(.08,.03,.014).translate(0,0,.018),K,hx,yb+.14);[1,-1].forEach(s=>{const a=new THREE.Shape();a.moveTo(.014,0);a.lineTo(.001,.009);a.lineTo(.001,.004);a.lineTo(-.014,.004);a.lineTo(-.014,-.004);a.lineTo(.001,-.004);a.lineTo(.001,-.009);a.lineTo(.014,0);\n"
        "    const gg=new THREE.ExtrudeGeometry(a,{depth:.0025,bevelEnabled:false});if(s<0)gg.rotateZ(Math.PI);gg.translate(s*.019,0,.025);G(gg,'#e9e4cf',hx,yb+.14)});")
ARROW = {'amber': '#ffa31a', 'white': '#fff4dc'}
def b69a(page, o):
    em = "(window.__LRW?'" + ARROW['white'] + "':'" + ARROW['amber'] + "')" if page else "'" + ARROW[o.get('arrow', 'amber')] + "'"
    lamp = ("/* the train-direction indicator (列車進行方向指示器) under the lamps: a black box with two arrow lamps behind dark lenses; while the crossing warns, the arrow of the way the train runs\n"
            "       (as seen by the road user facing this post: s is left/right on the face, f turns it round with the post) lights, both if trains come both ways; dark when the crossing is idle */\n"
            "  G(new THREE.BoxGeometry(.08,.03,.014).translate(0,0,.018),K,hx,yb+.14);[1,-1].forEach(s=>{const a=new THREE.Shape();a.moveTo(.014,0);a.lineTo(.001,.009);a.lineTo(.001,.004);a.lineTo(-.014,.004);a.lineTo(-.014,-.004);a.lineTo(.001,-.004);a.lineTo(.001,-.009);a.lineTo(.014,0);\n"
            "    const gg=new THREE.ExtrudeGeometry(a,{depth:.0025,bevelEnabled:false});if(s<0)gg.rotateZ(Math.PI);gg.translate(s*.019,0,.025);"
            "const am=add(U(gg,hx,yb+.14),new THREE.MeshStandardMaterial({color:'#3a3935',emissive:" + em + ",emissiveIntensity:0,roughness:.4}),0,0,0,{},false);am.userData.ar=s*f;am.userData.lx=lx;xg.push(am)});")
    if not page: return lamp
    return "if(!window.__LRV){" + A69a + "}else{" + lamp + "}"
A69b = "xg.forEach(o=>{const X=XC.find(q=>q.lx===o.userData.lx);if(o.isGroup){const cl=!!(X&&X.cl);o.rotation.z+=((cl?0:-o.userData.e*(o.userData.up||1.4))-o.rotation.z)*.08}else o.material.emissiveIntensity="
def b69b(page, o):
    return ("/* the indicators: while a crossing warns, the arrow of a way the train runs lights if, within the next 6 s, the train is on the crossing's road running that way (any of its cars\n"
            "               within .25 of the road's centre line); so a train standing out of sight or at the platform lights its arrow only once its run over the crossing is near, and it goes out as the last car clears */\n"
            "            {const P=[],hl=tHL+.25;for(let k=0;k<=31;k++)P.push(xAt(t+k*200));XC.forEach(X=>[-1,1].forEach(v=>{let on=false;if(X.w)for(let k=0;k<=30&&!on;k++)on=(P[k+1]-P[k])*v>1e-6&&Math.abs(P[k]-X.lx)<hl;X['a'+v]=on}))}\n"
            "            xg.forEach(o=>{const X=XC.find(q=>q.lx===o.userData.lx);if(o.isGroup){const cl=!!(X&&X.cl);o.rotation.z+=((cl?0:-o.userData.e*(o.userData.up||1.4))-o.rotation.z)*.08}else if(o.userData.ar)o.material.emissiveIntensity=X&&X['a'+o.userData.ar]?1.6:0;else o.material.emissiveIntensity=")

# ---- 70: a crossing warns only as long as it must ----
A70a = ("/* [xing2] the train waits 4 s out of sight before each run in, so a crossing near where it appears can warn and close first; each crossing warns while the train is on it or will be within 6 s,\n"
        "   its gates come down 3.5 s after the warning starts (before the train arrives), and road cars wait at the stop line while it warns (cell.xw) */")
N70a = ("/* [xing2] the train waits 4 s out of sight before each run in, so a crossing near where it appears can warn and close first. [later_rail 70] Each crossing warns from XL before the train's\n"
        "   front reaches its road (.3 from the crossing's centre line; the hidden wait counts only as far as it falls in those last XL) until the last car has cleared it, its gates start down XG\n"
        "   after the warning starts and rise as soon as the train has cleared; road cars wait at the stop line while it warns and for .7 s after (the arms going up) (cell.xw).\n"
        "   A car whose front is past the stop line drives on (it needs up to 2.9 s to be off the track, 1.7 s to be past its arm), so a car also stops at the line, alarm or not, when the train\n"
        "   will reach the road before it could be off the track with .4 s to spare (cell.xta: ms to the train's arrival); that is at most .8 s before the alarm starts */")
A70b = "XC.forEach(X=>{let w=false;for(let k=0;k<=30&&!w;k++)if(Math.abs(xAt(t+k*200)-X.lx)<1.2)w=true;if(w&&!X.w)X.t0=t;X.w=w;X.c.xw=w;X.cl=w&&t-X.t0>3500;X.c.xcl=X.cl});"
def n70b(L):
    return ("{const XL=" + L + ",XG=XL*.6,hz=tHL+.3;XC.forEach(X=>{let ta=1e9;for(let k=0;k*100<=XL+1000&&ta>1e8;k++)if(Math.abs(xAt(t+k*100)-X.lx)<hz)ta=k*100;const w=ta<=XL;if(w&&!X.w)X.t0=t;if(!w&&X.cl)X.tu=t;"
            "X.w=w;X.cl=w&&t-X.t0>XG;X.c.xw=w||t-(X.tu??-1e9)<700;X.c.xta=ta;X.c.xcl=X.cl})}")
def b70b(page, o):
    return ("if(window.__LRT)" + n70b("window.__LRT*1000") + "else " + A70b) if page else n70b(str(int(round(o.get('lead', 2.8) * 1000))))
A70c = "CARS.forEach((c,a)=>{const sg=c.seg;if(!c.rev&&!c.out&&!sg.kind&&sg.c.xcl&&(c.s<.5||blk[a]>=0))c.rev=1});"
def b70c(page, o):
    k = "(!window.__LRT&&c.s<.5||blk[a]>=0)" if page else "blk[a]>=0"
    return ("/* [later_rail 70] (gates start down only once every car that was past the stop line when the warning began is past its arm, so those drive on; only a car held on the crossing by one ahead backs off) */"
            if not page else "") + "CARS.forEach((c,a)=>{const sg=c.seg;if(!c.rev&&!c.out&&!sg.kind&&sg.c.xcl&&" + k + ")c.rev=1});"
A70s = "if(n.xw)return;"
def b70s(page, o):
    return ("if(n.xw||" + ("window.__LRT&&" if page else "") + "n.xta<(sg.len-c.s+.79)/.00034+400)return;" + ("" if page else
            "/* [later_rail 70] nor while the train will reach the road before this car (at its .00034 a ms) could be off the track (its centre .79 into the crossing) with .4 s to spare, alarm or not */"))
A70d = "(o.seg.c===n||o.seg.c===n2&&o.s<.95)"
def b70d(page, o):
    return "(o.seg.c===n||o.seg.c===n2&&o.s<(" + ("window.__LRT&&" if page else "") + "o.mv&&!o.rev?.62:.95))"
A70e = "CARS.forEach(c=>{const p=c.p;c.car.position.set(p.x,p.y,p.z);"
def b70e(page, o):
    return ("CARS.forEach(c=>{const p=c.p;" + ("" if page else "/* [later_rail 70] moving this frame: a car on the crossing may follow one that is .62 into the cell beyond and still driving (it will not stop short of .95) */")
            + "c.mv=Math.abs(p.x-c.car.position.x)+Math.abs(p.z-c.car.position.z)>1e-6;c.car.position.set(p.x,p.y,p.z);")

P1 = lambda f: (lambda page, o: f(page))
PARTS = {'41': [(A41, P1(b41)), (A41s, P1(b41s)), (A41d, P1(b41d))], '28': [(A28, P1(b28))], '5': [(A5, P1(b5))],
         '69': [(A69a, b69a), (A69b, b69b)],
         '70': [(A70a, lambda page, o: N70a), (A70b, b70b), (A70c, b70c), (A70s, b70s), (A70d, b70d), (A70e, b70e)]}
ALL = ['41', '28', '5', '69', '70']
# shared by 69 and 70: the train's half length
AHL = "R3.trainX=xAt;"
NHL = ("R3.trainX=xAt;/* the train's half length (nose to nose; its meshes are built along x about its centre) */"
       "const tHL=(()=>{const B=new THREE.Box3();tr.traverse(m=>{if(m.isMesh){m.geometry.computeBoundingBox();B.union(m.geometry.boundingBox)}});return Math.max(-B.min.x,B.max.x)})();")

def edits(parts=None, page=False, **o):
    parts = parts or ALL
    return [(a, f(page, o)) for k in parts for a, f in PARTS[k]] + ([(AHL, NHL)] if '69' in parts or '70' in parts else [])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=[0, 1])
    ap.add_argument('--part', default=','.join(ALL))
    ap.add_argument('--lead', type=float, default=2.8, help='part 70: seconds of warning before the train reaches a crossing (2.8, the chosen value: safe because cars also stop at the line when the train will arrive before they could clear)')
    ap.add_argument('--arrow', default='amber', choices=['amber', 'white'], help='part 69: colour of the lit arrows')
    a = ap.parse_args()
    parts = [p.strip() for p in a.part.split(',') if p.strip()]
    for p in parts:
        if p not in PARTS: sys.exit('unknown part ' + p)
    t = open(a.src, encoding='utf-8').read()
    ok = True
    for old, new in edits(parts, lead=a.lead, arrow=a.arrow):
        n = t.count(old)
        print(('ok ' if n == 1 else 'FAIL x%d ' % n) + old[:80].replace('\n', ' '))
        ok &= n == 1
    if a.check:
        sys.exit(0 if ok else 1)
    if not ok: sys.exit('anchors not found exactly once; nothing written')
    if a.variant == 1:
        for old, new in edits(parts, lead=a.lead, arrow=a.arrow): t = t.replace(old, new, 1)
    out = a.out or a.src
    open(out, 'w', encoding='utf-8').write(t)
    print('wrote', out, 'parts', ','.join(parts), 'variant', a.variant)

if __name__ == '__main__':
    main()

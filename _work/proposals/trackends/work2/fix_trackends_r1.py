#!/usr/bin/env python3
"""fix_trackends.py: every station line's ends go somewhere believable.

Rule: each end of a station's track either
  (a) enters a tunnel portal in a hill (kept as it is),
  (b) stops at a buffer stop (車止め) just beyond the platform's end, at a terminus (kept: the plot's own stop, .2 past the platform), or
  (c) leaves the island the way the streets do: it runs on to the island's edge and is cut off there with it
      (on land as now; over water on a low railway bridge).
A line that had no way out (a buffer stop at both ends: the station beside a river or the sea that runs along the line)
now leaves on a low bridge over that water to the island's edge; the other side becomes the terminus (its stretch into town is taken up,
the cells left as plain ground, a street there an ordinary street again). The train runs in over the bridge, stops and runs back out.
Done after every random draw of the layout, so nothing else in the town moves.

Every stretch of the line over water (this one, and a line crossing a river) is a real bridge: an abutment (橋台) against each bank, concrete
piers (橋脚) standing in the bed (each cell's end; mid-cell on a one-cell crossing; at the island's edge the last pier stands just inside it and the
bridge runs on, cut off with the island), and on them the spans; over the spans an open deck (bridge timbers on the steel, guard rails inside the
running rails). The overhead line's masts stand on the piers.
  --variant 1   案1a 上路プレートガーダー: two riveted plate girders (dark red) under the deck, stiffeners on the webs, a walkway with a handrail on the platform side
  --variant 2   案1b ポニーワーレントラス: a low through truss (grey) each side of the track, the deck between them on floor beams and stringers
Both: the train, cut off where it leaves the island (or enters a tunnel), shows no inside: where the cut opens a car, the car's own inner faces are
drawn as a plain, solid section in the car's own colour (darker), so the car reads as solid instead of hollow.
  --check       verify every anchor occurs exactly once in --src, write nothing
  --src IN -o OUT
"""
import argparse, hashlib, pathlib, sys

LAYOUT_A = "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
LAYOUT_B = ("/* [trackends] a station line with no way out (a buffer stop at both ends: the station stands beside a river or the sea running along its line) leaves the island on a low bridge "
            "over that water: from the side whose row runs on over plain ground (nothing on it but a tree) and then only water to the island's edge (the shorter, if both), the line runs on to the edge, "
            "the water cells on a bridge (c.railW); the other side becomes the terminus, its stretch into town taken up (left as plain ground, a street there an ordinary street). "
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

# the bridge: shared part (run, supports, abutments, piers, masts, open deck), then the spans of each variant
BR_HEAD = ("else if(c.t==='river'||c.railW){/* [trackends] a low railway bridge (after local lines' river bridges). A run of water cells along the line is built once, at its first cell: "
           "an abutment (橋台: a concrete seat and a backwall up to the deck) against each bank, concrete piers (橋脚: round-ended, a hammerhead cap; the cap reaches out under the mast) standing "
           "1 cm into the bed at each cell's end (mid-cell on a one-cell crossing), the last one 7 cm inside the island's edge where the bridge runs off the island (on beyond it, cut off with "
           "the island); a ring of foam where a pier meets a river; the spans on bearings over the supports; the overhead line's masts on the piers. Every water cell carries the open deck: "
           "bridge timbers on the steel (no ballast), the running rails, guard rails (護輪軌条) inside them */"
           "const k=R.cells.indexOf(c),wt=q=>!!q&&(q.t==='river'||!!q.railW);"
           "if(!wt(R.cells[k-1])){let e=k;while(wt(R.cells[e+1]))e++;"
           "const n=e-k+1,edge=e===R.cells.length-1&&R.end==='edge',xa=lx-sg*.5,X=u=>xa+sg*u,wl=WY-y,bd=-.18-y,SEAT=-.043,CON='#b8b3a8',riv=R.cells.slice(k,e+1).every(q=>q.t==='river'),"
           "S=[0];for(let q=1;q<n;q++)S.push(q);if(n===1&&!edge)S.push(.5);if(edge)S.push(n-.07);S.push(n);"
           "const abut=u=>{const s=u?-1:1;B(.1,SEAT-bd+.01,.52,CON,X(u+s*.05),bd-.01,TZ);B(.035,.04-SEAT,.44,CON,X(u+s*.0175),SEAT,TZ)},"
           "stad=(a,r)=>{const s=new THREE.Shape();s.absarc(0,a,r,0,Math.PI,false);s.absarc(0,-a,r,Math.PI,Math.PI*2,false);return s},"
           "mast=mx=>{CY(.012,.014,.5-SEAT,8,stl,mx,SEAT,MZ,SM);add(new THREE.BoxGeometry(.012,.012,TZ+.06-MZ),stl,mx,.5,(TZ+.05+MZ-.01)/2,SM);rod(mx,.43,MZ,mx,.5,TZ-.1,.004,stl);RFmast(mx)},"
           "pier=u=>{const h=SEAT-.016-bd+.01;add(new THREE.ExtrudeGeometry(stad(.115,.045),{depth:h,bevelEnabled:false,curveSegments:10}).rotateX(-Math.PI/2),CON,X(u),bd-.01,TZ);"
           "B(.12,.016,CW,CON,X(u),SEAT-.016,TZ+CZ);mast(X(u));"
           "if(riv){const o=stad(.115,.061);o.holes.push(stad(.115,.048));add(new THREE.ShapeGeometry(o,10).rotateX(-Math.PI/2),'#eef7f5',X(u),wl+.003,TZ,{},false)}};"
           "abut(0);if(!edge)abut(n);for(let i=1;i<S.length-1;i++)pier(S[i]);"
           "for(let i=0;i+1<S.length;i++){const cut=edge&&i+2===S.length,ua=S[i]+(i?.004:.035),ub=S[i+1]-(cut?0:i+2===S.length?.035:.004);"
           "[ua,...(cut?[]:[ub])].forEach(u=>BZ.forEach(z=>B(.03,.008,.035,'#45484d',X(u+(u===ua?1:-1)*.016),SEAT,z)));SPAN(ua,ub,cut,X)}}"
           "for(let q=0;q<20;q++)B(.024,.014,.28,'#5b4a3c',x0+.025+q*.05,.04,TZ,{},false);"
           "[-1,1].forEach(e=>{B(1,.012,.012,'#c3c7cd',lx,RBOT,TZ+e*.07,{metalness:.7,roughness:.3},false);B(1,.007,.01,'#8f939a',lx,.054,TZ+e*.045,{metalness:.6,roughness:.4},false)});DECK(lx)}")

V = {
    1: ("/* 案1a 上路プレートガーダー: two plate girders (web, flanges, a stiffener on the outer face about every 9 cm) under the timbers, dark red; on the platform side a walkway "
        "of steel grating on brackets with a handrail */"
        "const MZ=TZ-.22,CW=.5,CZ=0,BZ=[TZ-.085,TZ+.085],GR='#8c3b2e',"
        "SPAN=(ua,ub,cut,X)=>{const L=ub-ua,cx=X((ua+ub)/2),m=Math.max(1,Math.round(L/.09));BZ.forEach((z,j)=>{const e=j?1:-1;"
        "B(L,.063,.008,GR,cx,-.029,z);B(L,.006,.045,GR,cx,.034,z);B(L,.006,.04,GR,cx,-.035,z);"
        "for(let q=0;q<=m;q++)if(!cut||q<m)B(.005,.063,.012,GR,X(ua+.006+q*(L-.012)/m),-.029,z+e*.01,{},false)})},"
        "DECK=lx=>{B(1,.005,.06,'#7d848b',lx,.046,TZ+.175,{},false);for(let q=0;q<8;q++){const xq=lx-.5+.0625+q*.125;B(.01,.01,.1,GR,xq,.036,TZ+.155,{},false);B(.006,.085,.006,stl,xq,.051,TZ+.2,{},false)}"
        "[.095,.136].forEach(h=>B(1,.005,.005,stl,lx,h,TZ+.2,{},false))};"),
    2: ("/* 案1b ポニーワーレントラス: a low Warren truss with verticals each side of the track (chords, end posts, diagonals), grey; the timbers on two stringers over floor beams "
        "between the trusses' bottom chords; a stub past the last pier at the island's edge is the floor and the bottom chords only */"
        "const MZ=TZ-.25,CW=.52,CZ=-.02,BZ=[TZ-.2,TZ+.2],GR='#6e767f',"
        "mem=(xp,yp,xq,yq,z,w)=>{const L=Math.hypot(xq-xp,yq-yp);add(new THREE.BoxGeometry(L,w,w).rotateZ(Math.atan2(yq-yp,xq-xp)),GR,(xp+xq)/2,(yp+yq)/2,z)},"
        "SPAN=(ua,ub,cut,X)=>{const L=ub-ua,cx=X((ua+ub)/2),np=Math.max(2,Math.round(L/.17)),p=L/np,XB=i=>X(ua+i*p),XT=i=>X(ua+(i+.5)*p);"
        "[-1,1].forEach(e=>B(L,.055,.014,GR,cx,-.015,TZ+e*.07));"
        "BZ.forEach(z=>{B(L,.02,.02,GR,cx,-.035,z);if(cut)return;B(L-p,.018,.018,GR,X(ua+L/2),.097,z);"
        "for(let i=0;i<np;i++){mem(XB(i),-.025,XT(i),.106,z,.012);mem(XT(i),.106,XB(i+1),-.025,z,.0105)}for(let i=1;i<np;i++)B(.009,.131,.009,GR,XB(i),-.025,z)});"
        "for(let i=0;i<=np;i++)if(!cut||i===np>>1)B(.014,.02,.4,GR,XB(i)+(i===0?sg*.007:i===np?-sg*.007:0),-.035,TZ)},"
        "DECK=()=>{};"),
}

def reps(v):
    return [(LAYOUT_A, LAYOUT_B), (RIVER_A, BR_HEAD.replace("const k=R.cells.indexOf(c)", V[v] + "const k=R.cells.indexOf(c)", 1)), (TM_A, TM_B)]

TM_A = "const TM=(c,o)=>{const m=new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.45,clippingPlanes:CLP},o||{}));return q?tDark(m,TRU):m}"
TM_B = ("/* [trackends] where the train is cut off (the island's edge, a tunnel's bore) the cut opens the cars: seen from beyond it, a car's own inner faces would show, so the "
        "car looked hollow (its inside and the sky through it). Every material that is one-sided (all but the vestibules' insides) is drawn on both sides, and a face seen from its "
        "back is drawn as a plain, solid section: the part's own colour, darker (by daylight .45, at dusk .3, at night .2; the lit windows keep a little of their glow), "
        "unshaded, so the cut reads as the face of a solid car, not a hollow one; in a tunnel's dark it darkens with the rest */"
        "const TM=(c,o)=>{const m=new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.45,clippingPlanes:CLP,side:THREE.DoubleSide},o||{}));if(q)tDark(m,TRU);"
        "if(m.side===THREE.DoubleSide){const f=m.onBeforeCompile,ck=m.customProgramCacheKey;m.onBeforeCompile=(sh,r)=>{sh.fragmentShader=sh.fragmentShader.replace('#include <opaque_fragment>',"
        "`if(!gl_FrontFacing)outgoingLight=diffuseColor.rgb*${night?.2:lit?.3:.45}+totalEmissiveRadiance*.5;\\n#include <opaque_fragment>`);f.call(m,sh,r)};m.customProgramCacheKey=()=>ck.call(m)+'|cap'}return m}")

REPS = {v: reps(v) for v in V}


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

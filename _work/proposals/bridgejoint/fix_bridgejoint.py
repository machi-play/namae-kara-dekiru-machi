#!/usr/bin/env python3
"""[bridgejoint] the stone bridge (bridge2 variant 1, profile 1, as merged in main 2e6f44af) meets the banks without any part running into another.

  python3 fix_bridgejoint.py --src index.html -o OUT     write the patched app to OUT (both required; never writes in place unless OUT is the source)
  python3 fix_bridgejoint.py --check --src index.html    only verify that every anchor is found exactly once; writes nothing

What changes (the look stays the same; hidden overlaps go, every joint at the banks is a clear 1 mm or more, and the kerb's and newels' river-side faces move in 6 mm / 11 mm to just inside the cell's edge):
  - deck: under the footway its edge strips stop 1 mm short of the bank's pavement (the deck met the pavement's end on the same plane); the carriageway still meets the road
  - barrel: at the bridge's ends it stops 1 mm short of the abutment's inner face (it ran through the abutment and out of its top);
    its opening runs 1.2 mm outside the arch ring's extrados (the ring ran through the barrel's faces), and the ring's crown stays under the deck (it rose 9 mm into deck, footway and kerb)
  - wing walls: 1 mm short of the bank road's end (they met the bank's pavement and coping ends on the same plane); the comment above them says so
  - kerb and newels: river-side faces at .499 (they ran 5 / 10 mm into the bank's coping and the wing walls beside the bridge)
  - footway, kerb and rails stop 1 mm short of the newels; short pieces fill between newel and bank road (1 mm clear of both); under a newel the kerb rises to 1 mm under its foot
  - railing posts: in pieces between the rails (they ran through the handrail); a post next to a newel stops 1 mm short of it; balusters hidden inside a newel are not drawn
"""
import argparse, sys

E = []  # (old, new): each old string must occur exactly once in the source

E.append((
"""          /* the body under the deck, with its piers; it runs a hair into the banks at the bridge's ends (its end never shares the bank's face), and between two cells of the run the two bodies just meet */
          const ua=ends.includes(-1)?-.507:-.5,ub=ends.includes(1)?.507:.5;""",
"""          /* the body under the deck, with its piers; at the bridge's ends it stops 1 mm short of the abutment's inner face, and between two cells of the run the two bodies just meet */
          const ua=ends.includes(-1)?-.459:-.5,ub=ends.includes(1)?.459:.5;"""))

E.append((
"""            const a=.4,sp=WY-.03,bed=-.18,R=f(0)-.05-sp,A=[];A.push([ub,bed],[a,bed],[a,sp]);for(let m=1;m<24;m++){const t=Math.PI*m/24,u=a*Math.cos(t);A.push([u,sp+R*Math.sin(t)])}A.push([-a,sp],[-a,bed],[ua,bed]);
            slab(ua,ub,u=>f(u)-.014,A,.9,0,CV.body1,{},true,24);
            /* the arch ring (輪石) a little proud of both faces and a little inside the barrel's opening all round, so no face of it lies on the barrel's */
            {const sh=new THREE.Shape(),K=24;for(let m=0;m<=K;m++){const t=Math.PI*m/K,rr=1.12;m?sh.lineTo(a*rr*Math.cos(t),sp+(R+.045)*Math.sin(t)):sh.moveTo(a*rr*Math.cos(t),sp)}
              for(let m=K;m>=0;m--){const t=Math.PI*m/K;sh.lineTo(a*.985*Math.cos(t),sp+(R-.008)*Math.sin(t))}""",
"""            /* the arch ring (輪石) a little proud of both faces and a little inside the barrel's opening all round; its extrados (ex) stays under the deck at the crown,
               and the barrel's opening (op) runs 1.2 mm outside it, so ring and barrel never touch */
            const a=.4,sp=WY-.03,bed=-.18,R=f(0)-.05-sp,K=24,d=.0012,ex=[],op=[];for(let m=0;m<=K;m++){const t=Math.PI*m/K,u=a*1.12*Math.cos(t);ex.push([u,Math.min(sp+(R+.045)*Math.sin(t),f(u)-.0165)])}
            for(let m=1;m<K;m++){const [u0,y0]=ex[m-1],[u1,y1]=ex[m+1],l=Math.hypot(u1-u0,y1-y0);op.push([ex[m][0]+d*(y1-y0)/l,ex[m][1]-d*(u1-u0)/l])}
            slab(ua,ub,u=>f(u)-.014,[[ub,bed],[a,bed],[a,sp-d],[a*1.12+d,sp-d],...op,[-a*1.12-d,sp-d],[-a,sp-d],[-a,bed],[ua,bed]],.9,0,CV.body1,{},true,24);
            {const sh=new THREE.Shape();ex.forEach(([u,y],m)=>m?sh.lineTo(u,y):sh.moveTo(u,y));
              for(let m=K;m>=0;m--){const t=Math.PI*m/K;sh.lineTo(a*.985*Math.cos(t),sp+(R-.008)*Math.sin(t))}"""))

E.append((
"""          /* where the river also runs beside the approach, that cell's own revetment ends at the bridge: the abutment widens there into a short wing (翼壁) up past the coping, so the ends of the bank's wall and coping are closed off */""",
"""          /* where the river also runs beside the approach, that cell's own revetment ends at the bridge: the abutment widens there into a short wing (翼壁) up past the coping; it stops 1 mm short of the cell's edge, just in front of the ends of that cell's wall and coping (never on their plane) */"""))

E.append((
"""          ends.forEach(e=>[-1,1].forEach(s=>{const n=al?C[c.i+e]?.[c.j+s]:C[c.i-s]?.[c.j+e];if(n&&n.t==='river'){const [x,z]=P(e*.48,s*.5275);box(al?.04:.055,RY+.188,al?.055:.04,x,-.174,z,'#a8a196')}}));""",
"""          ends.forEach(e=>[-1,1].forEach(s=>{const n=al?C[c.i+e]?.[c.j+s]:C[c.i-s]?.[c.j+e];if(n&&n.t==='river'){const [x,z]=P(e*.4795,s*.5275);box(al?.039:.055,RY+.188,al?.055:.039,x,-.174,z,'#a8a196')}}));"""))

E.append((
"""          arc(-.5,.5,-.014,0,.82,0,wd,false);""",
"""          arc(-.5,.5,-.014,0,.738,0,wd,false);[-1,1].forEach(s=>arc(ends.includes(-1)?-.499:-.5,ends.includes(1)?.499:.5,-.014,0,.041,s*.3895,wd,false));/* the carriageway (1 mm inside the bank's pavements) meets the bank road; its edge strips under the footway stop 1 mm short of the pavement */"""))

E.append((
"""            /* the footway (as the streets' pavements: .13 wide, .035 high), running into the kerb at the deck's edge */
            const gw=CV.gw,ow=.5-gw;arc(-.499,.499,0,.035,ow-.37,s*(.37+ow)/2,CV.walk);
            /* 地覆: the kerb band at the very edge, from the top of the body to a little above the footway, its face on the river's side .005 proud of the cell's edge, so it runs into the end of the bank's coping beside the bridge instead of sharing that plane; at the bridge's ends it runs a hair into the bank */
            arc(ua===-.5?-.499:-.5035,ub===.5?.499:.5035,-.014,CV.gh,gw+.005,s*(.505-(gw+.005)/2),CV.kerb);
            /* the railing stands on the kerb: its posts start just inside it, below the kerb's top over the post's whole foot on the slope (never sunk into the deck), the rails run between them */
            const y0=CV.gh-.012,ro=s*(.5-gw/2),R=CV.rail;
            R.posts.forEach(u=>blk(R.pw,R.pw,u,ro,y0,R.top+.008,R.pc));
            R.rails.forEach(([a,b,w])=>arc(-.499,.499,a,b,w,ro,R.rc));
            if(R.bal)for(let k=0;k<R.bal.n;k++){const u=-.5+(k+.5)/R.bal.n;if(R.posts.some(q=>Math.abs(q-u)<R.pw))continue;blk(R.bal.w,R.bal.w,u,ro,y0,R.bal.h,R.bal.c||R.pc)}
            /* 親柱: the newel posts at both ends of the bridge, standing on the kerb and the footway */
            ends.forEach(e=>{const u=e*(.5-.045),N=CV.newel;blk(.08,.09,u,s*.465,-.01,N.h,N.c);if(N.cap)blk(.095,.1,u,s*.465,N.h,N.h+.02,N.cap);
              if(N.giboshi){const [x,z]=P(u,s*.465),y=f(u)+N.h;cyl(.022,.03,.03,10,x,y,z,N.giboshi);put(TR(SPH(.024,12,8),x,y+.05,z),N.giboshi);cone(.012,.03,10,x,y+.068,z,N.giboshi)}
              if(N.plate)blk(.05,.006,u,s*(.465-.045-.0025),.06,.11,N.plate);
              if(N.lamp&&s*e>0){/* a lamp on the newel, on the diagonal pair of corners */const [x,z]=P(u,s*.465),y=f(u)+N.h+(N.cap?.02:0);""",
"""            /* 親柱 (the newel posts at the bridge's ends) stand .415 to .495 from the cell's middle along the road and .42 to .499 across it (1 mm inside the cell's edge, clear of the bank's coping and wing walls beside the bridge);
               the footway's outer strip, the kerb and the rails run between the newels and stop 1 mm short of them (n0, n1), and short pieces (BK) fill between a newel and the bank road, 1 mm clear of both */
            const gw=CV.gw,ow=.5-gw,nI=.42,nO=.499,nC=s*(nI+nO)/2,n0=ends.includes(-1)?-.414:-.499,n1=ends.includes(1)?.414:.499,BK=ends.map(e=>e<0?[-.499,-.496]:[.496,.499]);
            /* the footway (as the streets' pavements: .13 wide, .035 high), running into the kerb at the deck's edge: its inner strip runs the cell's length 1 mm clear of the newels, its outer strip (under the newels' inner half) stops at them */
            arc(-.499,.499,0,.035,nI-.001-.37,s*(.37+nI-.001)/2,CV.walk);[[n0,n1],...BK].forEach(([u0,u1])=>arc(u0,u1,0,.035,ow-nI+.001,s*(nI-.001+ow)/2,CV.walk));
            /* 地覆: the kerb band at the very edge, from the top of the body to a little above the footway; under a newel it rises to 1 mm under the newel's foot */
            [[n0,n1],...BK].forEach(([u0,u1])=>arc(u0,u1,-.014,CV.gh,nO-ow,s*(ow+nO)/2,CV.kerb));
            ends.forEach(e=>{const u0=e<0?-.496:.414,u1=e<0?-.414:.496,nb=f(e*.455)-.011,bt=[];for(let m=16;m>=0;m--){const u=u0+(u1-u0)*m/16;bt.push([u,f(u)-.014])}slab(u0,u1,()=>nb,bt,nO-ow,s*(ow+nO)/2,CV.kerb)});
            /* the railing stands on the kerb: its posts start just inside it, below the kerb's top over the post's whole foot on the slope (never sunk into the deck), and stand in pieces between the rails, which run between the newels */
            const y0=CV.gh-.012,ro=s*(.5-gw/2),R=CV.rail;
            R.posts.forEach(u=>{const u0=Math.max(u-R.pw/2,n0),u1=Math.min(u+R.pw/2,n1),seg=(ya,yb,flat)=>slab(u0,u1,flat?()=>f(u)+yb:x=>f(x)+yb,[[u1,f(u1)+ya],[u0,f(u0)+ya]],R.pw,ro,R.pc,{},true,2);
              let lo=y0;R.rails.map(r=>r.slice(0,2)).sort((p,q)=>p[0]-q[0]).forEach(([a,b])=>{seg(lo,a);lo=b});seg(lo,R.top+.008,true)});
            R.rails.forEach(([a,b,w])=>arc(n0,n1,a,b,w,ro,R.rc));
            if(R.bal)for(let k=0;k<R.bal.n;k++){const u=-.5+(k+.5)/R.bal.n;if(u<n0||u>n1||R.posts.some(q=>Math.abs(q-u)<R.pw))continue;blk(R.bal.w,R.bal.w,u,ro,y0,R.bal.h,R.bal.c||R.pc)}
            /* 親柱, standing on the kerb and the footway */
            ends.forEach(e=>{const u=e*(.5-.045),N=CV.newel;blk(.08,nO-nI,u,nC,-.01,N.h,N.c);if(N.cap)blk(.095,nO-nI+.01,u,nC,N.h,N.h+.02,N.cap);
              if(N.giboshi){const [x,z]=P(u,nC),y=f(u)+N.h;cyl(.022,.03,.03,10,x,y,z,N.giboshi);put(TR(SPH(.024,12,8),x,y+.05,z),N.giboshi);cone(.012,.03,10,x,y+.068,z,N.giboshi)}
              if(N.plate)blk(.05,.006,u,s*(nI-.0025),.06,.11,N.plate);
              if(N.lamp&&s*e>0){/* a lamp on the newel, on the diagonal pair of corners */const [x,z]=P(u,nC),y=f(u)+N.h+(N.cap?.02:0);"""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True, help='the app to patch (e.g. a copy of main)')
    ap.add_argument('-o', dest='out', help='where to write the patched app (required unless --check)')
    ap.add_argument('--check', action='store_true', help='only verify the anchors; write nothing')
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    bad = [(i, h.count(o)) for i, (o, _) in enumerate(E) if h.count(o) != 1]
    for i, n in bad:
        print(f'anchor {i}: found {n} times (need exactly 1)', file=sys.stderr)
    if bad:
        sys.exit(1)
    if a.check:
        print(f'OK: all {len(E)} anchors found exactly once in {a.src}')
        return
    if not a.out:
        ap.error('-o OUT is required (nothing is written by default)')
    for o, n in E:
        h = h.replace(o, n)
    open(a.out, 'w', encoding='utf-8').write(h)
    print(f'wrote {a.out} ({len(E)} edits)')


if __name__ == '__main__':
    main()

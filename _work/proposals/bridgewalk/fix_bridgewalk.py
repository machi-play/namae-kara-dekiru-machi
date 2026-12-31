#!/usr/bin/env python3
"""[bridgewalk] 「橋は歩道を通れるようにしてほしい。ここ（親柱と欄干）を少し左側に寄せたら、場所が取れるはず」: on the road bridge the newel posts (親柱, .42 to .499 from the road's
axis) and the kerb with its railing (.44 to .499) stood on the line of the streets' pavements (.37 to .5), so the bridge's footway was 7 cm wide (5 cm at a newel) against the
pavements' 13 cm and the pavement ran into the newel. The carriageway stays as it is; the bridge's edge moves out by 6 cm (8 cm at the newels), past the cell's edge:
  footway   .37 to .44 (two strips, the outer one stopping at the newels)  ->  .37 to .5, one strip: the pavements' own line, width and height (.035). It ran from
            1 mm inside the cell's end to 1 mm inside the other, so a dark line 1 mm wide lay across it where it met the bank's pavement (「ここの段差をなくす」);
            it runs the cell's whole length now and butts the banks' pavements: one strip from street to street
  between two cells of a longer bridge (「ここの繋ぎもきれいに」) a line ran across the whole bridge at the cells' shared edge, for two reasons: the footway, the kerb and
            the rails each stopped 1 mm short of the edge (a gap 2 mm wide); and every part of a cell (deck, footway, kerb, rails, body) is a closed piece, so where
            two met, their end faces lay inside the bridge on one plane, edge on to the surface, and showed as a line one pixel wide in the faces' own shade.
            Now every part runs to the shared edge and is left open there (no end face), so the two cells' parts are one surface: same heights and lines (the
            deck's profile is one curve over the run), flat shading on both sides
  kerb      .44 to .499  ->  .5 to .559 (its 3 mm pieces between a newel and the bank: .5 to .58, the newel's width)      railing's axis  .47  ->  .53
  newels    .42 to .499  ->  .501 to .58 (their lamps, name plates and the kerb block under them move with them)
  arch body .9 wide, its ring .92  ->  1.02 and 1.04 (the kerb overhangs them as before)
  on the banks: the abutment's piece under the kerb (.45 to .5) and the wing wall (.5 to .555, only where the river turned beside the approach) are replaced by a footing
  under every newel (.5 to .58, from the river bed to just under the kerb); the bank's river wall and its coping beside a bridge's end start 1 mm past the newel (.581)
  instead of at the cell's edge (.5), and the coping's 2 cm on the land runs on to the pavement as before
  the two-person town's bridge (it comes down after the town): its parts are found from just outside its cells too, and its shadow on the water is 1.27 wide (1.15)
No random draw is added, removed or moved. People do not walk over bridges (their pavement runs are laid on street cells only); that is not changed here.
usage: fix_bridgewalk.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [  # the arch body and its ring
     ("[-a,bed],[ua,bed]],.9,0,CV.body1,{},true,24);", "[-a,bed],[ua,bed]],1.02/* [bridgewalk] .9: under the footway's full width */,0,CV.body1,{},true,24);"),
     ("{depth:.92,bevelEnabled:false,curveSegments:1}).translate(0,0,-.46);if(!al)g.rotateY(-Math.PI/2);g.translate(x0,0,z0);g.deleteAttribute('uv');put(g,CV.body2)}}",
      "{depth:1.04,bevelEnabled:false,curveSegments:1}).translate(0,0,-.52);if(!al)g.rotateY(-Math.PI/2);g.translate(x0,0,z0);g.deleteAttribute('uv');put(g,CV.body2)}}"),
     # a part's end at the shared edge of two cells of the run: no end face
     ("const g=new THREE.ExtrudeGeometry(sh,{depth:w,bevelEnabled:false,curveSegments:1}).translate(0,0,o-w/2);if(!al)g.rotateY(-Math.PI/2);g.translate(x0,0,z0);g.deleteAttribute('uv');put(g,col,opt,cast,true)},",
      "let g=new THREE.ExtrudeGeometry(sh,{depth:w,bevelEnabled:false,curveSegments:1}).translate(0,0,o-w/2);/* [bridgewalk] where the part ends at the edge it shares with the run's next cell (J) it has no end face: the next cell's part goes on from there, and two end faces inside the bridge, edge on to its surface, would show as a hairline across it */{const J=[u0,u1].filter(u=>Math.abs(u)===.5&&!ends.includes(Math.sign(u)));if(J.length){const p=g.attributes.position,K=[];for(let t=0;t<p.count;t+=3)if(!J.some(u=>p.getX(t)===u&&p.getX(t+1)===u&&p.getX(t+2)===u))for(let k=t;k<t+3;k++)K.push(p.getX(k),p.getY(k),p.getZ(k));g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(K,3))}}if(!al)g.rotateY(-Math.PI/2);g.translate(x0,0,z0);g.deleteAttribute('uv');put(g,col,opt,cast,true)},"),
     # the abutment: a footing under every newel instead of the piece under the old kerb and the wing wall
     ("""            /* outside the body it rises to just under the kerb */[-1,1].forEach(s=>{const [x,z]=P(e*.48,s*.475);box(al?.04:.05,.0055,al?.05:.04,x,top,z,'#a8a196')})});
          /* where the river also runs beside the approach, that cell's own revetment ends at the bridge: the abutment widens there into a short wing (翼壁) up past the coping; it stops 1 mm short of the cell's edge, just in front of the ends of that cell's wall and coping (never on their plane) */
          ends.forEach(e=>[-1,1].forEach(s=>{const n=al?C[c.i+e]?.[c.j+s]:C[c.i-s]?.[c.j+e];if(n&&n.t==='river'){const [x,z]=P(e*.4795,s*.5275);box(al?.039:.055,RY+.188,al?.055:.039,x,-.174,z,'#a8a196')}}));RVT=T.two?RVBR:1;""",
      """            /* [bridgewalk] beside the cell it goes on as the newel's footing (.5 to .58 across), from the river bed to just under the kerb; the footing stops 1 mm short of the cell's end, just in front of the end of the approach's own river wall and coping where the river turns beside it (never on their plane), and the bank's river wall beside the bridge starts 1 mm past it */[-1,1].forEach(s=>{const [x,z]=P(e*.4795,s*.54);box(al?.039:.08,top+.1795,al?.08:.039,x,-.174,z,'#a8a196')})});RVT=T.two?RVBR:1;"""),
     # the bridge's edge: footway, kerb, newels
     ("""            /* 親柱 (the newel posts at the bridge's ends) stand .415 to .495 from the cell's middle along the road and .42 to .499 across it (1 mm inside the cell's edge, clear of the bank's coping and wing walls beside the bridge);
               the footway's outer strip, the kerb and the rails run between the newels and stop 1 mm short of them (n0, n1), and short pieces (BK) fill between a newel and the bank road, 1 mm clear of both */
            const gw=CV.gw,ow=.5-gw,nI=.42,nO=.499,nC=s*(nI+nO)/2,n0=ends.includes(-1)?-.414:-.499,n1=ends.includes(1)?.414:.499,BK=ends.map(e=>e<0?[-.499,-.496]:[.496,.499]);
            /* the footway (as the streets' pavements: .13 wide, .035 high), running into the kerb at the deck's edge: its inner strip runs the cell's length 1 mm clear of the newels, its outer strip (under the newels' inner half) stops at them */
            arc(-.499,.499,0,.035,nI-.001-.37,s*(.37+nI-.001)/2,WK);[[n0,n1],...BK].forEach(([u0,u1])=>arc(u0,u1,0,.035,ow-nI+.001,s*(nI-.001+ow)/2,WK));
            /* 地覆: the kerb band at the very edge, from the top of the body to a little above the footway; under a newel it rises to 1 mm under the newel's foot */
            [[n0,n1],...BK].forEach(([u0,u1])=>arc(u0,u1,-.014,CV.gh,nO-ow,s*(ow+nO)/2,CV.kerb));""",
      """            /* [bridgewalk] the footway is the streets' pavement carried over the bridge: on its line (.37 to .5 from the road's axis: out to the cell's edge), .13 wide and .035 high, so the kerb, the railing and the newels stand outside the cell, over the river.
               親柱 (the newel posts at the bridge's ends) stand .415 to .495 from the cell's middle along the road and .501 to .58 across it (1 mm clear of the footway, on a footing of the abutment; the bank's river wall and coping start 1 mm past them);
               the kerb (.5 to .559) and the rails run between the newels and stop 1 mm short of them (n0, n1; at the shared edge of two cells of the run they run to it and meet the next cell's), and short pieces of kerb as wide as the newel (BK) fill between a newel and the bank, 1 mm clear of both */
            const gw=CV.gw,ow=.5,kO=ow+gw-.001,nI=.501,nO=.58,nC=s*(nI+nO)/2,n0=ends.includes(-1)?-.414:-.5,n1=ends.includes(1)?.414:.5,BK=ends.map(e=>e<0?[-.499,-.496]:[.496,.499]);
            /* the footway, running into the kerb at the deck's edge, the cell's whole length: it butts the banks' pavements (the same section, top and colour: one strip from street to street, no joint to see) and the next cell's footway */
            arc(-.5,.5,0,.035,ow-.37,s*(.37+ow)/2,WK);
            /* 地覆: the kerb band at the very edge, from the top of the body to a little above the footway; under a newel it is as wide as the newel and rises to 1 mm under the newel's foot */
            arc(n0,n1,-.014,CV.gh,kO-ow,s*(ow+kO)/2,CV.kerb);BK.forEach(([u0,u1])=>arc(u0,u1,-.014,CV.gh,nO-ow,s*(ow+nO)/2,CV.kerb));"""),
     ("const y0=CV.gh-.012,ro=s*(.5-gw/2),R=CV.rail;", "const y0=CV.gh-.012,ro=s*(ow+gw/2),R=CV.rail;"),
     # the banks' river wall and coping beside a bridge's end
     ("return !s?-1:s.t==='river'&&d&&isW(d)?1:!isW(s)&&d&&!isW(d)?2:0},",
      "return !s?-1:d&&d.t==='bridge'&&d.dir===(a?'i':'j')?3/* [bridgewalk] a bridge's end beside this bank: its newel stands at the corner, outside the bridge's cell (to .58); the wall and the coping start 1 mm past it, and the coping's 2 cm on the land run on to the street's pavement */:s.t==='river'&&d&&isW(d)?1:!isW(s)&&d&&!isW(d)?2:0},"),
     ("wE=k=>.5+(k<0?-.006:a?(k===1?.04:k===2?-.04:0):0),cE=k=>.5+(k<0?-.006:a?(k===1?.05:k===2?-.05:0):(k===1?-.02:k===2?.02:0)),",
      "wE=k=>.5+(k<0?-.006:k===3?-.081:a?(k===1?.04:k===2?-.04:0):0),cE=k=>.5+(k<0?-.006:k===3?-.081:a?(k===1?.05:k===2?-.05:0):(k===1?-.02:k===2?.02:0)),"),
     ("seg(-cE(km),cE(kp),.04,ty-.03,.07,.515,'#8e877c')})});", "seg(-cE(km),cE(kp),.04,ty-.03,.07,.515,'#8e877c');[km,kp].forEach((k,m)=>{if(k===3)seg(m?.419:-.5,m?.5:-.419,.04,ty-.03,.019,.4895,'#8e877c')})})});"),
     # the two-person town's bridge: its parts beside its cells belong to it too
     ("cellAt=(x,z)=>rvL.C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],runs=new Map(),",
      "cellAt=(x,z)=>rvL.C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],brAt=(x,z)=>[[0,0],[0,.1],[0,-.1],[.1,0],[-.1,0]].map(([a,b])=>cellAt(x+a,z+b)).find(q=>q?._br)/* [bridgewalk] the bridge's cell at a point, or just beside one: its kerb, railing and newels stand up to 8 cm outside its cells */,runs=new Map(),"),
     ("const b=it.bb,q=cellAt((b.min.x+b.max.x)/2,(b.min.z+b.max.z)/2);if(!q?._br)return;it.c.moved=1;", "const b=it.bb,q=brAt((b.min.x+b.max.x)/2,(b.min.z+b.max.z)/2);if(!q)return;it.c.moved=1;"),
     ("brW.forEach(o=>{const q=cellAt(o.position.x,o.position.z);if(!q?._br)return;wholes.add(o);", "brW.forEach(o=>{const q=brAt(o.position.x,o.position.z);if(!q)return;wholes.add(o);"),
     ("new THREE.PlaneGeometry(L+.3,1.15).rotateX(-Math.PI/2),sm);", "new THREE.PlaneGeometry(L+.3,1.27/* [bridgewalk] 1.15: the bridge is 12 cm wider */).rotateX(-Math.PI/2),sm);")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

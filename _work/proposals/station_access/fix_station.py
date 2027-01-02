#!/usr/bin/env python3
"""Station access fix for 名前からできるまち (駅: 駅舎とホームの間に階段がない / 駅舎から出られない / 駐輪場不要 / バス停が道路に接していない / 線路が町の線路とつながらない).

Usage:
  python3 fix_station.py <app.html> [--variant A|B] [--check] [-o OUT]
    --check   only verify that every anchor occurs exactly once (nothing is written)
    -o OUT    write the result to OUT (default: in place)
    --variant A (recommended): the bus stop stands on the street's pavement at the kerb; a station
                square (駅前広場) on the forecourt cell where the street is one cell away.
    --variant B: where the street is one cell away (and level), a station rotary (駅前ロータリー) on that
                cell; elsewhere the same as A.
Every `old` must occur exactly once in the target, otherwise the script aborts and writes nothing.
"""
import sys, hashlib

# ---------------------------------------------------------------- the line lines up with the station (layout)
L1 = ("if(k==='station'){let r=null;for(let d=1;d<=3&&r===null;d++)for(const [rr,cs] of sides(i,j,S,d).map(([dx,dz,cs])=>[dz===1?0:dx===1?Math.PI/2:dx===-1?-Math.PI/2:Math.PI,cs]))if(r===null&&cs.some(([a,b])=>C[a]?.[b]?.t==='road'))r=rr;",
      "if(k==='station'){let r=null;/* the line runs along the back of the side the station will face: the same choice as faceOf (a street at the site's own level with land between first, then one at its level, then any street), so the line beyond the plot always lines up with the station's own track */"
      "for(const lv of [1,0])for(const ld of [1,0])for(let d=1;d<=3&&r===null;d++)for(const [rr,dx,dz,cs] of sides(i,j,S,d).map(([dx,dz,cs])=>[dz===1?0:dx===1?Math.PI/2:dx===-1?-Math.PI/2:Math.PI,dx,dz,cs]))"
      "if(r===null&&cs.some(([a,b])=>C[a]?.[b]?.t==='road'&&(!lv||C[a][b].e===ez))&&(!ld||cs.every(([a,b])=>Array.from({length:d-1},(_,q)=>C[a-dx*(d-1-q)]?.[b-dz*(d-1-q)]).every(q=>q&&!isW(q)))))r=rr;")

# ---------------------------------------------------------------- no grass tufts growing through the ballast of the line's cells
L2 = ("else if(c.t==='grass'&&!c.o&&!c.pond&&!c.fallc&&!LSTAIR.some(",
      "else if(c.t==='grass'&&!c.o&&!c.pond&&!c.fallc&&!c.rail&&!LSTAIR.some(")

# ---------------------------------------------------------------- the 4 cm strip at the plot's edge: the line and its wires carried over to the next cell
R1 = ("[['neg',-1],['pos',1]].forEach(([key,sg])=>{const R=ext[key];",
      "[['neg',-1],['pos',1]].forEach(([key,sg])=>{const R=ext[key];"
      "if(R.cells.length||R.end==='tunnel'){/* the 4 cm strip between the plot's edge (.96) and the next cell: bed, ballast, rails and both wires carried across, so the line runs on unbroken */const gx=sg*.98;"
      "B(.04,.04,.36,'#9c968c',gx,0,TZ,{},false);B(.04,.006,.3,'#8a847a',gx,.04,TZ,{},false);[-1,1].forEach(e=>B(.04,.012,.012,'#c3c7cd',gx,.05,TZ+e*.07,{metalness:.7,roughness:.3},false));"
      "add(new THREE.BoxGeometry(.04,.004,.004),'#3b3f46',gx,.47,TZ,{},false);add(new THREE.BoxGeometry(.04,.003,.003),'#3b3f46',gx,.5,TZ-.02,{},false)}")

# ---------------------------------------------------------------- no line beyond the plot (no street to line up with): buffer stops, the train waits at the platform
R2 = ("/* overhead wires on masts along the far side */",
      "if(!ext)[-1,1].forEach(sg=>{/* no line beyond the plot: buffer stops at both ends, and the train waits at the platform instead of running in out of nothing */const bx=sg>0?.765:-.81;[-1,1].forEach(e=>{B(.024,.085,.024,'#d93a2e',bx,.035,TZ+e*.135)});B(.035,.04,.29,'#d93a2e',bx,.1,TZ);B(.045,.012,.3,'#ffffff',bx,.134,TZ,{},false)});\n"
      "        /* overhead wires on masts along the far side */")
R3 = ("const oN=ext?ext.neg.open:true,oP=ext?ext.pos.open:true",
      "const oN=ext?ext.neg.open:false,oP=ext?ext.pos.open:false")

R4 = ("const bx=xe-sg*.12;[-1,1].forEach(e=>{B(.03,.1,.03,'#d93a2e',bx,.04,TZ+e*.09)});B(.035,.04,.24,'#d93a2e',bx,.1,TZ);B(.037,.012,.244,'#ffffff',bx,.114,TZ,{},false)}",
      "const bx=xe-sg*.12;[-1,1].forEach(e=>{B(.024,.085,.024,'#d93a2e',bx,.035,TZ+e*.135)});B(.035,.04,.29,'#d93a2e',bx,.1,TZ);B(.045,.012,.3,'#ffffff',bx,.134,TZ,{},false)}")
# (the buffer stop's posts stood on the sleepers' ends with their tops flush with the beam's top, and the white cap was 1 mm wider than the beam:
#  coplanar faces. Posts now stand on the ballast outside the sleepers, sunk into the bed, tops hidden inside the beam; the cap overhangs 5 mm.)

# ---------------------------------------------------------------- the way from the station house to the platform
S1 = ("/* a ticket gate inside the door line, seen through the glass */for(let q=0;q<3;q++)B(.04,.06,.1,'#c9ced6',-.08+q*.08,.03,SZ+D/2-.06)}",
      "/* a ticket gate inside the door line, seen through the glass */for(let q=0;q<3;q++)B(.04,.06,.1,'#c9ced6',-.08+q*.08,.03,SZ+D/2-.06)\n"
      "          /* the way through to the platform (after small Japanese stations): a glazed door in the back wall; outside it a landing at the floor's level (the plinth's top) with an IC-card reader post (簡易改札機);"
      " from the landing three steps and, beside them, a gentle ramp (スロープ) up to the platform's deck, with handrails where they stand clear of the house and the platform */\n"
      "          {const BZ=SZ-D/2,FL=.07,PT=.14,pv='#d6d1c7',pv2='#cdc7bb',hr=x=>FL+Math.min(1,(x+.03)/.4)*(PT-FL);\n"
      "            add(new THREE.BoxGeometry(.14,.143,.006),lit?winLit:'#a9c6dc',-.15,FL+.0745,BZ-.004,lit?emis:{roughness:.15},false);B(.006,.15,.008,'#7d858f',-.15,FL,BZ-.008,{},false);B(.16,.012,.012,'#7d858f',-.15,FL+.15,BZ-.006,{},false);\n"
      "            B(.24,FL-.03,.06,pv,-.15,.03,.08);[0,1,2].forEach(q=>B(.24,(PT-FL)*(q+1)/3+FL-.03,.04,q%2?pv2:pv,-.15,.03,.03-q*.04));\n"
      "            {const s=new THREE.Shape([new THREE.Vector2(-.03,.03),new THREE.Vector2(.43,.03),new THREE.Vector2(.43,PT),new THREE.Vector2(.37,PT),new THREE.Vector2(-.03,FL)]);add(new THREE.ExtrudeGeometry(s,{depth:.18,bevelEnabled:false}),pv,0,0,-.07)}\n"
      "            [[-.262,.03,.0933],[-.262,-.05,PT]].forEach(([px,pz,py])=>rod(px,py,pz,px,py+.076,pz,.004,stl));rod(-.262,.1733,.03,-.262,.22,-.05,.004,stl);\n"
      "            [.02,.2,.4].forEach(px=>rod(px,hr(px),.1,px,hr(px)+.076,.1,.004,stl));rod(.02,hr(.02)+.08,.1,.37,PT+.08,.1,.004,stl);rod(.37,PT+.08,.1,.4,PT+.08,.1,.004,stl);\n"
      "            [.09,-.05].forEach(pz=>rod(.425,PT,pz,.425,PT+.076,pz,.004,stl));rod(.425,PT+.08,.09,.425,PT+.08,-.05,.004,stl);\n"
      "            B(.02,.07,.02,'#c9ced6',-.245,FL,.085);B(.026,.012,.026,stc,-.245,FL+.07,.085,{},false)}}")

# travellers on the platform: out of the way at the head of the steps and of the ramp
S2 = ("[[-.14,-.1,'#ff922b'],[.4,-.12,'#4dabf7']]",
      "[[-.6,-.2,'#ff922b'],[.4,-.21,'#4dabf7']]")

# ---------------------------------------------------------------- the forecourt (bicycle parking removed), the bus stop at the kerb, the square / rotary in front
OLD_FC = ("/* the forecourt: paving, a bus stop, a bicycle rack, lamps and travellers */B(.9,.012,.4,pave,0,.03,.72,{},false);B(.3,.035,.3,pave,0,0,.84,{},false);\n"
"        {CY(.006,.006,.22,6,'#9aa0a6',.4,.03,.78);add(new THREE.CylinderGeometry(.035,.035,.008,16).rotateX(Math.PI/2),'#2b6fff',.4,.25,.78,{},false);sign('バス','#2b6fff','#ffffff',.05,.03,.4,.25,.785);B(.12,.01,.04,'#7d858f',.48,.1,.8)}\n"
"        for(let q=0;q<5;q++){const bx=-.52+q*.06,bz=.66;[-1,1].forEach(s=>add(new THREE.TorusGeometry(.024,.004,6,14),'#2b2e36',bx,.055,bz+s*.032,{},false).rotation.y=Math.PI/2);rod(bx,.055,bz-.032,bx,.085,bz+.005,.003,['#e0453c','#3d78b0','#f2d13c','#9aa0a6','#3fbf7f'][q]);rod(bx,.085,bz+.005,bx,.055,bz+.032,.003,['#e0453c','#3d78b0','#f2d13c','#9aa0a6','#3fbf7f'][q])}B(.34,.008,.01,'#7d858f',-.4,.04,.62);\n")

FC_COMMON = (
"/* the forecourt: paving from the plinth out to the plot's edge, a gentle ramp up to the door's sill (the plinth's top: the station's floor), lamps and travellers */B(.9,.012,.47,pave,0,.03,.725,{},false);\n"
"        {const s=new THREE.Shape([new THREE.Vector2(.49,.042),new THREE.Vector2(.57,.042),new THREE.Vector2(.49,.07)]),e=new THREE.ExtrudeGeometry(s,{depth:.3,bevelEnabled:false});e.rotateY(-Math.PI/2);add(e,pave,.15,0,0,{},false)}\n"
"        /* the street in front: the bus stop stands on its pavement at the kerb, where a bus can pull in */\n"
"        {const fc=(lx,lz)=>{const dx=lx*Math.cos(face)+lz*Math.sin(face),dz=-lx*Math.sin(face)+lz*Math.cos(face);return C[Math.floor(x+dx+N/2)]?.[Math.floor(z+dz+N/2)]},row=k=>[-.5,.5].map(lx=>fc(lx,k+.5)),"
"rd=q=>q&&q.t==='road',lev=q=>q&&Math.abs(topY(q)-y)<.05,r1=row(1),r2=row(2);\n"
"          let zk=null,yk=0;if(r1.every(q=>rd(q)&&lev(q)))zk=1;else if(r1.every(q=>q&&q.fore)&&r2.every(rd)&&topY(r2[0])===topY(r2[1])){zk=2;yk=topY(r2[0])-y}\n"
"          const sq=zk===2&&r1.every(q=>!q.fst&&lev(q)),kerbRow=zk===1?r1:r2,\n"
"            stop=(bx,zp,yp)=>{CY(.006,.006,.23,6,'#9aa0a6',bx,yp,zp);add(new THREE.CylinderGeometry(.035,.035,.008,16).rotateX(Math.PI/2),'#2b6fff',bx,yp+.22,zp+.0095,{},false);sign('バス','#2b6fff','#ffffff',.05,.03,bx,yp+.22,zp+.0165)},\n"
"            bench=(bx,bz,yp)=>{B(.12,.01,.04,'#7d858f',bx,yp+.058,bz);[-.045,.045].forEach(o=>B(.01,.058,.03,'#7d858f',bx+o,yp,bz))},\n"
"            benchZ=(bx,bz,yp)=>{B(.04,.01,.12,'#7d858f',bx,yp+.058,bz);[-.045,.045].forEach(o=>B(.03,.058,.01,'#7d858f',bx,yp,bz+o))},\n"
"            wait=(px,pz,yp,c)=>{const p=person(px,pz,c,.75);if(p)p.position.y+=yp-.03};\n"
"          /* the 4 cm strip between the plot and the next cell, paved at the pavement's height */if(zk&&!sq)B(.9,.035,.04,pave,0,0,.98,{},false);\n"
"          if(zk&&!(sq&&SQ_ROT)){/* the stop on the near pavement (.13 deep, .035 high), clear of the street lamps (at a cell's corner) and of a crossroads' corners */const zp=zk+.1,yp=yk+.035,ob=[];\n"
"            kerbRow.forEach((q,s)=>{const cx=s?.5:-.5;if(q.dir==='x')ob.push(cx-.435,cx+.435);if(q.o&&q.o.k==='lamp'){const dx=WX(q.i)+.1-x,dz=WX(q.j)+.1-z,lx=dx*Math.cos(face)-dz*Math.sin(face),lz=dx*Math.sin(face)+dz*Math.cos(face);if(Math.abs(lz-zp)<.3)ob.push(lx)}});\n"
"            const bx=[.5,-.5,.3,-.3,.7,-.7].find(v=>ob.every(o=>o<v-.27||o>v+.08))??.5;stop(bx,zp,yp);bench(bx-.14,zk+.03,yp);wait(bx-.04,zk+.075,yp,'#f08c3a')}\n"
"          else if(!zk){/* no street found in front: the stop stays on the forecourt */stop(.4,.78,.042);bench(.26,.8,.042)}\n"
"          if(sq&&!SQ_ROT){/* the forecourt cell becomes a small station square (駅前広場): paved flush with the street's pavement, two raised beds with a tree each, benches facing the walk down the middle */\n"
"            B(2,.035,1.04,pave,0,0,1.48,{},false);[-1,1].forEach(s=>{B(.46,.03,.46,'#cfc6b6',s*.62,.035,1.5);B(.42,.029,.42,grass,s*.62,.04,1.5,{},false);tree(s*.62,1.5,.4);benchZ(s*.31,1.5,.035)})}\n"
"          if(sq&&SQ_ROT){/* the forecourt cell becomes a station rotary (駅前ロータリー): a U-shaped drive off the street (driveway crossings over its pavement), a bus bay and a taxi bay along the station's pavement,"
" a zebra crossing to the island in the middle, whose walk leads on to the street's pavement */\n"
"            const asp=winter?'#cdd3d8':'#74777d',kb='#dcdcd8',X0=.56,X1=.82,wedge=(x0,x1,z0,z1,ya,yb)=>{const s=new THREE.Shape([[z0,0],[z1,0],[z1,yb],[z0,ya]].filter(([u,v],k)=>k<2||v>0).map(([u,v])=>new THREE.Vector2(u,v))),e=new THREE.ExtrudeGeometry(s,{depth:x1-x0,bevelEnabled:false});e.rotateY(-Math.PI/2);add(e,asp,x1,0,0,{},false)};\n"
"            B(2,.035,.2,kb,0,0,1.06,{},false);[-1,1].forEach(s=>B(1-X1,.035,.84,kb,s*(1+X1)/2,0,1.58,{},false));B(2*X0,.035,.58,kb,0,0,1.71,{},false);\n"
"            B(2*X1,.02,.26,asp,0,0,1.29,{},false);[-1,1].forEach(s=>{const a=s<0?-X1:X0,b=s<0?-X0:X1;B(X1-X0,.02,.52,asp,(a+b)/2,0,1.68,{},false);wedge(a,b,1.94,2,.02,.035);wedge(a,b,2.13,2.18,.035,0)});\n"
"            for(let q=-2;q<=2;q++)B(.035,.003,.22,'#fbfaf5',q*.06,.02,1.29,{},false);\n"
"            [-1,1].forEach(s=>{B(.32,.015,.36,'#cfc6b6',s*.3,.035,1.71);B(.28,.015,.32,grass,s*.3,.04,1.71,{},false);tree(s*.3,1.71,.38)});\n"
"            stop(.45,1.13,.035);bench(.25,1.0,.035);wait(.36,1.08,.035,'#f08c3a');\n"
"            CY(.006,.006,.2,6,'#9aa0a6',-.45,.035,1.13);B(.09,.035,.006,'#2b2e36',-.45,.2,1.1405,{},false);sign('タクシー','#2b2e36','#ffd43b',.08,.03,-.45,.2175,1.1465);\n"
"            {const tx=cloneM('car_taxi');if(tx){tx.scale.setScalar(fitS('car_taxi',.36));tx.position.set(-.45,.032,1.29);tx.rotation.y=Math.PI/2;g.add(tx)}}\n"
"            {const bx=.45,bz=1.29;B(.5,.13,.15,'#f4f5f7',bx,.07,bz);B(.48,.012,.13,'#c9ced6',bx,.2,bz,{},false);B(.44,.045,.156,'#33404f',bx+.01,.135,bz,{},false);B(.508,.02,.156,stc,bx,.09,bz,{},false);B(.006,.06,.12,'#33404f',bx+.253,.13,bz,{},false);\n"
"              [-.15,.15].forEach(o=>[-1,1].forEach(e=>add(new THREE.CylinderGeometry(.025,.025,.02,12).rotateX(Math.PI/2),'#2b2e36',bx+o,.045,bz+e*.068,{},false)))}}}\n")

def fc_variant(v):
    return FC_COMMON.replace('SQ_ROT', 'true' if v == 'B' else 'false')

def edits(variant):
    return [('L1 line lines up with the station', *L1), ('L2 no tufts on the line', *L2),
            ('R1 strip at the plot edge', *R1), ('R2 buffers when no line beyond', *R2), ('R3 train waits when no line', *R3), ('R4 buffer stop without coplanar faces', *R4),
            ('S1 back door, landing, steps, ramp', *S1), ('S2 platform travellers', *S2),
            ('S3 forecourt / bike rack removed / bus stop at the kerb / square or rotary', OLD_FC, fc_variant(variant))]

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(1)
    path = a[0]; check = '--check' in a; variant = 'A'; out = path
    if '--variant' in a: variant = a[a.index('--variant') + 1].upper()
    if '-o' in a: out = a[a.index('-o') + 1]
    assert variant in ('A', 'B')
    t = open(path, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest(), 'variant', variant)
    bad = 0
    for name, old, new in edits(variant):
        n = t.count(old)
        print(('ok   ' if n == 1 else 'FAIL ') + name + ('' if n == 1 else '  (found %d)' % n))
        bad += n != 1
    if bad: print('aborted: %d anchor(s) not found exactly once; nothing written' % bad); sys.exit(2)
    if check: print('check only: all anchors found once'); return
    for name, old, new in edits(variant): t = t.replace(old, new, 1)
    for name, old, new in edits(variant):
        assert t.count(new) == 1, name
    open(out, 'w', encoding='utf-8').write(t)
    print('written', out, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())

if __name__ == '__main__': main()

#!/usr/bin/env python3
"""まちが出てくるとき（ぽよん）、地面や水の一部としてつくられたものは落ちてこず、はじめからそこにある (user 12/10)。
「落ちてくるのだけど、池の中の蓮とか階段とかは落ちてこずにもとからあるように」「車・人も落ちてこないでいい」

つくるときに印をつける（RVT）。大きさで見分けるのではなく、つくった場所で決める:
  RVT=1 で put() されたものは、まとめたメッシュの中でも三角形ごとに印 (userData.rvT) が残り、ぽよんで切り分けるときに
  印のある部分は動かない部品になる。丸ごとのメッシュ・グループは userData.rvStill。
  地面・水の一部: 段々の間の広い階段と石の袖壁 (LSTAIR)、擁壁沿いの階段・踊り場・手すり (玄関前・名所への階段)、
  名所の前庭の大階段 (fst) と袖壁、擁壁と笠石、橋 (桁・路面・縁石・欄干・橋脚)、トンネルの坑門 (額・灯りも)、地面の草、
  トンネルの夜の灯り (坑口の明かり・額の上の灯・路面の光だまり: 終わってから点くのではなく、坑門と一緒にはじめから。user 12/11「最初トンネルが降ってくるのをやめて」、全 variant)、
  池の蓮、沢飛び石、日本庭園の池の岸の雪見灯籠 (user 12/11)、桟橋、ボート、鯉、水の上の花火船。
  冬の松の雪 (松とは別にまとめてつくられる) は印 RVSN をつけ、その松と同じ足もと・同じ順番・同じ動き (育つ/落ちる) で動く (12/11 修正、全 variant)。
  人 (userData.person) と止まっている車 (userData.rvCar: 駐車場・駅前のタクシー) は、のっている建物や名所が着地しきってから
  その場でぽんと出る (0→少し大きく→元の大きさ, .28 秒)。動かないものにのっている人ははじめからいる。
variants:
  1 蓮はそのまま水面にある。道を走る車もはじめから走っている（参考: 箱庭・ジオラマで地面と一緒に据えてある水草や階段）
  2 1 と同じで、蓮だけは草花と同じく町がそろってからその場で育つ（参考: 植物が開く微速度撮影）
  3 1 と同じで、道を走る車は町がそろってから真ん中から順にぽんと出る（参考: ゲームの街で車が後から湧く演出）
  4 2 と 3 をあわせたもの: 蓮は育ち、道を走る車はぽんと出る（町がそろってから、どちらも真ん中から順に）
Exact-once (08ca と main 33ce のどちらにもあてられる). usage: fix_revealstill.py [--check] [--variant N] [--src FILE] -o OUT  (never writes the main file)"""
import argparse, sys

MAIN = '/home/user/name-town/index.html'


OPTS = ('lmground', 'lmbase', 'mtforest', 'signals', 'barricade')


LMG = ("\n    /* a landmark's own ground (the flat parts lying on its lot: lawn, paving and its joints, paths, the car park and its lines) stays: for the reveal only it is lifted out of\n       the landmark's group into the town as it stands, and put back in its place at the end */\n    const gnd=[],lmGround=o=>{o.children.map((c,i)=>[c,i]).filter(([c])=>{if(!c.isMesh||c.children.length)return false;const g=c.geometry;if(!g.boundingBox)g.computeBoundingBox();\n        const b=g.boundingBox.clone().applyMatrix4(o.matrix.clone().multiply(c.matrix)),[,g1]=gRange(b);return b.max.y<=g1+.07&&Math.max(b.max.x-b.min.x,b.max.z-b.min.z)>=.3})\n      .forEach(([c,i])=>{gnd.push([c,o,i,c.matrix.clone(),c.matrixAutoUpdate]);o.remove(c);c.matrixAutoUpdate=false;c.matrix.premultiply(o.matrix);W.add(c)})};")


def reps(v, still=(), live=False):
    """still: the optional parts (OPTS) to add; live (the comparison page only): every optional part is built in and each is switched on or off
    while the page runs, by window.__RVS (the town is rebuilt to apply it)"""
    grow = v in (2, 4)
    popc = v in (3, 4)
    still = set(OPTS) if live else set(still)
    on = lambda k, code, off='': code if not live else f'(RVS.{k}?{code}:{off or 0})'
    R = []
    A = lambda o, n: R.append((o, n))
    # ---- the tag
    A("let CAP=null,STEMF=false;",
      "let CAP=null,STEMF=false,RVT=0;/* RVT: what is being built now is part of the ground or the water for the reveal: 1 = it stays still"
      + (", 2+k = lotus k (grows in place, on its own)" if grow else "") + ", RVSN = snow on a pine (grows or drops with its pine)" + (", RVGR = the mountain's forest (grows in place)" if 'mtforest' in still else "") + " */const RVSN=65535"
      + (",RVGR=65534" if 'mtforest' in still else "") + (",RVS=window.__RVS=window.__RVS||{}" if live else "") + ";")
    A("b.g.push(clean(g))};", "b.g.push(clean(g));if(RVT)(b.rv||(b.rv=[]))[b.g.length-1]=RVT};")
    A("m.castShadow=b.cast;m.receiveShadow=b.recv;p.add(m)",
      "if(b.rv){/* the reveal's tag of each triangle */const t=new Uint16Array(g.attributes.position.count/3);let w=0;b.g.forEach((q,i)=>{const n=q.attributes.position.count/3;if(b.rv[i])t.fill(b.rv[i],w,w+n);w+=n});m.userData.rvT=t}"
      "m.castShadow=b.cast;m.receiveShadow=b.recv;p.add(m)")
    A("R3.buildGen=function*(T){WT.yc=0;", "R3.buildGen=function*(T){WT.yc=0;RVT=0;")
    # ---- what is part of the ground: bridges, the forecourt flight, grass tufts, walls and the flights along them, terrace flights, tunnel portals
    A("if(c.t==='bridge'){const CV=", "if(c.t==='bridge'){RVT=1;const CV=")
    A("pool(x,f(u),z,.9)}}})})}", "pool(x,f(u),z,.9)}}})});RVT=0}")
    A("if(c.fst){", "if(c.fst){RVT=1;")
    A("'#c9bfae',{},0,false)}})}}", "'#c9bfae',{},0,false)}})}RVT=0}")
    A("for(let k=0;k<2;k++)cone(.03,.09,4,x0-.35+q()*.7,ty,z0-.35+q()*.7,shade(cc,.18))",
      "RVT=1;for(let k=0;k<2;k++)cone(.03,.09,4,x0-.35+q()*.7,ty,z0-.35+q()*.7,shade(cc,.18));RVT=0")
    # the wall and its cope, and the flight along it: written one way in 08ca, another after the wall/stair rework (main 33ce, 12/11); whichever is there, exactly once
    A(("box(a?wo-wi:1.006,", "box(a?wo-wi:wl,"), ("RVT=1;box(a?wo-wi:1.006,", "RVT=1;box(a?wo-wi:wl,"))
    A(("z0+b*((ci+co)/2-NB),cope)}", "z0+b*((ci+co)/2-NB)+(a?cs:0),cope)}"), ("z0+b*((ci+co)/2-NB),cope);RVT=0}", "z0+b*((ci+co)/2-NB)+(a?cs:0),cope);RVT=0}"))
    A(("if(!SR.mid&&ps&&ps===sg)return;", "st=Lr/ns;if(skip)return;"), ("if(!SR.mid&&ps&&ps===sg)return;RVT=1;", "st=Lr/ns;if(skip)return;RVT=1;"))
    A("put(g,'#6b6f78',{},false)}});", "put(g,'#6b6f78',{},false);RVT=0}});")
    A("yield;LSTAIR.forEach(", "yield;RVT=1;LSTAIR.forEach(")
    A("'#b3aa9b'))}});", "'#b3aa9b'))}});RVT=0;")
    A("tMesh(parts,world,k,F);", "RVT=1;tMesh(parts,world,k,F);RVT=0;")
    # the road portal's night lights (a glow at its first lamps and over the 扁額, warm pools at the mouth): there from the start with the portal, not lit at the end (user 12/11
    # 「最初トンネルが降ってくるのをやめて」). The railway portal needs nothing: it is built in the station's group, which the reveal always keeps still (the hill the line
    # enters lies under its box), and it has no lamps
    A("tNight((u,y,o)=>new THREE.Vector3(u,y,o).applyAxisAngle(new THREE.Vector3(0,1,0),ry).add(new THREE.Vector3(fx,ty,fz)),info);",
      "{const n0=world.children.length;tNight((u,y,o)=>new THREE.Vector3(u,y,o).applyAxisAngle(new THREE.Vector3(0,1,0),ry).add(new THREE.Vector3(fx,ty,fz)),info);world.children.slice(n0).forEach(o=>o.userData.rvStill=1)}")
    A("m.userData.nosnow=1;if(kd==='film')m.renderOrder=1;parent.add(m)", "m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;if(kd==='film')m.renderOrder=1;parent.add(m)")
    A("m.userData.nosnow=1;parent.add(m);", "m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;parent.add(m);")
    A("im.userData.nosnow=1;im.computeBoundingSphere();parent.add(im)", "im.userData.nosnow=1;if(RVT)im.userData.rvStill=1;im.computeBoundingSphere();parent.add(im)")
    # ---- the snow on a winter pine is merged apart from the pine (an instance): it is tagged so the reveal moves it with its pine
    A("if(winter){cone(.11*s,.13*s,7,x,y+.54*s,z,'#f6f9fc',{},sd);cone(.17*s,.06*s,7,x,y+.36*s,z,'#f6f9fc',{},sd)}return}}",
      "if(winter){const r0=RVT;RVT=RVSN;cone(.11*s,.13*s,7,x,y+.54*s,z,'#f6f9fc',{},sd);cone(.17*s,.06*s,7,x,y+.36*s,z,'#f6f9fc',{},sd);RVT=r0}return}}")
    # ---- what is in the water: lotus, stepping stones (and the garden pond's 雪見灯籠 on its bank), the pier, boats, koi, a fireworks boat
    if grow:
        A("if(P.lotus&&!winter)for(let k=0;k<(big?26:15);k++){const t=q()*6.283,", "if(P.lotus&&!winter)for(let k=0;k<(big?26:15);k++){RVT=2+k;const t=q()*6.283,")
    else:
        A("if(P.lotus&&!winter)for(let k=0;k<(big?26:15);k++){const t=q()*6.283,", "RVT=1;if(P.lotus&&!winter)for(let k=0;k<(big?26:15);k++){const t=q()*6.283,")
    A("put(TR(SPH(.009,6,4),x+.02,wy+.094,z),'#ffd23f')}}", "put(TR(SPH(.009,6,4),x+.02,wy+.094,z),'#ffd23f')}}RVT=0;")
    A("for(let k=1;k<=4;k++){const f=k/5,", "RVT=1;for(let k=1;k<=4;k++){const f=k/5,")
    # the stepping stones and, just after them, the 雪見灯籠 on the bank (user 12/11: 「灯篭も落ちてこないように」)
    A("glow(x,gy+.1,z,.35)}}", "glow(x,gy+.1,z,.35)}RVT=0}")
    A("for(let s=.02;s<len;s+=.045)box(", "RVT=1;for(let s=.02;s<len;s+=.045)box(")
    A("'#6b4f36')});", "'#6b4f36')});RVT=0;")
    A("g.rotation.y=yaw;g.userData.nosnow=1;world.add(g);", "g.rotation.y=yaw;g.userData.nosnow=1;g.userData.rvStill=1;world.add(g);")
    A("KC.forEach(([c1,c2],k)=>{const g=new THREE.Group();g.userData.nosnow=1;world.add(g);", "KC.forEach(([c1,c2],k)=>{const g=new THREE.Group();g.userData.nosnow=1;g.userData.rvStill=1;world.add(g);")
    A("world.add(pg);pg.userData.f=flash;pg.userData.w=w;", "world.add(pg);pg.userData.f=flash;pg.userData.w=w;if(w)pg.userData.rvStill=1;")
    # ---- cars
    A("car.userData.nosnow=1;car.rotation.order='YXZ';world.add(car);", "car.userData.nosnow=1;car.userData.rvCar=1;car.rotation.order='YXZ';world.add(car);")
    A("c.rotation.y=ry;g.add(c);", "c.rotation.y=ry;c.userData.rvCar=1;g.add(c);")
    A("tx.rotation.y=Math.PI/2;g.add(tx)", "tx.rotation.y=Math.PI/2;tx.userData.rvCar=1;g.add(tx)")
    # ---- optional parts (user 12/11: 「どうなるのか見せて」), each on its own
    if 'lmground' in still:  # 1 a landmark's own ground (its lot's lawn, paving, paths, car park) stays; only what stands on it drops
        A("lgDraw(o.ref);", "lgDraw(o.ref);world.children.slice(n0).forEach(r=>{if(r.isGroup)r.userData.rvLm=1});")
    if 'lmbase' in still:  # 2 the old-type landmarks' bases stay: the lighthouse's plinth and its steps, the clock tower's stepped plinth, the Ferris wheel's slab
        A("if(k==='light'){cyl(.5,.56,.14,14,x,y,z,'#b9b0a2');", "if(k==='light'){RVT=" + on('lmbase', '1') + ";cyl(.5,.56,.14,14,x,y,z,'#b9b0a2');RVT=0;")
        A("[1,2,3].forEach(i=>{const top=.14-.035*i,f=.5+.065*i,", "RVT=" + on('lmbase', '1') + ";[1,2,3].forEach(i=>{const top=.14-.035*i,f=.5+.065*i,")
        A("mix(stone,'#ffffff',i%2?.12:0),{},ry)})}", "mix(stone,'#ffffff',i%2?.12:0),{},ry)});RVT=0}")
        A("box(1,.12,1,x,y,z,'#e3ded4');box(.84,.1,.84,x,y+.12,z,'#efebe3');", "RVT=" + on('lmbase', '1') + ";box(1,.12,1,x,y,z,'#e3ded4');box(.84,.1,.84,x,y+.12,z,'#efebe3');RVT=0;")
        A("box(1.6,.1,1.6,x,y,z,'#b9ae9c')", "RVT=" + on('lmbase', '1') + ";box(1.6,.1,1.6,x,y,z,'#b9ae9c');RVT=0")
    if 'mtforest' in still:  # 3 the mountain's forest grows in place like the other trees; its rocks stay (each flushed as its own batch entry, so it carries its own tag)
        A("fuji(c,q);flushCell()}}", "flushCell();RVT=" + on('mtforest', 'RVGR') + ";fuji(c,q);flushCell();RVT=0}}")
        A("else if(h<FZ.larch+.08&&q()<.25)rock(x,z,.08,'#5e4a46',q)}VCM=false};",
          "else if(h<FZ.larch+.08&&q()<.25){flushCell();RVT=" + on('mtforest', '1') + ";rock(x,z,.08,'#5e4a46',q);flushCell();RVT=" + on('mtforest', 'RVGR') + "}}VCM=false};")
    if 'signals' in still:  # 4 the traffic lights are there from the start
        A("const g=new THREE.Group();g.position.set(px,y+.035,pz);g.rotation.y=Math.atan2(-hx,-hz);world.add(g);",
          "const g=new THREE.Group();g.position.set(px,y+.035,pz);g.rotation.y=Math.atan2(-hx,-hz);world.add(g);" + ("if(RVS.signals)" if live else "") + "g.userData.rvStill=1;")
    if 'barricade' in still:  # 5 the barricades at the dead ends are there from the start
        A("/* the barrier's posts stand on the carriageway", "RVT=" + on('barricade', '1') + ";/* the barrier's posts stand on the carriageway")
        A("put(TR(new THREE.BoxGeometry(.075,.022,.034),px,ty+.185,pz,along?Math.PI/2:0),'#ffffff',{},false)})})}",
          "put(TR(new THREE.BoxGeometry(.075,.022,.034),px,ty+.185,pz,along?Math.PI/2:0),'#ffffff',{},false);RVT=0})})}")
    # ---- the reveal
    A("     and very large or sky-high things (clouds) stay still. Merged meshes are cut,",
      "     and very large or sky-high things (clouds) stay still, and so does what was built as part of the ground or the water (RVT): flights of steps with their\n"
      "     handrails, walls, bridges, tunnel portals (with their night lights), grass tufts, stepping stones, the garden pond's 雪見灯籠, the pier, boats, koi" + ("" if grow else " and lotus") + "."
      + (" Lotus grows in place with the plants." if grow else "")
      + " People and parked cars do not drop: they pop up in place once\n     what they stand on has landed (from the start where that stays still); cars on the roads "
      + ("pop up in place with the plants." if popc else "drive from the start.") + " Merged meshes are cut,")
    A("for(let t=0;t<tc;t++){const r=f(V(t*3));let c=cm.get(r);if(!c){c={tris:[],bb:new THREE.Box3()};cm.set(r,c)}",
      "const RT=o.userData.rvT;for(let t=0;t<tc;t++){const r=f(V(t*3)),tg=RT?RT[t]:0,q=r*65536+tg;let c=cm.get(q);if(!c){c={tris:[],bb:new THREE.Box3(),tg};cm.set(q,c)}")
    A("const kids=[...W.children],items=[],splits=[],insts=[],hid=[],IN=N/2+.6;",
      "const kids=[...W.children],items=[],splits=[],insts=[],hid=[],IN=N/2+.6" + (",cars=[]" if popc else "") + ";"
      + (LMG if 'lmground' in still else ""))
    A("for(const o of kids){yield;if(!o.visible||o.userData.bird)continue;",
      "for(const o of kids){yield;if(!o.visible||o.userData.bird||o.userData.rvStill)continue;"
      + ("if(o.userData.rvCar){cars.push(o);continue}" if popc else "if(o.userData.rvCar)continue;")
      + ({False: "if(o.userData.rvLm)lmGround(o);", True: "if(RVS.lmground&&o.userData.rvLm)lmGround(o);"}[live] if 'lmground' in still else ""))
    A("if(bb.max.x-bb.min.x>1.3||bb.max.z-bb.min.z>1.3){", "if(bb.max.x-bb.min.x>1.3||bb.max.z-bb.min.z>1.3||o.userData.rvT){")
    A("    /* what stays: flat on the ground,", "    /* what stays: built as part of the ground or the water" + (" (lotus grows)" if grow else "") + "; flat on the ground,")
    A("      it.st=b.max.y<=g1+.07||",
      "      it.st=it.c&&it.c.tg?it.c.tg===1:b.max.y<=g1+.07||")
    A("grid.forEach(l=>{for(let x=0;x<l.length;x++)for(let y=x+1;y<l.length;y++){const a=l[x],b=l[y];let ra=f(a),rb=f(b);if(ra===rb)continue;",
      "grid.forEach(l=>{for(let x=0;x<l.length;x++)for(let y=x+1;y<l.length;y++){const a=l[x],b=l[y];let ra=f(a),rb=f(b);if(ra===rb)continue;"
      "/* " + ("a lotus is one piece of its own, and " if grow else "") + "each pine's snow is a piece of its own" + (", and a mountain tree joins only what stands within its own outline (its upper tier, its snowy tip), never a neighbour" if 'mtforest' in still else "")
      + " */const ta=A[a].c?.tg||0,tb=A[b].c?.tg||0;if(ta!==tb||ta===RVSN)continue;"
      + ("if(ta===RVGR){const p=box[ra],r=box[rb],inn=(u,w)=>u.min.x>=w.min.x-.01&&u.max.x<=w.max.x+.01&&u.min.z>=w.min.z-.01&&u.max.z<=w.max.z+.01;if(!inn(p,r)&&!inn(r,p))continue}" if 'mtforest' in still else ""))
    A("W.add(pv);temps.push(pv);units.push({P,pv})}", "W.add(pv);temps.push(pv);units.push({P,pv,sn:c.its.every(it=>it.c?.tg===RVSN)" + (",lo:c.its.every(it=>it.c?.tg>1&&it.c.tg<256)/* lotus k: 2+k */" if grow else "")
      + (",gr:c.its.every(it=>it.c?.tg===RVGR)" if 'mtforest' in still else "") + "})}")
    A("if(u.plant&&w)u.PB=new THREE.Vector3(w[12],w[13],w[14])});",
      "if(u.plant&&w)u.PB=new THREE.Vector3(w[12],w[13],w[14])});\n"
      "    /* a pine's snow takes its pine's foot, order and kind of move (it grows with it, or drops with it), so the two never part */\n"
      "    units.forEach(u=>{if(!u.sn)return;const ch=u.pv.children[0],g=ch.geometry;g.computeBoundingBox();const b=g.boundingBox.clone().applyMatrix4(ch.matrix),x=(b.min.x+b.max.x)/2,z=(b.min.z+b.max.z)/2;let m=null,bd=.02;\n"
      "      iu.forEach(v=>{if(v.grp)return;const w=v.wm.elements,d=Math.hypot(w[12]-x,w[14]-z);if(d<bd){bd=d;m=v}});if(m){u.P=m.P;u.k=m.k;u.plant=m.plant;u.PB=m.PB}});")
    if grow or 'mtforest' in still:
        A("units.forEach(u=>{u.plant=u.pv.children.length>0&&u.pv.children.every(plantObj)&&onG(u.P)});",
          "units.forEach(u=>{u.plant=" + ("u.lo||" if grow else "") + ("u.gr||" if 'mtforest' in still else "") + "u.pv.children.length>0&&u.pv.children.every(plantObj)&&onG(u.P)});")
    pop_end = ("\n    /* people and parked cars on what drops pop up once it has settled; cars on the roads pop up with the plants, the middle first */"
               "\n    const pops=[];units.forEach(u=>{if(!u.plant)u.pv.traverse(o=>{if(o.userData.person||o.userData.rvCar)pops.push({o,s:o.scale.clone(),t0:u.k*S+D})})});"
               "\n    cars.forEach(o=>pops.push({o,s:o.scale.clone(),t0:T1+Math.min(1,Math.hypot(o.position.x,o.position.z)/mr)*.35}));") if popc else (
               "\n    /* people and parked cars on what drops pop up once it has settled */"
               "\n    const pops=[];units.forEach(u=>{if(!u.plant)u.pv.traverse(o=>{if(o.userData.person||o.userData.rvCar)pops.push({o,s:o.scale.clone(),t0:u.k*S+D})})});")
    A("    return {W,kids,wholes,temps,srcs,hid,isave,units,iu,m:",
      pop_end.lstrip('\n') + "\n    return {W,kids,wholes,temps,srcs,hid,isave,units,iu,pops," + ("gnd," if 'lmground' in still else "") + "m:")
    A("    dirty.forEach(im=>im.instanceMatrix.needsUpdate=true)};",
      "    dirty.forEach(im=>im.instanceMatrix.needsUpdate=true);\n"
      "    M.pops.forEach(p=>{if(p.d)return;const q=(t-p.t0)/.28;if(q>=1){p.o.scale.copy(p.s);p.d=1;return}p.o.scale.copy(p.s).multiplyScalar(q<=0?1e-4:pop(q))})};")
    A("const D=.95,S=1.05,T1=S+D,DUR=T1+.35+.45+.03,cl=p=>p<0?0:p>1?1:p,oc=p=>1-Math.pow(1-p,3);",
      "const D=.95,S=1.05,T1=S+D,DUR=T1+.35+.45+.03,cl=p=>p<0?0:p>1?1:p,oc=p=>1-Math.pow(1-p,3),pop=q=>{const r=q-1;return 1+2.7*r*r*r+1.7*r*r}/* up a tenth too far, then back */;")
    if 'lmground' in still:
        A("const land=M=>{const W=M.W;", "const land=M=>{const W=M.W;M.gnd.forEach(([c,o,i,m,au])=>{W.remove(c);c.matrix.copy(m);c.matrixAutoUpdate=au;o.children.splice(i,0,c);c.parent=o});")
    A("M.isave.forEach(([im,arr,fc])=>{im.instanceMatrix.array.set(arr);im.instanceMatrix.needsUpdate=true;im.frustumCulled=fc})};",
      "M.isave.forEach(([im,arr,fc])=>{im.instanceMatrix.array.set(arr);im.instanceMatrix.needsUpdate=true;im.frustumCulled=fc});M.pops.forEach(p=>p.o.scale.copy(p.s))};")
    return R


def apply(s, v, still=(), live=False):
    for o, n in reps(v, still, live):
        if isinstance(o, tuple):  # one of the ways it is written, the one that is there
            k = [i for i, x in enumerate(o) if s.count(x)]
            o, n = (o[k[0]], n[k[0]]) if len(k) == 1 else (o[0], n[0])
        c = s.count(o)
        if c != 1:
            raise SystemExit(f'anchor x{c}: {o[:70]!r}')
        s = s.replace(o, n)
    return s


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--check', action='store_true'); p.add_argument('--variant', type=int, default=1, choices=(1, 2, 3, 4))
    p.add_argument('--still', default='', help='optional parts, comma separated: ' + ','.join(OPTS))
    p.add_argument('--src', default=MAIN); p.add_argument('-o'); a = p.parse_args()
    st = [k for k in a.still.split(',') if k]
    bad = [k for k in st if k not in OPTS]
    if bad: sys.exit('unknown --still part: ' + ','.join(bad))
    s = open(a.src, encoding='utf8').read()
    out = apply(s, a.variant, st)
    print(f'{len(reps(a.variant, st))} replacements, each anchor found exactly once (variant {a.variant}' + (', still: ' + ','.join(st) if st else '') + ')')
    if a.check: sys.exit(0)
    if not a.o: sys.exit('give -o OUT')
    import os
    if os.path.realpath(a.o) == os.path.realpath(MAIN): sys.exit('refusing to write the main file')
    open(a.o, 'w', encoding='utf8').write(out); print('wrote', a.o)

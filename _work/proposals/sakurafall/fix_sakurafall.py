#!/usr/bin/env python3
"""[sakurafall] 桜（春）のタップ: how the petals fall (later_list 378 「サクラの散り方が変」).

Now ([callout] 10-12, rxPetals): a tap on a cherry lets 46 pale rectangles (3.4 x 2.4 cm in the town's scale, six times the fallen petals on the lawn,
unlit) drop all at once straight down in a column under the crown, tumbling fast (2-4 turns a second); on the ground they stop at a fixed height but keep
flipping about one edge, so half of each stands up through the lawn; at 3-4 s the whole flurry fades at once, some still in mid-air. No wind, no landing test.

  --variant 1  そよ風の花吹雪: 36 petals (petal-shaped, 1.7 cm, lit, pale blossom pink) come off all round the crown over 3 s, drift downwind on the town's
               own wind (T.wind) while they fall at about the speed of real petals, rocking and turning slowly; each lies down flat on the ground
               where it lands, rests and fades on its own (ref: 桜吹雪 in a light breeze: petals sideways on the wind, a few at a time)
  --variant 2  はらはら: 30 petals, released over 3 s from all round the crown, each gliding to and fro as it sinks (the falling-leaf swing: faster through
               the middle, slower and tipped at each end), spreading a little outward with only a little drift; lies flat, rests and fades (ref: 散り際の桜 on a still day, はらはらと舞う花びら)

Both (later_list 378b 「遠くからだと何も見えない」): seen from farther than 1.6 a petal is drawn larger in step with the distance (at most 10x) in a
clear blossom pink that stands out on the lawn, so the flurry keeps about the same size on the screen from the overview as up close; it is kept above the ground by its own reach while it is larger.
Both: a petal's path is tested before it starts (rays along it and down to its landing): it must cross nothing and land on the ground within 4 cm of the tree's
own ground, else its drift is shortened, else it is left out; it lies 3 mm above what it lands on (nothing pierces, no shared plane). Math.random only
(the town's random stream is not touched). Anchors: main since the tap reactions were merged (or the output of fix_callout.py --variant 10/11/12, or callout/src/rx10.js).

  python3 fix_sakurafall.py --check [--src FILE]
  python3 fix_sakurafall.py --variant N --src IN -o OUT      (OUT may not be inside /home/user/name-town/)
"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
CALL_OLD = 'if(tr.pink){rxPetals(tr);'
CALL_NEW = 'if(tr.pink){rxPetals(tr,T);'
OLD = r'''    /* 桜（春）: a flurry of petals drifts down from the crown, turning as it falls, and fades */
    const RXPT=new THREE.PlaneGeometry(.034,.024);
    function rxPetals(tr){const n=46,im=new THREE.InstancedMesh(RXPT,new THREE.MeshBasicMaterial({color:'#f9b8cf',side:THREE.DoubleSide,transparent:true,depthWrite:false}),n),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),S=new THREE.Vector3(1,1,1),V=new THREE.Vector3();
      const P=[...Array(n)].map(()=>{const a=Math.random()*6.283,r=Math.sqrt(Math.random())*.22;return {x:tr.x+Math.cos(a)*r,z:tr.z+Math.sin(a)*r,y:tr.y-.05-Math.random()*.25,v:.09+Math.random()*.07,w:2+Math.random()*2,ph:Math.random()*6.283,d:.9+Math.random()*.9}});
      im.renderOrder=3;im.frustumCulled=false;world.add(im);
      rxGo({},()=>({t0:0,f(dt,n2){const a=(n2-this.t0)/1000;P.forEach((p,k)=>{const t=Math.max(0,a-p.d*.25);const y=Math.max(tr.g+.008,p.y-p.v*t);const s=Math.sin(t*p.w+p.ph)*.06;
          E.set(t*p.w*.9+p.ph,t*1.3+p.ph,y>tr.g+.01?Math.sin(t*p.w)*.8:Math.PI/2);M.compose(V.set(p.x+s+t*.03,y,p.z+Math.cos(t*p.w*.7+p.ph)*.04),Q.setFromEuler(E),S);im.setMatrixAt(k,M)});
          im.instanceMatrix.needsUpdate=true;im.material.opacity=Math.min(1,a*4)*(1-rxSm(3,4,a));return a<4},end:()=>rxGone(im)}),(e,n2)=>{e.t0=n2})}
'''

# the shared frame of both variants; DESC / N / REL / MK (a petal's own numbers) / PATH (its place at time t, drift share f) / TURN (its turn while it falls)
TPL = r'''    /* 桜（春）: DESC (later_list 378).
       A petal is a small notched 桜 petal 1.7 cm long, a clear blossom pink lit like the town (a faint glow of its own keeps its shaded side from going grey on the lawn); seen from
       farther than 1.6 (the town's units) it is drawn larger in step with the distance, up to ten times, so it keeps about the same size on the screen and the flurry still reads from the overview (later_list 378b).
       Petals leave from all round the crown's lower half and edge. Before one starts, its path is tested: rays along it (from where it leaves the crown) and on
       down to the ground must meet nothing but the ground, within 4 cm of the tree's own; else its drift is shortened, else it is left out. It is kept above the
       ground by its own reach (its size and tilt) and lies 3 mm (times its scale) above where it lands, flat, rests there and fades on its own */
    const RXPT=(()=>{const L=.017,W=.0062,s=new THREE.Shape();s.moveTo(0,0);s.bezierCurveTo(W,L*.2,W*1.15,L*.8,W*.5,L);s.lineTo(0,L*.84);s.lineTo(-W*.5,L);s.bezierCurveTo(-W*1.15,L*.8,-W,L*.2,0,0);
        return new THREE.ShapeGeometry(s,3).translate(0,-L/2,0).rotateX(-Math.PI/2)})(),RXPR=new THREE.Raycaster(),RXPA=new THREE.Vector3(),RXPB=new THREE.Vector3();
    /* the first solid surface on the way from a to b (the world's frame; null: none) */
    const rxCross=(a,b)=>{world.localToWorld(RXPA.set(...a));world.localToWorld(RXPB.set(...b));const l=RXPA.distanceTo(RXPB);RXPR.set(RXPA,RXPB.sub(RXPA).divideScalar(l||1));RXPR.far=l;RXPR.camera=camera;
      return RXPR.intersectObject(world,true).find(i=>{if(!i.object.isMesh)return false;for(let o=i.object;o;o=o.parent)if(o.visible===false)return false;const m=i.object.material;return !(m&&(m.transparent&&m.opacity<.6||m.blending===THREE.AdditiveBlending))})||null};
    function rxPetals(tr,T){world.updateMatrixWorld(true);const H=tr.y-tr.g,R=.38*H,[wx,wz]=T.wind,E=new THREE.Euler(0,0,0,'YXZ'),EY=new THREE.Vector3(),P=[],rnd=Math.random;
      const PATH=(p,t,f)=>{PATHBODY},
        /* when it reaches height y (the path only ever sinks) */tAt=(p,f,y)=>{let t=0;while(PATH(p,t,f)[1]>y&&t<20)t+=.02;return t};
      for(let k=0;k<N;k++){const a=rnd()*6.283,r=R*(.55+.45*Math.sqrt(rnd())),p={x:tr.x+Math.cos(a)*r,z:tr.z+Math.sin(a)*r,ca:Math.cos(a),sa:Math.sin(a),y:tr.g+H*(.45+.3*rnd()),d:REL,yw:rnd()*6.283,ph:rnd()*6.283,MK};
        for(const f of [1,.35]){const t1=tAt(p,f,tr.g+.02),S=[.3,.48,.65,.83,1].map(s=>PATH(p,t1*s,f));let ok=true;
          for(let s=0;s<S.length-1&&ok;s++)if(rxCross(S[s],S[s+1]))ok=false;if(!ok)continue;
          const h=rxCross(S[S.length-1],PATH(p,tAt(p,f,tr.g-.05),f));if(!h)continue;const gy=world.worldToLocal(h.point.clone()).y;if(Math.abs(gy-tr.g)>.04)continue;
          p.f=f;p.gy=gy+.003;p.tl=tAt(p,f,p.gy);P.push(p);break}}
      const M=P.map(()=>{const m=new THREE.Mesh(RXPT,new THREE.MeshLambertMaterial({color:'#ff9ec4',emissive:'#4a1a2c',side:THREE.DoubleSide,transparent:true,depthWrite:false,opacity:0}));m.visible=false;m.renderOrder=3;world.add(m);return m}),
        END=P.reduce((e,p)=>Math.max(e,p.d+p.tl+2.6),0);
      rxGo({},()=>({t0:0,f(dt,n2){const a=(n2-this.t0)/1000;world.worldToLocal(camera.getWorldPosition(EY));P.forEach((p,k)=>{const m=M[k],t=a-p.d;m.visible=t>0;if(t<=0)return;const tt=Math.min(t,p.tl),q=PATH(p,tt,p.f),lt=t-p.tl,e=lt>0?rxSm(0,.3,lt):0,
            /* its scale: about the same size on the screen from farther than 1.6, up to ten times */sc=THREE.MathUtils.clamp(Math.hypot(EY.x-q[0],EY.y-q[1],EY.z-q[2])/1.6,1,10);
          TURNBODY;m.scale.setScalar(sc);m.position.set(q[0],Math.max(q[1],p.gy+.003*(sc-1)+.0085*sc*(Math.abs(E.x)+Math.abs(E.z))),q[2]);m.rotation.copy(E);m.material.opacity=Math.min(1,t/.3)*(1-rxSm(1.4,2.4,lt))});return a<END},
        end:()=>M.forEach(m=>{world.remove(m);m.material.dispose()})}),(e,n2)=>{e.t0=n2})}
'''

V = {
 1: dict(DESC='a flurry of petals (36 over 3 s) comes off all round the crown and drifts down on the town\'s breeze (T.wind), rocking and turning slowly as they fall at about the speed of real petals',
         N='36', REL='k*.08+rnd()*.08',
         MK='vy:.08+.03*rnd(),u:.05+.04*rnd(),ws:1.6+.8*rnd(),w:3+rnd(),sp:(rnd()<.5?-1:1)*(.6+.6*rnd())',
         PATH='const s=.012*Math.sin(p.ws*t+p.ph),u=p.u*f*t;return [p.x+wx*u-wz*s,p.y-p.vy*t,p.z+wz*u+wx*s]',
         TURN='E.set(.55*Math.sin(p.w*tt+p.ph)*(1-e)+.04*e,p.yw+p.sp*tt,.3*Math.sin(.6*p.w*tt+2*p.ph)*(1-e))'),
 2: dict(DESC='petals (30 over 3 s) come off all round the crown one by one and sink gliding to and fro (the falling-leaf swing: faster through the middle, slower and tipped at each end), with only a little drift',
         N='30', REL='k*.1+rnd()*.1',
         MK='v:.07+.02*rnd(),A:.03+.015*rnd(),w:2.2+.6*rnd()',
         PATH='const s=p.A*Math.sin(p.w*t),u=.02*f*t,o=.03*f*t;return [p.x+Math.cos(p.yw)*s+wx*u+p.ca*o,p.y-p.v*(t+.35/p.w*Math.sin(2*p.w*t)),p.z-Math.sin(p.yw)*s+wz*u+p.sa*o]',
         TURN='E.set(0,p.yw,.6*Math.cos(p.w*tt)*(1-e)+.04*e)'),
}


def block(v):
    d = V[v]
    t = TPL.replace('PATHBODY', d['PATH']).replace('TURNBODY', d['TURN'])
    for k in ('DESC', 'N', 'REL', 'MK'):
        t = t.replace(k, d[k]) if k != 'N' else t.replace('k<N;', 'k<' + d['N'] + ';')
    return t


def apply(t, v):
    for a in (OLD, CALL_OLD):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r (the source needs fix_callout.py --variant 10/11/12 applied)' % (n, a[:70]))
    return t.replace(OLD, block(v)).replace(CALL_OLD, CALL_NEW)


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=sorted(V))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf-8').read()
if a.check:
    for v in V:
        apply(t, v)
    print('check ok:', a.src)
    sys.exit()
if not a.variant:
    sys.exit('give --variant N')
if not a.o:
    sys.exit('refusing: give -o OUT')
if os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: never write inside /home/user/name-town/')
open(a.o, 'w', encoding='utf-8').write(apply(t, a.variant))
print('wrote', a.o, 'variant', a.variant)

#!/usr/bin/env python3
"""児童公園 (after fix_lotscale.py --variant 1, 案1 実物大): the slide, the swing's safety space and the bench, done as in a neighbourhood park.
  the slide: a 1.6 m platform with guard rails on both sides and a sit-down bar over the start (open only at the ladder and the chute);
    the ladder with a handrail on each side up to the rails; the chute in three parts as on a real slide: a short level start (20 cm)
    with high side guards, a 38-degree run (2.2 m) with low edges, a level exit (45 cm) 25 cm off the ground; 2.8 m in all against the
    old 3.3 m at 30 degrees; the exit points into open ground (2 m clear in front of it); the whole slide stands 60 cm nearer the entrance than in the first version (next_week B23)
  the swing: moved a little back, a low guard rail (60 cm, ブランコの安全柵) along its front and open side, outside the seats' reach
  the sandbox: gone (the user: 公園は砂場はなくしていい), so the slide's run-out and the swing's safety space have room
  v1: the bench near the entrance, beside the entrance paving on the swings' side, facing the swings (parents watch); nothing in a play path or the way in
  [parkjoint] every joint meets: the chute is one mitred piece butting the deck, rails end inside posts, handrails and legs run into the ground, round fittings at bends and apexes
  v2: the bench in the middle toward the entrance, facing in, so it looks at both the swings and the slide
usage: fix_park.py --variant 1|2 --src IN -o OUT  |  --check --src IN   (IN = main, which has 案1 実物大 merged, or fix_lotscale.py --variant 1 output)"""
import argparse, os, pathlib, sys
MAIN = '/home/user/name-town/index.html'
LS = pathlib.Path(__file__).resolve().parent.parent / 'fix_lotscale.py'
_s = LS.read_text(encoding='utf8'); _ns = {}
exec(_s[:_s.index('def pairs')], _ns)
C0 = _ns['PC'][1]
P0 = _ns['park'](1)
B0 = "Bx(.24,.006,.1,.22,g,.23,'#c9c4b6',false);bench(.22,.23,Math.PI,g+.006);return true}"

C1 = {1: "swings in a low guard rail, a slide with guard rails and a short chute, and a bench facing the swings on a little paving; each piece at the size of the real thing beside the town's people) */",
      2: "swings in a low guard rail, a slide with guard rails and a short chute, and a bench in the middle facing both on a little paving; each piece at the size of the real thing beside the town's people) */"}

SWING = ("/* swings (ブランコ): an A-frame (top bar 2.4 m), two seats on chains at 40 cm; a low guard rail (60 cm) along the front and the open side, outside the seats' reach (the park's fence closes the back and the far side) */\n"
"    /* [parkjoint] the legs run on into the ground (their slanted ends hidden in it); a round fitting at each apex where the two legs and the top bar meet */\n"
"    {const S=-.2,T=-.22,H=.24,w=.15,y0=g-.004,k=(H-y0)/(H-g);[-1,1].forEach(e=>[-1,1].forEach(b=>rod([S+e*w,H,T],[S+e*w,y0,T+b*.09*k],.007,'#d9442f',6,b>0?Math.PI/6:0)));rod([S-w-.015,H,T],[S+w+.015,H,T],.008,'#d9442f',6);[-1,1].forEach(e=>Sp(.0095,S+e*w,H,T,'#d9442f'));\n"
"      [-1,1].forEach(e=>{const s=S+e*.06,[x,z]=W(s,T),o=new THREE.Group(),sw=new THREE.Group(),cl=H-.046;o.position.set(x,ty+H-.005,z);o.rotation.y=ry;o.add(sw);sw.userData.swing=2;world.add(o);\n"
"        [-1,1].forEach(b=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.0015,.0015,cl,4),mat('#8a8f96'));m.position.set(b*.02,-cl/2,0);m.receiveShadow=true;sw.add(m)});\n"
"        const st=new THREE.Mesh(new THREE.BoxGeometry(.05,.006,.026),mat('#f2c230'));st.position.y=.043-H;st.receiveShadow=true;sw.add(st)});\n"
"      /* the rail: the front at t .01 (the seats reach t -.06), the open side at s .01; posts every 10-20 cm, a top bar and a knee bar, each bar ending inside a post (the posts stand a little above the top bars) */\n"
"      const RC='#e6b422',RF=.01,RS=.01,R0=-.415;[-.405,-.3,-.2,-.1,RS].forEach(s=>Cy(.004,.063,6,s,g,RF,RC,false));[R0,-.3,-.2,-.1].forEach(t=>Cy(.004,.063,6,RS,g,t,RC,false));\n"
"      [.058,.03].forEach((y,i)=>{rod([-.405,g+y,RF],[RS,g+y,RF],.0035,RC,6,i*.3);rod([RS,g+y-.004,RF],[RS,g+y-.004,R0],.0035,RC,6,i*.3+.2)})}\n")

SLIDE = ("/* the slide (すべり台): a 1.6 m platform on four posts that run up into its guard rails (70 cm, both sides, a sit-down bar over the start; open only where the ladder arrives\n"
"       and where the chute starts); a ladder at the back with a handrail each side; the chute in three parts: a short level start, a 38-degree run, a level exit 25 cm up */\n"
"    {const S=.22,T=-.2/* [B23] 60 cm nearer the entrance than at first (-.26), so the ladder is easy to walk round to and reach from the way in */,PT=g+.16,GH=.07,PC='#3f86c9',e4=.034;/* the deck, the chute's bed and edges are meshes of their own that shelter nothing (noroof): snow lies evenly under the slide as under its thin bars */const nr=(g,col,ns)=>{const m=new THREE.Mesh(g,mat(col));m.castShadow=m.receiveShadow=true;m.userData.noroof=1;if(ns)m.userData.nosnow=1;world.add(m)};nr(at(new THREE.BoxGeometry(.08,.01,.08).translate(0,.005,0),S,PT-.01,T),PC);\n"
"      /* [parkjoint] the posts stand 5 mm above the top rail, so every rail and bar ends inside a post */[-1,1].forEach(a=>[-1,1].forEach(b=>Cy(.005,PT+GH+.005-g,6,S+a*e4,g,T+b*e4,PC)));\n"
"      [-1,1].forEach(a=>[GH,GH/2].forEach((y,i)=>rod([S+a*e4,PT+y,T-e4],[S+a*e4,PT+y,T+e4],.004,PC,6,i*.4)));rod([S-e4,PT+GH-.004,T+e4],[S+e4,PT+GH-.004,T+e4],.0045,PC,6,.2);\n"
"      /* the ladder: stringers from 11 cm behind the posts (their feet in the ground, their tops into the deck's back edge), yellow rungs between them;\n"
"         a handrail each side: up out of the ground, a bend (a round elbow), then up to the back post, into which it runs */\n"
"      const LF=T-.115,LT=T-.036,LY=PT-.005,lk=(LT-LF)/(LY-g);[-1,1].forEach(e=>{rod([S+e*.025,g-.004,LF-.004*lk],[S+e*.025,LY,LT],.004,PC,6);const hb=[S+e*e4,g+.075,LF-.004];\n"
"        rod([S+e*e4,g-.003,LF-.004],hb,.0035,PC,8);rod(hb,[S+e*e4,PT+GH-.012,T-e4],.0035,PC,8);Sp(.0039,...hb,PC)});\n"
"      for(let k=1;k<7;k++){const f=k/7;rod([S-.025,g+(LY-g)*f,LF+(LT-LF)*f],[S+.025,g+(LY-g)*f,LF+(LT-LF)*f],.003,'#f2c230',5)}\n"
"      /* the chute: one piece from the deck's front edge to the exit, its bed (keeps no snow: children slide it clear) and two low edges each a single bent profile\n"
"         (mitred at the two bends, so no gap and no step where the parts meet); the bed and the edges butt against the deck's front face */\n"
"      const ye=g+.025,t0=T+.04,t1=T+.06,t2=t1+(PT-ye)/Math.tan(38*Math.PI/180),t3=t2+.045,P=[[t0,PT],[t1,PT],[t2,ye],[t3,ye]],N=P.slice(1).map((q,i)=>{const dt=q[0]-P[i][0],dy=q[1]-P[i][1],l=Math.hypot(dt,dy);return [-dy/l,dt/l]}),\n"
"        M=P.map((p,i)=>{const a=N[Math.max(0,i-1)],b=N[Math.min(2,i)],k=1+a[0]*b[0]+a[1]*b[1];return [(a[0]+b[0])/k,(a[1]+b[1])/k]}),\n"
"        pf=(up,dn,w,s0)=>{const sh=new THREE.Shape();P.forEach((p,i)=>{const x=-(p[0]+M[i][0]*up),y=p[1]+M[i][1]*up;i?sh.lineTo(x,y):sh.moveTo(x,y)});for(let i=3;i>=0;i--)sh.lineTo(-(P[i][0]-M[i][0]*dn),P[i][1]-M[i][1]*dn);\n"
"          const q=new THREE.ExtrudeGeometry(sh,{depth:w,bevelEnabled:false});q.deleteAttribute('uv');return at(q.translate(0,0,-w/2).rotateY(Math.PI/2),s0,0,0)};\n"
"      nr(pf(0,.006,.052,S),'#f2c230',1);[-1,1].forEach(e=>nr(pf(.022,.008,.006,S+e*.029),'#e0402f'));\n"
"      /* the exit rests on two short legs */[-1,1].forEach(e=>Cy(.004,ye-.006-g,6,S+e*.02,g,t3-.018,PC,false))}\n")

BENCH = {1: "/* the bench: near the entrance, on the swings' side of the entrance paving (a 35 cm strip of ground between them, 35 cm from the fence), facing the swings across the open ground, well outside their rail */\n    Bx(.24,.006,.1,-.27,g,.32,'#c9c4b6',false);bench(-.27,.32,Math.PI,g+.006);return true}",
         2: "/* the bench: in the middle toward the entrance, facing in, at both the swings and the slide (clear of the slide's run-out) */\n    Bx(.24,.006,.1,-.02,g,.17,'#c9c4b6',false);bench(-.02,.17,Math.PI,g+.006);return true}"}

def pairs(v): return [(C0, C1[v]), (P0, SWING + "    " + SLIDE), (B0, BENCH[v])]
def apply(t, v):
    for a, b in pairs(v):
        n = t.count(a)
        if n != 1: sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--variant', type=int, default=1, choices=[1, 2]); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    if a.check: [apply(t, v) for v in (1, 2)]; print('check ok'); sys.exit()
    if not a.o: sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(MAIN) or o.startswith('/home/user/name-town/') or o == '/home/user/name-town': sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant)); print('wrote', a.o)

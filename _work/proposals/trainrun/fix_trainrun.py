#!/usr/bin/env python3
"""[trainrun] the station train's run in and run out, driven the way a real train is (the times W0, RI, DW, RO and the period PER stay as they are,
so the doors (DOP), the crossings (they look ahead with xAt), the arrows, R3.trainX, the visibility window and fix_traintypes.py's rotation keep working).
  --variant 1  ふつうの電車らしく: it comes in at a steady speed, brakes evenly (the brake building up over about half a second) and eases the brake
               off in the last second so it stops softly at x=0 (込め直し); it starts gently, accelerates steadily, the pull fading as it gathers
               speed, and runs out at a steady speed
  --variant 2  案1＋ゆれ: as 1, and the body pitches on its springs: the nose dips while it brakes and the body settles back (a small rock) as it stops;
               on the start it squats back a little. The pitch is one straight line along the whole train (the cars stay in line, no gaps or overlaps),
               the bogies and wheels stay on the rails, and the pantograph's pan stays on the wire
Stacks with fix_traintypes.py and fix_cabglow.py in any order (their anchors are on other lines; every type shares the station train's materials,
so variant 2 pitches every type too).
usage: fix_trainrun.py --variant N --src IN -o OUT | --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

OLD = ("xAt=ms=>{if(!oN&&!oP)return 0;const m=((ms%PER)+PER)%PER;if(m<W0)return from;const s=m-W0;"
       "return s<RI?from*(1-Math.sin(s/RI*Math.PI/2)):s<RI+DW?0:to*(1-Math.cos((s-RI-DW)/RO*Math.PI/2))};")
RUN = ("/* [trainrun] the runs as a real train drives them (RN: a run from rest, u its time 0..1: the pull builds up over 0..r, holds, fades away over d0..d1, then a steady speed; "
       "the distance covered, 0..1): the run out is one (a gentle start, steady acceleration fading as it gathers speed, then a steady run); the run in is one played backwards "
       "(a steady run in, the brake building up over half a second, even braking, the brake eased off over the last second so it stops softly at 0) */"
       "rp=(u,a,b)=>u<=a?0:u>=b?1:(u-a)/(b-a),RN=(r,d0,d1)=>{const a=u=>Math.min(rp(u,0,r),1-rp(u,d0,d1)),N=400,P=[0];let v=0;"
       "for(let i=1;i<=N;i++){const dv=a((i-.5)/N)/N;P.push(P[i-1]+(v+dv/2)/N);v+=dv}"
       "const f=u=>{const g=u*N,i=Math.min(g|0,N-1);return (P[i]+(P[i+1]-P[i])*(g-i))/P[N]};{ACC}return f},RA=RN(.2,.71,.81),RD=RN(.1,.4,.85),"
       "xAt=ms=>{if(!oN&&!oP)return 0;const m=((ms%PER)+PER)%PER;if(m<W0)return from;const s=m-W0;return s<RI?from*RA(1-s/RI):s<RI+DW?0:to*RD((s-RI-DW)/RO)};")
ACC_A = "f.a=u=>a(u)/P[N];"
# variant 2: the acceleration (ACC, x per ms^2) and the body's pitch (PT)
PITCH = ("/* [trainrun] 案2: the body's pitch (PU: the slope of its rise along x) rides on a spring (.9 Hz, damping .55) pulled toward .015 x the acceleration over its largest "
         "(braking toward +x the +x nose dips), stepped every 10 ms over one period from rest */"
         "ACC=ms=>{if(!oN&&!oP)return 0;const m=((ms%PER)+PER)%PER-W0;return m<0?0:m<RI?from*RA.a(1-m/RI)/RI/RI:m<RI+DW?0:to*RD.a((m-RI-DW)/RO)/RO/RO},"
         "PT=(()=>{const D=10,n=Math.ceil(PER/D),Q=[],om=2*Math.PI*.0009;let am=0,q=0,w=0;for(let i=0;i<=n;i++)am=Math.max(am,Math.abs(ACC(i*D)));"
         "for(let i=0;i<=n;i++){w+=(om*om*(.015*ACC(i*D)/am-q)-1.1*om*w)*D;q+=w*D;Q.push(q)}"
         "return ms=>{const g=(((ms%PER)+PER)%PER)/D,i=Math.min(g|0,n-1);return Q[i]+(Q[i+1]-Q[i])*(g-i)}})(),")
# variant 2: the shader (y in the meshes' own frame: the body scaled by SC about Y0)
B_A = "R3.trainInfo={"
SHADE = ("/* [trainrun] 案2: the body pitches (PU, set from the run each frame): every train material lifts a point by PU x its x, from the bogies' tops up "
         "(the bogies and wheels stay on the rails) and fading out up the pantograph (its pan stays on the wire); one straight line along the train, so the cars stay in line */"
         "const PU={value:0};{const y0=.08,y1=.1,y2=Y0+(.289-Y0)*SC,y3=Y0+(SHOE-.012-Y0)*SC;[...new Set(Object.values(MAT))].forEach(m=>{const f=m.onBeforeCompile,k=m.customProgramCacheKey;"
         "m.onBeforeCompile=(sh,r)=>{f.call(m,sh,r);sh.uniforms.uPT=PU;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nuniform float uPT;')"
         ".replace('#include <begin_vertex>','#include <begin_vertex>\\ntransformed.y+=uPT*transformed.x*smoothstep('+y0+','+y1+',transformed.y)*(1.-smoothstep('+y2+','+y3+',transformed.y));')};"
         "m.customProgramCacheKey=()=>k.call(m)+'|pt'})}\n")
C_A = "anim.push(t=>{const x=xAt(t);tr.position.x=x;"


def rep(t, a, b):
    if t.count(a) != 1:
        sys.exit('anchor x%d: %s' % (t.count(a), a[:70]))
    return t.replace(a, b)


def apply(t, v):
    if v == 1:
        return rep(t, OLD, RUN.replace('{ACC}', ''))
    t = rep(t, OLD, RUN.replace('{ACC}', ACC_A).replace('xAt=ms=>', PITCH + 'xAt=ms=>'))
    t = rep(t, B_A, SHADE + B_A)
    return rep(t, C_A, C_A + 'PU.value=PT(t);')


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=[1, 2])
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2):
        apply(t, v)
    print('check ok')
    sys.exit()
if not a.variant:
    sys.exit('give --variant 1|2')
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', o)

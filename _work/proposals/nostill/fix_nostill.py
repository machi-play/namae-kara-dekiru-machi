#!/usr/bin/env python3
"""[nostill] 動いていない人をなくす (12/29: 「見晴らし公園の人みたいに動いていない人をなくして」).
The figures that only stood about in the open at the landmarks, never moving, are gone: at the tower, the lookout park, the fountain square, the heart garden, the path before
the gate, the petting farm, the zoo, the temple's precinct, the station's forecourt, the arcade, the onsen street, the library and the city hall's plaza.
Kept: those who walk or act (walkers, swimmers, the stadium's crowd, the bell ringer, the orchard's picker), and those who have a reason to stay where they are
(waiting on the platform and at a bus stop, sitting on a bench, shopkeepers, the band on the stage, the builders).
usage: fix_nostill.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ('tower',
  "\n        [person(.2,.5,'#e07a5f',.8),person(-.25,.75,'#3d78b0',.8)].forEach(p=>p.position.y=.036)}",
  '}'),
 ('lookout',
  "\n        person(gu*.6,.45,'#e07a5f',.8).position.y=-.008/* soles on the paving (.02) */}",
  '}'),
 ('fountain',
  "\n        {/* strollers stand on the stone rings, not sunk into them */const up=new THREE.Group();up.position.y=.02;g.add(up);person(.55,.2,'#2b86c5',1,up);person(-.5,-.3,'#ff8fab',1,up);person(.1,.62,'#ffb400',.8,up)}}",
  '}'),
 ('heart',
  "          /* people strolling on the walk: feet on the flagstones */\n          {const up=new THREE.Group();up.position.y=Y0-.028;g.add(up);[[-.64,.08,'#9fc3e8',.72],[-.58,.15,'#ffb3c7',.68],[.62,.15,'#d8b4e8',.74],[.02,.6,'#7fb3e8',.74],[-.24,-.46,'#f2a65a',.74],[.26,-.47,'#e86f9a',.74]].forEach(([px,pz,c,sc])=>person(px,pz,c,sc,up))}\n",
  ''),
 ('gate',
  "        /* two visitors on the path before the gate: the soles (.028 above a figure's origin) on the paving (.042) */\n        [[-.045,PZ0+.1,'#e86f9a'],[.05,PZ0+.14,'#4f86b8']].forEach(([x,z,c])=>{const p=person(x,z,c,.85);p.position.y=GY+.0165-.028/* on the footpath's stones */;p.rotation.y=Math.PI})\n",
  ''),
 ('farm',
  "person(-.06,.3,'#ff922b');person(.08,-.1,'#4dabf7',.8);person(.14,.62,'#e86f9a')",
  ''),
 ('zoo',
  "\n        [[-.1,.75,'#ff922b',.9],[.12,.6,'#4dabf7',.7],[-.18,.25,'#e86f9a',.9],[.16,-.5,'#69db7c',.9],[-.55,-.06,'#9775fa',.9],[.6,-.1,'#ffd43b',.7]].forEach(([x,z,c,s])=>person(x,z,c,s));}",
  '}'),
 ('temple',
  "        /* visitors stand on the paved precinct, not sunk into its stone plinth */[person(-.06,.3,'#6b5b4b',.8),person(.12,.05,'#d9a441',.75),person(.36,.5,'#7fb3e8',.75)].forEach(p=>{p.position.y=T6-.028});\n",
  '        '),
 ('station',
  "person(.1,.72,'#e86f9a',.8);person(-.12,.82,'#69db7c',.75)",
  ''),
 ('arcade',
  "        const pq=rng(T.seed^0xa4d);for(let q=0;q<7;q++)person((pq()-.5)*.26,-.8+q*.26+pq()*.05,pick(pq,['#ff922b','#4dabf7','#e86f9a','#69db7c','#9775fa','#ffd43b']),.72);\n",
  ''),
 ('onsen',
  "person(.05,.7,'#2b4a7a').position.y=.0105;person(-.06,.4,'#e86f9a',.9).position.y=.0105/* on the setts, clear of the snow banks */",
  ''),
 ('library',
  "        person(.06,.6,'#ffb400',.8).position.y=.018;person(.2,.16,'#5ab0ff',.8).position.y=.018;\n",
  ''),
 ('hall',
  "          /* ---- people ---- */\n          person(EX-.04,.42,'#e07a5f',.8,Math.PI,.023);person(-.4,.68,'#3d78b0',.8,.4);person(EX+.06,Z1+.28,'#d9a14a',.78,Math.PI,.023);person(-.36,.05,'#7a8a9a',.78,-.6);/* on the plaza, not the car park */\n",
  ''),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for n, old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor %s x%d' % (n, t.count(old)))
for n, old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok', len(EDITS)); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

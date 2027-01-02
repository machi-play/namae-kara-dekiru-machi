#!/usr/bin/env python3
"""The guide (and the share clip, which asks the same list) points at the thing the words name.

  桜の春                     was the flower field (the character also brings one): now a cherry tree in blossom, and the cherry's card
  紅葉の秋・春の季節 etc.    春の季節 too takes a cherry where there is one; the others stay (a tree of the season)
  滝                         was the hill's top: now the waterfall itself (on the cliff, or at the island's edge)
  染め物の旗がはためく通り   had no place (「空」): now one of the flags
No draw is added or moved: only the place the guide looks up on the standing town changes.
usage: fix_pinright.py --src IN (--check | -o OUT)"""
import argparse, os, sys
PAIRS = [
 ("      if(CV&&(!CV[0]||T.cv.has(CV[0]))){const k=CV[1];",
  """      /* [pinright] the flag nearest the town's middle, or the cherry in blossom where the most stand together (up to five within 1.5): the town's own trees first, a landmark's if it has none. A little above its top */
      const pin=P=>{let b=null,bs=1e9;P.forEach(p=>{const s=Math.hypot(p.x,p.z)-4*Math.min(5,P.filter(q=>Math.hypot(q.x-p.x,q.z-p.z)<1.5).length);if(s<bs){bs=s;b=p}});return b?fixed([b.x,b.y+.03,b.z]):null},
        marked=k=>{const P=[];world.updateMatrixWorld(true);world.traverse(o=>{if(!o.userData[k]||!o.visible)return;const x=new THREE.Box3().setFromObject(o);if(!x.isEmpty())P.push(world.worldToLocal(x.getCenter(new THREE.Vector3()).setY(x.max.y)))});return pin(P)},
        pink=q=>{const n=parseInt((q.col||'').slice(1),16);return !q.con&&(n>>16)>200&&(n>>8&255)<190&&(n&255)>140},
        cherry=()=>pin(cells(c=>c.o&&c.o.k==='t'&&c.o.tr).flatMap(c=>c.o.tr.filter(pink).map(q=>{const x=c.i-Lay.N/2+q.u,z=c.j-Lay.N/2+q.v;return {x,y:Math.max(topAt(x,z,-9),c.e*.3),z}})))||marked('sakura');
      if(h.src==='滝'&&T.cv.has('fall')){const F=Lay.fall,wet=c=>c.t==='river'||c.t==='bridge',e1=cells(c=>c.j===Lay.N-1&&wet(c)),g=F&&F.c?at([F.c]):at(e1.length?e1:cells(c=>c.j===0&&wet(c)),1);if(g)return g}
      if(CV&&(!CV[0]||T.cv.has(CV[0]))){const k=CV[1];"""),
 ("      if(f.includes('birds'))return bird()||'sky';\n",
  "      if(f.includes('birds'))return bird()||'sky';\n"
  "      if(e.season==='春'&&T.season==='春'){const g=cherry();if(g)return g}\n"
  "      if(f.includes('banners')){const g=marked('banner');if(g)return g}\n"),
 ("      for(const k of ['birds','boats','flowers','fields',",
  "      /* [pinright] 桜 */if(e.season==='春'&&f.includes('flowers'))return T.season==='春'?'sakura':'season';\n"
  "      for(const k of ['birds','boats','flowers','fields',"),
]
p = argparse.ArgumentParser()
p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
for o, n in PAIRS:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:80]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit(0)
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('need -o outside /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)

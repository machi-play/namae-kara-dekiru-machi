#!/usr/bin/env python3
"""[cloudfade] 418 「雲だけど、消えていた時から現れたときに一旦決まった形がその後すぐに変わることがある」

Cause: a cloud is a group of overlapping sphere puffs sharing one material. While it fades back in (about 18 frames) the material is
transparent with depth writes off, so every puff is blended over the ones behind it: the puffs show through each other as a cluster of
see-through bubbles with darker overlaps, and the moment the fade ends the cloud snaps to its solid one-piece silhouette.

  python3 fix_cloudfade.py --variant N --src IN.html -o OUT.html   write the patched app to OUT (refuses to write the main app)
  python3 fix_cloudfade.py --check --src IN.html                   only verify that every anchor occurs exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  一枚の雲のまま薄く: while a cloud fades, an invisible copy of its puffs first writes the cloud's depth (no colour), so only the
               front-most surface of the cloud is drawn at each pixel: the cloud fades in and out as one piece with exactly its solid shape
               and shading (as a cel-animation cloud is faded as one painted cel). The copy is drawn only while the cloud fades, after
               everything else that is see-through, so the sea and the town behind a fading cloud still show. The test "does it stand in
               front of the town" gets a small margin once a cloud has faded (hysteresis), so a cloud right at the edge does not blink.

Every replacement is exact-once. Nothing draws from the town's random stream.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
  # 1. a depth-only twin for every puff, shown only while the cloud fades; the cloud's group is drawn after the other see-through things
  ("for(let m=0;m<2;m++){const r=.24+q()*.1,mm=new THREE.Mesh(puff,cm);mm.scale.set(r*1.1,r*.85,r);mm.position.set((q()-.5)*len*.6,r*.2,(m?1:-1)*.22);g.add(mm)}",
   "for(let m=0;m<2;m++){const r=.24+q()*.1,mm=new THREE.Mesh(puff,cm);mm.scale.set(r*1.1,r*.85,r);mm.position.set((q()-.5)*len*.6,r*.2,(m?1:-1)*.22);g.add(mm)}\n"
   "      /* while it fades, an invisible twin of each puff first writes the cloud's depth (set back by the least step the depth can hold), so only the cloud's front-most surface is coloured:\n"
   "         it fades as one piece with its solid shape, no puff showing through another. The group is drawn after the other see-through things (the sea\n"
   "         behind it still shows), the twins before the puffs */\n"
   "      const dm=new THREE.MeshBasicMaterial({colorWrite:false,transparent:true,polygonOffset:true,polygonOffsetUnits:1,visible:false});\n"
   "      g.children.slice().forEach(o=>{const d=new THREE.Mesh(puff,dm);d.position.copy(o.position);d.scale.copy(o.scale);d.renderOrder=-1;g.add(d)});g.renderOrder=6;"),
  # 2. the comment on the fade
  ("then it fades right away, instead of lingering half-seen with its puffs showing through each other */",
   "then it fades right away, instead of lingering half-seen. Once faded it stays so until it is clearly clear of the town (a small margin), so it never blinks at the edge */"),
  # 3. occ takes a margin
  ("occ=()=>{if(g.position.distanceTo(camera.position)<len*g.scale.x*1.2)return true;",
   "occ=(mg=0)=>{if(g.position.distanceTo(camera.position)<len*g.scale.x*1.2+mg)return true;"),
  ("return Math.abs(hit.x)<N/2+.3&&Math.abs(hit.z)<N/2+.3})};",
   "return Math.abs(hit.x)<N/2+.3+mg&&Math.abs(hit.z)<N/2+.3+mg})};let hid=false;"),
  # 4. the fade: hysteresis, and the depth twins on while see-through
  ("fade.push(()=>{const op=occ()?0:1;cm.opacity+=(op-cm.opacity)*.2;if(Math.abs(cm.opacity-op)<.02)cm.opacity=op;const tr=cm.opacity<1;if(cm.transparent!==tr){cm.transparent=tr;cm.needsUpdate=true}cm.depthWrite=!tr;g.visible=cm.opacity>.01})",
   "fade.push(()=>{hid=occ(hid?.5:0);const op=hid?0:1;cm.opacity+=(op-cm.opacity)*.2;if(Math.abs(cm.opacity-op)<.02)cm.opacity=op;const tr=cm.opacity<1;if(cm.transparent!==tr){cm.transparent=tr;cm.needsUpdate=true}cm.depthWrite=!tr;dm.visible=tr;g.visible=cm.opacity>.01})"),
]

ALL = EDITS


def edits(variant):
    return [[], EDITS][variant]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(o[:80], t.count(o)) for o, _ in ALL if t.count(o) != 1]
    if bad:
        for o, n in bad:
            print('anchor x%d: %s' % (n, o))
        sys.exit(1)
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(ALL))
        return
    if a.variant is None or not a.o:
        ap.error('--variant and -o are required unless --check')
    ro = os.path.realpath(a.o)
    if ro == os.path.realpath(MAIN) or ro.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        sys.exit('refusing to write into the main app folder: ' + a.o)
    for o, n in edits(a.variant):
        assert t.count(o) == 1, o[:80]
        t = t.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('variant %d written to %s' % (a.variant, a.o))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[crane] patch for the newtown landmark (新しいビルの工事): a material yard (資材置き場) and a pick-and-place crane cycle.

  python3 fix_crane.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_crane.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  鉄骨（H形鋼）: yard beside the rising tower, the beam fades out on the top floor
  --variant 2  鉄筋の束: yard between the tower and the front hoarding, bundles pile up (3) on the top floor, then stay 3.7 s after the last unhook and fade out together (1 s)
  --variant 3  ハーフPC床板: yard at the back corner by the crane's foot, the panel sinks into the floor slab
  --variant 4  ハーフPC床板（積み上げ）: the same yard and 4-point lift as 3, but the panels pile up (3, with spacer timbers) on the top floor, then go together

Every replacement is exact-once. Nothing here draws from the town's random stream (no RND, no Math.random), so every town lays out as before.
"""
import argparse, json, math, os, sys

D = os.path.dirname(os.path.abspath(__file__))
NEW = open(os.path.join(D, 'crane_new.js'), encoding='utf-8').read()

# the hook and the load that bob on a sine, and the swinging jib (main, newtown branch)
A_CRANE = ("        const cab=new THREE.Mesh(new THREE.CylinderGeometry(.002,.002,1,4),mat('#333'));jib.add(cab);J(.05,.025,.05,'#3b404b',.62,.065,0);const hook=J(.04,.04,.04,'#3b404b',.62,-.3,0),load=J(.18,.035,.09,'#f0642e',.62,-.35,0);\n"
           "        anim.push(t=>{const u=t*.00025;jib.rotation.y=-.4+Math.sin(u)*.6/* kept clear of the scaffold of the tower going up */;const L=.4+.3*(.5+.5*Math.sin(u*2.3));hook.position.y=.07-L;load.position.y=.035-L;cab.position.set(.62,.07-L/2,0);cab.scale.y=L});\n")
# the single rebar bundle in front of the tower (variant 2 turns this spot into the yard)
A_REBAR = "        /* a bundle of rebar lying on two timber bearers, clear of the workers */[-.1,.1].forEach(e=>B(.02,.016,.07,'#a07a52',bx+.2+e,.03,bz+.31));for(let q=0;q<2;q++)for(let r=0;r<5-q;r++)B(.3,.008,.008,'#8a4a30',bx+.2,.046+q*.008,bz+.29+r*.01+q*.005,{},false);\n"

H = math.pi / 2
CFG = {
  1: {'m': 'h', 'L': .26, 'yard': {'x': .845, 'z': -.44, 'yaw': H, 'du': [-.09, .09], 'layers': [4, 3], 'pitch': .04, 'hs': .01},
      'drop': [.32, -.42], 'dyaw': H, 'men': [[.86, -.2, 0], [.62, -.27, 1]]},
  2: {'m': 'r', 'L': .30, 'yard': {'x': .68, 'z': -.0875, 'yaw': 0, 'du': [-.11, .11], 'layers': [3, 2], 'pitch': .0365, 'hs': .008, 'tm': .006},
      'drop': [.48, -.27], 'dyaw': 0, 'pile': 3, 'men': [[.30, -.58, 1]]},
  3: {'m': 'p', 'L': .20, 'yard': {'x': .80, 'z': -.83, 'yaw': 0, 'du': [-.085, .085], 'layers': [1, 1, 1, 1], 'pitch': 0, 'hs': .012},
      'drop': [.315, -.42], 'dyaw': H, 'sink': 1, 'men': [[.70, -.70, 0], [.62, -.27, 1]]},
  4: {'m': 'p', 'L': .20, 'yard': {'x': .80, 'z': -.83, 'yaw': 0, 'du': [-.085, .085], 'layers': [1, 1, 1, 1], 'pitch': 0, 'hs': .012},
      'drop': [.315, -.42], 'dyaw': H, 'pile': 3, 'spc': 1, 'hold': 3.7, 'fd': 1.0, 'men': [[.70, -.70, 0], [.62, -.27, 1]]},
}
VARIANTS = [0] + sorted(CFG)


def js(o):
    return json.dumps(o, separators=(',', ':'))


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at build time by window.__CRV (0 = the app as it is)."""
    if page:
        cv = "const CV=window.__CRV?" + js({str(k): v for k, v in CFG.items()}) + "[window.__CRV]:null;"
        return [(A_CRANE, "        " + cv + "if(!CV){\n" + A_CRANE + "        }else" + NEW + "\n"),
                (A_REBAR, "        if(!(CV&&CV.m==='r')){\n" + A_REBAR + "        }\n")]
    if variant == 0:
        return []
    out = [(A_CRANE, "        const CV=" + js(CFG[variant]) + ";" + NEW + "\n")]
    if CFG[variant]['m'] == 'r':
        out.append((A_REBAR, "        /* (the rebar lies in the yard below now) */\n"))
    return out


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for name, anc in (('crane', A_CRANE), ('rebar', A_REBAR)):
            n = src.count(anc)
            print('%-6s %d' % (name, n))
            if n != 1:
                sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    out = apply(src, edits(a.variant))
    dst = a.out or a.src
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', dst, len(out))


if __name__ == '__main__':
    main()

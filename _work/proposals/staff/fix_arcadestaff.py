#!/usr/bin/env python3
"""[staff] Shopkeepers in the shopping arcade (商店街) (later_list 399 「商店街にも店員はいた方が良いところもあるかも」).
Only at the shops that are open to the lane in real Japanese 商店街, where the staff stand in the shopfront calling to passers-by (ref: 砂町銀座, 戸越銀座):
the town's own figure (person: capsule body, sphere head, the arcade walkers' scale) with arms, standing on the shop's floor just inside the shopfront line,
beside the goods stand and clear of the lane (the walkers keep to the middle third), facing the lane. The shop kinds are fixed (SH), so which shops get one
is decided by their kind alone; nothing draws from the town's random stream. Closed-glass shops (パン, 本屋, 喫茶 and the corner shops) get no one.
  v1 八百屋と魚屋 (2): the greengrocer in a green apron (前掛け), the fishmonger in a long black rubber apron and white rubber boots with a twisted towel headband
  v2 八百屋・魚屋・花屋 (3): the same and the florist in a canvas apron
Dressed by the season: short sleeves in summer (the greengrocer's towel headband then), a cap in spring and autumn, a padded jacket and a knit cap in winter.
A small idle motion: each turns slowly a little to one side and the other (about 8°, a 9-second swing), as if looking along the lane; at dusk and at night the
shop's light falls softly on them (a faint warm glow, no new light).
usage: fix_arcadestaff.py --variant 1|2 [--src IN] -o OUT  |  fix_arcadestaff.py --check [--src IN]"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from staff_helper import put_helper, refuse_out
MAIN = '/home/user/name-town/index.html'
ANCHOR = "        agBake();/* the roof"
# each kind: where the keeper stands in the shopfront's frame (origin on the slab at the shopfront line, +z out to the lane, +x away from the goods stand), and the clothes
KIND = {
 'veg': ("{x:.15,z:-.045,o:()=>winter?{top:'#3b4a5c',puff:1,ap:'#2f7a3a',hat:'knit',hc:'#c8563a'}:T.season==='夏'?{top:'#f4f1ea',sl:1,ap:'#2f7a3a',hat:'hachi'}:{top:'#d8cdb8',ap:'#2f7a3a',hat:'cap',hc:'#2f7a3a'}}",
         "八百屋 a green apron"),
 'fish': ("{x:.19,z:-.03,o:()=>winter?{top:'#2f3a4f',puff:1,ap:'#1f2a36',rub:1,hat:'knit',hc:'#3b3b3b'}:{top:'#f4f1ea',sl:T.season==='夏'?1:0,ap:'#1f2a36',rub:1,hat:'hachi'}}",
          "魚屋 a rubber apron, white boots and a towel headband"),
 'flower': ("{x:.1,z:-.05,o:()=>winter?{top:'#7a5a4a',puff:1,ap:'#8a7a5a'}:{top:T.season==='夏'?'#f2e6d0':'#e9a8a0',sl:T.season==='夏'?1:0,ap:'#8a7a5a'}}",
            "花屋 a canvas apron"),
}
VAR = {1: ['veg', 'fish'], 2: ['veg', 'fish', 'flower']}


def code(v):
    ks = VAR[v]
    return ("        /* [arcadestaff] a shopkeeper at each shop open to the lane (" + ', '.join(KIND[k][1] for k in ks) + "; after 砂町銀座 and 戸越銀座):\n"
            "           standing on the shop's floor (top .033 in the shopfront's frame) just inside the shopfront line, beside the goods and clear of the lane, facing it, dressed by the season;\n"
            "           each turns slowly a little to one side and the other, as if looking along the lane; the shop's light falls softly on them at dusk and at night */\n"
            "        {const KP={" + ','.join(k + ':' + KIND[k][0] for k in ks) + "};\n"
            "          SH.forEach(([,,type],si)=>{const w=KP[type];if(!w)return;const e=si<NS?-1:1,q=si%NS,f=new THREE.Group();f.position.set(e*LW,.03,-.9+SL*(q+.5));f.rotation.y=-e*Math.PI/2;g.add(f);\n"
            "            const p=staff(f,w.x,.005,w.z,0,.75,Object.assign(w.o(),{glow:lit?(night?.12:.07):0})),ph=si*1.7;anim.push(t=>{p.rotation.y=.14*Math.sin(t*.0007+ph)})})}\n")


def apply(t, v):
    t = put_helper(t)
    if t.count(ANCHOR) != 1:
        raise SystemExit('anchor x%d: %s' % (t.count(ANCHOR), ANCHOR))
    return t.replace(ANCHOR, code(v) + ANCHOR)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', type=int, default=1, choices=sorted(VAR))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        [apply(t, v) for v in VAR]
        print('check ok')
        sys.exit()
    refuse_out(a.o, MAIN)
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)

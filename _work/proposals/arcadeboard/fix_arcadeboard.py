#!/usr/bin/env python3
"""[arcadeboard] The A-frame board at the shopping arcade's way in had two blank white faces.
--variant 1: lettering on both faces (商店街 on a red band, 大売出し in red, a line under it)
--variant 2: no board
Usage: fix_arcadeboard.py --variant 1|2 --src IN (--check | -o OUT)"""
import argparse, os, sys
HEAD = "{/* an A-frame board at the arcade's way in, just inside the lane by the end shop: clear of its goods and the walkers; its feet on the lane's paving (.036) */"
FACE = "f.position.set(0,.05,s*.0175);f.rotation.x=-s*.25;h.add(f)})}"
V1 = ("f.position.set(0,.05,s*.0175);f.rotation.x=-s*.25;h.add(f);"
      "/* [arcadeboard] the lettering: a plane 0.3 mm off the face, redrawn once the app's font has its glyphs */"
      "const p=new THREE.Mesh(new THREE.PlaneGeometry(.054,.07),new THREE.MeshStandardMaterial({map:abT,roughness:.9}));p.position.z=s*.0013;p.rotation.y=s<0?Math.PI:0;f.add(p)})}")
TEX = ("const abT=(()=>{const c=document.createElement('canvas');c.width=216;c.height=280;const x=c.getContext('2d'),tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;"
       "const ft='\"Zen Maru Gothic\",sans-serif',paint=()=>{x.fillStyle='#f6f1e4';x.fillRect(0,0,216,280);x.fillStyle='#d9442f';x.fillRect(0,0,216,64);x.textAlign='center';x.textBaseline='middle';"
       "x.fillStyle='#ffffff';x.font=`900 44px ${ft}`;x.fillText('商店街',108,34);x.fillStyle='#d9442f';x.font=`900 84px ${ft}`;x.fillText('大売',108,120);x.fillText('出し',108,208);"
       "x.fillStyle='#2b2b2b';x.fillRect(40,258,136,6);tx.needsUpdate=true};paint();"
       "if(document.fonts&&document.fonts.load)document.fonts.load(`900 64px ${ft}`,'商店街大売出し').then(paint,()=>{});return tx})();")
def main():
    p = argparse.ArgumentParser(); p.add_argument('--variant', type=int, choices=[1, 2], required=True)
    p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for k in (HEAD, FACE):
        if t.count(k) != 1: sys.exit('anchor x%d: %s' % (t.count(k), k[:40]))
    i = t.index(HEAD); j = t.index(FACE)
    if not 0 < j - i < 700: sys.exit('anchors apart')
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    if a.variant == 1:
        t = t[:j] + V1 + t[j + len(FACE):]
        t = t[:i] + HEAD + TEX + t[i + len(HEAD):]
    else:
        t = t[:i] + "/* [arcadeboard] no board at the arcade's way in */" + t[j + len(FACE):]
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()

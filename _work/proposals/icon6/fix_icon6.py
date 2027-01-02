#!/usr/bin/env python3
"""[icon6] Give the page its icon: the chosen picture "名（空）" (icon_na_sora.png with rounded corners and
icon_na_sora_sq.png square, both cut from the owner's own artwork). Adds a tab icon (32 and 64 px, rounded corners) and a home-screen icon
(180 px, square and opaque, because iOS rounds it itself and paints clear corners black).
Usage: fix_icon6.py --src IN (--check | -o OUT)"""
import argparse, base64, io, os, sys
from PIL import Image
A = '<title>名前からできるまち</title>\n'
def png(im, z):
    b = io.BytesIO(); im.resize((z, z), Image.LANCZOS).save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icon_na_sora.png')).convert('RGBA')
    sq = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icon_na_sora_sq.png')).convert('RGB')
    add = ('<!-- [icon6] the page icon 名（空） -->\n'
           '<link rel="icon" type="image/png" sizes="32x32" href="%s">\n'
           '<link rel="icon" type="image/png" sizes="64x64" href="%s">\n'
           '<link rel="apple-touch-icon" href="%s">\n') % (png(im, 32), png(im, 64), png(sq, 180))
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, A + add)); print('ok +%d bytes' % len(add))
main()

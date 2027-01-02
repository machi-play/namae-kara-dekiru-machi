#!/usr/bin/env python3
"""Adds the app icon to the page head as inline data URIs (SVG tab icon + 180 px PNG apple-touch-icon).
  fix_icon.py --variant N [--src IN] --check        verify the anchor, print ok
  fix_icon.py --variant N [--src IN] -o OUT         write the patched page
Variants: 1 ま (cream)  2 町 (green)  3 人 (coral)  4 家 (yellow). Artwork: icon_N.svg / icon_N_180.png beside this script."""
import argparse, base64, os, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ANCHOR = '<title>名前からできるまち</title>\n'
FORBIDDEN = '/home/user/name-town'

ap = argparse.ArgumentParser()
ap.add_argument('--variant', type=int, choices=(1, 2, 3, 4), required=True)
ap.add_argument('--src', default='/home/user/name-town/index.html')
ap.add_argument('--check', action='store_true')
ap.add_argument('-o', dest='out')
a = ap.parse_args()

html = open(a.src, encoding='utf-8').read()
if html.count(ANCHOR) != 1:
    sys.exit(f'anchor occurs {html.count(ANCHOR)} times (need exactly 1)')
if 'rel="icon"' in html or 'apple-touch-icon' in html:
    sys.exit('page already has an icon link')

svg = open(os.path.join(HERE, f'icon_{a.variant}.svg'), encoding='utf-8').read().replace('"', "'")
png = open(os.path.join(HERE, f'icon_{a.variant}_180.png'), 'rb').read()
links = ('<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,' + urllib.parse.quote(svg, safe=" '=/:.,-()") + '">\n'
         '<link rel="apple-touch-icon" href="data:image/png;base64,' + base64.b64encode(png).decode() + '">\n')

if a.check:
    print(f'ok variant {a.variant}: +{len(links.encode())} bytes')
elif a.out:
    if os.path.realpath(a.out).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.out, 'w', encoding='utf-8').write(html.replace(ANCHOR, ANCHOR + links))
    print(f'wrote {a.out} (+{len(links.encode())} bytes)')
else:
    sys.exit('give --check or -o OUT')

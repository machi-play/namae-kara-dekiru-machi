#!/usr/bin/env python3
"""Draws the 4 app-icon proposals as hand-written SVG (512 viewBox).
Usage: gen_icons.py OUTDIR  -> icon_N.svg (rounded, for the browser tab) and icon_N_full.svg (full-bleed, for PNG / iOS mask)."""
import sys, os

CREAM, WHITE, GRASS, GRASS_D = '#fff3c4', '#fffaf2', '#5aa35a', '#3f8f45'
CORAL, RED, YELLOW, ORANGE, BROWN, BROWN_D, SEA = '#ff5a3c', '#d7263d', '#ffd43b', '#ff922b', '#8a5a3a', '#7a4a2e', '#3d78b0'

def house(x, y, w, h, roof, wall=WHITE, win=BROWN_D):
    """x,y = bottom-left of the wall; the roof adds 0.55*w above."""
    r = w * 0.55
    s = w * 0.26
    return (f'<path fill="{wall}" d="M{x} {y}v{-h}h{w}v{h}z"/>'
            f'<path fill="{roof}" d="M{x - w * .12:g} {y - h}l{w * .62:g} {-r:g}l{w * .62:g} {r:g}z"/>'
            f'<path fill="{win}" d="M{x + (w - s) / 2:g} {y - h * .3 - s / 2:g}h{s:g}v{s:g}h{-s:g}z"/>')

def tree(x, y, r, leaf=GRASS_D):
    return (f'<path fill="{BROWN}" d="M{x - r * .16:g} {y}v{-r * 1.3:g}h{r * .32:g}v{r * 1.3:g}z"/>'
            f'<circle fill="{leaf}" cx="{x}" cy="{y - r * 1.7:g}" r="{r}"/>')

def hill(colour, top=385):
    return f'<path fill="{colour}" d="M0 512V{top + 35}Q256 {top - 35} 512 {top + 35}V512z"/>'

def strokes(colour, width, d):
    return f'<path fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'

def design(n):
    if n == 1:   # ま on cream, coral letter, town on a green hill
        return CREAM, (
            f'<circle fill="{ORANGE}" cx="408" cy="104" r="32"/>'
            + hill(GRASS)
            + strokes(CORAL, 38, 'M150 150L340 132M140 222L350 204M250 78V285C250 338 150 340 148 298C146 258 250 255 300 280C325 292 345 308 362 326')
            + house(288, 418, 62, 50, RED) + house(366, 424, 50, 40, ORANGE) + tree(108, 420, 30))
    if n == 2:   # 町 on grass green: 田 is a lit building, 丁 beside it
        return GRASS, (
            f'<circle fill="{YELLOW}" cx="418" cy="84" r="26"/>'
            + hill(GRASS_D, 395)
            + f'<path fill="{YELLOW}" d="M112 118h128v190h-128z"/>'
            + strokes(WHITE, 32, 'M112 118h128v190h-128zM176 118v190M112 213h128M286 140H424M356 140V288Q356 322 318 318')
            + house(126, 436, 50, 40, ORANGE) + house(232, 432, 58, 46, RED) + house(340, 438, 48, 38, YELLOW, win=BROWN_D))
    if n == 3:   # 人 on coral: the letter is a big roof / mountain over the houses
        return CORAL, (
            f'<circle fill="{YELLOW}" cx="392" cy="112" r="32"/>'
            + hill(GRASS, 395)
            + strokes(WHITE, 44, 'M266 82C258 190 196 282 92 336M262 196C300 268 356 316 420 340')
            + house(196, 428, 60, 50, YELLOW) + house(270, 434, 50, 40, BROWN) + tree(360, 432, 26) + tree(140, 432, 24))
    if n == 4:   # 家 on warm yellow: brown letter whose top is a red roof
        return YELLOW, (
            hill(GRASS, 395)
            + strokes(BROWN_D, 30, 'M184 214H328M256 216Q274 286 256 342M240 252Q212 290 146 306M286 262Q328 306 390 326')
            + strokes(RED, 36, 'M256 66V92M106 190L256 100L406 190')
            + house(330, 436, 52, 42, RED) + tree(112, 436, 26, GRASS_D) + tree(420, 440, 22, GRASS_D))
    raise SystemExit('variant must be 1-4')

def svg(n, rounded):
    bg, body = design(n)
    if rounded:   # browser tab: rounded tile, transparent corners
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><clipPath id="m"><rect width="512" height="512" rx="112"/></clipPath>'
                f'<g clip-path="url(#m)"><path fill="{bg}" d="M0 0h512v512H0z"/>{body}</g></svg>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="{bg}" d="M0 0h512v512H0z"/>{body}</svg>'

if __name__ == '__main__':
    out = sys.argv[1]
    for n in (1, 2, 3, 4):
        open(os.path.join(out, f'icon_{n}.svg'), 'w').write(svg(n, True))
        open(os.path.join(out, f'icon_{n}_full.svg'), 'w').write(svg(n, False))

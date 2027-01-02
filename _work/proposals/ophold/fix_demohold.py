#!/usr/bin/env python3
"""[demohold] the how-to demo card (陽翔 / 5月 / chips / island / steps 1-3 / 「名前を入れてはじめる」) first stands fully shown, then plays.

  python3 fix_demohold.py --variant N -o OUT [--src index.html]   write the patched app to OUT (-o is required; nothing is written without it)
  python3 fix_demohold.py --variant N --check [--src index.html]  only verify that every anchor of that variant is found exactly once; writes nothing

  --variant 0  the app unchanged (現在): the demo starts from an empty card the moment the opening closes, and restarts every 13.5 s
  --variant 1  the card appears fully shown, holds 2 s, fades its fields out (.35 s), then the demo plays as now
  --variant 2  the same, hold 3 s
  --variant 3  the same, hold 4 s
  --variant 4  hold 3 s, and every later round also stands fully shown 3.5 s longer (round 17 s instead of 13.5 s)
  --chip       the two-person demo card also shows 翔 → 空をわたる鳥 (4 chips: 陽, 翔, 七, 海). Variants 1-4 always include it;
               `--variant 0 --chip` applies this change alone on the app as it is.
               (The chips of that card are a fixed list in the HTML; the real app does list 翔 for 陽翔 + 七海.)
               If the source already has the chip (main after merge 3 applied `--variant 0 --chip`), the chip edits are skipped
               and only the hold edits are applied; the chip then keeps main's own timing line.

The hold starts whenever the card becomes visible: when the opening closes (button, tap at the last scene or the automatic close) and when
the card comes back for 「ふたり」. Every restart (after the hold and at each loop) fades the typed name, month, chips and picture out softly
instead of blanking them in one frame; only opacity changes, so nothing moves. With prefers-reduced-motion the card stays fully shown (as now).
The opening overlay and its tap behaviour are untouched. Every replacement is exact-once.
"""
import argparse, sys

DEF_SRC = '/home/user/name-town/index.html'
VAR = {1: (2000, 13500), 2: (3000, 13500), 3: (4000, 13500), 4: (3000, 17000)}  # (hold ms on appearing, loop ms)

A_CSS = ".ipic{position:relative}.ipic #stage{pointer-events:none}\n"
B_CSS = (A_CSS + "/* the demo card first stands fully shown (.hold); before each start its fields fade out softly (.out), opacity only, so nothing moves */\n"
         ".hold .c1,.hold .c2,.hold .ibd,.hold .ichips li,.hold .ipic{opacity:1}"
         ".out .c1,.out .c2,.out .ibd,.out .ichips li,.out .ipic{animation:iout .35s ease forwards}@keyframes iout{from{opacity:1}to{opacity:0}}\n")

A_JS = ("/* the opening screen's demo: an isometric island drawn in SVG, then played as one short story every 11 s */\n"
        "let introT=0;const introPlay=()=>{const it=$('intro'),st=it.querySelector(it.classList.contains('two')?'.ist.v2':'.ist.v1');it.querySelectorAll('.ist').forEach(e=>e.classList.remove('play'));void st.offsetWidth;st.classList.add('play')};introPlay();introT=setInterval(introPlay,13500);\n")
JS_TMPL = ("/* the opening screen's demo: an isometric island drawn in SVG, played as one short story. When the card appears (introPlay(IH)) it first stands\n"
           "   fully shown for IH ms; each start, then and every IL ms after, fades the fields out softly first (.35 s) */\n"
           "let introT=0,introH=0;{CONST}const introPlay=(hold=0)=>{const it=$('intro'),st=it.querySelector(it.classList.contains('two')?'.ist.v2':'.ist.v1'),all=it.querySelectorAll('.ist'),on=()=>$('fig').classList.contains('pre');clearTimeout(introH);clearInterval(introT);\n"
           "  const play=()=>{if(!on())return;all.forEach(e=>e.classList.remove('play','hold','out'));void st.offsetWidth;st.classList.add('play');introT=setInterval(fade,IL)},\n"
           "    fade=()=>{clearInterval(introT);if(!on())return;{FADE}st.classList.add('out');introH=setTimeout(play,350)};\n"
           "  if(hold>0&&!reduce.matches){all.forEach(e=>e.classList.remove('play','hold','out'));st.classList.add('hold');introH=setTimeout(fade,hold)}else play()};introPlay(IH);\n")

A_CLOSE = "removeEventListener('keydown',key);introPlay();if(byHand)toName();"
B_CLOSE = "removeEventListener('keydown',key);introPlay(IH);if(byHand)toName();"
A_MODE = "it.classList.toggle('two',m==='two');introPlay();setTimeout(introDemo,0)"
B_MODE = "it.classList.toggle('two',m==='two');introPlay(IH);setTimeout(introDemo,0)"


# the two-person demo card's chips: a fixed list without 翔. 翔 goes in after 陽; the four chips come in every .35 s, before the picture rises at 3.8 s
A_CHIPS = '<ul class="ichips"><li class="k1"><b>陽</b>→ 雲ひとつない青空</li><li class="k2"><b>七</b>→ 空にかかる虹</li><li class="k3"><b>海</b>→ 海辺のまち</li></ul>'
B_CHIPS = '<ul class="ichips"><li class="k1"><b>陽</b>→ 雲ひとつない青空</li><li class="k1b"><b>翔</b>→ 空をわたる鳥</li><li class="k2"><b>七</b>→ 空にかかる虹</li><li class="k3"><b>海</b>→ 海辺のまち</li></ul>'
A_CHIPCSS = ".play .ipic{animation:irise"
CHIPCSS_T = "{P}.play:not(.out) .k1b{animation:ichip .5s cubic-bezier(.2,1.4,.4,1) 2.65s forwards}{P}.v2.play:not(.out) .k2{animation-delay:3s}{P}.v2.play:not(.out) .k3{animation-delay:3.35s}\n"


def chip_edits(page=False):
    """翔's chip on the two-person card. page=True: only shown when the page sets html.dhk (variants 1-5)."""
    p = 'html.dhk ' if page else ''
    css = CHIPCSS_T.replace('{P}', p) + ("html:not(.dhk) .k1b{display:none}\n" if page else '')
    return [(A_CHIPS, B_CHIPS), (A_CHIPCSS, css + A_CHIPCSS)]


def has_chip(src):
    """True when the source already carries the 翔 chip exactly as chip_edits(page=False) would write it (merge 3 on main)."""
    return (src is not None and src.count(A_CHIPS) == 0 and src.count(B_CHIPS) == 1
            and src.count(CHIPCSS_T.replace('{P}', '') + A_CHIPCSS) == 1)


def edits(variant, page=False, chip=None, src=None):
    """variant 1-4 always carry the chip change; chip=True adds it to variant 0 (the app as it is).
    With src given and the chip already in it, the chip edits are left out."""
    want_chip = bool(page or chip or variant) and not has_chip(src)
    return (_hold_edits(variant, page)) + (chip_edits(page) if want_chip else [])


def _hold_edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at load by window.__DHV (0 = the app as it is)."""
    if page:
        const = ("const DHV=" + repr({k: list(v) for k, v in VAR.items()}).replace(' ', '').replace("'", '"') + "[window.__DHV],"
                 "IH=DHV?DHV[0]:0,IL=DHV?DHV[1]:13500;")
        fade = "if(!DHV){play();return}"
    else:
        if variant == 0:
            return []
        h, l = VAR[variant]
        const, fade = "const IH=%d,IL=%d;" % (h, l), ""
    js = JS_TMPL.replace('{CONST}', const).replace('{FADE}', fade)
    return [(A_CSS, B_CSS), (A_JS, js), (A_CLOSE, B_CLOSE), (A_MODE, B_MODE)]


def apply(src, reps):
    bad = 0
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            print('anchor found %d times: %r' % (n, a[:80])); bad = 1
    if bad:
        sys.exit(1)
    for a, b in reps:
        src = src.replace(a, b)
    return src


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, default=2, choices=[0] + sorted(VAR))
    ap.add_argument('--chip', action='store_true', help='with --variant 0: only the 翔 chip change')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=DEF_SRC)
    ap.add_argument('-o')
    a = ap.parse_args()
    if not a.check and not a.o:
        ap.error('-o OUT is required to write (use --check to only verify); the source is never written in place by default')
    s = open(a.src, encoding='utf-8').read()
    chip_in = has_chip(s)
    mine = edits(a.variant, chip=a.chip, src=s)
    if chip_in:
        print('the 翔 chip is already in the source: chip edits skipped')
    out = apply(s, mine)
    print('OK: %d anchors found exactly once (variant %d)' % (len(mine), a.variant))
    if a.check:
        sys.exit(0)
    if not mine:
        print('nothing to change for variant', a.variant); sys.exit(0)
    open(a.o, 'w', encoding='utf-8').write(out)
    print('wrote variant', a.variant, 'to', a.o)

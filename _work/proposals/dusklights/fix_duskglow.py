#!/usr/bin/env python3
"""fix_duskglow.py - every glow and light pool softer at dusk (later_list 270 / 420: 「夕方の光が強すぎる」).

Now: the shared glow sprite material is set to full opacity at dusk (glowMat.opacity = night ? .55 : 1), so at dusk every
street lamp, tunnel lamp, garden lamp and the light-house halo glows almost twice as strongly as at night; the warm
pools on the road keep .38 at dusk and at night alike.
  --variant 1  dusk glows at .5 (a touch under night's .55), dusk pools at .26 (night keeps .38)
  --variant 2  as 1, and the dusk bloom (the soft halo round windows and lamps) a little weaker (.25 -> .18)
usage: fix_duskglow.py --variant N [--src index.html] [-o out.html] [--check]
"""
import argparse, hashlib, pathlib, sys
MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
OLD = "bloom.strength=night?.3:.25;bloom.threshold=night?.9:.92;glowMat.opacity=night?.55:1;"
NEW = {
    1: "bloom.strength=night?.3:.25;bloom.threshold=night?.9:.92;/* [duskglow] the glows and pools softer at dusk than at night: the sky is still light */glowMat.opacity=night?.55:.5;poolM.opacity=night?.38:.26;",
    2: "bloom.strength=night?.3:.18;bloom.threshold=night?.9:.92;/* [duskglow] the glows, pools and bloom softer at dusk than at night: the sky is still light */glowMat.opacity=night?.55:.5;poolM.opacity=night?.38:.26;",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(NEW))
    a = ap.parse_args()
    src = pathlib.Path(a.src).read_text()
    print('src', a.src, 'md5', hashlib.md5(src.encode()).hexdigest())
    n = src.count(OLD)
    if n != 1:
        sys.exit(f'anchor x{n}: {OLD[:70]!r}')
    if a.check:
        print('check ok')
        return
    if not a.out:
        sys.exit('need -o')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or MAIN.parent in out.parents:
        sys.exit('refusing to write into /home/user/name-town')
    src = src.replace(OLD, NEW[a.variant])
    out.write_text(src)
    print('wrote', out, 'variant', a.variant, 'md5', hashlib.md5(src.encode()).hexdigest())


main()

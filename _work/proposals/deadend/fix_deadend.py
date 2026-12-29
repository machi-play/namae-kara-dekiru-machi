#!/usr/bin/env python3
"""[deadend] 行き止まりの柵：「重なっているよ」(user 12/10, 翔太のまち の行き止まりを近くの低い目線で).

What overlapped (measured in 翔太のまち, cell 6,10, and in every dead end of the 160-town gate set):
  1. the foot of each barrier post (cyl r .02 at .36 from the middle) cuts 1 cm into the pavement beside it (the pavements are .13 wide, from .37 out);
  2. the end kerb (.86 wide, from the days of .07 kerbs) runs .06 onto each pavement: its top lies in the pavement's top plane (same height .035)
     over a .06 x .07 patch at each corner, a cream kerb and a grey pavement flickering into each other right at the post's foot;
  3. the sign's thin post stood .16 in front of the right barrier post and .06 inside it, so from the street the two posts read as one doubled post.
The fix (all variants): the end kerb butts onto the two pavements' inner faces (.74 wide, the pavement's grey), so the three meet in clean square corners
with no shared top; the posts and the bar come in to .34, clear of the pavements. (Dead ends only occur on straight streets: 0 of 2178 dead ends in 1500
random towns are on a crossroads or a level crossing.) The sign:
  --variant 1  標識は柵のすぐ後ろのまん中（端の縁石と柵のあいだ）に立ち、板は柵の上に出る
  --variant 2  標識の板を柵のまん中に取り付ける（柱なし）
  --variant 3  標識の板を、来る車から見て左の柵の柱の上に載せる（柱は1本）
  --variant 0  the app unchanged

  python3 fix_deadend.py --variant N [--src FILE] -o OUT    write the patched app
  python3 fix_deadend.py --check [--src FILE]               only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count (so line numbers stay as they are).
"""
import argparse, sys

VARIANTS = [0, 1, 2, 3]

OLD_KERB = "/* the end kerb is the same kerb as along the sides (height, width, colour) and fits exactly between the side kerbs, so the three meet in clean square corners */let [px,pz]=P(0,.035);box(along?.07:.86,.035,along?.86:.07,px,ty,pz,'#ece6da',{},0,false);"
OLD_POSTS = "[-1,1].forEach(sd=>{[px,pz]=P(sd*.36,.12);cyl(.02,.02,.24,6,px,ty,pz,'#6b6f78')});"
OLD_BARS = "for(let k=0;k<4;k++){[px,pz]=P(-.27+k*.18,.12);box(along?.035:.18,.07,along?.18:.035,px,ty+.15,pz,k%2?'#ffffff':'#e0402f')}"
OLD_SIGN = "[px,pz]=P(.3,.28);cyl(.008,.008,.34,8,px,ty,pz,'#6b6f78');/* the post ends inside the plate: the plate is thicker than the post, so from no side does the post show above its lower edge */put(TR(new THREE.CylinderGeometry(.065,.065,.026,24).rotateX(Math.PI/2),px,ty+.34,pz,along?Math.PI/2:0),'#e0402f');"
OLD_BAR_W = "put(TR(new THREE.BoxGeometry(.075,.022,.03),px,ty+.34,pz,along?Math.PI/2:0),'#ffffff',{},false)})})}"

NEW_KERB = ("/* the end kerb is the pavements' kerb (height, colour) and butts onto their inner faces (they run from .37 out), so the three meet in clean square corners "
            "and no top lies on another's */let [px,pz]=P(0,.035);box(along?.07:.74,.035,along?.74:.07,px,ty,pz,'#dcdcd8',{},0,false);")
NEW_POSTS = "/* the barrier's posts stand on the carriageway, 1 cm clear of the pavements */[-1,1].forEach(sd=>{[px,pz]=P(sd*.34,.12);cyl(.02,.02,.24,6,px,ty,pz,'#6b6f78')});"
NEW_BARS = ("/* the bar is .03 deep, so its faces lie 2 mm inside the posts' flat sides (a six-sided post of r .02 is .0346 across its flats) instead of in their plane */"
            "for(let k=0;k<4;k++){[px,pz]=P(-.255+k*.17,.12);box(along?.03:.17,.07,along?.17:.03,px,ty+.15,pz,k%2?'#ffffff':'#e0402f')}")
DISC = "put(TR(new THREE.CylinderGeometry(.065,.065,.026,24).rotateX(Math.PI/2),px,{y},pz,along?Math.PI/2:0),'#e0402f');"
SIGN = {
    # the plate stands .34 up on a thin post in the middle, between the end kerb (to .07) and the bar (from .105)
    1: ("/* the 進入禁止 sign stands in the middle just behind the bar (between the end kerb and the bar), its plate above the bar: from the street its post never lines up with a barrier post */"
        "[px,pz]=P(0,.0875);cyl(.008,.008,.34,8,px,ty,pz,'#6b6f78');/* the post ends inside the plate: the plate is thicker than the post, so from no side does the post show above its lower edge */"
        + DISC.format(y="ty+.34")),
    # the plate is fixed to the bar's street face (.135) at its middle, its back 3 mm inside the bar
    2: ("/* the 進入禁止 plate is fixed to the middle of the bar's street face (as on a road-works barricade), its back 3 mm inside the bar: no post of its own */"
        "[px,pz]=P(0,.145);" + DISC.format(y="ty+.185")),
    # a thin pole rises from 1 cm inside the top of the post on the left (as seen coming up to the end) to the plate's middle
    3: ("/* the 進入禁止 plate rides on the barrier post on the left as seen coming up to the end (where signs stand in Japan): a thin pole from 1 cm inside the post's top up into the plate, so there is one post, not two */"
        "[px,pz]=P((along?-a:b)*.34,.12);cyl(.008,.008,.11,8,px,ty+.23,pz,'#6b6f78');" + DISC.format(y="ty+.34")),
}
# the cars' U-turn comment named the old sign post (the nearest thing to the turning cars is now the bar, or the plate on it, .16 from the end at most)
OLD_UT = "clear of the sign post and barrier at the end"
NEW_UT = "clear of the barrier and its sign at the end"
# the plate's white bar stands 4 mm proud of each face (it was 2 mm, on the edge of sharing the plate's planes)
NEW_BAR_W = "put(TR(new THREE.BoxGeometry(.075,.022,.034),px,{y},pz,along?Math.PI/2:0),'#ffffff',{{}},false)}})}})}}"
BAR_W = {1: "ty+.34", 2: "ty+.185", 3: "ty+.34"}


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at load by window.__DEV (0 = the app as it is)."""
    if not page:
        if variant == 0:
            return []
        return [(OLD_UT, NEW_UT), (OLD_KERB, NEW_KERB), (OLD_POSTS, NEW_POSTS), (OLD_BARS, NEW_BARS), (OLD_SIGN, SIGN[variant]),
                (OLD_BAR_W, NEW_BAR_W.format(y=BAR_W[variant]))]
    # page: the old code for 0, the new one for the others (same lines)
    sw = lambda old, new: "if(!window.__DEV){" + old + "}else{" + new + "}"
    signs = "".join("else if(window.__DEV===%d){%s}" % (v, SIGN[v]) for v in (1, 2, 3))
    return [(OLD_UT, NEW_UT), (OLD_KERB, "let px,pz;if(!window.__DEV){" + OLD_KERB.replace("let [px,pz]=", "[px,pz]=") + "}else{" + NEW_KERB.replace("let [px,pz]=", "[px,pz]=") + "}"),
            (OLD_POSTS, sw(OLD_POSTS, NEW_POSTS)), (OLD_BARS, sw(OLD_BARS, NEW_BARS)),
            (OLD_SIGN, "if(!window.__DEV){" + OLD_SIGN + "}" + signs),
            (OLD_BAR_W, "if(!window.__DEV)" + OLD_BAR_W.replace("})})}", ";else ") + NEW_BAR_W.format(y="ty+(window.__DEV===2?.185:.34)"))]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', default='/home/user/name-town/index.html')
    p.add_argument('-o')
    a = p.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n0 = s.count('\n')
    bad = 0
    for o, n in edits(1):
        c = s.count(o)
        print(f'{c}x {o[:60]!r}')
        bad |= c != 1
    if bad:
        sys.exit('anchor mismatch')
    if a.check:
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    for o, n in edits(a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

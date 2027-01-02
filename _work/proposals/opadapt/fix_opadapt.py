#!/usr/bin/env python3
"""[opadapt] the opening (「なまえがふってくる」) adapts to how fast the device draws it, and is short on a second visit.

  python3 fix_opadapt.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_opadapt.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  自動で軽く: the opening reads its own frame times as it plays (the median gap between frames over each second of its clock).
               Slower than 35 frames a second: it goes on drawn at a lower canvas resolution (1 canvas pixel per CSS pixel instead of 2),
               the same story and timing; the still last scene is drawn sharp again              (games' auto quality / dynamic resolution)
  --variant 2  1 + 自動で短く: slower than 10 frames a second: straight to the last scene (title and 「まちをつくる」) with a short fade
               (reduced motion already shows that scene still)                                  (OS reduced motion, YouTube 「スキップ」)
  --variant 3  1 + スキップボタン: on a slow device the small corner label turns into a 「スキップ」 pill with a fast-forward mark
               (a tap anywhere already skips; the pill only shows it)                           (Netflix 「イントロをスキップ」)
  --variant 4  2回目は短く: after the opening has been closed once (localStorage), it starts at the town rising: sun and bird already
               in the sky, about 4 s instead of 7                                                (app splash shown in full only on first launch)
  --variant 5  まとめ: 1 + 2 + 3 + 4

Variants 1-3 change nothing where the opening runs at 35 frames a second or more;
variant 4 changes nothing on a first visit. Every replacement is exact-once; the house() gable line is not touched.
"""
import argparse, sys

FLAGS = {0: None, 1: 'L:1,S:0,P:0,R:0', 2: 'L:1,S:1,P:0,R:0', 3: 'L:1,S:0,P:1,R:0', 4: 'L:0,S:0,P:0,R:1', 5: 'L:1,S:1,P:1,R:1'}

# CSS: the corner label as a 「スキップ」 pill (only when the opening is slow)
A_CSS = ".op.end .ops{opacity:0}\n"
N_CSS = (".op.end .ops{opacity:0}\n"
         "/* [opadapt] on a slow device the corner label becomes a 「スキップ」 pill (the tap still goes to the opening under it) */\n"
         ".op.slow .ops{display:inline-flex;align-items:center;gap:.3em;right:12px;top:12px;font-size:14px;font-weight:900;color:#2d2a24;background:#fffdf9;padding:7px 12px 7px 15px;box-shadow:0 2px 0 rgba(45,42,36,.16);animation:opsin .35s ease-out}"
         ".op.slow .ops svg{width:1em;height:1em}@keyframes opsin{from{opacity:0;transform:scale(.9)}}\n")

A_STATE = "  let T0=0,t=0,dpr=1,lay=null,raf=0,auto=0;"
N_STATE = """  /* [opadapt] OPA: L lighter on a slow device, S straight to the last scene on a very slow one, P the corner label a 「スキップ」 pill there,
     R a second visit starts at the town rising (OPK: set once the opening has been closed) */
  const OPA={%s},OPK='name-town-op',again=!!OPA.R&&(()=>{try{return !!localStorage.getItem(OPK)}catch(e){return false}})();
  let T0=0,t=again?3:0,dpr=1,lay=null,raf=0,auto=0,lv=0,pv=0,we=0,fq=[];"""

A_DPR = "dpr=Math.min(2,devicePixelRatio||1);"
N_DPR = "dpr=Math.min(OPA.L&&lv&&tt<DUR?1:2,devicePixelRatio||1);"

A_LOOP = "  const loop=now=>{raf=0;if(!W0.isConnected)return;const tt=Math.min(DUR,(now-T0)/1000);show(tt);if(tt<DUR)raf=requestAnimationFrame(loop)};"
N_LOOP = """  /* [opadapt] how fast this device draws the opening, read from its own frames as it plays (as games set their quality from the frame times):
     the median gap between frames over each second of its clock, so an odd long frame (fonts, the 3D set-up) does not decide it; a hidden page
     does not count. Slower than 35 frames a second: lighter, and the pill; slower than 10: the last scene */
  const pace=(now,tt)=>{const d=now-pv;pv=now;if(!we||document.hidden||d>1500){we=tt+1;fq=[];return false}fq.push(d);if(tt<we)return false;
    const m=fq.sort((a,b)=>a-b)[fq.length>>1];we=tt+1;fq=[];if(OPA.S&&m>100&&tt<DUR-1)return true;
    if(m>28&&!lv){lv=1;if(OPA.P){vp.classList.add('slow');vp.querySelector('.ops').innerHTML='スキップ<svg viewBox="0 0 20 20"><path fill="currentColor" d="M2 4.5 9.5 10 2 15.5zM10.5 4.5 18 10l-7.5 5.5z"/></svg>'}}return false};
  const loop=now=>{raf=0;if(!W0.isConnected)return;const tt=Math.min(DUR,(now-T0)/1000);
    if(pace(now,tt)){skip();[cv,cta].forEach(e=>e.animate([{opacity:0},{opacity:1}],{duration:450,easing:'ease-out'}));return}show(tt);if(tt<DUR)raf=requestAnimationFrame(loop)};"""

A_CLOSE = "W0.remove();under.forEach(e=>e.inert=false);"
N_CLOSE = "W0.remove();under.forEach(e=>e.inert=false);if(OPA.R)try{localStorage.setItem(OPK,'1')}catch(e){}"

A_START = "else{T0=performance.now();raf=requestAnimationFrame(loop)}})}"
N_START = "else{T0=performance.now()-t*1000;raf=requestAnimationFrame(loop)}})}"

EDITS = [(A_CSS, N_CSS), (A_STATE, N_STATE), (A_DPR, N_DPR), (A_LOOP, N_LOOP), (A_CLOSE, N_CLOSE), (A_START, N_START)]


def edits(flags):
    return [(a, b % flags if b is N_STATE else b) for a, b in EDITS]


def apply(src, variant):
    if FLAGS[variant] is None:
        return src
    for a, b in edits(FLAGS[variant]):
        assert src.count(a) == 1, (a[:80], src.count(a))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('--variant', type=int, default=5, choices=sorted(FLAGS))
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    bad = [(x[:70], src.count(x)) for x, _ in EDITS if src.count(x) != 1]
    if bad:
        print('anchor not found exactly once:', bad)
        sys.exit(1)
    if a.check:
        print('ok: all', len(EDITS), 'anchors found exactly once in', a.src)
        return
    out = apply(src, a.variant)
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, 'written to', a.out or a.src)


if __name__ == '__main__':
    main()

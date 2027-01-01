#!/usr/bin/env python3
"""[balconynarrow] A flat's two balconies on one floor stand .48 of the door wall's half width (hw, .30 to .37)
either side of its middle, each .30 wide with side panels reaching .151 from its own middle. Between the two inner
side panels that leaves .96*hw - .302: nothing at hw .3146 (a wall .629 wide), and on narrower walls the panels run
into each other, by up to 14 mm at hw .30; the two handrails (.31 wide) already overlap under hw .323.
A wall counts as narrow here when less than 2 cm would stay between the two balconies (.96*hw < .322, walls under
.671 wide); wider walls keep their .30 balconies as they are.
  --variant 1  one balcony right across on a narrow wall: one slab, one front panel and one handrail from the left
               balcony's outer end to the right one's, the two outer side panels, no inner ones; both glazed doors stay
  --variant 2  two balconies, each narrower on a narrow wall (.96*hw - .022 wide, .266 at the narrowest), still
               centred on its door, so 2 cm stay clear between their side panels (1.2 cm between the handrails)
No random draw is added, removed or moved. Needs [balconyjoin] (its anchors are that fix's lines).
Usage: fix_balconynarrow.py --variant 1|2 --src IN (--check | -o OUT)"""
import argparse, os, sys
S = "let [px,pz]=at(u,.0735);box(.3,.03,.153,px,y0+f*fh,pz,mix(stone,'#ffffff',.35),{},ry);"
F = "[px,pz]=at(u,.145);box(.3,.1,.012,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false);"
R = "[px,pz]=at(u,.145);box(.31,.012,.02,px,y0+f*fh+.13,pz,'#8a929c',{},ry,false);"
P = "[-1,1].forEach(e=>{[px,pz]=at(u+e*.145,.071);box(.012,.1,.148,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false)});return}"
V = {1: [(S, "/* [balconynarrow] a narrow wall (under 2 cm left between the two balconies) has one balcony right across: slab, front panel and rail are drawn once, with the first door, from one outer end to the other */const J=.96*hw<.322,bw=J?.96*hw+.3:.3,uc=J?0:u;let px,pz;if(!J||k===0){[px,pz]=at(uc,.0735);box(bw,.03,.153,px,y0+f*fh,pz,mix(stone,'#ffffff',.35),{},ry);"),
         (F, "[px,pz]=at(uc,.145);box(bw,.1,.012,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false);"),
         (R, "[px,pz]=at(uc,.145);box(bw+.01,.012,.02,px,y0+f*fh+.13,pz,'#8a929c',{},ry,false)}"),
         (P, "/* [balconynarrow] the joined balcony keeps only its outer side panel at each door */(J?[s]:[-1,1]).forEach(e=>{[px,pz]=at(u+e*.145,.071);box(.012,.1,.148,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false)});return}")],
     2: [(S, "/* [balconynarrow] on a narrow wall each balcony is narrower (still centred on its door), so 2 cm stay clear between the two */const bw=Math.min(.3,.96*hw-.022);let [px,pz]=at(u,.0735);box(bw,.03,.153,px,y0+f*fh,pz,mix(stone,'#ffffff',.35),{},ry);"),
         (F, "[px,pz]=at(u,.145);box(bw,.1,.012,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false);"),
         (R, "[px,pz]=at(u,.145);box(bw+.01,.012,.02,px,y0+f*fh+.13,pz,'#8a929c',{},ry,false);"),
         (P, "[-1,1].forEach(e=>{[px,pz]=at(u+e*(bw/2-.005),.071);box(.012,.1,.148,px,y0+f*fh+.03,pz,mix(o.wall,'#dfe7ee',.6),{},ry,false)});return}")]}
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--variant', type=int, choices=[1, 2], default=1)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for old, new in V[a.variant]:
        if t.count(old) != 1: sys.exit('anchor x%d: %s' % (t.count(old), old[:50]))
        t = t.replace(old, new)
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()

#!/usr/bin/env python3
"""Shop fronts on the ground floor of the flats: the lit display windows and the glazed door are softer at dusk/night (later_list 292).
Now the whole glazed front uses the windows' full glow (and the door is whitened on top), so it reads as a lightbox.
v1: the shop glass glows a little over half as strongly as a window, the door the same as the glass
v2: softer still, and the colour a deeper warm (like a shop with its interior lights dimmed after hours)
Both variants also drop the blank sign board over the awning (later_list 293).
usage: fix_shopfront.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A1="gl=lit?winLit:mix(glass,'#ffffff',.25),ge=lit?emis:{roughness:.2};"
A3="          [px,pz]=at(0,.012);box(w*.6,.08,.02,px,y0+.31,pz,mix(o.aw,'#ffffff',.7),{},ry,false)}});"
A2="lit?mix(winLit,'#ffffff',.2):mix(glass,'#ffffff',.4),ge);"
V={1:("#ffbf73",.55,"winLit"),2:("#f2a860",.4,"mix(winLit,'#e0a060',.3)")}
def apply(t,v):
    ec,k,col=V[v]
    for a in (A1,A2,A3):
        if t.count(a)!=1: sys.exit('anchor x%d'%t.count(a))
    t=t.replace(A1,"gl=lit?%s:mix(glass,'#ffffff',.25),ge=lit?{...emis,emissive:'%s',emissiveIntensity:emis.emissiveIntensity*%s}:{roughness:.2};/* [shopfront] a shop's glazing glows softer than a window: it is a large pane */"%(col,ec,k))
    t=t.replace(A2,"lit?gl:mix(glass,'#ffffff',.4),ge);")
    t=t.replace(A3,"          }});")  # the blank sign board over the awning is dropped (later_list 293)
    return t
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in V];print('check ok');sys.exit()
if not a.o or a.o==MAIN: sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

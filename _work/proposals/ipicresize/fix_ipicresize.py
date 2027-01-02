#!/usr/bin/env python3
"""説明画面：画面の縦横比を変えると、後ろの静止画（別の島）が一瞬見える件 (user 12/10).
1) the size change redraws the town in the same moment (ResizeObserver runs before paint), so the cleared canvas is never shown;
2) once the live demo island has been drawn, the still picture behind it is hidden (it keeps its space, so the card's size is unchanged).
Exact-once. usage: fix_ipicresize.py [--check] [--src FILE] -o OUT"""
import argparse,sys
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--src',default='/home/user/name-town/index.html');p.add_argument('-o');a=p.parse_args()
s=open(a.src,encoding='utf8').read()
R=[("new ResizeObserver(()=>{if(world)fit(false)}).observe(host);",
    "/* a new size clears the canvas: draw again at once, before the page is painted, so the picture behind it never shows through */new ResizeObserver(()=>{if(world){fit(false);if(!R3.busy&&!document.hidden&&onScreen)draw(performance.now())}}).observe(host);"),
   ("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;",
    "function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;draw(t)}\n  function draw(t){"),
   ("(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI()}",
    "(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI();\n    /* the demo picture's still image (another island) is only a stand-in until the live town has been drawn */{const im=host.parentNode.querySelector(':scope>img');if(im&&!im.hidden)im.style.visibility='hidden'}}")]
bad=0
for o,n in R:
    c=s.count(o);print(f'{c}x {o[:50]}');bad|=c!=1;s=s.replace(o,n)
if bad:sys.exit('anchor mismatch')
if a.check:sys.exit(0)
if not a.o:sys.exit('give -o OUT')
open(a.o,'w',encoding='utf8').write(s);print('wrote',a.o)

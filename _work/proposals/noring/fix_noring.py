#!/usr/bin/env python3
"""[noring] 「カードの時にでるこの円をなくしてみて」: the pulsing orange ring drawn on a thing's point while its card is open is taken out
(the element, its placing each frame, its removal, and its styles). The card's tail still points at the thing.
usage: fix_noring.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
E = [("\n.cor{position:absolute;left:-22px;top:-22px;width:44px;height:44px;border-radius:50%;border:3px solid #ff8a5c;box-shadow:0 0 12px rgba(255,170,90,.8);animation:coring 1.1s ease-out 2 both}\n@keyframes coring{from{opacity:1;scale:.3}to{opacity:0;scale:1.4}}", ""),
     ("{.coc button.pop{animation:none}.cor{animation:none;opacity:.9;scale:.8}}", "{.coc button.pop{animation:none}}"),
     ("\n.cor.cot2{animation:copulse 1.6s ease-out infinite}@keyframes copulse{0%{opacity:.95;scale:.45}70%{opacity:0;scale:1.25}100%{opacity:0;scale:1.25}}", ""),
     ("\n@media (prefers-reduced-motion:reduce){.cor.cot2{animation:none;opacity:.85;scale:.75}}", ""),
     ("let TT=null,HL=null,card=null,ring=null,rmo=null;", "let TT=null,HL=null,card=null,rmo=null;"),
     ("card=null;if(ring){ring.remove();ring=null}svg.innerHTML=''};", "card=null;svg.innerHTML=''};"),
     ("if(chip)chip.setAttribute('aria-pressed','true');if(pt&&!sky){ring=document.createElement('i');ring.className='cor cot2';L.appendChild(ring)}tplace()}", "if(chip)chip.setAttribute('aria-pressed','true');tplace()}"),
     ("the card at its thing (above it, or below near the top), the ring on the point; a thing", "the card at its thing (above it, or below near the top); a thing"),
     ("else if(!card.tap)pin(q0&&q0.in?q0:null);const q=card.vis&&!card.scr?card.at:null;\n      if(ring){ring.style.visibility=q?'visible':'hidden';if(q)ring.style.translate=`${q.x.toFixed(1)}px ${q.y.toFixed(1)}px`}\n", "else if(!card.tap)pin(q0&&q0.in?q0:null);\n")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

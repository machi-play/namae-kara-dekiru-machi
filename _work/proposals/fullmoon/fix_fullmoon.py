#!/usr/bin/env python3
"""月の夜は満月に: a night that is not 三 (crescent) or 朔 (no moon) shows a full moon instead of the fat crescent.
v1: a plain full disc with faint grey maria (the うさぎ of the Japanese moon), the same soft glow.
v2: as v1, with a slightly wider, softer halo round it (a bright full-moon night)."""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town/index.html')
OLD="h.globalCompositeOperation='destination-out';/* the cut is on the left, so the lit side faces the sun that has set on the right (an evening moon, as the comet's tails have it) */h.beginPath();T.cv.has('crescent')?h.arc(112,120,38,0,7):h.arc(106,114,36,0,7);h.fill();"
NEW="if(T.cv.has('crescent')){h.globalCompositeOperation='destination-out';/* the cut is on the left, so the lit side faces the sun that has set on the right (an evening moon, as the comet's tails have it) */h.beginPath();h.arc(112,120,38,0,7);h.fill()}\n        else{/* 満月: the full disc with its faint grey maria (the rabbit pounding mochi, as seen from Japan), soft-edged */h.globalCompositeOperation='source-atop';h.filter='blur(2.5px)';h.fillStyle='rgba(150,140,120,.32)';[[118,116,11],[131,111,8],[140,122,9],[124,131,8],[110,128,6],[136,138,6],[146,132,5]].forEach(([x,y,r])=>{h.beginPath();h.arc(x,y,r,0,7);h.fill()});h.filter='none'}"
HALO_OLD="[[0,.13],[.2,.07],[.45,.025],[.75,.006],[1,0]].forEach(([s,a])=>hg.addColorStop(s,`rgba(255,246,214,${a})`))"
HALO_NEW="(T.cv.has('crescent')?[[0,.13],[.2,.07],[.45,.025],[.75,.006],[1,0]]:[[0,.18],[.2,.1],[.45,.035],[.75,.009],[1,0]]).forEach(([s,a])=>hg.addColorStop(s,`rgba(255,246,214,${a})`))"
HG_OLD="const hg=g.createRadialGradient(146,140,10,146,140,110);"
HG_NEW="const hg=T.cv.has('crescent')?g.createRadialGradient(146,140,10,146,140,110):g.createRadialGradient(128,128,10,128,128,120);"
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--variant',default='1',choices=['1','2']);ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
E=[(OLD,NEW)]+([(HG_OLD,HG_NEW),(HALO_OLD,HALO_NEW)] if a.variant=='2' else [(HG_OLD,HG_NEW)])
for o,n in E:
  if s.count(o)!=1:sys.exit('anchor count %d: %s'%(s.count(o),o[:50]))
  s=s.replace(o,n)
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o)==MAIN:sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)

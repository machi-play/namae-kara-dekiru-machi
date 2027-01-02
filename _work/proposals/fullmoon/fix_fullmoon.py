#!/usr/bin/env python3
"""月の夜は満月に: a night that is not 三 (crescent) or 朔 (no moon) shows a full moon instead of the fat crescent.
v1: a plain full disc with faint grey maria (the うさぎ of the Japanese moon), the same soft glow.
v2: as v1, with a slightly wider, softer halo round it (a bright full-moon night).
v3: as v1, but the grey patches follow the real moon's seas as seen with north up (Imbrium, Serenitatis, Tranquillitatis, Crisium,
    Fecunditatis, Nectaris, Procellarum, Nubium, Humorum, Frigoris) and Tycho is a small pale dot."""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town/index.html')
OLD="h.globalCompositeOperation='destination-out';/* the cut is on the left, so the lit side faces the sun that has set on the right (an evening moon, as the comet's tails have it) */h.beginPath();T.cv.has('crescent')?h.arc(112,120,38,0,7):h.arc(106,114,36,0,7);h.fill();"
NEW="if(T.cv.has('crescent')){h.globalCompositeOperation='destination-out';/* the cut is on the left, so the lit side faces the sun that has set on the right (an evening moon, as the comet's tails have it) */h.beginPath();h.arc(112,120,38,0,7);h.fill()}\n        else{/* 満月: the full disc with its faint grey maria (the rabbit pounding mochi, as seen from Japan), soft-edged */h.globalCompositeOperation='source-atop';h.filter='blur(2.5px)';h.fillStyle='rgba(150,140,120,.32)';[[118,116,11],[131,111,8],[140,122,9],[124,131,8],[110,128,6],[136,138,6],[146,132,5]].forEach(([x,y,r])=>{h.beginPath();h.arc(x,y,r,0,7);h.fill()});h.filter='none'}"
HALO_OLD="[[0,.13],[.2,.07],[.45,.025],[.75,.006],[1,0]].forEach(([s,a])=>hg.addColorStop(s,`rgba(255,246,214,${a})`))"
HALO_NEW="(T.cv.has('crescent')?[[0,.13],[.2,.07],[.45,.025],[.75,.006],[1,0]]:[[0,.18],[.2,.1],[.45,.035],[.75,.009],[1,0]]).forEach(([s,a])=>hg.addColorStop(s,`rgba(255,246,214,${a})`))"
HG_OLD="const hg=g.createRadialGradient(146,140,10,146,140,110);"
HG_NEW="const hg=T.cv.has('crescent')?g.createRadialGradient(146,140,10,146,140,110):g.createRadialGradient(128,128,10,128,128,120);"
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--variant',default='1',choices=['1','2','3']);ap.add_argument('--check',action='store_true');a=ap.parse_args()
RND="[[118,116,11],[131,111,8],[140,122,9],[124,131,8],[110,128,6],[136,138,6],[146,132,5]].forEach(([x,y,r])=>{h.beginPath();h.arc(x,y,r,0,7);h.fill()});h.filter='none'}"
REAL="/* the real seas, north up; x,y,rx,ry in disc radii */[[-.25,-.5,.3,.26],[.27,-.45,.17,.17],[.5,-.15,.2,.17],[.8,-.3,.08,.11],[.72,.08,.11,.16],[.52,.27,.09,.09],[-.62,-.2,.2,.4],[-.32,0,.2,.14],[-.22,.35,.2,.17],[-.6,.4,.1,.1],[.05,-.22,.08,.07],[-.05,-.8,.38,.045]].forEach(([x,y,rx,ry])=>{h.beginPath();h.ellipse(128+x*40,128+y*40,rx*40,ry*40,0,0,7);h.fill()});h.filter='blur(1px)';h.fillStyle='rgba(255,252,236,.8)';h.beginPath();h.arc(123,155,1.8,0,7);h.fill();/* Tycho */h.filter='none'}"
if a.variant=='3':
  if NEW.count(RND)!=1:sys.exit('moon pattern anchor')
  NEW=NEW.replace(RND,REAL)
s=open(a.src,encoding='utf-8').read()
E=[(OLD,NEW)]+([(HG_OLD,HG_NEW),(HALO_OLD,HALO_NEW)] if a.variant=='2' else [(HG_OLD,HG_NEW)])
for o,n in E:
  if s.count(o)!=1:sys.exit('anchor count %d: %s'%(s.count(o),o[:50]))
  s=s.replace(o,n)
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o)==MAIN:sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)

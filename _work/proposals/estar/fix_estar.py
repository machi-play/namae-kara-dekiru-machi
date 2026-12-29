#!/usr/bin/env python3
"""一番星を小さく: v1 = 今の0.75倍, v2 = 今の0.6倍 (the star's angular size st.userData.ang)."""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town/index.html')
OLD="st.userData.ang=N*.091/fitD/* [estar] 0.7x of .13 */"
NEW={'1':"st.userData.ang=N*.068/fitD/* [estar] 0.75x of .091 */",'2':"st.userData.ang=N*.055/fitD/* [estar] 0.6x of .091 */"}
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--variant',default='1',choices=NEW);ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
if s.count(OLD)!=1:sys.exit('anchor count %d'%s.count(OLD))
s=s.replace(OLD,NEW[a.variant])
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o)==MAIN:sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)

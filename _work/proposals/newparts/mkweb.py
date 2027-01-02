#!/usr/bin/env python3
"""Builds one artifact folder per theme: web/<theme>/index.html (cards, live app, pictures, checks for that theme only)
+ a copy of <theme>.html + img/*.jpg from the shots listed in web_imgs.json.   usage: mkweb.py [train fire misc]"""
import json,os,shutil,sys
from PIL import Image
D='/home/user/proposals/newparts';SP='/tmp/claude-0/s/053378638906/scratchpad'
IMGS=json.load(open(D+'/web_imgs.json',encoding='utf-8'))   # [[theme, shot file (in SP), caption], ...]
CHK=json.load(open(D+'/web_checks.json',encoding='utf-8'))  # {theme: html}
META={'train':('電車まわりの比較','名前からできるまちの電車・駅・踏切をまとめて直した試作の比較ページ。今のアプリと直した後を、踏切警標・方向指示器・遮断機の三つの案と並べ、動く町と写真で昼と夜を見比べる。黄色と黒の踏切のしまを合図にした、駅の掲示板のような画面。',
   '電車・駅・踏切の直しをまとめて入れた試作です。「0 現在」は今のアプリそのまま、1〜3は直しを全部入れたうえで踏切の形だけがちがいます。'),
 'fire':('花火まわりの比較','名前からできるまちの花火を直した試作の比較ページ。冬は「冬花火」として屋形船とちょうちんを出さず、打ち上げ場所を台船・河原や岸壁・台船と見物の船の三つの案で、夏の夜と冬の夜に見比べる。踏切のような黄色と黒のしまを合図にした画面。',
   '花火の直しを入れた試作です。「0 現在」は今のアプリそのまま、1〜3は冬の直しを入れたうえで打ち上げ場所だけがちがいます（4は今の屋形船に橋よけだけ）。下の「E」で花火の開き方（カメラ向きの円盤か、立体か）を切りかえられます。'),
 'misc':('五重塔と煙突の比較','名前からできるまちの五重塔の夜の明かりと、家の煙突を見比べる試作ページ。五重塔は窓を光らせる今の形と、下からのライトアップ・軒下の明かり・明かりなしの案。煙突は減らす案、室外機と換気フード、太陽光パネルとテレビアンテナの案。',
   '五重塔の夜（A）と家の煙突（D）の試作です。どちらも「0 現在」は今のアプリそのままです。')}
T0=open(D+'/web_tpl.html',encoding='utf-8').read()
for th in (sys.argv[1:] or ['train','fire','misc']):
  W=f'{D}/web/{th}';os.makedirs(W+'/img',exist_ok=True)
  for f in os.listdir(W+'/img'):os.remove(W+'/img/'+f)
  pics=[]
  for i,(t,src,cap) in enumerate(IMGS):
    if t!=th:continue
    nm=f'{th}_{i:02d}.jpg';Image.open(SP+'/'+src).convert('RGB').save(W+'/img/'+nm,quality=82,optimize=True);pics.append([t,'img/'+nm,cap])
  shutil.copy(D+f'/{th}.html',W+f'/{th}.html')
  cfg=json.load(open(D+f'/src/{th}_cfg.json',encoding='utf-8'))
  title,search,lead=META[th]
  data=dict(only=th,cfg={th:{'topics':cfg['topics']}},pics=pics,chk={th:CHK.get(th,'')})
  T=T0.replace('/*TITLE*/',title).replace('/*SEARCH*/',search).replace('/*LEAD*/',lead)
  T=T.replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
  open(W+'/index.html','w',encoding='utf-8').write(T);print(th,'ok',len(pics),'pics')

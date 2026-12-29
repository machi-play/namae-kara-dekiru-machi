import re,hashlib
src=open('/home/user/proposals/title/index.orig.html',encoding='utf-8').read()
d='/home/user/proposals/title/src/'
import os
SHIFT=os.environ.get('SHIFT','.08');P2=os.environ.get('P2DIV','16')
css=open(d+'cmp.css',encoding='utf-8').read().replace('P2DIV',P2);panel=open(d+'cmp_panel.html',encoding='utf-8').read();js=open(d+'cmp.js',encoding='utf-8').read()
s=src.replace('<title>名前からできるまち</title>','<title>タイトル 比較</title>\n<meta name="claude:search" content="A comparison page for the title of a picture-book app that builds a 3D town from a name. A small panel at the top switches between six title designs, four phone title sizes, five phone stage sizes and two camera fits, shown live above the working 3D town.">',1)
assert s!=src
s2=s.replace('</head>','<style id="cmp-css">\n'+css+'</style>\n</head>',1)
s3=s2.replace('<body>\n','<body>\n'+panel,1)
OLD="const t=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),need=Math.max(N*1.08/(2*t),N*1.5/(2*t*camera.aspect));"
NEW=OLD+"\n    /* a stage taller than wide (phones): the island is held by the width, so the extra height was all sky below it; shift the picture down so the island sits a little below the middle, between the sign and the buttons (0 on a square or wide stage: desktop unchanged) */\n    const tall=document.documentElement.dataset.fit==='old'?0:THREE.MathUtils.clamp((h/w-1)/.25,0,1);if(tall>0)camera.setViewOffset(w,h,0,-SHIFT*tall*h,w,h);else camera.clearViewOffset();"
assert s3.count(OLD)==1
s3=s3.replace(OLD,NEW.replace('SHIFT',SHIFT))
s3=s3.replace("new ResizeObserver(()=>{if(world)fit(false)}).observe(host);","new ResizeObserver(()=>{if(world)fit(false)}).observe(host);window.__refit=()=>{if(world)fit(false)};/* comparison page only */",1)
s4=s3.replace('<script type="importmap">',js+'\n<script type="importmap">',1)
assert s!=s2!=s3!=s4
open('/home/user/proposals/title/index.html','w',encoding='utf-8').write(s4)
print('ok',len(s4))

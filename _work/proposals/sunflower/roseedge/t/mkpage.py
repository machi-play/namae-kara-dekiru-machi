# builds roseedge/page: index.html from the landing template, v*.html = the four builds with the autogo hook
import json, re, shutil
R='/home/user/proposals/sunflower/roseedge/'
T=open('/home/user/proposals/landing/pk/page/index.html',encoding='utf-8').read()
AG=open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html',encoding='utf-8').read()
C=[["v0","0 現在","いまのバラ園。道のふちどりがあるところとないところがあり、アーチは緑の玉が積み重なった柱で、人がくぐれない"],
   ["v1","案1 ぐるりと囲う＋アーチ","花壇のまわりの道を、低いふちどりで一続きにぐるりと囲う。通りからの道も両側に同じふちどり。人がくぐれる丸いアーチをひとつ。参考：神代植物公園のばら園の散歩道、京成バラ園のアーチ"],
   ["v2","案2 ぐるりと囲う＋アーチのトンネル","ふちどりは案1と同じ。丸いアーチを三つ並べて、短いトンネルにする。参考：花フェスタ記念公園のバラのトンネル"],
   ["v3","案3 囲わない＋アーチ","ふちどりをなくし、道が芝生とそのまま平らにつながる。アーチは案1と同じ。参考：旧古河庭園の洋風庭園の道"]]
S=[["薔薇","薔薇","2000-05-01"],["薔薇（秋生まれ）","薔薇","2000-10-15"],["薔薇（冬生まれ）","薔薇","2000-01-15"],["ばら","ばら","2000-05-01"],["野薔薇","野薔薇","2000-05-01"]]
a='const C='; i=T.index(a); j=T.index('\nconst v=',i)
T=T[:i]+'const C='+json.dumps(C,ensure_ascii=False)+',S='+json.dumps(S,ensure_ascii=False)+';'+T[j:]
T=re.sub(r'<title>.*?</title>','<title>バラ園の道のふちとアーチ：比べる</title>',T)
assert T.count('k=C.some(c=>c[0]===a)?a:C[1][0]')==1
T=T.replace('k=C.some(c=>c[0]===a)?a:C[1][0]','k=C.some(c=>c[0]===a)?a:C[0][0]')
open(R+'page/index.html','w',encoding='utf-8').write(T)
for k,f in [('v0','base'),('v1','e1a1'),('v2','e1a2'),('v3','e2a1')]:
    h=open(R+'w/'+f+'.html',encoding='utf-8').read();assert h.count('</body>')==1
    open(R+'page/'+k+'.html','w',encoding='utf-8').write(h.replace('</body>',AG+'</body>'))
print('ok')

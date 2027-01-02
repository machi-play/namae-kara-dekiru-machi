import json,base64,sys
D='/tmp/claude-0/s/639608065090/scratchpad/tune/'
import os
ext='png'
towns=[('kumo','2文字・雲と鳥'),('yui','4文字・ふたり'),('yama','長いふたりの名前'),('ken','ひとり・雲あり')]
out=[]
for tag,note in towns:
    if not os.path.exists(D+'t1_%s.json'%tag): print('MISSING',tag); continue
    j=json.load(open(D+'t1_%s.json'%tag)); i=j['info']; fx=i['fx']
    b=open(D+'t1_%s_low.png'%tag,'rb').read()
    out.append({'tag':tag,'name':i['name'],'who':i['who'],'note':note,'cloud':'none' if 'nocloud' in fx else 'broken' if 'brokencloud' in fx else 'two',
                'birds':j['birds'] if i['birds'] else None,'low':'data:image/%s;base64,'%ext+base64.b64encode(b).decode()})
    print(tag,i['name'],i['who'],i['time'],i['season'],fx,j['birds'],len(b))
t=open(D+'template.html',encoding='utf-8').read()
t=t.replace('@@FONT@@',base64.b64encode(open(D+'zmg900.woff2','rb').read()).decode()).replace('@@TOWNS@@',json.dumps(out,ensure_ascii=False))
open('/tmp/claude-0/s/639608065090/scratchpad/tunepage/index.html','w',encoding='utf-8').write(t); print(len(t.encode()))

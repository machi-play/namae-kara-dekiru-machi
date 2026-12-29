#!/usr/bin/env python3
"""koicard test page: v0 = main as it is; v1..v3 = main + fix_gardenpond.py --variant 3 (錦鯉5ひき) + fix_koicard.py:
v1 少し深く＋四角い窓 (--look 1 --window square), v2 水の色をかぶせる＋四角い窓 (--look 2 --window square), v3 少し深く＋格子の窓 (--look 1 --window lattice).
Each gets the autogo script just before </body>. Never writes under /home/user/name-town."""
import json,os,re,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__));MAIN='/home/user/name-town/index.html';FG=os.path.join(D,'..','fix_gardenpond.py');FK=os.path.join(D,'fix_koicard.py')
AG=open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html',encoding='utf8').read()
W=os.path.join(D,'work');P=os.path.join(D,'page');os.makedirs(W,exist_ok=True);os.makedirs(P,exist_ok=True)
def run(*a):subprocess.run([sys.executable,*a],check=True,stdout=subprocess.DEVNULL)
b3=os.path.join(W,'b_v3pk2.html');run(FG,'--variant','3','--src',MAIN,'-o',b3)
B={'v0':MAIN}
for k,l,w in [('v1','1','square'),('v2','2','square'),('v3','1','lattice')]:
    o=os.path.join(W,'b_'+k+'.html');run(FK,'--look',l,'--window',w,'--src',b3,'-o',o);B[k]=o
for k,f in B.items():
    t=open(f,encoding='utf8').read();assert t.count('</body>')==1
    out=os.path.join(P,k+'.html');assert not os.path.realpath(out).startswith('/home/user/name-town/')
    open(out,'w',encoding='utf8').write(t.replace('</body>',AG+'</body>'));print('wrote',out)
C=[["v0","0 現在","鯉は色の玉にしっぽがついた形。鯉をさわってもカードは出ない。雪見灯籠の火袋は、穴のない白い箱"],
 ["v1","案1 少し深く・四角い窓","錦鯉5ひきを今より少し深く泳がせ、水の色がうすくかかる。鯉をさわると、その鯉の品種のカードが出る。水面をさわると鯉が寄ってくる。雪見灯籠の火袋に、前とうしろへぬける四角い窓。参考：上から見た池の錦鯉、四角い火口の雪見灯籠"],
 ["v2","案2 水の色をかぶせる・四角い窓","案1より水の色を強くかぶせ、池の底に鯉のうすいかげが落ちる。カードと鯉の寄り方は案1と同じ。灯籠も案1と同じ四角い窓。参考：澄んだ池の底に落ちる鯉のかげ"],
 ["v3","案3 少し深く・格子の窓","鯉の見え方とカードは案1と同じ。雪見灯籠の火袋の窓を、丸い穴に石の格子を組んだ形にする。参考：丸窓に格子のある雪見灯籠"]]
S=[["池が丘（7月・昼）","池","2000-07-10"],["蓮町（7月・昼）","蓮","2000-07-10"],["池夕（7月・夕方・灯籠は少し下から）","池夕","2000-07-10"],["池月（7月・夜・灯籠は少し下から）","池月","2000-07-10"]]
t=open('/home/user/proposals/landing/pk/page/index.html',encoding='utf8').read()
t,n=re.subn(r'const C=.*?;\nconst v=',lambda m:'const C='+json.dumps(C,ensure_ascii=False)+',S='+json.dumps(S,ensure_ascii=False)+';\nconst v=',t,count=1,flags=re.S);assert n==1
t,n=re.subn(r'<title>.*?</title>','<title>池の鯉のカードと雪見灯籠：比べる</title>',t,count=1);assert n==1
a='k=C.some(c=>c[0]===a)?a:C[1][0]';assert t.count(a)==1;t=t.replace(a,'k=C.some(c=>c[0]===a)?a:C[0][0]')
open(os.path.join(P,'index.html'),'w',encoding='utf8').write(t);print('wrote index')

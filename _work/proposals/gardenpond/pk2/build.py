#!/usr/bin/env python3
"""pk2 test page: v0 = main as it is; v1 = main (which already has the lotus 案2) + fix_gardenpond.py --variant 3 (new 案1); v2 = main + --variant 4 (new 案2).
Each gets the autogo script (builds the town in the #hash) just before </body>. Also writes work/b_old1.html (main + the pk 案1 koi, --variant 1) for the sheet.
Never writes under /home/user/name-town."""
import os,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__));MAIN='/home/user/name-town/index.html';FG=os.path.join(D,'..','fix_gardenpond.py');FL='/home/user/proposals/lotus/fix_lotus.py'
AG=open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html',encoding='utf8').read()
W=os.path.join(D,'work');P=os.path.join(D,'page');os.makedirs(W,exist_ok=True);os.makedirs(P,exist_ok=True)
def run(*a):subprocess.run([sys.executable,*a],check=True,stdout=subprocess.DEVNULL)
B={'v0':MAIN}
for k,v in [('v1','3'),('v2','4'),('old1','1')]:
    o=os.path.join(W,'b_'+k+'.html');run(FG,'--variant',v,'--src',MAIN,'-o',o);B[k]=o
for k in ['v0','v1','v2']:
    t=open(B[k],encoding='utf8').read()
    assert t.count('</body>')==1
    out=os.path.join(P,k+'.html');assert not os.path.realpath(out).startswith('/home/user/name-town/')
    open(out,'w',encoding='utf8').write(t.replace('</body>',AG+'</body>'));print('wrote',out)

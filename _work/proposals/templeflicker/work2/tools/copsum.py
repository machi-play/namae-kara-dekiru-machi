# python3 copsum.py base v1 v2 ... : coplanar pair kinds (by source snippet) per variant, and the kinds new against base
import json,collections,re,sys
def load(v):
  H=open(f'v{v}_inst.html',encoding='utf-8').read().split('\n')
  def sn(s):
    f,l,c=s.split(':')[-3:];t=H[int(l)-1][max(0,int(c)-1):int(c)+70];return re.sub(r'\s+',' ',t)
  R=json.load(open(f'cp{v}.json'));C=collections.Counter()
  for t,ps in R.items():
    if isinstance(ps,dict):print('ERR',v,t,ps);continue
    for p in ps:C[tuple(sorted([sn(p['a']),sn(p['b'])]))]+=1
  return C
b=sys.argv[1];C0=load(b)
for v in [b]+sys.argv[2:]:
  C=load(v);print('== v%s pairs %d'%(v,sum(C.values())))
  for k,n in C.most_common():print('  ',n,'|',k[0][:70],'||',k[1][:70])
  if v!=b:
    new=[k for k in C if k not in C0];print('  new kinds vs v%s: %d'%(b,len(new)))
    for k in new:print('   NEW',C[k],k)

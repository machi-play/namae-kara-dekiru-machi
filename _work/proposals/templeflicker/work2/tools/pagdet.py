import json,sys,collections
H=open(sys.argv[2],encoding='utf-8').read().split('\n')
L=[i+1 for i,l in enumerate(H) if 'PM.forEach((l,c)=>add(BGU.mergeGeometries' in l]
C=collections.Counter();n=0
for p in json.load(open(sys.argv[1])):
  la=int(p['a'].split(':')[-2]);lb=int(p['b'].split(':')[-2])
  if la in L or lb in L:
    n+=1;bb=p['bb'];C[(tuple(p['n']),round(bb[4]-bb[1],4),round(max(bb[3]-bb[0],bb[5]-bb[2]),4),round(bb[1],3))]+=1
print('pagoda tri pairs',n)
for k,v in C.most_common(40):print(v,k)

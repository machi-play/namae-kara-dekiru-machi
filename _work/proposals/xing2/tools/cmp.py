import json,sys
A={(r['n'],r['bd']):r for r in json.load(open(sys.argv[1])) if 'chk' in r};B={(r['n'],r['bd']):r for r in json.load(open(sys.argv[2])) if 'chk' in r}
tot={'S':0,'P':0,'N':0};kinds={}
for k in B:
  if k not in A:continue
  for f,lab in [('sameK','S'),('pierceK','P'),('nnK','N')]:
    if f not in A[k]['chk'] or f not in B[k]['chk']:continue
    a=A[k]['chk'][f];b=B[k]['chk'][f]
    for kk in set(a)|set(b):
      if lab=='S' and not kk.startswith('S'):continue
      d=b.get(kk,0)-a.get(kk,0)
      if d>0:tot[lab]+=d;kinds[(lab,kk)]=kinds.get((lab,kk),0)+d
print(tot);[print(k,v) for k,v in sorted(kinds.items(),key=lambda x:-x[1])[:40]]

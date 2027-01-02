# python3 cmpcop.py base.json new.json : coplanar pairs in new that base (same towns) does not have, and floating hits
import json,collections,sys
a={r['n']+r['bd']:r for r in json.load(open(sys.argv[1]))};b={r['n']+r['bd']:r for r in json.load(open(sys.argv[2]))}
new=0
for k,r in b.items():
  if r.get('fail'):print('fail',k);continue
  d=collections.Counter(r.get('cop',[]))-collections.Counter(a[k].get('cop',[]))
  if d:new+=sum(d.values());print(k,r['lmReq'],dict(d))
print('new pairs',new,'| floating',sum(len(r.get('float',[])) for r in b.values()),[ (r['lmReq'],len(r['float'])) for r in b.values() if r.get('float')])

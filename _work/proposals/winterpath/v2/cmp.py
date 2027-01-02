import json,collections,sys
B='/tmp/claude-0/s/053378638906/scratchpad/wp2/'
g0={r['n']:r for r in json.load(open(B+'g0h.json')) if 'info' in r}
for f in sys.argv[1:]:
  g=json.load(open(B+f));new=0;cmp=0;unk=0;tot=0
  for r in g:
    if 'info' not in r or not r['cop']:continue
    tot+=len(r['cop'])
    if r['n'] in g0: cmp+=1;new+=sum((collections.Counter(r['cop'])-collections.Counter(g0[r['n']]['cop'])).values())
    else: unk+=len(r['cop']);print(' no baseline:',r['n'],r['info']['lm'],len(r['cop']))
  print(f,'towns',len(g),'fails',sum('fail' in r for r in g),'errs',sum(len(r.get('errs',[])) for r in g),'slabs',sum(r.get('slabs',0) for r in g),'float',sum(len(r.get('float',[])) for r in g),'cop',tot,'new vs main',new,'unbaselined',unk)

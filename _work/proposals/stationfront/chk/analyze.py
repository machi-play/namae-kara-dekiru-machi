import json,sys,collections
rows=[]
for f in sys.argv[1:]:
  try: rows+=json.load(open(f))
  except Exception as e: print('skip',f,e)
by=collections.defaultdict(dict)
for x in rows: by[x['t']['n']][x['v']]=x
S=collections.defaultdict(lambda: collections.Counter());det=collections.defaultdict(list)
towns=[t for t in by if 0 in by[t] and not by[t][0]['r'].get('nost')]
print('towns with station',len(towns),'of',len(by),[t for t in by if t not in towns])
for t in towns:
  b=by[t][0]['r'];pb=set((p[0],p[1],tuple(p[3])) for p in b['pierce'])
  for v,x in sorted(by[t].items()):
    if 'err' in x: S[v]['err']+=1;det[v].append((t,'ERR',x['err']));continue
    r=x['r'];c=S[v];c['n']+=1;c['errs']+=len(r['errs'])
    if r['errs']: det[v].append((t,'errs',r['errs'][:2]))
    st0,st=b['static'],r['static']
    if len(st0)!=len(st): c['streamDiff']+=1;det[v].append((t,'nobj',len(st0),len(st)))
    else:
      d=sum(1 for a,bb in zip(st0,st) if a and bb and a!=bb);c['streamDiff']+=d>0
      if d: det[v].append((t,'stream',d))
    K=lambda p:(tuple(p['at']),tuple(p['n']),p['area']);k0=collections.Counter(K(p) for p in b['copl']);k1=collections.Counter(K(p) for p in r['copl'] if not(p['sa'] or p['sb']));extra=k1-k0;new=[p for p in r['copl'] if p['sa'] or p['sb']]+[{'sa':None,'sb':None,'at':list(k[0]),'n':list(k[1]),'area':k[2]} for k in extra.elements()];c['copl']+=len(new)
    for p in new: det[v].append((t,'copl',p['sa'],p['sb'],p['at'],p['n'],p['area']))
    c['float']+=len(r['floating']);[det[v].append((t,'float',f)) for f in r['floating']]
    np_=[p for p in r['pierce'] if (p[0] if p[0]=='house' else 'x',p[1],tuple(p[3])) not in pb and not (p[0]=='house' and (p[0],p[1],tuple(p[3])) in pb)]
    np_=[p for p in r['pierce'] if not any(p[1]==q[1] and tuple(p[3])==q[2] for q in pb)]
    c['pierce']+=len(np_);[det[v].append((t,'pierce',p)) for p in np_]
    c['walkFail']+=not r['walk'];c['bfFail']+=not r['walkBF'];c['fitBad']+=sum(1 for f in r['fit'] if not f['ok'])
    c['dTris']+=r['gTris']-b['gTris'];c['dMesh']+=r['gMesh']-b['gMesh'];c['dCalls']+=r['calls']-b['calls'];c['dMats']+=r['gMats']-b['gMats']
for v in sorted(S):
  c=S[v];n=max(c['n'],1);print(f"v{v} n={c['n']} errs={c['errs']} err={c['err']} streamDiff={c['streamDiff']} newCopl={c['copl']} float={c['float']} newPierce={c['pierce']} walkFail={c['walkFail']} bfFail={c['bfFail']} fitBad={c['fitBad']} dTris/town={c['dTris']/n:.0f} dMesh={c['dMesh']/n:.1f} dCalls={c['dCalls']/n:.1f} dMats={c['dMats']/n:.1f}")
for v in sorted(det):
  for d in det[v][:15]: print(' v',v,d)

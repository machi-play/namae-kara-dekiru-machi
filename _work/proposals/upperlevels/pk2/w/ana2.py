import json,sys
R={v:json.load(open(f'n{v}.json')) for v in ['0','1','2','p','c1','c2']}
def B(cells):return {(c[0],c[1]):c for c in cells if c[4]=='b'}
tot={k:0 for k in ['1','2','p','c1','c2']};sub=True;adj=dict(tot);rows=[]
for tag,r0 in R['0'].items():
    if tag.startswith('__'):continue
    if r0['ter']!='丘の上':continue
    b0=B(r0['cells']);new={}
    for v in ['1','2','p','c1','c2']:
        bv=B(R[v][tag]['cells']);n={k:c for k,c in bv.items() if k not in b0};new[v]=n
        tot[v]+=len(n)
        # side by side at same level
        adj[v]+=sum(1 for (i,j),c in n.items() for a,b in((1,0),(0,1)) if (i+a,j+b) in n and n[(i+a,j+b)][2]==c[2])
        # other cells changed?
        oth=sum(1 for x,y in zip(r0['cells'],R[v][tag]['cells']) if x!=y and (x[0],x[1]) not in n)
        if oth: print('other cells changed',tag,v,oth)
    if not set(new['2'])<=set(new['1']):sub=False
    rows.append((tag,r0['name'],{k:len(x) for k,x in new.items()}))
for r in rows:print(*r)
print('total',tot,'subset',sub,'side-by-side',adj)
print('errs',[R[v]['__errs'] for v in R])

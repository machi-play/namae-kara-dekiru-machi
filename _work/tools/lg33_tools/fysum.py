# python3 fysum.py fy.json [exclude_tags,...] : totals of an edd2 run (errors, failures, unreachable doors, level jumps, wall flights, sunk/bare/off, meeting flights)
import json,sys
R=json.load(open(sys.argv[1]));X=set(sys.argv[2].split(',')) if sys.argv[2:] else set()
t=dict(towns=0,errs=0,fail=0,unreach=0,lvjump=0,fl=0,sunk=0,bare=0,off=0,pairs=0);tw={k:set() for k in ('sunk','bare','off','pairs','unreach')}
for k,v in R.items():
    if k in X:continue
    t['towns']+=1;t['errs']+=len(v.get('errs',[]))
    if v.get('fail') or 'r' not in v:t['fail']+=1;continue
    r=v['r'];t['unreach']+=len(r['d']['unreach']);t['lvjump']+=len(r['d']['lvjump']);t['fl']+=r['e']['fl']
    for q in ('sunk','bare','off'):t[q]+=len(r['e'][q]);(tw[q].add(k) if r['e'][q] else 0)
    t['pairs']+=len(r['l']['pairs']);(tw['pairs'].add(k) if r['l']['pairs'] else 0);(tw['unreach'].add(k) if r['d']['unreach'] else 0)
print(t,{q:len(s) for q,s in tw.items()})

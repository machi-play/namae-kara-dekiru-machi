import json,sys
def anal(fn):
    d=json.load(open(fn));ev=d['traceEvents'] if isinstance(d,dict) else d
    from collections import Counter
    c=Counter((e['pid'],e['tid']) for e in ev if e.get('name')=='FunctionCall');pid,tid=c.most_common(1)[0][0]
    main=[e for e in ev if e['pid']==pid and e['tid']==tid and e.get('ph')=='X']
    js=[e for e in main if e['name'] in('FireAnimationFrame','TimerFire','EventDispatch','FunctionCall','V8.GCFinalizeMC','MajorGC','MinorGC')]
    # top-level js: not contained in another js event
    js.sort(key=lambda e:(e['ts'],-e.get('dur',0)));top=[];end=-1
    for e in js:
        if e['ts']>=end: top.append(e);end=e['ts']+e.get('dur',0)
    fin=[e for e in main if e['name']=='FunctionCall' and e.get('args',{}).get('data',{}).get('functionName')=='fin']
    f=fin[0] if fin else None
    t0=top[0]['ts']
    pre=[e for e in top if f and e['ts']<f['ts']];post=[e for e in top if f and e['ts']>f['ts']+f['dur']-1]
    mx=lambda L:max([e.get('dur',0) for e in L]+[0])/1000
    return dict(fin=f['dur']/1000 if f else None,overlay_max=mx(pre),overlay_n50=sum(e.get('dur',0)>50000 for e in pre),visible_max=mx(post),visible_n50=sum(e.get('dur',0)>50000 for e in post),
      visible_top=sorted([round(e.get('dur',0)/1000) for e in post],reverse=True)[:5])
for fn in sys.argv[1:]: print(fn.split('/')[-1],json.dumps(anal(fn)))

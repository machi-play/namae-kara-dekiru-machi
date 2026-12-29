# summarise wlog output files: python3 summ.py file...  (per file: collisions, waits by reason, warning lead/tail)
import json, sys, statistics as S
for f in sys.argv[1:]:
    R = [json.loads(l) for l in open(f) if l.startswith('{')]
    ct = sum(r.get('carTrain', 0) for r in R); cg = sum(r.get('carGate', 0) for r in R); ow = sum(r.get('gateOpenWithTrainOnXing', 0) for r in R)
    W = [w for r in R for w in r.get('waits', [])]; N = [w for r in R for w in r.get('warns', [])]
    xw = [w for w in W if any(k in w['cats'] for k in ('hidden', 'visible', 'gates', 'armsUp', 'beforeAlarm'))]
    def st(a): return '%d回 平均%.1fs 最長%.1fs' % (len(a), S.mean(a) / 1000, max(a) / 1000) if a else '0回'
    cats = {}
    for w in W:
        for k, v in w['cats'].items(): cats[k] = cats.get(k, 0) + v
    tot = sum(cats.values()) or 1
    could = [w for w in xw if w['ta'] > 3500 and w['ta'] < 1e8]
    print(f.split('/')[-1], 'towns', len(R), 'car×train', ct, 'car×gate', cg, 'gateOpen', ow, 'onTrack', sum(r.get('onTrack', 0) for r in R))
    print('  crossing waits (all)', st([w['len'] for w in W]), ' warning-caused', st([w['len'] for w in xw]))
    print('  time share', {k: '%.0f%%' % (100 * v / tot) for k, v in sorted(cats.items(), key=lambda x: -x[1])})
    print('  first reason', {k: sum(1 for w in W if w['r0'] == k) for k in sorted(set(w['r0'] for w in W))})
    print('  warning waits starting >3.5s before the train reaches the road:', len(could), 'of', len(xw))
    L = [w['lead'] for w in N if w['lead'] is not None]; T = [w['tail'] for w in N if w['tail'] is not None]; H = [w['hid'] for w in N if w['lead'] is not None]
    if L: print('  warnings', len(N), 'lead mean %.1fs max %.1fs (hidden part mean %.1fs) tail mean %.2fs max %.2fs' % (S.mean(L) / 1000, max(L) / 1000, S.mean(H) / 1000, S.mean(T) / 1000 if T else 0, max(T) / 1000 if T else 0))

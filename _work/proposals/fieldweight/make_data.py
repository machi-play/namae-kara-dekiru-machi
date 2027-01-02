# merges run1.json / run2.json (median frame time of each run, then the mean of the two) into data.json, and turns the screenshots into JPEGs
import json, glob, os, sys
from PIL import Image
D = '/home/user/proposals/fieldweight/'
runs = [json.load(open(D + f)) for f in ('run1.json', 'run2.json') if os.path.exists(D + f)]
order = ['natsu:0', 'natsu:1', 'natsu:2', 'natsu:3', 'aki:0', 'aki:1', 'aki:2', 'aki:3', 'max:0', 'avg:0']
rows = []
for key in order:
    k, v = key.split(':'); v = int(v)
    rs = [r for run in runs for r in run if r['k'] == k and r['v'] == v]
    if not rs: continue
    r0 = rs[0]
    row = dict(k=k, v=v, calls=r0['calls'], tris=r0['tris'], geo=r0['geo'], tex=r0['tex'], inst=r0['inst'], drawn=r0['drawn'],
               build=sum(r['build'] for r in rs) / len(rs), mean=sum(r['median'] for r in rs) / len(rs), runs=[round(r['median'], 1) for r in rs])
    if 'near' in r0 and r0['near']:
        n = [r['near'] for r in rs]
        row['near'] = dict(mean=sum(x['median'] for x in n) / len(n), calls=n[0]['calls'], tris=n[0]['tris'], drawn=n[0]['drawn'], runs=[])
    rows.append(row)
# frame times: the interleaved run (inter.json) — per round, each row's time over the average town's time in the same round; the median over rounds
if os.path.exists(D + 'inter.json'):
    I = json.load(open(D + 'inter.json'))
    med = lambda a: sorted(a)[len(a) // 2] if len(a) % 2 else sum(sorted(a)[len(a) // 2 - 1:len(a) // 2 + 1]) / 2
    rounds = sorted(set(o['round'] for o in I))
    base_r = {o['round']: o['all']['median'] for o in I if o['k'] == 'avg'}
    for row in rows:
        os_ = [o for o in I if o['k'] == row['k'] and o['v'] == row['v'] and o['round'] in base_r]
        row['mean'] = med([o['all']['median'] for o in os_]); row['ratio'] = med([o['all']['median'] / base_r[o['round']] for o in os_])
        row['build'] = med([o['all']['build'] for o in os_] + [row['build']]); row['nR'] = len(os_)
        if 'near' in row:
            row['near']['mean'] = med([o['near']['median'] for o in os_]); row['near']['ratio'] = med([o['near']['median'] / base_r[o['round']] for o in os_]); row['near']['runs'] = [round(o['near']['median']) for o in os_]
        row['runs'] = [round(o['all']['median']) for o in os_]
for f in glob.glob(D + 'shots/*.png'):
    Image.open(f).convert('RGB').save(f[:-4] + '.jpg', quality=84, optimize=True)
txt = json.load(open(D + 'text.json', encoding='utf-8')) if os.path.exists(D + 'text.json') else {}
data = dict(rows=rows, shots=True, lead=txt.get('lead', ''), note=txt.get('note', ''), shotNote=txt.get('shotNote', ''))
json.dump(data, open(D + 'data.json', 'w', encoding='utf-8'), ensure_ascii=False)
base = next(r for r in rows if r['k'] == 'avg')
for r in rows:
    print(f"{r['k']:6}{r['v']} calls {r['calls']:5} tris {r['tris']:7} geo {r['geo']:4} tex {r['tex']:3} inst {r['inst']:5}/{r['drawn']:5} build {r['build']:7.0f} frame {r['mean']:7.0f} x{r.get('ratio',0):.2f} tris x{r['tris']/base['tris']:.2f} runs {r['runs']}"
          + (f" | near {r['near']['mean']:7.0f} x{r['near'].get('ratio',0):.2f} tris {r['near']['tris']} drawn {r['near']['drawn']} runs {r['near']['runs']}" if 'near' in r else ''))

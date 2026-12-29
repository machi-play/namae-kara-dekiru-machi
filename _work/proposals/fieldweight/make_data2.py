# inter2.json -> data2.json (per row and view: triangles, draw calls, blossoms shown, median ms, median of the per-round ratio to the average town's whole view)
import json, glob, os
from PIL import Image
D = '/home/user/proposals/fieldweight/'
I = json.load(open(D + 'inter2.json'))
med = lambda a: (sorted(a)[len(a) // 2] if len(a) % 2 else sum(sorted(a)[len(a) // 2 - 1:len(a) // 2 + 1]) / 2) if a else None
base = {o['round']: o['views']['all']['median'] for o in I if o['k'] == 'avg'}
rows = []
for k in ['natsu', 'aki', 'max', 'avg']:
    for v in [0, 3, 4, 5, 6]:
        os_ = [o for o in I if o['k'] == k and o['v'] == v and o['round'] in base]
        if not os_: continue
        row = dict(k=k, v=v, build=med([o['build'] for o in os_]), views={})
        for w in os_[0]['views']:
            x0 = os_[0]['views'][w]
            row['views'][w] = dict(calls=x0['calls'], tris=x0['tris'], shown=x0.get('shown'), all=x0.get('all'), drawn=x0.get('drawn'), lod=x0.get('lod'),
                                   ms=med([o['views'][w]['median'] for o in os_]), ratio=med([o['views'][w]['median'] / base[o['round']] for o in os_]),
                                   runs=[round(o['views'][w]['median']) for o in os_])
        rows.append(row)
for f in glob.glob(D + 'shots2/*.png'):
    Image.open(f).convert('RGB').save(f[:-4] + '.jpg', quality=84, optimize=True)
txt = json.load(open(D + 'text2.json', encoding='utf-8')) if os.path.exists(D + 'text2.json') else {}
json.dump(dict(rows=rows, **txt), open(D + 'data2.json', 'w', encoding='utf-8'), ensure_ascii=False)
for r in rows:
    print(r['k'], r['v'], 'build', round(r['build']), ' | '.join(f"{w}: calls {x['calls']} tris {x['tris']} shown {x['shown']}/{x['all']} drawn {x['drawn']} lod {x['lod']} {x['ms']:.0f}ms x{x['ratio']:.2f} {x['runs']}" for w, x in r['views'].items()))

"""river-region metrics per rendered shot: python3 metrics.py OUTDIR
lum: mean luminance (0-1); sat: mean HSV saturation; wash: share of river pixels that are pale (sat<.18 and value>.72);
streak: luminance std (flow streak contrast); hue: mean hue deg; diff: two-frame max/mean abs difference in the river region"""
import sys, glob, os, json
import numpy as np
from PIL import Image
D = sys.argv[1]
def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32) / 255
rows = []
for f in sorted(glob.glob(D + '/v*_*.png')):
    b = os.path.basename(f)
    if b.endswith('_f2.png'): continue
    v, t, s, c = b[:-4].split('_')
    mp = f'{D}/mask_{t}_{s}_{c}.png'
    if not os.path.exists(mp): continue
    M = load(mp); m = (M[..., 0] > .6) & (M[..., 2] > .6) & (M[..., 1] < .35)
    # erode by 2 px so edges (anti-aliasing, bank) do not count
    from numpy.lib.stride_tricks import sliding_window_view as sw
    mm = np.pad(m, 2); m = sw(mm, (5, 5)).all(axis=(-1, -2))
    A = load(f); px = A[m]
    mx = px.max(1); mn = px.min(1); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    lum = px @ np.array([.2126, .7152, .0722])
    r, g, bb = px.T; d = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, (g - bb) / d % 6, np.where(mx == g, (bb - r) / d + 2, (r - g) / d + 4)) * 60
    f2 = f[:-4] + '_f2.png'; df = None
    if os.path.exists(f2):
        B = load(f2); dd = np.abs(A - B).max(-1)
        df = [round(float(dd[m].max()) * 255, 1), round(float(dd[m].mean()) * 255, 3), round(float(dd.max()) * 255, 1)]
    rows.append(dict(v=v, t=t, s=s, c=c, n=int(m.sum()), lum=round(float(lum.mean()), 3), sat=round(float(sat.mean()), 3),
                     wash=round(float(((sat < .18) & (mx > .72)).mean()), 3), streak=round(float(lum.std()), 3),
                     hue=round(float(np.median(h)), 0), diff=df))
for r in rows: print(json.dumps(r, ensure_ascii=False))
json.dump(rows, open(D + '/metrics.json', 'w'), ensure_ascii=False)

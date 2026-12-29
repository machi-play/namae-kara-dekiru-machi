#!/usr/bin/env python3
"""The river at dusk (夕方) gets its own colours (later_list 280).
Until now the river kept its daytime turquoise at dusk; under the orange sun it turned a flat pool-green
that belongs to neither the pink-violet sky nor the evening. Only the dusk colours of the river change
(winter keeps its pale icy river, other times are untouched; waves and flow are the same).
v1: 夕焼けを映す川 - lavender-blue water that mirrors the evening sky, with peach-gold glints
v2: 青灰色の川に金の光 - calm blue-grey water with soft gold glints
v3: 青みの川に桃色の光 - today's water, moved from pool-green to clear blue, with peach glints (the smallest change)
usage: fix_riverdusk.py --variant 1|2|3 --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
A = "RIV=night?['#2a6a8f','#7fb3cc']:winter?['#86c9d8','#effafc']:['#45bfc4','#e6fbf6']"
DUSK = {1: "['#7a8fcc','#ffd9b0']", 2: "['#6c9ac0','#ffe6a8']", 3: "['#4e94b4','#ffcfb8']"}
B = {v: A.replace(":['#45bfc4'", ":T.time==='夕方'?" + c + ":['#45bfc4'") for v, c in DUSK.items()}


def apply(t, v):
    if t.count(A) != 1:
        sys.exit('anchor x%d' % t.count(A))
    return t.replace(A, B[v])


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=sorted(B))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in B:
        apply(t, v)
    print('check ok')
    sys.exit()
if not a.o:
    sys.exit('refusing: give -o')
if os.path.realpath(a.o).startswith(os.path.dirname(MAIN) + '/'):
    sys.exit('refusing: never write into the main app folder')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)

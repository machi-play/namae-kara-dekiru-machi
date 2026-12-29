#!/usr/bin/env python3
"""冬の朝: a morning town in winter (12–2月, or a winter character) kept its clocks at 5–7時, before the winter sunrise (about 6:50 in Tokyo),
while its sun stood 22° up in a bright morning. Each variant gives the winter morning its own clock hours, sunlight and sky, so the two agree:
a new key '冬の朝' (tkey(T)) is used for the clocks (clockNow), the light (LIGHT) and the sky (SKY); other seasons and times are unchanged.

v1 日がのぼったあとの朝: the clocks show 8–9時 (after sunrise); the sun is up, 12° high toward the south-east, its disc in the morning glow,
   with warm low light and long shadows (国立天文台 暦計算室: 冬至の東京、朝8時半の太陽は南東、高さ約12度).
v2 夜明け前: the clocks keep 5–6時; the sun is just under the horizon: a pale pink-and-blue sky, soft dim light from the east, no disc,
   and the street lights, windows and lamps still lit as at dusk (市民薄明: 日の出前の30分ほど、空は明るいが街灯はまだついている).
v3 日の出すぐ: the clocks show 7時台, just after sunrise; the sun's disc sits on the horizon (4°) in a golden glow, the sky rosy at the bottom,
   the light warm orange and the shadows very long (冬の東京の日の出 6時50分ごろ、すぐあとの朝焼け).
usage: fix_wintermorning.py --check [--src IN] | --variant 1|2|3 [--src IN] -o OUT   (never writes into /home/user/name-town/)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)

# per variant: clock hours [from, to, shown otherwise], the light, the sky (top, bottom), the sun's disc, lit as at dusk
V = {
    1: dict(W='[8,9,8]', L="{gnd:'#e8d6b8',sk:'#dfeaf8',hi:1.6,sun:'#ffd6a0',si:2.5,el:12,az:-15}", S="['#9cc8ea','#ffe0bf']", disc=True, lit=False,
            why='after the winter sunrise: 8–9時, the sun 12° up toward the south-east'),
    2: dict(W='[5,6,6]', L="{gnd:'#8f8796',sk:'#c3cdee',hi:1.45,sun:'#ffb8a8',si:.9,el:3,az:-40}", S="['#5f78b8','#f3c0bb']", disc=False, lit=True,
            why='before the winter sunrise: 5–6時, the sun just under the horizon, the lights still on'),
    3: dict(W='[7,7,7]', L="{gnd:'#d6b9a0',sk:'#e6dcef',hi:1.45,sun:'#ffb36b',si:2.4,el:4,az:-40}", S="['#8fb2dc','#ffcfae']", disc=True, lit=False,
            why='just after the winter sunrise: 7時台, the sun on the horizon'),
}


def reps(v):
    p = V[v]
    r = [
        ("const SKY={'朝':['#8ccbef','#ffe2c2'],",
         "/* [wintermorning] a morning town in winter has hours, light and sky of its own (" + p['why'] + "): its key is '冬の朝' */"
         "const tkey=T=>T.time==='朝'&&T.season==='冬'?'冬の朝':T.time;const SKY={'朝':['#8ccbef','#ffe2c2'],'冬の朝':" + p['S'] + ","),
        ("const sky=SKY[T.time],", "const sky=SKY[tkey(T)],"),
        ("/* the clocks show the time the town was made; a morning or evening town keeps its clocks in its own hour */",
         "/* the clocks show the time the town was made; a morning or evening town keeps its clocks in its own hour (a winter morning in its own, tkey) */"),
        ("const W={'朝':[5,7,6],'夕方':[16,18,17]}[tm];", "const W={'朝':[5,7,6],'冬の朝':" + p['W'] + ",'夕方':[16,18,17]}[tm];"),
        ("const [hh,mm]=clockNow(T.time)", "const [hh,mm]=clockNow(tkey(T))"),
        ("const tex=clockTex(...clockNow(T.time)),fm=", "const tex=clockTex(...clockNow(tkey(T))),fm="),
        ("map:clockTex(...clockNow(T.time)),roughness:.55}))", "map:clockTex(...clockNow(tkey(T))),roughness:.55}))"),
        ("m.userData.clockFace=T.time;", "m.userData.clockFace=tkey(T);"),
        ("const LIGHT={'朝':{gnd:'#e6d8bc',sk:'#e3f1ff',hi:1.75,sun:'#ffe2bc',si:2.35,el:22,az:-40},",
         "const LIGHT={'朝':{gnd:'#e6d8bc',sk:'#e3f1ff',hi:1.75,sun:'#ffe2bc',si:2.35,el:22,az:-40},'冬の朝':" + p['L'] + ","),
        ("const sunDir=T=>{const Li=LIGHT[T.time],", "const sunDir=T=>{const Li=LIGHT[tkey(T)],"),
        ("const Li=LIGHT[T.time];hemi.color.set(Li.sk);", "const Li=LIGHT[tkey(T)];hemi.color.set(Li.sk);"),
    ]
    if p['disc']:
        r.append(("g.fillStyle=gl;g.fillRect(0,0,S,S);if(eve){g.fillStyle='#fff1c9';g.beginPath();g.arc(o,o,7,0,7);g.fill()}",
                  "g.fillStyle=gl;g.fillRect(0,0,S,S);/* [wintermorning] the winter morning sun is up: its disc shows in the glow, as large on the screen as the evening's (the morning glow is a smaller sprite) */"
                  "if(eve||tkey(T)==='冬の朝'){g.fillStyle='#fff1c9';g.beginPath();g.arc(o,o,eve?7:19,0,7);g.fill()}"))
    if p['lit']:
        r += [("lit=night||T.time==='夕方',winter=T.season==='冬';",
               "lit=night||T.time==='夕方'||tkey(T)==='冬の朝'/* [wintermorning] before the winter sunrise the lights are still on */,winter=T.season==='冬';"),
              ("w==='lit'?tm==='夕方'||tm==='夜':", "w==='lit'?tm==='夕方'||tm==='夜'||tkey(T)==='冬の朝':")]
    return r


def apply(t, v):
    for a, b in reps(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, choices=sorted(V))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in V:
            assert apply(t, v).count('\n') == t.count('\n')
        print('check ok', sorted(V))
        return
    if not a.variant or not a.o:
        sys.exit('give --variant 1|2|3 and -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()

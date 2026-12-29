#!/usr/bin/env python3
"""fix_introcolor.py - colour schemes for the opening/explanation screen (.intro) of 名前からできるまち.

Only colours change: the background gradient of .intro and the colours of what sits on it (name-field border,
caret, labels, meaning chips, step cards, number badges, highlighted words, the demo picture's shadow and the
「名前を入れてはじめる」 button). Layout, text and the demo animation are untouched. No blue or purple UI chrome.

  python3 fix_introcolor.py --check                     verify every old string occurs exactly once (writes nothing)
  python3 fix_introcolor.py --variant 6 --src /home/user/name-town/index.html -o out.html
  variants (水色, 2nd round): 6 空色, 7 入道雲, 8 薄紙コラージュの空, 9 一文字ぼかし, 10 瀬戸内の凪
  variants (1st round):       1 東雲, 2 絵本の紙, 3 夏空と麦畑, 4 茜空, 5 抹茶と生成り   (0 = unchanged)
Variants 6-10 keep a sky-blue background (the user chose 水色 for this screen; still no purple, and the badges, chips and buttons stay
warm), and every text on the screen passes WCAG AA (4.5:1). They also darken the shared .btn.main colour, so both the intro's
「名前を入れてはじめる」 and the form's 「まちをつくる」 button get white text at >= 4.5:1 (var(--acc) #ff5a3c gave 3.10:1);
--acc itself (focus rings, chip numbers, the making-of bars) is left alone.

It refuses to write /home/user/name-town/index.html (the main app); the merge agent applies it there.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_MD5 = '33ce02a85ca5dd109246b3ac9bf4c2a1'  # index.html this was written against (variants 1-5 were written against 9df81260…, same intro CSS)

# reference names for the test page: [name, reference, blue kept in the background?]
INFO = {
    0: ['現在', '空色 #e3f3ff → クリーム #fff7ea の縦グラデーション、オレンジのバッジとトマト色のボタン', 'yes'],
    1: ['東雲（しののめ）', '夜明け前の東の空。和色の東雲色・曙色から卵色へ、地平の朝日のにじみ。アクセントは紅緋', 'no'],
    2: ['絵本の紙', '福音館「こどものとも」などの絵本の表紙用紙。生成り色・練色に紙の粒、アクセントは柿色', 'no'],
    3: ['夏空と麦畑', '夏の昼の空から麦畑へ。上は淡い空色（背景のみ）、下は麦わら色。バッジは山吹色、ボタンは朱色', 'yes (pale sky at the top of the background only)'],
    4: ['茜空（夕焼け）', '「夕焼け小焼け」の夕方の空。薄柿から茜色へ斜めのグラデーションと低い夕日の光。アクセントは茜色', 'no'],
    5: ['抹茶と生成り', '和菓子屋・茶屋の包み紙。白茶と生成りに淡い若竹のにじみ。アクセントは千歳緑、ボタンは抹茶の深緑', 'no'],
    6: ['空色', 'JIS慣用色名「空色」と和色「白群」。絵の空と同じ色相の水色だけで、クリームなし。アクセントは題字と同じ朱', 'yes'],
    7: ['入道雲', '夏の昼、積乱雲の立つ青空。上は澄んだ水色、下に白い雲の帯。バッジは向日葵色、ボタンは朱', 'yes'],
    8: ['薄紙コラージュの空', 'エリック・カール『はらぺこあおむし』の手染め薄紙（ティッシュペーパー）の空。むらのある水色に紙の粒。アクセントはカールの赤、ボタンは夕焼けの橙 #c4501c', 'yes'],
    9: ['一文字ぼかし', '広重『名所江戸百景』の空。上端だけに藍のぼかし、下は奉書紙の白。墨色の文字と紅のアクセント', 'yes (top band only)'],
    10: ['瀬戸内の凪', 'しまなみ海道の朝。上は淡い空、中ほどに白い霞の水平線、下は浅葱の海。アクセントは蜜柑色', 'yes'],
    11: ['薄紙の空・橙のボタン（大きな字）', '8 と同じ空。ボタンは明るい橙 #d65f1c、白い字を 19px の太字にして読みやすさの基準（大きな字 3:1）を満たす（3.81）', 'yes'],
    12: ['薄紙の空・みかん色のボタン', '8 と同じ空。ボタンはみかん色 #e8792a、字は墨色（5.37）', 'yes'],
    13: ['薄紙の空・柿色のボタン', '8 と同じ空。ボタンは明るい柿色 #f08a2c、字は墨色（6.24）', 'yes'],
    14: ['11＋明るい朱', '11 と同じ（明るい橙のボタン・白い大きな字）。番号の丸・強調の字・漢字の丸を、渋いカールの赤から明るい朱 #cf3b1f に', 'yes'],
    15: ['11＋ボタンに合わせた赤橙', '11 と同じ。番号の丸・強調の字・漢字の丸を、ボタンと同じ系統の赤橙 #c24515 に', 'yes'],
}

GRAIN = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E"
         "%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E"
         "%3CfeColorMatrix values='0 0 0 0 .42 0 0 0 0 .33 0 0 0 0 .2 0 0 0 .16 0'/%3E%3C/filter%3E"
         "%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")

# per variant: bg (background value), btn (button colour; text stays #fff), badge (badge fill), num (badge numeral),
# em (highlighted words), chipbg/chipfg (the character in a meaning chip), field (name-field border), label, shadow (rgb of soft shadows)
V = {
    1: dict(bg='radial-gradient(ellipse 85% 55% at 50% 108%,rgba(255,206,160,.55),rgba(255,206,160,0) 70%),'
               'linear-gradient(180deg,#f9dccf 0%,#fbe9dc 38%,#fdf3e6 70%,#fff8ee 100%)',
            btn='#c8462b', badge='#c24e3a', num='#fff', em='#a8402a', chipbg='#fbe3d8', chipfg='#a8402a',
            field='#ecd3c6', label='#6e5a50', shadow='120,60,40'),
    2: dict(bg=GRAIN + ',radial-gradient(ellipse 70% 50% at 50% 30%,rgba(255,255,250,.7),rgba(255,255,250,0) 70%),'
               'linear-gradient(180deg,#f8f2e3 0%,#f3ead6 100%)',
            btn='#b4572a', badge='#b4572a', num='#fff', em='#9c4a22', chipbg='#f6e2cf', chipfg='#9c4a22',
            field='#e0d2bb', label='#6b5e4c', shadow='100,75,40'),
    3: dict(bg='linear-gradient(180deg,#dcf0fa 0%,#eef6f3 40%,#fbf5e2 72%,#f5e7c2 100%)',
            btn='#c24a26', badge='#f2b13a', num='#26231e', em='#8f5200', chipbg='#fbecc4', chipfg='#8a4f00',
            field='#e6dcc0', label='#5f5a4e', shadow='110,85,30'),
    4: dict(bg='radial-gradient(ellipse 80% 60% at 85% 100%,rgba(255,170,120,.45),rgba(255,170,120,0) 70%),'
               'linear-gradient(160deg,#fff3e6 0%,#fde6d6 45%,#f9d2c0 100%)',
            btn='#b7282e', badge='#c0392b', num='#fff', em='#a3262b', chipbg='#fbdcd2', chipfg='#a3262b',
            field='#ecc9bc', label='#6c544c', shadow='130,50,40'),
    5: dict(bg='radial-gradient(ellipse 75% 55% at 15% 0%,rgba(197,205,140,.38),rgba(197,205,140,0) 70%),'
               'linear-gradient(180deg,#f1f0dc 0%,#f8f6ea 50%,#fffbf1 100%)',
            btn='#4d6b2f', badge='#55702a', num='#fff', em='#4a6420', chipbg='#e8edd2', chipfg='#46601e',
            field='#d9dcc0', label='#5d5e4c', shadow='70,80,40'),
}


# 水色 variants (6-10): bg (background value), ink (text), label (「名前」「誕生月」), field/fieldbd (name-field fill/border), caret,
# chip (meaning-chip row fill), chipbg/chipfg (the character in a chip), shadow (rgb of the soft shadows), card (step-card fill),
# cardsh (step-card shadow), badge/num (step numbers), em (highlighted words), btn (.btn.main: intro button and 「まちをつくる」)
SKY = {
    6: dict(bg='linear-gradient(180deg,#b8e0f6 0%,#d3ecfa 55%,#e9f6fd 100%)',
            ink='#26231e', label='#2f4a5c', field='#fff', fieldbd='#b4d6ea', caret='#c8452b', chip='#fff', chipbg='#fde3d9', chipfg='#a83a1f',
            shadow='30,80,120', card='rgba(255,255,255,.92)', cardsh='0 2px 8px rgba(30,80,120,.08)', badge='#c8452b', num='#fff', em='#b0391f', btn='#c8452b'),
    7: dict(bg=','.join('radial-gradient(circle %dpx at %d%% calc(100%% + %dpx),#fff 78%%,rgba(255,255,255,0) 100%%)' % p for p in
                        [(110, 3, 30), (140, 18, 60), (100, 33, 20), (135, 50, 55), (105, 66, 25), (145, 82, 60), (115, 97, 30)]) + ','
               'linear-gradient(180deg,#9fd2f2 0%,#c4e5f8 55%,#e6f4fc 100%)',
            ink='#26231e', label='#24475e', field='#fff', fieldbd='#a9d1ea', caret='#d29a12', chip='#fff', chipbg='#fff0c4', chipfg='#7f4a00',
            shadow='25,85,135', card='rgba(255,255,255,.94)', cardsh='0 3px 10px rgba(25,85,135,.10)', badge='#f5b82e', num='#26231e', em='#9a4300', btn='#c43d1a'),
    8: dict(bg=GRAIN.replace('.42 0 0 0 0 .33 0 0 0 0 .2 0 0 0 .16 0', '.12 0 0 0 0 .38 0 0 0 0 .62 0 0 0 .22 0') + ','
               'radial-gradient(ellipse 60% 45% at 22% 18%,rgba(255,255,255,.45),rgba(255,255,255,0) 70%),'
               'radial-gradient(ellipse 55% 40% at 82% 70%,rgba(120,190,235,.35),rgba(120,190,235,0) 70%),'
               'linear-gradient(170deg,#a6d4f0 0%,#bfe1f5 50%,#d6edf9 100%)',
            ink='#26231e', label='#1f4258', field='#fff', fieldbd='#9ccbe6', caret='#c62f2a', chip='#fff', chipbg='#fde0dc', chipfg='#a8241e',
            shadow='20,70,120', card='rgba(255,255,255,.93)', cardsh='0 2px 0 rgba(20,70,120,.10)', badge='#c62f2a', num='#fff', em='#ad2620', btn='#c4501c'),
    9: dict(bg='linear-gradient(180deg,#7fb2dc 0%,#a9cdea 7%,#d5e8f5 17%,#eef5f9 32%,#f6f8f7 70%,#f4f1e8 100%)',
            ink='#23262b', label='#23262b', field='#fff', fieldbd='#cfd9df', caret='#b5332e', chip='#fff', chipbg='#f8e0dc', chipfg='#a32b26',
            shadow='35,55,80', card='rgba(255,255,255,.9)', cardsh='0 0 0 1px rgba(35,55,80,.08)', badge='#b5332e', num='#fff', em='#a32b26', btn='#b5332e'),
    10: dict(bg='linear-gradient(180deg,#c9e5f6 0%,#e3f1f9 42%,#f4f9fa 55%,#cde9ec 60%,#b2dde3 80%,#9fd3db 100%)',
            ink='#26231e', label='#2b4652', field='#fff', fieldbd='#b9d8e2', caret='#c0561a', chip='#fff', chipbg='#ffe6cc', chipfg='#934306',
            shadow='20,90,110', card='rgba(255,255,255,.93)', cardsh='0 2px 8px rgba(20,90,110,.10)', badge='#b4500f', num='#fff', em='#a1470b', btn='#c0461a'),
}
SKY[11] = dict(SKY[8], btn='#d65f1c', btnfs='19px')
SKY[12] = dict(SKY[8], btn='#e8792a', btnfg='#26231e')
SKY[13] = dict(SKY[8], btn='#f08a2c', btnfg='#26231e')
SKY[14] = dict(SKY[11], badge='#cf3b1f', em='#cf3b1f', caret='#cf3b1f', chipfg='#cf3b1f', chipbg='#fff6f3')
SKY[15] = dict(SKY[11], badge='#c24515', em='#c24515', caret='#c24515', chipfg='#c24515', chipbg='#fff1ec')


def edits(n):
    """[(old, new)] for variant n; every old string occurs exactly once in the app."""
    if n == 0:
        return []
    if n in SKY:
        v = SKY[n]
        s = v['shadow']
        return [
            ('.intro{position:absolute;inset:0;z-index:6;display:grid;place-items:center;background:linear-gradient(180deg,#e3f3ff 0%,#fff7ea 100%);color:#26231e;transition:opacity .5s ease}',
             '.intro{position:absolute;inset:0;z-index:6;display:grid;place-items:center;background:%s;color:%s;transition:opacity .5s ease}' % (v['bg'], v['ink'])),
            ('.ifl span{font-size:12px;font-weight:700;opacity:.6}', '.ifl span{font-size:12px;font-weight:700;color:%s}' % v['label']),
            ('border-radius:12px;background:#fff;border:1.5px solid #e2d9cc;font-size:22px',
             'border-radius:12px;background:%s;border:1.5px solid %s;font-size:22px' % (v['field'], v['fieldbd'])),
            ('background:#e8913a;animation:icar', 'background:%s;animation:icar' % v['caret']),
            ('font-size:15px;background:#fff;border-radius:999px;padding:6px 14px 6px 6px;width:max-content;max-width:100%;box-shadow:0 4px 12px rgba(90,60,20,.08);opacity:0}',
             'font-size:15px;background:%s;border-radius:999px;padding:6px 14px 6px 6px;width:max-content;max-width:100%%;box-shadow:0 4px 12px rgba(%s,.10);opacity:0}' % (v['chip'], s)),
            ('background:#fdebd8;color:#c4621c;font-size:15px', 'background:%s;color:%s;font-size:15px' % (v['chipbg'], v['chipfg'])),
            ('box-shadow:0 10px 30px rgba(40,50,90,.18);opacity:0}', 'box-shadow:0 10px 30px rgba(%s,.20);opacity:0}' % s),
            ('background:rgba(255,255,255,.85);border-radius:14px;padding:10px 12px',
             'background:%s;box-shadow:%s;border-radius:14px;padding:10px 12px' % (v['card'], v['cardsh'])),
            ('background:#e8913a;color:#fff;font-size:13px', 'background:%s;color:%s;font-size:13px' % (v['badge'], v['num'])),
            ('.isteps em{font-style:normal;font-weight:800;color:#c4621c}', '.isteps em{font-style:normal;font-weight:800;color:%s}' % v['em']),
            ('.btn.main{background:var(--acc);border-color:var(--acc);color:#fff}', '.btn.main{background:%s;border-color:%s;color:%s%s}' % (v['btn'], v['btn'], v.get('btnfg', '#fff'), (';font-size:%s' % v['btnfs']) if v.get('btnfs') else '')),
        ]
    v = V[n]
    s = v['shadow']
    return [
        ('.intro{position:absolute;inset:0;z-index:6;display:grid;place-items:center;background:linear-gradient(180deg,#e3f3ff 0%,#fff7ea 100%);color:#26231e;transition:opacity .5s ease}',
         '.intro{position:absolute;inset:0;z-index:6;display:grid;place-items:center;background:%s;color:#26231e;transition:opacity .5s ease}'
         '.intro .ibtn{background:%s;border-color:%s}' % (v['bg'], v['btn'], v['btn'])),
        ('.ifl span{font-size:12px;font-weight:700;opacity:.6}',
         '.ifl span{font-size:12px;font-weight:700;opacity:.6}.ifl>span{opacity:1;color:%s}' % v['label']),
        ('border:1.5px solid #e2d9cc;font-size:22px', 'border:1.5px solid %s;font-size:22px' % v['field']),
        ('background:#e8913a;animation:icar', 'background:%s;animation:icar' % v['badge']),
        ('box-shadow:0 4px 12px rgba(90,60,20,.08);opacity:0}', 'box-shadow:0 4px 12px rgba(%s,.08);opacity:0}' % s),
        ('background:#fdebd8;color:#c4621c;font-size:15px', 'background:%s;color:%s;font-size:15px' % (v['chipbg'], v['chipfg'])),
        ('box-shadow:0 10px 30px rgba(40,50,90,.18);opacity:0}', 'box-shadow:0 10px 30px rgba(%s,.18);opacity:0}' % s),
        ('background:#e8913a;color:#fff;font-size:13px', 'background:%s;color:%s;font-size:13px' % (v['badge'], v['num'])),
        ('.isteps em{font-style:normal;font-weight:800;color:#c4621c}', '.isteps em{font-style:normal;font-weight:800;color:%s}' % v['em']),
    ]


def apply(t, n):
    for a, b in edits(n):
        c = t.count(a)
        if c != 1:
            raise SystemExit('FAIL: %d occurrences of %r' % (c, a[:80]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=6, choices=sorted([0] + list(V) + list(SKY)))
    ap.add_argument('--src', required=True, help='the app to read, e.g. /home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    md5 = hashlib.md5(t.encode('utf-8')).hexdigest()
    if a.check:
        for n in [0] + list(V) + list(SKY):
            apply(t, n)
        print('check ok: every old string occurs exactly once for variants 1-%d (%d edits for 1-5, %d for 6-10) (src md5 %s%s)'
              % (max(SKY), len(edits(1)), len(edits(6)), md5, '' if md5 == SRC_MD5 else ', differs from ' + SRC_MD5))
        return
    if not a.out:
        raise SystemExit('give -o OUT (or --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app ' + MAIN)
    open(a.out, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', a.out, 'variant', a.variant, INFO[a.variant][0])


if __name__ == '__main__':
    main()

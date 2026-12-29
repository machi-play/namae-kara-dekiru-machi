# 515_station_bin.png: rows 案3 as is, A, B, C; columns: close-up day, close-up night, catalog view (駅, 昼)
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/proposals/stationvend/work2/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1, f2, f3 = ImageFont.truetype(F, 34), ImageFont.truetype(F, 26), ImageFont.truetype(F, 21)
W, H = 720, 439  # close-up tile (1100x900 viewport #fig, aspect kept)
rows = [(3, 'cat_3', '現在の案3', '灰色の四角い箱、ふたの板と平たい黒い丸2つ'),
        (4, 'cat_A', '案A 赤と白', '自販機と同じ赤＋上部が白、赤いふちの投入口2つ　参考：飲料メーカーの自販機横の赤いリサイクルボックス'),
        (5, 'cat_B', '案B 缶とペットの2つ箱', '灰緑の2つ箱、缶は黄色・ペットは青のふち　参考：駅や公園の分別用2連リサイクルボックス'),
        (6, 'cat_C', '案C 濃い灰色とオレンジのふた', '濃い灰色＋オレンジの上部、濃い灰色のふち　参考：樹脂製の濃い灰色の回収ボックス')]
cat0 = Image.open(D + 'cat_cat_3_昼.png'); CW = int(cat0.width * H / cat0.height)
pad, lab, top = 12, 46, 70
im = Image.new('RGB', (pad + (W + pad) * 2 + CW + pad, top + len(rows) * (lab + H + pad) + 10), '#f6f3ec')
d = ImageDraw.Draw(im)
d.text((pad, 16), '駅：自販機横のリサイクルボックス（later_list 389、案3「ホームの端に1台」のボックスだけ変える）', font=f1, fill='#24231f')
for r, (v, c, name, desc) in enumerate(rows):
    y = top + r * (lab + H + pad)
    d.text((pad, y + 10), name, font=f2, fill='#24231f'); d.text((pad + d.textlength(name, font=f2) + 18, y + 14), desc, font=f3, fill='#5a5348')
    y += lab
    for k, (path, tag) in enumerate([(D + 'shots/p_v%d_昼_bin.png' % v, '昼・近く'), (D + 'shots/p_v%d_夜_bin.png' % v, '夜・近く'), (D + 'cat_%s_昼.png' % ('cat_' + c.split('_')[1]), '昼・図鑑（駅）')]):
        t = Image.open(path).convert('RGB'); t = t.resize((W if k < 2 else CW, H), Image.LANCZOS)
        x = pad + k * (W + pad); im.paste(t, (x, y))
        tw = d.textlength(tag, font=f3); d.rectangle([x + t.width - tw - 16, y, x + t.width, y + 32], fill='#24231f'); d.text((x + t.width - tw - 8, y + 5), tag, font=f3, fill='#ffffff')
im.save('/home/user/review/issues/515_station_bin.png'); print(im.size)

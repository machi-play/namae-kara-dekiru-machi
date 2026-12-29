# python3 grid.py : preview.png — rows are the styles (現在, 案1-4), columns 近景・昼 / 近景・夜 / 通り / 冬 (shots/*.png from shoot.js: the 戸建 of 和美;
#   at night that house has no lit window, so the night column is the apartment corner of 京, where several are lit)
from PIL import Image, ImageDraw, ImageFont
D='/home/user/proposals/windows/';F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',22);S=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',17)
rows=['現在','案1 アルミサッシ（銀）','案2 窓台＋小庇','案3 白い木枠（洋風）','案4 家ごとに使い分け'];cols=[('t1_det','近景・昼（戸建）'),('t0_aptN','近景・夜（アパート）'),('t1_street','通り'),('t1_detW','冬')]
w,h=460,280;L=230;T=40;W=Image.new('RGB',(L+w*4+10*4,T+(h+10)*5),'#f6f1e9');d=ImageDraw.Draw(W)
for j,(k,t) in enumerate(cols):d.text((L+j*(w+10)+8,8),t,font=F,fill='#3a2f28')
for i,r in enumerate(rows):
    y=T+i*(h+10);d.text((12,y+h//2-14),r,font=S,fill='#3a2f28')
    for j,(k,t) in enumerate(cols):W.paste(Image.open(f'{D}shots/v{i}_{k}.png').convert('RGB').resize((w,h),Image.LANCZOS),(L+j*(w+10),y))
W.save(D+'preview.png');print(W.size)

# sheet.jpg: rows = 現在 / 案1 / 案2, for the current train and 前の特急 (stacked on fix_traintypes --nightface --types ltd); columns: night front close, night front, dusk, day
from PIL import Image, ImageDraw, ImageFont
O='/tmp/claude-0/s/053378638906/scratchpad/cg/'
FN='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F=ImageFont.truetype(FN,32);F2=ImageFont.truetype(FN,27)
cols=[('night_%s_stop_F.png','夜・ななめ前から'),('night_%s_stop_D.png','夜・前から'),('dusk_%s_stop_F.png','夕方'),('day_%s_stop_F.png','昼（変わらない）')]
rows=[('m0','cur','今の電車　現在'),('m1','cur','今の電車　案1 うすあかり'),('m2','cur','今の電車　案2 客室と同じ'),
      ('b0','ltd','前の特急　現在'),('b1','ltd','前の特急　案1 うすあかり'),('b2','ltd','前の特急　案2 客室と同じ')]
CW=560;LW=330;TH=58;GAP=18
def cell(p):
    im=Image.open(O+p);return im.resize((CW,round(im.height*CW/im.width)),Image.LANCZOS)
RH=cell('out_m0/'+cols[0][0]%'cur').height
H=TH+len(rows)*RH+GAP
S=Image.new('RGB',(LW+CW*len(cols),H),'white');d=ImageDraw.Draw(S)
for j,(c,t) in enumerate(cols):d.text((LW+j*CW+12,11),t,font=F,fill='black')
y=TH
for i,(f,w,t) in enumerate(rows):
    if i==3:y+=GAP
    d.text((12,y+RH//2-14),t,font=F2,fill='black')
    for j,(c,_) in enumerate(cols):S.paste(cell('out_%s/'%f+c%w),(LW+j*CW,y))
    y+=RH
S.save('/home/user/proposals/cabglow/sheet.jpg',quality=88);print(S.size)

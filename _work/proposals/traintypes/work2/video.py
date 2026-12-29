# video: 特急A (page2/v5) arriving, opening its doors, standing, shutting them and leaving, by day, then the same at night (with the night lift); a caption on each frame
import glob, os, subprocess
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)) + '/'
O = D + 'vframes/'
os.makedirs(O, exist_ok=True)
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 30)
W, H = 1280, 720
k = 0
for tag, cap in (('vday', '特急A（昼）　駅に着いて、ドアが開いて、また走り出す'), ('vnight', '特急A（夜・明るくした）')):
    for p in sorted(glob.glob(D + 'out_vid/%s_*_V.png' % tag)):
        im = Image.open(p).convert('RGB'); im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
        t = (im.height - H) // 2; im = im.crop((0, t, W, t + H))
        d = ImageDraw.Draw(im); d.rectangle((0, H - 56, W, H), fill=(255, 255, 255)); d.text((20, H - 46), cap, font=F, fill='black')
        im.save(O + '%04d.png' % k); k += 1
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '10', '-i', O + '%04d.png', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '23', '/home/user/proposals/traintypes/rotation2.mp4'], check=True)
print(k, 'frames')

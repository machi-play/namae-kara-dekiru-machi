#!/usr/bin/env python3
"""「まちを送る」 (SNS sharing), variant 6 「空にうかぶまち」, for the current app body. Self-contained: it replaces share/fix_share.py + share/fix_share6.py
(which no longer apply) and carries only what variant 6 needs.

  python3 fix_share6b.py --src IN --check                  verify that every anchor occurs exactly once (prints ok)
  python3 fix_share6b.py --src IN -o OUT                   write the patched app
  python3 fix_share6b.py ... --layout FILE.json            the same, with the picture's layout values from FILE.json (see LAYOUT)
  python3 fix_share6b.py ... --birds draw|big|off          how the town's birds show in the picture (see BIRDS; default draw)
  python3 fix_share6b.py ... --tod 0|1|2|3                 how morning, dusk and night towns look in the picture (see TOD; default 0: as before;
                                                           1 the sky follows the time in gentle colours, 2 in fuller colours, 3 = 2 with the town lit up
                                                           a little; day towns: the same in all)
  python3 fix_share6b.py ... --tod-asa N --tod-yu N --tod-yoru N   the same for morning, dusk or night alone (--tod N: all three)
  python3 fix_share6b.py ... --mark 0|a|b|c                with a dusk set 1..3: the marks beside the name on a dusk sky (see MARK; default 0)
  python3 fix_share6b.py ... --sky on|off                  the picture's sky shows what the town's own sky has: fireworks, the starry sky (Milky Way, shooting
                                                           star), the Big Dipper, the moon's shape, the first star, snow, no / broken cloud (see SKYDEF;
                                                           default on)

What it adds
  * a button 「まちを送る」 beside 「このまちを残す」 (a generic share icon; it is dimmed until the town stands: while a town is built and comes down it
    waits, so the arrival and the tour after it are never cut short) and a sheet in the cards' cream with the
    picture and the buttons 送る (where the system's share sheet takes a file: phones) or 保存 (elsewhere), 文とリンクをコピー and 閉じる.
  * the picture, 4:5 (1080×1350): a soft sky, a coral label 「名前からできたまち」, the town's name big in navy in 「」, whose town it is between two thin
    lines, the town cut out of its sky as a floating island, and a cream card with the tags and six of the profile's rows
    (季節・時間 / 地形・人口 / シンボル・名物).
    The island is the app's own render: the town is drawn twice, on black and on white, with the sky, the sun, the moon, the clouds (and the birds) put
    away; how little a pixel changes between the two is its cover. Everything the render touches (the eye, the canvas size, the fog, the shadows'
    fit, what was hidden) is put back afterwards, no random number is drawn and no animation is stepped, so the town on the stage goes on as it was.
  * the tags (next_week.md item 30): one tag per character with what it made, for EVERY character that made something (characters of one person that
    made the same thing share a tag, as in the app's story). They are laid out in rows (one row when they fit at 80% size or more, else two or three:
    the card grows and the island gets a little less room). When the full wording does not fit one row, known long wordings are shortened first
    (S6SHORT: 雲ひとつない青空 -> 青空). In a two-person town the first person's tags are pink and the second person's light blue (the people in the
    order they were typed in), and there is no month tag. In a one-person town the month tag (「5月 春」) is kept only while it fits without another row
    or smaller tags; the season is in the table below anyway.
  * fewer than three tags (next_week.md item 13: a town with one landmark had only two): the row is filled up to three, in this order, with the month
    tag, the town's places (green dot: its landmarks and collected sights that are not on the picture yet, then the symbol itself), then the town's
    flower from the profile (green, 「町の花 すずらん」). For such a third tag the long wordings may be shortened and the row may shrink to 90%.
  * the post text 「わたしの名前からできたまちは「…」。「翔」は空をわたる鳥、… #名前からできるまち」 (two people: 「AのまちとBのまちがつながりました。
    ふたりの名前からできたまちは…」; the first two meanings) and the link: #name|2000-MM-01, or
    #name|2000-MM-01|name|2000-MM-01 for two (percent-encoded). Opened, the link builds that town at once (the opening steps aside); it is read once
    and taken off the address. Only the month of the date counts (as in the app's form), so any date is read as 2000-MM-01. A hash that is not such a
    link (wrong number of parts, no name, no valid date) is left alone and the normal start screen shows.
  * the town's own sky (--sky on): what the town's sky has is drawn into the picture's sky, each thing only when the app's own conditions say the town
    has it: fireworks, the starry sky with the Milky Way and a shooting star, the Big Dipper, the moon in the app's shape (none on a new-moon or
    starry night), the first star at dusk, snowflakes, and no clouds / a few small clouds for a cloudless / broken-cloud town (the rainbow is already
    in the island's render). Places come from fixed formulas and the town's seed (no random number is drawn). The app's 3D fireworks are put away
    while the island is drawn and shown again afterwards.
  * a night or dusk town lit up for the picture (sets 3) has its street lamps' glow, pools, beams and the bloom turned down for the render, so they do
    not blow out; all put back afterwards.

Every piece of code put into the app is marked /* [share6] ... */. Every anchor must occur exactly once in IN, else the script stops and names it.
It refuses to write under /home/user/name-town.
"""
import argparse, json, os, sys

FORBIDDEN = '/home/user/name-town'

ICON = ('<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" d="M10 12.5V3M6.5 6.5 10 3l3.5 3.5M5.5 9.5H4v7.5h12V9.5h-1.5"/></svg>')

# the picture's layout (S6L in the app), in px of the 1080×1350 picture. --layout FILE.json (any of these keys, the rest stay as here) bakes other values in.
LAYOUT = dict(
    labelY=30, labelH=82,          # the coral label: its top, its height (its type and padding follow the height)
    nameY=224, nameMax=152,        # the name: its baseline before the size's share (baseline = nameY + size*.36), its largest size
    whoY=372,                      # 「〜のまち」: its baseline (the two thin lines 17 above it)
    isleTop=30, isleBottom=-16,    # the town: the room from 「〜のまち」 to its top; the gap from its foot to the card (under 0: it overlaps the card)
    isleSide=45, isleMax=1.25,     # the room left and right of it; its largest scale
    isleDY=0,                      # then moved down (or up, under 0) by this
    cardSide=60, cardBottom=50,    # the cream card: the room left and right of it, below it
    cardH=404, cardR=56,           # its height with one row of tags (each further row adds its pitch), its corners' radius
    pillY=28, tableY=122,          # in the card: the first row of tags and the table, from the card's top
    rowH=88, cardPad=48,           # the table's row pitch; the room inside the card left and right
    cloudY=470, cloudS=1)          # the clouds: the left one's base (the right one 20 lower), their size

# the picture's look by the town's time of day (S6TH in the app). --tod picks the set; 昼 is the same in all of them.
#   0 (default)  as the first version: a pale blue sky for every time (a little warm at dusk, a little grey at night), the day's card and tags, the town as dark as on the stage
#   1  やさしい色   the sky follows the time in gentle pastels: morning light blue down to pale peach, dusk soft apricot down to pink, night a dusky blue
#                   (not too dark) with a few stars and a moon; the night's card stays off-white
#   2  しっかり色   fuller colours: morning a sunrise with a low sun's glow, dusk strong orange down to rose with a warm glow, night deep navy with stars and a
#                   moon and a deep slate card with light type and gold labels
#   3  = 2, and the dusk and night town (a little the morning one too) is lit up for the picture, so the town itself reads; windows and lamps still glow
# In 1..3 each time has its own palette for the whole picture (words, label, card, tags; see P_ASA, P_YU, P_YORU_*): morning fresh (apricot and sky-blue tags,
# teal row labels), dusk warm (brown type, coral and amber tags, terracotta labels, a cream label with coral type), night gold accents (cream name on the sky,
# the rays beside the name become stars, a gold label). The two people's tags keep two different colours in every palette.
NAVY, CORAL, CREAM = '#1d3766', '#f2857a', '#fff3d6'
def _pal(navy=NAVY, pt=None, pink='#fcd7d3', blue='#d5e8fb', green='#dcefd8', pin='#4e9a5f', lab='#4a86c8', cream='#fffaf1', rule='#dfe5ec'):
    return dict(navy=navy, pt=pt or navy, pink=pink, blue=blue, green=green, pin=pin, lab=lab, cream=cream, rule=rule)
def _th(sky, lift=None, ink=NAVY, halo=(255, 255, 255, .75), cl=('#ffffff', '#e4f0fa', 1), lb=(CORAL, '#fff'), sp='#f7d548', pal=None, stars=0, glow=None, mk='ray', sw=12):
    d = dict(sky=sky, ink=ink, halo=list(halo), cl=list(cl), lb=list(lb), mk='star' if stars else mk, sp=sp, sw=sw, lift=lift, pal=pal or _pal())
    if stars:
        d['stars'] = stars
    if glow:
        d['glow'] = glow
    return d
DAY = _th(['#86ccf4', '#bfe4fa', '#eaf7fe'])
# each time's whole palette (sky, words, label, card, tags) as one design
BROWN, DUSKLB, GOLDLB = '#3d2a26', ('#fffaf1', '#cf4a3a'), ('#f3c95f', '#1a2447')
P_ASA = _pal(pink='#ffd6bf', blue='#cfe8f7', green='#dcefd2', pin='#2b6f40', lab='#2c7488', cream='#fffaf2', rule='#e6ebe6')                    # fresh: apricot, sky blue, teal labels
P_YU = _pal(navy=BROWN, pink='#f9c5b4', blue='#f7dc9c', green='#dfe6bd', pin='#566420', lab='#a8482a', cream='#fff3e3', rule='#f0dcc8')  # warm: coral, amber, terracotta
P_YORU_LIGHT = _pal(navy='#1f2a52', pink='#f8d9b0', blue='#cddcf5', green='#d8ead9', pin='#2b6f40', lab='#4a5fa3', cream='#fbf7ee', rule='#e3e4ee')    # off-white card: soft gold, pale blue
P_YORU_DARK = _pal(navy='#f6efd9', pt='#1a2447', pink='#f3d089', blue='#b9c9f2', green='#bfe0c4', pin='#22603a', lab='#f0c96a', cream='#1f2b55', rule='#3b4a80')  # slate card, gold labels
def _full(l1, l2, l3):
    return dict(昼=DAY,
                朝=_th(['#8ecdf4', '#fbe3cc', '#ffc9a0'], l1, cl=('#ffffff', '#ffe3cf', 1), lb=('#e2604f', '#fff'), pal=P_ASA, glow=[540, 800, 560, '255,214,150', .85]),
                夕方=_th(['#ee7f52', '#f5a17e', '#f1a6bb'], l2, ink=BROWN, halo=(255, 232, 196, .55), cl=('#ffe9d6', '#f6b7a0', .95), lb=DUSKLB, sp='#fff0b8', pal=P_YU,
                       glow=[540, 820, 600, '255,196,120', .8]),
                夜=_th(['#0e1a40', '#1c2f6b', '#3a4f96'], l3, ink=CREAM, halo=(110, 140, 230, .4), cl=('#7f93cf', '#52669f', .75), lb=GOLDLB, sp='#f7d548', pal=P_YORU_DARK, stars=46))
TOD = {
    '0': dict(昼=DAY, 朝=_th(['#93d2f5', '#c8e9fb', '#eef8fe']), 夕方=_th(['#f6c3a4', '#fde2cd', '#fff4e8']), 夜=_th(['#9fb8e3', '#cad9f1', '#edf2fb'])),
    '1': dict(昼=DAY, 朝=_th(['#b5def7', '#e6eff6', '#ffe1cf'], cl=('#ffffff', '#ffece0', 1), lb=('#e2604f', '#fff'), pal=P_ASA),
              夕方=_th(['#f8c198', '#fbd3bd', '#f7cfda'], ink=BROWN, halo=(255, 244, 226, .6), cl=('#fff6ec', '#fbd9c8', 1), lb=DUSKLB, sp='#fff3c4', pal=P_YU),
              夜=_th(['#3c5193', '#6178b6', '#a3b3dd'], ink=CREAM, halo=(150, 170, 235, .35), cl=('#c5d0ee', '#94a6d6', .8), lb=GOLDLB, pal=P_YORU_LIGHT, stars=22)),
    '2': _full(None, None, None),
    '3': _full([1.1, 1.05, .1, 1, 1], [1.35, 1.1, .2, .8, .85], [2.0, 1.35, .3, .4, .45]),
}
# the time's own sky (--tod 1..3): a low sun's glow behind the town (th.glow [x,y,r,'r,g,b',a]); at night stars (th.stars of them; their places follow from a fixed
# formula: no random number) and a moon with its glow, clear of the name and the clouds
TODMOON = r"""
    const mx=W-104,my=306,mg=c.createRadialGradient(mx,my,20,mx,my,190);mg.addColorStop(0,'rgba(255,240,196,.5)');mg.addColorStop(1,'rgba(255,240,196,0)');c.fillStyle=mg;c.fillRect(mx-190,my-190,380,380);
    c.fillStyle='#fff3cf';c.beginPath();c.arc(mx,my,36,0,Math.PI*2);c.fill()"""
TODSKY = r"""
  /* the time's own sky: a low sun's glow; at night the stars and the moon */if(th.glow){const [x,y,r,col,a]=th.glow,g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(0,0,W,H)}
  if(th.stars){const fr=v=>v-Math.floor(v);c.fillStyle='#fff6dc';for(let i=1;i<=th.stars;i++){const x=fr(Math.sin(i*12.9898)*43758.5453)*W,y=fr(Math.sin(i*78.233)*43758.5453)*640,r=1.4+fr(Math.sin(i*39.425)*43758.5453)*2.4;
      c.globalAlpha=.45+.5*fr(i*.618);c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fill()}c.globalAlpha=1;@MOON@}"""

# ---------------------------------------------------------------- CSS, the button, the sheet
CSS_OLD = ".cocard .coin{max-height:none!important;overflow:visible}\n</style>"
CSS = r"""/* [share6] 「まちを送る」: its button beside 「このまちを残す」 (dimmed until there is a town); the sheet in the cards' cream: the picture as it will be sent, always whole
   (its box is as high as the 4:5 picture needs at the sheet's width, at most 520px and at most what the buttons leave; the picture is fitted into it), and what to do with it; in a low, wide window (a phone on its side) the buttons go beside it */
#s6b svg{vertical-align:-3px}#keep:disabled~#s6b{opacity:.45;pointer-events:none}/* (the town put away again) */
.s6d{border:0;border-radius:20px;padding:0;background:#fffaf2;color:#26231e;width:min(520px,calc(100vw - 24px));max-height:calc(100dvh - 24px);box-shadow:0 12px 40px rgba(60,40,20,.3)}
.s6d::backdrop{background:rgba(38,35,30,.78)}
.s6in{display:flex;flex-direction:column;gap:12px;padding:16px;box-sizing:border-box;max-height:calc(100dvh - 24px)}
.s6p{position:relative;flex:0 1 min(520px,calc((min(520px,100vw - 24px) - 52px)*1.25 + 20px));min-height:120px;background:#f3e6d3;border-radius:14px}
.s6p>*{position:absolute;inset:10px;margin:auto;max-width:calc(100% - 20px);max-height:calc(100% - 20px);border-radius:8px;box-shadow:0 4px 14px rgba(80,50,20,.2)}
@media (orientation:landscape) and (max-height:500px){.s6d{width:min(720px,calc(100vw - 24px))}.s6in{display:grid;grid-template:1fr/minmax(0,1fr) 15em;height:calc(100dvh - 24px)}.s6d .btns{align-self:start}}
.s6d .btns{margin:0}.s6d .btn{background:#fff;color:#26231e;border-color:#26231e}.s6d .btn.main{background:#d65f1c;border-color:#d65f1c;color:#fff;font-size:17px}
.s6d [hidden]{display:none}
"""

BTN_OLD = '<button class="btn" type="submit" id="keep" disabled>このまちを残す</button>'
BTN_NEW = BTN_OLD + '\n      <!-- [share6] --><button class="btn" type="button" id="s6b" disabled>%s まちを送る</button>' % ICON

FOOT_OLD = '<p class="foot">漢字データ：'
DIALOG = ('<!-- [share6] the sheet of 「まちを送る」 --><dialog class="s6d" id="s6d" aria-label="まちを送る"><form method="dialog" class="s6in">\n'
          '  <div class="s6p" id="s6p"></div>\n'
          '  <div class="btns"><button type="button" class="btn main" id="s6go">送る</button><button type="button" class="btn main" id="s6sv">保存</button>'
          '<button type="button" class="btn" id="s6ln">文とリンクをコピー</button><button class="btn" value="close">閉じる</button></div>\n'
          '</form></dialog>\n')

# ---------------------------------------------------------------- the town drawn alone, inside the 3D closure
LENS_OLD = "R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};"
LENS = r"""
  /* [share6] the town alone for the share picture, to be cut out of its sky: W×H pixels, from the starting view's distance and height for that shape (a little further back
     for a mountain's summit), turned to the side the view faces now. o.vo [FW,FH,x,y]: the picture is the part at x,y of a view FW×FH (a close crop of the town drawn
     large); o.low: the eye lowered by that angle (radians); o.lift [a,b,c,d,e]: the town lit up for the picture
     (the sky's light times a, the exposure times b, the light from below whitened by c; the street lamps' glows, pools and beams times d and the bloom times e,
     so that the lamps do not blow out into pale blobs under the raised exposure; lit windows and the lighthouse glow as they do). While it is open the stage is not drawn, and the sky is put away: everything on the scene but the town and the
     lights (backdrop, dome, sun, moon, stars), the clouds and the haze@BIRDNOTE@; the fog too.
     L.draw(c,bg,empty,glow) draws it on the plain colour bg into the 2D context c (empty: the backdrop alone; glow: with the lights' bloom, where the town has it: L.glow;
     without, an edge stays crisp whatever the backdrop). L.done() puts everything back exactly as it was (the eye, the
     sizes, the fog, the lights, the lamps' glow, the bloom, the exposure, the shadows' fit, what was hidden) and draws the stage once; the turn's clock restarts, so nothing jumps. No animation is stepped meanwhile.
     R3.s6ok(): the town stands (not being built, not coming down), so a picture can be made without cutting its arrival short */
  R3.s6ok=()=>!!world&&!RV&&!PRE&&!R3.busy;
  R3.s6lens=(W,H,o={})=>{const V=THREE.Vector3,pr=renderer.getPixelRatio(),sz=renderer.getSize(new THREE.Vector2()),vw=camera.view&&camera.view.enabled?{...camera.view}:null,
      was={p:camera.position.clone(),q:camera.quaternion.clone(),a:camera.aspect,n:camera.near,f:camera.far,k:sun.userData.k,bg:scene.background,fn:scene.fog&&scene.fog.near,ff:scene.fog&&scene.fog.far,
        cc:renderer.getClearColor(new THREE.Color()),ca:renderer.getClearAlpha(),hi:hemi.intensity,hg:hemi.groundColor.clone(),ex:renderer.toneMappingExposure,go:glowMat.opacity,po:poolM.opacity,ld:LDIM.value,bs:bloom.strength},hid=[],off=x=>{if(x.visible){x.visible=false;hid.push(x)}},
      t=Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),[FW,FH]=o.vo||[W,H],need=Math.max(N*1.08/(2*t),N*1.5/(2*t*FW/FH))*(world.userData.peak?1.15:1),
      tg=new V(0,-N*.22+mtDY,0),az=Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};R3.busy=L;
    scene.children.forEach(x=>{if(x!==world&&!x.isLight)off(x)});world.children.forEach(x=>{if(x.renderOrder===6)off(x)});@BIRD3D@@FW3D@
    scene.background=null;if(scene.fog){scene.fog.near=1e6;scene.fog.far=2e6}
    if(o.lift){hemi.intensity*=o.lift[0];renderer.toneMappingExposure*=o.lift[1];hemi.groundColor.lerp(new THREE.Color('#ffffff'),o.lift[2]);glowMat.opacity*=o.lift[3];poolM.opacity*=o.lift[3];LDIM.value*=o.lift[3];bloom.strength*=o.lift[4]}
    renderer.setPixelRatio(1);renderer.setSize(W,H,false);composer.setPixelRatio(1);composer.setSize(W,H);camera.aspect=FW/FH;if(o.vo)camera.setViewOffset(FW,FH,o.vo[2],o.vo[3],W,H);else camera.clearViewOffset();
    resetPose(camera,need);camera.position.y+=mtDY;if(o.low){const s=new THREE.Spherical().setFromVector3(camera.position.sub(tg));s.phi+=o.low;camera.position.setFromSpherical(s).add(tg)}
    camera.position.sub(tg).applyAxisAngle(new V(0,1,0),az).add(tg);camera.lookAt(tg);{const d=camera.position.distanceTo(tg);camera.near=Math.max(.02,d*.02);camera.far=d*4+N*3}
    camera.updateProjectionMatrix();camera.updateMatrixWorld();shFit();
    L.draw=(c,bg,empty,glow)=>{world.visible=!empty;renderer.setClearColor(bg,1);glow?composer.render():renderer.render(scene,camera);world.visible=true;c.drawImage(cvs,0,0)};
    L.done=()=>{hid.forEach(x=>x.visible=true);@BIRDBACK@scene.background=was.bg;if(scene.fog){scene.fog.near=was.fn;scene.fog.far=was.ff}renderer.setClearColor(was.cc,was.ca);
      renderer.setPixelRatio(pr);renderer.setSize(sz.x,sz.y,false);composer.setPixelRatio(pr);composer.setSize(sz.x,sz.y);camera.aspect=was.a;
      if(vw)camera.setViewOffset(vw.fullWidth,vw.fullHeight,vw.offsetX,vw.offsetY,vw.width,vw.height);else camera.clearViewOffset();
      camera.position.copy(was.p);camera.quaternion.copy(was.q);camera.near=was.n;camera.far=was.f;camera.updateProjectionMatrix();sun.userData.k=was.k;hemi.intensity=was.hi;hemi.groundColor.copy(was.hg);renderer.toneMappingExposure=was.ex;glowMat.opacity=was.go;poolM.opacity=was.po;LDIM.value=was.ld;bloom.strength=was.bs;
      if(R3.busy===L)R3.busy=null;lastT=0;if(!document.hidden&&onScreen)draw(performance.now())};
    return L};"""

# the town's birds in the picture (the 3D birds are small dark marks there): --birds draw (default) | big | off
#   draw  the 3D birds put away with the sky; three navy bird silhouettes drawn in the sky beside the island, clear of it, the words and the clouds
#   big   the 3D birds kept, 2.4 times as large, a little higher, wings spread flat (gliding)
#   off   the 3D birds put away, none drawn
HIDE = "world.traverse(x=>{if(x.userData.bird&&x.visible){L.birds++;off(x)}});"
BIRDDEF = r'''/* [share6] a bird in flight seen from below, wings raised (x,y its body, s its size: 100*s across) */
const s6Bird=(c,x,y,s)=>{c.beginPath();c.moveTo(x-6*s,y+6*s);c.quadraticCurveTo(x-24*s,y-10*s,x-50*s,y-16*s);c.quadraticCurveTo(x-18*s,y-24*s,x,y-3*s);
  c.quadraticCurveTo(x+18*s,y-24*s,x+50*s,y-16*s);c.quadraticCurveTo(x+24*s,y-10*s,x+6*s,y+6*s);c.quadraticCurveTo(x,y+12*s,x-6*s,y+6*s);c.fill()};
/* [share6] a town with birds in its sky: three birds in a loose line, in the sky nearest the island's top right (in front of a cloud is fine), clear of the island
   (its cover in I) and of the words above y0, in the colour col; smaller where the sky beside the island is narrow (a flat town), none if there is no room at all */
const s6Birds=(c,W,I,ix,iy,iw,ih,y0,col)=>{const free=(x,y,s)=>{if(x-56*s<20||x+56*s>W-20||y-30*s<y0)return false;
      for(let u=-56;u<=56;u+=8)for(let v=-30;v<=16;v+=8){const sx=Math.round(I.sx+(x+u*s-ix)*I.sw/iw),sy=Math.round(I.sy+(y+v*s-iy)*I.sh/ih);
        if(sx>=0&&sy>=0&&sx<I.A.width&&sy<I.A.height&&I.A.data[(sy*I.A.width+sx)*4+3]>8)return false}return true};
  for(const k of [1,.8,.62]){const F=[[0,0,.8],[-80,-36,.66],[-142,10,.56]].map(([x,y,s])=>[x*k,y*k,s*k]);let best=null;
    for(let y=y0;y<iy+ih*.6;y+=12)for(let x=40;x<W-40;x+=12){if(!F.every(([dx,dy,s])=>free(x+dx,y+dy,s)))continue;
      const d=Math.hypot(x-(ix+iw*.8),y-(iy+ih*.12));if(!best||d<best[2])best=[x,y,d]}
    if(best){c.fillStyle=col;F.forEach(([dx,dy,s])=>s6Bird(c,best[0]+dx,best[1]+dy,s));return}}};
'''
BIRDS = dict(
    draw=dict(BIRDNOTE=', and the birds (the picture draws its own; L.birds: how many there were)', BIRD3D=HIDE, BIRDBACK='', BIRDDEF=BIRDDEF,
              BIRDS2D="if(I.birds)s6Birds(c,W,I,ix,iy,iw,ih,L.whoY+24,th.ink);"),
    big=dict(BIRDNOTE=' (the birds: larger, higher, wings spread, while it lasts)', BIRDBACK='big.forEach(([x,k,y,g])=>{x.scale.setScalar(k);x.position.y=y;g.forEach(([q,r])=>q.rotation.x=r)});',
             BIRD3D="const big=[];world.traverse(x=>{if(!x.userData.bird)return;const g=[];x.traverse(q=>{if(q!==x&&q.isGroup){g.push([q,q.rotation.x]);q.rotation.x=0}});big.push([x,x.scale.x,x.position.y,g]);x.scale.multiplyScalar(2.4);x.position.y+=.4});",
             BIRDDEF='', BIRDS2D=''),
    off=dict(BIRDNOTE=', and the birds', BIRD3D=HIDE, BIRDBACK='', BIRDDEF='', BIRDS2D=''))

# the town's own sky in the picture (--sky on, the default): see s6Sky's comment. off: two clouds and, on a night sky, a round moon whatever the town has; the app's
# fireworks stay in the island's render where they happen to be
SKYDEF = r'''/* [share6] the town's own sky in the picture (fix_share6b.py --sky on), each thing only when the town has it, decided as the app decides it:
   満天の星 (night, fx stars): many more stars, the Milky Way (stronger on a new-moon night and in summer, as in the app) and a shooting star; 北斗七星 (night, 斗): its seven stars
   joined by faint lines and the Pole Star, in the app's own figure; the moon (night; none for 朔, none under 満天の星 unless the name brings 三 or 月の夜; the app's two shapes,
   三日月 the thin one); 花火 (night, fx fireworks): a 菊, a 芯入り牡丹 and a 冠菊 in the app's colours, behind the island; 一番星 (dusk, 一・壱): the app's sparkle, top right;
   雪 (winter, fx snow): flakes over the sky, none on the words (over the island the town's own flakes fall); the clouds: none for a cloudless town (fx nocloud: most night
   towns), a few small ones for broken cloud, else the two as before. (The rainbow is the town's own, in the island's render.) Nothing is random: places follow from a fixed
   formula and the town's seed. Drawn before the words and the island, so both lie over it; I, ix..ih: the island's cut and its place; cy: the card's top */
const s6Sky=(c,W,H,T,th,I,ix,iy,iw,ih,cy)=>{const L=S6L,fx=T.fx,cv=T.cv,n=T.time==='夜'&&!!th.stars,sd=T.seed%9973,h=(i,k)=>{const x=Math.sin(i*12.9898+k*78.233+sd*.137)*43758.5453;return x-Math.floor(x)},
    nt=`「${T.name}」`,nf=s6Fit(c,nt,900,L.nameMax,W-260),nw=c.measureText(nt).width,nb=L.nameY+nf*.36,
    box=[[W/2-300,L.labelY-8,W/2+300,L.labelY+L.labelH+8],[W/2-nw/2-10,nb-nf,W/2+nw/2+10,nb+nf*.25],[150,L.whoY-52,W-150,L.whoY+18]],inb=(x,y,m)=>box.some(b=>x>b[0]-m&&x<b[2]+m&&y>b[1]-m&&y<b[3]+m),
    isle=(x,y)=>{const sx=Math.round(I.sx+(x-ix)*I.sw/iw),sy=Math.round(I.sy+(y-iy)*I.sh/ih);return sx>=0&&sy>=0&&sx<I.A.width&&sy<I.A.height&&I.A.data[(sy*I.A.width+sx)*4+3]>8},
    rgb=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)).join(','),
    dot=(x,y,r,col,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(.4,`rgba(${col},${a*.6})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)},
    cls=fx.has('nocloud')?[]:fx.has('brokencloud')?[[118,L.cloudY-20,.5*L.cloudS],[W-128,L.cloudY+8,.42*L.cloudS],[84,318,.3*L.cloudS],[W-78,296,.28*L.cloudS]]:[[120,L.cloudY,L.cloudS],[W-110,L.cloudY+20,.82*L.cloudS]],
    dip=n&&cv.has('dipper');
  if(n&&fx.has('stars')){/* 満天の星 */const g=(cv.has('nomoon')?1:.75)*({夏:1,秋:.75,冬:.45,春:.45}[T.season]||.45);
    /* the Milky Way: a soft band down to the right at 50° through the upper middle (with the Dipper: up the left side, away from it), its glow in patches, fine stars thick along it */
    c.save();c.translate(dip?W*.2:W*.56,dip?330:470);c.rotate((dip?-50:50)*Math.PI/180);const lg=c.createLinearGradient(0,-190,0,190);[[0,0],[.3,.1],[.5,.27],[.7,.1],[1,0]].forEach(([s,a])=>lg.addColorStop(s,`rgba(196,208,255,${a*g})`));c.fillStyle=lg;c.fillRect(-1100,-190,2200,380);
    for(let i=0;i<16;i++)dot(-1000+i*130+h(i,1)*80,(h(i,2)-.5)*90,70+h(i,3)*90,'226,230,255',.17*g);
    c.fillStyle='#fff6dc';for(let i=0;i<520;i++){c.globalAlpha=(.3+.6*h(i,9))*(.5+g*.5);c.beginPath();c.arc((h(i,4)-.5)*2200,(h(i,5)+h(i,6)+h(i,7)-1.5)*150,.7+h(i,8)*1.5,0,7);c.fill()}c.globalAlpha=1;c.restore();
    c.fillStyle='#fff6dc';for(let i=0;i<170;i++){const x=h(i,10)*W,y=h(i,11)*cy;if(inb(x,y,6))continue;c.globalAlpha=.4+.55*h(i,12);c.beginPath();c.arc(x,y,1+h(i,13)*2.1,0,7);c.fill()}c.globalAlpha=1;
    /* 流れ星: a thin white streak down the top left corner, its tail fading behind its head */const mg=c.createLinearGradient(236,40,112,128);mg.addColorStop(0,'rgba(255,255,255,0)');mg.addColorStop(1,'rgba(255,255,255,.95)');
    c.strokeStyle=mg;c.lineWidth=3.2;c.lineCap='round';c.beginPath();c.moveTo(236,40);c.lineTo(112,128);c.stroke();dot(112,128,8,'255,255,255',.95)}
  if(n&&!cv.has('nomoon')&&(!fx.has('stars')||cv.has('crescent')||T.hits.some(q=>/^月の夜/.test(q.e[3])))){/* the moon, cut as the app cuts it (三: the thin crescent, lit from the right); beside the Dipper it stands on the left */
    const mx=dip?104:W-104,my=306,k=.9,m=s6Cv(256,256),g=m.getContext('2d'),thin=cv.has('crescent');{const g=c.createRadialGradient(mx,my,10,mx,my,200);[[0,1],[.2,.55],[.45,.22],[.75,.06],[1,0]].forEach(([s,a])=>g.addColorStop(s,`rgba(255,240,196,${a*(thin?.24:.36)})`));c.fillStyle=g;c.fillRect(mx-200,my-200,400,400)}
    g.fillStyle='#fff6d6';g.beginPath();g.arc(128,128,40,0,7);g.fill();g.globalCompositeOperation='destination-out';g.beginPath();thin?g.arc(112,120,38,0,7):g.arc(106,114,36,0,7);g.fill();
    c.save();c.shadowColor='rgba(255,240,200,.85)';c.shadowBlur=18;c.drawImage(m,mx-128*k,my-128*k,256*k,256*k);c.restore()}
  if(dip){/* 北斗七星: the app's figure (its eight points turned as there, the Pole Star last), as large as fits in open sky: clear of the words, the marks beside the name, the island and the clouds; the highest such place (beside a short name, else beside the island), then the rightmost */
    const R=[[0,0],[.075,.02],[.14,.055],[.2,.08],[.215,.15],[.3,.165],[.31,.09],[.36,-.285]].map(([x,y])=>[y+.285,.36-x]),
      mk=[Math.max(128,W/2-nw/2+24),Math.min(W-128,W/2+nw/2-24)],ok=(x,y)=>x>24&&x<W-24&&y>24&&y<cy-20&&!inb(x,y,16)&&Math.hypot(x-104,y-306)>80&&!mk.some(m=>Math.abs(x-m)<70&&Math.abs(y-L.nameY+50)<70)&&![[0,0],[14,0],[-14,0],[0,14],[0,-14]].some(([a,b])=>isle(x+a,y+b))&&!cls.some(([a,b,s])=>Math.abs(x-a)<150*s&&y>b-160*s&&y<b+12);
    let P=null;for(const u of [430,380,330,280,240]){for(let y=L.labelY+L.labelH+24;y<iy+ih*.45&&!P;y+=10)for(let x=W-30-.45*u;x>=30&&!P;x-=10)if(R.every(([a,b])=>ok(x+a*u,y+b*u)))P=[x,y,u];if(P)break}
    if(!P)P=[W-150,36,240];const Q=R.map(([a,b])=>[P[0]+a*P[2],P[1]+b*P[2]]);c.strokeStyle='rgba(150,170,230,.55)';c.lineWidth=2;c.beginPath();Q.slice(0,7).forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.stroke();
    Q.forEach(([x,y])=>{dot(x,y,13,'255,248,230',.5);c.fillStyle='#fff8e6';c.beginPath();c.arc(x,y,4.2,0,7);c.fill()})}
  cls.forEach(([x,y,s])=>s6Cloud(c,x,y,s,th.cl));
  if(T.time==='夕方'&&cv.has('estar')){/* 一番星, as the app draws it: a four-pointed sparkle with long tapering rays, a short diagonal cross, a warm halo and two tiny companions */
    const S=512,m=s6Cv(S,S),g=m.getContext('2d'),o=S/2,hg=g.createRadialGradient(o,o,0,o,o,S*.32);hg.addColorStop(0,'rgba(255,244,200,.45)');hg.addColorStop(.25,'rgba(255,226,160,.14)');hg.addColorStop(1,'rgba(255,214,150,0)');g.fillStyle=hg;g.fillRect(0,0,S,S);
    const spark=(x,y,l,rot,col)=>{g.save();g.translate(x,y);g.rotate(rot);g.fillStyle=col;g.beginPath();for(let k=0;k<4;k++){const a=k*Math.PI/2;g.lineTo(Math.cos(a)*l,Math.sin(a)*l);g.quadraticCurveTo(0,0,Math.cos(a+Math.PI/2)*l,Math.sin(a+Math.PI/2)*l)}g.closePath();g.fill();g.restore()};
    g.shadowColor='rgba(255,230,160,.9)';g.shadowBlur=18;spark(o,o,S*.44,0,'#fff6d2');spark(o,o,S*.2,Math.PI/4,'#fffaf0');spark(o,o,S*.15,0,'#ffffff');g.shadowBlur=10;spark(o+S*.27,o+S*.2,S*.06,0,'#fff3c8');spark(o-S*.22,o+S*.3,S*.04,0,'#fff3c8');
    c.drawImage(m,W-96-80,84-80,160,160)}
  if(n&&fx.has('fireworks')){/* 花火: three shells open behind the island's shoulders and in the top right corner (smaller beside a long name). Each ray runs out from the centre on a sphere
      (the app's own spread), drooping as it burns; 菊: tails with a star at the tip that changes colour; 芯入り牡丹: stars without tails round a pale core; 冠菊: long golden tails that hang */
    const FW=['#ffd27a','#6f9bff','#ff7aa8','#8dff9a','#ffb05c'],o=T.seed%5,K=56,far=W/2+nw/2+10>W-180,
      rays=[...Array(K)].map((_,k)=>{const y=1-2*(k+.5)/K,r=Math.sqrt(1-y*y),a=k*2.399963+h(k,21);return [r*Math.cos(a),y,.92+.16*h(k,20)]}),
      tail=(x0,y0,qx,qy,x1,y1,c0,c1,w)=>{const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,`rgba(${c0},0)`);g.addColorStop(.55,`rgba(${c0},.5)`);g.addColorStop(1,`rgba(${c1},.9)`);c.strokeStyle=g;c.lineWidth=w;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(qx,qy,x1,y1);c.stroke()};
    c.save();c.globalCompositeOperation='lighter';c.lineCap='round';
    [[150,L.whoY+150,128,2,0],[W-150,L.whoY+190,118,3,1],[W-100,far?78:92,far?54:66,4,2]].forEach(([x,y,R,st,b])=>{const c1=rgb(FW[(b+o)%5]),c2=rgb(FW[(b+o+2)%5]);dot(x,y,R*.6,st===4?'255,195,94':c1,.16);
      rays.forEach(([dx,dy,ln],k)=>{const r=R*ln;if(st===2){const x1=x+dx*r,y1=y+dy*r+.1*R;tail(x+dx*r*.14,y+dy*r*.14,x+dx*r*.6,y+dy*r*.6,x1,y1,'255,214,150',c1,2);dot(x1,y1,7,c2,.95)}
        else if(st===3){if(k%3)dot(x+dx*r*.95,y+dy*r*.95+.05*R,8.5,c1,1);else dot(x+dx*r*.43,y+dy*r*.43,7,'255,240,200',.95)}
        else if(k%2===0){const x1=x+dx*r*.95,y1=y+dy*r*.9+.5*R;tail(x+dx*r*.1,y+dy*r*.1,x+dx*r*.85,y+dy*r*.8,x1,y1,'255,195,94','255,179,71',1.8);dot(x1,y1,4.5,'255,220,150',.9)}})});
    c.restore()}
  if(fx.has('snow')&&T.season==='冬'){/* 雪: round soft flakes over the sky (white; at night the app's dimmer blue-white), none on the words */const col=T.time==='夜'?'200,209,234':'255,255,255';
    for(let i=0;i<190;i++){const x=h(i,30)*W,y=h(i,31)*(cy-10),r=4+h(i,32)*6;if(inb(x,y,r+4))continue;if(T.time!=='夜')dot(x,y,r+2,'96,140,196',.2);dot(x,y,r,col,.6+.4*h(i,33))}}};
'''
CLOUDS0 = "s6Cloud(c,120,L.cloudY,L.cloudS,th.cl);s6Cloud(c,W-110,L.cloudY+20,.82*L.cloudS,th.cl);"
FW3D = "/* the fireworks' shells (the ribbons of their stars; the Points of their embers and smoke): the picture draws its own in the sky */world.traverse(x=>{const g=x.geometry&&x.geometry.attributes;if(g&&((x.isMesh&&g.aDir)||(x.isPoints&&g.size&&x.material.vertexColors)))off(x)});"

# ---------------------------------------------------------------- what the making-of show found, kept for the picture
SHOWN_OLD = ".slice(0,8);\n  /* one character at a time"
SHOWN_NEW = ".slice(0,8);/* [share6] for the share picture: the characters the show names, their wording, and who was typed in first; 「まちを送る」 waits until the town stands */T.s6={hits,lab,n1:v.n1,b1:v.b1};$('s6b').disabled=true;\n  /* one character at a time"

# ---------------------------------------------------------------- the link: read once at the start, taken off the address, the town built when the page is ready
LINK_OLD = "let mode='two';\n"
LINK_NEW = """let mode='two';
/* [share6] a link sent from 「まちを送る」 (#name|date, or #name|date|name|date for two) opens straight onto that town: it is read once and taken off the address.
   Only the date's month counts, as in the form (2000-MM-01). Anything else in the hash is not a link: it is left alone and the start screen shows as always */
const S6LINK=(()=>{if(location.hash.length<2)return null;let p;try{p=decodeURIComponent(location.hash.slice(1)).split('|')}catch(e){return null}
  if(p.length!==2&&p.length!==4)return null;const q=p.map((s,i)=>{if(i%2===0)return [...norm(s)].slice(0,24).join('');const m=/^\\d{4}-(\\d\\d)-\\d\\d$/.exec(s);return m&&+m[1]>=1&&+m[1]<=12?`2000-${m[1]}-01`:''});
  if(q.some(s=>!s))return null;try{history.replaceState(null,'',location.href.split('#')[0])}catch(e){}return q})();
"""
STAND_OLD = "dn.hidden=false;R3.co&&R3.co.go(T,hits,lab,()=>tok===mkTok);"
STAND_NEW = STAND_OLD + "/* [share6] the town stands: it can be sent */$('s6b').disabled=false;"
OPEN_OLD = "  cta.addEventListener('click',()=>close(true));\n"
OPEN_NEW = "  cta.addEventListener('click',()=>close(true));\n  /* [share6] a town sent as a link: the opening steps aside at once */if(S6LINK)close(false);\n"
END_OLD = "renderSaved();setMode('one');\n}\n</script>"
END_NEW = ("renderSaved();setMode('one');\n/* [share6] a town sent as a link is built at once */if(S6LINK){const [a,b,c='',d='']=S6LINK;$('n1').value=a;$('b1').value=b;$('n2').value=c;$('b2').value=d;"
           "syncMD();setMode(c?'two':'one');go()}\n}\n</script>")

# ---------------------------------------------------------------- the picture and the sheet (UI side)
JS_OLD = "$('copy').addEventListener('click',async()=>{const b=$('copy');"
JS = r"""
/* ---- [share6] 「まちを送る」 空にうかぶまち: a picture made by the app's own renderer (the town as a floating island cut out of its sky, on a soft sky, with its name,
   the name's characters and what each made, and six of the profile's rows), and a link that builds the same town ---- */
const S6F='"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif',
  /* [share6] the picture's look by the town's time of day (fix_share6b.py --tod): sky (top, middle, bottom), ink (the name, whose town, the birds), halo behind the name [r,g,b,a],
     cl (the clouds: top, base, opacity), lb (the label: ground, type), mk, sp, sw (the marks beside the name: 'ray' or 'star' or null for none, their colour, the rays' width), lift (the town lit up for the picture, see R3.s6lens; null: as on the stage),
     pal (the card: navy its type, pt the tags' type, pink / blue the first / second person's tags (blue the month's too), green and pin the place tags, lab the rows' labels, cream its ground, rule its lines)@THNOTE@ */
  S6TH=@S6TH@,
  S6T='名前からできたまち季節時間地形人口シンボル名物月のまち「」＆・0123456789,人●—',
  /* [share6] long wordings and their short form for a tag, used only when a row would not hold the full ones */
  S6SHORT={'雲ひとつない青空':'青空','雪雲の切れ間の青空':'青空','夕やけと一番星':'一番星','月のない新月の星空':'新月の星空','波の静かな凪の海':'凪の海','滝の流れ落ちるまち':'滝','雲の流れる空と鳥':'雲と鳥'};
/* [share6] the picture's layout, in px of the 1080×1350 picture (fix_share6b.py --layout FILE.json bakes other values in) */
const S6L=@S6L@;
/* [share6] the palette (pal) of the picture being drawn */
let S6;
const s6Cv=(W,H)=>{const v=document.createElement('canvas');v.width=W;v.height=H;return v};
const s6Font=(c,wt,px)=>{c.font=`${wt} ${px}px ${S6F}`;return px};
/* [share6] the largest size up to px at which s fits in w */
const s6Fit=(c,s,wt,px,w)=>{s6Font(c,wt,px);const m=c.measureText(s).width;return m>w?s6Font(c,wt,Math.floor(px*w/m)):px};
const s6Line=(c,s,x,y,wt,px,col,w)=>{c.textBaseline='alphabetic';c.textAlign='left';c.fillStyle=col;s6Fit(c,s,wt,px,w);c.fillText(s,x,y)};
/* [share6] the town cut out of its sky, in units of a W×H view: drawn on black and on white with the sky put away (without the lights' bloom, which would smear the backdrop over the edge),
   and the empty backdrop; a pixel's cover is how little it changed between black and white. Trimmed to the island (rows and columns with a few covered pixels: a stray snowflake does not count). A small first look finds the
   island; a flat town (more than 1.35 times as wide as high: no mountain; seen from high up it is a thin, wide slab) is seen from a lower eye, by up to 8°, so that its
   houses' sides and its soil show (a town with a mountain, about 1.25, stays as it was). Then only the island is drawn, large (about 2160 px across, at most about
   3 million pixels), to be scaled down into the picture, never up: it is at I.sx,I.sy, I.sw×I.sh in I.cv (its pixels I.A); I.w×I.h is its size in the view's units.
   lift: the town lit up for the picture (R3.s6lens's o.lift), or null */
const s6Isle=(W,H,lift)=>{let birds=0;const cut=(w,h,o,th)=>{const L=R3.s6lens(w,h,o),cx=(x,y)=>s6Cv(x,y).getContext('2d',{willReadFrequently:true}),a=cx(w,h),b=cx(w,h),e=cx(1,1);
    L.draw(a,'#000000');L.draw(b,'#ffffff');L.draw(e,'#ffffff',true);const A=a.getImageData(0,0,w,h),d=A.data;if(L.glow)L.draw(a,'#000000',false,true);L.done();birds=L.birds;
    /* G: the town's colours on black, with its lights' glow where it has one (the glow reaches past the town's edge: there the pixel is as covered as it is bright) */
    const G=L.glow?a.getImageData(0,0,w,h).data:d,B=b.getImageData(0,0,w,h).data,E=e.getImageData(0,0,1,1).data,k=[0,1,2].map(j=>Math.max(1,E[j])),rw=new Uint16Array(h),cl=new Uint16Array(w);
    for(let i=0,p=0;i<d.length;i+=4,p++){let s=0;for(let j=0;j<3;j++)s+=(B[i+j]-d[i+j])/k[j];const al=Math.min(1,Math.max(0,1-s/3)),al2=Math.max(al,G[i]/255,G[i+1]/255,G[i+2]/255);
      if(al2<.01){d[i]=d[i+1]=d[i+2]=d[i+3]=0;continue}for(let j=0;j<3;j++)d[i+j]=Math.min(255,G[i+j]/al2);d[i+3]=Math.round(al2*255);if(al>.5){rw[(p/w)|0]++;cl[p%w]++}}
    const lo=(v,n)=>{let i=0;while(i<n-1&&v[i]<th)i++;return i},hi=(v,n)=>{let i=n-1;while(i>0&&v[i]<th)i--;return i},x0=lo(cl,w),x1=hi(cl,w),y0=lo(rw,h),y1=hi(rw,h);
    a.putImageData(A,0,0);return {cv:a.canvas,A,x:x0,y:y0,w:Math.max(1,x1-x0+1),h:Math.max(1,y1-y0+1)}};
  const q=.3,o={lift},look=()=>cut(Math.round(W*q),Math.round(H*q),o,2);let f=look();if(f.w/f.h>1.35){o.low=Math.min(8,(f.w/f.h-1.35)*40)*Math.PI/180;f=look()}
  const X=(f.x-4)/q,Y=(f.y-4)/q,w=(f.w+8)/q,h=(f.h+8)/q,Q=Math.min(2160/w,Math.sqrt(3e6/(w*h)),4096/Math.max(w,h)),
    g=cut(Math.round(w*Q),Math.round(h*Q),{...o,vo:[W*Q,H*Q,X*Q,Y*Q]},Math.round(4*Q));
  return {cv:g.cv,A:g.A,sx:g.x,sy:g.y,sw:g.w,sh:g.h,w:g.w/Q,h:g.h/Q,birds}};
@BIRDDEF@@SKYDEF@/* [share6] a soft cloud of round puffs with a flat base, (x,y) its base's middle, s its size, cl its colours (top, base) and opacity */
const s6Cloud=(c,x,y,s,cl)=>{const g=c.createLinearGradient(0,y-110*s,0,y);g.addColorStop(0,cl[0]);g.addColorStop(1,cl[1]);c.fillStyle=g;c.globalAlpha=cl[2];c.beginPath();
  [[-95,-26,42],[-40,-58,60],[30,-72,70],[95,-38,48],[-10,-30,50]].forEach(([dx,dy,r])=>{c.moveTo(x+dx*s+r*s,y+dy*s);c.arc(x+dx*s,y+dy*s,r*s,0,Math.PI*2)});c.roundRect(x-130*s,y-34*s,270*s,34*s,17*s);c.fill();c.globalAlpha=1};
/* [share6] short strokes (colour col) sparkling out from the corner (x,y) of the name, at angles q (degrees, screen), lw wide; mk 'star': small four-pointed stars there instead (a night sky); mk null: nothing */
const s6Spark=(c,x,y,q,mk,col,lw)=>{if(!mk)return;const star=mk==='star';c.strokeStyle=c.fillStyle=col;c.lineCap='round';c.lineWidth=lw;q.forEach((a,i)=>{const u=Math.cos(a*Math.PI/180),v=Math.sin(a*Math.PI/180);c.beginPath();
    if(star){const X=x+u*(60+i*14),Y=y+v*(60+i*14),r=26-i*9;for(let k=0;k<8;k++){const f=k*Math.PI/4,d=k%2?r*.36:r;c.lineTo(X+Math.sin(f)*d,Y-Math.cos(f)*d)}c.fill()}else{c.moveTo(x+u*44,y+v*44);c.lineTo(x+u*92,y+v*92);c.stroke()}})};
/* [share6] a tag: (x,y), height h, its parts [text, weight, size, colour (the tags' type colour if none)] side by side with gap g; returns its width (dry run with draw false) */
const s6Pill=(c,x,y,h,bg,parts,g,pad,draw=true)=>{let w=pad*2-g;parts.forEach(([s,wt,px])=>{s6Font(c,wt,px);w+=c.measureText(s).width+g});if(!draw)return w;
  c.fillStyle=bg;c.beginPath();c.roundRect(x,y,w,h,h/2);c.fill();c.textBaseline='middle';c.textAlign='left';let cx=x+pad;
  parts.forEach(([s,wt,px,col])=>{s6Font(c,wt,px);c.fillStyle=col||S6.pt;c.fillText(s,cx,y+h/2+px*.04);cx+=c.measureText(s).width+g});return w};
/* [share6] the profile's value without its reasons in brackets, nested ones too (two people's シンボル keeps both landmarks) */
const s6Val=k=>{const dt=[...$('prof').querySelectorAll('dt')].find(x=>x.textContent===k);if(!dt)return '';let v=dt.nextElementSibling.textContent;while(/（[^（）]*）/.test(v))v=v.replace(/（[^（）]*）/g,'');return v.trim()};
/* [share6] what the share is about: the town; its people in the order they were typed in (the town is the same either way); the tags of the characters: each character
   that made something with what it made, characters of one person that made the same thing sharing a tag (who: 0 the first person, 1 the second; the first person's tags first); the link */
const s6About=()=>{const T=town,{hits,lab,n1,b1}=T.s6,[P,Q]=T.two&&T.B.n===n1&&T.B.b===b1&&!(T.A.n===n1&&T.A.b===b1)?[T.B,T.A]:[T.A,T.B],ks=[];
  hits.forEach(h=>{const l=lab(h),who=T.two&&!P.hits.show.includes(h)&&Q.hits.show.includes(h)?1:0;if(!l)return;const q=ks.find(x=>x.lab===l&&x.who===who);
    if(q){if(!q.src.includes(h.src))q.src+=h.src}else if(!ks.some(x=>x.who===who&&x.src.includes(h.src)))ks.push({src:h.src,lab:l,who})});ks.sort((a,b)=>a.who-b.who);
  return {T,ks,P,Q,who:T.two?`${P.n}＆${Q.n}`:P.n,link:location.href.split('#')[0]+'#'+encodeURIComponent((T.two?[P.n,P.b,Q.n,Q.b]:[P.n,P.b]).join('|'))}};
/* [share6] more tags for a town with fewer than three (green): its landmarks and the sights the app's collection counts in it (「あつめた名所と特殊効果」) that are not on the
   picture yet, then the symbol itself (a green dot and the name), then the town's flower from the profile ([label, value]) */
const s6More=S=>{const s=seenIn(S.T),sym=s6Val('シンボル'),n=[...s.lm.map(k=>(CLM.find(l=>l.k===k)||{}).n),...s.fx.map(k=>(CFX.find(([q])=>q===k)||[])[1])].filter(x=>x&&!S.ks.some(q=>q.lab===x));
  return [...new Set([...n.filter(x=>!sym.includes(x)),...n.filter(x=>sym.includes(x)),...['町の花'].map(k=>[k,s6Val(k)]).filter(q=>q[1])])]};
/* [share6] the card's tags in rows: the characters' tags (two people: the first person's pink, the second's light blue); one person: the birth month and its season (when the month gave the season) while it
   fits; fewer than three: filled up with s6More's. One row if it fits at 80% size or more, else two or three (smaller only if three rows are not enough). Long wordings
   are shortened (S6SHORT) when the full ones do not fit one row at full size. Returns {k, rows:[[tag, width]]}, a tag [colour, parts, gap] */
const s6Tags=(c,S,pw)=>{const T=S.T,pill=(q,sh,k)=>[q.who?S6.blue:S6.pink,[[q.src,900,Math.round(48*k)],[sh&&S6SHORT[q.lab]||q.lab,700,Math.round(30*k)]],Math.round(24*k)],
    mon=k=>[S6.blue,[[T.mon+'月',900,Math.round(42*k)],[T.season,900,Math.round(42*k)]],Math.round(34*k)],
    more=(s,k)=>[S6.green,[Array.isArray(s)?[s[0],700,Math.round(26*k),S6.pin]:['●',900,Math.round(22*k),S6.pin],[Array.isArray(s)?s[1]:s,900,Math.round(34*k)]],Math.round(12*k)],
    wd=(t,k)=>s6Pill(c,0,0,0,t[0],t[1],t[2],30*k,false),
    wrap=(ts,k)=>{const rows=[[]];let x=0;ts.forEach(t=>{const w=wd(t,k);if(x&&x+w>pw){rows.push([]);x=0}rows[rows.length-1].push([t,w]);x+=w+20*k});return rows},
    mk=(sh,ex)=>k=>[...S.ks.map(q=>pill(q,sh,k)),...ex.map(f=>f(k))],
    /* the fewest rows (up to 3) and the largest size (down to 80%) for these tags: [rows, size]; more than fits three rows: smaller still */
    best=(sh,ex)=>{const m=mk(sh,ex);for(let n=1;n<=3;n++)for(const k of [1,.95,.9,.85,.8])if(wrap(m(k),k).length<=n)return [n,k];let k=.75;while(k>.4&&wrap(m(k),k).length>3)k-=.05;return [3,k]};
  let sh=false,ex=[],[n,k]=best(sh,ex);if(n>1||k<1){sh=true;[n,k]=best(sh,ex)}
  /* one more tag: only if the rows and the size stay; with fewer than three tags the long wordings may be shortened for it, and the row may go down to 90% */
  const add=f=>{const [a,b]=best(sh,[...ex,f]);if(a===n&&b===k){ex.push(f);return}if(S.ks.length+ex.length>=3)return;const [n2,k2]=best(true,[...ex,f]);if(n2===n&&k2>=Math.min(k,.9)){sh=true;k=k2;ex.push(f)}};
  if(!T.two&&T.mon)add(mon);for(const s of s6More(S)){if(S.ks.length+ex.length>=3)break;add(q=>more(s,q))}
  return {k,rows:wrap(mk(sh,ex)(k),k)}};
const s6Card=(c,W,H,S)=>{const L=S6L,T=S.T,th=S6TH[T.time]||S6TH.昼,sk=th.sky,bg=c.createLinearGradient(0,0,0,H);S6=th.pal;bg.addColorStop(0,sk[0]);bg.addColorStop(.55,sk[1]);bg.addColorStop(1,sk[2]);c.fillStyle=bg;c.fillRect(0,0,W,H);
  /* the tags' rows, and the card's place: each row after the first makes it taller */const cx=L.cardSide,cw=W-2*L.cardSide,px=cx+L.cardPad,pw=cw-2*L.cardPad,G=s6Tags(c,S,pw),ph=G.rows.length>1?68:76,pp=ph+12,
    ch=L.cardH+(G.rows.length-1)*pp,cy=H-L.cardBottom-ch;
  /* the town, as large as fits between whose town it is and the card (its foot just over the card's edge: a gap below it under 0), then moved up or down by isleDY, on a soft shadow */
  const I=s6Isle(1200,1100,th.lift),y0=L.whoY+L.isleTop,y1=cy-L.isleBottom,s=Math.min((W-2*L.isleSide)/I.w,(y1-y0)/I.h,L.isleMax),iw=I.w*s,ih=I.h*s,ix=(W-iw)/2,iy=y1-ih+L.isleDY;
  const hg=c.createRadialGradient(W/2,240,30,W/2,240,460);hg.addColorStop(0,`rgba(${th.halo})`);hg.addColorStop(1,`rgba(${th.halo.slice(0,3)},0)`);c.fillStyle=hg;c.fillRect(0,0,W,H);@TODSKY@
  @CLOUDS@
  /* the label, its type and padding in step with its height */const lk=L.labelH/82;c.letterSpacing=5*lk+'px';s6Font(c,900,40*lk);const lt='名前からできたまち',lw=c.measureText(lt).width+86*lk;c.fillStyle=th.lb[0];c.beginPath();c.roundRect((W-lw)/2,L.labelY,lw,L.labelH,L.labelH/2);c.fill();
  c.fillStyle=th.lb[1];c.textAlign='center';c.textBaseline='middle';c.fillText(lt,W/2+2.5*lk,L.labelY+L.labelH/2+2*lk);c.letterSpacing='0px';
  /* the name, as big as fits */const nt=`「${T.name}」`,nf=s6Fit(c,nt,900,L.nameMax,W-260),nw=c.measureText(nt).width;c.textAlign='center';c.textBaseline='alphabetic';c.fillStyle=th.ink;c.fillText(nt,W/2,L.nameY+nf*.36);
  s6Spark(c,Math.max(128,W/2-nw/2+24),L.nameY-42,[-128,-168],th.mk,th.sp,th.sw);s6Spark(c,Math.min(W-128,W/2+nw/2-24),L.nameY-42,[-52,-12],th.mk,th.sp,th.sw);
  /* whose town, between two thin lines */c.letterSpacing='6px';const wt=`${S.who} のまち`;s6Fit(c,wt,900,50,W-380);const ww=c.measureText(wt).width;c.textAlign='center';c.fillStyle=th.ink;c.fillText(wt,W/2+3,L.whoY);c.letterSpacing='0px';
  {const ll=Math.min(110,(W-ww)/2-60);if(ll>24){c.fillStyle=th.ink;c.fillRect(W/2-ww/2-26-ll,L.whoY-17,ll,3);c.fillRect(W/2+ww/2+26,L.whoY-17,ll,3)}}
  const sg=c.createRadialGradient(0,0,0,0,0,1);sg.addColorStop(0,'rgba(60,110,165,.26)');sg.addColorStop(1,'rgba(60,110,165,0)');c.save();c.translate(W/2,iy+ih*.8);c.scale(iw*.5,ih*.16);c.fillStyle=sg;c.beginPath();c.arc(0,0,1,0,Math.PI*2);c.fill();c.restore();
  c.save();c.shadowColor='rgba(40,90,140,.16)';c.shadowBlur=36;c.shadowOffsetY=10;c.fillStyle=S6.cream;c.beginPath();c.roundRect(cx,cy,cw,ch,L.cardR);c.fill();c.restore();
  c.imageSmoothingQuality='high';c.drawImage(I.cv,I.sx,I.sy,I.sw,I.sh,ix,iy,iw,ih);@BIRDS2D@
  /* the tags, each row centred */G.rows.forEach((r,i)=>{let x=px+(pw-r.reduce((a,[,w])=>a+w+20*G.k,-20*G.k))/2;r.forEach(([t,w])=>{s6Pill(c,x,cy+L.pillY+i*pp,ph,t[0],t[1],t[2],30*G.k);x+=w+20*G.k})});
  /* six of the profile's rows, in two columns */const tr=[['季節','時間'],['地形','人口'],['シンボル','名物']],gw=56,colw=(pw-gw)/2,ty=cy+L.tableY+(G.rows.length-1)*pp;
  c.fillStyle=S6.rule;c.fillRect(px+colw+gw/2-1,ty+14,2,3*L.rowH-28);
  tr.forEach((r,i)=>r.forEach((key,j)=>{const x=px+j*(colw+gw),y=ty+i*L.rowH;s6Line(c,key,x,y+28,700,25,S6.lab,colw);s6Line(c,s6Val(key)||'—',x,y+70,900,36,S6.navy,colw);
    if(i<2){c.fillStyle=S6.rule;c.fillRect(x,y+L.rowH-4,colw,2)}}))};
/* [share6] the post's text: two people's towns say that their two towns joined; then the town's name and the first two meanings, each with its characters
   (characters that made the same thing share one: 「結」と「愛」はハートの広場); a name that made nothing says the month's season */
const s6Text=S=>{const T=S.T,why=S.ks.reduce((a,q)=>{const p=a.find(x=>x.lab===q.lab);if(p)p.src.push(...q.src);else a.push({lab:q.lab,src:[...q.src]});return a},[]).map(q=>`${q.src.map(s=>`「${s}」`).join('と')}は${q.lab}`);
  if(T.mon&&!T.two)why.push(`「${T.mon}月」は${T.season}`);
  return `${T.two?`${S.P.n}のまちと${S.Q.n}のまちがつながりました。ふたりの`:'わたしの'}名前からできたまちは「${T.name}」。${why.length?why.slice(0,2).join('、')+'。':''} #名前からできるまち`};
/* [share6] the sheet: the picture is made once the sheet is up (the fonts first); the system's share sheet where it takes a file (phones), elsewhere: save it, and copy the text with the link */
let s6S=null,s6B=null,s6U='';
const s6File=()=>new File([s6B],`${s6S.T.name}.png`,{type:'image/png'});
const s6Show=async()=>{const S=s6S;if(document.fonts)await Promise.all(['700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,S6T+S.who+S.T.name+S.ks.map(q=>q.src+q.lab).join('')+s6More(S).join('')+'町の花'))).catch(()=>{});
  await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));if(S!==s6S||!$('s6d').open||!R3.s6ok())return;const cv=s6Cv(1080,1350);s6Card(cv.getContext('2d'),1080,1350,S);
  cv.toBlob(b=>{if(!b||S!==s6S)return;s6B=b;URL.revokeObjectURL(s6U);s6U=URL.createObjectURL(b);const im=new Image();im.alt=`「${S.T.name}」 ${S.who} のまち`;im.src=s6U;$('s6p').replaceChildren(im)},'image/png')};
$('s6b').addEventListener('click',()=>{if(!town||!town.s6||$('keep').disabled||!R3.s6ok||!R3.s6ok())return;s6S=s6About();s6B=null;
  let can=false;try{can=!!navigator.canShare&&navigator.canShare({files:[new File(['x'],'a.png',{type:'image/png'})]})}catch(e){}$('s6go').hidden=!can;$('s6sv').hidden=can;
  $('s6p').replaceChildren();$('s6d').showModal();s6Show()});
$('s6go').addEventListener('click',()=>{if(!s6B)return;navigator.share({files:[s6File()],text:s6Text(s6S)+'\n'+s6S.link}).catch(()=>{})});
$('s6sv').addEventListener('click',()=>{if(!s6B)return;const a=document.createElement('a');a.href=s6U;a.download=s6File().name;a.click()});
$('s6ln').addEventListener('click',async()=>{const b=$('s6ln');try{await navigator.clipboard.writeText(s6Text(s6S)+'\n'+s6S.link);b.textContent='コピーしました'}catch(e){b.textContent='コピーできませんでした'}setTimeout(()=>b.textContent='文とリンクをコピー',1800)});
"""


def fill(s, d):
    for k, v in d.items():
        s = s.replace('@%s@' % k, v)
    assert '@' not in s.replace('@media', ''), s[s.index('@'):][:40]
    return s


def load_layout(path):
    """LAYOUT with the values in the JSON file at path (an object of LAYOUT's keys and numbers) put in"""
    with open(path, encoding='utf-8') as f:
        got = json.load(f)
    if not isinstance(got, dict):
        sys.exit('--layout: %s is not a JSON object' % path)
    bad = [k for k, v in got.items() if k not in LAYOUT or isinstance(v, bool) or not isinstance(v, (int, float))]
    if bad:
        sys.exit('--layout: unknown key or not a number: %s (keys: %s)' % (', '.join(bad), ', '.join(LAYOUT)))
    return {**LAYOUT, **got}


# the marks beside the name on a dusk sky (dusk set 1..3; --mark): 0 as first made (pale cream rays), a none, b bolder rays in the label's coral red,
# c small four-pointed sparkles in warm white (as the night's stars)
MARK = {'0': {}, 'a': dict(mk=None), 'b': dict(sp='#cf4a3a', sw=15), 'c': dict(mk='star', sp='#fff6dc')}


def edits(lay, birds, tod=('0', '0', '0'), mark='0', sky=True):
    """tod: the set (TOD's key) for morning, dusk and night"""
    th = json.loads(json.dumps(dict(昼=DAY, 朝=TOD[tod[0]]['朝'], 夕方=TOD[tod[1]]['夕方'], 夜=TOD[tod[2]]['夜'])))
    if tod[1] != '0':
        th['夕方'].update(MARK[mark])
    own = any(k != '0' for k in tod)
    """[(what, old, new)]: each old must occur exactly once in the app"""
    b = dict(BIRDS[birds], S6L=json.dumps(lay, separators=(',', ':')), S6TH=json.dumps(th, separators=(',', ':'), ensure_ascii=False),
             TODSKY=TODSKY.replace('@MOON@', '' if sky else TODMOON) if own else '', SKYDEF=SKYDEF if sky else '', FW3D=FW3D if sky else '',
             CLOUDS='s6Sky(c,W,H,T,th,I,ix,iy,iw,ih,cy);' if sky else CLOUDS0, THNOTE=", glow (a low sun's glow), stars (a night sky: so many stars, and a moon)" if own else '')
    return [
        ('the end of the style sheet', CSS_OLD, CSS_OLD.replace('</style>', CSS + '</style>')),
        ('the button 「このまちを残す」', BTN_OLD, BTN_NEW),
        ('the KANJIDIC2 footer (the sheet goes before it)', FOOT_OLD, DIALOG + FOOT_OLD),
        ('R3.spin / R3.resetView at the end of the 3D part', LENS_OLD, LENS_OLD + fill(LENS, b)),
        ("the making-of show's characters in build()", SHOWN_OLD, SHOWN_NEW),
        ('「できました」 (the town stands) in build()', STAND_OLD, STAND_NEW),
        ("let mode='two' at the start of the UI part", LINK_OLD, LINK_NEW),
        ("the opening's cta click", OPEN_OLD, OPEN_NEW),
        ('the last lines of the script', END_OLD, END_NEW),
        ('the 紹介文をコピー handler (the share code goes before it)', JS_OLD, fill(JS, b) + JS_OLD),
    ]


def main():
    ap = argparse.ArgumentParser(description='「まちを送る」 variant 6 「空にうかぶまち」 for the current app body')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--layout')
    ap.add_argument('--birds', choices=sorted(BIRDS), default='draw')
    ap.add_argument('--tod', choices=sorted(TOD), default='0')
    for k in ('asa', 'yu', 'yoru'):
        ap.add_argument('--tod-' + k, choices=sorted(TOD))
    ap.add_argument('--mark', choices=sorted(MARK), default='0')
    ap.add_argument('--sky', choices=['on', 'off'], default='on')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    tod = (a.tod_asa or a.tod, a.tod_yu or a.tod, a.tod_yoru or a.tod)
    ed = edits(load_layout(a.layout) if a.layout else LAYOUT, a.birds, tod, a.mark, a.sky == 'on')
    bad = [(what, t.count(old), old) for what, old, _ in ed if t.count(old) != 1]
    for mark in ('[share6]', 'id="s6', 'S6LINK'):
        if mark in t:
            bad.append(('already patched? found %r' % mark, t.count(mark), mark))
    if bad:
        for what, n, old in bad:
            print('anchor count %d, %s: %r' % (n, what, old[:90]), file=sys.stderr)
        sys.exit(1)
    if a.check:
        print('ok: every anchor occurs exactly once (%d anchors)' % len(ed))
        return
    if not a.out:
        ap.error('-o OUT is needed (or --check)')
    out = os.path.realpath(a.out)
    if out == FORBIDDEN or out.startswith(FORBIDDEN + os.sep):
        sys.exit('refusing to write under ' + FORBIDDEN)
    for _, old, new in ed:
        t = t.replace(old, new, 1)
    open(out, 'w', encoding='utf-8').write(t)
    print('wrote', out, '(birds: %s, tod morning/dusk/night: %s, mark: %s, sky: %s)' % (a.birds, '/'.join(tod), a.mark, a.sky))


if __name__ == '__main__':
    main()

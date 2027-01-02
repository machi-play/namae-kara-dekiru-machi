#!/usr/bin/env python3
r"""[sharevideo] 「まちを送る」の動画がかくかくする: the clip is now made frame by frame, so it is even however slow the device is.

  python3 fix_sharevideo_smooth.py --src IN --variant 1|2 --check      verify that every anchor occurs exactly once (prints ok)
  python3 fix_sharevideo_smooth.py --src IN --variant 1|2 -o OUT       write the patched app
IN is the app WITHOUT the share video: this script applies fix_sharevideo.py (beside it, same --variant) first, in memory, and then changes how
the clip is recorded. The sheet, the two clips' contents and everything fix_sharevideo.py says about the stage stay as they are.

What was wrong (measured, headless, software GL; the town's frames take 0.25 to 1 s each there)
  * the clip was recorded by MediaRecorder from the canvas's stream: the FILE's time is the wall clock. The clip's own clock went on by the real time
    of each frame, at most 0.1 s a frame, so a device slower than 10 town frames a second drew the town in steps of exactly 0.1 s of the clip
    (10 pictures a second at best) while the file's time ran 2.6 to 12 times longer: the as-recorded files have 36 to 66 frames in 21 to 131 s,
    frame intervals 0.27..1.6 s (median 0.55..1.7 s), none at the nominal 1/30 s.
  * MediaRecorder's encoder also dropped about half of the drawn frames (68 drawn, 36 in the file), so the steps in the file were 0.1 and 0.2 s mixed.
  * for the test page those files were put back to the clip's own speed: 34 to 53 different pictures in 7 to 11.6 s, under 5 a second, each standing
    0.2 s (median). That is the かくかく.
  The video proposals of December (案5 / 5b, share/fix_share.py) did not have this: they gave each drawn frame to the browser's video encoder
  (WebCodecs VideoEncoder) stamped with its own moment i/30 s and wrote the MP4 themselves; the change to MediaRecorder + captureStream (real time)
  in fix_sharevideo.py is what made the clip depend on the device's speed.

What this does
  * every frame is drawn for its own moment i/30 s (the eye, the coming-down, the flashes, the words AND the town's own motions: cars, birds, snow
    step by 1/30 s too) and given to VideoEncoder (H.264 baseline, 720×900, 4 Mbit/s, a key frame every second) with the timestamp i/30 s; the
    encoded frames are written into an MP4 here (svMp4: one video track, every sample 1/30 s long). So the file always has exactly 30 frames a
    second at even intervals and the eye moves by the same step whatever the device; a slow device only takes longer to make it.
  * a frame is never drawn ahead of the real clock (the town's motions run on it, and the stage goes on from the real clock afterwards), so a fast
    device takes the clip's length, as before; a slow one takes (number of frames) × (its time for a frame). The encoder is never given more than
    3 frames ahead.
  * 「動画」 is offered where VideoEncoder takes this H.264 setting (asked once at the start); elsewhere the sheet has the picture only. MediaRecorder
    is no longer used (no second, uneven way to make the clip is kept).
  * stopping (閉じる, Esc, 絵, the page going to the background) closes the encoder and puts the town back, as before.

Inserted code is marked /* [sharevideo] ... */. Every anchor must occur exactly once. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'
HERE = os.path.dirname(os.path.abspath(__file__))


def base():
    """fix_sharevideo.py's names (its patch(), its pieces), without running its main()"""
    src = open(os.path.join(HERE, 'fix_sharevideo.py'), encoding='utf-8').read()
    if not src.rstrip().endswith('\nmain()'):
        sys.exit('fix_sharevideo.py: not as expected')
    ns = {}
    exec(compile(src.rstrip()[:-len('main()')], 'fix_sharevideo.py', 'exec'), ns)
    return ns


OK_NEW = r"""/* [sharevideo] the clip's frames a second, and the encoder's setting (H.264 baseline, level 3.1); svOk: this browser's VideoEncoder takes it (asked once; until then, and elsewhere, there is no 動画) */
const SVF=30,SVC={codec:'avc1.42001f',width:720,height:900,bitrate:SV.bps,framerate:SVF,avc:{format:'avc'}};let svOk=false;
if(window.VideoEncoder)VideoEncoder.isConfigSupported(SVC).then(r=>{svOk=!!r.supported}).catch(()=>{});
/* [sharevideo] the MP4 file of the encoded frames ch ([bytes, is a key frame]): one H.264 track W×H (desc: the encoder's avcC), every sample 1/SVF s long, the table the players read
   (sizes, key frames, timing) first, then the frames in one block */
const svMp4=(W,H,desc,ch)=>{const T=new TextEncoder(),n=ch.length,N=(...v)=>{const a=new Uint8Array(v.length*4),d=new DataView(a.buffer);v.forEach((x,i)=>d.setUint32(i*4,x));return a},
    box=(t,...p)=>{const a=new Uint8Array(8+p.reduce((s,x)=>s+x.length,0));new DataView(a.buffer).setUint32(0,a.length);a.set(T.encode(t),4);let o=8;p.forEach(x=>{a.set(x,o);o+=x.length});return a},
    M=N(0x10000,0,0,0,0x10000,0,0,0,0x40000000),ft=box('ftyp',T.encode('isom'),N(512),T.encode('isomiso2avc1mp41')),
    moov=o=>box('moov',box('mvhd',N(0,0,0,SVF,n,0x10000,0x1000000,0,0),M,N(0,0,0,0,0,0,2)),box('trak',box('tkhd',N(3,0,0,1,0,n,0,0,0,0),M,N(W*65536,H*65536)),
      box('mdia',box('mdhd',N(0,0,0,SVF,n,0x55c40000)),box('hdlr',N(0,0),T.encode('vide'),N(0,0,0),T.encode('VideoHandler\0')),
        box('minf',box('vmhd',N(1,0,0)),box('dinf',box('dref',N(0,1),box('url ',N(1)))),
          box('stbl',box('stsd',N(0,1),box('avc1',N(0,1,0,0,0,0,W*65536+H,0x480000,0x480000,0,0x10000),new Uint8Array(30),N(0x18ffff),box('avcC',desc))),
            box('stts',N(0,1,n,1)),box('stss',N(0,ch.filter(x=>x[1]).length,...ch.flatMap((x,i)=>x[1]?[i+1]:[]))),box('stsc',N(0,1,1,n,1)),
            box('stsz',N(0,0,n,...ch.map(x=>x[0].length))),box('stco',N(0,1,o))))))),
    head=ft.length+moov(0).length+8;return [ft,moov(head),box('mdat',...ch.map(x=>x[0]))]};
"""
REC_S = "/* recording: the fonts for the words first;"
REC_E = "$('svt').addEventListener('click',"
REC_NEW = r"""/* recording, frame by frame: the fonts for the words first; the clip's canvas goes into the sheet, so what is recorded is seen; the town is taken apart, then frame i is
   drawn for its own moment i/SVF s (the town's own motions at that moment too) and given to the video encoder stamped with that moment, so the file runs at an even
   SVF frames a second however long a frame took. A frame is never drawn ahead of the real clock, and the encoder is never more than 3 frames behind. After the last
   frame the town is put back (L.done) and the file is written; given up before that, the town is put back, the encoder is closed and nothing is kept */
const svRec=async()=>{const S=s6S,W=720,H=900,again=()=>svV&&!svR&&!svC&&S===s6S&&$('s6d').open;S6=(S6TH[S.T.time]||S6TH.昼).pal;
  if(!R3.s6ok()){/* a recording just given up is still putting the town back */setTimeout(()=>{if(again())svRec()},200);return}
  const cv=s6Cv(W,H),c=cv.getContext('2d'),L=R3.svlens(W,H),F=svFeat(S,L),ch=[];let raf=0,i=0,desc=null,enc=null;
  const end=()=>{cancelAnimationFrame(raf);svR=null;L.done();if(enc&&enc.state!=='closed')enc.close()};
  svR=end;$('svp').replaceChildren(cv);
  if(document.fonts)await Promise.all(['700','900'].map(w=>document.fonts.load(`${w} 40px "Zen Maru Gothic"`,S6T+S.who+S.T.name+F.map(f=>f.pill[1].map(p=>p[0]).join('')).join('')))).catch(()=>{});
  if(svR!==end)return;
  L.take(()=>{const n=Math.round(svLen(L,F)*SVF),T0=performance.now();
    enc=new VideoEncoder({output:(k,m)=>{const d=m&&m.decoderConfig&&m.decoderConfig.description;if(d)desc=new Uint8Array(ArrayBuffer.isView(d)?d.buffer.slice(d.byteOffset,d.byteOffset+d.byteLength):d);
      const b=new Uint8Array(k.byteLength);k.copyTo(b);ch.push([b,k.type==='key'])},error:()=>{if(svR===end)svTab(false)}});enc.configure(SVC);
    const one=()=>{if(enc.encodeQueueSize>2||performance.now()<T0+i*1000/SVF){raf=requestAnimationFrame(one);return}
      svFrame(c,W,H,S,L,F,i/SVF,T0+i*1000/SVF);const f=new VideoFrame(cv,{timestamp:Math.round(i*1e6/SVF),duration:Math.round(1e6/SVF)});enc.encode(f,{keyFrame:i%SVF===0});f.close();
      if(++i<n){raf=requestAnimationFrame(one);return}
      svR=null;L.done();enc.flush().then(()=>{enc.close();if(!desc||S!==s6S||S.T!==town)return;const f=new File(svMp4(W,H,desc,ch),`${S.T.name}.mp4`,{type:'video/mp4'});
        svDrop();svC={f,u:URL.createObjectURL(f)};if(svV&&$('s6d').open)svPut()}).catch(()=>{})};
    raf=requestAnimationFrame(one)})};
"""
# variant 2 has no close-ups (as in fix_sharevideo.py)
V2 = ((",F=svFeat(S,L),ch=[]", ",ch=[]"), ("+F.map(f=>f.pill[1].map(p=>p[0]).join('')).join('')", ""), ("svLen(L,F)", "svLen(L)"), ("svFrame(c,W,H,S,L,F,i/SVF,", "svFrame(c,W,H,S,L,i/SVF,"))
TAB_A = "$('svt').hidden=!svMime();"
TAB_B = "$('svt').hidden=!svOk;"
CLK_A = "/* [sharevideo] the clip's frame at s seconds (now: the real clock, for the town's own motions) */"
CLK_B = "/* [sharevideo] the clip's frame at s seconds (now: that moment on the town's clock, for its own motions) */"


def rep(t, old, new):
    n = t.count(old)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, old[:90]))
    return t.replace(old, new)


def patch(t, v):
    ns = base()
    t = ns['patch'](t, v)
    mime = ns['COMMON1'].split('\n', 1)[1]          # the comment and svMime (after svE's line)
    t = rep(t, mime, OK_NEW)
    t = rep(t, TAB_A, TAB_B)
    t = rep(t, CLK_A, CLK_B)
    for a in (REC_S, REC_E):
        if t.count(a) != 1:
            sys.exit('anchor occurs %d times (need exactly 1): %r' % (t.count(a), a[:90]))
    new = REC_NEW
    if v == '2':
        for old, nw in V2:
            new = rep(new, old, nw)
    t = t[:t.index(REC_S)] + new + t[t.index(REC_E):]
    if 'new MediaRecorder' in t or 'captureStream' in t or 'svMime' in t:
        sys.exit('the old recorder is still referred to')
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', choices=['1', '2'], required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read(), a.variant)
    if a.check:
        print('ok')
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('ok')


main()

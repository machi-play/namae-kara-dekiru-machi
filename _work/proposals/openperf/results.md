# openperf: the opening's first seconds on a phone

Source: `/home/user/name-town/index.html`. The measurements below were made on md5 `d5137624663090ff201fa1c6c38c195d` (frozen as `index_orig_d513.html`). The patch is now rebased onto md5 `6b76f4372771da078b09ab07b881e7e0` (merge 3, `index_orig.html`), with `draw()` split out of `frame()` and the still-image hide; on that main the 15 opening frames and the town after the opening are still 0 pixels different, there are 0 page errors, and the resize redraw and still-image hide still work.
Patch: `fix_openperf.py` (`--check`, `--variant 0..4`; every anchor occurs exactly once). Test page: `openperf.html`, built by `build_page.py`; open it with `#v0`..`#v4` (default `#v4`).

## Setup

- Playwright headless Chromium, phone emulation (390x844, deviceScaleFactor 3, touch, mobile UA). Flags: SwiftShader WebGL plus `--ignore-gpu-blocklist --enable-gpu-rasterization`, so 2D canvas rasterizes off the main thread as it does on a phone.
- CPU throttle 4x and 6x through CDP `Emulation.setCPUThrottlingRate`.
- Network: every request is served from a local cache through a simulated link. Each request waits 1.5 RTT, then shares the bandwidth by gzip size.
  - Fast: 9 Mbps, 40 ms RTT.
  - Mid-tier (Lighthouse "Slow 4G"): 1.6 Mbps, 150 ms RTT.
  - The Google Fonts CSS and woff2 subsets and three.js 0.160.0 are real copies.
- Recorded on every run:
  - `PerformanceObserver` longtask and long-animation-frame entries.
  - A rAF frame log.
  - Probes, only in the measurement copies (`work/probe.py`): when the opening's clock starts (`opStart`), the opening's own `t` for every frame it draws, 3D ready, the time the opening closes, and the first frame with more than 80 WebGL draws after the close (time-to-town).
- Attribution: a CDP trace (devtools.timeline, v8, gpu, cpu_profiler) for v0 at 4x on the fast network.
- Runs: 3 per configuration (5 for the 6x time-to-town check), sequential, interleaving the variants. The table shows the median of the runs.
- The machine was shared with other agents (load 5-16), so single runs are noisy.

**Caveat.** SwiftShader is a CPU renderer. In this environment, compiling shaders, the first WebGL draw, and every later 3D frame (which pays a WebGL readback here) cost far more than they would on a phone GPU. The timings below are relative evidence, not phone milliseconds.

## 1. Where the early jank comes from (v0, 4x CPU, fast network)

`t` is the opening's own clock (0 = first moving frame; the names fall 0-2.2 s, the houses rise at 3.0-3.6 s, the title comes in at 4.35-5.4 s).

| ms from navigation | opening t | task (ms) | what it is |
|---|---|---|---|
| 842 | before start (still frame) | 318 | first layout of the whole page under the overlay (layout 242, style 39); before first paint |
| 1263 | -0.58 (still) | 114 | first canvas draw of the opening (ResizeObserver, `show(0)`), canvas commit |
| 1485 | -0.35 (still) | 281 | relayout and text shaping as the Zen Maru Gothic subsets arrive (layout 129, paint 54, canvas commit 56) |
| 1956 | +0.12 | 69 | another font-subset relayout (41) |
| 2623-2795 | +0.8 to +1.0 | 55-71 | ordinary opening frames: the 2D canvas draw and commit at 4x |
| **2941** | **+1.10** | **2263** | one task: three.js module evaluation, WebGL context, the small models (about 370 ms), then the demo town under the opening, `makeTown` + `layout` (58) and **`R3.build` run to its end in one go (about 1300)** |
| **5204** | **+3.37** | **5717** | **first WebGL draw of the demo town under the opaque opening**: all shaders compiled and linked at once (GPU wait 4490, inflated by SwiftShader), buffer uploads, shadow map, bloom |
| then every frame | +3.4 to close | 500-800 each | the demo town is redrawn under the opaque opening every frame (shadows + bloom). Here it is mostly the SwiftShader readback; on a phone it is GPU load competing with the opening |

Totals in the first 12 s, and the other suspects you named:

- Layout: 442 ms over 13 layouts (text shaping 211).
- Style recalc: 111 ms.
- Paint: 62 ms.
- Script parse and compile of the 1 MB inline module: 77 ms. V8 compiles lazily.
- Font decode: 24 ms.
- Base64 image decode: under 5 ms. The two WebP pictures are under the overlay and are decoded only when shown.
- CSS filters, blur, box-shadow and backdrop-filter: nothing measurable. The opening is a single canvas on an opaque layer, and the card's own CSS animations run under it at no measurable cost.

**Conclusion.** The early jank is the 3D work that lands inside the opening's first scenes:

1. The demo town is built in one go.
2. Its first draw compiles every shader at once.
3. It is then redrawn every frame although nothing of it can be seen.

Font-subset relayouts are a minor, earlier cost (mostly before the opening starts moving). They were left alone, because changing font loading could change the look.

## 2. The fixes (all scheduling or loading; no CSS, canvas, timing or look change)

All variants are cumulative.

| variant | what it does | reference |
|---|---|---|
| 0 現在 | unchanged | |
| 1 分けて建てる | While the opening moves, the demo town is built in the app's own 12 ms slices (as `R3.make` already does for user towns); once the opening stands still or is gone, the rest runs at once. Nothing is drawn while the opening moves above it. The town is drawn once in the still last scene (uploads, shadows), and then not again until the opening is gone. | the app's `slices` / R3.make |
| 2 シェーダーも小分け | 1, plus before that first draw the shaders are compiled a few materials at a time, linked or polled one program per slice. Where the browser has `KHR_parallel_shader_compile` (Chrome on Android does), they compile in the background, as three.js `compileAsync` does. | three.js compileAsync / KHR_parallel_shader_compile |
| 3 先読み | 2, plus `<link rel=modulepreload>` for three.js and its 12 add-on modules, right after the import map, so they are fetched while the page is read instead of one after another once the 1 MB script has run | web.dev "modulepreload" |
| 4 3D準備も小分け | 3, plus the 3D set-up gives the opening a frame (`await setTimeout`) after the WebGL context and before the small models | web.dev "Optimize long tasks" |

Dropped after measuring:

- **A 30 ms slice budget.** The town came later (median 20.4 s vs 14.4 s) and the longest frames got worse (1.2 s vs 0.5 s).
- **Double-rAF before starting the opening clock.** The first frame after the clock starts was already on time (1-68 ms), so there was nothing to gain.
- **CSS changes.** Not allowed, and nothing measurable to gain.

## 3. Results

### Round 1: all variants, same conditions (median of 3)

Columns:

- **longest frame:** the longest gap between two opening frames, over t = 0-7 s.
- **dropped:** frames missed at 60 fps over t = 0-7 s.
- **long tasks:** the sum of long tasks from opStart to +7 s.

| net, CPU | v0 longest / dropped / long tasks | v1 | v2 | v3 | **v4** |
|---|---|---|---|---|---|
| fast, 4x | 2199 / 371 / 6063 | 296 / 163 / 1101 | 306 / 162 / 942 | 474 / 167 / 1085 | **259 / 122 / 776** |
| fast, 6x | 1518 / 374 / 6436 | 706 / 278 / 1631 | 525 / 246 / 1239 | 592 / 250 / 1119 | **337 / 242 / 1009** |
| mid, 4x | 1979 / 288 / 4244 | 321 / 127 / 811 | 320 / 150 / 680 | 181 / 136 / 235 | **157 / 150 / 633** |
| mid, 6x | 2308 / 371 / 4988 | 703 / 285 / 3661 | 1215 / 313 / 4100 | 385 / 275 / 2084 | **269 / 282 / 2225** |

**The first scenes alone (t = 0-3.6 s).** The multi-second freezes are gone in every configuration, for example longest frame 1050 → 259 ms at fast/4x. The count of dropped frames there is not lower, though, because the opening's own 2D canvas costs 35-45 ms a frame at 4x in this environment, and the 12 ms build slices add small hitches. On a phone with a GPU canvas the opening frame is much cheaper.

### Round 2: which parts help (median of 3)

- **A** = 1 + 4's set-up breaks.
- **B** = A + preload.
- **v4** = B + shader slices.

| net, CPU | v0 longest | A | B | v4 |
|---|---|---|---|---|
| fast, 4x | 4353 | 496 | 234 | 316 |
| fast, 6x | 3683 | 446 | 814 | 526 |
| mid, 4x | 3464 | 550 | 119 | 118 |
| mid, 6x | 7759 | 483 | 484 | 1026 |

What each part contributes:

- **Preload (3).** three.js is ready 0.5-0.8 s earlier on the fast network, and about 5 s earlier on the mid network, where it is ready before the opening's clock even starts.
  - 3D ready relative to opStart, mid/4x: v2 4.6-5.2 s → v3 -0.8 to -0.7 s.
- **Shader slices (2).** The single first-draw task in the still last scene is shorter in all 4 configurations.
  - Medians B → v4: 3778 → 2937, 4594 → 4407, 2864 → 2571 and 4168 → 3767 ms.
  - The worst cases improve too: 5362 → 4191 and 10348 → 4707 ms.
  - Without the parallel-compile extension (not available in SwiftShader), this is the smallest win. On a phone that has the extension, compiling moves off the main thread entirely.
- **Set-up breaks (4).** In round 1, v3 → v4 lowered the longest frame in all 4 configurations: 474 → 259, 592 → 337, 181 → 157 and 385 → 269.

### Time-to-town (the demo town drawn after the opening closes, ms from opStart; median, all runs in brackets)

The opening closes by itself 2.5 s after t = 7 (9.5 s), so the town can't be seen before about 9.5 s.

| net, CPU | v0 | v4 |
|---|---|---|
| fast, 4x | 10803 [9963, 10803, 11119] | 10545 [9747, 10545, 10557] |
| mid, 4x | 13324 [12435, 13324, 17476] | 10040 [10040, 9685, 12371] |
| fast, 6x (5 runs) | 11057 [9974, 10178, 11057, 25337, 20885] | 14414 [9982, 14414, 13330, 18899, 20079] |
| mid, 6x (5 runs) | 20884 [10061, 11414, 20884, 23817, 23176] | 14154 [10139, 14154, 13378, 23268, 25869] |
| skip at t = 0.5, then the button, fast 4x (2 runs) | 13884 [9551, 18216] | 10633 [9467, 11800] |
| same, fast 6x (2 runs) | 13140 [14198, 12082] | 13292 [17084, 9499] |

- **4x:** the town is there as soon as before or sooner.
- **6x, fast network:** the median is about 3 s later in this environment. The SwiftShader first draw (2.4-4.5 s here) now runs in the still last scene and holds back the automatic close. On a phone GPU, with the shaders already compiled, that draw is a small fraction of this.
- **6x, mid network:** sooner, because of the preload.

### The look: pixel identity

- `work/shots.js` takes screenshots on a paused virtual clock (Playwright clock) with the opening's frame time pinned.
- It captures the opening at t = 0, .25, .6, 1, 1.5, 2, 2.5, 3, 3.3, 3.7, 4.2, 4.8, 5.5, 6.2 and 7.0 s, at 390x844, deviceScaleFactor 2.
- v1, v2, v3 and v4 against v0: **0 differing pixels in all 15 frames.**
- The demo card after the opening (reduced motion, so the town does not turn): **0 differing pixels.**
- See `shots/pixel_diff.txt`, `shots/opening_v0_top_v4_bottom.png` and `shots/after_opening_v0.png` / `after_opening_v4.png`.
- Page errors: 0 in every run (all measurement runs and the test page at `#v0`..`#v4`).

### Charts

`frametime_4x.png` and `frametime_6x.png` show frame time against the opening's clock, v0 (gray) against v4 (orange), for the fast and mid networks. Each line is the median run by dropped frames.

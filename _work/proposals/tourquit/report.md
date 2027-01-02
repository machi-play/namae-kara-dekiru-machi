# さわったら案内しない (tourquit)

## Cause (verified)
1. **The wheel never reached the tour's `quit`.** The stage's own wheel zoom (`host.addEventListener('wheel',…,{capture:true})`, ~L7550) calls `stopPropagation()` in the capture phase. Because of that, `fig`'s wheel listener (bubble phase) never fires, and neither does OrbitControls' wheel 'start'. Safari's trackpad pinch (gesture events) had no listener at all. So a mouse-wheel or trackpad zoom over the town never stopped the tour, whether it had started or not. This explains 「もうズームして終わっているのに…案内し始めた」.
2. **Touches made before `go()` were not remembered.** `quit` only cleared the timers and a running tour. `go()` runs from the 「できました」 badge, after the curtain has lifted and the town has dropped in. A drag or pinch during the drop-in had nothing to clear, so `go()` then scheduled the tour anyway. This explains 「画面にさわったけど…普通に案内し始めた」.
- Ruled out: pointer events reach `fig` in every phase (`#done` has pointer-events:none, and the canvas is in `fig`). Touch drags and pinches send pointerdown on iPhone emulation. Nothing in `go()` or `stop()` resets the state after a touch.

## Fix (`fix_tourquit.py`, 6 exact-once anchors)
- `fig` listens for `wheel` and `gesturestart` in the **capture** phase, so it hears them before the stage's zoom stops them.
- `userIn` flag: `quit` sets it when the making screen is not covering the stage (`#mk` hidden or `.out`). `stop()` clears it; `build()` already calls `stop()` when a town starts being made. `go()` reads it first. If it is set, `go()` still runs `tgo()` (the chips and taps) but does not schedule the tour.
- Taps or keys on the making screen (the 「タップでスキップ」 skip, taps before it shows, and the Enter key that starts the build and then bubbles to `window`) do **not** count. They act on the show, the town is not visible yet, and the Enter case would otherwise stop every Enter-built town's tour.
- Once the tour is running, any input still ends it, as before (now a wheel too).

## Repro (Playwright, town 駅子 2000-05-01; mouse 1100×900, touch = iPhone 13 emulation via CDP touch events; tour "STARTED" = a tour card opened within 9 s)

| moment | input | v0 (main) | v1 |
|---|---|---|---|
| none | – | starts | starts |
| making screen | tap, then 「タップでスキップ」 (mouse / touch) | starts | starts (intended) |
| drop-in (just after curtain lifts) | drag + wheel (mouse) | **starts** | no |
| drop-in | drag + pinch (touch) | **starts** | no |
| badge (right after go) | drag (mouse / touch) | no | no |
| 2.4 s wait | mouse wheel | **starts** | no |
| first glide | drag (mouse / touch) | ends | ends |
| tour running, card up | mouse wheel over the town | **card stays, 2nd stop at 19 s** | card closes, tour ends |
| reduced motion | none / drag after badge / skip tap | starts / no / starts | starts / no / starts |

There were no page errors in any run. Script: /tmp/claude-0/s/053378638906/scratchpad/tq/repro.js. It runs on instrumented copies v0i/v1i.html, which expose `R3` as `window.__R3` and have no auto-build snippet.

## Checks
- gate `page/v1.html 30 7`: towns 30, fail 0, errors 0, bad 0
- dkchk `page/v1.html`: `err []`
- `--check` passes on main, on guidepin3's output `/home/user/proposals/guidepin3/gp3.html` (identical to a fresh `fix_guidepin3.py` run on main) and on `gp3_gate.html`. Applying it on top of gp3.html writes without error.

# aeroplane.vision

The Aeroplane Vision landing page: the glowing Aeroplane mark over a calm starfield. There is no intro: the mark is
there from the first frame with a dim glow (one copy of its outline at half strength) that builds over 4 s into its full glow
(the nine stacked copies), and it holds. One static page (`index.html`), no build step, served by GitHub Pages.

- `?t=<seconds>` freezes the animation at that moment (for stills); `?reduce=1` shows the reduced-motion still.
- Two earlier entrances stay available, both ending on the same final frame:
  - `?intro=fly`: six glowing outlines fly in from behind the viewer and stack into place, the mark itself last,
    then a slow shimmer with one twinkle on its tip.
  - `?intro=fade`: over 12 s the mark appears in place from nothing and brightens at one steady rate.
- The glow-up and the fade are drawn as still layers (drawn once) mixed on the GPU in half float: changing the mark's
  strength in the 8-bit canvas moved in visible 1/255 steps. Measured tables (`GLOW_LUT`, `FADE_LUT`) keep each one's
  pace even.
- Phones (any portrait screen) get a stronger glow on purpose: 1.2x desktop's halo size in screen points and 1.5x
  its strength (`PHONE_BS`, `PHONE_BW`), with their own pace table (`GLOW_LUT_PHONE`). Landscape screens are untouched.
- Touch-to-glow: on a touch screen, a finger down (tap, hold or a swipe) doubles the glow's strength on a steady
  0.25 s ramp, and letting go brings it back over 0.6 s (`PRESS_GAIN`, `PRESS_UP`, `PRESS_DOWN`). Off with reduced
  motion; `?press=0..1` holds a level for stills.
- Music (temporary): `music/voidfare-drumless-loop30-stereo.ogg` (M4A where OGG Vorbis can't play), a 30-bar loop
  whose end crossfades into its start, played through Web Audio as one looping buffer (no gap at the join) at gain
  0.33 (`MUSIC_GAIN`). The player is a small script in `<head>`, so it starts before the graphics are set up. It
  starts on `music/...-head.ogg` (the loop's first 6 bars, the same samples, 371 KB), then the full loop downloads
  and takes over mid-head at the same sample, crossfaded over 40 ms (100 ms for M4A). Where the browser blocks
  sound until the visitor interacts, the first touch, click or key starts it (the browser's rule). It pauses in a
  background tab, M toggles it, `?music=0` turns it off. To remove it: delete `music/` and the music `<script>` in
  `<head>`, and the `music` getter in `window.__aeroplane`.
- `og.png` is the share image and the fallback when WebGL is unavailable (re-capture it if the look changes).
- The icons are the page's own settled mark on a transparent background: render a copy of `index.html` with the star
  count set to 0 at `?t=15` in a square viewport of 1.59 x the icon size, then `python -I tools/icon_key.py <render>
  <size> <out>` keys the navy out exactly. `favicon-32.png` is a 96 px icon scaled down (a native 32 px render fills
  in solid), `favicon-64.png` a 128 px one scaled down, `apple-touch-icon.png` a native 180 px render.
- Visitors with reduced motion on see the settled mark at once, drawn once on the GPU (the same frame as everyone
  else). Without WebGL2 the page draws that still on the CPU, computing the glow itself (no canvas `filter`, which
  older Safari lacks); `?nogl=1` forces that path for testing, `?debug=1` shows which path a device takes.

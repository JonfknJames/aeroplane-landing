# aeroplane.vision

The Aeroplane Vision landing page: over a calm starfield, the mark rises from below the frame at one steady speed
with a '70s echo stack under it (six evenly spaced outline copies that keep rising and land in it one by one), gets a
glisten, and holds. One static page (`index.html`), no build step, served by GitHub Pages.

- `?t=<seconds>` freezes the animation at that moment (for stills); `?reduce=1` shows the reduced-motion still.
- `og.png` is the share image and the fallback when WebGL is unavailable (re-capture it if the look changes).
- The icons are the page's own settled mark on a transparent background: render a copy of `index.html` with the star
  count set to 0 at `?t=6` in a square viewport of 1.59 x the icon size, then `python -I tools/icon_key.py <render>
  <size> <out>` keys the navy out exactly. `favicon-32.png` is a 96 px icon scaled down (a native 32 px render fills
  in solid), `favicon-64.png` a 128 px one scaled down, `apple-touch-icon.png` a native 180 px render.
- Visitors with reduced motion on see the settled mark at once, drawn without WebGL.

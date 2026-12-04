# aeroplane.vision

The Aeroplane Vision landing page: over a calm starfield, six glowing outlines of the mark fly in from behind the
viewer and stack into place, the mark itself last, then a slow, bold shimmer with one twinkle on its tip, and it
holds. One static page (`index.html`), no build step, served by GitHub Pages.

- `?t=<seconds>` freezes the animation at that moment (for stills); `?reduce=1` shows the reduced-motion still.
- `?intro=fade` plays the alternative entrance: over 12 s the settled mark appears in place from nothing and brightens at one
  steady rate to the same final frame, with no shimmer. The mark is drawn once into its own layer and faded on the
  GPU in half float (fading it in the 8-bit buffer moved in visible steps); a measured table keeps the pace even.
- `og.png` is the share image and the fallback when WebGL is unavailable (re-capture it if the look changes).
- The icons are the page's own settled mark on a transparent background: render a copy of `index.html` with the star
  count set to 0 at `?t=9` in a square viewport of 1.59 x the icon size, then `python -I tools/icon_key.py <render>
  <size> <out>` keys the navy out exactly. `favicon-32.png` is a 96 px icon scaled down (a native 32 px render fills
  in solid), `favicon-64.png` a 128 px one scaled down, `apple-touch-icon.png` a native 180 px render.
- Visitors with reduced motion on see the settled mark at once, drawn without WebGL.

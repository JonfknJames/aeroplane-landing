# aeroplane.vision

The Aeroplane Vision landing page: the mark flies out of a starfield as a glowing wireframe, pulses once as it lands,
gets a glisten, and holds. One static page (`index.html`), no build step, served by GitHub Pages.

- `?t=<seconds>` freezes the animation at that moment (for stills); `?reduce=1` shows the reduced-motion still.
- `og.png` is the share image and the fallback when WebGL is unavailable (re-capture it if the look changes).
- Visitors with reduced motion on see the settled mark at once, drawn without WebGL.

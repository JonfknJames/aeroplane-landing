# aeroplane.vision

The Aeroplane Vision landing page: over a calm starfield, the mark rises from below the frame as a glowing wireframe
with a '70s layered pulse (a stack of coloured outline echoes) closing up under it, gets a glisten, and holds. One static page (`index.html`), no build step, served by GitHub Pages.

- `?t=<seconds>` freezes the animation at that moment (for stills); `?reduce=1` shows the reduced-motion still.
- `og.png` is the share image and the fallback when WebGL is unavailable (re-capture it if the look changes).
- Visitors with reduced motion on see the settled mark at once, drawn without WebGL.

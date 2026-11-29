# Build notes — news-image-20261129

## Stories (29 November 2026)

Lead: Israel — Netanyahu offers Eisenkot the premiership first in a
unity rotation. Then Taiwan (elections + referendum, China circling),
California (M5.0 quake off Manhattan Beach), US Air Force Cloud One
breach, Saudi air defence vs Houthi missile. ALSO strip: Iran/Kuwait,
Spain election, Sport (Davis Cup, World Chess Game 4 drawn 2-2).

## Render

- `build.py` (Python 3 + Pillow, no network) draws the whole 1024x1024
  newspaper front page: cream paper, red top bar, "THE WORLD" masthead,
  red dateline rule, lead story with a flat-vector navy panel (parliament
  building + two figures shaking hands), a 2x2 card grid with small flat
  icons, an ALSO strip, and a sources footer.
- `main.py` (standard library only) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (default `/output/entry.png`).
- Fonts: Liberation Serif / DejaVu Sans from the system font directory.

## Checks

- Visual check (29 Nov 2026): opened entry.png and inspected it — all
  text legible, no clipping or overlap. First render had two defects,
  both fixed in build.py: the parliament dome poked above the navy panel
  into the deck text, and the ALSO strip ran into the sources footer.
  Second render is clean.
- Determinism: `build.py` re-render is byte-identical
  (SHA-256 bea8d81c8b1f556229fb2a8bee68fabe535947affc34e4018351e0c7f2f6bdbf).
  `main.py` run twice to two different output dirs gives byte-identical
  files with the same SHA-256.
- Size: 1024x1024 PNG, 124,886 bytes (< 1 MiB).

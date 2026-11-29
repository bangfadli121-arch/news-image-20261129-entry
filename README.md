# 29 November 2026 in One Image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/bangfadli121-arch/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/bangfadli121-arch/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page summing up the world's news of Sunday 29 November
2026 in a single 1024x1024 image, for the make.fun competition
[news-image-20261129](https://make.fun/bounty/news-image-20261129)
("Sum up 29 November's world news in one image").

![29 November 2026 in One Image](entry.png)

## The day's news

1. **Israel (lead)** — Netanyahu offered rival Gadi Eisenkot the
   premiership first in a unity-government rotation, with himself as
   alternate prime minister. Likud is the largest party but far short of a
   majority; Eisenkot has until 6 December to form a government, and the
   two men agreed to meet on Sunday morning.
   *(CNN, Reuters, The New York Times, The Times)*
2. **Taiwan** — Local elections and a nuclear referendum; Chiang Wan-an
   re-elected mayor of Taipei, the ruling DPP made gains, and China sent
   33 warplanes and 8 warships around the island ahead of the vote.
   *(The Economist, Reuters)*
3. **California** — A magnitude 5.0 earthquake struck off Manhattan
   Beach, Los Angeles, at 09:30 on Saturday, with aftershocks up to M4.5.
   About 15.8 million people felt it; no major injuries or damage — the
   biggest LA quake since 2014. *(USGS, AP, CNN)*
4. **United States** — Hackers breached Cloud One, the US Air Force's
   main cloud platform (reported by Reuters on 27 November), found during
   maintenance; US Cyber Command was called in. Who did it and whether
   data was taken are unknown. *(Reuters)*
5. **Saudi Arabia** — Saudi air defences intercepted a Houthi missile;
   the Houthis claimed strikes on Riyadh airport and energy sites.
6. **Iran / Kuwait** — Iran highlighted Europe's war role after an
   Italian was killed in an attack in Kuwait. *(Al Jazeera)*
7. **Spain** — General election, with results counted through
   29 November.
8. **Sport** — Davis Cup: Alcaraz takes Spain to the final. World Chess
   Championship Game 4: Gukesh v Sindarov drawn, 2-2.

## How to run

Render the image from scratch (Python 3 + Pillow, no network):

```sh
python3 build.py
```

Copy the rendered image to the output directory (standard library only):

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` copies the `entry.png` in this repository; `build.py` redraws
it deterministically from the story data in the script. Both runs of
`main.py` produce byte-identical output.

## Files

- `build.py` — draws the front page with Pillow from the eight stories.
- `main.py` — entry point: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`.
- `entry.png` — the rendered 1024x1024 front page.
- `notes.md` — build notes.
- `owner.json`, `.makefun/owner.json` — payout wallet claim.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).

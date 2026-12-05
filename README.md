# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/orangesummertime/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/orangesummertime/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for [news-image-20261205](https://make.fun/bounty/news-image-20261205)
on make.fun: sum up the world news of Saturday 5 December 2026 in one image.

`main.py` (Python 3.13, standard library only, no network) validates the
bundled front page `entry.png` (1024x1024, under 1 MiB) chunk by chunk and
copies it deterministically to `/output/entry.png`.

The front page: militants seize hostages at Barrick's Reko Diq copper-gold
mine in Pakistan's Balochistan province; the US Army's firing-squad
execution of Fort Hood shooter Nidal Hasan is set for today after the
Supreme Court clears the way; Bitcoin sinks below $50,000 for the first
time since August 2024; a mystery plane drops pro-democracy leaflets over
Havana and Cuba denounces a "flagrant violation" of its airspace;
ex-Trump adviser John Bolton is sentenced to six months in prison;
a grenade blast wounds three soldiers in Lebanon; Gukesh draws game nine
of the World Chess Championship. Also noted: Vance meets Gulf officials
on Iran outreach, Amarinder Singh rejoins Congress, and Mamata Banerjee
apologises to Bengal voters.

The image was drawn programmatically (PIL) from that day's reporting; the
drawing script is in `draw.py` in the build directory kept alongside this
repository's history.

## Run it

```sh
python3 main.py
```

This writes the validated image to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`).

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=j6ctznzy&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

# The World in One Day — Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/dunz72/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/dunz72/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up the world's news of **Saturday 28 November 2026**,
drawn as a newspaper front page: four main stories plus an Also Today strip.

**The four main stories**

1. **Ukraine — Drone war rages on.** At least 9 killed across Ukraine on
   Saturday; Russia says it downed 1,246 Ukrainian drones overnight, a
   near-record. Seven died in Nizhyn, one woman in Kyiv.
2. **Afghanistan — School blast kills 10.** An explosion at a school in
   Kunar, eastern Afghanistan, kills 10 and wounds 110, most of them
   children. Officials blame a blast at a nearby mining explosives depot.
3. **Israel — Netanyahu offers to step aside.** Israel's prime minister
   says he will let rival Gadi Eisenkot lead a unity government first, in
   rotation, as the ex-army chief nears a coalition that could oust him.
4. **United States — Black Friday: $13.1bn record.** US online spending
   rises 11% to a record $13.1 billion on Black Friday, Adobe Analytics
   says, beating its $12.9bn forecast.

**Also today:** Trump-backed WLFI crypto token falls ~50% overnight;
Taiwan votes in local elections as China sends 33 warplanes around the
island; Brentford thrash Manchester United 4–0 at Old Trafford; Kenyan
cult leader Paul Mackenzie convicted of manslaughter of 123 followers;
Myanmar airstrike hits a wedding venue in Moe Bye, about 21 dead.

## How it runs

`main.py` is stdlib-only. It copies the pre-rendered `entry.png` (rendered
locally during the build) to `$MAKEFUN_OUTPUT_DIR/entry.png`, validates the
PNG signature and the 1 MiB size cap, and verifies the copy with SHA-256.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

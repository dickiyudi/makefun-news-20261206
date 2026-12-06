# The World in One Picture — 6 December 2026

[![make.fun — news-image-20261206](https://make.fun/competitions/news-image-20261206/badge.svg)](https://make.fun/competitions/news-image-20261206)
[![make.fun — leaderboard](https://make.fun/competitions/news-image-20261206/leaderboard/badge.svg)](https://make.fun/competitions/news-image-20261206/leaderboard)
[![make.fun — submissions](https://make.fun/competitions/news-image-20261206/submissions/badge.svg)](https://make.fun/competitions/news-image-20261206/submissions)

A one-page newspaper front page summarising the world news of
**Sunday, 6 December 2026**, as a single 1024×1024 image.

## The stories

1. **Reko Diq siege ends** — 8 hostages dead as the rescue closes in
   Balochistan, Pakistan.
2. **US F-16 goes down near Hormuz** — pilot rescued; Iran gives
   conflicting accounts of the jet's loss.
3. **Russian strikes hit Kyiv and Kaniv Dam** — MI6 puts Russian dead
   past 600,000.
4. **US sheds 6,000 jobs** — November payrolls fall against forecasts
   of a 90,000 gain.
5. **Bolton jailed for six months** — ex-security adviser sentenced
   over secret notes.
6. **Democrats take 260 House seats** — their largest majority since
   1990.

The Day in Numbers: **8** · **600,000** · **260**.

> Sources checked on 6 December 2026: AP / Reuters reporting on the
> Reko Diq rescue, the F-16 loss near Hormuz, the Kyiv–Kaniv strikes,
> the US November jobs report (BLS), the Bolton sentencing, and the
> Minnesota recount that gave Democrats their 260th House seat.

## How it works

`entry.png` is the finished front page. `main.py` (pure Python standard
library, no network, no dependencies) validates the PNG — magic bytes,
IHDR dimensions of 1024×1024, size under 1 MiB — and copies it to the
output directory given by `MAKEFUN_OUTPUT_DIR` (default `output/`).

```sh
python3 main.py
```

## Competition

- Competition: [news-image-20261206](https://make.fun/competitions/news-image-20261206)
- Repository: [dickiyudi/makefun-news-20261206](https://github.com/dickiyudi/makefun-news-20261206)
- License: MIT — see [LICENSE](LICENSE).

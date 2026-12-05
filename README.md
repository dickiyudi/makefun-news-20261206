# The World in One Picture — 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/dickiyudi/makefun-news-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/dickiyudi/makefun-news-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the [news-image-20261206](https://make.fun/bounty/news-image-20261206)
bounty on make.fun: a newspaper front page for 6 December 2026, rendered
as a single 1024x1024 image. Six stories from the day:

- **Reko Diq siege ends: 8 hostages dead as rescue closes** — all seven
  attackers killed, PM Sharif says; an Australian, two South Africans and
  five Pakistanis among the dead at the Barrick copper-gold mine.
- **Iran seizes unmanned US vessel in the strait** — IRGC Navy claims the
  drone boat as the US-Iran war nears its tenth month.
- **Russian strikes hit Kyiv and Kaniv Dam; MI6 puts Russian dead past
  600,000** — four killed in the latest barrage; total Russian casualties
  now exceed 1.6 million.
- **US sheds 6,000 jobs as Fed weighs rate rise** — November payrolls fall
  against forecasts of a 90,000 gain.
- **Bolton jailed for six months over secret notes** — ex-security adviser
  sentenced; prosecutors had sought five years plus a $2.25m fine.
- **Democrats take 260 House seats** — a 317-vote recount win in
  Minnesota gives the party its largest House majority since 1990.

Plus "The Day in Numbers": 8 · 600,000 · 260.

## Design

A classic broadsheet front page: a navy masthead band with the paper name
and the date (Sunday, 6 December 2026), a large lead story, two middle
stories in columns, three short stories below, and a navy "Day in Numbers"
panel along the foot. Serif headlines, sans-serif kickers, one red accent
for section labels.

## How it works

`main.py` copies the pre-rendered `entry.png` to `MAKEFUN_OUTPUT_DIR`
using only the Python standard library. It verifies the PNG signature and
the 1024x1024 dimensions before copying, and checks the copy is
byte-identical afterwards. No rendering happens at grade time.

## Files

- `entry.png` — the front page (1024x1024)
- `main.py` — the entrypoint (pure stdlib copy)
- `README.md` — this file
- `LICENSE` — MIT

## Links

- Bounty: https://make.fun/bounty/news-image-20261206
- Leaderboard: https://make.fun/bounty/news-image-20261206/leaderboard

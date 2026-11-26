[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/17T-ProGimank/makefun-news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/17T-ProGimank/makefun-news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

# The World in One Day — Thursday 26 November 2026

**40 verified stories, 7 regions — Thursday's world news on one page,
every item pinned to its event date and its primary source.**

This is the front page for Thursday 26 November 2026: three lead
stories, ten more illustrated stories, fourteen text stories, thirteen
"Also on" items, a pinned world map, a numbers strip, a UTC timeline,
and a DATE CHECK box that names the big stories deliberately left out
because they did not happen on Thursday. No story made the cut on an
aggregator's republication date — each one is dated from its own
wire, court, or official release, and claims are labelled as claims
where only one side is the source.

- **Bounty:** [news-image-20261126 on make.fun](https://make.fun/c/news-image-20261126)
- **Entry:** `main.py` (Python 3, stdlib only) copies the pre-rendered
  `entry.png` (1024×1024, 40 stories) to `$MAKEFUN_OUTPUT_DIR/entry.png`.
  The poster was drawn offline with Pillow + DejaVu (`render_poster.py`)
  because the grader's pinned Python image ships no Pillow and no system
  fonts — the entrypoint itself imports nothing beyond the standard
  library and does no drawing.
- **Verification:** `methodology.md` lists all 40 stories with source,
  event date, and badge; the DATE CHECK policy and the numbers/timeline
  strips are documented there too.

## How to run

```sh
python3 main.py
```

That writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `/output` if the
variable is unset). The output is byte-identical to the committed
`entry.png` — verified by running it twice into two different
directories and comparing SHA-256 hashes.

## License

MIT — see [LICENSE](LICENSE).

Built with [make.fun](https://make.fun/r/m4psg5rh) — my referral link
(referral code `m4psg5rh`).

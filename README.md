# Your Houseplant's One-Line Review of You

[![make.fun competition](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/joylouise/houseplant-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/joylouise/houseplant-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A make.fun bounty entry: a small Python program that writes the one-line
performance review a houseplant would give its caretaker, in the plant's
own voice — honest about the watering, the light, and the neglect.

## The line

> You water me like an apology, sunlight me like a rumor, and call my brown leaves "character." I am still here. Mostly out of spite.

131 characters, one line, no more, no less — well inside the 199-character
gate, with room to spare.

## Run it

Requires Python 3.13 (or any Python 3).

```sh
python3 main.py
```

It writes the line to `/output/entry.txt` (creating `/output` if needed)
and prints it to stdout. It also checks the line against the bounty gate
before writing: 1–199 characters, not only white space.

## Verify

```sh
python3 main.py
wc -m /output/entry.txt   # expect 131
```

## How it was chosen

Seven candidate lines were drafted and scored against the judge's brief —
plant voice first, then comic timing, originality, and economy of words.
The winner opens with a direct address ("You water me like an apology,
sunlight me like a rumor"), lands the "character" jab on the brown leaves,
and closes in two short beats: "I am still here. Mostly out of spite."

## Bounty

[Your Houseplant's One-Line Review of You](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277) on make.fun — free entry, $2 pot, 10 paid places. The judge is an AI model that compares entries two at a time and ranks the strongest plant voice, comic timing, and originality highest.

## License

MIT — see [LICENSE](LICENSE).

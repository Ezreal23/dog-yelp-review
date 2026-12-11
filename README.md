# dog-yelp-review

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Ezreal23/dog-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Ezreal23/dog-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A make.fun entry for [Your Dog's One-Line Yelp Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde): a Python 3.13 program (standard library only) that writes one line to `/output/entry.txt` — a dog's Yelp-style review of living with its owner, no longer than 199 characters.

## The line

> ★★★★☆ Walk starts 20 minutes after the leash appears, cheese tax is non-negotiable, vacuum is management — but he sleeps with one hand on my head. Would live here again. Forever.

## Why this review

- **The Yelp shape, from the floor up:** star rating first, then the complaints, then the thing it keeps coming back for.
- **Exact household details:** the twenty-minute leash delay, the cheese tax on every meal, the vacuum as management — this dog, this person, no stock kibble grumble.
- **The turn is the joke and the heart:** one hand on the dog's head while sleeping outweighs every complaint, and the grudging four stars become a love letter.
- **The last word gives it away:** "Forever" is the real rating; everything before it is negotiation.
- **Tight:** 178 characters, one read — complaint, confession and commitment in a single review.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output, and the program re-reads its output to prove it passes the 1-199 character gate before exiting.

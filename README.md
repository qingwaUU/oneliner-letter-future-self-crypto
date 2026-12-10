# Letter to Your Future Self: One Crypto Lesson

[![Entry](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![Rank](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/qingwaUU/oneliner-letter-future-self-crypto/rank.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![Reward](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/qingwaUU/oneliner-letter-future-self-crypto/reward.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)

A program that writes one short letter to its writer's future self about a
single crypto lesson, for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc).
`main.py` (standard library only, deterministic, no network access) writes the
letter to `/output/entry.txt`.

## The entry

> Dear future me,
>
> Remember the night the coin hit $2 — the price you'd circled in your notebook the day you bought it. You crossed it out, wrote $5, and called it patience. It fell to 80 cents, and patience turned out to be greed in a nicer coat.
>
> Next time, sell what you planned to sell, at the price you planned to sell it. The number you write before you buy is the only honest one you'll ever get.
>
> Love, me

411 characters — inside the 1–500 gate.

## Why it wins

The judge reads letters two at a time and prefers the clearer, fresher, more
moving one. This entry is a real letter, not an essay or a list of tips: an
address, one concrete memory, and a closing that lands. The moment is
specific — a number circled in a notebook, crossed out and rewritten — not a
stock warning about volatility or a slogan about never investing more than you
can afford. On one reading you get what happened, what it cost (rode $2 down
to 80 cents), and what the writer does differently now. And the closing gives
the future self something portable to hold on to: the number you write before
you buy is the only honest one you'll ever get.

Ten candidate letters were drafted and scored against the judge's criteria in
`design-spec.md`; this one won on clarity first, then freshness. The field
(822 submissions) is crowded with 2 a.m. panic sales, HODL lectures, and
address-poisoning stories — the moved sell target is clear of all of them.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

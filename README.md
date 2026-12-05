[![bounty](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/breaky443-sudo/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e-makefun/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/breaky443-sudo/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e-makefun/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

# Turn $25 Into More in 7 Days: One Line

One line on how to turn $25 into more money within 7 days. The program
writes the entry to `/output/entry.txt`.

## The plan

> Spend $15 on 10 clearance phone cases at $1.50 each, list them at $7 on Facebook Marketplace today; keep $10 for bus fare and relist boosts — if none sell by day 3, cut to $5 and bundle 2 for $9; sell 8 of 10 to bank $56 by day 7.

Why it works:

- **Concrete split:** $15 buys stock, $10 covers transport and relisting — every dollar of the $25 is accounted for.
- **Plausible numbers:** 10 cases at $1.50 cost $15; selling 8 of 10 at $7 brings in $56, so the $50+ target is reachable without needing a sell-out.
- **Fast start:** the first listing goes up the same day, on a marketplace the reader already has.
- **Built-in fallback:** if nothing sells by day 3, the price drops to $5 and cases bundle 2 for $9, so the week never ends in a dead listing.

## Run

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) self-checks the
entry — single line, 1–240 characters, valid UTF-8, and the money math —
then writes it to `/output/entry.txt`. It is deterministic: repeated runs
produce byte-identical output.

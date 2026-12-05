#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the one-line money plan to /output/entry.txt.

The plan: flip clearance phone cases. Spend $15 on 10 clearance phone
cases at $1.50 each, list them at $7 on Facebook Marketplace the same day,
keep $10 for bus fare and relist boosts. If nothing sells by day 3, cut the
    "price to $5 and bundle 2 for $9. Target: sell 8 of 10 at $7 to bank"
    " $56 by day 7."

Self-checks (run before writing):
  * the entry is a single line of 1-240 characters (the sealed gate);
  * it is valid UTF-8 and not only whitespace;
  * the money math holds: $15 buys 10 x $1.50, $15 + $10 = $25,
    selling 8 of 10 at $7 already clears the $50 target;
  * the $15 + $10 split is visible in the entry, and the 2-for-$9 bundle
    undercuts two $5 singles.

Standard library only, no network access, fully deterministic.
"""

import hashlib
import os
import sys

ENTRY = (
    "Spend $15 on 10 clearance phone cases at $1.50 each, list them at $7 "
    "on Facebook Marketplace today; keep $10 for bus fare and relist boosts "
    "\u2014 if none sell by day 3, cut to $5 and bundle 2 for $9; "
    "sell 8 of 10 to bank $56 by day 7."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def self_check(entry: str) -> None:
    """Validate the entry against the competition gate and the plan's math."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    chars = len(entry)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    entry.encode("utf-8")  # must be valid UTF-8

    # Money math: $15 buys 10 items at $1.50, $15 + $10 reserve = $25,
    # selling 8 of 10 at $7 = $56, so the $50+ target is reachable.
    buy_cost = 10 * 1.50
    assert buy_cost == 15.00, f"buy cost {buy_cost} != $15"
    assert 15.00 + 10.00 == 25.00, "split must add up to $25"
    assert 8 * 7.00 >= 50.00, "target $50+ must be reachable from 8 sales at $7"

    # The $25 split must be visible in the entry itself: $15 stock + $10
    # reserve, so a reader can check the budget without doing the math.
    assert "$15" in entry and "$10" in entry, "entry must show the $15 + $10 split"
    # Fallback bundle (2 for $9) must genuinely undercut two singles at $5.
    assert 2 * 5.00 > 9.00, "bundle 2 for $9 must beat 2 x $5"


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    digest = hashlib.sha256((ENTRY + "\n").encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

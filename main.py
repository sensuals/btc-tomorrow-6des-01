#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one exact BTC price, one concrete reason.

Call for the Binance BTC/USDT daily close at 00:00 UTC after the
contest deadline (Monday 7 Dec 2026 07:00 WIB, the Sunday close).

Derivation, from the live tape on 5 Dec 2026:
- Flush leg: session high 50,924.32 down to the weekend low 40,832.87,
  a 10,091.45 leg after forced long liquidations.
- First retracement shelf: low + 38.2% of the leg = 44,687.80,
  rounded to 44,688. It sits above the reclaimed daily floor and
  below the session high and the 45.3k supply band.
- Driver: the liquidation wave thinned after exhausting forced
  sellers, the weekend low held on its retest (the 6 Dec low
  printed the same 40,832.87 after the bounce to 45,427.81 was
  rejected), and thin Sunday liquidity pins the close to that
  first shelf instead of chasing the session high.

The program is offline and deterministic: it writes the entry text
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default
/output) and prints it.
"""

import os

ENTRY = (
    "BTC/USD $44,688: forced long liquidations exhausted the flush "
    "and the weekend low held its retest, so thin Sunday liquidity "
    "pins the close to the first retracement shelf below the "
    "session high."
)


def check_gate(text: str) -> None:
    # Contest gate: 1-280 chars, exactly one exact price number.
    assert 1 <= len(text) <= 280, "entry length outside 1-280"
    assert text.count("$") == 1, "entry must carry exactly one price"


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

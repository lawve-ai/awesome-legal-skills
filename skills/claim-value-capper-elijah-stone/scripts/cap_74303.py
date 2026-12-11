#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Compute the Tex. Civ. Prac. & Rem. Code sec. 74.303(a) wrongful-death /
survival cap, indexed under sec. 74.303(b).

The statute names its own index on its face: the consumer price index
"that measures the average changes in prices of goods and services purchased
by urban wage earners and clerical workers' families and single workers
living alone (CPI-W: Seasonally Adjusted U.S. City Average - All Items)."
That is BLS series CWSR0000SA0. CPI-U is the wrong series. The unadjusted
series is the wrong series.

The base is August 1977 (the statute says "August 29, 1977"), and the
measuring date is FINAL JUDGMENT OR SETTLEMENT - not death, not verdict.

Get the current index from BLS series CWSR0000SA0, then:

    python3 cap_74303.py 325.850 --month "July 2026"

Seasonally adjusted values are revised annually. Record the month and value
you used and put them on the face of any proposed judgment.
"""
import argparse

BASE_INDEX = 61.400        # CPI-W SA, August 1977 (1982-84 = 100)
STATUTORY_CAP = 500_000.0  # sec. 74.303(a)


def cap(current_index: float) -> float:
    return STATUTORY_CAP * (current_index / BASE_INDEX)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index", type=float,
                    help="current CPI-W seasonally adjusted index (BLS CWSR0000SA0)")
    ap.add_argument("--month", default="(month not stated)",
                    help='index month, e.g. "July 2026" - recorded in the output')
    a = ap.parse_args()

    if a.index < BASE_INDEX:
        ap.error(f"index {a.index} is below the August 1977 base ({BASE_INDEX}); "
                 "check that you pulled CWSR0000SA0 and not a different series")

    multiplier = a.index / BASE_INDEX
    value = cap(a.index)

    print(f"Tex. Civ. Prac. & Rem. Code sec. 74.303 cap")
    print(f"  CPI-W SA base, August 1977 : {BASE_INDEX:>12,.3f}")
    print(f"  CPI-W SA, {a.month:<17}: {a.index:>12,.3f}")
    print(f"  Multiplier                 : {multiplier:>12,.6f}")
    print(f"  Percentage increase        : {(multiplier - 1) * 100:>11,.2f}%")
    print(f"  CAP                        : ${value:>12,.2f}")
    print()
    print(f"Cite as: $500,000 as adjusted under sec. 74.303(b), "
          f"CPI-W (BLS CWSR0000SA0) {a.month} = {a.index:,.3f}.")
    print("Excludes necessary medical, hospital, and custodial care "
          "(sec. 74.303(c)). One cap per decedent, all claimants and all "
          "defendants combined (sec. 74.001(a)(2)).")


if __name__ == "__main__":
    main()

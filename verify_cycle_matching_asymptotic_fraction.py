#!/usr/bin/env python3
"""Exact arithmetic regression for the matching-atom scarcity bound."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/cycle_matching_asymptotic_fraction.json"


def reachable_count(n: int) -> int:
    if n < 3 or n % 2 != 1:
        raise ValueError("n must be odd and at least 3")
    return 2 ** (n + 1) - n * n - 2


def matching_count(n: int) -> int:
    value = 1
    for k in range(1, 2 * n, 2):
        value *= k
    return value


def main() -> None:
    rows = []
    for n in range(3, 102, 2):
        reachable = reachable_count(n)
        total = matching_count(n)
        fraction = Fraction(reachable, total)
        envelope = Fraction(2 * 4**n, (n + 1) ** n)
        if not fraction < envelope:
            raise AssertionError(f"scarcity envelope failed at n={n}")
        rows.append({
            "n": n,
            "N": 2 * n,
            "reachable": reachable,
            "total": total,
            "fraction_exact": f"{fraction.numerator}/{fraction.denominator}",
            "envelope_exact": f"{envelope.numerator}/{envelope.denominator}",
        })

    n = 21
    n42 = next(row for row in rows if row["n"] == n)
    expected = "12227/38230526115708421584375"
    if n42["fraction_exact"] != expected:
        raise AssertionError((n42["fraction_exact"], expected))
    data = {
        "schema": "eui-cycle-matching-asymptotic-fraction-v1",
        "status": "exact_integer_fraction_and_envelope_verified",
        "theorem": "f_n < 2*(4/(n+1))^n for odd n>=3",
        "checked_odd_n": [row["n"] for row in rows],
        "n42": n42,
        "rows": rows,
        "scope": (
            "matching-only individually reachable signed atoms; no statement about "
            "the full continuous cycle-exponential convex hull or operational channel distance"
        ),
    }
    OUTPUT.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": data["status"], "n42": n42, "checked": len(rows)}, indent=2))


if __name__ == "__main__":
    main()

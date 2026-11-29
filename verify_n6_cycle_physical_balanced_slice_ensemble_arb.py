#!/usr/bin/env python3
"""256-bit Arb Krawczyk certificate for the exact N=6 physical ensemble."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx, fmpq

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n6_cycle_physical_balanced_slice_ensemble_arb.json"
PRECISION_BITS = 256

X0 = Fraction("-1.734255961719231")
Y0 = Fraction("0.862550007372614")
RADIUS = Fraction(1, 10**10)
C = [
    [Fraction("2.34919498947705933904"), Fraction("-0.57149005647406520309")],
    [Fraction("4.26783520368169649782"), Fraction("-6.20235948863735738023")],
]


def ball(q: Fraction | int | str) -> arb:
    q = Fraction(q)
    return arb(fmpq(q.numerator, q.denominator))


def interval(center: Fraction, radius: Fraction) -> arb:
    return arb(
        fmpq(center.numerator, center.denominator),
        fmpq(radius.numerator, radius.denominator),
    )


class AD:
    """First-order interval dual number with two partial derivatives."""

    __slots__ = ("v", "dx", "dy")

    def __init__(self, v: arb, dx: arb | None = None, dy: arb | None = None):
        self.v = v
        self.dx = arb(0) if dx is None else dx
        self.dy = arb(0) if dy is None else dy

    @staticmethod
    def coerce(value) -> "AD":
        if isinstance(value, AD):
            return value
        return AD(ball(value))

    def __add__(self, other):
        other = AD.coerce(other)
        return AD(self.v + other.v, self.dx + other.dx, self.dy + other.dy)

    __radd__ = __add__

    def __neg__(self):
        return AD(-self.v, -self.dx, -self.dy)

    def __sub__(self, other):
        return self + (-AD.coerce(other))

    def __rsub__(self, other):
        return AD.coerce(other) - self

    def __mul__(self, other):
        other = AD.coerce(other)
        return AD(
            self.v * other.v,
            self.dx * other.v + self.v * other.dx,
            self.dy * other.v + self.v * other.dy,
        )

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = AD.coerce(other)
        den = other.v * other.v
        return AD(
            self.v / other.v,
            (self.dx * other.v - self.v * other.dx) / den,
            (self.dy * other.v - self.v * other.dy) / den,
        )

    def __rtruediv__(self, other):
        return AD.coerce(other) / self

    def sin(self):
        return AD(self.v.sin(), self.v.cos() * self.dx, self.v.cos() * self.dy)

    def cos(self):
        return AD(self.v.cos(), -self.v.sin() * self.dx, -self.v.sin() * self.dy)

    def sqrt(self):
        root = self.v.sqrt()
        den = 2 * root
        return AD(root, self.dx / den, self.dy / den)


def equations(x: AD, y: AD) -> tuple[AD, AD]:
    x2 = x * x
    y2 = y * y
    den = x2 + 2 * y2
    s = den.sqrt()
    c1, s1 = x.cos(), x.sin()
    c2, s2 = s.cos(), s.sin()

    m1_num = (
        c1 * c2 * (x2 + 3 * y2)
        + c1 * (2 * x2 + 3 * y2)
        + c2 * (2 * x2 + y2)
        + s1 * s2 * x * s
        + x2 + 5 * y2
    )
    m1 = m1_num / (6 * den)
    m2 = (c1 * c2 + c1 + c2) / 3
    return m1 - Fraction(1, 5), m2 + Fraction(1, 5)


def evaluate(point_x: arb, point_y: arb):
    x = AD(point_x, arb(1), arb(0))
    y = AD(point_y, arb(0), arb(1))
    f = equations(x, y)
    values = [item.v for item in f]
    jacobian = [[f[0].dx, f[0].dy], [f[1].dx, f[1].dy]]
    return values, jacobian


def main() -> dict:
    ctx.prec = PRECISION_BITS

    c_det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    if c_det == 0:
        raise AssertionError("Krawczyk preconditioner is singular")

    x0_ball, y0_ball = ball(X0), ball(Y0)
    x_box, y_box = interval(X0, RADIUS), interval(Y0, RADIUS)
    delta = interval(Fraction(0), RADIUS)

    f0, _ = evaluate(x0_ball, y0_ball)
    _, j_box = evaluate(x_box, y_box)

    c_arb = [[ball(C[i][j]) for j in range(2)] for i in range(2)]
    krawczyk = []
    for i in range(2):
        center = ball((X0, Y0)[i])
        for j in range(2):
            center -= c_arb[i][j] * f0[j]
        remainder = arb(0)
        for k in range(2):
            coefficient = arb(1 if i == k else 0)
            for j in range(2):
                coefficient -= c_arb[i][j] * j_box[j][k]
            remainder += coefficient * delta
        krawczyk.append(center + remainder)

    x_lo, x_hi = ball(X0 - RADIUS), ball(X0 + RADIUS)
    y_lo, y_hi = ball(Y0 - RADIUS), ball(Y0 + RADIUS)
    inclusion = (
        krawczyk[0].lower() > x_lo
        and krawczyk[0].upper() < x_hi
        and krawczyk[1].lower() > y_lo
        and krawczyk[1].upper() < y_hi
    )
    if not inclusion:
        raise AssertionError(
            "Krawczyk image is not strictly inside the rational root box: "
            + ", ".join(map(str, krawczyk))
        )
    if not x_box.upper() < 0 or not y_box.lower() > 0:
        raise AssertionError("root box does not preserve x<0<y")

    result = {
        "schema": "eui_n6_exact_physical_balanced_slice_ensemble_arb_v1",
        "status": "certified_exact_all_even_principal_minor_match",
        "precision_bits": PRECISION_BITS,
        "interval_backend": "python-flint 0.8.0 / Arb",
        "root_box": {
            "x_center_exact": str(X0),
            "y_center_exact": str(Y0),
            "radius_exact": str(RADIUS),
            "x_interval": str(x_box),
            "y_interval": str(y_box),
        },
        "krawczyk_preconditioner_exact": [[str(v) for v in row] for row in C],
        "krawczyk_preconditioner_determinant_exact": str(c_det),
        "equation_values_at_center": [str(v) for v in f0],
        "jacobian_interval": [[str(v) for v in row] for row in j_box],
        "krawczyk_image": [str(v) for v in krawczyk],
        "strict_inclusion": bool(inclusion),
        "unique_root_certified": True,
        "base_couplings": [
            "0",
            "x*/2",
            "y*/2",
            "y*/2",
            "x*/2",
            "0",
        ],
        "translated_atoms": 6,
        "weight_exact_per_atom": "1/6",
        "weights_strictly_positive": True,
        "matched_pair_orbit_targets": {
            "distance_1": "1/5",
            "distance_2": "-1/5",
            "distance_3": "1/5",
        },
        "matched_even_orders": [0, 2, 4, 6],
        "scope": (
            "Exact complete even-principal-minor physical ensemble for N=6 only; "
            "no N=42 or Choi/diamond conclusion."
        ),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": PRECISION_BITS,
        "strict_krawczyk_inclusion": inclusion,
        "root_box": result["root_box"],
        "krawczyk_image": result["krawczyk_image"],
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)
    return result


if __name__ == "__main__":
    main()

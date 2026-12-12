"""Rank certificates for low-degree relations along individual three-body orbits.

The finite field and the Taylor coefficients come from b_orbit_jets. Note 35
gives the hand joins for modular reduction, the angular momentum rank bound
and the implication for invariant sets. A deficient modular rank alone has
no physical interpretation. The draw routine uses floats to choose exact
fraction inputs. All computations on those inputs here are exact.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from itertools import combinations, combinations_with_replacement
from math import comb
from multiprocessing import Pool

from any_start_map import draw
from b_orbit_jets import DATA, _jets, prime_and_roots


@dataclass(frozen=True)
class _Blocks:
    """Unsigned base-256 blocks for truncated polynomials over a prime field."""

    p: int
    size: int
    width: int

    def pack(self, series):
        return int.from_bytes(b"".join(n.to_bytes(self.width, "little") for n in series), "little")

    def reduce(self, value, size):
        """Reduce a vector of nonnegative lane values modulo p."""
        data = value.to_bytes(size * self.width, "little")
        return self.pack(
            int.from_bytes(data[i : i + self.width], "little") % self.p
            for i in range(0, len(data), self.width)
        )

    def monomials(self, series, degree):
        """Multiply coefficient vectors by integer convolution and truncate."""
        variables = [self.pack(v) for v in series]
        mask = (1 << (8 * self.width * self.size)) - 1
        yield 1
        partial = {(): 1}
        for power in range(1, degree + 1):
            next_partial = {}
            for key in combinations_with_replacement(range(len(series)), power):
                product = partial[key[:-1]] * variables[key[-1]]
                value = self.reduce(product & mask, self.size)
                if power < degree:
                    next_partial[key] = value
                yield value
            partial = next_partial

    def rank(self, columns):
        """Eliminate Taylor coefficients from low order upwards."""
        shift = 8 * self.width
        low = (1 << shift) - 1
        basis = [0] * self.size
        rank = 0
        for column in columns:
            for i, pivot in enumerate(basis):
                entry = (column & low) % self.p
                if not pivot and entry:
                    # Reduce before scaling so the normalized digits still fit.
                    length = self.size - i
                    normalized = self.reduce(column, length) * pow(entry, -1, self.p)
                    basis[i] = self.reduce(normalized, length)
                    rank += 1
                    break
                if entry:
                    column += (self.p - entry) * pivot
                column >>= shift
            if rank == self.size:
                break
        return rank


def jet_rank(series, degree, prime):
    """Rank of all monomials through degree in a list of scalar Taylor series."""
    size = len(series[0])
    if not size or any(len(v) != size for v in series):
        raise ValueError("coefficient vectors must have one common positive length")
    if any(not 0 <= n < prime for v in series for n in v):
        raise ValueError("coefficients must be reduced modulo the prime")
    # A convolution or elimination adds at most size products of reduced
    # digits to a reduced digit. No carry can reach the next coefficient.
    width = ((prime + size * prime**2).bit_length() + 7) // 8
    blocks = _Blocks(prime, size, width)
    return blocks.rank(blocks.monomials(series, degree))


@dataclass(frozen=True)
class Certificate:
    """All ranks refer to the original Cartesian relative positions and velocities."""

    number: int
    dimension: int
    degree: int
    prime: int
    order: int
    rank: int
    expected: int


def nonzero_spin(rows):
    """Test M times the centre angular momentum, avoiding centre division."""
    for a, b in combinations(range(len(rows[0][1])), 2):
        moment = sum(
            m * n * ((x[a] - y[a]) * (v[b] - w[b]) - (x[b] - y[b]) * (v[a] - w[a]))
            for (m, x, v), (n, y, w) in combinations(rows, 2)
        )
        if moment:
            return True
    return False


def angular_bound(dimension, degree):
    """Count monomials avoiding disjoint leading terms of the spin equations."""
    count = 4 * dimension
    spin = dimension * (dimension - 1) // 2
    return sum(
        (-1) ** k * comb(spin, k) * comb(count + degree - 2 * k, degree - 2 * k)
        for k in range(min(spin, degree // 2) + 1)
    )


def certify(number):
    """Require the rank predicted by angular momentum on one named start."""
    rows = draw("litmas", number)
    dimension = len(rows[0][1])
    if dimension not in (2, 3):
        raise ValueError("expected a planar or spatial start")
    if not nonzero_spin(rows):
        raise ValueError("the fixed-spin argument requires nonzero angular momentum")
    degree = 6 if dimension == 2 else 4
    expected = angular_bound(dimension, degree)
    order = expected + 2
    prime, roots = prime_and_roots(rows, minimum=order + 2)
    series = _jets(rows, prime, roots, order)
    rank = jet_rank(series, degree, prime)
    result = Certificate(number, dimension, degree, prime, order, rank, expected)
    if rank != expected:
        raise ArithmeticError(f"inconclusive rank check: {result}")
    return result


def main():
    """Recompute the certificates for all rows of the original Leaf B sample."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    with DATA.open(newline="") as source:
        numbers = [int(row["number"]) for row in csv.DictReader(source)]
    if len(numbers) != 195 or len(set(numbers)) != len(numbers):
        raise ValueError("expected the 195 distinct starts of the original sample")
    with Pool(args.jobs) as pool:
        checked = pool.map(certify, numbers, chunksize=1)
    for d in (2, 3):
        cases = [row for row in checked if row.dimension == d]
        print(f"{d}D: {len(cases)} starts, degree {cases[0].degree}, rank {cases[0].rank}")
    print("primes:", min(row.prime for row in checked), "to", max(row.prime for row in checked))


if __name__ == "__main__":
    main()

"""Arithmetic for the proposed limit. No physical event is inferred from these tests."""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_escape_law as law  # noqa: E402


def test_scalar_checks():
    subprocess.run(
        [str(Path(sys.executable).parent / "chemlean"), "b_escape_law.chem.py"],
        cwd=HERE,
        check=True,
    )


def test_minimum_convolution_and_partition():
    values = [law.survival(n) for n in range(50)]
    assert values[:5] == [1, F(1, 2), F(3, 8), F(5, 16), F(35, 128)]
    escaped = 0
    for n, value in enumerate(values):
        assert sum(values[j] * values[n - j] for j in range(n + 1)) == 1
        assert (n + 1) * value**2 <= 1
        if n:
            escaped += law.first_escape(n)
        assert escaped + value == 1
    assert law.survival(10000) < F(1, 100)


def test_distinct_fraction_counts():
    q = 60
    fractions = {F(i, d) for d in range(1, q + 1) for i in range(1, 20 * d)}
    intervals = [(F(1, 3), F(3, 2)), (F(5), F(8)), (F(10), F(18))]
    count = sum(any(lo <= x < hi for lo, hi in intervals) for x in fractions)
    share = sum(hi - lo for lo, hi in intervals) / 20
    bound = law.sampling_error(20, len(intervals), q)
    assert abs(F(count, len(fractions)) - share) <= bound < 1
    assert law.sampling_error(F(1, 16), 100, 10**9) < F(1, 1000)


def test_input_checks():
    with pytest.raises(ValueError):
        law.first_escape(0)
    with pytest.raises(ValueError):
        law.survival(True)
    with pytest.raises(ValueError, match="nonempty"):
        law.sampling_error(F(1, 10), 1, 2)
    with pytest.raises(TypeError):
        law.sampling_error(0.25, 2, 4000)


def test_cutoff_covers_later_dyadic_blocks():
    width, tolerance = F(1, 100), F(1, 1000)
    cutoff = law.sampling_cutoff(width, 10, tolerance)
    assert cutoff & (cutoff - 1) == 0
    for power in range(10):
        q = cutoff << power
        for limit in (q, q + 1, 2 * q - 1):
            assert law.sampling_error(width, 10, limit) < tolerance
    with pytest.raises(ValueError):
        law.sampling_cutoff(1, 2, 0)

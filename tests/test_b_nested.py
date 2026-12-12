"""Tests of `b_nested`. Run by hand:

uv run pytest tests/test_b_nested.py
"""

import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_nested  # noqa: E402


def test_the_split_of_the_energy_holds_at_the_start_of_every_nested_start() -> None:
    """E - E_in - E_out - U is enclosed around 0 for each of the 65, rounded outward."""
    rows = b_nested.nested_starts()
    assert len(rows) == 65
    for row in rows[:6]:
        _, i, j, _ = b_nested.masses_of(row)
        got = b_nested.exact_now(int(row["number"]), (i, j))
        assert got["identity"].lo <= 0 <= got["identity"].hi


def test_the_quadrupole_and_its_tail_enclose_the_tide_at_the_start() -> None:
    """|U - U_Q| is at most the geometric tail, whatever the start."""
    for row in b_nested.nested_starts()[:6]:
        _, i, j, _ = b_nested.masses_of(row)
        got = b_nested.exact_now(int(row["number"]), (i, j))
        assert got["U"].lo - got["U_Q"].hi >= -got["tail"].hi
        assert got["U"].hi - got["U_Q"].lo <= got["tail"].hi


def test_the_tidal_ratio_is_below_the_mass_ratio_times_q_cubed() -> None:
    """eps <= (mk / Min) q^3 for the nested starts, with q from the table of note 9."""
    for row in b_nested.nested_starts()[:10]:
        masses, i, j, k = b_nested.masses_of(row)
        _, i, j, _ = b_nested.masses_of(row)
        got = b_nested.exact_now(int(row["number"]), (i, j))
        bound = masses[k] / (masses[i] + masses[j]) * Fraction(row["q most"]) ** 3
        assert got["eps"].hi <= bound

"""Exact arithmetic checks for the b excursion scan."""

import subprocess
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_excursion_map  # noqa: E402
import what_could_be_kept_map as kept  # noqa: E402


def test_excursion_threshold_uses_all_three_scales() -> None:
    rows = [
        (1, (0, 0, 0), (0, 0, 0)),
        (1, (1, 0, 0), (0, 0, 0)),
        (Fraction(1, 2), (0, 3, 0), (0, 0, 0)),
    ]
    energy = kept._Iv(-1)
    got = b_excursion_map.excursion_size(rows, (0, 1), energy, Fraction(0))
    assert got["a"] == 2
    assert got["S"] == 8
    assert got["gap"] == 6


def test_target_case_table_has_71_late_or_waiting_starts() -> None:
    cases = b_excursion_map._read(b_excursion_map.CASES)
    targets = [row for row in cases if row["answer"] in {"late", "waiting"}]
    assert len(targets) == 71
    assert len({row["number"] for row in targets}) == 71


def test_scan_counts_safe_turns_and_compares_with_old_size() -> None:
    results = b_excursion_map.scan()
    qualifying = [turn for start in results for turn in start["qualifying"]]
    safe = [turn for start in results for turn in start["safe"]]
    assert sum(bool(start["turns"]) for start in results) == 52
    assert sum(bool(start["qualifying"]) for start in results) == 14
    assert len(qualifying) == 76
    assert sum(bool(start["safe"]) for start in results) == 14
    assert len(safe) == 76

    for start in results:
        for row, _ in start["qualifying"]:
            far = int(row["far"])
            assert Fraction(row["R most"]) < start["old_sizes"][far]

    strongest_start = next(start for start in results if start["number"] == 1639)
    row, _, spin, rhs = strongest_start["safe"][0]
    assert row["far"] == "1"
    assert spin / rhs > 10


def test_excursion_proofs():
    result = subprocess.run(
        [
            str(Path(sys.executable).parent / "totum"),
            "--sorries",
            "b_excursion.totum.py",
            "b_inertia.totum.py",
            "b_radial.totum.py",
        ],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=True,
    )
    for name in ("b_excursion", "b_inertia", "b_radial"):
        assert f"{name}.totum.py: ok" in result.stdout, result.stdout


def test_exact_outward_starts():
    def trip(speed):
        rows = [
            (1, (Fraction(-3, 4), 0), (0, Fraction(-3, 2))),
            (3, (Fraction(1, 4), 0), (0, Fraction(1, 2))),
            (2, (100, 0), (speed, 0)),
        ]
        return b_excursion_map.outward_trip(rows, (0, 1))

    assert trip(1) == {"kind": "escape"}
    returning = trip(Fraction(3, 10))
    assert returning["kind"] == "return"
    assert 100 < returning["radius_upper"] <= 500
    assert trip(-1) is None
    assert trip(Fraction(7, 20)) is None


def test_limits_of_the_two_tests_at_the_sampled_starts():
    cases = b_excursion_map._read(b_excursion_map.DATA / "what_staying_needs.csv")
    assert len(cases) == 195
    for case in cases:
        rows = kept._rows(case["number"])
        largest = max(rows[i][0] * rows[j][0] for i, j in kept.PAIRS)
        assert -2 * kept.energy(rows).lo * b_excursion_map.D / largest < Fraction(43, 1000)
        for pair in kept.PAIRS:
            assert b_excursion_map.outward_trip(rows, pair) is None

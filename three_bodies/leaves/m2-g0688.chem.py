"""Leaf B, micro-obligation g0688, consumer H61-01.

Child H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6
(note 185 section 1).

Exact hypotheses:
    p > 0, Iinf > 0, I = Iinf + p^2 * t, I > 0, E = -1 / (2 * Iinf^2).

Exact conclusion:
    (-1 / (2 * I^2) - E) / p^2 = t * (I + Iinf) / (2 * I^2 * Iinf^2).

Single step: I^2 - Iinf^2 = (I - Iinf)(I + Iinf) = p^2 * t * (I + Iinf); divide by
2 * I^2 * Iinf^2 * p^2.

Joins made by reading, which no program here checks:

- None. Every step below is the exact rational identity named in the single step, proved
  for arbitrary real symbols by chemlean's own `show`. No source is used as a step of
  proof, no float appears, and no case is dropped: `p`, `Iinf`, `t`, `I` and `E` are
  unknowns with no value chosen for them, so the claim holds for every case satisfying the
  hypotheses.
- Division by `p^2` needs `p != 0`, division by `I^2 * Iinf^2` needs `I != 0` and
  `Iinf != 0`; these are the given inequalities `p > 0`, `I > 0`, `Iinf > 0`, and are used
  as such, not assumed silently.

Sources: note 185 section 2, as quoted in `three_bodies/leaves/m1-extract-h61.md` (read;
it states these exact hypotheses and conclusion). No outside source. Nothing rests on a
source.
"""

from chemlean import *

# One unknown for each symbol of the obligation. No bound is attached here: the exact
# antecedents are placed in `given` inside the theorem, one for one.
p, base, t, action, energy = (unknown(n) for n in ("p", "Iinf", "t", "I", "E"))


@theorem
def the_factorisation_of_the_action_squares():
    """I^2 - Iinf^2 = (I - Iinf) * (I + Iinf), for arbitrary reals I and Iinf."""
    Icap, J = unknown("I"), unknown("Iinf")
    return show(Icap**2 - J**2 == (Icap - J) * (Icap + J))


@theorem
def the_action_increment_is_p_squared_times_t():
    """From I = Iinf + p^2 * t, the increment is I - Iinf = p^2 * t."""
    Icap, J, P, T = unknown("I"), unknown("Iinf"), unknown("p"), unknown("t")
    with given(Icap == J + P**2 * T):
        return show(Icap - J == P**2 * T)


@theorem
def the_square_difference_is_p_squared_t_times_the_sum():
    """From I = Iinf + p^2 * t, I^2 - Iinf^2 = p^2 * t * (I + Iinf)."""
    Icap, J, P, T = unknown("I"), unknown("Iinf"), unknown("p"), unknown("t")
    with given(Icap == J + P**2 * T):
        return show(Icap**2 - J**2 == P**2 * T * (Icap + J))


@theorem
def the_centred_coordinate_is_an_exact_energy_difference():
    """With the exact antecedents p > 0, Iinf > 0, I = Iinf + p^2 * t, I > 0,
    E = -1/(2 * Iinf^2):

        (-1/(2 * I^2) - E) / p^2 = t * (I + Iinf) / (2 * I^2 * Iinf^2).
    """
    # Two `given` contexts are entered left to right: `base > 0` is in force when the
    # second context's argument `-1 / (2 * base**2)` is evaluated.
    with (
        given(p > 0, base > 0),
        given(
            action == base + p**2 * t,
            action > 0,
            energy == -1 / (2 * base**2),
        ),
    ):
        factorisation = show(action**2 - base**2 == (action - base) * (action + base))
        increment = show(action - base == p**2 * t)
        difference = show(action**2 - base**2 == p**2 * t * (action + base))
        cleared = show(
            (-1 / (2 * action**2) - energy) / p**2
            == t * (action + base) / (2 * action**2 * base**2)
        )
        return factorisation and increment and difference and cleared


@theorem
def the_conclusion_follows_by_the_named_single_step():
    """The same identity, reached explicitly by clearing the positive denominator
    2 * I^2 * Iinf^2 * p^2 and using I^2 - Iinf^2 = p^2 * t * (I + Iinf)."""
    with (
        given(p > 0, base > 0),
        given(
            action == base + p**2 * t,
            action > 0,
            energy == -1 / (2 * base**2),
        ),
    ):
        squares = show(action**2 - base**2 == p**2 * t * (action + base))
        cleared = show(
            (action**2 - base**2) / (2 * action**2 * base**2 * p**2)
            == t * (action + base) / (2 * action**2 * base**2)
        )
        same = show(
            (-1 / (2 * action**2) - energy) / p**2
            == (action**2 - base**2) / (2 * action**2 * base**2 * p**2)
        )
        return squares and cleared and same


# Prints:
#
#     exact check on rational samples: ok
#
@main
def print_the_exact_check():
    # An exact rational instance, not a proof: p = 2, Iinf = 3, t = 5, so I = 3 + 4*5 = 23,
    # E = -1/18.  The identity is checked with chemlean's exact fractions.
    P, J, T = exact(2), exact(3), exact(5)
    Icap = J + P**2 * T
    E = -1 / (2 * J**2)
    left = (-1 / (2 * Icap**2) - E) / P**2
    right = T * (Icap + J) / (2 * Icap**2 * J**2)
    print("exact check on rational samples:", "ok" if left == right else "FAILED")

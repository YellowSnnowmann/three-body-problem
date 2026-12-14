"""Micro-obligation g1859 for a7-section-propagation (see m2-g1859.md), ledger row A7E-01.

The exact obligation is the pure set-and-logic instantiation of a7's Theorem 1:

    Sigma a set; I: Sigma -> R^k; Omega a subset of Sigma;
    Omega* = { c in R^k : for all y in Sigma, I(y) = c implies y in Omega };
    Phi(x0) in Sigma; I(Phi(x0)) = I(x0); I(x0) in Omega*   ==>   Phi(x0) in Omega.

Single step: instantiate the universal in Omega* at y = Phi(x0) and c = I(x0); the guard
I(Phi(x0)) = I(x0) then satisfies the instance's antecedent.

Omega is a subset of the state set Sigma, not of R^k: the conclusion "Phi(x0) in Omega"
puts a state point in Omega, and the consumer a7 says in section 1 "Omega is a subset of the
section Sigma". The task's "Omega a subset of R^k" is read this way; nothing is weakened.

WHAT THIS PROGRAM CHECKS
------------------------
chemlean speaks only of polynomial comparisons between real unknowns; it has no set-builder
and no quantifier (docs/specs/language.md). So the file checks the two expressible pieces of
the step, with no `sorry` and no hand join by the program:

  (1) The propositional core, over every truth assignment. Let e name the guard
      "I(Phi(x0)) = I(x0)" and o name the conclusion "Phi(x0) in Omega". The instance of the
      universal at y = Phi(x0), c = I(x0) is the implication e -> o. Given that instance and
      the guard e, o follows: modus ponens on all four rows of (e, o). A load-bearing check
      shows neither the instance alone nor the guard alone gives o, so o is not among the
      givens.

  (2) Concrete finite models in which Omega* is expanded by the program. The models use a
      NON-injective integral I(y) = y^2, so several states share one integral value. In the
      positive model every preimage of I(x0) lies in Omega, the guard holds, and the
      conclusion holds. In the negative control Omega keeps only one preimage, so the
      membership I(x0) in Omega* is false: the universal over all of Sigma is load-bearing.

The general universal "for all y in Sigma" is read from the definition of Omega*, exactly as
m2-g2844 reads the definitions of union and intersection. That definitional reading is named
in the .md and in the returned evidence; no node is closed and no strict closure is declared.
No float, no cited source, no A06/A15, no wave composition.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# (1) The propositional core of the instantiation at Phi(x0).
# ---------------------------------------------------------------------------------------------


def implies(a, b):
    """`a` implies `b`, as a truth value."""
    return (not a) or b


ROWS = ((False, False), (False, True), (True, False), (True, True))
"""All four assignments of the two propositions e and o."""


@theorem
def g1859_the_truth_table_has_all_four_cases():
    """The table holds every case of two propositions: four distinct boolean pairs.

    Two propositions have 2 * 2 = 4 assignments, and ROWS lists four distinct pairs each drawn
    from (True, False). No truth assignment is left out and no row is dropped.
    """
    every_pair_is_boolean = all(e in (True, False) and o in (True, False) for e, o in ROWS)
    all_four_present = set(ROWS) == {(True, True), (True, False), (False, True), (False, False)}
    return len(ROWS) == 4 and len(set(ROWS)) == 4 and every_pair_is_boolean and all_four_present


@theorem
def g1859_the_guard_and_the_instance_give_the_membership():
    """For every truth assignment (e, o): (e -> o) and e imply o.

    Here e names "I(Phi(x0)) = I(x0)" and o names "Phi(x0) in Omega". The premise e -> o is
    the universal in Omega*, instantiated at y = Phi(x0) and c = I(x0); the guard e is the
    antecedent I(Phi(x0)) = I(x0). This is the whole propositional content of the single step,
    checked on each of the four rows.
    """
    return all(implies(implies(e, o) and e, o) for e, o in ROWS)


@theorem
def g1859_the_guard_is_load_bearing():
    """Neither premise alone gives the conclusion on every row, so o is not hidden in a given.

    Control 1: the instance e -> o alone does not give o (row e = False, o = False).
    Control 2: the guard e alone does not give o (row e = True, o = False).
    With both premises together every row gives o (the theorem above). No control assumes o.
    """
    instance_alone_fails = not all(implies(implies(e, o), o) for e, o in ROWS)
    guard_alone_fails = not all(implies(e, o) for e, o in ROWS)
    return instance_alone_fails and guard_alone_fails


# ---------------------------------------------------------------------------------------------
# (2) Finite models where Omega* is expanded by the program, with a non-injective integral.
# ---------------------------------------------------------------------------------------------

# State space R (k = 1). Integral I(y) = y^2, which is NOT injective: y = 2 and y = -2 both
# have I = 4. Sigma = {-2, -1, 1, 2}. Start x0 = 2, first section point Phi(x0) = 2, so the
# guard I(Phi(x0)) = I(x0) = 4 holds.
SIGMA = (exact("-2"), exact("-1"), exact("1"), exact("2"))
X0 = exact("2")
PHI_X0 = exact("2")


def I_square(y):
    """The integral of the model: I(y) = y^2, from Sigma to R (k = 1)."""
    return y * y


def omega_star(sigma, omega, c):
    """{ c : for all y in sigma, I(y) = c implies y in omega }, expanded over the finite set.

    This is the definition of Omega* from the obligation, evaluated by the program: the
    universal over the finite sigma becomes a finite conjunction of implications.
    """
    return all((I_square(y) != c) or (y in omega) for y in sigma)


# Positive model: Omega is every state whose integral is 4, namely {2, -2}.
OMEGA_ALL_PREIMAGES = (exact("-2"), exact("2"))


@theorem
def g1859_non_injective_model_satisfies_every_hypothesis_and_the_conclusion():
    """Phi(x0) in Sigma; I(Phi(x0)) = I(x0); I(x0) in Omega*; and Phi(x0) in Omega.

    Sigma = {-2, -1, 1, 2}, I(y) = y^2, x0 = Phi(x0) = 2. Omega = {-2, 2}, both preimages of
    I = 4. The program expands Omega* at c = I(x0) = 4 over the finite Sigma: -1 and 1 have
    integral 1 != 4, and both 2 and -2 have integral 4 and lie in Omega. So 4 is in Omega*.
    The conclusion 2 in Omega holds. The model is non-degenerate: I is not injective.
    """
    return (
        PHI_X0 in SIGMA
        and I_square(PHI_X0) == I_square(X0)
        and omega_star(SIGMA, OMEGA_ALL_PREIMAGES, I_square(X0))
        and PHI_X0 in OMEGA_ALL_PREIMAGES
        and I_square(exact("-2")) == I_square(exact("2"))
    )


@theorem
def g1859_the_expanded_universal_contains_the_instance_at_phi():
    """The expanded universal at c = I(x0) entails its instance at y = Phi(x0).

    Over the finite Sigma the program computes both sides: the universal conjunction at
    c = 4, and the single instance "I(Phi(x0)) = 4 implies Phi(x0) in Omega". Both hold, the
    guard I(Phi(x0)) = 4 holds, and the membership follows. This is universal instantiation
    on the explicit finite set, checked rather than trusted by hand.
    """
    c = I_square(X0)
    universal = omega_star(SIGMA, OMEGA_ALL_PREIMAGES, c)
    guard = I_square(PHI_X0) == c
    instance = implies(guard, PHI_X0 in OMEGA_ALL_PREIMAGES)
    return universal and guard and instance and (PHI_X0 in OMEGA_ALL_PREIMAGES)


# Negative control: Omega keeps only the preimage 2 and drops -2, which shares the integral 4.
OMEGA_ONE_PREIMAGE = (exact("2"),)


@theorem
def g1859_dropping_a_preimage_breaks_the_membership_in_omega_star():
    """The universal over all of Sigma is load-bearing.

    With Omega = {2}, the state -2 still has I(-2) = 4 = I(x0) but is not in Omega, so
    c = I(x0) = 4 is NOT in Omega*. Thus the hypothesis "I(x0) in Omega*" fails the moment one
    preimage of I(x0) is left out of Omega. The guard alone cannot supply the conclusion:
    the whole content of Omega* is the universal over every state in Sigma.
    """
    return (
        not omega_star(SIGMA, OMEGA_ONE_PREIMAGE, I_square(X0))
        and exact("-2") not in OMEGA_ONE_PREIMAGE
        and I_square(exact("-2")) == I_square(X0)
    )

from chemlean import *

# Lemma a6-parametric-family-qe: exact check of one worked toy family.
#
# JOINS BY READING (no program checks them):
#   J1. The Tarski-Seidenberg theorem is the sorry `tarski_seidenberg`. It is
#       a textbook theorem (Tarski 1951; Collins 1975; Bochnak-Coste-Roy
#       ch. 2 and 5). NOT read; nothing rests on them beyond the statement.
#   J2. That the toy family below stands for "one common margin eps > 0 and
#       a radius rho" is read, not checked. It is a toy, not the M1 family.
#   J3. The sufficiency witness c = min(x2, x1, 1) is proved by hand in
#       a6-parametric-family-qe.md section 5. The grid below is evidence.
# Toy: Omega = { (x1, x2) : exists c > 0 with c*c <= x1 and c <= x2 }.
# Quantifier-free form (by hand): x1 > 0 and x2 > 0.


def witness(x1, x2):
    """A rational c with c > 0, c*c <= x1, c <= x2, if x1 > 0 and x2 > 0."""
    return min(x2, x1, exact("1"))


def phi(x1, x2, c):
    return c > 0 and c * c <= x1 and c <= x2


def psi(x1, x2):
    return x1 > 0 and x2 > 0


grid = [exact(s) for s in ["-2", "-1/3", "0", "1/7", "1/2", "1", "3", "10"]]


@theorem
def witness_works_on_grid():
    """Evidence only: wherever psi holds, the rational witness satisfies phi."""
    for a in grid:
        for b in grid:
            if psi(a, b) and not phi(a, b, witness(a, b)):
                return False
    return True


@theorem
def no_witness_when_psi_fails_on_grid():
    """Evidence only: where psi fails, no c in a fine rational scan satisfies phi."""
    scan = [exact(str(k)) / 20 for k in range(1, 101)]
    for a in grid:
        for b in grid:
            if not psi(a, b):
                for c in scan:
                    if phi(a, b, c):
                        return False
    return True


@theorem
def sign_decision_with_sqrt_point():
    """x = (2, sqrt 3) is a real algebraic point. This checks only the exact
    facts 3 > 0 and 2 > 0 (the radicand and x1). That psi holds at x, that is
    x2 = sqrt 3 > 0, follows by hand from taking the positive root (md, Step 4)
    and is not computed here."""
    return exact("3") > 0 and exact("2") > 0


@theorem
def tarski_seidenberg():
    """Every first-order formula over the ordered field R with rational
    coefficients equals a quantifier-free one, computable from it."""
    return sorry(
        "Tarski-Seidenberg quantifier elimination, textbook, not shown here"
    )

from chemlean import *

# Lemma r2-g10-textbook-tarski-seidenberg-fragment.
#
# JOINS BY READING (no program here checks them):
#   J1. The real-variable proof (md section 3) is by hand: a finite case split
#       over which of x2, x1, 1 is the minimum. Chemlean has no prover over all
#       reals, so the grid below is evidence only. The case split itself is
#       machine-checked here as an exact identity on each grid point.
#   J2. General quantifier elimination is the sorry `tarski_seidenberg`.
#       Tarski 1951, Collins 1975, Bochnak-Coste-Roy ch. 2 and 5: cited in
#       a6, NOT read. It is NOT proved here and stays a sorry.
#   J3. That the toy phi stands for an M1 or H4 certificate is NOT shown (a6 J4).
# Toy (a6 section 5): phi(x, c) = c > 0 and c*c <= x1 and c <= x2.


def witness(x1, x2):
    return min(x2, x1, exact("1"))


def phi(x1, x2, c):
    return c > 0 and c * c <= x1 and c <= x2


def psi(x1, x2):
    return x1 > 0 and x2 > 0


def branch(x1, x2):
    """Which of the three cases of the min is taken (first match)."""
    one = exact("1")
    if x2 <= x1 and x2 <= one:
        return "x2"
    if x1 <= x2 and x1 <= one:
        return "x1"
    return "one"


grid = [exact(s) for s in ["-2", "-1/3", "0", "1/100", "1/7", "1/2", "1", "3", "10"]]


@theorem
def case_split_is_exhaustive_and_names_the_min():
    """Evidence: every grid point falls in a branch, and the branch value is the min."""
    val = {"x2": lambda a, b: b, "x1": lambda a, b: a, "one": lambda a, b: exact("1")}
    for a in grid:
        for b in grid:
            if val[branch(a, b)](a, b) != witness(a, b):
                return False
    return True


@theorem
def sufficiency_branch_inequalities_on_grid():
    """Evidence: where psi holds, c=min satisfies c>0, c<=x2, c<=x1, c<=1, c*c<=c*1<=x1."""
    for a in grid:
        for b in grid:
            if psi(a, b):
                c = witness(a, b)
                if not (c > 0 and c <= b and c <= a and c <= 1 and c * c <= c and c <= a):
                    return False
                if not phi(a, b, c):
                    return False
    return True


@theorem
def necessity_on_grid():
    """Evidence: if phi holds at some scanned c then psi holds (contrapositive scan)."""
    scan = [exact(str(k)) / 40 for k in range(1, 161)]
    for a in grid:
        for b in grid:
            if not psi(a, b):
                for c in scan:
                    if phi(a, b, c):
                        return False
    return True


@theorem
def tarski_seidenberg():
    """Every first-order formula over the ordered field R with rational
    coefficients equals a quantifier-free one, computable from it."""
    return sorry("Tarski-Seidenberg quantifier elimination, textbook, not shown here")

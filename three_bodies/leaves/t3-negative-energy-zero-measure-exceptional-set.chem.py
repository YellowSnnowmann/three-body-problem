from chemlean import *

# Lemma t3-negative-energy-zero-measure-exceptional-set.  See the .md of the same stem.
#
# JOINS BY READING (no program checks them):
#   J1. A "verifier" is read as a countable scheme of semialgebraic acceptance sets.
#   J2. No implemented verifier list exists in the repo; the schemes are a model.
#   J3. Note 9 (header, section 1) read: it uses tau = 1 in |k w - l| >= gamma / k.
#   J4. p2 (header, section 0) read: Delta = 0 is a C^1 hypersurface (H16, under review).
# The program checks exact arithmetic only: the cover of the rationals, the Borel-Cantelli
# sum in Proposition E(b), and the resonance of rationals, on finite ranges of k and n only. Everything else is a named sorry.
# Sources NOT READ: Khinchin, Pila-Wilkie, Schmidt, Moser, Sundman, Alekseev.

# --- Section 2 example: eps / 2^n cover of the rationals leaves measure >= 1 - eps. ---
eps = exact("1/2")
partial = exact("0")
for n in range(1, 41):
    partial = partial + eps / 2**n
    assert partial == eps * (1 - exact("1") / 2**n)
    assert partial < eps
assert 1 - eps == exact("1/2")  # the leftover closed set has measure at least this

# --- Prop E(b): per-denominator bound 2 g (k+1) k^-3 <= 4 g k^-2, and sum 1/k^2 <= 2. ---
for k in range(1, 61):
    assert 2 * (k + 1) * exact("1") / k**3 <= 4 * exact("1") / k**2  # since k + 1 <= 2 k
tail = exact("0")
for k in range(1, 61):
    tail = tail + exact("1") / k**2
    assert tail <= 2 - exact("1") / k  # sum_{j<=k} 1/j^2 <= 2 - 1/k, by telescoping
assert 4 * 2 * exact("1") == 8  # the constant 8 gamma

# --- Prop E(a): every rational l/k is resonant: k * (l/k) - l == 0 < gamma k^-tau. ---
for k in range(1, 30):
    for l in range(0, k + 1):
        assert k * (exact(str(l)) / k) - l == 0


@theorem
def semialgebraic_dimension():
    """A semialgebraic set has nonempty interior iff it has dimension N; if it has empty
    interior its Zariski closure is a proper algebraic set (Lemma 2, Theorem C)."""
    return sorry("textbook real algebraic geometry (dimension theory of semialgebraic sets); not read")


@theorem
def ba_null():
    """Badly approximable numbers (tau = 1) form a null set, so the exceptional set of the
    tau = 1 hypothesis of note 9 has full measure (Prop E(d))."""
    return sorry("Khinchin: the Gauss map is ergodic, badly approximable numbers are null; NOT READ")


@theorem
def dioph_null_n():
    """For n >= 2 and tau > n - 1 the complement of the Diophantine set is null; with a local
    homeomorphic frequency map the meager part pulls back (section 4 remark)."""
    return sorry("standard Borel-Cantelli in dimension n; the n = 1 case is shown in the md; NOT RE-DERIVED")


@theorem
def pila_wilkie():
    """Rational points of height at most T on the transcendental part of a definable set number
    at most C_eps T^eps. Used only as a remark about the size of W cap Q^N."""
    return sorry("Pila-Wilkie 2006; NOT READ; applicability to the infinite-time W is not known")


@theorem
def equality_set_nowhere_dense():
    """ND_P: the set W of data with a zero-speed final departure (Delta = 0) is nowhere dense."""
    return sorry("p2 hypothesis H16 (C^1 hypersurface, local reading); global reading GL open")


@theorem
def modelling_semialgebraic_acceptance():
    """J1: the acceptance set of a finite exact-arithmetic witness is semialgebraic."""
    return sorry("modelling hypothesis: finite branching program with exact sign tests (a1 to a4)")

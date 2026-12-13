from chemlean import *

# Lemma r2-g10-textbook-sqrt-independence-induction.
#
# JOINS BY READING (no program here checks them):
#   J1. The field facts (a), (b), (c) are proved by hand in the .md next to this file.
#       Chemlean has no fields, no field degree and no tower law, so they are named sorries.
#   J2. The bit-mask model below is the usual basis sqrt(p_I) of Q(sqrt p_1, ..., sqrt p_k).
#       That it is the field, and not only a ring that looks like it, is read from the .md (B(k)).
#   J3. Everything run on concrete primes is a spot check. It is not the theorem and
#       replaces no case of it.
# Sources: Besicovitch 1940 and Mordell 1953 are NOT read, quoted from memory, nothing rests on them.

x, y, t, r = (unknown(n) for n in ("x", "y", "t", "r"))


@theorem
def one_step_square_identity():
    """Step (a)/(b) algebra, for every x, y, t, r: (x + y t)^2 = (x^2 + r y^2) + 2 x y t + y^2 (t^2 - r).
    With t^2 = r the last term is 0, so the constant part is x^2 + r y^2 and the t-part is 2 x y."""
    return (x + y * t) * (x + y * t) - (x * x + r * y * y + 2 * x * y * t) == y * y * (t * t - r)


# ---- a model of Q(sqrt p_1..sqrt p_k): element = {mask: coefficient of sqrt(p_mask)} ----

PRIMES = [2, 3, 5, 7]


def mask_value(mask):
    v = 1
    for i in range(len(PRIMES)):
        if (mask >> i) & 1:
            v *= PRIMES[i]
    return v


def add(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c != 0}


def scale(k, a):
    return {m: k * c for m, c in a.items() if k * c != 0}


def mul(a, b):
    """sqrt(p_I) * sqrt(p_J) = (product over I and J) * sqrt(p_(I xor J))."""
    out = {}
    for i, ci in a.items():
        for j, cj in b.items():
            out[i ^ j] = out.get(i ^ j, 0) + ci * cj * mask_value(i & j)
    return {m: c for m, c in out.items() if c != 0}


def root(p):
    return {1 << PRIMES.index(p): 1}


ONE = {0: 1}

# Spot checks only (J3).
assert mul(root(2), root(2)) == scale(2, ONE)
assert mul(root(2), root(3)) == {3: 1}
s23 = add(root(2), root(3))
s23_sq = mul(s23, s23)
s23_4 = mul(s23_sq, s23_sq)
# sqrt2 + sqrt3 is a root of x^4 - 10 x^2 + 1.
assert add(add(s23_4, scale(-10, s23_sq)), ONE) == {}


@theorem
def basis_vectors_distinct_in_model():
    """In the model, distinct squarefree divisors of 210 are distinct masks (so distinct basis vectors)."""
    seen = {}
    for m in range(16):
        seen[mask_value(m)] = m
    return len(seen) == 16


@theorem
def one_step_lemma_a():
    """(a): K a field of char 0 (here: any subfield of R), d in K not a square in K. If x, y in K and
    x + y sqrt d = 0 then x = y = 0. For K = Q(sqrt p_1..sqrt p_k) and d = r_n, d positive."""
    return sorry(
        "one_step_lemma_a: if y != 0 then sqrt d = -x/y lies in K, so d is a square in K; hence y = 0, then x = 0. "
        "Needs the field K and 'is a square in K'; hand proof in the .md, section 2."
    )


@theorem
def nonsquare_in_multiquadratic_field():
    """(b): K_n = Q(sqrt r_1..sqrt r_n), R clean. If s * r_I is not a rational square for any I,
    then sqrt s is not in K_n. Induction on n, using (a) at each step."""
    return sorry(
        "nonsquare_in_multiquadratic_field: induction N(n), statement over every n and every clean R; "
        "hand proof in the .md, section 3. chemlean has no induction over a tower of fields."
    )


@theorem
def induction_assembles_independence():
    """(c): the 2^k numbers sqrt(d), d | p_1..p_k squarefree, are a Q-basis of Q(sqrt p_1..sqrt p_k), so any
    distinct squarefree s_1..s_n give independent roots. Uses the tower law."""
    return sorry(
        "induction_assembles_independence: basis B(k) via tower law and (a), then restrict to the s_i; "
        "hand proof in the .md, sections 4 and 5."
    )

"""Leaf b4-o-oscillatory-arithmetic-nonwandering.

The measure half of the non-wandering lemma of c4-t3-s1-l2, and the corrected corollary,
checked where a program can. The hand proof and the arithmetic alternative are in the .md
beside this file. Nothing here models the three-body flow.

What is shown (exact, no float):

  1. bounded_multiplicity_count: the counting form of the Borel-Cantelli step, exhaustively on
     6 points. A set W that is T0-wandering over the window misses W, so the points of a finite
     K are hit at most T0 + 1 times by the orbit of W.
  2. hamiltonian_divergence_vanishes_exactly: the divergence of the Hamiltonian vector field is
     zero, on a symbolic sparse-polynomial model. This is the elementary half of Liouville.
  3. tail_of_a_summable_series_tends_to_zero: the geometric model sum_{n<M} 2^-n = 2 - 2^-M,
     so the tail is 2^-M -> 0. Exact for every M in an exhausted range.
  4. unit_step_stays_in_the_next_compact_region: if size <= R and the size changes by at most c
     in one step, the next state lies in K(R + c, d). This is the J-S use in step 2 of the proof.
  5. zero_measure_p_forces_zero_measure_of_its_subset: mu(V cap P) <= mu(P) = 0. This is the
     (Z)-contradiction arithmetic of the corrected corollary.
  6. O_is_the_complement_of_B_and_P: a finite model of the recursion-theoretic bookkeeping,
     O = X minus (B union P), so O is Pi_2 rel X when B and P are Sigma_2 rel X.

Everything dynamical is a named `sorry` at the foot: Liouville on the level (reduced to (2) plus
the coarea step), the compact region, the unit step, the Herman time change, the Baire
measurability of the promise set, and the premise (Z) mu(P_d) = 0. The two chained theorems
`the_lemma` and `the_corrected_corollary_4_3_prime` rest on them.

Joins by reading (no program checks them):
  J-L. Liouville measure of the level is preserved. Textbook (coarea on the energy level),
       NOT read. The elementary div V = 0 half is checked in (2).
  J-K. {gap >= d, size <= R} on the level is compact of finite measure. Hand.
  J-S. Speed on {gap >= d} is at most sqrt(2 (E + C/d) / m_min); size moves by <= c(d) in unit
       time. Hand.
  J-T. Herman's reparametrised flow H_e = phi_e (H - e) has the same orbits and level measure
       mu / phi_e, positive on open sets and finite on compacta. Hand, from c2-m1-c1 section 6
       (read).
  J-Baire. The promise set X_d has the Baire property (closedness was shown only for plain
       NOHIT(d)). Open.
  (Z). mu(P_d) = 0 on the promise set. Open premise (Chazy / Alekseev / Marchal-Saari, quoted,
       not read).
Sources: c4-t3-s1-l2-oscillatory-interior-is-nonwandering.md and CORE-c4-t3.md (read);
c2-m1-c1-certifying-set-with-interior-is-nonwandering.md (read); r2-g9-t3-chazy-partition.md,
r2-g9-t3-coverage-reduction.md, t3-necessary-semidecidability.md (read); r2-g9-t3-oscillatory-
sigma1.md (read); B-NONH-AUDIT.md section 9 (read). Liouville, Baire, Herman, Chazy, Alekseev and
Marchal-Saari were not read by this author. No float run is used.
"""

from itertools import combinations, permutations

from chemlean import *

# --- 1. bounded multiplicity: the counting form of Borel-Cantelli ------------------


def image(perm, S):
    return {perm[x] for x in S}


@theorem
def bounded_multiplicity_count():
    """n = 6, N = 9. For every permutation T of the 6 points, every non-empty W and every K:
    let T0 be the least t with T^k W disjoint from W for all t < k < N. Then the number of pairs
    (m in [0,N), y in W) with T^m y in K is at most (T0 + 1) |K|. So a T0-wandering set hits each
    finite K at most T0 + 1 times per pass, whatever the future does."""
    n, N = 6, 9
    pts = range(n)
    subsets = [set(c) for r in range(1, n + 1) for c in combinations(pts, r)]
    for perm in permutations(pts):
        pw, cur = [None] * N, list(pts)
        for m in range(N):
            pw[m] = cur
            cur = [perm[x] for x in cur]
        for W in subsets:
            imgs = [{pw[m][x] for x in W} for m in range(N)]
            t0 = N - 1
            for t in range(N - 1):
                if all(not (imgs[k] & W) for k in range(t + 1, N)):
                    t0 = t
                    break
            if t0 >= N - 1:
                continue
            for K in subsets:
                total = sum(1 for m in range(N) for y in W if pw[m][y] in K)
                if total > (t0 + 1) * len(K):
                    return False
    return True


# --- 2. the Hamiltonian divergence vanishes (the elementary half of Liouville) -----
#
# A sparse polynomial in two symbols (q, p) over the integers: a dict (i, j) -> c, read as
# c q^i p^j. Only the structure matters: q is a position, p its momentum.


def _add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def _mul(a, b):
    out = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            k = (i1 + i2, j1 + j2)
            out[k] = out.get(k, 0) + c1 * c2
    return {k: v for k, v in out.items() if v != 0}


def _d_dq(a):
    return {(i - 1, j): c * i for (i, j), c in a.items() if i > 0}


def _d_dp(a):
    return {(i, j - 1): c * j for (i, j), c in a.items() if j > 0}


def _divergence(vq, vp):
    """d/dq vq + d/dp vp, exactly."""
    return _add(_d_dq(vq), _d_dp(vp))


# H = p^2 + U(q) (mass 2), U any smooth function of q only, here a cubic proxy.
_U = {(0, 0): -1, (1, 0): 3, (2, 0): -2, (3, 0): 5}
_H = _add({(0, 2): 1}, _U)
_Vq = _d_dp(_H)  # dH/dp = p (mass 2)
_Vp = {k: -c for k, c in _d_dq(_H).items()}  # -dH/dq = -U'(q)


@theorem
def hamiltonian_divergence_vanishes_exactly():
    """div V == 0 for V = (dH/dp, -dH/dq), computed exactly on H = p^2 + U(q).

    dH/dp = p is independent of q, and -dH/dq = -U'(q) is independent of p, so both terms of
    the divergence vanish term by term. This holds for the three-body U (which is not polynomial)
    for the same reason, coordinate by coordinate. It is the elementary half of Liouville; the
    coarea step is the sorry `liouville_on_the_level`."""
    return _divergence(_Vq, _Vp) == {}


# --- 3. the tail of a summable series tends to zero (geometric model) --------------


def _partial_geometric(M):
    """sum_{n=0}^{M} 2^-n as an exact fraction."""
    total = exact(0)
    for n in range(M + 1):
        total += 1 / (2**n)
    return total


@theorem
def tail_of_a_summable_series_tends_to_zero():
    """sum_{n<M} 2^-n + 2^-M == 2 for every M in 0..60, so the tail sum_{n>=M} 2^-n == 2^-M -> 0.

    The general reason: mu(L) <= sum_{n>=N} mu(E_n), the tail of a convergent non-negative
    series, tends to 0. The geometric case is exhausted here so the closed form is not assumed."""
    return all(_partial_geometric(M) + 1 / (2**M) == 2 for M in range(61))


# --- 4. the unit step keeps the orbit in the next compact region -------------------


s_now, s_next, R_par, c_step = (unknown(x) for x in ("s_now", "s_next", "R", "c"))


@theorem
def unit_step_stays_in_the_next_compact_region():
    """s_now <= R, |s_next - s_now| <= c give s_next <= R + c.

    With s = size(T^n y) <= R and c the unit-step bound c(d), this is exactly "T^n y lies in
    K(R + c, d)", the step 2 use of J-S. So a bound at any real time transfers to the next
    integer time with the constant c."""
    with given(s_next - s_now <= c_step, s_now - s_next <= c_step, s_now <= R_par, c_step >= 0):
        return show(s_next <= R_par + c_step)


# --- 5. the (Z)-contradiction arithmetic -------------------------------------------


mu_VP, mu_P_d, mu_V = unknown("mu_VP"), unknown("mu_P"), unknown("mu_V")


@theorem
def zero_measure_p_forces_zero_measure_of_its_subset():
    """mu_VP <= mu_P and mu_P == 0 give mu_VP <= 0.

    V cap P_d is a subset of P_d, so mu(V cap P_d) <= mu(P_d). With (Z) mu(P_d) = 0, the
    R_d-part V meets P_d in measure zero. If, on the other hand, every open piece of U outside
    the support of mu|R_d is swallowed by P_d, then mu(V cap P_d) = mu(U) > 0, a contradiction."""
    with given(mu_VP <= mu_P_d, mu_P_d == 0):
        return show(mu_VP <= 0)


# --- 6. O = X minus (B union P): the recursion-theoretic bookkeeping ---------------


@theorem
def O_is_the_complement_of_B_and_P():
    """A finite model of the partition bookkeeping. For every promise X inside 4 points and
    every labelling by B, P, O that covers X and is disjoint, O == X minus (B union P).

    So O = X minus (B union P): Pi_2 rel X once B and P are Sigma_2 rel X (t3-necessary-
    semidecidability section 3). No dynamics here, only the complement."""
    universe = range(4)
    ok = True
    for mask in range(3**4):  # each point labelled 0 = B, 1 = P, 2 = O
        lab = {}
        m = mask
        for x in universe:
            lab[x] = m % 3
            m //= 3
        b_set = {x for x in universe if lab[x] == 0}
        p_set = {x for x in universe if lab[x] == 1}
        o_set = {x for x in universe if lab[x] == 2}
        ok = ok and (set(universe) - (b_set | p_set) == o_set)
    return ok


# --- the named joins (no program checks them) --------------------------------------


@theorem
def liouville_on_the_level():
    """J-L: the flow keeps the Liouville measure of the energy level.

    With the divergence checked in `hamiltonian_divergence_vanishes_exactly`, the flow is a
    volume-preserving diffeomorphism on the phase space. The passage to the level measure is the
    coarea step, textbook, not read."""
    return sorry(
        "J-L: div V == 0 (checked) gives a measure-preserving flow on the phase space; the induced "
        "level measure is preserved by coarea (textbook, not read). Gives mu(phi_t A) = mu(A)."
    )


@theorem
def the_compact_region_has_finite_measure():
    """J-K: {gap >= d, size <= R} on the level is compact, so mu is finite there.

    Positions bounded by R (barycentre 0); kinetic energy T = E + U <= E + C/d with C = sum of
    the three mass products, so momenta bounded; gap >= d avoids collisions. Closed and bounded
    in a manifold, hence compact. Hand."""
    return sorry(
        "J-K: T <= E + C/d on gap >= d bounds the momenta; positions bounded by R; compact, so "
        "mu(K(R, d)) < infinity. Hand (md section 1)."
    )


@theorem
def a_unit_step_moves_size_by_a_constant():
    """J-S: on gap >= d every speed is at most sqrt(2 (E + C/d) / m_min), so size changes by at
    most c(d) in unit time. Hand."""
    return sorry(
        "J-S: speed <= sqrt(2 (E + C/d) / m_min) =: v(d) on gap >= d, so |size(phi_t y) - "
        "size(phi_s y)| <= 2 v(d) |t - s|. Hand (md section 1); used via "
        "unit_step_stays_in_the_next_compact_region."
    )


@theorem
def the_herman_time_change_preserves_the_conclusion():
    """J-T: on the level the field of H_e = phi_e (H - e) is phi_e X_H, so the orbits are those
    of X_H at rate phi_e, and the level measure is mu / phi_e, positive on open sets and finite
    on compacta. Herman chose phi_e to make the flow complete. So the lemma transfers to
    Herman's own flow. Hand, from c2-m1-c1 section 6 (read). No rate bound on the unbounded part
    is needed: the measure mu / phi_e is finite on the compact K, and the return set is inside
    K. (This corrects the worry in c4-t3-s1-l2 section 5 item 3.)"""
    return sorry(
        "J-T: same orbits, level measure mu / phi_e finite on compacta and positive on open sets, "
        "flow complete by Herman's choice of phi_e. Hand (c2-m1-c1 section 6, read)."
    )


@theorem
def the_promise_set_has_the_baire_property():
    """J-Baire: the promise set X_d (NOHIT(d) and no positive-speed escape) is Borel with the
    Baire property in N. Closedness was shown only for plain NOHIT(d). Open."""
    return sorry(
        "J-Baire: NOHIT(d) is closed; 'no positive-speed escape' is not shown open, closed or "
        "Borel. Needed for the d-free Baire step of the corrected corollary. Open."
    )


@theorem
def the_parabolic_set_is_null():
    """(Z): mu(P_d) = 0 on the promise set. The parabolic final motions have measure zero
    (Chazy / Alekseev / Marchal-Saari, quoted, not read). Not proved and not refuted here."""
    return sorry(
        "(Z): mu(P_d) = 0. Classical type of claim (Chazy final motions, quoted, not read). "
        "Open premise of the corrected corollary; without it only the support-of-R_d conclusion."
    )


# --- the chains --------------------------------------------------------------------


@theorem
def the_lemma():
    """The non-wandering lemma: an open U inside R_d is non-wandering.

    Chain: suppose x in U is not non-wandering, so a neighbourhood W is T0-wandering;
    gap >= d and liminf size < infinity put W in the union over R of the sets A_R that visit
    K(R, d) infinitely often; bounded_multiplicity_count bounds the multiplicity by T0 + 1;
    Liouville (J-L) and finite mu(K) (J-K) make sum_n mu(E_n) finite; the tail tends to 0
    (tail_of_a_summable_series_tends_to_zero) so mu(W cap limsup) = 0; but W has positive
    measure, a contradiction. The counting and the tail are checkable; the links above are the
    sorries."""
    return (
        bounded_multiplicity_count()
        and hamiltonian_divergence_vanishes_exactly()
        and tail_of_a_summable_series_tends_to_zero()
        and unit_step_stays_in_the_next_compact_region()
        and liouville_on_the_level()
        and the_compact_region_has_finite_measure()
        and a_unit_step_moves_size_by_a_constant()
        and the_herman_time_change_preserves_the_conclusion()
    )


@theorem
def the_corrected_corollary_4_3_prime():
    """Corollary 4.3' with the premise (Z) explicit: if (Z) mu(P_d) = 0 holds and the promise
    sets have the Baire property and the non-wandering set of N (in Herman's flow) is nowhere
    dense, then X_d has empty interior for every d, and by Baire X has empty interior.

    Without (Z) only the support-of-R_d conclusion holds: int(R_d) is inside the non-wandering
    set, so under Herman R_d, O_d and B_d have empty interior. The O/B half uses the lemma
    alone; the full X_d statement needs (Z) and the Baire property."""
    return (
        the_lemma()
        and zero_measure_p_forces_zero_measure_of_its_subset()
        and the_parabolic_set_is_null()
        and the_promise_set_has_the_baire_property()
    )


@theorem
def the_arithmetic_alternative_is_open():
    """The arithmetic route for an exact rational start x0. Either (N) an effective exclusion of
    every oscillatory prescription for x0 (a finite rational trapping certificate placing x0 in B
    or P, routing the O-coverage question to a vacuous case), or (P) an exact thin-structure
    membership certificate (x0 on a proper invariant Q-variety with a decided itinerary). Neither
    is completed for any x0 here. The measure route cannot decide a single rational point: a null
    set can contain every rational point (r2-g9-t3-rational-points-on-thin-sets)."""
    return sorry(
        "The arithmetic alternative: (N) a finite rational trapping certificate for x0 in B or P "
        "(nodes M, P; open), or (P) x0 on a proper invariant Q-variety (A1 / H0(M_c); open). "
        "Not decided for any x0."
    )

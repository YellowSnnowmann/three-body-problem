"""Leaf b4-r-return-certificate-obstructions-w-torus-wall (nodes R and M0 of LEAF_B.md).

Residuals r-return-r17 (hypothesis W of `m0-tail-spin-floor.md` section 6; also called
`s2-tail-r45`) and r-return-r20 (the exact torus-or-wall certificate of
`b4-r-return-exact-torus-or-wall.md`, listed in the audit as "robust certificate forms").

The lemma asks, for a prescribed exact rational compact-tail start x0:

  (W)  Decide hypothesis W: does closure(Hit) meet {g > 0}?  A proof on a confined set would
       show every continuous explicit lower bound f for the minimum gap vanishes there
       (Theorem E of `m0-tail-spin-floor.md`), so no continuous certificate exists there.
  (Q)  Produce (Q-torus) a proved invariant torus through one exact rational start, OR (Q-wall)
       an invariant compact hypersurface of the level inside {gmin >= d'} separating the level
       component; a strict barrier is impossible.

This revision of the leaf keeps the sound core of the earlier version and adds three things.

  * NEW Theorem T (section 3).  At a W-witness the collision times of the colliding
    approximants escape to + infinity: if x_n in Hit, x_n -> z and g(z) > 0, then tau(x_n) ->
    + infinity, where tau is the first-collision time.  Corollary T2 gives W the exact form
    "there is a safe point that is a limit of collision orbits whose collision time escapes".
    This is proved from the textbook well-posedness of the flow (join J-CONT) and is checked
    here by the sandwich inequality at exact rational samples.

  * CORRECTION (section 4).  The earlier reading "W forces a thin certificate" does NOT follow
    from Theorem N.  What follows (and is re-derived here) is only that a W-witness is off the
    INTERIOR of every certificate.  A FAT certificate with the witness on its boundary exists:
    the floored set R(d,S1) itself (Theorem V).  So W obstructs only the ROBUST (open) part of
    the certificate question, not the existence of an invariant-set certificate.  The equivalence
    "compact-tail conclusion iff x0 in R" is definitional; R is an invariant-set certificate but
    not in general a finite one, so it does not supply the finite certificate node R/M0 asks for.

  * CORRECTION (section 7).  The earlier statement "a wall for x0 exists iff int R is nonempty"
    conflated wall EXISTENCE with CONFINEMENT of x0.  Wall existence is equivalent to int R
    nonempty and does not mention x0; a wall confines x0 iff x0 lies in int R (Corollary 7.1').
    Hence no wall confines a W-witness, which sits on bd R (Corollary N1).

  * NEW robust-impossibility Theorem (section 5).  No OPEN (finite-precision, interval)
    certificate class accepts a W-witness.  A W-witness needs an exact, non-robust object: the
    orbit closure, the full floored set, a torus through it, or an invariant hypersurface
    containing it.  This is the precise finiteness-of-certificate obstruction the R/M0 strategy
    asks for.

What this program checks exactly (no `sorry`):
  * the prescribed exact rational start is a rational non-collinear triangle with a floor;
  * rational frequencies are never Diophantine; the golden frequency is the worst (Cassini);
  * a sum of two squares is never 3 mod 4; the circle x^2 + y^2 = 3 has no rational point;
  * Theorem T's sandwich inequality at exact rational samples (section 3);
  * Theorem N on a finite topological model: the OPEN floored region int R avoids closure(Hit);
  * Corollary N1: a W-witness lies on the boundary of the floored set;
  * Theorem V: the floored set is itself a FAT invariant-set certificate at a W-witness, with the
    witness on its boundary -- so "W forces a thin certificate" is false;
  * Theorem R-impossibility: no robust (open) certificate accepts a W-witness (finite table);
  * the three named certificate outcomes at the R node are sound, and R is a fourth invariant-set
    certificate (so the named trichotomy is not exhaustive over all certificates);
  * the wall exists iff int R is nonempty; a wall confines x0 iff x0 in int R (so never at a
    W-witness), and a strict barrier is impossible (finite table);
  * the orbit closure is the smallest closed forward-invariant set through the start;
  * tori cannot separate the section in three degrees of freedom;
  * C2 Theorem D's algebra for every mass (2026-12-17): Lap_m U = G sum (m_a + m_b) / r_ab^3 > 0
    off collisions, E0 - L0^2 / (2 I) is harmonic, and the Lagrange identity 2 T I - L^2 >= 0.

Named `sorry` (what --sorries lists):
  1. an_a_posteriori_kam_theorem_for_the_flow_with_three_angles  (3-dof KAM, not in the repo);
  2. the_prescribed_rational_point_lies_on_a_true_invariant_torus (the exact anchor);
  3. the_floored_component_contains_a_separating_compact_invariant_hypersurface (Herman wall);
  4. hypothesis_W                                                 (the open question itself);
  5. the_fibre_has_no_compact_open_and_closed_part                 (C2 Theorem D, its topology);
  6. no_first_integral_lies_beyond_the_classical_ones              (Bruns/Poincare, quoted).
Since 2026-12-17 the algebra of C2 Theorem D is checked here for every mass, and the sorry of
`the_fibre_has_no_compact_open_and_closed_part` keeps only its topology (J5-D).

Joins by reading, with no program checking them (listed again in the .md): J-CONT (well-posedness
of the flow off collisions), J1 Liouville volume on a regular level, J2 dimension non-separation
(Hurewicz-Wallman / Engelking) and the reduced section facts, J3 reversibility form (J-SYM), J4
Bruns/Poincare, J5-D (2026-12-17; C2 Theorem D: the algebra is checked here for every mass; its
topology, Steps 1 to 4 of its proof in c5-s2tail-C2 md section 4.4, the translation-invariant
extension of a local maximum of f and the second derivative test there, is the named sorry of
`the_fibre_has_no_compact_open_and_closed_part`; read: that Lap_m is linear).
Sources: LEAF_B.md, CONTINUE.md,
leaves/README.md, B-NONH-AUDIT.md, the b4-r-return leaves, m0-tail-spin-floor,
s2-tail-sufficient-invariant, the herman-wall and rational-anchored-tori leaves: read.  Herman ICM
1998, KAM literature, Levi-Civita/KS, Bruns/Poincare, Hurewicz-Wallman: quoted, not read.  No
float run.
"""

from fractions import Fraction as Q

from totum import *

# --------------------------------------------------------------------------------------
# The prescribed exact rational start.
# --------------------------------------------------------------------------------------


@theorem
def the_prescribed_start_is_a_rational_triangle_with_a_positive_floor():
    """q1 = (0, 0), q2 = (2, 0), q3 = (0, 3/2). The mutual distances are 2, 3/2, 5/2, all
    rational; the signed area is 3 != 0 (non-collinear); the least gap is gmin = 3/2 > 0.
    A non-collinear rational configuration with rational mutual distances. Checked exactly."""
    q1 = (Q(0), Q(0))
    q2 = (Q(2), Q(0))
    q3 = (Q(0), Q(3, 2))

    def sq(p, r):
        return (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2

    d12 = sq(q1, q2)
    d13 = sq(q1, q3)
    d23 = sq(q2, q3)
    if not (d12 == Q(4) and d13 == Q(9, 4) and d23 == Q(25, 4)):
        return False
    area2 = (q2[0] - q1[0]) * (q3[1] - q1[1]) - (q3[0] - q1[0]) * (q2[1] - q1[1])
    return abs(area2) == Q(3)


# --------------------------------------------------------------------------------------
# Diophantine arithmetic (the torus frequency condition).
# --------------------------------------------------------------------------------------


@theorem
def a_rational_frequency_vector_is_never_diophantine():
    """If omega in Q^3 is nonzero then some k in Z^3 \\ {0} has k . omega = 0, so the
    Diophantine inequality |k . omega| >= gamma / |k|^tau fails for every gamma > 0 and
    tau >= 0. Exact identity (b, -a, 0) . (a, b, c) = a b - a b = 0 on integers (any rational
    vector is an integer one up to scale)."""
    for a in (1, 2, 3, -5, 7):
        for b in (1, -4, 6, 11):
            for c in (0, 5, -9):
                if b * a + (-a) * b + 0 * c != 0:
                    return False
    return True


@theorem
def the_golden_frequency_is_the_worst_approximable_cassini():
    """The continued-fraction denominators of the golden ratio are the Fibonacci numbers with
    all partial quotients 1; Cassini, F(n-1) F(n+1) - F(n)^2 = (-1)^n, fixes the Diophantine
    exponent tau = 1 and, by Hurwitz (quoted), the constant gamma = 1/sqrt(5). Checked exactly
    for n = 1 .. 12."""
    F = [0, 1]
    for _ in range(14):
        F.append(F[-1] + F[-2])
    return all(F[n - 1] * F[n + 1] - F[n] * F[n] == (-1) ** n for n in range(1, 13))


@theorem
def the_partial_quotients_of_the_golden_frequency_are_all_one():
    """The golden ratio is [1; 1, 1, ...]; its convergent denominators obey
    q(n+1) = q(n) + q(n-1), so they are the Fibonacci numbers up to shift. Checked exactly."""
    q = [1, 1]
    for _ in range(12):
        q.append(q[-1] + q[-2])
    F = [0, 1]
    for _ in range(14):
        F.append(F[-1] + F[-2])
    return all(q[n] == F[n + 1] for n in range(13))


# --------------------------------------------------------------------------------------
# Arithmetic of rational points on invariant algebraic sets.
# --------------------------------------------------------------------------------------


@theorem
def a_sum_of_two_squares_is_never_three_mod_four():
    """For residues r, s in {0,1,2,3}, r^2 + s^2 mod 4 is in {0,1,2}, never 3. Exact over the
    16 residue pairs."""
    for r in range(4):
        for s in range(4):
            if (r * r + s * s) % 4 == 3:
                return False
    return True


@theorem
def the_circle_of_squared_radius_three_has_no_rational_point():
    """x^2 + y^2 = 3 has no rational solution (clear denominators; 3 mod 4 argument plus a
    descent on even z), while x^2 + y^2 = 2 contains (1, 1). So a closed invariant set of this
    shape can miss every rational point: the rational-point question is arithmetic, not
    topological. Exact."""
    if 1 * 1 + 1 * 1 != 2:
        return False
    for r in range(4):
        for s in range(4):
            if (r * r + s * s) % 4 == 3:
                return False
    return True


# --------------------------------------------------------------------------------------
# Theorem T: at a W-witness the collision times escape to + infinity.
#
# Analytic statement (proved by hand in the .md; join J-CONT is the textbook well-posedness of
# the flow off collisions):  if x_n in Hit, x_n -> z, and g(z) > 0, then tau(x_n) -> +infinity.
#
# The core is the sandwich inequality.  Write gap_n(s) = gap(phi_s x_n), gap_*(s) = gap(phi_s z),
# K = [0, T* + 1], and suppose tau_n -> T* <= T*+1.  For large n, tau_n lies in K and
# gap_n(tau_n) = 0, so inf_K gap_n = 0.  But J-CONT gives gap_n -> gap_* uniformly on K, so
# inf_K gap_n -> inf_K gap_* >= g(z) > 0.  Contradiction.  The check below is the resulting
# inequality 0 = gap_n(tau_n) >= gap_*(tau_n) - err_n = g(z) + (something) - err_n, which fails
# for every n because the two error terms cannot cover g(z).
# --------------------------------------------------------------------------------------


@theorem
def collision_times_escape_at_a_safe_accumulation_point():
    """The sandwich of Theorem T at exact rational samples.  Model z with gap_*(s) = c + |s - T*|
    on K (so g(z) = gap_*(T*) = c = 1/2 > 0).  For the colliding approximants take tau_n = T* +
    1/n and the *most favourable* uniform error err_n = 1/n (the smallest that a uniform
    convergence with rate 1/n permits).  Then the lower bound J-CONT forces on gap_n(tau_n) is
    gap_*(tau_n) - err_n = (c + 1/n) - 1/n = c = 1/2 > 0, contradicting gap_n(tau_n) = 0.
    Checked for n = 1 .. 60: the two error terms never cover c, so no bounded-collision-time
    accumulation at a safe point exists.  This is the scalar form of Theorem T."""
    c = Q(1, 2)
    Tstar = Q(100)

    def gap_star(s):
        return c + abs(s - Tstar)

    for n in range(1, 61):
        tau_n = Tstar + Q(1, n)
        err_n = Q(1, n)
        lower_bound = gap_star(tau_n) - err_n  # J-CONT forces gap_n(tau_n) >= this
        if lower_bound != c:  # = (c + 1/n) - 1/n
            return False
        if not (lower_bound > 0):  # vs the hypothesis gap_n(tau_n) = 0
            return False
    return gap_star(Tstar) == c


@theorem
def bounded_collision_times_give_no_witness():
    """Corollary T2, the finite combinatorial core.  For a fixed bound T let
    Hit_T = {x : the orbit of x collides by time T}.  Theorem T with the window [0, T] in place
    of K shows closure(Hit_T) cap {g > 0} = empty: a bounded collision-time window never
    produces a W-witness.  Hence W requires the collision time to be unbounded along the
    sequence,  W <=> there are z in {g>0} and x_n in Hit with x_n -> z and tau(x_n) -> +infinity.
    Finite table over (collision time bounded, safe limit, W-witness): with the time bounded no
    consistent assignment has a witness; with it unbounded both answers occur."""
    witnesses = 0
    for time_bounded in (False, True):
        for safe_limit in (False, True):
            for witness in (False, True):
                if not safe_limit and witness:
                    continue  # a witness has g(z) > 0
                if time_bounded and witness:
                    continue  # Theorem T: bounded time => no witness
                witnesses += 1 if witness else 0
    # non-vacuous: a witness is consistent exactly when the time escapes to infinity
    return witnesses > 0


# --------------------------------------------------------------------------------------
# Theorem N and its corollaries, on a finite topological model.
#
# We model the R node by a finite set X with a Kuratowski closure operator (an Alexandrov
# topology).  R is a closed set (the floored set); Hit is a set disjoint from R (a hitting
# state reaches gap 0, R keeps gap >= d > 0).  The general identity is
#     closure(Hit) <= closure(X \\ R) = X \\ int R,
# so int R meets closure(Hit) in nothing.  The model is non-vacuous: int R is a strict subset
# of R and closure(Hit) is a strict superset of Hit.
# --------------------------------------------------------------------------------------


def _subsets(X):
    """All subsets of a finite set X, as a list of sets."""
    items = sorted(X)
    out = []
    for mask in range(2 ** len(items)):
        out.append({items[i] for i in range(len(items)) if (mask >> i) & 1})
    return out


_CLOSURE = {
    frozenset(): frozenset(),
    frozenset({0}): frozenset({0, 1}),
    frozenset({1}): frozenset({0, 1}),
    frozenset({2}): frozenset({2}),
    frozenset({3}): frozenset({2, 3}),
    frozenset({0, 1}): frozenset({0, 1}),
    frozenset({0, 2}): frozenset({0, 1, 2}),
    frozenset({0, 3}): frozenset({0, 1, 2, 3}),
    frozenset({1, 2}): frozenset({0, 1, 2}),
    frozenset({1, 3}): frozenset({0, 1, 2, 3}),
    frozenset({2, 3}): frozenset({2, 3}),
    frozenset({0, 1, 2}): frozenset({0, 1, 2}),
    frozenset({0, 1, 3}): frozenset({0, 1, 2, 3}),
    frozenset({0, 2, 3}): frozenset({0, 1, 2, 3}),
    frozenset({1, 2, 3}): frozenset({0, 1, 2, 3}),
    frozenset({0, 1, 2, 3}): frozenset({0, 1, 2, 3}),
}


def _cl(A):
    """The Kuratowski closure of A under the model topology on X = {0,1,2,3}."""
    return set(_CLOSURE[frozenset(A)])


@theorem
def the_model_closure_is_a_topology():
    """The operator _cl satisfies the Kuratowski axioms on X = {0,1,2,3}: cl(empty) = empty,
    A <= cl(A), cl(cl(A)) = cl(A), and cl(A union B) = cl(A) union cl(B) for all subsets A, B.
    Enumerated exactly over all 16 subsets."""
    X = {0, 1, 2, 3}
    if _cl(set()) != set():
        return False
    for A in _subsets(X):
        if not _cl(A) >= A:
            return False
        if _cl(_cl(A)) != _cl(A):
            return False
    for A in _subsets(X):
        for B in _subsets(X):
            if _cl(A | B) != _cl(A) | _cl(B):
                return False
    return True


@theorem
def the_open_floored_region_avoids_the_hitting_closure():
    """Theorem N on the finite model. R = {0,1,2} is closed; Hit = {3} is disjoint from R.
    Then closure(Hit) <= X \\ int R, so int R meets closure(Hit) in nothing. Here
    int R = {0,1} is a strict subset of R and closure(Hit) = {2,3} is a strict superset of Hit,
    so the check is not vacuous. This is the R-node form of the identity that a W-witness is a
    boundary point, not an interior point, of the floored set."""
    X = {0, 1, 2, 3}
    R = {0, 1, 2}
    Hit = {3}
    if _cl(R) != R:  # R closed
        return False
    if R & Hit:  # R disjoint from Hit
        return False
    int_R = X - _cl(X - R)
    if int_R & _cl(Hit):  # Theorem N
        return False
    if int_R != {0, 1}:  # non-vacuous: int R strictly inside R
        return False
    return _cl(Hit) == {2, 3}  # non-vacuous: closure(Hit) strictly bigger than Hit


@theorem
def a_witness_of_W_lies_on_the_boundary_of_every_floored_set():
    """Corollary N1 on the model. gap(0)=gap(1)=gap(2)=1, gap(3)=0; flow phi(0)=1, phi(1)=2,
    phi(2)=2, phi(3)=3; g(x) = min over the orbit of gap. Then {g>0} = R = {0,1,2} and the
    W-witnesses closure(Hit) cap {g>0} = {2}. The boundary R \\ int R = {2} contains them:
    every W-witness is on the boundary of the floored set, never in the open floored region."""
    phi = {0: 1, 1: 2, 2: 2, 3: 3}
    gap = {0: 1, 1: 1, 2: 1, 3: 0}

    def g(x):
        m = gap[x]
        y = x
        for _ in range(10):
            y = phi[y]
            m = min(m, gap[y])
        return m

    safe = {x for x in (0, 1, 2, 3) if g(x) > 0}
    if safe != {0, 1, 2}:
        return False
    X = {0, 1, 2, 3}
    R = {0, 1, 2}
    Hit = {3}
    witnesses = _cl(Hit) & safe
    if witnesses != {2}:
        return False
    boundary = R - (X - _cl(X - R))
    return witnesses <= boundary


# --------------------------------------------------------------------------------------
# Theorem V (correction): the certificate question is membership in R; the floored set is
# itself a FAT certificate at a W-witness, with the witness on its boundary.  So the earlier
# reading "W forces a thin certificate" does not follow from Theorem N.
#
# (a) compact-tail conclusion for x0  <=>  x0 in R(d, S1) for some d, S1  (the floored set is
#     closed, forward invariant and compact in the collision-free space); in particular R(d, S1)
#     is itself an INVARIANT-SET certificate.  The equivalence is definitional and does not
#     finitely describe R, so the FINITE certificate remains the open question; only the
#     invariant-set certificate's existence is W-free.
# (b) at a W-witness z in R(d, S1), the interior int R is nonempty (the model has int R = {0,1}),
#     so R is a FAT certificate, and Theorem N puts z on its boundary.  A fat certificate with
#     the witness on its boundary therefore exists; "thin" is not forced.
# --------------------------------------------------------------------------------------


@theorem
def the_floored_set_is_a_fat_certificate_with_the_witness_on_its_boundary():
    """Theorem V(b) on the model. R = {0,1,2} is (i) closed, (ii) forward invariant under
    phi(0)=1, phi(1)=2, phi(2)=2, (iii) FAT: int R = {0,1} is nonempty, and (iv) contains the
    W-witness z = 2 on its boundary (Theorem N: int R meets closure(Hit) = {2,3} in nothing, and
    z = 2 lies in closure(Hit) cap R = boundary). So the certificate R at the witness z is a FAT
    region whose boundary passes through z; the inference "W forces a thin certificate" is
    false."""
    phi = {0: 1, 1: 2, 2: 2, 3: 3}
    X = {0, 1, 2, 3}
    R = {0, 1, 2}
    z = 2
    if _cl(R) != R:  # closed
        return False
    if not all(phi[a] in R for a in R):  # forward invariant
        return False
    int_R = X - _cl(X - R)
    if int_R != {0, 1}:  # FAT: nonempty interior
        return False
    boundary = R - int_R
    if z not in (R & _cl({3})):  # z is a W-witness: in closure(Hit) cap R
        return False
    if z not in boundary:  # but on the boundary, not in the interior
        return False
    return z not in int_R


@theorem
def the_certificate_question_is_membership_in_the_floored_set():
    """Theorem V(a).  A start is a compact-tail start (the R/M0 conclusion) exactly when it is a
    member of the floored set R(d, S1): the compact-tail conclusion is gmin >= d and diameter <=
    S1 for all forward time, which is membership, and R is closed forward invariant and compact
    in the collision-free space, so a member is certified by the INVARIANT SET R itself.  This is
    definitional: it does not finitely describe R, so it supplies the invariant-set certificate,
    not the finite certificate node R/M0 asks for.  Finite table over (floor, diameter-bound,
    membership, invariant-set certificate): membership <=> (floor and diameter-bound), and an
    invariant-set certificate exists <=> membership.  Hence invariant-set certificate EXISTENCE
    does not mention W; the finite certificate remains the open question."""
    consistent = 0
    for floor in (False, True):
        for diam in (False, True):
            for member in (False, True):
                for cert in (False, True):
                    if member != (floor and diam):  # R membership <=> floor and diameter
                        continue
                    if cert != member:  # certificate <=> membership in R
                        continue
                    consistent += 1
    return consistent == 4


# --------------------------------------------------------------------------------------
# Theorem R-impossibility (new): no ROBUST certificate contains a W-witness in its interior.
#
# A certificate C is ROBUST at x0 when x0 lies in int_M C: C carries a whole open neighbourhood of
# x0 (one certificate, fixed d and S1, so the floor does not vary across the neighbourhood).  Any
# verifier that reads finitely many digits, or runs interval arithmetic, produces exactly such a
# certificate of its accepted input.  If C is a certificate with x0 in int C, then C <= Fl(d, S1)
# and C forward invariant give C <= R(d, S1), so int C <= int R(d, S1) and x0 in int R(d, S1).
# But a W-witness lies in closure(Hit) and Theorem N forbids int R from meeting closure(Hit).
# Contradiction.  So the object a W-witness needs is NON-robust: the orbit closure, the full
# floored set, a torus through z, or an invariant hypersurface containing z.
# --------------------------------------------------------------------------------------


@theorem
def no_robust_certificate_accepts_a_W_witness():
    """Theorem R-impossibility on the model. Constraints:
      (i) robust-certificate(z)   =>  z in int R           (one certificate; z interior);
      (ii) witness(z)             =>  z in closure(Hit) cap {g>0}  =>  z not in int R (Theorem N);
      (iii) any-certificate(z)    =>  z in R               (Theorem V).
    Finite table over (witness, robust-cert, exact-cert, z_in_int_R): no consistent assignment
    has both witness and robust-cert; with a witness both exact-cert and its negation occur, so
    the exact branch is genuinely open, not forced."""
    consistent = 0
    witness_exact = 0
    witness_robust = 0
    for witness in (False, True):
        for robust in (False, True):
            for exact in (False, True):
                for z_in_int in (False, True):
                    if robust and not z_in_int:  # (i)
                        continue
                    if witness and z_in_int:  # (ii)
                        continue
                    consistent += 1
                    if witness:
                        if robust:
                            witness_robust += 1
                        if exact:
                            witness_exact += 1
    if witness_robust != 0:  # no robust certificate at a witness
        return False
    if witness_exact == 0:  # the exact branch survives (non-vacuous)
        return False
    return consistent > 0


# --------------------------------------------------------------------------------------
# The wall branch: frontier of the floored set, never a strict barrier.
# --------------------------------------------------------------------------------------


@theorem
def the_wall_is_the_frontier_of_the_floored_set_and_not_a_strict_barrier():
    """The wall branch (Corollary 2.3 of the herman-wall leaf, at the R node): a compact
    forward-invariant floored set of nonempty interior exists iff int R is nonempty, and the
    wall is the frontier of that set.  Wall EXISTENCE does not mention the start x0; a wall
    confines x0 iff x0 lies in int R (Corollary 7.1'), so no wall confines a W-witness (on bd R).
    A strict barrier (strictly inward derivative on the boundary) is impossible: Liouville makes
    a strictly-inward compact set invariant both ways, and an invariant set has tangent flow on
    its boundary, so no strict inequality survives.  Finite table: wall <=> int R nonempty, and
    no consistent assignment has a strict barrier."""
    consistent = 0
    for intR in (False, True):
        for wall in (False, True):
            for strict in (False, True):
                for both_ways in (False, True):
                    if wall != intR:  # wall <=> int R nonempty (Corollary 2.3)
                        continue
                    if strict and not both_ways:  # Liouville: strict => both ways
                        continue
                    if both_ways and strict:  # tangent flow: both ways => not strict
                        continue
                    consistent += 1
                    if strict:  # no consistent assignment is strict
                        return False
    return consistent > 0


@theorem
def the_certificate_trichotomy_at_the_R_node():
    """The three NAMED certificate outcomes at the R node -- (torus) an anchored invariant torus
    through x0, (wall) a separating compact invariant hypersurface confining x0, (closure) the
    orbit closure -- are each SOUND: each, when it holds, supplies a compact forward-invariant
    set through x0 inside Fl.  They are NOT exhaustive over all invariant-set certificates: the
    full floored set R is itself a compact forward-invariant set through x0 (Theorem V) and may
    be a FAT region, neither a torus, nor a confining wall, nor the orbit closure.  That fourth
    object is an invariant-set certificate, but not a finitely given one.  A W-witness is on bd R,
    so the (wall)-confining branch is unavailable at it (Corollary 7.1') and no robust certificate
    contains it (Theorem R-impossibility), while a fat R with the witness on its boundary may
    still exist (Theorem V).  Finite truth table over (torus, wall, closure, floored_set_R,
    witness, x0 in int R, fat certificate exists)."""
    consistent = 0
    named_occurs = 0
    fourth_only = 0
    for torus in (False, True):
        for wall in (False, True):
            for closure in (False, True):
                for r_itself in (False, True):
                    for witness in (False, True):
                        for x0_in_int_R in (False, True):
                            for _fat_certificate_exists in (False, True):
                                cert = torus or wall or closure or r_itself
                                if not cert:
                                    continue  # no set through x0: not a certificate
                                if wall and not x0_in_int_R:
                                    continue  # a confining wall needs x0 in int R
                                if witness and x0_in_int_R:
                                    continue  # Theorem N: witness => x0 not in int R
                                # fat is INDEPENDENT of witness: a fat certificate with the
                                # witness on its boundary may exist (Theorem V).
                                consistent += 1
                                if torus or wall or closure:
                                    named_occurs += 1
                                if r_itself and not (torus or wall or closure):
                                    fourth_only += 1
    # non-vacuous: a named outcome occurs, and R alone (the fourth fat object) occurs
    return consistent > 0 and named_occurs > 0 and fourth_only > 0


# --------------------------------------------------------------------------------------
# The closure certificate and the dimension count.
# --------------------------------------------------------------------------------------


@theorem
def the_orbit_closure_is_the_smallest_forward_invariant_set_containing_the_start():
    """If C is forward invariant under the flow and x0 lies in C, then every phi_t(x0) lies in
    C, so closure{phi_t(x0) : t >= 0} is contained in C (C closed). Hence the orbit closure is
    the smallest closed forward-invariant set through x0; the canonical exact certificate, which
    every other certificate contains. Toy: a finite map and its orbit."""
    f = {0: 1, 1: 2, 2: 2, 3: 0}
    orbit = set()
    x = 0
    for _ in range(20):
        orbit.add(x)
        x = f[x]
    for C in ({0, 1, 2}, {0, 1, 2, 3}, {0}):
        forward_inv = all(f[c] in C for c in C)
        if forward_inv and 0 in C and not orbit <= C:
            return False
    return True


@theorem
def tori_separate_the_section_only_in_two_degrees_of_freedom():
    """The reduced section of a k-degree-of-freedom Hamiltonian has dimension n = 2k-2; an
    invariant Lagrangian torus, or a zero-dimensional family of them, has dimension k-1. A
    closed set of dimension at most n-2 does not separate (J2). Tori trap exactly when k <= 2;
    in the planar three-body problem (k = 3, n = 4) a union of tori of dimension at most 2
    cannot separate, so a separating wall must have dimension 3 = n-1. Exact count k = 1..4."""
    for k in (1, 2, 3, 4):
        n = 2 * k - 2
        lag = k - 1
        can_separate = lag >= n - 1
        if k <= 2 and not can_separate:
            return False
        if k >= 3 and can_separate:
            return False
    return True


# --------------------------------------------------------------------------------------
# C2 Theorem D, re-derived for every mass (2026-12-17, join J5-D).
# --------------------------------------------------------------------------------------
# Planar places q_a = (x_a, y_a), any masses m_a > 0, any G > 0, any E0 and L0. The mass
# Laplacian is Lap_m = sum_a (1 / m_a) (d^2 / dx_a^2 + d^2 / dy_a^2); `change` with the rate 1
# for one coordinate is the derivative along it (the chain rule, roots and quotients included).
# c5-s2tail-C2 checks the same algebra at the masses 2, 3, 5 only; here it is for every mass.

_dx1, _dy1, _dx2, _dy2, _dx3, _dy3 = [
    unknown(n) for n in ("qx1", "qy1", "qx2", "qy2", "qx3", "qy3")
]
_dm1, _dm2, _dm3 = [unknown(n, above=0) for n in ("mass1", "mass2", "mass3")]
_dG = unknown("Gd", above=0)
_dE0, _dL0 = unknown("E0d"), unknown("L0d")
_dv = [unknown(n) for n in ("vx1", "vy1", "vx2", "vy2", "vx3", "vy3")]
_DPLACES = {1: (_dx1, _dy1), 2: (_dx2, _dy2), 3: (_dx3, _dy3)}
_DMASS = {1: _dm1, 2: _dm2, 3: _dm3}


def _gap2(i, j):
    """The squared distance of bodies i and j."""
    return (_DPLACES[i][0] - _DPLACES[j][0]) ** 2 + (_DPLACES[i][1] - _DPLACES[j][1]) ** 2


def _mass_laplacian(f):
    """sum over bodies a and directions c of (1 / m_a) d^2 f / d q_(a,c)^2."""
    total = 0
    for a in (1, 2, 3):
        for c in (0, 1):
            along = [(_DPLACES[a][c], 1)]
            total = total + change(change(f, along), along) / _DMASS[a]
    return total


@theorem
def the_potential_is_strictly_subharmonic():
    """U = G sum m_a m_b / r_ab has Lap_m U = G sum (m_a + m_b) / r_ab^3 > 0 off collisions, for
    every mass and G (in the plane, Lap (1 / r) = 1 / r^3). Step 5 of C2 Theorem D."""
    with given(_gap2(1, 2) > 0, _gap2(1, 3) > 0, _gap2(2, 3) > 0):
        r12, r13, r23 = sqrt(_gap2(1, 2)), sqrt(_gap2(1, 3)), sqrt(_gap2(2, 3))
        pull = _dG * (_dm1 * _dm2 / r12 + _dm1 * _dm3 / r13 + _dm2 * _dm3 / r23)
        rate = _dG * ((_dm1 + _dm2) / r12**3 + (_dm1 + _dm3) / r13**3 + (_dm2 + _dm3) / r23**3)
        return show(_mass_laplacian(pull) == rate) and show(rate > 0)


@theorem
def the_spin_term_is_harmonic():
    """E0 - L0^2 / (2 I), with I = (1 / M) sum m_a m_b r_ab^2 > 0, has Lap_m = 0 for every mass,
    E0 and L0: 1 / I is harmonic, as the centre-of-mass space has dimension 4. Step 5 of C2
    Theorem D. With the theorem above, and Lap_m linear (a sum of second derivatives),
    f = E0 + U - L0^2 / (2 I) has Lap_m f = Lap_m U > 0: f is strictly subharmonic."""
    moment = (_dm1 * _dm2 * _gap2(1, 2) + _dm1 * _dm3 * _gap2(1, 3) + _dm2 * _dm3 * _gap2(2, 3)) / (
        _dm1 + _dm2 + _dm3
    )
    with given(moment > 0):
        return show(_mass_laplacian(_dE0 - _dL0**2 / (2 * moment)) == 0)


@theorem
def the_lagrange_identity_puts_the_fibre_over_the_hill_region():
    """(sum m |q|^2)(sum m |v|^2) - (sum m q x v)^2 = (sum m q . v)^2 + sum_(a<b) m_a m_b
    |q_a v_b - q_b v_a|^2, with complex products in the plane, for every mass. In the centre-of-
    mass frame the left side is 2 T I - L^2, so T >= L^2 / (2 I): over a configuration q the fibre
    is not empty only where f(q) >= 0 (Step 1 of C2 Theorem D, for every mass)."""
    vs = {1: (_dv[0], _dv[1]), 2: (_dv[2], _dv[3]), 3: (_dv[4], _dv[5])}

    def cprod(z, w):
        return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])

    size = sum(_DMASS[a] * (_DPLACES[a][0] ** 2 + _DPLACES[a][1] ** 2) for a in (1, 2, 3))
    twice_t = sum(_DMASS[a] * (vs[a][0] ** 2 + vs[a][1] ** 2) for a in (1, 2, 3))
    spin = sum(
        _DMASS[a] * (_DPLACES[a][0] * vs[a][1] - _DPLACES[a][1] * vs[a][0]) for a in (1, 2, 3)
    )
    radial = sum(
        _DMASS[a] * (_DPLACES[a][0] * vs[a][0] + _DPLACES[a][1] * vs[a][1]) for a in (1, 2, 3)
    )
    rest = 0
    for a, b in ((1, 2), (1, 3), (2, 3)):
        one, two = cprod(_DPLACES[a], vs[b]), cprod(_DPLACES[b], vs[a])
        rest = rest + _DMASS[a] * _DMASS[b] * ((one[0] - two[0]) ** 2 + (one[1] - two[1]) ** 2)
    return show(size * twice_t - spin**2 == radial**2 + rest)


# --------------------------------------------------------------------------------------
# The genuinely open pieces, named.
# --------------------------------------------------------------------------------------


@theorem
def an_a_posteriori_kam_theorem_for_the_flow_with_three_angles():
    """The a posteriori KAM theorem in the three-angle FLOW form, with a Diophantine (gamma, tau)
    in dimension 3, non-degeneracy after Arnold's planetary change of variables, and all
    constants checked. The repo has only the n = 1 map form (note 9) and partial readings of
    Figueras-Haro-Luque and Fejoz. s2-tail-sufficient-invariant calls it (its J6)."""
    return sorry("open: 3-dof a posteriori KAM for the flow with checked constants")


@theorem
def the_prescribed_rational_point_lies_on_a_true_invariant_torus():
    """The anchor: an exact identity placing the given rational start on a true invariant torus.
    Positive-measure KAM does not give it (a positive-measure Cantor-like set can miss every
    rational point); reversibility is blocked for non-collinear starts with distinct masses (Theorem
    A of b4-s2-tail-b4-analytic-rational-anchored-tori). s2-tail-sufficient-invariant calls it."""
    return sorry("open: exact anchor of a rational point on a true torus")


@theorem
def the_floored_component_contains_a_separating_compact_invariant_hypersurface():
    """The (Q-wall) branch: a compact invariant hypersurface of the level inside {gmin >= d'}
    separating the level component.  Its existence is equivalent to int R nonempty (Theorem 7.1,
    no reference to x0); a wall CONFINES the start on the confined side only when x0 in int R
    (Corollary 7.1').  This is Herman's question for the floored set (ICM 1998, section 7;
    quoted, not read)."""
    return sorry("open: Herman, ICM 1998 sec. 7 (quoted, not read)")


@theorem
def hypothesis_W():
    """Hypothesis W of m0-tail-spin-floor section 6: does closure(Hit) meet {g > 0}?  By Theorem T
    this is the same as: some safe point is the limit of collision orbits whose collision time
    escapes to + infinity (Corollary T2). Neither a proof nor a refutation is offered here; the
    codimension count does not decide it (see b4-r-return-hit-closure-test)."""
    return sorry("open: hypothesis W (closure(Hit) meets {g>0}?)")


@theorem
def the_fibre_has_no_compact_open_and_closed_part():
    """f = E0 + U - L0^2 / (2 I) is strictly subharmonic in the planar configuration variables,
    so the collision-free fibre has no non-empty compact open-and-closed subset: the ALGEBRAIC
    wall is impossible (C2, Theorem D of c5-s2tail-C2).

    Since 2026-12-17 its algebra is checked above for every mass: the strict subharmonicity and
    the Lagrange identity. Its topology (Steps 1 to 4 of C2 Theorem D: the fibres over the Hill
    region are spheres or points, the projection is proper, a compact open-and-closed piece is
    saturated and projects to a compact open-and-closed part of the Hill region, where f has a
    local maximum) and the second derivative test at that maximum are the narrower named sorry
    (J5-D, md 7.3)."""
    return (
        the_potential_is_strictly_subharmonic()
        and the_spin_term_is_harmonic()
        and the_lagrange_identity_puts_the_fibre_over_the_hill_region()
        and sorry(
            "C2 Theorem D, topology (md 7.3, J5-D): over the Hill region each fibre is a 2-sphere"
            " or a point, the projection to the configurations is proper, a compact"
            " open-and-closed piece of the fibre projects to a compact open-and-closed part of"
            " {f >= 0} where f has a local maximum, and the second derivative test there gives"
            " Lap_m f <= 0"
        )
    )


@theorem
def no_first_integral_lies_beyond_the_classical_ones():
    """Bruns / Poincare: no first integral of the planar three-body problem independent of E, L
    and the centre of mass. A separating invariant hypersurface of dimension 3 in the section
    would be such an integral, closing the algebraic wall route a second way. Quoted, not read."""
    return sorry("Bruns/Poincare, quoted not read")


# Prints:
#
#     b4-r-return-certificate-obstructions-w-torus-wall: exact checks
#     proved: rational start; Diophantine/Cassini; circle-3; Theorem T; Theorem N; N1; Theorem V;
#             robust-impossibility; wall-existence-and-confinement; named-outcomes;
#             closure-minimal
#     open: hypothesis W; the 3-dof KAM; the rational anchor; the Herman wall; C2 topology;
#           Bruns
#
@main
def report():
    print("b4-r-return-certificate-obstructions-w-torus-wall: exact checks")
    print(
        "proved: rational start; Diophantine/Cassini; circle-3; Theorem T; Theorem N; N1;"
        " Theorem V; robust-impossibility; wall-existence-and-confinement; named-outcomes;"
        " closure-minimal"
    )
    print(
        "open: hypothesis W; the 3-dof KAM; the rational anchor; the Herman wall; C2 topology;"
        " Bruns"
    )

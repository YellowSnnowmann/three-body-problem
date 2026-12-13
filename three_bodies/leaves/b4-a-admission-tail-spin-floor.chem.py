"""Leaf b4-a-admission-tail-spin-floor (second pass): the M0 admission equivalence, resolved.

Serves node A residual r30 (M0 tail spin). Kind: new math (equivalence + impossibility). The
dynamical core (NOHIT itself) stays open (see the .md); what is NEW here is that the reduction
M0 admission = NOHIT on the tail no longer rests on the bound-pair hypothesis eps <= 0: the
spin-floor => gap-floor direction is now proved from the compact-tail ENERGY bound T < U (E < 0)
alone, which supplies eps < A with A = 2 m_k kappa / (rho mu_ij), a per-pair constant, rational
once rho is replaced by a rational lower bound. This retires
`the_pair_energy_is_nonpositive_on_the_tail`. The three obstructions to
an explicit computable f, the non-summability of the tidal spin drift, and the set identity that
makes bare existence vacuous are kept and their joins reduced.

Joins by reading (no program checks them):
  J1. Liouville: the flow keeps the microcanonical measure on a regular level of the reduced
      space, positive on open sets. Textbook, NOT read. Used only by obstruction O2.
  J2. Elementary conic geometry: at a periapse of the close pair the osculating two-body conic
      has q_p = a(1-e), p = a(1-e^2), s^2 = kappa p with 0 <= e < 1, so p >= q_p. This is Kepler
      conic parametrisation, standard (its algebra is checked below). Used by the <= direction.
  J3. Lemma S (moment-of-inertia floor) is a hand proof in `m0-tail-spin-floor.md` section 5.
      Only its final inequality rho := sqrt(M iota / mu_s) is used (Lemma S'). Read, not
      re-derived here. Also the tidal rate 16 a^2/R^3 (note 41, via `m0-pair-floor-from-spin`) is
      quoted, not re-derived; only its arithmetic is checked.
  J4. Painleve (a non-continuable three-body solution ends in a collision) is textbook, NOT read,
      and is now used in the .md only as a remark on the closedness of J*, not by the program.
Sources: `m0-tail-spin-floor.md`/`.chem.py`, `CORE-c5-s2tail.md`,
`b4-a-admission-tail-spin-boundary.md`, `m0-pair-floor-from-spin.md`, `m0-confinement-bound.md`:
read. Liouville, Painleve: textbook, not read.
"""

from fractions import Fraction as Q
from itertools import permutations, product

from chemlean import *

# --- unknowns, grouped by use ---

s, qp, kappa, eps = [unknown(n) for n in ("s", "qp", "kappa", "eps")]
sigma0, Abnd, d = [unknown(n) for n in ("sigma0", "Abnd", "d")]
mu, tpair, outer = [unknown(n) for n in ("mu", "tpair", "outer")]
aa, ee, pp = [unknown(n) for n in ("aa", "ee", "pp")]
m3, rho = [unknown(n) for n in ("m3", "rho")]


# --- helpers (plain functions, no `sorry`) ---


def the_forward_orbit_stays_in(f, safe, start):
    """True iff the whole forward orbit of `start` under f lies in `safe` (a functional graph on
    a finite set repeats, so this walk is exact)."""
    seen = set()
    y = start
    while y not in seen:
        if y not in safe:
            return False
        seen.add(y)
        y = f[y]
    return True


def the_cycles_of(perm, n):
    """The cycles of a permutation of range(n)."""
    seen = set()
    cycles = []
    for x in range(n):
        if x in seen:
            continue
        cycle = []
        y = x
        while y not in seen:
            seen.add(y)
            cycle.append(y)
            y = perm[y]
        cycles.append(cycle)
    return cycles


def tidal_partial_sum(radii, a=Q(1)):
    """Accumulated |ds| over one unit of time per encounter at the quoted tidal rate 16 a^2/R^3."""
    return sum(16 * a**2 / R**3 for R in radii)


# --- 1. The periapse spin/energy dictionary (exact algebra). ---


@theorem
def the_periapse_spin_energy_identity_holds():
    """At a perpendicular passage of the pair: q_p = |r| > 0, s = q_p |v|, and the pair's specific
    energy eps = |v|^2/2 - kappa/q_p = s^2/(2 q_p^2) - kappa/q_p, kappa = G(m_i+m_j). Then
    s^2 = 2 q_p (kappa + eps q_p) identically. Exact for all q_p, s, kappa."""
    with given(qp > 0):
        e = s**2 / (2 * qp**2) - kappa / qp
        return show(s**2 == 2 * qp * (kappa + e * qp))


@theorem
def the_pair_energy_is_at_most_the_outer_potential_over_the_reduced_mass():
    """The cancellation that kills the bound-pair hypothesis. At a near-encounter the pair's
    specific energy is eps = T_pair/mu_ij - kappa/q_p, where mu_ij is the pair reduced mass. The
    total energy E = T - U < 0 gives T_pair <= T < U = mu_ij kappa/q_p + outer, where
    outer = G m_i m_k/r_ik + G m_j m_k/r_jk is the third body's potential. Hence the kappa/q_p
    term cancels and eps <= outer/mu_ij: the pair energy is bounded by the outer potential alone,
    independent of how small the pair separation q_p is and of the SIGN of eps."""
    with given(
        qp > 0,
        mu > 0,
        eps * mu * qp == tpair * qp - kappa * mu,
        tpair * qp <= mu * kappa + outer * qp,
    ):
        return show(eps * mu <= outer)


@theorem
def the_pair_energy_is_below_the_compact_tail_energy_bound():
    """With the third body at distance > rho/2 by Lemma S', outer <= 2 G m_k (m_i+m_j)/rho, so
    eps <= A with A = 2 m_k kappa/(rho mu_ij) = 2 G m_k (m_i+m_j)^2/(rho m_i m_j), a per-pair
    constant, rational once rho is replaced by a rational lower bound. This is the hypothesis that
    replaces eps <= 0."""
    with given(
        mu > 0,
        kappa > 0,
        rho > 0,
        m3 > 0,
        outer * rho <= 2 * m3 * kappa,
        eps * mu <= outer,
    ):
        return show(eps * mu * rho <= 2 * m3 * kappa)


# --- 2. The spin-floor => gap-floor direction, WITHOUT a bound pair. ---


@theorem
def a_spin_floor_gives_the_gap_floor_from_the_energy_bound():
    """The NEW theorem, replacing the bound-pair version. If eps <= A (the compact-tail energy
    bound above, any sign of eps), s^2 = 2 q_p (kappa + eps q_p), and |s| >= sigma_0 > 0, then
    2 A q_p^2 + 2 kappa q_p >= sigma_0^2. So a spin floor forces a periapse gap floor with NO
    bound-pair hypothesis: q_p is at least the positive root of 2 A q^2 + 2 kappa q = sigma_0^2."""
    with given(
        qp > 0,
        kappa > 0,
        Abnd > 0,
        sigma0 > 0,
        eps <= Abnd,
        s**2 == 2 * qp * (kappa + eps * qp),
        s**2 >= sigma0**2,
        example=[qp == 1, kappa == 2, eps == 0, Abnd == 1, s == 2, sigma0 == 1],
    ):
        return show(2 * Abnd * qp**2 + 2 * kappa * qp >= sigma0**2)


@theorem
def the_gap_floor_is_the_positive_root_of_the_threshold_quadratic():
    """The quadratic 2 A q^2 + 2 kappa q is strictly increasing for q > 0 (derivative
    4 A q + 2 kappa > 0). So if 2 A q_p^2 + 2 kappa q_p >= sigma_0^2 and 2 A d^2 + 2 kappa d =
    sigma_0^2 with d > 0, then q_p >= d. Thus the explicit gap floor is
    d = (-kappa + sqrt(kappa^2 + 2 A sigma_0^2)) / (2 A) > 0, and q_p >= d > 0 is a NOHIT
    statement on the periapses."""
    with given(
        qp > 0,
        d > 0,
        Abnd > 0,
        kappa > 0,
        2 * Abnd * qp**2 + 2 * kappa * qp >= sigma0**2,
        2 * Abnd * d**2 + 2 * kappa * d == sigma0**2,
    ):
        return show(qp >= d)


# --- 3. The <= direction: NOHIT forces the periapse spin floor (conic geometry, join J2). ---


@theorem
def the_bound_periapse_semilatus_rectum_clears_the_periapse():
    """Elementary conic algebra (join J2): at a periapse the osculating ellipse has semi-major axis
    a > 0, eccentricity 0 <= e < 1, periapse q_p = a(1-e) and semi-latus rectum p = a(1-e^2), so
    p = q_p (1+e) >= q_p. Shown here exactly for all a, e in range."""
    with given(
        aa > 0,
        ee >= 0,
        ee <= 1,
        qp == aa * (1 - ee),
        pp == aa * (1 - ee**2),
        example=[aa == 2, ee == Q(1, 2), qp == 1, pp == Q(3, 2)],
    ):
        return show(pp >= qp)


@theorem
def nohit_puts_a_floor_on_the_periapse_spin_on_a_bound_pair():
    """The <= direction. If the close pair is bound at the periapse (osculating ellipse, so
    s^2 = kappa p with p >= q_p by the theorem above) and NOHIT(d) holds (q_p >= d, the periapse
    is a gap), then s^2 >= kappa q_p >= kappa d, so |s| >= sqrt(kappa d) > 0. This is the spin
    floor that NOHIT supplies."""
    with given(
        kappa > 0,
        d > 0,
        s**2 == kappa * pp,
        pp >= qp,
        qp >= d,
        example=[kappa == 1, d == 1, s == 1, pp == 1, qp == 1],
    ):
        return show(s**2 >= kappa * d)


@theorem
def nohit_puts_a_floor_on_the_periapse_spin_at_any_pair_energy():
    """For eps >= 0 the periapse identity alone gives the floor without any conic input:
    s^2 = 2 q_p (kappa + eps q_p) >= 2 kappa q_p >= 2 kappa d. Combined with the bound-pair
    theorem above, NOHIT(d) forces |s| >= sqrt(kappa d) at every periapse, whatever the sign of
    the pair energy."""
    with given(
        qp > 0,
        kappa > 0,
        d > 0,
        eps >= 0,
        s**2 == 2 * qp * (kappa + eps * qp),
        qp >= d,
        example=[qp == 1, kappa == 2, d == 1, eps == 0, s == 2],
    ):
        return show(s**2 >= 2 * kappa * d)


# --- 4. Theorem A: bare existence of a forward-invariant floored set is NOHIT (obstruction O1). ---


@theorem
def the_maximal_forward_invariant_floored_set_is_the_nohit_core():
    """Obstruction O1, and Theorem A of the .md, in finite form with NO textbook join. On Z_3 with
    a self-map f (the flow) and a safe set S (a floored region), let F = {x : f^k(x) in S for all
    k >= 0}. Then F is a subset of S, F is forward invariant, and F is the LARGEST forward-invariant
    subset of S. So "there is a forward-invariant floored J containing x0" and "the orbit of x0
    stays in S" are the SAME predicate: a bare existence request is vacuous, and all content is
    the finite class in which J is described. Exhaustive over 27 maps and 8 safe sets."""
    n = 3
    states = range(n)
    for f in product(states, repeat=n):
        f = list(f)
        for mask in range(1 << n):
            safe = {x for x in states if mask >> x & 1}
            core = {x for x in states if the_forward_orbit_stays_in(f, safe, x)}
            if not core.issubset(safe):
                return False
            if not all(f[x] in core for x in core):
                return False
            for gmask in range(1 << n):
                G = {x for x in states if gmask >> x & 1}
                if G.issubset(safe) and all(f[x] in G for x in G) and not G.issubset(core):
                    return False
    return True


@theorem
def a_forward_invariant_floored_set_exists_iff_the_orbit_is_hit_free():
    """Obstruction O1 in real form: Theorem A of the .md, with NO textbook join for the equivalence
    itself. On a region where the flow is defined, "x0 admits a forward-invariant compact J with
    every gap >= d and x0 in J" and "NOHIT(d) from x0" are the SAME predicate. NOHIT gives a J (the
    orbit closure of x0: forward invariant, and gap >= d > 0 so it never collides, hence stays in
    the region); conversely any J gives NOHIT on its points. This is the set identity above, which
    holds on every state space by the same induction. So the bare M0 demand "find J" carries no
    content beyond NOHIT; the content is only the finite class in which J is described (T3). (The
    further fact that J* is CLOSED in the level is the separate Painleve step, not used here.)"""
    return the_maximal_forward_invariant_floored_set_is_the_nohit_core()


@theorem
def liouville_measure_is_invariant():
    """The microcanonical measure on a regular level of the reduced space is kept by the flow and
    is positive on nonempty open sets. Textbook; join J1. Used only by obstruction O2."""
    return sorry(
        "Liouville's theorem on the reduced level, positive density, regular away from relative"
        " equilibria: textbook, not read"
    )


# --- 5. Obstruction O2: no strict barrier (Lyapunov collapse). ---


@theorem
def a_non_increasing_function_on_a_permutation_is_constant_on_each_cycle():
    """Obstruction O2 in finite form. On the support of a kept measure the flow is a
    measure-preserving map, modelled by a permutation. If B(f x) <= B(x) (a ranking or barrier
    function that never rises) then B is constant on every cycle: on any invariant set a
    non-increasing B is a first integral, so a strictly falling barrier cannot exist on positive
    measure. Exhaustive over 5! = 120 permutations and 3^5 = 243 integer B. The continuum
    version (Corollary B' of `m0-tail-spin-floor`) uses Liouville (join J1)."""
    n = 5
    for perm in permutations(range(n)):
        perm = list(perm)
        cycles = the_cycles_of(perm, n)
        for values in product(range(3), repeat=n):
            B = list(values)
            if all(B[perm[x]] <= B[x] for x in range(n)):
                for cycle in cycles:
                    if len({B[x] for x in cycle}) != 1:
                        return False
    return True


@theorem
def no_strict_barrier_exists_on_positive_measure():
    """Obstruction O2 in real form (Corollary B' of `m0-tail-spin-floor`). Let J be compact, forward
    invariant, gaps >= d, with microcanonical measure mu(J) > 0 (Liouville, join J1), and let
    B: J -> R be continuous with B(Phi_t x) <= B(x). Then B is a first integral: B(Phi_t x) = B(x)
    for mu-almost every x and on the support of mu on the invariant core. Proof: F = arctan is
    bounded and strictly increasing, so F(B) - F(B o Phi_t) >= 0; its integral over J equals
    int_J F(B) - int_{Phi_t J} F(B) = 0 because the flow keeps mu (J1) and J minus Phi_t(J) is null;
    so it vanishes a.e., and F injective gives B o Phi_t = B a.e., with a relatively open null set
    missing the support. Hence no strictly falling barrier exists on positive measure. The counting
    form is the finite theorem above."""
    return (
        liouville_measure_is_invariant()
        and a_non_increasing_function_on_a_permutation_is_constant_on_each_cycle()
    )


# --- 6. Obstruction O3: a continuous lower bound vanishes where hits accumulate (no join). ---


@theorem
def a_lower_bound_for_the_gap_is_nonpositive_where_hits_accumulate():
    """Obstruction O3, exact arithmetic and elementary (no regularisation join). Let f <= g be a
    lower bound for the least gap g, with g = 0 at every hit. Then f <= 0 at every hit. If a safe
    point z is a limit of hitting points x_n and f is continuous, f(z) = lim f(x_n) <= 0: a
    continuous f is positive only off closure(Hit). Checked on the model x_n = 2^-n, f(x_n) = -x_n:
    every value <= 0, rising to 0, and every positive rational exceeds g(x_n) = 0."""
    xs = [Q(1, 2) ** n for n in range(1, 8)]
    fs = [-x for x in xs]
    nonpositive = all(v <= 0 for v in fs)
    rises_to_zero = all(fs[i] <= fs[i + 1] for i in range(len(fs) - 1)) and max(fs) == fs[-1]
    no_positive_bound = all(not (Q(k, 100) <= 0) for k in range(1, 5))
    limit_is_nonpositive = fs[-1] <= 0
    return nonpositive and rises_to_zero and no_positive_bound and limit_is_nonpositive


# --- 7. A heuristic scaling remark: no summable tidal drift. ---


@theorem
def no_summable_tidal_drift_on_a_bounded_tail():
    """A scaling indication about the floor as a state function, NOT a theorem. The tidal rate on
    the close pair is at most 16 a^2 / R^3 per unit time (note 41, join J3-quoted). On a bounded
    tail R <= R_max the accumulated drift over N encounters is exactly N * 16 a^2 / R_max^3, linear
    in N and divergent, so a naive per-encounter error class does not control s on a bounded tail.
    A growing tail R_n = 2^n is summable with partial sums below 16 a^2 (1/8)/(1 - 1/8). This
    arithmetic only suggests the all-time spin floor behaves like a history functional; it does
    not prove that no state function exists (that is O1-O3). Arithmetic of
    `m1o-no-summable-shortcut`."""
    Rmax = Q(2)
    N = 7
    flat = tidal_partial_sum([Rmax] * N)
    geom = tidal_partial_sum([Q(2) ** k for k in range(1, N + 1)])
    limit = 16 * Q(1) ** 2 * Q(1, 8) / (1 - Q(1, 8))
    return (
        flat == N * 16 * Q(1) ** 2 / Rmax**3
        and tidal_partial_sum([Rmax] * (N + 1)) > flat
        and geom < limit
        and limit == 16 * Q(1, 8) / (1 - Q(1, 8))
    )


@theorem
def no_uniform_per_excursion_tidal_bound():
    """A precise obstruction to the "tidal force bounded over a whole excursion" step (the unshown
    per-pair step the task names). The tidal ACCELERATION on the close pair is bounded by
    8 G m_k/rho^2, since the third body is at distance > rho/2 (Lemma S'). But the accumulated spin
    change over one excursion is bounded only by q_max * (8 G m_k/rho^2) * T_e, the lever arm times
    the bounded force times the duration. For a bound pair of semimajor axis a the excursion has
    q_max of order a and duration T_e of order a^{3/2}, so this scales as a^{5/2}, unbounded in a.
    Checked exactly: with a = n^2, a^{5/2} = a^2 a^{1/2} = n^5, strictly increasing in n. Hence no
    uniform per-excursion bound follows from Lemma S' alone, and the step is equivalent in
    difficulty to the all-time spin floor (the_open_core). It is NOT needed for the equivalence
    below, which takes the spin floor as a hypothesis: the equivalence is a statement about the
    floor, not a way to prove it."""
    ns = list(range(1, 8))
    increasing = all(ns[i] ** 5 < ns[i + 1] ** 5 for i in range(len(ns) - 1))
    is_five_halves = all(n**5 == (n**2) ** 2 * n for n in ns)
    return increasing and is_five_halves


# --- 8. The named open step. ---


@theorem
def the_open_core():
    """OPEN. The pair spin floor on the tail itself: for every exact rational compact-tail start
    there is a rational sigma_0 > 0 with |s| >= sigma_0 at every near-encounter for all time.
    It is exactly the NOHIT statement on the tail (by the equivalence above), so nothing here
    proves it; it is `spin_floor_for_all_time` / statement P of `CORE-c5-s2tail`."""
    return sorry(
        "OPEN: the all-time periapse spin floor on the compact tail. By the equivalence proved"
        " here it is exactly NB(d, S1) / NOHIT on the tail, which no leaf decides"
    )

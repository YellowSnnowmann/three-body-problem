"""b4-m1-margin-a4-no-open-certificate-on-m1: no open certificate on M1 outside H.

Group `m1-margin`, node M1 outside H. Covers inventory residual **m1-margin-r9** ("X not a
limit of int(B)", B-NONH-AUDIT.md section 6). Supersedes the r9 status of
`b4-m1-margin-negative-04`; joins `c1-c5` (stable set) and `c1-a4` (scaling). It edits no old
leaf.

What is established, in three parts.

  A. Stable set near the GMPS horseshoe X (conditional on J-SEC, J-WIN, J-LS+):
     int(B) misses cl(W^s(X)). This is c1-c5 Theorem 7 / negative-04 Theorem 2, gone over here.
     It shows no open certificate accepts a point of cl(W^s(X)). J-WIN and J-LS+ are now READ
     from GMPS (arXiv:2207.14351) Theorem 6.1, Proposition 6.4 and the symbol/proximity passage
     at the end of section 6; J-SEC stays textbook (b4-m1-margin-a5). It does NOT decide the
     neighbourhood statement X cap cl(int B) = empty (the open residual r9), which is strictly
     stronger.

  B. Tangency class T_d (unconditional, modulo the Newton flow scaling law): the scaling
     s_lam(q, v) = (lam q, lam^(-1/2) v) gives mu(s_lam x) = lam mu(x). At any x in T_d,
     lam < 1 is HIT and lam > 1 is B_strict with floor lam d, so no open test is sound for
     HIT, NOHIT, B_strict or T_d at x, and int(T_d) is empty. No derivative hypothesis.

  C. NEW, the precise obstruction. Conditional on the read join J-OFF and on a finite caricature,
     the residual r9 (X cap cl(int B) = empty) is NOT a consequence of the data H1 and H2
     constrain (hence not of the window structure J-WIN and J-LS+ name). GMPS's hypotheses H1, H2
     (verified for the return map in Theorem 6.3) constrain the return map F only on the strip
     set union_n V_n, where it maps strips to strips; they say nothing about where a point of
     the section goes when it leaves the strips. Two finite models of the same constrained data
     (same horseshoe point, same far bounded region) give r9 and its negation:
     in ESC the non-returning point escapes and r9 holds; in TRAP it is trapped in a bounded
     region accumulating on X and r9 fails. The caricature has no strips and no full shift, so it
     realises H1/H2 only vacuously; the non-implication is conditional, and closing r9 needs a
     genuinely new dynamical input (the off-window/parabolic behaviour), not more symbolic
     dynamics.

What the program checks, exactly and finitely (no float, all Fractions):
  1. Scaling algebra: the force is homogeneous of degree -2 (1D, unequal masses); the scaling
     maps form a group; the chain-rule exponents; gaps and the min gap scale by lam.
  2. The mu-scaling dichotomy on exact gap records: lam < 1 below d, lam > 1 above d.
  3. A finite model of "no open test at T_d".
  4. Point-set logic on every topology of 4 points (open certificate iff interior; open set
     missing A misses cl(A); the neighbourhood statement; an open map keeps the interior of a
     forward-invariant set) and a finite model of the point-set gap.
  5. NEW: the obstruction model. A 4-point topology; two finite return maps that agree off one
     cell; r9 holds for one and fails for the other.
  6. Every cylinder of sequences holds an unbounded sequence (the t_k = k step of Theorem A).
  7. Geometry: the diameter is at least half the outer Jacobi distance.

Everything dynamical is a named `sorry` or a read join, listed by `--sorries`.
"""

from fractions import Fraction as Q
from itertools import combinations, product

from chemlean import *

_M = [Q(1), Q(2), Q(3)]  # exact rational masses; G = 1


# --- 1. The scaling algebra -------------------------------------------------------------------


def _accel_1d(q, m):
    """Newton acceleration for three bodies on a line, G = 1. Rational gaps keep this exact."""
    out = []
    for i in range(3):
        a = Q(0)
        for j in range(3):
            if j != i:
                r = q[j] - q[i]
                a += m[j] * r / (abs(r) ** 3)
        out.append(a)
    return out


@theorem
def the_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q) for exact rational lams and several rational starts, unequal masses.
    This is the algebraic core of the flow scaling law. (Same check as c1-a4.)"""
    ok = True
    for q in [[Q(0), Q(1), Q(3)], [Q(-2), Q(1, 2), Q(5, 3)], [Q(1), Q(-4), Q(7, 5)]]:
        a0 = _accel_1d(q, _M)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
            al = _accel_1d([lam * x for x in q], _M)
            ok &= all(al[i] == a0[i] / (lam * lam) for i in range(3))
    return ok


@theorem
def the_scaling_maps_form_a_group():
    """Write the scale by mu^2 with mu rational, so velocities stay rational:
    s_{mu^2}(q, v) = (mu^2 q, v / mu). Then s_{mu^2} o s_{nu^2} = s_{(mu nu)^2} and s_1 = id,
    on positions and velocities. (Only squared lams keep rational velocities, as in c1-a4.)"""
    ok = True
    for mu in [Q(1, 2), Q(9, 10), Q(2), Q(3, 2)]:
        for nu in [Q(1, 3), Q(7, 10), Q(5, 4)]:
            for q in [Q(1), Q(-2), Q(7, 3)]:
                for v in [Q(1, 5), Q(-3, 2)]:
                    q1, v1 = nu * nu * q, v / nu  # apply s_{nu^2}
                    q2, v2 = mu * mu * q1, v1 / mu  # then s_{mu^2}
                    q12, v12 = (mu * nu) ** 2 * q, v / (mu * nu)  # s_{(mu nu)^2}
                    ok &= q2 == q12 and v2 == v12
    for q in [Q(1), Q(-2), Q(7, 3)]:
        for v in [Q(1, 5), Q(-3, 2)]:
            ok &= Q(1) ** 2 * q == q and v / Q(1) == v
    return ok


@theorem
def the_chain_rule_exponents_are_exact():
    """y(t) = lam q(lam^(-3/2) t) has y' = lam^(-1/2) q' and y'' = lam^(-2) q''. With lam = mu^2:
    lam^(-3/2) = mu^(-3), and lam * mu^(-3) = mu^(-1) = lam^(-1/2), while mu^(-1) * mu^(-3) =
    mu^(-4) = lam^(-2). The two derivatives and the 'y(0) = lam q(0), y'(0) = lam^(-1/2) v(0)'
    start relation are the whole chain rule."""
    ok = True
    for mu in [Q(1, 2), Q(9, 10), Q(2), Q(3, 2)]:
        lam = mu * mu
        ok &= lam * (1 / mu**3) == 1 / mu  # y' coefficient lam^(-1/2)
        ok &= (1 / mu) * (1 / mu**3) == 1 / (mu**4)  # y'' coefficient lam^(-2)
        ok &= 1 / (mu**4) == 1 / (lam * lam)
    return ok


@theorem
def gaps_scale_linearly():
    """|lam q_i - lam q_j| = lam |q_i - q_j| for lam > 0, exact on rational data."""
    ok = True
    for mu in [Q(1, 2), Q(9, 10), Q(2), Q(3, 2)]:
        lam = mu * mu
        q = [Q(1), Q(-2), Q(7, 3)]
        for i in range(3):
            for j in range(3):
                if i != j:
                    ok &= abs(lam * q[i] - lam * q[j]) == lam * abs(q[i] - q[j])
    return ok


@theorem
def the_minimum_gap_scales():
    """min(lam g) over a finite gap record = lam min(g) for lam > 0. This is the step
    mu(s_lam x) = lam mu(x) at the level of a finite stand-in for the gap record."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 100), d + 2]
    ok = min(gaps) == d
    for mu in [Q(1, 2), Q(9, 10), Q(11, 10), Q(2), Q(3, 2)]:
        lam = mu * mu
        ok &= min(lam * g for g in gaps) == lam * d
    return ok


@theorem
def the_tangency_dichotomy():
    """At x in T_d (mu(x) = d > 0): every lam < 1 gives mu(s_lam x) = lam d < d (HIT); every
    lam > 1 gives mu = lam d > d (B_strict floor). Checked for lams that keep velocities rational
    (squares of rationals), on both sides of 1, approaching 1: |lam - 1| < 3/2^k."""
    d = Q(7, 5)
    ok = True
    for k in range(1, 13):
        mu_lo = 1 - Q(1, 2**k + 1)
        mu_hi = 1 + Q(1, 2**k)
        lo = mu_lo**2
        hi = mu_hi**2
        ok &= lo < 1 and lo * d < d
        ok &= hi > 1 and hi * d > d
        ok &= abs(lo - 1) < Q(2, 2**k) and abs(hi - 1) < Q(3, 2**k)
    return ok


# --- 2. A finite model of "no open test at T_d" -----------------------------------------------


def _fate(lam):
    """The full-start-space fate along the scaling curve through a point of T_d."""
    if lam < 1:
        return "HIT"
    if lam == 1:
        return "Td"
    return "Bstrict"


@theorem
def every_open_interval_around_one_holds_both_fates():
    """Model the scaling curve by the real lam-axis. The fate is HIT for lam < 1, T_d at lam = 1,
    B_strict for lam > 1. Every open interval (a, b) with a < 1 < b contains a rational below 1
    (lo = (a+1)/2) and one above 1 (hi = (1+b)/2). So no interval around the T_d point is
    one-sided. Checked for exact a = 1 - 2^-k and b = 1 + 3/2^k."""
    ok = True
    for k in range(1, 13):
        a = 1 - Q(1, 2**k)
        b = 1 + Q(3, 2**k)
        lo = (a + 1) / 2
        hi = (1 + b) / 2
        ok &= a < lo < 1 < hi < b
        ok &= _fate(lo) == "HIT" and _fate(hi) == "Bstrict" and _fate(1) == "Td"
    return ok


@theorem
def no_open_interval_around_td_is_sound_for_any_of_the_four_predicates():
    """An open set containing lam = 1 is a union of open intervals, so it contains an interval
    (a, b) with a < 1 < b, hence a point lo < 1 and a point hi > 1. Then:
    its HIT points exclude it from sound-for-NOHIT and from sound-for-B_strict; its B_strict point
    excludes it from sound-for-HIT and from sound-for-T_d; its T_d point excludes it from HIT and
    B_strict. So no open set around a point of T_d is sound for any of the four."""
    ok = True
    for k in range(1, 13):
        a = 1 - Q(1, 2**k)
        b = 1 + Q(3, 2**k)
        lo = (a + 1) / 2
        hi = (1 + b) / 2
        # an open interval containing 1 holds: a HIT point lo, a T_d point 1, a B_strict point hi.
        hit_true = _fate(lo) == "HIT"
        nohit_true_lo = _fate(lo) != "HIT"  # FALSE: lo is HIT, so NOT NOHIT -> excludes NOHIT
        bstrict_true_lo = _fate(lo) == "Bstrict"  # FALSE: lo is HIT, so excludes B_strict
        td_true_hi = _fate(hi) == "Td"  # FALSE: hi is B_strict, so excludes T_d
        hit_true_hi = _fate(hi) == "HIT"  # FALSE: hi is B_strict, so excludes HIT
        ok &= hit_true
        ok &= not nohit_true_lo
        ok &= not bstrict_true_lo
        ok &= not td_true_hi
        ok &= not hit_true_hi
    return ok


@theorem
def the_tangency_class_has_empty_interior():
    """If lam != 1 then s_lam x is not in T_d (mu(s_lam x) = lam d != d). Every open interval around
    the T_d point contains a point with lam != 1, so no point of T_d is interior: int(T_d) is empty.
    Checked for the same exact intervals: both (a+1)/2 and (1+b)/2 are in (a,b) and are not 1."""
    ok = True
    for k in range(1, 13):
        a = 1 - Q(1, 2**k)
        b = 1 + Q(3, 2**k)
        lo = (a + 1) / 2
        hi = (1 + b) / 2
        ok &= _fate(lo) != "Td" and _fate(hi) != "Td"
        ok &= a < lo < 1 < hi < b
        # no open interval (a, b) around 1 is contained in {1}
        ok &= lo != 1 and hi != 1
    return ok


# --- 3. Point-set logic (every topology of 4 points) ------------------------------------------

POINTS = (0, 1, 2, 3)
ALL = frozenset(POINTS)
SUBSETS = [frozenset(c) for r in range(5) for c in combinations(POINTS, r)]


def _topologies():
    """All topologies on 4 points, as sets of open sets (empty set and whole set always open)."""
    inner = [s for s in SUBSETS if s not in (frozenset(), ALL)]  # 14 sets
    out = []
    for mask in range(1 << len(inner)):
        opens = {frozenset(), ALL} | {inner[i] for i in range(len(inner)) if mask >> i & 1}
        if all((a | b) in opens and (a & b) in opens for a in opens for b in opens):
            out.append(frozenset(opens))
    return out


TOPOLOGIES = _topologies()
MAPS = list(product(POINTS, repeat=4))  # all 256 maps of the 4 points to themselves


def _interior(opens, g):
    return frozenset().union(*[u for u in opens if u <= g])


def _closure(opens, a):
    return ALL - frozenset().union(*[u for u in opens if not (u & a)])


def _image(p, s):
    return frozenset(p[i] for i in s)


@theorem
def there_are_355_topologies_on_four_points():
    """Sanity check of the enumeration: the number of topologies on 4 labelled points is 355."""
    return len(TOPOLOGIES) == 355


@theorem
def an_open_certificate_exists_exactly_at_interior_points():
    """Theorem 1 of c1-c5: x has an open U with x in U inside G iff x is in int G. Every topology,
    every G, every x. This is why 'int B' is the largest open sound certificate."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            for x in POINTS:
                has_cert = any(x in u and u <= g for u in opens)
                if has_cert != (x in inside):
                    return False
    return True


@theorem
def no_open_certificate_accepts_a_point_of_a_set_that_misses_the_interior():
    """Corollary 2 of c1-c5, in the form used here: if int G misses A then no open U inside G meets
    A. (If p in A and p in U with U open inside G, then p is in int G, a contradiction.)"""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            for a in SUBSETS:
                if not (inside & a):
                    for u in opens:
                        if u <= g and (u & a):
                            return False
    return True


@theorem
def an_open_set_missing_a_set_misses_its_closure():
    """Used in Theorem A step 5: if the open set int B misses W^s(X), it misses cl(W^s(X))."""
    for opens in TOPOLOGIES:
        for a in SUBSETS:
            cl_a = _closure(opens, a)
            for u in opens:
                if not (u & a) and (u & cl_a):
                    return False
    return True


@theorem
def a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior():
    """Theorem 6 of c1-c5: some open R with X inside R and R missing int G exists iff X misses
    cl(int G). Every topology, every G, every X. This identifies the open residual X cap cl(int B)
    = empty with 'B has empty interior on a neighbourhood of X'."""
    for opens in TOPOLOGIES:
        for g in SUBSETS:
            inside = _interior(opens, g)
            cl_inside = _closure(opens, inside)
            for x_set in SUBSETS:
                some_r = any(x_set <= r and not (r & inside) for r in opens)
                if some_r != (not (x_set & cl_inside)):
                    return False
    return True


@theorem
def an_open_map_keeps_the_interior_of_a_forward_invariant_set():
    """Theorem A step 1: P open and P(G) inside G give P(int G) inside int G. Every topology, all
    256 maps, every forward-invariant G. (B is forward invariant; J-SEC makes P open.)
    This is also the form for int B being forward invariant under the return map."""
    for opens in TOPOLOGIES:
        for p in MAPS:
            if not all(_image(p, u) in opens for u in opens):
                continue
            for g in SUBSETS:
                img_g = _image(p, g)
                img_int = _image(p, _interior(opens, g))
                if img_g <= g and not (img_int <= _interior(opens, g)):
                    return False
    return True


@theorem
def the_stable_set_exclusion_does_not_give_the_neighbourhood_statement():
    """The point-set gap. On {0,1,2} with opens {}, {1}, {0,1}, {1,2}, {0,1,2}: take G = {0,1},
    so int G = {0,1}; W = {2}, so cl(W) = {2}. Then int G misses cl(W), but X = {2} (a subset of
    cl(W)) lies in cl(int G) = {0,1,2}. So 'int G misses cl(W)' does NOT give 'X misses cl(int G)':
    the stable-set Theorem A is strictly weaker than the open residual r9, as negative-04 says."""
    U = frozenset({0, 1, 2})
    opens = {frozenset(), frozenset({1}), frozenset({0, 1}), frozenset({1, 2}), U}

    def inter(g):
        return frozenset().union(*[u for u in opens if u <= g])

    def clo(a):
        return U - frozenset().union(*[u for u in opens if not (u & a)])

    is_topology = all((a | b) in opens and (a & b) in opens for a in opens for b in opens)
    g = frozenset({0, 1})
    w = frozenset({2})
    x = frozenset({2})
    inside = inter(g)
    cl_w = clo(w)
    cl_inside = clo(inside)
    stable_excluded = not (inside & cl_w)  # int G misses cl(W)
    x_in_cl_w = x <= cl_w  # X inside cl(W)
    neighbourhood_fails = bool(x & cl_inside)  # X meets cl(int G)
    return is_topology and stable_excluded and x_in_cl_w and neighbourhood_fails


# --- 4. Cylinders of sequences ----------------------------------------------------------------


@theorem
def every_cylinder_holds_an_unbounded_sequence():
    """Theorem A step 3: for every finite word w (symbols 0..4, length up to 4), the sequence
    t_k = w_k for k < n and t_k = k for k >= n starts with w, and for every bound K up to 40 there
    is an entry above K at an index at most n + K + 1. (General bound: index n + K + 1 carries
    symbol n + K + 1 > K.)"""
    for n in range(5):
        for w in product(range(5), repeat=n):

            def t(k, w=w, n=n):
                return w[k] if k < n else k

            if any(t(k) != w[k] for k in range(n)):
                return False
            for big in range(41):
                if not any(t(k) > big for k in range(n + big + 2)):
                    return False
    return True


# --- 5. Geometry: diameter at least half the outer Jacobi distance -----------------------------


@theorem
def the_diameter_is_at_least_half_the_outer_radius():
    """In Jacobi coordinates with the inner barycentre at the origin and the outer body on the axis
    at distance R: the inner gap is r and |q2 - q0| = R + (m1/(m0+m1)) r >= R, so diameter >= r and
    diameter >= R - r. Hence diameter >= max(r, R - r) >= R/2. Exact rational 1D data, unequal
    inner masses, R = 8r, 20r, 100r."""
    ok = True
    for m0, m1 in [(Q(1), Q(2)), (Q(3), Q(5)), (Q(2), Q(7))]:
        for r in [Q(1), Q(3, 2), Q(5, 4), Q(10)]:
            q0 = -(m1 / (m0 + m1)) * r
            q1 = (m0 / (m0 + m1)) * r
            ok &= q1 - q0 == r
            ok &= m0 * q0 + m1 * q1 == 0
            for R in [Q(8) * r, Q(20) * r, Q(100) * r]:
                q2 = R
                gaps = [abs(q1 - q0), abs(q2 - q0), abs(q2 - q1)]
                diam = max(gaps)
                ok &= abs(q2 - q0) >= R
                ok &= diam >= max(r, R - r)
                ok &= 2 * diam >= R
    return ok


@theorem
def a_far_excursion_beats_every_diameter_bound():
    """J-LS+ gives B_k -> infinity; by the geometry the diameter is at least B_k/2 at the k-th
    window. For every bound S choose k with k/2 > S; then a late diameter exceeds S. So
    limsup diameter = infinity, and no start with an unbounded forward symbol is in B."""
    ok = True
    for S in range(0, 60):
        k = 2 * S + 2
        ok &= Q(k, 2) > S  # with B_k = k
    return ok


# --- 6. NEW: the obstruction model: the window structure does not decide r9 --------------------
#
# A finite model of the abstract structure GMPS's H1/H2 name. Three cells of the section:
#   x  -- the horseshoe point (a point of X; the window/horseshoe data lives here),
#   f  -- the far bounded region (bounded orbits away from X; the SAME data in both models),
#   t  -- the "leaving" cell: its fate is what H1/H2 do NOT constrain.
# The escaped state ("e", infinity) is NOT a cell of the section: it is the value a leaving cell
# can take. The window structure is (X, the map on x, the far region f); it is identical in the
# two models. Only the image of t differs: e (escape) or t (trapped).

OB_POINTS = ("x", "f", "t")
OB_ALL = frozenset(OB_POINTS)
OB_OPENS = frozenset(
    [
        frozenset(),
        frozenset({"t"}),
        frozenset({"x", "t"}),
        frozenset({"f"}),
        frozenset({"f", "t"}),
        OB_ALL,
    ]
)
OB_X = frozenset({"x"})  # the horseshoe point X

F_ESC = {"x": "x", "f": "f", "t": "e"}  # non-returning cell escapes off the section
F_TRAP = {"x": "x", "f": "f", "t": "t"}  # non-returning cell is trapped


def _ob_interior(g):
    return frozenset().union(*[u for u in OB_OPENS if u <= g])


def _ob_closure(a):
    return OB_ALL - frozenset().union(*[u for u in OB_OPENS if not (u & a)])


def _ob_bounded(mapping):
    """Cells whose forward orbit under the finite return map never reaches the escaped state e."""
    out = set()
    for p in OB_POINTS:
        q, seen, ok = p, set(), True
        while True:
            if q == "e":
                ok = False
                break
            if q in seen:
                break
            seen.add(q)
            q = mapping[q]
        if ok:
            out.add(p)
    return frozenset(out)


@theorem
def the_obstruction_model_is_a_topology():
    """The six open sets OB_OPENS form a topology on the four cells (checked for all unions and
    intersections)."""
    return all((a | b) in OB_OPENS and (a & b) in OB_OPENS for a in OB_OPENS for b in OB_OPENS)


@theorem
def the_horseshoe_point_is_closed_and_the_far_region_does_not_accumulate_on_it():
    """In the model: cl({x}) = {x}, so X = {x} is closed; and cl({f}) = {f}, so the far bounded
    region f does not accumulate on x. (cl({t}) = {x, t}, so the trap cell t does accumulate.)"""
    return (
        _ob_closure(frozenset({"x"})) == frozenset({"x"})
        and _ob_closure(frozenset({"f"})) == frozenset({"f"})
        and _ob_closure(frozenset({"t"})) == frozenset({"x", "t"})
    )


@theorem
def the_escape_and_trap_models_agree_off_the_leaving_cell():
    """The two return maps are the same window/horseshoe structure: they agree on the horseshoe
    point x and on the far bounded region f. They differ only in the image of the leaving cell t
    (escape off the section vs trap in place). This is the 'same window data, different off-window
    behaviour' that H1/H2 leaves free."""
    shared = ("x", "f")
    agree = all(F_ESC[c] == F_TRAP[c] for c in shared)
    differ = F_ESC["t"] != F_TRAP["t"]
    return agree and differ


@theorem
def in_the_escape_model_no_open_bounded_set_accumulates_on_the_horseshoe_point():
    """r9 HOLDS in the escape model. B_ESC = {x, f}; int(B_ESC) = {f}; cl(int(B_ESC)) = {f}, which
    misses X = {x}. So no open set of bounded orbits accumulates on X: X cap cl(int B) = empty."""
    b_esc = _ob_bounded(F_ESC)
    inside = _ob_interior(b_esc)
    cl_inside = _ob_closure(inside)
    return b_esc == frozenset({"x", "f"}) and not (OB_X & cl_inside)


@theorem
def in_the_trap_model_an_open_bounded_set_accumulates_on_the_horseshoe_point():
    """r9 FAILS in the trap model. B_TRAP = {x, f, t}; int(B_TRAP) = {x, f, t} (the whole space);
    cl(int(B_TRAP)) = OB_ALL contains x. So X cap cl(int B) is nonempty: an open set of bounded
    orbits accumulates on the horseshoe point, and it is an open sound certificate there."""
    b_trap = _ob_bounded(F_TRAP)
    inside = _ob_interior(b_trap)
    cl_inside = _ob_closure(inside)
    return b_trap == frozenset({"x", "f", "t"}) and bool(OB_X & cl_inside)


@theorem
def the_window_structure_does_not_decide_the_neighbourhood_statement():
    """Assembly of the obstruction. Two finite return maps share the constrained data (the
    horseshoe point x, the far bounded region f) and differ only in where the leaving cell goes.
    One has X cap cl(int B) = empty (r9), the other has it nonempty (not r9). So, conditional on the
    read join J-OFF (GMPS's H1/H2 constrain the return map only on the strips and say nothing about
    the leaving cell), r9 is not a consequence of the data H1 and H2 constrain, and the symbolic
    structure cannot supply it. Limitation, not closure: this model is a three-cell caricature with
    no strip families and no full shift, so it satisfies H1/H2 only vacuously and does not itself
    satisfy J-WIN or J-LS+; the faithfulness of the caricature is asserted, not shown."""
    return (
        the_obstruction_model_is_a_topology()
        and the_horseshoe_point_is_closed_and_the_far_region_does_not_accumulate_on_it()
        and the_escape_and_trap_models_agree_off_the_leaving_cell()
        and in_the_escape_model_no_open_bounded_set_accumulates_on_the_horseshoe_point()
        and in_the_trap_model_an_open_bounded_set_accumulates_on_the_horseshoe_point()
    )


# --- 7. The dynamics: named joins and read joins, not shown ------------------------------------


@theorem
def solutions_of_the_collision_free_field_are_unique():
    """Textbook: through a start with all gaps positive there is a unique maximal solution of
    Newton's equations while no collision occurs (Picard-Lindeloef and continuity). Used only to
    read 'the orbit of s_lam x' as the scaled solution. Named sorry."""
    return sorry(
        "Picard-Lindeloef / uniqueness of the maximal collision-free Newton orbit; textbook, "
        "recalled not read in repo form. c1-a4 uses the same fact."
    )


@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), where s_lam(q, v) = (lam q, lam^(-1/2) v).
    Shown by hand in the .md, section 2: the chain rule (exponents checked above), the degree -2
    homogeneity of the force (checked above), the start relation, and uniqueness. The program
    checks the algebraic core only; it does not run the flow."""
    return sorry(
        "chain rule on y(t) = lam q(lam^(-3/2) t): y' = lam^(-1/2) q', y'' = lam^(-2) q'' = "
        "a(lam q) by degree -2 homogeneity, plus uniqueness (named above). Hand proof, .md sec 2."
    )


@theorem
def margin_and_stay_is_membership_of_B():
    """J-margin: on M1, 'inf u > 0 and no last outward leg' is the same as 'forward diameter
    bounded', i.e. membership of B. K6 Corollary E and K3. Not re-proved; the leaves report it."""
    return sorry(
        "K6 Corollary E and K3: under NOHIT, a common turn margin with no final departure <=> "
        "bounded forward diameter. Read in c1-a2 / b4-m1-margin-a2."
    )


@theorem
def the_return_map_is_open():
    """J-SEC: near X the return map P (or its power P^M) of the reduced section is defined,
    injective and open. c1-c3 and K5 use it. b4-m1-margin-a5 reduces it to standard smooth facts
    (quotient manifold, regular value, flow box, implicit function, Liouville/Marsden-Weinstein)
    and shows it cannot be stated in chemlean. Textbook, not read in repo form."""
    return sorry(
        "J-SEC: first return of a transverse section of a smooth flow is a local homeomorphism "
        "(c1-c3, K5, b4-m1-margin-a5). Named sorry; not expressible in chemlean (a5 section 3.1)."
    )


@theorem
def forward_itinerary_is_open_onto_the_full_shift():
    """J-WIN: the forward itinerary iota: X+ -> N^N (X+ = points whose forward P^M-orbit stays in
    the windows Q_k) is continuous, open on X+, and onto. READ from GMPS (arXiv:2207.14351):
    Theorem 6.1 (conjugacy h: X -> N^Z) and Proposition 6.4 (the strip families H_n, V_n with
    H_n -> {p=0}, V_n -> {tau=0}), with the standard horseshoe coding of Wiggins cited there. It
    is a join by reading, not machine-checked."""
    return sorry(
        "J-WIN: GMPS Thm 6.1 + Prop 6.4 (READ): the coding map of the strip horseshoe is a "
        "homeomorphism onto the shift; the forward itinerary on X+ is open and onto. Read join."
    )


@theorem
def a_large_symbol_means_a_far_excursion():
    """J-LS+: the symbol tracks the proximity of the strip to the invariant manifolds of infinity;
    the larger the symbol the closer the strip to infinity, so a point with an unbounded forward
    symbol has excursions R -> infinity. READ from GMPS, the passage at the end of section 6 (after
    Theorem 6.3): 'the larger the symbol the closer the strip is to the invariant manifolds ... the
    corresponding orbit ... keeps getting closer and closer to infinity.' The quantitative bound
    R >= B_k before the next return is the c2-m1-a2 LS join; only the qualitative R -> infinity is
    used by Theorem A. A join by reading, not machine-checked."""
    return sorry(
        "J-LS+: larger symbol = closer to infinity (GMPS, end of section 6, READ); unbounded "
        "forward symbol gives unbounded excursion. Read join; c2-m1-a2 LS for the window form."
    )


@theorem
def interior_of_B_is_nonwandering():
    """J-Liouville: an open set inside B holds an open piece of one closed forward-invariant
    K_{n,m} (Baire), and its points are non-wandering (recurrence on a finite-measure set). Used
    only for the Herman reading of the positive branch of r9."""
    return sorry(
        "J-Liouville: Liouville measure, Baire, Poincare recurrence; textbook, recalled not read. "
        "Hand proof in c2-m1-c1 and c2-m1-c4. Used only for the Herman reading of r9's positive "
        "branch."
    )


@theorem
def the_off_window_fate_is_free():
    """The precise obstruction as a named join. GMPS's H1, H2 (verified for the return map in
    Theorem 6.3) constrain F only on union_n V_n, where F(V_n) = H_n; they do not constrain the
    image of a point of the section that leaves the strips. So the read structure fixes the
    window/horseshoe data and leaves the leaving cell free. This is what the obstruction model
    encodes: 'the window structure does not decide r9' is the finite model, and this join is the
    reading that the model is faithful to H1/H2."""
    return sorry(
        "H1/H2 constrain the return map on the strips union V_n only (GMPS Thm 6.1, 6.3, READ); "
        "the off-strip image is not constrained. Join by reading; the finite model is the check."
    )


# --- 8. The theorems and the assembly ----------------------------------------------------------


@theorem
def interior_of_B_misses_the_stable_set_of_X():
    """Theorem A. Under J-SEC, J-WIN, J-LS+: int B misses W^s(X) and therefore cl(W^s(X)). So no
    open certificate accepts any point whose forward orbit falls onto a stable leaf of X, or any
    limit of such points. Proof in the .md, section 1 (c1-c5 Theorem 7)."""
    return (
        an_open_map_keeps_the_interior_of_a_forward_invariant_set()
        and every_cylinder_holds_an_unbounded_sequence()
        and an_open_set_missing_a_set_misses_its_closure()
        and a_far_excursion_beats_every_diameter_bound()
        and the_diameter_is_at_least_half_the_outer_radius()
        and the_return_map_is_open()
        and forward_itinerary_is_open_onto_the_full_shift()
        and a_large_symbol_means_a_far_excursion()
        and margin_and_stay_is_membership_of_B()
    )


@theorem
def no_open_certificate_accepts_a_point_of_the_stable_set():
    """Corollary of Theorem A: no open U inside B meets cl(W^s(X)). Int B is the largest open set
    inside B, and it misses cl(W^s(X))."""
    return (
        interior_of_B_misses_the_stable_set_of_X()
        and no_open_certificate_accepts_a_point_of_a_set_that_misses_the_interior()
    )


@theorem
def no_open_test_is_sound_at_a_point_of_T_d():
    """Theorem B. The flow scaling gives mu(s_lam x) = lam mu(x). At x in T_d, lam < 1 is HIT and
    lam > 1 is B_strict with floor lam d; s_lam x -> x as lam -> 1. So no open test is sound for
    HIT, NOHIT, B_strict or T_d at x, and int(T_d) is empty. No derivative hypothesis."""
    return (
        the_flow_scales_with_the_start()
        and the_force_is_homogeneous_of_degree_minus_two()
        and the_scaling_maps_form_a_group()
        and the_chain_rule_exponents_are_exact()
        and gaps_scale_linearly()
        and the_minimum_gap_scales()
        and the_tangency_dichotomy()
        and every_open_interval_around_one_holds_both_fates()
        and no_open_interval_around_td_is_sound_for_any_of_the_four_predicates()
        and the_tangency_class_has_empty_interior()
    )


@theorem
def the_neighbourhood_statement_is_not_implied_by_the_window_structure():
    """The new precise obstruction. r9 (X cap cl(int B) = empty) is not a consequence of the window
    structure that J-WIN and J-LS+ name: GMPS's H1/H2 fix the return map on the strips and leave
    the off-strip image free, and the finite obstruction model realises both r9 and its negation
    on the same strip data. So r9 is genuinely open and needs a new dynamical input; it is not
    merely 'reduced to Herman'."""
    return (
        the_window_structure_does_not_decide_the_neighbourhood_statement()
        and the_off_window_fate_is_free()
        and a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior()
        and the_stable_set_exclusion_does_not_give_the_neighbourhood_statement()
    )


@theorem
def no_open_certificate_on_m1_outside_h():
    """Assembly. Outside H, an open sound certificate on M1 fails on two independent sets:
    (A) cl(W^s(X)), conditional on J-SEC/J-WIN/J-LS+; (B) T_d, unconditional modulo the flow
    scaling law. The residual r9 (X cap cl(int B) = empty) is the X-accumulation part: it is
    shown here NOT to follow from the window structure, so it stays open and needs a new input."""
    return (
        no_open_certificate_accepts_a_point_of_the_stable_set()
        and no_open_test_is_sound_at_a_point_of_T_d()
        and the_neighbourhood_statement_is_not_implied_by_the_window_structure()
        and the_tangency_class_has_empty_interior()
    )


# Prints:
#
#     b4-m1-margin-a4: no open certificate on M1 outside H
#
@main
def report():
    print("b4-m1-margin-a4: no open certificate on M1 outside H")

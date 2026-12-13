# r2-g3-s2-tail-floor-invariant: a floor for the infinite compact tail

Serves node S2 of `LEAF_B.md` (the infinite compact tail). Kind: new math.
Program: `r2-g3-s2-tail-floor-invariant.chem.py` (`uv run chemlean FILE`, then `--sorries`).

**Status: reduced.** The claim as asked is neither proved nor refuted. It is
cut into one precise open core (the spin floor for all time) plus four proved
or hand-proved statements. The task text is also corrected: "a computable d
from the data (masses, E, L, S, h)" is not what a certificate can give. The
exact corrected statements are Q1 and Q2 in section 6.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `s2-compact-spin-bootstrap.md` (first 60 lines) | read. Finite time only. The torque bound is taken from it, not rechecked. |
| `m1o-no-summable-shortcut.md` (whole) | read. Used for the class of "chain of local estimates". |
| `s2-hysteresis-dwell-time.md` section 3 (the rule) | read. Pair P is kept while g_P <= h gmin, and changes at g_P = h gmin. |
| `s2-transversal-exit-section.md` Part B case 2 and the correction | read. Used only for the warning that labels jump at a switch. |
| `m2-frozen-reduces-to-M1.md` (first 50 lines), `m0-pair-floor-from-spin.md` (first 25) | read in part. Nothing here rests on their unread parts. |
| `LEAF_B.md`, `leaves/README.md` | read. |
| Jacobi split of the energy into pair part, outer kinetic part and interaction | **hand join J1.** Standard. Read from `s2-jacobi-change-map`, not rechecked. |
| Painleve: a three-body singularity is a collision | **textbook, not read.** Named `sorry` `painleve_gaps_bounded_below_on_finite_time`. |
| Barrier (Nagumo type) first-exit argument, section 5 | **hand join J2.** Written out in section 5. No program checks it. |
| Tarski-Seidenberg for deciding the barrier conditions | quoted from `a6-parametric-family-qe.md`. Not read, not rechecked. |
| Existence of non-colliding bounded orbits with liminf gap 0 | **claim N2, from general knowledge. Not proved, not cited, not read. To be checked.** Nothing rests on it. |
| Notes 183 and 184 (subtree H) | not touched. |

No float run is used. The one numerical family below is exact rational
arithmetic and is checked as arithmetic only.

## 1. The statement, and what is wrong with it

Setting: G = 1, masses m1, m2, m3 > 0, rational start, E < 0, diameter
I(t) < S for all t >= 0, no collision on [0, infinity), pair chosen by the
hysteresis rule with factor h > 1. Let gmin(t) be the least of the three gaps.

Asked: a computable d > 0 from (masses, E, L, S, h) and a finite
certificate with gmin(t) >= d for all t >= 0.

Three things to say.

1. **A function d of (masses, E, L, S, h) alone is not available from
   integrals of motion.** Section 3 proves this (N1). The orbit enters
   through its start, so the honest d depends on the start x0, and is
   attached to a certificate.
2. **Whether a function c(E, L, masses) with gmin >= c exists on the whole
   class is a different question,** and it is not settled here (claim N2,
   section 6). It is a claim to be checked.
3. **The hysteresis factor h does not change the floor question** except by
   a factor h (Lemma 4). Only the pair that is kept matters.

## 2. Notation and the reformulation

Phase space P: positions and velocities in the centre of mass frame, all
gaps positive. For a pair P = {i, j} with third body k:

* q = x_i - x_j, v = q', r = |q|, mu = m_i m_j / (m_i + m_j), kappa = m_i m_j.
* Pair spin ell_P = mu (q x v) (a vector in space, a number in the plane).
* Jacobi split (J1): E = (1/2) mu |v|^2 - kappa/r + K_out + U_int, with
  K_out >= 0 and U_int = -m_k (m_i / r_ik + m_j / r_jk).

**Proposition 1 (floor is precompactness).** For a forward orbit with E fixed,
I(t) < S, and no collision, the following are equivalent.

(a) There is d > 0 with gmin(t) >= d for all t >= 0.
(b) The closure of {x(t) : t >= 0} lies in P, that is, inside the
    non-collision phase space (and it is compact there).

*Proof.* (a) gives gaps >= d and positions in a ball of radius S. The
potential is at least -(sum of m_a m_b) / d in absolute size, so kinetic energy
= E + |U| is bounded and velocities are bounded. A bounded closed set in the
set {gmin >= d} is compact and inside P. (b) gives (a): gmin is continuous and
positive on the compact closure, so it has a positive minimum. []

So the floor is exactly "the orbit never accumulates on the collision set".
Painleve (sorry) gives the same on every finite window: a non-collision orbit
on [0, T] has gmin >= d(T) > 0. The whole difficulty is T = infinity.

## 3. N1: integrals of motion alone give no floor (proved, exact)

**Proposition N1.** Fix E0 < 0, L0 and a bound S. For every delta > 0
there is a phase point with energy E0, angular momentum L0, diameter < S, and
a gap smaller than delta. So any bound that uses only (E, L, masses, S, h) is
useless: the level set of the integrals contains near-collision points.

*Proof by an explicit family (checked in the program).* Take masses
(1, 1, 2), E0 = -1, L0 = 1, S = 1. For k = 1, 2, ... put
s = 1 / (2 (2k^2 + 2k + 1)), a = (2k+1) s, y = 2 (k^2 + k) s. Place bodies 1 and 2
at (+-a, -y/2) and body 3 at (0, y/2). The legs a and y with hypotenuse (2k^2+2k+1) s form a Pythagorean triple, so the far gaps r13 = r23 = 1/2 for every k and the pair gap
r12 = 2a = (2k+1) / (2k^2 + 2k + 1), which tends to 0. The velocities have the pair
relative velocity radial (pair spin zero), body 3 moving along x with speed w,
and the pair moving with the opposite momentum. This gives L = -4 (y/2) w, so
w = -L0 / (2y). The pair radial speed u is fixed by E: u^2 = 4 (E0 + 1/r12 + 4/r13 - 2 w^2),
which is positive in the range tested (the program checks exactly that
u^2 > 0, E = E0 and L = L0 for k = 1 to 40, and that r12 / r13 is strictly
decreasing). []

The program checks the arithmetic of this family. It does **not** claim that
the orbit through one of these points is bounded for all time or free of
collision. That is claim N2 (section 6).

**Scale form (hand step, one exact check).** Positions x lambda, velocities
divided by sqrt(lambda), time x lambda^(3/2): E becomes E / lambda and |L| becomes
|L| sqrt(lambda). The program checks this for lambda = 4 on the family. So the best
valid universal constant, if one exists, has the shape
c(E, L) = (1 / |E|) f(|E| L^2) with f depending on the masses. That follows from
the fact that the class is invariant under the scaling, and the optimal
constant is the infimum over the class. It does not say f > 0.

## 4. The reduction to a spin floor (proved)

**Lemma 2 (gap floor from spin, E < 0).** Let P = {i, j} be the kept pair and
suppose g_P <= h gmin at time t. Then

    g_P(t) >= ell_P(t)^2 / (2 mu K),   K = kappa + m_k (m_i + m_j) h.

*Proof.* The other gaps satisfy r_ik, r_jk >= gmin >= g_P / h. So
|U_int| <= m_k (m_i + m_j) h / g_P. With K_out >= 0 and J1,
(1/2) mu |v|^2 <= E + kappa / r + m_k (m_i + m_j) h / r <= K / r since E < 0.
Lagrange's identity |q x v|^2 <= r^2 |v|^2 gives
ell^2 = mu^2 |q x v|^2 <= mu^2 r^2 |v|^2 <= 2 mu K r. []

The Lagrange identity is checked in the program on a rational grid, the
hypothesis-to-conclusion step is checked on a grid (case C = 0 and larger C), and
the Kepler case is checked exactly. The sign of E, the Jacobi split and the
use of `r_ik >= gmin` are the only inputs. This matches
`m0-pair-floor-from-spin.md`. The constant K here is explicit and needs no S.

**Corollary 3 (what failure of the floor means).** Suppose no floor exists,
that is, inf over t of gmin(t) = 0. Then there are a pair P and times
t_n -> infinity with g_P(t_n) -> 0 and ell_P(t_n) -> 0. (There are three pairs,
and g_P <= h gmin shows the kept pair tends to 0 too. Pass to a subsequence with one
fixed pair.) Conversely, **a spin floor |ell_P(t)| >= sigma_0 > 0 for the kept
pair at all t >= 0 gives the gap floor d = sigma_0^2 / (2 mu_max K).** So the
core is a lower bound on the angular momentum of the closest pair for all time.

**Lemma 4 (fixed pair, finitely many switches).** If the pair label changes
finitely often, then from the last change T0 the kept pair P and the far body k
are fixed. The hysteresis rule gives gmin(t) <= g_P(t) <= h gmin(t) for
t >= T0. So a floor on g_P is a floor on gmin and conversely, up to h (checked
on a grid in the program). The diameter bound I < S is already a hypothesis, so
"the bounded-diameter claim holds trivially" is right, but it adds nothing: the
whole content is the floor of the fixed pair, which is M1 for one pair with a far
body that need not be far (`m2-frozen-reduces-to-M1.md` reduces to this and does
not close it). By Corollary 3 it is the spin floor of the fixed pair for all
t >= T0. On [0, T0] the floor is positive by Painleve (a sorry) and the
finite-time bootstrap. **So the finite-switch sub-case reduces to:
spin floor of one fixed pair on [T0, infinity). It is not trivial.**

## 5. What a certificate could be, and what is proved about it

A finite certificate cannot be a chain of local estimates. The spin torque is
|d ell / dt| <= the tide size, which on one binary period is of order
r times (tidal acceleration). Summed over periods the total variation diverges
whenever the spin sits near its floor (this is the abstract content of
`m1o-no-summable-shortcut.md`: a class with c R^-p <= |step| <= C R^-3 and free
signs contains members whose margin drifts to minus infinity. That lemma is
relative to the abstract class and was not rechecked here). The finite spin
bootstrap covers a fraction d/S1 of one dynamical time. So only a certificate
whose truth is a single global statement can work. The proved statement is a
sufficient form.

**Proposition 5 (barrier certificate).** Let A be a closed subset of P defined
by finitely many smooth inequalities p_a(x) >= 0, and suppose

1. A lies in {gmin >= d} and in {I <= S} and the energy surface E, and A is compact;
2. at every point of A where some p_a = 0 (and all p_b >= 0), the derivative
   along the flow satisfies dp_a/dt > 0.

Then A is forward invariant, and every orbit starting in A has gmin(t) >= d
for all t >= 0 and exists for all time.

*Proof (J2, hand).* Let x0 in A and let T = sup of times with x(s) in A on [0, s].
If T were finite, x(T) is in A by closedness and on the boundary. At that
point some p_a vanishes with positive derivative, so p_a > 0 just after T and
p_b stays >= 0 for the others that are positive at T. For p_b = 0 at T the
same applies. By continuity of the finitely many functions all p are >= 0 on
[T, T + eps], contradicting the choice of T. Compactness of A inside P and
property 1 give global existence (no collision, Painleve not even needed). []

The conditions of Proposition 5 are one first-order statement over the
reals once gaps are replaced by their squares and 1 / r^3 is added as an
auxiliary variable (rho with rho^2 r^6 = 1). They are decidable by quantifier
elimination for fixed rational data (Tarski-Seidenberg, quoted from a6, not read).
They are **one** finite check, not a sum of local errors. This is the shape
the README asks for.

What is not shown, and what N1 forces:

* A cannot be defined by the integrals alone (Proposition N1: such a set
  contains the near-collision points). A must use at least the pair spin.
* The natural guess A = {|ell_P| >= sigma_0} is not invariant: the torque on
  ell_P has no sign. A first integral that would help is not known. For one
  nearby analogue, the averaged planar quadrupole problem has an integral
  that fixes how far ell_in can wander, but that is a statement about an
  averaged model and is **not** a statement about the true flow. It is not
  proved here, and the polar band (subtree H) is the proposed instance of a
  KAM-type surface and is excluded.
* The set of all x0 with floor >= d (call it R_d) is closed and forward invariant
  by definition. Proposition 5 only certifies subsets of R_d. That R_d is
  semialgebraic, or contains a semialgebraic neighbourhood of a given x0, is **open**.
  There is no reason it is, and for KAM-type invariant sets it is
  generically not (these sets are Cantor-like in the parameters).

## 6. The statements to record

**N1 (proved, section 3).** Integrals plus the diameter bound do not give a
floor.

**N2 (claim, to be checked; not proved).** For some (E, L) with E < 0 there are
orbits with I < S for all t, no collision on [0, infinity), and liminf of gmin
equal to 0, or at least orbits whose inf of gmin over t >= 0 is smaller than any
prescribed c(E, L, masses). The expected mechanism, from Corollary 3: the spin
ell_P of the closest pair is driven toward 0 along a sequence of times while
never reaching 0 (reaching 0 means collision). This is stated from general
knowledge. No reference was read, no proof is given, and the explicit points of
section 3 are not shown to lie on such orbits. If N2 is false there would be a
floor of the form c(E, L, masses) after all. Both ways are consistent with
everything shown here.

**Corrected statements.**

* **Q1 (the orbit-wise floor).** For an orbit in the class, gmin(t) >= d for
  all t >= 0 with d = d(x0) > 0 is equivalent to: no pair has spin
  ell_P(t_n) -> 0 along times with g_P(t_n) -> 0 (Corollary 3). It is open.
  The needed object is a certificate of the form of Proposition 5, with d
  allowed to depend on the start.
* **Q2 (what the task is).** The only d computable from (masses, E, L, S, h)
  is the trivial one of Lemma 2 once a spin floor sigma_0 is given. Hence floor
  must be part of the hypothesis or of the certificate, as the task says. The
  proved facts are: the reduction (Lemma 2, Corollary 3), the barrier
  sufficiency (Proposition 5), and the obstruction of integrals (N1).

## 7. Sub-lemmas

1. `lagrange_identity_gives_the_spin_cap` (program, proved).
2. `the_floor_formula_from_a_spin_floor_and_a_cap` and
   `spin_floor_gives_gap_floor_on_kepler_ellipses` (program, proved on grids and
   the Kepler case). Lemma 2 itself is by hand (J1 is the join).
3. `integrals_alone_do_not_give_a_floor` and
   `energy_and_spin_scale_under_kepler_similarity` (program, exact).
4. `a_fixed_pair_tail_has_gmin_between_g_over_h_and_g` (program).
5. `painleve_gaps_bounded_below_on_finite_time` (sorry, textbook).
6. `jacobi_cap_on_pair_energy_when_third_body_is_far` (sorry, J1).
7. `spin_floor_for_all_time` (sorry, **the open core**).
8. `a_small_gap_phase_point_lies_on_a_bounded_collision_free_orbit` (sorry, claim N2).

The toy `a_transversal_barrier_is_forward_invariant` in the program checks one
scalar inequality that models the first-exit step and nothing more. The proof of
Proposition 5 is the hand proof in section 5.

## 8. Where this leaves S2

The floor on a finite window follows from non-collision (Painleve). The floor
for all time is equivalent to a spin floor of the nearest pair (Lemma 2 and
Corollary 3). No proof of the spin floor and no invariant region is given. The
claim "every bounded non-collision orbit in B has a floor" **does not follow
from the data (E, L, masses, S, h)** by any argument that uses only those
integrals (N1). Whether it is true for the dynamics is the same open question as
M1 (an invariant, a Lyapunov function, or a KAM-type surface for the true flow).

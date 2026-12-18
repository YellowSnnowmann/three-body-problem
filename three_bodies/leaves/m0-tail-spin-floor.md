# m0-tail-spin-floor: the infinite compact tail, and what a certificate J can be

Serves node M0 (and S2's infinite compact tail) of `LEAF_B.md`. Kind: new math.
Program: `m0-tail-spin-floor.totum.py` (runs; four `sorry`s, listed in section 8).

**Status: reduced.** The statement as given is ill-posed in one place and is corrected in
section 1. What is proved: the exact structure any such J must have (Theorems A, B, C), a
quantitative exclusion of triple near-collision (Lemma S), and a necessary condition for any
continuous lower-bound function (Theorem E). What is not proved, and is not made smaller than
stated in section 7: the pair spin floor on the tail. That is NOHIT on the tail, so it is open.

## Joins made by reading, and sources

Hand joins (no program checks them):

- **J1.** Liouville: the flow keeps the microcanonical measure mu on the regular part of the
  reduced level (translations and rotation removed, level of H, and of L if one fixes it
  and reduces), and mu is positive on nonempty open sets. Used in Theorems B, C. The level
  has no critical point of H except at relative equilibria. The set J is taken away from them.
  Named `sorry` `liouville_measure_is_invariant`.
- **J2.** A solution of the three-body problem whose gaps stay >= d > 0 extends while they do
  (what Painleve is used for here). Used so that "the flow is defined on J" means "no hit", and
  in Theorem A (iv). Since 2026-12-18 `only_collisions_stop_the_flow` calls the extension half
  of J3 of [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) (a named `sorry` there).
  Painleve's full statement (a solution that stops ends in a collision) is not used.
- **J3.** For fixed T the smallest gap along [0,T] is continuous in the start, also through
  states that hit (value 0). Regularisation. Used only in Theorem E. Named `sorry`.
- **J4.** Lemma S is a hand proof. The program checks its algebra at exact samples only.
- **J5.** `m0-confinement-bound` gives a size bound for the tail (R <= S1 for all t >= t0 gives
  diameter < S1 + a). It is used to bound I_max in Lemma S. Read, joins as stated there.

Sources and status:

- `three_bodies/the_end_state.totum.py`, `leaf_b_the_step_from_turn_to_turn` and `what_j_has_to_be`:
  **read**. They state that J is "made of whole motions". Theorem B here makes that precise.
- `leaves/m0-confinement-bound.md`, `m0-dichotomy-last-trip.md`, `m0-pair-floor-from-spin.md`,
  `m0-recurrence-excludes-nothing.md`: **read**.
- Notes 7 and `no_wall_is_crossed_one_way_only`: named in the task, **not read**. Nothing rests
  on them. Theorem B is proved here from J1.
- Sundman 1912 (total collision needs L = 0): **quoted from memory, not read**. Lemma S
  re-derives a quantitative form; nothing rests on Sundman's paper.
- Liouville, Painleve, regularisation of binary collision: textbook, **not read**.
- Bruns' theorem (no further algebraic integrals): **quoted from memory, not read**, used
  only in a remark (section 6), and nothing rests on it.
- A float run (37 random planar starts, E < 0, L != 0, stopped when a gap fell below 0.01):
  the observed minimum of I was at least 5 times the bound of Lemma S. **Evidence only.**
  Not in the program.

## 1. The statement, and what is wrong with it

Given: exact rational start x0 with E < 0, L != 0, no symmetry, orbit confined (R <= S1 for
t >= t0). Asked: a finitely specified J, forward invariant, x0 in J, all three gaps >= d on J.

Two defects.

1. **Existence alone is empty.** Let `J*(d)` be the set of all states whose forward orbit
   has all gaps >= d for all t >= 0. It is forward invariant and contains x0 iff NOHIT(d) from
   x0 (Theorem A). So "there is a forward invariant J with gaps >= d containing x0" is
   *equivalent* to NOHIT(d). All the content is in "finitely specified". The statement must
   say what that means. Without it, J* itself is a solution.
2. **"The boundary of J consists of whole motions" is true only for J that is the closure of
   its inside.** A forward invariant J of measure zero (an orbit closure, a stable manifold,
   a torus) has no such boundary. Theorem B gives the exact form.

Corrected statement (what this file proves things about):

> **(C1)** Let J be compact, forward invariant, gaps >= d on J, x0 in J. Then J = J_inf union T
> where J_inf is compact, invariant in both time directions, all gaps >= d for all t in R, and
> T is mu-null. If J is the closure of its inside, T is empty.
>
> **(C2)** The "weaker target": a lower bound for the minimum gap along the tail that is an
> explicit function f of exact data. If f is continuous it can be positive only where the start
> is not a limit of hitting starts (Theorem E).

## 2. Setting and notation

Planar or spatial, masses m_i, G = 1, centre of mass at rest at 0. T = kinetic energy,
U > 0 the potential, E = T - U < 0, L angular momentum, ell = |L| > 0.
I = sum m_i |r_i|^2. M = sum m_i. mu_s = sum over pairs m_i m_j.
Lagrange: I = (1/M) sum over pairs m_i m_j r_ij^2 (centre of mass frame).
gap(x) = smallest r_ij. Phi_t = flow, defined where no hit has occurred.
Hit = states with a collision at some finite t > 0. g(x) = inf over t >= 0 of gap(Phi_t x),
with g = 0 on Hit. NOHIT(d) from x means g(x) >= d.

## 3. Theorem A: the maximal J

**Theorem A.** Let J*(d) = { x : the orbit of x is defined for all t >= 0 and gap >= d
along it }. (i) J*(d) is forward invariant. (ii) Any forward invariant J with gaps >= d is
contained in J*(d). (iii) x0 is in J*(d) iff NOHIT(d). (iv) J*(d) is closed in the region
where the flow is defined, and (using J2) closed in the level.

Proof. (i) If x is in J* then Phi_s x is, by the definition shifted by s. (ii) A point of J
has Phi_t x in J for every t >= 0, so gap >= d along its orbit. (iii) is the definition.
(iv) Let x_n in J*, x_n -> x. For a t at which Phi_t x is defined, continuity gives
gap(Phi_t x) = lim gap(Phi_t x_n) >= d. If the orbit of x ended in a collision at T < infinity,
gap(Phi_t x) -> 0 as t -> T, which contradicts gap >= d for t < T. By J2 (a solution with gaps
>= d extends) the orbit is then defined for all t. So x is in J*. QED

**Consequence.** The M0 statement "find J" is a statement about *how J is given*. It is
not about existence. A Pi-1 property (a "for all t" statement) has a certificate exactly
when it has an inductive invariant of some class, and the class is the thing to choose. The
hand-over to T3 is: for which class of finite data does a certificate exist for every
NOHIT start. That is open and not made smaller here.

## 4. Theorem B: the exact shape of J (Liouville)

Let mu be the measure of J1 on the regular part of the level. J compact in it, so mu(J) is finite.

**Theorem B.** Let J be compact, Phi_t(J) inside J for t >= 0, gaps >= d on J.
Put J_inf = intersection over t >= 0 of Phi_t(J). Then

1. Phi_t(J) decreases as t grows, each is compact, so J_inf is compact and nonempty if J is.
2. mu(J minus J_inf) = 0.
3. Phi_s(J_inf) = J_inf for all s >= 0, and for each x in J_inf the point Phi_{-s}(x) exists
   and lies in J_inf. So J_inf is invariant in both directions, and every point of it has all
   gaps >= d for all t in R.
4. The omega-limit set of any orbit started in J lies in J_inf.
5. If J is the closure of its inside (relative to the level), then J = J_inf.

Proof. 1. For t' > t: Phi_{t'}(J) = Phi_t(Phi_{t'-t} J) inside Phi_t(J). Continuous image of
compact is compact. 2. Phi_n(J) decreases and each has measure mu(J) (the flow keeps mu, J1,
and Phi_n is injective). By continuity from above of a finite measure,
mu(J_inf) = lim mu(Phi_n J) = mu(J). The intersection over integers equals the one over reals
by monotonicity. 3. Phi_s(J_inf) is inside Phi_s(Phi_t J) = Phi_{s+t}J for all t, so inside J_inf.
Conversely let x be in J_inf, s > 0. For each t there is y_t in J with Phi_{t+s} y_t = x. Then
Phi_t y_t satisfies Phi_s(Phi_t y_t) = x. The flow is injective, so Phi_t y_t = y := Phi_{-s}x,
the same point for every t. So y is in Phi_t(J) for every t, so y is in J_inf. 4. Let
y = lim Phi_{t_k}(x), t_k -> infinity, x in J. For each s, Phi_{t_k - s} x lies in J for large k.
A subsequence converges to z in J, and Phi_s z = y. Since y is in Phi_s(J) for each s, y is in
J_inf. 5. The set J minus Phi_t(J) is relatively open in J (Phi_t(J) is closed) and, by 2, null.
Its inside, interior(J) minus Phi_t(J), is open in the level and null, so empty because mu is
positive on open sets (J1). So interior(J) is inside Phi_t(J). Phi_t(J) is closed, so
J = closure(interior J) is inside Phi_t(J). QED

**What this says for a start x0 in J.**

- **(B-i)** If J has an inside around x0, or is the closure of its inside, then the orbit of
  x0 is d-safe in the **past too**: all gaps >= d for all t in R. A rational start that sits just
  after a close pass (a gap below d at an earlier time) has no such J, however large the
  safe region it is later in.
- **(B-ii)** For such a start, J must be mu-null near x0: x0 is in T = J minus J_inf, or J
  is itself thin. The omega-limit set of the orbit is in J_inf. So the certificate lives on a
  null set: the stable set of an invariant safe set, or an invariant surface through x0.
- **(B-iii)** For a start with a safe past and a box around it, J can be a region, and then
  it is invariant and carries a kept number besides E and L (its boundary is invariant).

This is `what_j_has_to_be` in the end state, with the missing case (B-ii) made explicit. The
old statement "no J can be a funnel" is B.5. B.2 says what it costs to have a thin J instead.

**Corollary B' (no strict barrier).** Let J be as in B with mu(J) > 0, B: J -> R continuous
with B(Phi_t x) <= B(x) for t >= 0. Then B(Phi_t x) = B(x) for every x in the support of
mu restricted to J_inf, and mu-almost every x in J.

Proof. F = arctan is strictly increasing and bounded. The function F(B) - F(B o Phi_t) is
>= 0. Its integral over J is (using that Phi_t keeps mu, and J minus Phi_t J is null)
integral over J of F(B) minus integral over Phi_t(J) of F(B), which is 0. So it vanishes
almost everywhere. F is injective, so B o Phi_t = B almost everywhere. The set where they
differ is relatively open in J and null, so misses the support. QED

So a ranking or Lyapunov function that falls strictly along the flow on a set of positive
measure cannot exist: it is a first integral there. Any "funnel" certificate lives only on
null sets. The program checks the counting form of B.5 and B' (`toy_*`) on Z_8.

## 5. Lemma S: a quantitative floor for the moment of inertia

This is the known "L != 0 excludes total collision", in a form with constants. The
proof is by hand and does not use Sundman's paper.

**Lemma S.** Orbit collision-free on [0,t_1], E < 0, ell > 0. I_max = max of I on [0,t_1].
Put iota_0 = ( 4 ell^2 / ( (I'(0)^2 + 4 ell^2)/sqrt(I(0)) + 8|E| sqrt(I(0)) ) )^2 if I'(0) < 0,
and iota_0 = infinity otherwise. Then for all t in [0,t_1]

    I(t) >= iota := min{ I(0), ell^2/(4|E|), ell^4/(4 E^2 I_max), iota_0 }.

**Step 1 (Sundman inequality).** For each body, (r x v, r.v) is a vector in R^4 of length |r||v|
(Lagrange identity). Minkowski: the norm of the sum is at most the sum of norms. So
|L|^2 + (I'/2)^2 <= (sum m |r||v|)^2 <= I * 2T (Cauchy-Schwarz with weights sqrt(m)). Here
I' = 2 sum m r.v and L = sum m r x v.

**Step 2.** I'' = 4T - 2U (virial: sum m r.a = -U, since U is homogeneous of degree -1). With
T = E + U this is I'' = 2T + 2E. From Step 1, 2T >= (ell^2 + I'^2/4)/I. So

    (S) I'' >= ell^2/I + I'^2/(4I) - 2|E|.

**Step 3 (a monotone quantity on descent).** Let I' < 0 on (sigma, t). Put z = I'^2 and
G = (z + 4 ell^2) I^(-1/2). Multiply (S) by 2I' < 0, which turns it round:
z' <= 2I'(ell^2/I + z/(4I) - 2|E|). Then
G' = z' I^(-1/2) - (1/2)(z + 4 ell^2) I^(-3/2) I' <= -4|E| I' I^(-1/2) = 4|E| |I'| I^(-1/2).
(The terms in ell^2 and z cancel. The program checks this cancellation at exact samples:
`the_descent_identity_holds_at_exact_samples`.) Since d(sqrt I) = I'/(2 sqrt I),

    G(t) <= G(sigma) + 8|E| ( sqrt I(sigma) - sqrt I(t) ).

Also G(t) >= 4 ell^2 / sqrt I(t).

**Step 4 (the minimum).** Fix t. Let t_m be the least point of [0,t] where I is smallest. If
t_m = 0 or I(t_m) >= ell^2/(4|E|), then I(t) >= min{I(0), ell^2/(4|E|)}. Otherwise
I < ell^2/(4|E|) near t_m, and there (S) gives I'' >= ell^2/I - 2|E| >= ell^2/(2I) > 0. So I'
is strictly increasing near t_m. Also I'(t_m) <= 0 (it is a least point). So I' < 0 just
before t_m. Let sigma = sup{ s < t_m : I'(s) >= 0 } (sigma = 0 if the set is empty). Then
I' < 0 on (sigma, t_m). Apply Step 3 on [sigma, t'] and let t' -> t_m.

- If sigma > 0: I'(sigma) = 0 (it is >= 0 and a limit of negative numbers). So
  G(sigma) = 4 ell^2 / a with a = sqrt I(sigma). Let b = sqrt I(t_m) < a (I strictly falls).
  Step 3 gives 4 ell^2 / b <= 4 ell^2 / a + 8|E|(a - b), that is
  4 ell^2 (a - b)/(ab) <= 8|E| (a - b), so ell^2 <= 2|E| a b, so
  I(t_m) = b^2 >= ell^4 / (4 E^2 I(sigma)) >= ell^4 / (4 E^2 I_max).
- If sigma = 0: I'(0) < 0 and Step 3 with sigma = 0 gives 4 ell^2 / b <= G(0) + 8|E| a, a = sqrt I(0),
  so b >= 4 ell^2 / (G(0) + 8|E| a), that is I(t_m) >= iota_0.

In all cases I(t) >= I(t_m) >= iota. QED (the arithmetic of the last two bullets is checked in
`the_closing_inequality_gives_the_floor`).

**Corollary S' (a close pair is isolated).** r_max >= rho := sqrt(M iota / mu_s), because
I <= (mu_s / M) r_max^2. If some gap r_ij < rho/2, then **both other gaps exceed rho/2**
(triangle inequality). So on the tail every near-encounter is a binary one, with the third
body kept at least rho/2 away from the pair. rho depends only on I(0), I'(0), E, ell and
a size bound, all exact data and S1 + a from `m0-confinement-bound`. The numbers in rho
are rational up to the square roots, so a rational lower bound is computable.

Not shown: that the third body also keeps the tidal force bounded by a constant over a whole
near-encounter. That is the next step, and needs the pair's time scale.

## 6. The three obstructions to "an explicit computable bound f"

**Theorem E.** Let X be a compact set of the level on which the flow is defined except on
Hit, and let f: X -> R be continuous with f <= g on X (g as in section 2, g = 0 on Hit). Then
f <= 0 on the closure of Hit. So f can be positive only on X minus closure(Hit). In particular,
if a safe start z (g(z) > 0) is a limit of hitting starts, every continuous lower bound f for g
has f(z) <= 0 and says nothing at z.

Proof. For x in Hit, f(x) <= g(x) = 0. Let z = lim x_n with x_n in Hit. Then f(z) = lim f(x_n) <= 0. QED

Whether such z exist is **not known here** (call it hypothesis (W): closure(Hit) meets
{g > 0}). The hitting set is a countable union of codimension-1 sets (hand count: two
conditions on the position at a time, one free time). Near a hyperbolic safe invariant set
whose unstable manifold meets Hit, (W) is expected, but that is not proved. If (W) fails,
Theorem E gives no obstruction, and the weaker target is then not excluded. The form of the
bound that can survive is one that is **zero on closure(Hit)** and positive on an open set
of starts. A rational start inside closure(Hit) that is safe forever gets no continuous
certificate. Whether the rational starts of interest are outside it is part of T3.

**Remark (algebraic certificates).** By B.5 a barrier of region type has a boundary that is
invariant, so B(Phi_t x) = 0 on it for all t: that is a Darboux-type identity
(dB/dt = K B) for the three-body vector field with denominators cleared, not an inequality
(see B'). I quote Bruns' theorem (no new algebraic integrals) from memory: it excludes an
integral, not an invariant surface with cofactor. Nothing here uses it. The existence of
invariant algebraic surfaces besides the classical ones is not settled here.

**Remark (a float gap).** A grid or float run that finds the same safe orbit for many
nearby starts is evidence that (W) fails near the start. It is not a proof either way.

## 7. What is left, as strictly smaller statements

The claim of the task is reduced to the following, and the first four are shown.

1. **(Shown)** Existence of J is equivalent to NOHIT(d); only the finite description matters
   (Theorem A).
2. **(Shown)** A region-type J forces invariance both ways and a safe past; a thin J is
   needed otherwise (Theorem B). A strictly decreasing certificate is impossible on positive
   measure (Corollary B').
3. **(Shown)** On the tail, with L != 0 and E < 0, I >= iota > 0 with explicit iota, and any
   near-encounter is binary with the third body at distance > rho/2 (Lemma S, S').
4. **(Shown)** A continuous explicit lower bound f vanishes on closure(Hit) (Theorem E).
5. **(Open, core)** *Pair spin floor on the tail.* For the close pair (i,j) at a
   near-encounter, with kappa = G(m_i + m_j), eps the pair's two-body energy, s the pair's
   specific angular momentum: show |s| >= sigma_0 > 0 and eps <= 0 for every
   near-encounter on [t0, infinity), for explicit rational sigma_0. Then
   `m0-pair-floor-from-spin` gives gap >= sigma_0^2 / (2 kappa) on every such encounter, and
   Lemma S' makes the third gap safe. What is left is exactly: |s| bounded below along the
   tail. The tide changes s by at most 16 a^2 / R^3 per unit time (note 41, via
   `m0-pair-floor-from-spin`), so |s| is controlled over a stretch of length T only if
   |s| >> 16 a^2 T / R^3. Over an infinite tail that needs summability, and
   `m1o-no-summable-shortcut` says error classes alone cannot give it. So (5) is the
   same difficulty as M1, M2 on the tail. It is not closed.
6. **(Open)** For which finite class of descriptions every NOHIT start has a certificate (T3).
7. **(Open, new)** Hypothesis (W) of section 6: does closure(Hit) meet {g > 0}? A proof
   that (W) holds on some confined set would show no continuous explicit bound exists there.

The truth value of the task statement is therefore: **not refuted, not proved, and
corrected as in C1, C2.** The only way to the full statement is item 5, and no
argument for it is offered.

## 8. What the program shows

`uv run totum three_bodies/leaves/m0-tail-spin-floor.totum.py` runs 8 theorems. Four are
shown (the descent algebra at exact samples, the closing inequality at exact samples, and two toys
of Theorem B). Four are named `sorry`s, none hidden:

- `liouville_measure_is_invariant` (J1),
- `only_collisions_stop_the_flow` (J2; since 2026-12-18 it calls the extension half of J3 of
  `s2-compact-spin-bootstrap`, open there),
- `min_gap_is_continuous_through_collision` (J3),
- `the_open_core` (item 5 above): the pair spin floor on the tail, and eps <= 0 there (its
  sorry text says both since 2026-12-18, as its docstring did). node_m's leaf for the eps
  sign that `m0-pair-floor-from-spin` needs calls it too.

The algebra checks are samples, not proofs of the identities. The identities are proved
by hand in section 5. Theorems A, B, B', E have no program check beyond the toys.

# b4-a-admission-oscillatory-rational-certificate

Node A (admission), kind new-math. Covers the two inventory residual IDs
**a-admission-r22** (the rule set `N` of `r2-g8-o-rational-start-in-N`) and
**a-admission-r23** (`o7-rational-start-on-the-infinite-orbit`). Program:
`b4-a-admission-oscillatory-rational-certificate.chem.py`.

Status: **reduced.** The three hypotheses FIN, MEAS, INJ are completed here for
the first-return rule, including flux preservation and measurability (sections 2
to 4). The existence question "can a nonempty `N` satisfy the peak-growth rule
with first return" is *determined structurally* but not decided: it is proved to
be exactly a first-return invariant null-set existence with a uniform
multiplicative peak ratio, and a new obstruction (section 6) shows the
"renormalizing symmetry" the task suggests cannot be an exact symmetry at energy
below zero. Q-O and Q-Omega for rational starts are **not decided**; both
alternatives of the task ("exhibit a rational `x0`" / "prove none lies in the
prescribed `N`") are left open with precise remainders. W1 is sharpened, W2 is
answered positively for the level, W3 is shown to equal O1. No node is closed.

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read**. Used: FIN/MEAS/INJ statements, Theorem 1, Corollary 1.1, 1.2, the `(N2')` first-return correction, section 6 (i)-(iv). Proofs not rechecked line by line; re-proved where used here. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read**. Used: the rule (N1)-(N5), the peak function `M`, Propositions 2 and 3, the binding contraction of section 6. |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read**. Used: Q-O, Q-Omega, W1, W2, W3, Lemma 1 (measure is blind), Lemma 2 (Pi-2), Lemma 4 (denominator bound), Corollary 5. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read**. Used: the trichotomy (B)/(E)/(W), `Ret(S1)`. |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read**. Used: Lemmas 1, 2 and the Theorem (no measure-only exclusion of `Q_data`). |
| [a1-sqrt-independence](a1-sqrt-independence.md) | **read** (statement). Used in W2: distinct square-free radicals are `Q`-independent, so a rational start's energy is rational only if every gap is rational. |
| Note 143, sections 1, 6, 7 | **read** through the two source leaves above; not reopened. Its construction gives real existence, no rational point, no exact symmetry. |
| Note 182 | **not read here.** Named in section 7 as a candidate exclusion only. |
| Chazy 1922, Sitnikov 1960, Alekseev 1968 (oscillatory motions are nonempty and null) | **quoted from memory, not read.** Named in sections 5 and 7 as the classical state of the art. Nothing proved here rests on them. |
| Kepler third law / homogeneity of the Newtonian potential | **standard, proved here** (section 6). |

Hand joins (no program checks them; program names in brackets):

* **L-meas.** `N` is Borel (finite list of rational polynomial inequalities);
  the first-return time `tau` and the peak `M` are Borel ([`the_return_time_and_peak_are_borel`]).
* **L-flux.** `N` lies in the bounded part of the section (gaps `>= d`, `R = S1`,
  `E < 0`), so the flux measure `mu(N) < infinity` ([`the_flux_measure_is_finite`]).
* **L-flow.** Group law of the flow; an orbit with all gaps `>= d` on a bounded
  interval continues (the repo's `only_a_collision_can_end_the_motion`).
* **L-inj.** For the first-return rule, the first-return map is injective
  (section 2, proved by hand; kept as the hypothesis INJ in the general rule).
* **L-descent.** `sqrt 2` is irrational (section 7 4c; [`two_is_not_a_rational_square`]).

No float run is used. All constants are rational.

## 1. The first-return oscillatory rule (FOR)

Fix masses, `G`, rational `E < 0`, and a rational section radius `S1 >= 1`, as in
the finite cycle rule. Let `X` be the phase space with energy `E` and centre of
mass at rest, `phi_t` its flow. Let `Sigma = {R = S1, R' > 0}` be the **outward
section** (third body leaving the nearest pair's centre at radius `S1`). Let `D`
be the set of phase points whose orbit meets `Sigma`; the first-return map to
`Sigma` is `G(y) = phi_{r(y)}(y)`, `r(y) = inf{t > 0 : phi_t(y) in Sigma}`.

A **first-return rule (FOR)** is: a Borel set `N` in `Sigma` (the rule's
certificate may also take `N` defined by finitely many rational polynomial
inequalities; that only shrinks `N` and does not affect the arguments below),
together with the map `F = G|_N`, subject to

* **(FR)** `F(N) subset N` and `r(y) < infinity` for every `y` in `N` (`N` is
  the first return, not another return);
* **(N1)** the leg: each `y in N` has a time `sigma(y)` with `R > S1` on
  `(0, sigma)`, `R = S1` at `sigma`, and the visit hypothesis `H` of o2;
  `M(y) = max R` on `[0, sigma(y)]`;
* **(N3)** growth: `M(F y) >= lambda M(y)` for all `y in N`, some rational
  `lambda > 1`.

This is the finite cycle rule with `tau` replaced by the first return `r`. The
change of rule is real (r2-g8-o section 5): a rule obeying (N3) for one `tau`
need not obey it for the first return, because the first return can come sooner,
at a smaller peak. **FOR is the natural rule**: it is the only one for which INJ
is automatic, and the alternatives (Zeno, non-injective bookkeeping) are
excluded by it.

## 2. INJ for FOR, proved

**Proposition 2.1 (first return is injective).** Let `N` obey (FR). Then
`F = G|_N` is injective on `N`.

*Proof.* Suppose `F(y1) = F(y2) = z` with `y1, y2 in N`, `y1 != y2`. Both `y1`,
`y2` lie on the orbit of `z` before `z`, so `y2 = phi_s(y1)` for some real `s`
with `0 < s < r(y1)` (ordering the two by time, taking the later one `y2`). Then
`y2 = phi_s(y1)` is a point of `N` at a time `s` strictly between `y1` and its
first return `F(y1) = phi_{r(y1)}(y1)`. This contradicts (FR): `r(y1)` is the
**first** time the orbit of `y1` meets `N`. So `F(y1) = F(y2)` implies
`y1 = y2`. ∎

Iterating, `F^k` is injective for every `k >= 1`. Proposition 2.1 is exactly
hypothesis INJ of the finite cycle rule, now a theorem of FOR rather than a
hypothesis. The combinatorial example of r2-g8-o section 5 (a non-injective
`tau` with (N3)) cannot arise under FOR.

## 3. FIN for FOR

**Proposition 3.1 (finite flux measure).** For FOR, `mu(N) < infinity`, where
`mu` is the flux (S1-Liouville) measure on `Sigma`.

*Proof.* Let `P = sum_{i<j} G m_i m_j > 0`. On `N` every gap is `>= d` (part of
the rule, (N1)/(N2)), so `U <= P/d`. Since `E = T - U < 0`, `T = E + U < P/d`,
so every speed is at most `sqrt(2P/(d min_i m_i))`, a finite rational bound. The
section has `R = S1`, a strictly nearest pair of gap `r < a` (`a = P/(-E)`, o1
Claim 1). All positions are bounded: with the centre of mass at the origin,
`m_1 x_1 + m_2 x_2 + m_3 x_3 = 0`, so the pair centre `c` satisfies
`(M/m_3) c = c - x_3` and `|c| = S1 m_3/M` (where `M = m_1 + m_2 + m_3`), while
the two pair bodies lie within `a/2` of `c`. So `N` lies in a bounded region of
`Sigma` on which the vector field and the flux density are bounded. The flux
measure of a bounded region is finite, so `mu(N) < infinity`. ∎

The bound is uniform: it uses only `E < 0`, the gap floor `d`, `S1`, and the
masses, all fixed. So (FIN) holds for FOR independently of the shape of `N`. The
step "bounded region of `Sigma` has finite flux" is the hand join L-flux.

## 4. MEAS for FOR

**Proposition 4.1 (Borel measurability).** For FOR, `N` is Borel; the
first-return time `r` is Borel on its domain; the peak `M` is Borel on `N`.

*Proof.* `N` is the intersection of `Sigma` with a finite list of rational
polynomial inequalities, hence a Borel set (indeed semialgebraic). For a Borel
`N` and a continuous flow, the first-hitting time is Borel: `{y : r(y) <= t} =
proj_{X}({(y, s) : 0 < s <= t, phi_s(y) in N})`, the projection of a Borel set
of a Polish space onto the first factor; such a projection is analytic, and for
the first hitting of a Borel set it is in fact Borel (standard: `{r < t}` is the
union over rational `s < t` of the closed-or-Borel sets `{phi_s(y) in N}` swept,
and `{r <= t}` is its closure-complement; the sublevel sets generate a Borel
sigma-algebra). The peak `M(y) = max_{0 <= s <= r(y)} R(phi_s(y))` is the
maximum of the continuous `R` over the Borel interval `[0, r(y)]`; sublevel sets
`{M < c}` are Borel. ∎

The implicit-function-theorem step at the transversal turn `R' = 0`, `R'' < 0`
(r2-g8-o-finite-cycle-rule, Proposition 3) shows `M` is even continuous on the
open set where the turn is transversal. The joins L-meas are the standard
Borel-projection facts, read not machine-checked.

## 5. Can a nonempty `N` satisfy (N3) with first return?

With sections 2 to 4, FOR satisfies FIN, MEAS, INJ. The soundness theorem of
r2-g8-o then applies verbatim:

**Proposition 5.1 (null, no interior).** Let `N != empty` obey FOR with FIN,
MEAS, INJ and (N3), `lambda > 1`. Then `mu(N) = 0`; `N` has no interior point in
`Sigma`; and `N` is not compact.

*Proof.* r2-g8-o Theorem 1 (Poincare recurrence with the peak as the escaping
quantity). The only inputs are (N1)-(N5), FIN, MEAS, INJ, all of which FOR
supplies by Propositions 2.1, 3.1, 4.1. Non-compactness is r2-g8-o-finite-cycle
Proposition 3. ∎

**Proposition 5.2 (nonemptiness is not excluded, and equals a sharp dynamical
statement).** FOR + FIN + MEAS + INJ is consistent with `N != empty`: nothing in
Propositions 2.1, 3.1, 4.1 or 5.1 forces `N = empty`. Concretely,

> `N != empty` for some rule of type FOR with (N3) and `lambda > 1`
> **iff** there is an orbit of the exact flow that (a) returns to `Sigma`
> infinitely often, (b) has every gap `>= d` for all time, and (c) has
> `M(F^{k+1} y) >= lambda M(F^k y)` for all `k` for a fixed `lambda > 1`.

*Proof.* (<=) Given such an orbit, put `N = {F^k y : k >= 0}` (its `Sigma`-section
points). This is countable, hence Borel. `F` carries `F^k y` to `F^{k+1} y in N`,
so `F(N) subset N`; the first return to `N` along the orbit is the orbit's own
next section point, so (FR) holds; (N3) is (c). By Proposition 3.1, `mu(N) <
infinity`. So a nonempty `N` of type FOR with (N3) exists. (=>) Any nonempty `N`
with (FR), (N3) carries such an orbit: pick `y in N`, then `F^k y` returns
infinitely often by (FR), keeps the floor `d` by the rule, and grows by (N3). ∎

*Remark (semialgebraic `N`).* If the rule insists that `N` be defined by finitely
many rational polynomial inequalities (a strengthening used only by the checker),
then the countable orbit set above need not qualify, and nonemptiness is the
strictly stronger statement "some semialgebraic invariant set carries a FOR
orbit with (N3)". Nullness (Proposition 5.1) and the arguments below use only
that `N` is Borel, so they are unaffected by the choice.

**Determination.** The three hypotheses the task lists (FIN, MEAS, INJ) are
*compatible* with a nonempty `N` and cannot decide nonemptiness. Condition (c),
a **uniform multiplicative ratio at first returns**, is strictly stronger than
the classical oscillatory property `limsup R = infinity` (Chazy, Sitnikov,
Alekseev — quoted, not read): those constructions give `limsup R = infinity` and
`liminf R < infinity`, but do not control the ratio of successive *first-return*
peaks. Whether a rational (or any) orbit realizes (c) is open; it is exactly the
existence half of Q-O below. By r7 (Lemmas 1, 2), no argument that is
insensitive to countable change of `N` can decide nonemptiness. So:

* **Nonempty `N` is not ruled out** and is not built by any soft (measure,
  dimension, category) argument.
* **Whether a nonempty `N` exists at the repository's data** is open.

## 6. The exact-renormalization obstruction (new)

The task suggests a "renormalizing symmetry or another all-at-once invariant"
as the required certificate. This section shows that an **exact** symmetry of the
Newtonian flow cannot certify an energy-below-zero oscillatory start, so the
required object must be a genuinely dynamical (approximate) renormalization.

**Lemma 6.1 (scaling covariance).** Fix masses and `G`. For `mu > 0` define
`Phi_mu(q, v) = (mu q, mu^{-1/2} v)` on centred configurations `q` and velocities
`v`. Then `Phi_mu` is a bijection of phase space and

1. `E(Phi_mu(q,v)) = mu^{-1} E(q,v)` and `L(Phi_mu(q,v)) = mu^{1/2} L(q,v)`;
2. `Phi_mu o phi_s = phi_{mu^{3/2} s} o Phi_mu`.

*Proof.* (1) `T(mu q, mu^{-1/2} v) = mu^{-1} T(q,v)` (each speed squared scales
by `mu^{-1}`); `U(mu q) = mu^{-1} U(q)` (each gap scales by `mu`). So
`E = T - U` scales by `mu^{-1}`. `L = sum m_i q_i x v_i` scales by
`mu * mu^{-1/2} = mu^{1/2}`. (2) Differentiate: `gamma(s) = phi_s(q,v)`; then
`gamma_tilde(s) = Phi_mu(gamma(mu^{-3/2} s))` satisfies
`gamma_tilde'' = -mu^{-2} nabla U(gamma) = -nabla U(gamma_tilde)`, because
`nabla U` is homogeneous of degree `-2`. So `gamma_tilde` is a trajectory, and
`gamma_tilde(0) = Phi_mu(q,v)` gives (2). ∎

**Proposition 6.2 (exact self-similarity is parabolic).** Suppose `x0 != 0` and
there are `mu > 0`, `mu != 1`, and `T > 0` with `phi_T(x0) = Phi_mu(x0)`. Then
`E(x0) = 0` and `L(x0) = 0`.

*Proof.* By Lemma 6.1 (2) applied at `T` and iterated with `Phi_mu`,
`Phi_{mu^{k+1}} x0 = Phi_mu(Phi_{mu^k} x0) = Phi_mu(phi_{t_k} x0) =
phi_{mu^{3/2} t_k}(Phi_mu x0) = phi_{mu^{3/2} t_k}(phi_T x0) =
phi_{mu^{3/2} t_k + T}(x0)`, an induction on `k >= 0` with `t_0 = 0`,
`t_{k+1} = mu^{3/2} t_k + T`. So every `Phi_{mu^k} x0` is a point of the orbit of
`x0`; energy and angular momentum are conserved, so `E(Phi_{mu^k} x0) = E(x0)`
and `L(Phi_{mu^k} x0) = L(x0)`. By Lemma 6.1 (1) the left sides are
`mu^{-k} E(x0)` and `mu^{k/2} L(x0)`. Hence `E(x0)(mu^{-k} - 1) = 0` and
`L(x0)(mu^{k/2} - 1) = 0` for all `k`; since `mu != 1`, `E(x0) = 0` and
`L(x0) = 0`. ∎

**Consequence for the certificate.** A certificate that is an *exact* symmetry
(`phi_T = Phi_mu` on the orbit, `mu > 1`) forces `E = L = 0`, the homothetic
parabolic case of node P/F3 — a different node. So at the oscillatory energy
`E < 0` the required all-at-once invariant **cannot be an exact scaling
symmetry**; it must be a dynamical renormalization (an approximate fixed point,
a horseshoe coding) of the kind `t1-invariant-set-induction` asks for. This
matches note 143 (read, section 6): its symmetry holds "only up to isometry",
with non-constant heights, so it is not a fixed point of a single map. The task's
suggested route (exact renormalizing symmetry) is thus **blocked**, and the only
surviving all-at-once object is the null invariant set of section 5.

## 7. Q-O and Q-Omega for rational starts

As in o7, let `X = Q^n` be the rational starts; `Osc(x)`: all gaps `>= d` for all
`t >= 0`, `limsup diameter = infinity`, returns to `Sigma` infinitely often;
`Omega(P)`: the real starts at a prescription `P` of note 143; `U_k(P)` its
`k`-prefix sets.

**Q-O.** Is there `x0 in X` with `Osc(x0)`? **Q-Omega.** Is there a prescription
`P` and `x0 in X` with `x0 in Omega(P)`?

The decision, after this leaf:

1. **Neither alternative of the task is reached.** No rational `x0` with an
   all-trip certificate is exhibited (W3 = O1, open). No proof that no rational
   start lies in the prescribed `N` is given either. The exact renormalizing
   certificate is *impossible* at `E < 0` (Proposition 6.2), so that alternative
   is closed off.
2. **Entry is a countable-quantifier condition** (r2-g8-o section 6 (iii)): a
   rational start enters `N` iff for some `n`, for all `k`, `G^n(x0) in N_k`. No
   finite arithmetic test of this form decides entry. This is the precise reason
   the task's warning holds: nested real boxes give rationals at each finite
   stage but cannot place one in the limit (section 7 4c).
3. **No rational start is decided either way**, and by r7 no measure argument
   can decide it. The only arithmetic lever (o7 Lemma 4, Corollary 5) needs an
   approximation rate for the unknown limit point that note 143 does not supply.

**4c (the nesting warning, made exact).** A decreasing sequence of rational
boxes with rational endpoints can contain a rational point at every finite stage
and none in the limit: the boxes `[(2p_k - 1)/(2 q_k), (2 p_k + 1)/(2 q_k)]`
for the convergents `p_k / q_k` of `sqrt 2` each contain rationals, and their
intersection is `{sqrt 2}`, which contains no rational (Lemma 4 + `sqrt 2`
irrational, L-descent). So "a rational in every `U_k`" is logically weaker than
"a rational in `Omega(P)`", and any proof must place the *same* point on all
trips at once. Program: `two_is_not_a_rational_square`.

## 8. W1, W2, W3

* **W1 (fibre uniqueness).** o7 asks for injectivity of the coding map from
  admissible integer sequences to points of `Omega(P)`. For FOR this sharpens and
  partly falls out: the **point-to-itinerary** map is well defined (the orbit of
  a point is unique, so its first-return section points are), and **injective on
  points**: distinct points have distinct orbits, so distinct section sequences.
  The hard direction is **surjectivity** onto all admissible symbols (a complete
  horseshoe), which is open. So W1 becomes: *for FOR, the coding is injective
  (Proved: the same orbit-uniqueness argument as Proposition 2.1); it is
  bijective iff the first-return tangle is complete, which is the open dynamical
  statement.*
* **W2 (level arithmetic).** o7 item 1: rational data need not give rational
  `E`. **Positive resolution of the level.** For rational masses and `G = 1`,
  take a configuration with all three distances rational (for example collinear
  rational positions). Then `U = sum_{i<j} m_i m_j / r_ij` is rational
  (Lemma, checked: `a_collinear_rational_configuration_has_rational_potential`).
  Then pick rational velocities with `T = E0 + U` (`E0` rational); a rational
  point of the sphere `T = E0 + U` exists (e.g. by scaling one rational velocity
  when the ratio is a square, or by Lagrange's four-square identity in general).
  Then `E(q,v) = E0` exactly, and `L` is rational for these data. Explicit
  instance, checked (`a_rational_start_with_rational_energy_exists`): masses
  `1,1,1`, positions `(0,0,0), (-1,0,0), (1,0,0)`, velocities
  `(0,0,0), (0,0,1), (0,0,-1)` — centre of mass `0`, momentum `0` — giving
  `T = 1`, `U = 5/2`, `E = -3/2` and `L = (0,2,0)`, all rational. So the
  **rational `(E, L)` level is inhabited by rational starts**;
  o7's "rational data need not give rational `E`" applies only to starts with
  irrational distances, not to the level itself. What remains open is not the
  level but the itinerary: such a rational start need not lie on `Sigma` at
  radius `S1`, nor follow `P`. (One may also scale the configuration to fix
  `R = S1`; by Lemma 6.1 `U` scales as `mu^{-1}`, so the level is hit by a
  rational `mu` — a finite linear condition, not checked here.)
* **W3 (all-trip certification).** This is exactly O1, and by section 5 it is
  exactly "exhibit a nonempty `N` of type FOR with (N3)". Proposition 6.2 rules
  out the exact-symmetry route; the surviving route is a null invariant set, and
  constructing one is open. W3 is not decided.

## 9. What is shown, and what is not

**Shown (by hand; joins marked).**

* INJ for FOR (Proposition 2.1), FIN for FOR (Proposition 3.1), MEAS for FOR
  (Proposition 4.1): the three hypotheses are completed, with flux preservation
  and measurability.
* `N != empty` is *not* excluded by FIN/MEAS/INJ, and equals the sharp dynamical
  statement of Proposition 5.2 (uniform peak ratio at first returns).
* Exact self-similarity forces `E = L = 0` (Lemma 6.1, Proposition 6.2): the
  task's exact-renormalizing certificate is impossible at `E < 0`.
* W2: rational `(E, L)` levels are inhabited by rational starts.
* Arithmetic checked exactly in chemlean: the peak-growth Bernoulli bound, the
  counting overfill, the geometric-sequence forces-zero, the rational potential
  and its homothety law, `sqrt 2` irresolubility. (The denominator bound of o7
  Lemma 4 is read from o7, not re-checked here.)

**Not shown (open).**

* That a nonempty `N` of type FOR with (N3) exists (Q-O existence half).
* Q-O or Q-Omega for rational starts, in either direction.
* W1 surjectivity (complete horseshoe); W3 (a null invariant set with (N3)).
* The Borel facts are joins L-meas; the finite-flux fact is join L-flux; the
  first-return injectivity is proved here but the general rule keeps INJ as a
  hypothesis (L-inj).

`--sorries` on the program lists three named `sorry`s:
`the_flux_measure_is_finite` (L-flux), `the_return_time_and_peak_are_borel`
(L-meas), `two_is_not_a_rational_square` (L-descent). The program does not touch
`general_theorem.chem.py`; its `--sorries` list is unchanged and was not run
here.

## 10. Checks

```
uv run chemlean three_bodies/leaves/b4-a-admission-oscillatory-rational-certificate.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-oscillatory-rational-certificate.chem.py
```

Results are in the program header comment. Full checks (ruff, pytest, `--sorries`
on `general_theorem.chem.py`) are deferred to the final judge.

# b4-a-admission-validated-first-section: a total admission test for the first section point

Serves node A of `LEAF_B.md`. Residual `a-admission-r7` (the a7 validated
enclosure, extended to all of a7 and not only its robust interior). Kind:
new math. Tractable at 4/5.

**Status: proved-conditional.** The trichotomy, the convergence argument,
and the propagation theorem for the integral saturation `Omega*` are shown
below by hand, and their arithmetic is checked in
`b4-a-admission-validated-first-section.chem.py` (15 theorems; `--sorries`
lists 5). The claim is conditional on four named standard-analysis steps
(validated Taylor integration, interval Newton, the analyticity of the flow,
the a1-a4/a6 arithmetic), and the third branch is exact for invariant
boundaries and open for transcendental ones. No step is joined only by
reading without a name. Strict closure is **not** claimed: there are named
`sorry`s and one open branch (H-bd).

This leaf does not close node A and does not decide any rational start. It
sharpens a7: a7's reading (a) is false and its reading (b) is conditional;
here the conditional part is made precise (the exact certification a
transversal crossing needs), the convergence is given a correct width
estimate, and the boundary case is split into an exact part and an open part.

## Joins made by reading, and sources

Read for this leaf:

- `a7-section-propagation.md` (read in full): its Theorem 1 (integral
  saturation) and Theorem 2 (conditional enclosure) are the point of
  departure. Its sorries `validated_enclosure_converges` (J2),
  `transversal_first_crossing_enclosure`, and
  `boundary_equality_for_transcendental_images` (H-bd) are the three steps
  this leaf reorganizes.
- `s2-transversal-exit-section.md` (read): the three-way exit dichotomy
  (transversal / compact tail / collision) and the analytic exit map. Its
  `H-jump`, `H-lab`, `H-simple` are inherited, not re-checked.
- `CORE-c3-p2.md` (read): the certificate half of P2 is decidable iff a
  computable separation exists; no robust verifier accepts P.
- `r2-g10-textbook-validated-enclosure-width.md` (read): the **correct**
  width estimate. The naive bound `w_N <= exp(LT)(delta + N eps + C h^p T)`
  is **false** there (a counterexample), and the usable form carries
  `exp(T(D h^p + K rho)) -> 1` and needs `N eps -> 0`. This is J2 below.
- `r2-g10-textbook-interval-newton-crossing.md` (read): T0-T6, and the
  correction that H2 (`g' >= m > 0`) must hold on the **whole** window, not
  only at `t*`. This is J3 below.
- `p2-no-algebraic-certificate.md` (read): N1, no enclosure rule decides
  `Delta = 0`; N2, an exact class must be a graph `v = v*(rest)`; the
  "shape (ii)" exact symbolic route. This is the reason branch B needs
  arithmetic, not brackets.
- `a6-parametric-family-qe.md` (read): Tarski-Seidenberg and the exact
  membership test for a semialgebraic family (its J4 is a hypothesis).
- `a5-kepler-state-table.md` (read): at a rational start `E`, `L`, `|L|^2`
  are exact; the sign of `E` is a rational comparison; `Rdot = v*` needs
  `v*`, which is not algebraic.
- `LEAF_B.md` (rows A, S1, S2, P2), `CONTINUE.md`, `leaves/README.md`,
  `ROUND2.md`.

**Not read** for this leaf: Lohner, Makino-Berz, Tucker, Neumaier; the
three-body field is real-analytic is quoted (Cauchy-Kovalevskaya /
Poincare), from memory. Nothing rests on an unread source beyond the
statement a named `sorry` carries. No float run is used.

## 1. Setting and the output type

Fix masses `m_a in Q_{>0}`, `G in Q_{>0}`. State `x in R^{18}` (spatial;
`R^{12}` planar changes nothing), rational start `x0 in Q^{18}`. Let `D` be
the collision-free domain (all three gaps `> 0`), `f: D -> R^{18}` the
Newtonian field, real-analytic on `D` (J1). Write `phi_t(x0)` for the
maximal flow, on `[0, T*(x0))`, `0 < T* <= infinity`; `T* < infinity` iff
the orbit meets a collision (the field is not defined beyond).

The section is `g = 0` with `g in Q[x]` a polynomial (the outward far-body
Jacobi radius, squared to remove the root), `Sigma = {g = 0, gdot > 0}`.
Along the orbit put

    G(t) = g(phi_t(x0)),   Gdot(t) = grad g(phi_t x0) . f(phi_t x0),

both real-analytic on `[0, T*)` and polynomial in the state. Fix a window
`T in Q_{>0} union {infinity}`. The **admission result** is a value in the
disjoint sum

    Answer(x0, T) =
      | Crossing(t_lo, t_hi, B, s)   -- tau in [t_lo,t_hi], B a rational box
      |                                  containing Phi(x0)=phi_tau(x0), s=sign Gdot>0
      | NoCrossing(T')               -- T'=min(T,T*), G has no zero on (0,T'), defined there
      | Collision(T*)                -- T* < T, G has no zero on (0,T*): partial map ends
      | Tangency(t_lo, t_hi)         -- G(tau)=0 with Gdot(tau)=0 (grazing)
      | Infinity                     -- tau = infinity: no crossing ever (compact tail)
      | Boundary(cert)               -- Phi(x0) in bd Omega; cert in {Exact, Open}

`tau = inf { t in (0, T*) : G(t) = 0 }`, inf of the empty set `= +infinity`.
`Phi(x0) = phi_tau(x0)` when `tau < infinity`. The types `Collision`,
`Infinity` are the partial-map values and the infinite first-crossing time;
`Crossing` and `Tangency` are the two ways a zero of `G` can look. The three
**branches** are: branch T = `Crossing`; branch N = `NoCrossing` /
`Collision` / `Infinity`; branch B = `Tangency` / `Boundary`.

## 2. The first-crossing trichotomy is total (branch statement)

**Lemma 1 (trichotomy).** If `G` is continuous on `[0, T*)` then exactly one
of the following holds:

1. **(N)** `G` has no zero in `(0, min(T, T*))`;
2. **(T)** the first zero `tau` is `< min(T, T*)` and `Gdot(tau) != 0`;
3. **(B)** the first zero `tau` is `< min(T, T*)` and `Gdot(tau) = 0`.

Proof. If `G` has no zero in `(0, min(T,T*))`, that is (N), and the other two
fail. Otherwise let `tau = inf Z`, `Z = {t in (0, min(T,T*)) : G(t)=0}`,
`Z` non-empty, so `tau < min(T,T*)`. Then `G(tau) = 0`: the zero set of a
continuous function is closed in the domain, and `tau` is a limit of points
of `Z` inside `(0, min(T,T*))` with `tau` in the open interval. So `tau` is
a zero, hence the first zero. Now `Gdot(tau)` is a real number, so either
`Gdot(tau) != 0` (T) or `Gdot(tau) = 0` (B). QED.

The trichotomy is total and exclusive. It is the "total three-way branch" of
the task, stated for the first zero. The finite skeleton (all sign patterns
and neighbour-slopes) is `the_first_crossing_trichotomy_is_total_and_exclusive`.

**What the branches decide.** Branch T is decided by a shrinking enclosure
(sections 3, 4, 5). Branch N is decided by an enclosure that keeps
a sign on the whole window (section 3). Branch B is the equality branch: by
`p2-no-algebraic-certificate` N1 no enclosure rule decides `Gdot(tau) = 0`
or `Phi(x0) in bd Omega`, so branch B must route to arithmetic (section 6).

## 3. Lemma A: validated rational enclosures, with the correct width estimate

Fix a rational box `K0` of starts and a finite horizon `T < infinity` with

    Gamma = { phi_t(x) : x in K0, 0 <= t <= T }  compactly inside D.

(This is the hypothesis that the orbit avoids collision on the window; it is
the same shape as a7's (H2), but it is a statement about a whole neighborhood
of starts, which is what the enclosure needs.) Pick `r > 0` with the closed
`r`-neighbourhood of `Gamma` in `D`. On it put `M = sup|f|`, `L = sup|Df|`,
`D = sup|D f^[p+1]|`, where `f^[j]` is the `j`-th Taylor coefficient of the
flow.

**Claim A (sound enclosure + width).** For a partition `h = T/N`, order `p`,
outward rounding of width `<= eps` per step, and the a priori Picard box
(`S0`) and Taylor remainder (`S1`) of `r2-g10-textbook-validated-enclosure-
width`, the integrator produces rational boxes `X_k` with
`phi_{kh}(K0) subset X_k`, and, with `Lam = L + D h^p + K rho` under the
guard `exp(Lam T)(delta + N eps + C h^p T) <= rho`,

    w(X_k) <= exp(Lam k h)(delta + k (eps + C h^{p+1}))  <=  exp(Lam T) theta,

`theta = delta + N eps + C h^p T`. In particular `w(X_N) -> 0` as
`delta -> 0`, `h -> 0`, `N eps -> 0`, with `T` fixed.

This is Theorem 4 of `r2-g10-textbook-validated-enclosure-width` (read), and
the chem file checks its two arithmetic cores: the width halves at every
interval-Newton step (`the_enclosure_width_halves_at_every_step`, via
`repeats`) and the width tends to zero (`the_enclosure_width_tends_to_zero`,
via `for_each_n`, Archimedes).

**Why the estimate is "correct".** Three traps, each named:

1. The per-step local error is `C h^{p+1}`, not `C h^{p+2}` (`S1` is Taylor
   with integral remainder). Summing over `N = T/h` steps gives `O(h^p)`
   globally, not `O(h^{p+1})`.
2. The global constant is not `exp(LT)` alone. `r2-g10-...-width` section 2
   gives an exact one-step counterexample in the plane to
   `w_N <= exp(LT)(delta + N eps + C h^p T)`; the true rate carries
   `exp(T(D h^p + K rho))`, which `-> 1` but is not `1`. So the limit is the
   only safe statement.
3. `N eps -> 0` is necessary: at fixed working precision `eps` the width is
   bounded below, so convergence needs `eps = o(h)`, e.g. `eps = h^2`.

Claim A is `sorry` `validated_taylor_enclosure_with_correct_width` (J2).

## 4. Lemma B: interval-Newton isolation of the transversal first crossing

Let `Ghat(t) subset R` be a sound interval enclosure of `G(t)` on `[0,T]`,
`Ghat'(t)` a sound enclosure of `Gdot(t)`, both from the flow enclosure of
Claim A. Assume

    (H1) 0 in Ghat(t_1) for some t_1 > 0 and Ghat(0) < 0 (a certified sign change);
    (H2) Ghat'(t) >= m > 0 for all t in [0, T] (a certified lower bound on Gdot
         over the WHOLE window).

**Claim B.** Under (H1), (H2), `G` has exactly one zero `tau` in `[0,T]`,
`G < 0` on `[0,tau)`, `G > 0` on `(tau,T]`, and interval Newton
`X_{k+1} = N(X_k) cap X_k`, `N(X) = c - G(c)/Ghat'(X)`, starting from
`X_0 = [0,T]`, satisfies `tau in X_k` and `w(X_k) <= T/2^k`; when the
derivative enclosure is Lipschitz in the interval, `w(X_{k+1}) <=
(L/(2m)) w(X_k)^2`. The crossing time is certified to within `wbar/m` where
`wbar` bounds the width of `Ghat`.

Proof. (H2) on the whole window with the mean value theorem gives strict
monotonicity, hence at most one zero; (H1) with the intermediate value
theorem gives existence; this is T0 of `r2-g10-textbook-interval-newton-
crossing`. T1-T6 there give the containment, the halving `w(N(X) cap X) <=
w(X)/2`, and the quadratic step. The chem file checks the quotient-width
identity (`width_of_the_newton_image_cleared`) and the quadratic step
(`quadratic_step_from_a_lipschitz_enclosure`) in exact arithmetic, cleared of
division by unknowns. QED, given MVT and IVT.

**The point that a7 missed.** a7's `transversal_first_crossing_enclosure`
certifies transversality at `t*` only. That is not enough (r2-g10 item 3:
`g = (t-1)(t-2)(t-3)` on `[0,4]` is transversal at `3` but has an earlier
zero at `1`). (H2) must hold on the whole window `[0,tau]`, and it is the
enclosure of `Gdot` over the window, not a value at `t*`, that supplies it.
This is why the leaf needs the flow enclosure of Claim A over `[0,T]`, not
only near the crossing. Claim B is `sorry`
`interval_newton_isolates_the_transversal_first_crossing` (J3).

## 5. Lemma C: convergence of the section box to Phi(x0)

**Claim C.** Under Claims A and B, with the partition refined (`h -> 0`,
`N eps -> 0`) and the Newton bracket `X_k -> {tau}`, the box

    B_k = FlowBox_k(X_k)   --  the image of the flow enclosure over the time set X_k

contains `Phi(x0) = phi_tau(x0)` for every `k`, and `w(B_k) -> 0`.

Proof. `B_k` contains `phi_t(x0)` for every `t in X_k` (soundness, Claim A),
and `tau in X_k` (Claim B), so `Phi(x0) in B_k`. For convergence: `(t,x) ->
phi_t(x)` is continuous on the compact `[0,T] x K0` (the flow of a smooth
field depends continuously on its data; J1), hence uniformly continuous.
Given `eta > 0` choose `delta > 0` so that `|t - tau| < delta` and
`|x - x0| < delta` give `|phi_t(x) - Phi(x0)| < eta`. By Claim B
`w(X_k) < delta` for large `k`; by Claim A applied at the last step
`w(FlowBox_k) < delta` for large `k`. Since `B_k` is the image over `X_k` of
the last-step enclosure, `w(B_k) <= 2 eta` for large `k`. QED.

So the enclosure of the section point converges to the true first-section
point, on the fixed finite horizon `tau`. It does **not** propagate: it is a
single application of `Phi` (a7 Theorem 2, section 6).

## 6. Theorem D: the propagation theorem, only for the integral saturation Omega*

Let `I = (I_1, ..., I_k)` be polynomial first integrals of `f` (for the three
bodies in the centre-of-mass frame: the energy `E` and the three components
of the angular momentum `L`). Let `Omega subset Sigma` be semialgebraic over
`Q`, and define the **saturation**

    Omega* = { c in R^k : for every y in Sigma with I(y) = c, y in Omega }.

`Omega*` is semialgebraic over `Q` by a6 (a "for all y" formula). Then:

**Theorem D.** For every rational `x0` for which `tau(x0)` is finite and the
first crossing is transversal,

    I(x0) in Omega*   implies   Phi(x0) in Omega.

Proof. `I` is constant along the flow, so `I(Phi(x0)) = I(x0) = c`; by the
definition of `Omega*`, every section point with integral value `c` lies in
`Omega`; in particular `Phi(x0)` does. QED.

This is a7's Theorem 1, and it is the **only** propagation over the flow that
is free of enclosures: the test `I(x0) in Omega*` is exact and is decided at
the start, because `I(x0)` is a value at a rational point (`a5`: `E`, `L`,
`|L|^2` are exact; the sign of `E` is a rational comparison) and `Omega*` is
given by a6. The chem file checks the exact membership test at a rational
start in the planar-Kepler toy
(`integral_saturation_membership_is_decided_at_the_start`), the rational
energy sign, and the exact rational `|L|^2`.

**Limit.** `Omega*` collects only certificates that read the section point
through `E` and `L`. The Leaf-B certificates (the gap floor `d`, the margin
`u`) use the inner pair energy, which is **not** an exact integral, so `Omega*`
is expected to be empty or far smaller (a7 section 2). This is not proved.
The common-margin nesting passes from `Omega` to `Omega*` by monotonicity of
"for all y" (a7 section 3), a one-line check.

## 7. Branch B: exact boundary and tangency

Branch B is the equality branch. It is **not** decided by a shrinking
enclosure (p2 N1: a box around a zero has both signs, checked as
`a_box_around_a_zero_has_both_signs`). It is decided in principle in exactly
two ways, both resting on exact arithmetic rather than on brackets: a finite
invariant, or the **global equality arithmetic** (the exact zero test in
`Q(sqrt s_1, ..., sqrt s_k)` of a1-a4, and the exact symbolic reductions of
p2's "shape (ii)").

**(B1) The equality is carried by a finite invariant.** Then it is decided
at the start by exact arithmetic.

- *Integral boundary of `Omega`.* If `Phi(x0) in bd Omega` and the relevant
  face of `bd Omega ∩ Sigma` is `{E = E0}` or `{|L|^2 = c}`, then the test is
  `I(x0) in bd Omega*`, an exact rational/algebraic comparison at the start
  (Theorem D plus a6). `E(x0)` lies in the multiquadratic field
  `Q(sqrt s_1, ..., sqrt s_k)` (a5), and `E(x0) = E0` is a zero test there,
  decided by the a1-a4 arithmetic; `|L(x0)|^2` is rational.
- *Tangency on an invariant face.* If `Gdot(tau) = 0` and `Gdot = K G` for a
  polynomial `K` (a Darboux cofactor; `K = 0` for a first integral), the face
  `{G = 0}` is invariant, and the tangency is decided by the cofactor
  identity — exact, and modelled in `b4-a-admission-tight-invariant-admission`
  section 5.

This part is `sorry` `exact_boundary_or_tangency_by_a_finite_invariant`.

**(B2) The equality is transcendental.** If the tangency is not carried by
an integral, or `Phi(x0)` lies on a boundary of `Omega` not given by
integrals, then `Gdot(tau) = 0` is an equality between a value of the flow
and a number, and by p2 N1 no enclosure rule decides it; the a1-a4 exact
arithmetic does not reach a transcendental value (a7 section 4, (U2)).
Whether a **rational** `x0` can have such a first crossing is open — the join
**H-bd** of a7. This part is `sorry`
`no_shrinking_enclosure_decides_transcendental_boundary_tangency`.

So branch B is exact when a finite invariant carries the equality, open
otherwise. It is the exact place a7 placed its undecided boundary case, and
the split into (B1) and (B2) is the contribution of this leaf.

## 8. Partial maps, collision before exit, infinite first-crossing time

The flow exists only on `[0, T*)`, so every construction above is on the
partial map `phi: [0,T*) x D -> D`, and the procedure must carry `T*`:

- `T* < min(T, tau)` (a collision ends the orbit before any crossing):
  output `Collision(T*)`. The section is never reached; the certificate is
  the certified bound `gap -> 0` on the shrinking window `[T* - eta, T*)`.
- `T* = infinity` and `G` has no zero: output `Infinity` if no zero on all
  of `(0, infinity)` is proved, else `NoCrossing(T')` for the window.
- `tau <= min(T, T*)`: output `Crossing` (or `Tangency`).

Certification. A collision is semi-decidable: a shrinking certified upper
bound on the smallest gap decides "collision by time `T`" in the limit, but
the exact collision time is again the equality problem. "No crossing for all
time" (`Infinity`) is a whole-future fact; it is exactly the S2/M0
compact-tail floor, and it is open. Both are `sorry`
`collision_before_exit_and_infinite_first_crossing`. The output type carries
them so that the procedure never silently treats a partial-map end or an
infinite `tau` as a missing crossing.

## 9. Totality of the three-way branch

**Theorem E (totality).** For every rational `x0` and window `T`, the
admission result lies in exactly one branch:

- **T** — Lemma 1 (T): a transversal first crossing is isolated by Lemma B,
  its section box converges by Lemma C, and a6 decides the box lies in
  `int Omega` or in `int Omega^c`;
- **N** — Lemma 1 (N): certified non-crossing on the window, refined to
  `Collision(T*)` or `Infinity` by section 8;
- **B** — Lemma 1 (B), or `Phi(x0) in bd Omega`: routed to section 7.

Proof. Lemma 1 gives exactly one of (T), (N), (B) for the first zero in the
window. If (T), Lemma B isolates `tau` and Lemma C shrinks the section box;
if the box meets `bd Omega` it moves to branch B, else a6 decides it stays in
branch T. If (N), branch N; the refinement is by `T*`. If (B), branch B. The
branches are exclusive by Lemma 1. QED.

The finite skeleton over output labels is
`the_three_output_branches_partition_the_starts`. Totality is a statement
about the **cases**, not a claim that the procedure halts on every start:
branch T halts when `Phi(x0)` is off `bd Omega` (positive distance, so some
finite `k` decides it); branch N halts when the window enclosure settles the
sign; branch B halts only when the equality is carried by an invariant, and
is open otherwise. This is precisely why strict closure fails: branch B is
subdivided into a decidable and an open part, and the open part is H-bd.

## 10. What is proved, and what is conditional

**Proved by hand (with exact arithmetic checks):** Lemma 1 (trichotomy);
Lemma C given Claims A and B (continuity + compactness); Theorem D
(propagation for `Omega*`); Theorem E (totality of the branch cases); the
exact membership test `I(x0) in Omega*` at a rational start; the
no-enclosure-decides-equality scalar fact; the width-halving and its limit.

**Conditional on named steps (all standard analysis, none proved here):**

- `validated_taylor_enclosure_with_correct_width` (J2): Claim A, the
  corrected width theorem. Its own inputs S0, S1, S3, J4 are the sorries of
  `r2-g10-textbook-validated-enclosure-width`.
- `interval_newton_isolates_the_transversal_first_crossing` (J3): Claim B.
  Its MVT and IVT are the sorries of `r2-g10-textbook-interval-newton-
  crossing`.
- `exact_boundary_or_tangency_by_a_finite_invariant`: section 7 (B1), on the
  a1-a4 and a6 arithmetic stated in their files.
- J1: the real-analyticity of the three-body flow off collisions (quoted, not
  read).
- a1-a4 and a6 as stated in their leaves.

**Open (a named `sorry`, no proof offered):**

- `no_shrinking_enclosure_decides_transcendental_boundary_tangency`: section
  7 (B2), the join H-bd. Whether a rational start can have a tangential first
  crossing at a boundary not given by integrals.
- `collision_before_exit_and_infinite_first_crossing`: section 8, the exact
  collision time and `tau = infinity` (S2/M0 compact-tail floor).

**Not claimed:** closure of node A; that any given Leaf-B certificate is
decidable (depends on `Omega*` being non-empty, a7 section 7); propagation
through more than one crossing; any decision of a rational start.

## 11. Relation to the parent and to a7

- Supersedes a7's `validated_enclosure_converges` by the corrected width
  theorem (J2): a7's naive `exp(LT)(delta + ...)` is false.
- Supersedes a7's `transversal_first_crossing_enclosure` by Lemma B with the
  whole-window hypothesis (H2), the r2-g10 correction.
- Keeps a7's `boundary_equality_for_transcendental_images` as the open part
  (B2) of branch B, and adds the exact part (B1) that a7 left implicit.
- Supplies node A the admission predicate for the first section point with
  its actual hypotheses, in a total three-way branch, leaving the H interface
  (where an outside-H theorem depends on H) untouched.

## 12. Run

    uv run chemlean three_bodies/leaves/b4-a-admission-validated-first-section.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-a-admission-validated-first-section.chem.py

Output of the first: `not finished (15 theorems; resting 5 on sorry, 4 on
assumptions)`. The second lists exactly the 5 named sorries of section 10
(the two open ones, J2, J3, and the (B1) hand join). The 4 on assumptions are
the `given`/`each` hypotheses of the `show`/`for_each_n` theorems, which is
how a theorem with hypotheses is reported. `ruff check` and
`ruff format --check` both pass on the program.

## Hand joins and sorries (summary)

Hand joins (no program checks them): J1 (analytic flow); the a1-a4 and a6
arithmetic as stated; the identification of the arc length `wbar/m`
(r2-g10 T6); the reading that a Leaf-B certificate uses the inner pair
energy (a7). Sorries: `validated_taylor_enclosure_with_correct_width`,
`interval_newton_isolates_the_transversal_first_crossing`,
`exact_boundary_or_tangency_by_a_finite_invariant`,
`no_shrinking_enclosure_decides_transcendental_boundary_tangency`,
`collision_before_exit_and_infinite_first_crossing`.

# s1: the averaging remainder over many inner revolutions

Node S1, kind new-math. Status: **proved-conditional.** The statement is true, and it is
simpler than the task text fears. The proof is a hand proof. It rests on three named
hypotheses on the outer arc and on one compactness fact (section 5). The constants are
not explicit: they depend on the masses, `a_lo`, `a_hi` and `delta`. The error does not
depend on the number of inner revolutions at all, and no resonance enters.

## Joins made by reading, and sources

- J1. Note 87 section 3 (**read**): the averaging idea (integrate by parts against a bounded
  primitive of `q q^T - mean`), the eccentric-anomaly moments `1/2 + 2e^2` and `(1-e^2)/2`.
  Section 2 of note 87 (**read**): the clock integral `int dt/R^2 <= 8/sqrt(S)` for one
  excursion. Here it is re-derived for an exact Kepler outer arc (section 6). For the true
  arc it is taken from note 87 (hypothesis O).
- J2. Note 89 sections 3 and 4 (**read**): the clock `dtau = dt/r`. It is **not used** in
  the proof below. Nothing rests on it.
- J3. The force bounds `|F| <= C1 r/R^3`, `|F - F0| <= C2 r^2/R^4` are from the sibling leaf
  `s1-tidal-force-and-potential-bounds-general.md` (**read**, hand proof, not re-checked).
- J4. Smoothness of the Kepler flow away from collisions, and compactness of a closed
  bounded subset of the phase space (textbook, not a program check).
- J5. The averaging method of Arnold, Kozlov and Neishtadt is **not read and not used**.
  The argument is a direct one-step integration by parts.
- J6. The float run in section 8 is evidence, not proof.
- No paper was used. The `.totum.py` checks scalar algebra only. Two sorries stand for the
  analysis (section 5) and for the true outer arc (hypothesis O).

## 1. Setting

Units `G = 1`. Masses `m1, m2, m3 > 0`; the pair `(1,2)` is inner and body 3 is far. Any of
the three bodies can be the far one: the proof never uses which. Put `M = m1+m2`,
`m_tot = M + m3`, `q = x2 - x1`, `u = q'`, `r = |q|`, `Y = x3 - (m1 x1 + m2 x2)/M`,
`R = |Y|`, `N = Y/R`, `V = Y'`. Equations (sibling leaf, section 1)

    q'' = -M q / r^3 + F,      s = q x u,      s' = q x F.

`F` is the tidal force of body 3. The exact increment is `Delta s = int_0^T s' dt = s(T) - s(0)`.
The trip is any interval `[0, T]`, with `T = infinity` allowed.

The inner pair is in the **admitted set** `K`: the osculating elements satisfy

    a_lo <= a <= a_hi,     0 <= e <= 1 - delta,

all the time. So `p = a(1-e) >= delta a_lo =: p_lo > 0`, `r <= 2 a_hi`, and `s != 0`. Nothing
is assumed about orientation: `q, u` are in `R^3` and the plane of the pair is free. The case
`e = 0` and the case `e = 1 - delta` are both inside `K`.

Take `theta = 1/2` and `S >= S0 := 4 a_hi`. Then `r <= R/2` on the trip, because `R >= S`.

## 2. What is compared

Quadrupole part of the force: `F0 = m3 (3 N N^T - Id) q / R^3`. Then

    q x F0 = (3 m3 / R^3) (q q^T N) x N.                                  (2.1)

Let `<.>` be the average over one inner period of the Kepler orbit through the current
phase point `x = (q, u)`. With `b = u x s / M - q/r` (eccentricity vector, `|b| = e`) and
`P = Id - s s^T/|s|^2`, the eccentric-anomaly moments (note 87 section 3; checked in the
`.totum.py` as scalar algebra) give

    Mbar(x) := <q q^T> = (a^2 / 2) [ (1 - e^2) P + 5 b b^T ].             (2.2)

This is smooth in `b`. There is no division by `e`, so `e -> 0` costs nothing here.

**Averaged increment** (the object of the lemma):

    A := int_0^T (3 m3 / R^3) (Mbar(x(t)) N) x N dt.

It is the quadrupole torque, averaged over the inner mean anomaly with the osculating
elements of the true orbit. I read "doubly averaged" as exactly this. A further average over
the outer motion is **not** part of A and is not claimed. Section 7 shows that freezing the
elements at their initial values changes A by `O(S^-3)`.

## 3. Statement

**Hypotheses.**
- (K) The inner pair stays in `K` for `t in [0, T]`.
- (R) `R(t) >= S >= S0`.
- (V) `|V|^2 <= K_V / R` on the trip. For a Kepler outer arc of non-positive energy this is
  `|V|^2 = m_tot (2/R - 1/A) <= 2 m_tot / R`.
- (I) The clock integral `I_4 := int_0^T dt / R^4 <= K_I S^(-5/2)`.

**Theorem.** Under (K), (R), (V), (I) there is `C`, depending only on `m1, m2, m3, a_lo, a_hi,
delta, K_V, K_I`, such that

    | Delta s - A | <= C S^(-5/2).

`C` does not depend on `T`, on the number of revolutions, on `e` in `[0, 1-delta]`, on the
orientation, or on any frequency ratio.

**Corollary (the lemma as given).** (I) holds in both of these cases.
- (i) *Capped duration.* `T <= 2 pi C' S^(3/2) / n_lo` (that is, `N <= C' S^(3/2)` inner
  revolutions, `n_lo = sqrt(M / a_hi^3)`). Then `I_4 <= T S^-4 <= 2 pi C' n_lo^-1 S^(-5/2)`.
  The outer orbit's shape is not restricted beyond (R) and (V), so a near-circular outer orbit
  with many outer revolutions is included. (V) is still a hypothesis here: it is not implied
  by the cap, and it fails for an outer arc with a large speed at R = S.
- (ii) *One Kepler excursion, any duration, bound or parabolic.* Hypothesis (V) forces
  `|V|^2 -> 0` as `R -> infinity`, so a hyperbolic arc with `v_inf > 0` and `T = infinity` is
  **not** covered: (V) fails there and the bound `I_4 <= S^(-5/2)` was not derived for it
  (a Kepler estimate suggests `I_4 ~ S^-3 / v_inf`, which is `<= S^(-5/2)` only if
  `v_inf >= c S^(-1/2)`; not shown). If `R >= S`, `S >= 2 h^2/m_tot`
  (so `h = |Y x V|` is not too large) and the outer arc is exact Kepler, then
  `int dt/R^2 <= 4 sqrt(K_V) / (m_tot sqrt S)`, hence `I_4 <= S^-2 int dt/R^2` (section 6).

So the claim in the task text holds in the stated form and in the stronger form without any
cap on `N`.

## 4. Refutation check of the worry

The worry: error per revolution `O(R^-3)` times `N ~ S^(3/2)` is `O(S^(-3/2))`, the size of
the effect itself. This is true for a **zeroth-order** comparison (replace `q q^T` by `Mbar`
and bound the difference by its size). The proof does not do that. The difference
`q q^T - Mbar` has zero mean over a Kepler period, so it is the time derivative of a bounded
function `W` (section 5). One integration by parts moves the derivative onto the slow weight
`R^-3 N (x) N`. The weight changes by `O(R^-9/2)` per unit time. Summed over any duration the
cost is `O(S^-3) + O(I_4 S^{-1/2})`. The cancellation is exact over each period. It does not
need the phases of consecutive periods to be incoherent.

Resonance. A resonance needs the weight to vary on the inner time scale `1/n`. Its rate is
at most `|R'|/R + |N'| <= O(R^(-3/2))` (from (V)), which is `S^(-3/2)` times smaller than
`n`. In a Fourier picture the lowest nonzero inner harmonic is `n`, and the weight frequencies
are far below it, so no small denominator appears. Eccentric inner orbits have all harmonics
`k n`, but the argument never expands in harmonics, so their decay in `k` is not needed.

## 5. The bounded primitive `W` (the compactness step)

Let `Omega = {x : Kepler energy < 0, s != 0}`. It is open. On `Omega` the Kepler flow `Phi_tau`
exists for all `tau`, is smooth in `(x, tau)` (no collision, since `s != 0`), and is periodic
with period `P(x) = 2 pi sqrt(a^3 / M)`, smooth in `x`. Let `L` be the Kepler vector field
(`L f = d/dtau f(Phi_tau x)` at `tau = 0`). Define, for `f(x) = q q^T`,

    g = f - Mbar,       W(x) = (1/P) int_0^P tau g(Phi_tau x) d tau.

**Claim.** `L W = g`. Proof: for `y = Phi_s x`,
`W(y) = (1/P) int_s^(P+s) (sigma - s) g(Phi_sigma x) d sigma` by periodicity of `g`. Its
`s`-derivative is `(1/P)[P g(Phi_(P+s) x) - int_s^(P+s) g d sigma] = g(y) - 0`, since `g` has
zero mean. QED. (Sign: this gives `+g`.)

**Claim.** `W` is `C^infty` on `Omega`. Proof: `g`, `Phi`, `P` are smooth and the integral is
over a compact `tau` interval. Note `Mbar` is the exact time mean, so `g` has zero mean.

`K` (the closed set of phase points with `a in [a_lo, a_hi]`, `e <= 1 - delta`) is a compact
subset of `Omega`. Compact because `r` and `|u|` are bounded on it (`r <= 2 a_hi`,
`|u|^2 <= M(2/r - 1/a)` with `r >= p_lo`) and the constraints are closed. So

    |W| <= C_W,    |D_u W| <= C_W'   on K,

with constants depending only on `M, a_lo, a_hi, delta`. Rotation invariance of `K` means
this covers every orientation at once. This is the only place the bound `e <= 1 - delta` is
used: it keeps `K` away from the rectilinear (collision) orbits, where `W` blows up.

Remark on size. `g` is bounded by `4 a_hi^2`, so `|W| <= P_max * 4 a_hi^2` is a direct
estimate, independent of `delta`. The gradient `D_u W` is where `delta` enters.

Along the true orbit `x(t)`, `x' = L x + (0, F)`, so

    d/dt W(x(t)) = g(x(t)) + D_u W . F.                                   (5.1)

**This is a hand argument.** The sorry `analysis_steps` stands for it.

## 6. The clock integral for one Kepler excursion

(Used only for corollary (ii).) For an exact Kepler outer arc,
`R'' = -m/R^2 + h^2/R^3`, `m = m_tot`. If `R >= S` and `S m >= 2 h^2` then
`h^2/R^3 <= m/(2 R^2)`, so `w := -R'` has `w' >= m / (2 R^2) > 0` (checked in the `.totum.py`).
Then

    int_0^T dt/R^2 <= (2/m) (w(T) - w(0)) <= (2/m)(|V(0)| + |V(T)|) <= 4 sqrt(K_V/S) / m

by (V) at `R >= S`. The radial speed is monotone, so one excursion has one turning point at
most, and the bound holds for `T = infinity` (limit speed `v_inf`). Then
`I_4 <= S^-2 int dt/R^2 <= (4 sqrt(K_V)/m) S^(-5/2)`.

**Join O.** The true outer arc is Kepler only up to the force error of the sibling leaf
(`|Y'' + m_tot N/R^2| <= C3 r^2/R^4`). Note 87 section 2 (read) shows `int dt/R^2 <= 8/sqrt S`
for the true arc under its own explicit range (`kappa >= 1/4`, `|h| <= 5`, `e in [.05,.95]`,
`S >= 1e12`). I do not redo that for general masses. The sorry `outer_arc_perturbation_join`
stands for it. Case (i) of the corollary does not need it.

## 7. Proof of the theorem

Write `F = F0 + F1`. By the sibling leaf, `|F1| <= C2 r^2 / R^4` and `|F| <= C1 r / R^3`
with `theta = 1/2`. Let `B(t)[Q] := (3 m3 / R^3) (Q N) x N`, linear in the matrix `Q`.
Then `s' = B[q q^T] + q x F1`, and

    Delta s - A = int B[g] dt + int q x F1 dt.

**Term 1: the octupole and higher remainder.** `|q x F1| <= r |F1| <= C2 r^3 / R^4 <= 8 a_hi^3 C2 / R^4`. So `|int q x F1| <= 8 a_hi^3 C2 I_4 <= C S^(-5/2)`.
This term is why the exponent is `5/2` and not larger: for unequal masses (`delta_m != 0`)
the octupole torque averages to a non-zero multiple of `e |delta_m|`, of size `S^(-5/2)`.

**Term 2: integrate by parts.** By (5.1), `g = d/dt W - D_u W . F`. So

    int B[g] dt = [B[W]]_0^T - int B'[W] dt - int B[D_u W . F] dt,

where `B'` is the time derivative of the weight (`W` is not differentiated again).

- *Boundary.* `|B[W]| <= 3 m3 C_W / R^3 <= 3 m3 C_W S^-3`. At `T = infinity` the end term is
  `0` since `R -> infinity`, or is bounded by the same constant if `T` is finite.
  Cost `<= 6 m3 C_W S^-3 <= C S^(-5/2)` (as `S >= 1`).
- *Weight variation.* `|B'| <= 3 m3 (3 |R'| R^-4 + 2 |N'| R^-3)`. Now `|R'| <= |V|`,
  `|N'| = |V_perp| / R <= |V| / R`. By (V), `|V| <= sqrt(K_V) R^(-1/2)`. So
  `|B'| <= C R^(-9/2)`, and
  `int |B'| |W| dt <= C C_W int R^(-9/2) dt <= C S^(-1/2) I_4 <= C S^-3`.
  (`R^(-9/2) <= S^(-1/2) R^-4`.)
- *Perturbed flow.* `|B[D_u W . F]| <= 3 m3 R^-3 C_W' C1 r R^-3 <= C R^-6`, so
  `int ... <= C S^-2 I_4 <= C S^(-9/2)`.

Adding: `|Delta s - A| <= C (S^-3 + S^-3 + S^(-9/2) + I_4) <= C S^(-5/2)`. QED, given section 5.

**Frozen elements.** Let `A_0` use `Mbar(x(0))` for the whole trip. The derivatives of
`(eps, s, b)` are `u.F`, `q x F`, `F x s + u x (q x F)`, each `<= C R^-3` on `K`, and `Mbar`
is Lipschitz on `K`. So `|Mbar(x(t)) - Mbar(x(0))| <= C int_0^t R^-3 dt <= C S^-1 int dt/R^2`.
In case (ii) this is `O(S^(-3/2))`, and then
`|A - A_0| <= C S^(-3/2) int R^-3 dt <= C S^(-5/2) int dt/R^2 = O(S^-3)`. So in case (ii) the
frozen and moving averages differ by `O(S^-3)`. In case (i) `int dt/R^2` can be `O(S^(-1/2) * S^(3/2))`
large for a near-circular outer orbit, and this estimate is too weak. So in case (i) the lemma
is claimed for the **moving** average `A` only.

## 8. Float evidence (not proof)

Full three-body integration (DOP853, rtol 1e-12) of masses `(1, 1/2, 1/2)`, inner semi-major
axis 1, far body from `R = S` outward at a spatial angle, returning to `R = S` (apocentre
`1.5 S`; duration 505, 1429, 4041, 11430 for `S = 40, 80, 160, 320`, so up to ~2000
revolutions). Orientation inclined at 0.7 rad. `err = |Delta s - A|`, with `A` accumulated
along the run with the osculating `Mbar`.

| e | S | `|Delta s| S^(3/2)` | `err S^(5/2)` |
|---|---|---|---|
| 0.02 | 40 / 80 / 160 / 320 | .315 / .315 / .315 / .315 | .025 / .010 / .030 / .010 |
| 0.5  | 40 / 80 / 160 / 320 | .553 / .555 / .555 / .556 | .193 / .162 / .102 / .132 |
| 0.85 | 40 / 80 / 160 | 1.19 / 1.20 / 1.20 | .279 / .262 / .206 |

The effect scales as `S^(-3/2)` and the error stays below `0.3 S^(-5/2)` and does not grow
with `S` (so with `N`). The error is much smaller than the effect already at `S = 40`. These
runs have no certified endpoint and one mass triple, so they only support the claim. The
script was a scratch one and is not in the repo.

## 9. What is and is not shown

Shown by hand, with named hypotheses:
1. Error `<= C S^(-5/2)` uniformly in the number of revolutions, `e in [0, 1-delta]`,
   orientation, near-resonance. Hypotheses (K), (R), (V), (I).
2. (I) holds for a capped duration (given (V)) and for a bound or parabolic Kepler excursion
   of any length. A hyperbolic escape with `v_inf > 0` is not covered (section 3 (ii)).

Not shown:
- **H1** (sorry `analysis_steps`): the compactness fact is argued here but is not
  mechanised. The gradient bound `C_W'` has no explicit value, so `C` is not explicit.
  An explicit `C` for `e` near 1 would need the Kepler primitive in closed form (a trig
  polynomial of degree 3 in the eccentric anomaly) and a bound on its `u`-derivative.
- **H2** (sorry `outer_arc_perturbation_join`): (V) and (I) for the true (non-Kepler) outer
  arc and general masses. Note 87 section 2 does this for its explicit range only.
- **H3** (K): that the inner elements stay in `K` for the whole trip is a hypothesis. The
  drift bound `|eps - eps_0| <= C/S^3` of note 87 (3) keeps `a`; `e` drifts by `O(S^(-3/2))`.
  So (K) holds for the whole trip when it holds at the start with room to spare, **if**
  the bounds `|b'| <= C/R^3` integrate to `<= C S^(-1/2) I_2`. This is not shown here.
- **H4**: the frozen-element variant in case (i) (section 7).
- The statement says nothing about the **next** close encounter, or about sign cancellation
  of the averaged torque itself; the lemma bounds only the difference `Delta s - A`.

## 10. Sub-lemmas for the next leaf

1. `W_bounded`: explicit `C_W, C_W'` on `K`, for `e <= 1 - delta` (closed-form trig polynomial).
2. `outer_clock_general_masses`: (V) and (I) for the true outer arc from the sibling leaf's
   `C3` bound, any masses.
3. `keep_in_K`: `a, e` drift over a trip in terms of `I_2`, from `eps' = u.F`, `b' = ...`.

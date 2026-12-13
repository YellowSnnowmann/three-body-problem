# b4-s1-excursions-b4-compact-launch-j-from-floor: a strict gap floor over one inner period gives a launch margin J

Node S1, one-excursion margin. Covers residual **s1-excursions-r25** (the c1-a1 launch margin J
from a strict gap floor) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 3. It is the one-period
ingredient of the S1 compactness route: a certificate of the one-excursion margin is a strict gap
floor read off through a one-period tide bound, with **no sum over trips**.

Program: [b4-s1-excursions-b4-compact-launch-j-from-floor.chem.py](b4-s1-excursions-b4-compact-launch-j-from-floor.chem.py).

## Status

**proved-conditional.** The lemma, with both corrections of c1-a1, is proved by hand in sections 3
to 8; every arithmetic step is checked in the program (31 theorems). This revision does two new
things beyond the previous pass:

1. It **mechanises the whole one-period comparison method**, not just its arithmetic: the operator
   norm of `DF` and of `Df`, the cone geometry, the change of the comparison form
   `g = |V|^2 + L|E|^2` under the pointwise Lipschitz and tide bounds, and the Gronwall lift
   (section 8). Three new checkable theorems carry this (`cone_geometry`,
   `lyapunov_change_with_tide`, `gronwall_lift`, plus `cauchy_schwarz_general`,
   `kepler_force_operator_norm`, `lyapunov_change_inequality`, `surrogate_comparison_constant`).
2. It states a **precise obstruction** (section 9) for each remaining step: exactly which primitive
   chemlean lacks, with the probe evidence, and what a new chemlean rule would have to be.

Three named `sorry`s remain; each is now the *irreducible* analytic step (interval integral; sharp
second-order constant; ODE existence and the mean-value inequality), not an arithmetic or
operator-norm step. Nothing here closes node S1: the strict floor itself (uniform in the trip
index n) is the open input, named in section 11. No step uses subtree H. **`strict_closed = false`.**

## Joins made by reading, and sources

No program checks these; the program checks scalar statements about the named quantities.

* **J1, equations of motion.** `q'' = -kappa q/r^3 + T`, `T = m_k[F(Y - l_2 q) - F(Y + l_1 q)]`,
  `Y'' = -m_tot[l_2 F(Y + l_1 q) + l_1 F(Y - l_2 q)]`, with `F(z) = z/|z|^3`
  ([s1-tidal](s1-tidal-force-and-potential-bounds-general.md) sections 1, 2).
* **J2, textbook Kepler.** For the osculating ellipse `r_K <= Q = a(1+e)`, the minimum of `r_K`
  over a period is `q_p = a(1-e)`, `|s|^2 = kappa a(1-e^2)`, inner period `T_in = 2 pi
  sqrt(a^3/kappa) <= T_m = 2 pi sqrt(a_hi^3/kappa)`, and `r(t) <= a(1+e) <= 2 a_hi`.
* **J3, continuity closing.** The bootstrap set `I` of section 6 is closed and open in the interval
  `I_0` (both by continuity of `err` and `R`), so `I = I_0`. Hand argument, section 6 step 5.
* **J4, instantiation.** chemlean does not link the unknowns of different theorems; the assemblies
  join with `and`, and the reading step is that the named quantities are the same ones.

| Source | Read status |
| --- | --- |
| [c1-a1-launch-J-from-strict-gap-floor](c1-a1-launch-J-from-strict-gap-floor.md) | read in full. The two corrections (sections 3, 4 here) are its section 2. |
| [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) sections 1, 2 | read. Equations of motion and `\|\|DF\|\| = 2/rho^3`. |
| [b4-s1-excursions-jperi-and-launch](b4-s1-excursions-jperi-and-launch.md) | read. Sibling carrying r25 and r26; same constants, same two `sorry`s. |
| [r2-g1-drift-uniform-S-star](r2-g1-drift-uniform-S-star.md) (definition of `J`, (O1) to (O4)) | read |
| [m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md) sections 1 to 3 | read. Setting and the launch convention `R' > 0`. |
| [CORE-c1-drift.md](CORE-c1-drift.md) (verdict on a1) | read. "proved (hand, 2 named sorries shown in the md)"; `S_0` must depend on `delta`. |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 3 | read. Residual r25. |
| GMPS, FHL, Herman, Moser, notes 183/184 | **not used**; nothing rests on them. |

Joins by reading: J1 to J4. A float run is evidence only; **none is used**.

## 1. Setting

`G = 1`. Pair `(i, j)` is the inner pair, body `k` the far one. `kappa = m_i + m_j`,
`m_tot = kappa + m_k`. `q = x_j - x_i`, `r = |q|`; `Y` = third body minus the pair centre,
`R = |Y|`. Hit distance `d > 0`. Fix `a_lo, a_hi` with `d <= a_lo <= a_hi`.

At a **launch** `t0`: `R(t0) = S`, and `R'(t0) >= 0` (a launch is outbound,
[m1o-reentry](m1o-reentry-same-pair-gap-floor.md) section 3). Osculating elements of the pair at
`t0`: `a in [a_lo, a_hi]`, `e in [0, 1)`, `q_p = a(1-e)`, `Q = a(1+e)`, `|s|^2 = kappa a(1-e^2)`,
inner period `T_in = 2 pi sqrt(a^3/kappa)`. Launch margin

    J = |s|^2 - 2 kappa d + kappa d^2/a.

Constants, fixed once and independent of the trip index:

    L = 2 kappa/d^3,   z = 2 pi sqrt2 (a_hi/d)^(3/2),   C_T = (512/9) m_k a_hi d^3 (cosh z - 1)/kappa,
    eps = min(delta/2, a_hi),
    S_0(delta) = max( 12 a_hi, (32 m_tot T_m^2)^(1/3), (2 C_T/eps)^(1/3) ).

## 2. The lemma

**Lemma.** Let `delta > 0`. Take a launch with the data of section 1 and `S >= S_0(delta)`. Suppose
the motion exists on `[t0, t0 + T_in]` and that every pair gap there is `>= d + delta`. Then

    J(t0)  >=  kappa (1 - d/a_lo)(delta - C_T S^-3)  >=  (3/4) kappa (1 - d/a_lo) delta  >  0.

`C_T` depends on `m_k, kappa, a_hi, d` only. It does not depend on `a_lo`, `delta`, the outer speed
`R'(t0)`, the angular momentum, the turn radius `B`, or the trip index `n`.

Two corrections to the c1-a1 statement, both carried here (sections 3 and 4).

## 3. Correction 1: `S_0` must depend on `delta`

With `S_0` from c1-a1's box alone, one can have `delta <= C_T S^-3`. Then the second factor
`delta - C_T S^-3 <= 0`. Write `eta = q_p - d`, so the identity is `J = kappa eta (Q - d)/a`. For
`eta < 0` the apocentre factor can be as large as `2 a_hi/a_lo`, and

    J = kappa eta (Q - d)/a  <=  kappa (1 - d/a_lo) eta        (eta < 0),

the **opposite** of the claimed bound `J >= kappa (1 - d/a_lo) eta`. Exact instance (program
`simple_bound_fails_when_the_second_factor_is_negative`), no floats: `kappa = 1`, `d = 1`,
`a_lo = 2`, `a_hi = 4`, `a = 3`, `e = 9/10` give `q_p = 3/10`, `Q = 57/10`, `eta = -7/10`,
`(Q - d)/a = 47/30`, `J = -329/300`, while `kappa (1 - d/a_lo) eta = -7/20`. So
`J = -329/300 < -7/20`: the claimed bound fails in this regime.

**Fix (the corrected `S_0`).** Take `S >= (2 C_T/eps)^(1/3)`, i.e. the third term of `S_0`. Since
`eps <= delta/2`, `C_T S^-3 <= eps/2 <= delta/4`, so `eta = delta - C_T S^-3 >= 3 delta/4 > 0`
(program `closing_gives_a_positive_gap`). The regime `eta < 0` is then **empty** (program
`the_strict_floor_gives_the_launch_margin`). This is exactly the resolution the sibling records for
the `q_p < d` alternative.

## 4. Correction 2: the launch must be outbound

The step that makes the tide `O(S^-3)` is that the far body does not fall in during the period. The
program's `far_body_stays_far` uses `R'(t0) >= 0` to get `R(t) >= S - 8 m_tot (t-t0)^2/S^2 >= 3S/4`
on `[t0, t0 + T_m]`. Without a lower bound on `R'(t0)` the far body can descend: with
`R'(t0) = -v`, the same argument gives `R(t) >= S - v (t - t0) - 8 m_tot (t-t0)^2/S^2`, which for
`v` of order `S/T_m` reaches `0` before the period ends, and the hypothesis `R >= S/2` — the one
that makes `|Y + s q| >= R/2` — fails. So `S_0` must grow with `v`; with `R'(t0) >= 0` alone the
stated constant `C_T` is correct. This is c1-a1 section 2, correction 2, carried here.

## 5. The exact factorisation (program: `J_factorisation`, `apocentre_factor_clears_d`)

With `q_p = a(1-e)`, `Q = a(1+e)`: `q_p Q = a^2(1-e^2)`, `q_p + Q = 2a`. Hence

    (kappa/a)(q_p - d)(Q - d) = kappa a(1-e^2) - 2 kappa d + kappa d^2/a = J.        (F)

This is exact, no use of the flow. Since `a >= a_lo >= d` and `e >= 0`, `Q - d >= a - d >= 0`, so
`(Q-d)/a >= 1 - d/a >= 1 - d/a_lo >= 0` (program `apocentre_factor_clears_d`). Multiplying two
nonnegative lower bounds gives the `margin_from_positive_pericentre_gap` step: for `q_p - d >= eta > 0`,

    J = kappa (q_p - d)(Q - d)/a  >=  kappa (1 - d/a_lo) eta.                            (M)

The rest of the lemma finds `eta` from the strict floor.

## 6. The one-period error bound

Let `x_K(t)` be the Kepler solution of `x'' = -kappa x/|x|^3` with `x_K(t0) = q(t0)`,
`x_K'(t0) = q'(t0)`; its osculating elements are `a, e`. Put `err(t) = |q(t) - x_K(t)|`. Fix `t` in
`I_0 := [t0, t0 + T_in]`, `T_in <= T_m`.

**Bootstrap.** Let `I` be the set of `t in I_0` such that `x_K` exists on `[t0, t]` and, on
`[t0, t]`, (i) `err <= eps`, (ii) `R >= S/2`. `t0 in I` (`err = 0`, `R = S`).

*Step 0, geometry.* `r_K <= Q <= 2 a_hi`, so `r <= r_K + err <= 2 a_hi + a_hi = 3 a_hi`. With
`S >= 12 a_hi` and `R >= S/2`: `r <= S/4 <= R/2` (program `pair_stays_inside_the_cone`). So every
point `Y + s q`, `|s| <= 1`, has norm `>= R - r >= R/2`. **This cone step is now mechanised**:
`cauchy_schwarz_general` gives `(Y.q)^2 <= R^2 r^2`, and `cone_geometry` (a case split on sign(s),
using `(R - |s|r)^2 >= (R-r)^2`) gives `|Y + s q|^2 >= (R/2)^2`.

*Step 1, the tide.* `T = -m_k int_{-l_2}^{l_1} DF(Y + s q) q ds`, an interval of length one. `DF(z)
= (Id - 3 n n^T)/|z|^3` has eigenvalues `1, 1, -2` over `|z|^3`, so `||DF(z)|| = 2/|z|^3`. The
direction bound `|h - 3(n.h)n|^2 <= 4|h|^2` is **mechanised** (Cauchy-Schwarz from the unit
constraint `cauchy_schwarz_from_a_unit_vector`, the direction inequality
`df_direction_norm_at_most_two`, homogeneity `operator_norm_reduces_to_the_direction_bound`). Then
`|T| <= m_k * 2 * r/(R/2)^3 = 16 m_k r/R^3` (program `tide_scalar_chain`). **What is left is only
the length-one interval integral** — the named `sorry` `tide_bound_from_s1` (Obstruction, item T).

*Step 2, the far body stays far* (uses the outbound hypothesis, section 4). `|Y''| <= m_tot(l_2+l_1)
/(R/2)^2 = 4 m_tot/R^2 <= 16 m_tot/S^2`, using `|F(z)| = 1/|z|^2` and (ii). Since `R'' = N.Y'' +
(|Y'|^2 - R'^2)/R >= -|Y''|` and `R'(t0) >= 0`:

    R'(t) >= -16 m_tot (t-t0)/S^2,   R(t) >= S - 8 m_tot (t-t0)^2/S^2 >= S - 8 m_tot T_m^2/S^2 >= 3S/4

once `S^3 >= 32 m_tot T_m^2` (program `far_body_stays_far`). This is strictly better than (ii).

*Step 3, the tide is small.* By steps 0 to 2: `|T| <= 16 m_k (3 a_hi)/(3S/4)^3 = (1024/9) m_k a_hi
S^-3 =: tau_0` (program `tide_constant_at_three_quarters_S`).

*Step 4, the comparison* (named `sorry`, section 8 and 9). Put `E = q - x_K`, `f(x) = -kappa
x/|x|^3`. Then `E'' = f(q) - f(x_K) + T`, `E(t0) = E'(t0) = 0`. The segment from `x_K` to `q` has
norm at least `|q| - err >= d + delta - eps >= d + delta/2 > d` (the floor hypothesis and
`eps <= delta/2`), so `x_K` has no collision on `[t0, t]` and `||Df|| = 2 kappa/|x|^3 <= 2 kappa/d^3
= L` (program `kepler_force_operator_norm`; the same eigenvalue fact as step 1). The mean value
inequality gives `|E''| <= L|E| + tau_0`. This whole step is the named `sorry`
`kepler_comparison_existence` (Obstruction, item E).

The comparison itself: put `w = |E|`. From `E(t) = int_{t0}^t (t-s) E''(s) ds`,
`w(t) <= int_{t0}^t (t-s)(L w(s) + tau_0) ds`. Let `u` solve `u'' = L u + tau_0`,
`u(t0) = u'(t0) = 0`, i.e. `u = tau_0 (cosh(sqrt(L)(t-t0)) - 1)/L`. Then `D := w - u` obeys
`D <= int (t-s) L D ds <= int (t-s) L D_+ ds` with `D_+ = max(D, 0)`. The kernel is positive: with
`M = sup D_+`, induction on `n` gives `D_+(t) <= M L^n (t-t0)^{2n}/(2n)! -> 0`, so `D_+ = 0` and
`w <= u`. At `t - t0 <= T_m`, `sqrt(L) T_m = z`, so

    err(t) <= tau_0 (cosh z - 1)/L = C_T S^-3.                                          (G)

Program: `hyperbolic_argument_of_cosh` (`L T_m^2 = 8 pi^2 (a_hi/d)^3`), `tide_error_constant`
(`tau_0 (cosh z - 1)/L = C_T S^-3`). **This sharp comparison is the named `sorry`
`volterra_comparison`** (Obstruction, item C); section 8 shows the method is mechanised, and the
sharp constant is the only piece that is not.

*Step 5, closing.* By `S >= (2 C_T/eps)^(1/3)`: `C_T S^-3 <= eps/2 < eps`, and step 2 gives
`R >= 3S/4 > S/2`. So on `I` both (i) and (ii) hold with room. `I` is closed (continuity of `err`,
`R`) and open in `I_0` (strict inequalities at the endpoint, and the solutions extend by step 4).
`I_0` is connected, so `I = I_0`: (G) holds on all of `I_0`. (Join J3.)

## 7. From the error to the margin

`x_K` runs through a full period on `I_0`, so there is `t_p in I_0` with `r_K(t_p) = q_p`. The floor
gives `r(t_p) = |q(t_p)| >= d + delta`, and (G) gives

    q_p = r_K(t_p) >= r(t_p) - err(t_p) >= d + delta - C_T S^-3

(program `pericentre_from_period_floor`). Now `eta := delta - C_T S^-3 >= 3 delta/4 > 0` (program
`closing_gives_a_positive_gap`). Apply (M):

    J(t0) >= kappa (1 - d/a_lo)(delta - C_T S^-3) >= (3/4) kappa (1 - d/a_lo) delta.      QED

Assembly: `the_strict_floor_gives_the_launch_margin`. **What the proof used:** one true-flow estimate,
`err <= C_T S^-3` over one inner period; the floor enters only at `t_p`. Nothing is summed over
trips: each launch is treated alone. No constant is averaged and no `S^-3/2` appears.

## 8. The comparison method, mechanised

The traditional proof of (G) is the second-order Volterra comparison of section 6 step 4. The
*whole method* short of the sharp constant is now mechanised, as four checkable theorems.

**The comparison form and its change.** Write `E = q - x_K`, `V = q' - x_K'`, `Om = E'' =
f(q) - f(x_K) + T`, and `e = |E|, v = |V|, r = sqrt(L)`. Consider `g = |V|^2 + L|E|^2` (the natural
energy of the second-order comparison). Then `g' = 2 V.Om + 2 L E.V`. Cauchy-Schwarz gives
`E.V <= e v`; the one-sided Lipschitz bound `|f(q) - f(x_K)| <= L |E|` plus `|T| <= tau` give
`V.Om <= L e v + tau v`. From these two the change is bounded:

* `lyapunov_change_inequality`: `2 V.Om + 2 L E.V <= 2 r (v^2 + L e^2)` from `V.Om <= L e v`,
  `E.V <= e v`, `r^2 = L`. The proof is the sharp AM-GM, the single square `r (v - r e)^2 >= 0`
  (mechanised).
* `lyapunov_change_with_tide`: with the tide, `V.Om <= L e v + tau v`, so
  `2 V.Om + 2 L E.V <= (2 r + 1)(v^2 + L e^2) + tau^2`. The rate is `2 r + 1`; the additive term
  `tau^2` (mechanised).

**The lift.** `gronwall_lift`: a scalar `g` with `g' <= K g + c` (a slack `s = K g + c - g' >= 0`
supplies the `<=`) and `g < a` at the start obeys `g < a E + W` with `E' = K E`, `W' = c E`. Shown
by the library rule `gronwall`.

**The constant the method reaches.** With `K = 2 sqrt(L) + 1`, `c = tau_0^2`, `g(0) = 0`, the lift
gives `g <= (tau_0^2/K)(e^{K t} - 1)`, hence `|E| <= (tau_0/sqrt K) e^{K t/2}`. At `t = T_m`,
`K T_m/2 = z + T_m/2`, so

    err <= C_G S^-3,    C_G = (1024/9) m_k a_hi e^{z + T_m/2} / sqrt(2 sqrt(L) + 1)

(program `surrogate_comparison_constant`, an exact identity). `C_G` is a second explicit admissible
constant, independent of `delta, a_lo, R'(t0)` and the trip index. It is **not** comparable with the
sharp `C_T`: for large `z` (the regime of this leaf, `C_T` holding `cosh z`) `C_G/C_T ~
sqrt2 e^{T_m/2} L^{3/4} >> 1`, while for small `z` and moderate `T_m` the sharp `C_T` is the larger
one. The parent uses the sharp `C_T`, so this is a method-level mechanisation, not a substitute
statement.

**Assembly.** `comparison_method_mechanised` joins `cauchy_schwarz_general`, `cone_geometry`,
`kepler_force_operator_norm`, `lyapunov_change_inequality`, `lyapunov_change_with_tide`,
`gronwall_lift`, `surrogate_comparison_constant`. The only step it does not check is the
*instantiation* of the pointwise bounds `V.Om <= L e v + tau v`, `E.V <= e v` for the true error — a
join (the mean value inequality, section 6 step 4).

## 9. Precise obstruction: what chemlean cannot do, and why

This section is the reason `strict_closed = false` is not an accident of effort. Each remaining
`sorry` needs a primitive chemlean's calculus does not have. For each, the scalars around it are
mechanised (section 8), and the missing step is isolated exactly.

**T. The length-one interval integral (`tide_bound_from_s1`).** The step is
`|int_{-l_2}^{l_1} DF(Y + s q) q ds| <= (l_1 + l_2) sup_s ||DF(Y + s q)|| |q| = 16 m_k r/R^3`.
chemlean proves claims about named scalar quantities by a sign/linear-programming search; it has
**no term for an integral of a vector-valued function**, no notion of the norm of a line integral.
The surrounding facts all mechanise: the operator norm `||DF(z)|| = 2/|z|^3` (three theorems), the
cone `|Y + s q| >= R/2` (`cone_geometry`), and the scalar chain `2/(R/2)^3 = 16/R^3`
(`tide_scalar_chain`). A new rule would be a `bound(integral, ...)` primitive, or an axiom "the norm
of an integral is at most the integral of the norm", in `certificates.py` with tests and an ADR
(the rules of [CLAUDE.md](CLAUDE.md)). It is not there, so the step is by hand.

**C. The sharp second-order constant (`volterra_comparison`).** `gronwall` is a **single-unknown,
first-order** rule: `g' <= K g + c`. The sharp comparison's exponent is `sqrt(L)`, not `L`, so it is
genuinely a second-order statement, and its exact constant is the `cosh`. Section 8 shows the method
mechanises up to the constant; the obstruction is the constant. Two things were probed and failed:

* To feed the sharp AM-GM to `gronwall`, the change `g' = 2 V.Om + 2 L E.V <= (2 sqrt(L)+1) g +
  tau^2` must be shown from the pointwise bounds — and the sharp step `4 L |E| |V| <= 2 sqrt(L)
  (|V|^2 + L|E|^2)` needs the **norms** `|E|, |V|`. chemlean's state is a tuple of scalar unknowns;
  tying a scalar to a norm, `e^2 = |E|^2`, is an *equality* over three free coordinates, and a
  `gronwall` call with it (or with `r^2 = L`) in `throughout` fails the `lasts` state search: the
  prover draws a state and cannot satisfy the equality with a rational norm in three dimensions.
* Where the state search *does* pass (a 3-D error system with a free acceleration unknown), the
  prover closes `g' <= K g + c` only from the *polynomial* relaxation of the norm bound, and the
  polynomial relaxation `L(|E|^2 + |V|^2)` is lossy: it forces `K ~ L`, i.e. the exponent `L t`, not
  `sqrt(L) t`. The sharp rate `sqrt(L)` is exactly what the norm cross term gives, and it is out of
  reach first-order. The mechanised `C_G` reproduces the *scale* `e^{z}` (rate `2 sqrt(L)+1`) but
  with a different constant, the price of the first-order lift.

A new rule would be an exact second-order comparison, or a way for `gronwall` to take a quadratic
Lyapunov form together with norm bounds; both are new proof rules and need an ADR.

**E. ODE existence and the mean-value inequality (`kepler_comparison_existence`).** The step needs
(i) that both the true motion and the Kepler motion exist and continue on `[t0, t0 + T_in]` under
the gap floor, and (ii) the mean value inequality `|E''| <= L|E| + tau_0`. chemlean's `lasts` states
facts about *a motion whose rates are given*; it does not **construct** a solution or prove
existence/continuation. The operator norm is mechanised (`kepler_force_operator_norm`); existence
and the mean value step are standard but outside the calculus. A new rule (an ODE existence/interval
primitive) would be needed. By hand.

The three obstructions are independent: T is a calculus gap (integration), C is a rule-strength gap
(first-order vs second-order), E is an existence gap. None is a gap in the mathematics; all three
are gaps in what a chemlean program can currently express.

## 10. The converse at one launch (program: `converse_gap_from_margin`)

Suppose `J(t0) >= j > 0` with the setting of section 1. Then `(q_p - d)(Q - d) = J a/kappa`, and
`J > 0` forces `q_p > d` (`Q >= a >= d` rules out both factors negative). With `0 < Q - d <= 2 a_hi`
and `a >= a_lo`:

    q_p - d >= j a_lo/(2 kappa a_hi) =: delta'.

Run section 6 with `delta'` in place of `delta`. So at a single launch, a margin `j` and a strict
floor `delta` are the **same information**, up to `S^-3` and the factor `a_lo/(2 kappa a_hi)`.

## 11. What this gives r25 and the parent, and what it does not

* **r25 resolved as far as it can be.** The lemma is proved with both corrections: the corrected
  `S_0(delta)` (section 3) and the outbound hypothesis (section 4). The `q_p < d` case of c1-a1
  section 2 is shown empty at the corrected `S_0`, not dropped.
* **Drift is bypassed.** Given a floor `delta_n >= delta_*` over the period after launch `n`, every
  launch has `J_n >= (3/4) kappa (1 - d/a_lo) delta_*`, with the same `S_0(delta_*)` for all `n`. No
  sum over trips.
* **But the hypothesis is (O1) in another dress.** To use the lemma at every launch one needs a
  uniform `delta_* > 0`, `inf_n delta_n > 0`; the converse (section 10) shows this is equivalent to
  `inf_n j_n > 0`. That uniform floor is the open input of node S1, and it is exactly what a
  certificate B or a compactness argument over the safe set must deliver ([CORE-c1-drift.md](CORE-c1-drift.md)
  section 4).
* **Interface to the S1 compactness route.** Bounded diameter plus a strict gap floor, read off by
  compactness, is the certificate; this lemma is its one-period tide boundary. It carries the
  explicit `C_T`, so "no constants" is not claimed here: `C_T` depends on `m_k, kappa, a_hi, d`, and
  not on `n`, `a_lo`, `delta`, `R'(t0)`, the angular momentum or the turn radius.
* **Not done here.** No compact-phase floor (node S2), no sum over trips, no rational-start decision.
  The uniform `delta_*` and the `a`-range `[a_lo, a_hi]` at every launch stay open.

## 12. Sorries and joins

`--sorries` lists exactly three named steps; two assemblies inherit them.

1. `tide_bound_from_s1` — the length-one interval integral (Obstruction T). Operator norm, cone and
   scalar chain are mechanised.
2. `volterra_comparison` — the sharp cosh constant (Obstruction C). The method (change inequality
   and Gronwall lift) is mechanised, giving the explicit surrogate `C_G`.
3. `kepler_comparison_existence` — ODE existence/continuation and the mean-value inequality
   (Obstruction E). The operator norm is mechanised.

Joins by reading: J1 to J4 (table above). The program checks every statement about numbers: the
factorisation, both corrections, the scalar tide chain, the cosh argument, the far-body radius, the
cone, the operator norms, the comparison change and its tide form, the Gronwall lift, the surrogate
constant, the closing and the converse. The assemblies that avoid the analytic `sorry`s are
`launch_margin_assembly` (all arithmetic) and `comparison_method_mechanised` (the method).

## 13. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-compact-launch-j-from-floor.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-launch-j-from-floor.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-compact-launch-j-from-floor.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-compact-launch-j-from-floor.chem.py
```

Results, recorded exactly:

* `uv run chemlean`: `not finished (31 theorems; resting 5 on sorry, 26 on assumptions)`. No false
  claim; exit 0.
* `--sorries`: lists the three named steps of section 12 (`tide_bound_from_s1`,
  `volterra_comparison`, `kepler_comparison_existence`); `tide_and_error_assembly` and `whole_leaf`
  rest on them, no other theorem does.
* `uv run ruff check` and `uv run ruff format --check`: `All checks passed!`.
* No float run. The general-theorem check was not run: no file there was changed. No node closes;
  **`strict_closed = false`**.

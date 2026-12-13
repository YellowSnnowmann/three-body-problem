# c1-a1-launch-J-from-strict-gap-floor: a strict gap floor gives a fresh launch margin

Serves c1-drift, strategy A. Kind: textbook plus explicit constants. Program:
`c1-a1-launch-J-from-strict-gap-floor.chem.py`.

**Status: proved, after two corrections to the statement (section 2).** Every step is shown by hand
in sections 3 to 5. The chem file checks the algebra only (13 theorems, 11 on assumptions). Its two
named sorries stand for hand sections: `volterra_comparison` (section 4, step 4) and
`tide_bound_from_s1` (section 4, step 1). Both are shown here in a few lines.
**The lemma does not close c1.** Section 6 says why: it turns a floor into a margin, but the floor
is what is missing.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `leaves/s1-tidal-force-and-potential-bounds-general.md`, sections 1, 2 (equations of motion, `Y''`, `||DF|| = 2/rho^3`) | read. Its item 1 is re-proved in section 4 step 1 here. |
| `leaves/r2-g1-drift-uniform-S-star.md` (definition of `J`, (O1) to (O4)) | read in full |
| `leaves/m1o-reentry-same-pair-gap-floor.md` sections 1 to 3 (setting, launch has `R' > 0`, Theorem A) | read. Only the setting and the launch convention are used. The Theorem A constants are **not** used: this lemma has its own box, in section 3. |
| `r2-g1-drift-h-and-outer-bound-uniform.md` | header grep only. Nothing rests on it. |
| "K1-up box (B1) to (B3)" | **not found in this tree** under that name. The `(B1)` to `(B3)` in `m1o-reentry` are a bootstrap, not a box. I used my own box (section 3). |
| Literature | none searched, none used. Textbook Kepler and Gronwall only. |

Joins that no program checks:

1. **Equations of motion** `q'' = -kappa q/r^3 + T`, `T = m_k [F(Y - l2 q) - F(Y + l1 q)]`,
   `Y'' = -m_tot [l2 F(Y + l1 q) + l1 F(Y - l2 q)]` (s1 leaf, section 1). Read.
2. **Textbook Kepler**: for the osculating ellipse `r_K <= a(1+e) = Q`, `min over a period of r_K =
   a(1-e) = q`, `|s|^2 = kappa a (1-e^2)`, period `2 pi sqrt(a^3/kappa)`.
3. **Continuity (bootstrap) closing**, section 4 step 5. By hand.
4. **Instantiation** of the generic chem theorems at the named quantities. By reading: chemlean does
   not link the unknowns of different theorems. The assembly joins them with `and`.
5. A float run (section 7) is evidence only.

## 1. Setting

`G = 1`. Pair `(i, j)`, third body `k`. `kappa = m_i + m_j`, `m_k` the third mass, `m_tot = kappa + m_k`.
`q(t) = x_j - x_i`, `r = |q|`, `Y` = third body minus pair centre, `R = |Y|`.
At the launch time `t0`: `R = S`, `R'(t0) >= 0` (a launch is outbound: `m1o-reentry` section 3).
Osculating elements of the pair at `t0`: `a, e` with `a` in `[a_lo, a_hi]`, `d <= a_lo`,
`q_p = a(1-e)`, `Q = a(1+e)`, `T_K = 2 pi sqrt(a^3/kappa)`.

Launch margin (the `J` of `r2-g1-drift-uniform-S-star`):

    J = |s|^2 - 2 kappa d + kappa d^2 / a,     |s|^2 = kappa a (1 - e^2).

I write `q_p` for the pericentre `a(1-e)` so as not to clash with the vector `q`.

## 2. Statement, and what was wrong with the one given

**Lemma (corrected).** Let `delta > 0`, `eps := min(delta/2, a_hi)`, `T_m := 2 pi sqrt(a_hi^3/kappa)`,
`z := 2 pi sqrt2 (a_hi/d)^(3/2)` and

    C_T := (512/9) m_k a_hi d^3 (cosh z - 1) / kappa,
    S_0 := max( 12 a_hi, (32 m_tot T_m^2)^(1/3), (2 C_T/eps)^(1/3) ).

Take a launch with the data of section 1 and `S >= S_0`. Suppose that every pair gap
`|x_i - x_j|` on `[t0, t0 + T_K]` is `>= d + delta` (and the motion exists there). Then

    J(t0)  >=  kappa (1 - d/a_lo) (delta - C_T S^-3)  >=  (3/4) kappa (1 - d/a_lo) delta.

`C_T` depends on `m_k, kappa, a_hi, d` only. It does not depend on `a_lo`, `delta`, the outer speed
`R'(t0)`, the angular momentum, the turn radius `B`, or the trip index `n`.

Two corrections to the task text.

1. **`S_0` must depend on `delta`.** The task says "`S >= S_0`" with `S_0` read as the box constants of
   Theorem A. Then for `delta <= C_T S^-3` the right side is `<= 0`. The proof does not reach that
   case (the bootstrap needs the error below `delta/2`), and the bound is not true by the same
   argument: if `q_p - d` is negative, `J = (kappa/a)(q_p - d)(Q - d)` and `(Q - d)/a` can be up to
   `2 - d/a`, which is more than the factor `1 - d/a_lo` of the claim. I do not know a counterexample.
   I only say the claim is not covered. The fix is `S_0 >= (2 C_T / eps)^(1/3)`.
2. **A hypothesis on the outer motion is needed.** `R'(t0) >= 0` (an outbound launch). Without a bound
   on `R'(t0)` from below, the third body can fall in during the period and the tide is not `O(S^-3)`.
   With `R'(t0) >= -v` one adds `v T_m` to the loss of `R` and `S_0` grows. I did not carry this.
3. (Not a flaw.) `Theorem A of the reentry leaf` is not used. It bounds drifts over a whole
   trip, with exponent 3/2. One inner period needs only the tide, and the error is `S^-3`, which is
   why no `S^-3/2` appears. C_T is large (it holds `cosh z`, `z = 8.9 (a_hi/d)^(3/2)`): a Gronwall
   constant. It is explicit and independent of `n`, which is all the lemma asks.

## 3. The exact factorisation (chem: `J_factorisation`, `margin_from_pericentre_gap`)

With `q_p = a(1-e)`, `Q = a(1+e)`: `q_p Q = a^2 (1 - e^2)`, `q_p + Q = 2a`. So

    (kappa/a)(q_p - d)(Q - d) = (kappa/a)(a^2(1-e^2) - 2 a d + d^2)
                               = kappa a (1-e^2) - 2 kappa d + kappa d^2/a  =  J.

Suppose `q_p - d >= eta > 0`, `a >= a_lo >= d`. Then `Q >= a`, so `(Q - d)/a >= 1 - d/a >= 1 - d/a_lo >= 0`
(`d/a` falls as `a` grows). So

    J = kappa (q_p - d) (Q - d)/a  >=  kappa (1 - d/a_lo) eta.                        (F)

All of this is exact, with no use of the three-body flow. The rest is to show `q_p - d >= eta` with
`eta = delta - C_T S^-3`.

## 4. The tide bound over one period

Let `x_K(t)` be the Kepler solution of `x'' = -kappa x/|x|^3` with `x_K(t0) = q(t0)`, `x_K'(t0) = q'(t0)`.
Put `err(t) = |q(t) - x_K(t)|`. Fix `t` in `I0 := [t0, t0 + T_K]`; `T_K <= T_m`.

**Bootstrap set.** `I` = the set of `t` in `I0` such that `x_K` exists on `[t0, t]` and, on `[t0, t]`,
(i) `err <= eps`, (ii) `R >= S/2`. `t0` is in `I`: `err = 0`, `R = S`.

On `I`, with `S >= S_0`:

*Step 0. Geometry.* `r_K <= Q <= 2 a_hi`, so `r <= r_K + eps <= 3 a_hi`. With `S >= 12 a_hi` and `R >= S/2`:
`r <= S/4 <= R/2` (chem `pair_stays_inside_cone`). So every point `Y + s q`, `|s| <= 1`, has
norm `>= R - r >= R/2`.

*Step 1. The tide (item 1 of s1, re-proved).* `F(z) = z/|z|^3`, `DF(z) = (Id - 3 n n^T)/|z|^3` has
eigenvalues `1, 1, -2` over `|z|^3`, so `||DF|| = 2/|z|^3`. `T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds`
(an interval of length 1), so `|T| <= m_k * 2 r /(R/2)^3 = 16 m_k r/R^3`.

*Step 2. The far body stays far.* `|Y''| <= m_tot (l2 + l1) /(R/2)^2 = 4 m_tot/R^2 <= 16 m_tot/S^2`,
using `|F(z)| = 1/|z|^2` and (ii). Now `R'' = N.Y'' + (|Y'|^2 - R'^2)/R >= -|Y''|`. With `R'(t0) >= 0`:
`R'(t) >= -16 m_tot (t-t0)/S^2`, and

    R(t) >= S - 8 m_tot (t-t0)^2/S^2 >= S - 8 m_tot T_m^2/S^2 >= 3S/4,

since `S^3 >= 32 m_tot T_m^2` (chem `far_body_stays_far`). This is strictly better than (ii).

*Step 3. The tide is small.* By steps 0 to 2: `|T| <= 16 m_k (3 a_hi)/(3S/4)^3 = (1024/9) m_k a_hi S^-3 =: tau`
(chem `tide_constant_at_three_quarters_S`).

*Step 4. Comparison.* Put `E = q - x_K`. Then `E'' = f(q) - f(x_K) + T`, `f(x) = -kappa x/|x|^3`,
`E(t0) = E'(t0) = 0`. The segment from `x_K` to `q` has norm at least
`|q| - err >= d + delta - eps >= d + delta/2 > d` (the gap hypothesis gives `|q| >= d + delta`;
`eps <= delta/2`). So `x_K` has no collision on `[t0, t]` (it extends past `t` if `t` is the end of
its life) and `||Df|| = 2 kappa/|x|^3 <= 2 kappa/d^3 =: L` along it (the same eigenvalue fact as step 1).
The mean value inequality gives `|E''| <= L |E| + tau`.

*Volterra comparison (chem `volterra_comparison`).* Let `w = |E|` and `u(t) = tau (cosh(sqrt(L)(t-t0)) - 1)/L`.
From `E(t) = int (t - s) E''(s) ds`: `w(t) <= int_{t0}^t (t-s)(L w + tau) ds`. Also `u` solves
`u = int (t-s)(L u + tau) ds` (check: `u'' = L u + tau`, `u(t0) = u'(t0) = 0`). So `D := w - u`
obeys `D <= int (t-s) L D ds <= int (t-s) L D_+ ds`, with `D_+ = max(D, 0)`. Then `D_+ <= int (t-s) L D_+ ds`
too. If `M = sup D_+` on `[t0, t]`, induction on `n` gives `D_+(t) <= M L^n (t-t0)^(2n)/(2n)!`, which tends to 0. So `D_+ = 0`, `w <= u`.

At `t - t0 <= T_m`: `L T_m^2 = (2 kappa/d^3)(4 pi^2 a_hi^3/kappa) = 8 pi^2 (a_hi/d)^3`, so
`sqrt(L) T_m = z` (chem `hyperbolic_argument_of_cosh`). Hence

    err(t) <= tau (cosh z - 1)/L = (1024/9) m_k a_hi S^-3 (cosh z - 1) d^3/(2 kappa) = C_T S^-3     (G)

(chem `tide_error_constant`).

*Step 5. Closing.* By `S >= (2 C_T/eps)^(1/3)`: `C_T S^-3 <= eps/2 < eps`, and step 2 gives `R >= 3S/4 > S/2`.
So on `I` both (i) and (ii) hold with room. `I` is closed (continuity of `err`, `R`) and open in `I0`
(strict inequalities at the endpoint, and the solutions extend by step 4). `I0` is connected,
so `I = I0`: (G) holds on all of `I0`.

## 5. From (G) to the margin

`x_K` runs through a full period on `I0`, so there is `t_p` in `I0` with `r_K(t_p) = q_p`. The gap
hypothesis gives `r(t_p) = |q(t_p)| >= d + delta`. With (G):

    q_p = r_K(t_p) >= r(t_p) - err(t_p) >= d + delta - C_T S^-3     (chem `pericentre_from_period_floor`).

Now `eta := delta - C_T S^-3 >= delta - eps/2 >= 3 delta/4 > 0` (chem `closing_gives_positive_margin`).
Apply (F): `J(t0) >= kappa (1 - d/a_lo) (delta - C_T S^-3)`. QED.

**What the proof used.** The true-flow estimate is one: `err <= C_T S^-3` over one inner period.
The strict floor enters only at `t_p`. Nothing is summed over trips: each launch is treated alone.

## 6. What the lemma gives c1, and what it does not

**Converse at one launch (shown, same proof).** Suppose `J(t0) >= j > 0`, with the setting of section 1.
Then `(q_p - d)(Q - d) >= j a/kappa` with `0 < Q - d <= 2 a_hi` (`J > 0` forces `q_p > d` or both
factors negative; `Q >= a >= d` rules out the second). So

    q_p - d >= delta' := j a_lo/(2 kappa a_hi)       (chem `converse_gap_from_margin`).

Every Kepler distance on the period is `>= q_p`. Run section 4 with `delta'` in place of `delta`
(the hypothesis there, `|q| >= d + delta`, is replaced by `r_K >= d + delta'`, and the same
bootstrap gives `|q| >= r_K - err >= d + delta' - eps`). The result is: the true gap over the
period is `>= d + delta' - C_T' S^-3`. So at a single launch, margin `j` and strict floor
`delta` are the **same information**, up to `S^-3` and the constant `a_lo/(2 kappa a_hi)`.
(I state this as a corollary and show it by "same proof". The substitution is routine, but I did not
write out the second bootstrap line by line.)

**What it does for c1.**

* The loss of one launch is not summed over trips. Drift is bypassed: this is the point of the strategy.
  Given a floor `delta_n >= delta_*` over the period after launch `n`, every launch has
  `J_n >= (3/4) kappa (1 - d/a_lo) delta_*`, with `S >= S_0(delta_*)` the same for all `n`.
* **But the hypothesis is (O1) in another dress.** To use the lemma at every launch one must know a
  uniform `delta_* > 0`: `inf_n delta_n > 0`. The converse shows that this is equivalent to `inf_n j_n > 0`.
  So the lemma does not prove (O1). It shows (O1) and "uniform strict floor after each launch" are
  equivalent. That is a reformulation, not a mechanism.
* **The "iff" of strategy A is not shown here.** "A uniform margin exists exactly when the orbit is
  bounded and its gap floor is strict" needs more than this lemma: (a) `a` in `[a_lo, a_hi]` at all
  launches (O2), which is bounded pair energy at launches, and `a_lo >= d`; (b) a floor that is strict
  *uniformly in `n`*, which is the gap floor of the closure of the orbit being `> d`, and which is
  exactly what a certificate B must deliver; (c) a sandwich of the floor over the whole trip by the
  floor after launch, for the other direction. I proved only the one-launch equivalence.
* If a rational start has a gap floor that tends to `d` along the launches (`delta_n -> 0`), this
  lemma, and its converse, say the margin `j_n -> 0`. They give no uniform margin. So a refutation of
  uniformity for some start needs a sequence with `delta_n -> 0`; the lemma tells what to look for
  (pericentre gap after launch tending to `d`), not whether it happens. I did not construct one.
* The failure set (`O`, `P`, `T_d`) and the claim that `T_d` admits no open certificate are **not
  treated here**. This lemma is the one assigned; those belong to other leaves of the strategy.

## 7. Float evidence (not proof)

Planar, equal masses 1, `a = 1`, `e` in `[0.2, 0.8]`, `R'(t0) = 0.2`, scipy `solve_ivp`
(default RK45, `rtol 1e-12`, `atol 1e-13`), 20 random phases per `S`. Maximum over the
period of `|q - x_K|` times `S^3`: `S = 20, 40, 80, 160` give `73, 87, 124, 99`. So `err ~ 100 S^-3`
in these runs. Here `C_T` of section 2 (with `d` near `a`) is far larger, as a Gronwall bound is.
The exponent `-3` is what the runs show. The script is scratch (not kept). This does not prove anything.

## 8. Left, as sublemmas

* (c1-a1-uniform-delta) `inf_n delta_n > 0` over all launches of a rational start: this is the
  certificate B with a strict floor, and is the whole open content.
* (c1-a1-O2) `a_lo <= a_n <= a_hi` at all launches.
* The outer-speed generalisation of correction 2 (`R'(t0) >= -v`).
* Sharper `C_T` (a variational Kepler bound in place of the Gronwall `cosh`): not needed for the lemma.

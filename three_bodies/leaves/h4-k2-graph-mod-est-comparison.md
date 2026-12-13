# h4-k2-graph-mod-est-comparison. E3 on the real band, with a single primitive and the patch shown

Leaf `h4-k2-graph-mod-est-comparison`, kind new-math. Program:
[h4-k2-graph-mod-est-comparison.chem.py](h4-k2-graph-mod-est-comparison.chem.py).

**Verdict: proved-conditional. Strictly closed: no. The number of named inputs is one, not two.**

E3 is the comparison of the real and normal return maps in the `C^5` norm in `(lambda, j = t/d)`,
with no Gronwall factor growing with the step count `n`, on both patched sections. This pass changes
the proof and consolidates the inputs; it does not change the target.

**What is new over the previous version.**

1. **One input, not two.** The previous version rested E3 on `AVG-MOD` *and* `BAND-REAL`. `BAND-REAL`
   is not independent: the apocentre gap `u >= c d`, the bound `D^j u = O(1)`, and the field bound
   `|X_z| <= C p^3` are all *consequences* of the same explicit osculating chart that supplies
   `CH-lambda`. Section 2 derives the gap from the conic identity `1 - e^2 = 2 t H^2 p^2/(rho K^2)`;
   the rest is the tide bound of the chart. So E3 has a **single** named input, `NFP`.
2. **The section patch is shown, not read** (section 5). The previous version left the
   entry-section stability on a quoted apse-drift value; here it is bounded from the field bound
   itself, the combinatorial identity is machine-checked, and the entry-section exponent is
   machine-checked (the angular change of variables that makes the integrals `phi`-independent is a
   hand join). The task's flagged "reading join not examined" is reduced to that one hand join and
   to the "way back" of `NFP`; section 5 says exactly which.
3. **The comparison still needs no complex polydisc.** The `C^5` bound is a real integral over
   `theta in [0, 2 pi]` plus a real Gronwall; no Cauchy estimate is used to bound it. The d-free
   polydisc survives only inside `NFP`, where it is needed to *prove* the exponential size of
   `Rhat_n`. This answers the task's stated crux (`CH-lambda` needs `Re t` up to `7d + sigma0`)
   directly: the comparison does not need that domain.
4. **The loss is `d^(-5/2)` in `C^5(lambda, j)`**, so the assigned `d^(-17/2)` follows a fortiori
   with `m = 3`; the all-variable relative `C^5` loss is `d^(-15/2)`, also below the assigned value.
   Section 7 shows both are genuine.

**Why this is E3 and not a nearby statement.** E3 is a statement about the difference of two flows
of the fields `x' = f (Fhat_n + Rhat_n)` and `x' = f Fhat_n` over one circuit. That difference is an
integral along the real arc of real-band quantities; no analytic continuation is needed to bound it.
The `C^5` norm in `(lambda, j)` is a finite number of real derivatives of that integral.

## Sources, and whether they were read

| Source | Status and use |
|---|---|
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **Read in full.** Statement of E1, E2, E3; the assigned `q = 17/2`; the warning that the section patch is an unexamined join. |
| [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 4, 5, 6, 8 | **Read in full.** The lambda-clock factorisation; the `f`-module algebra; the tau-clock comparison; the without-module exponent `n p^3 d^(-5/2)` and its `s = 6/5` threshold. |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md), sections 1 to 8 | **Read in full.** `CH-lambda`; the cofactor recursion; `b0` free of `d`; the width-loss degeneration of section 7. |
| [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 6 | **Read in full.** The clock ratio; the oscillating field `Z_osc` with `b_k = 0`; `u >= c(d+s^2)`; `u >= d/(8 rho K)`. |
| [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) | **Read in full.** `CH-lambda` on the full polydisc, `1 - e^2 = 2 t H^2 p^2/(rho K^2)`, `1/R = K u/H^2`; reduces the domain crux to the read primitive `OSC-CHART`. |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) | **Read in full.** The star-shaped tube; the explicit chart rates; the module cancellation of `1/u`. Its `EXT` is superseded by chlambda-d-free-tube (no `1/u` is ever taken). |
| [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md) | **Read in full.** `MOD-est` from `CH-lie` by `f(x+f w) - f(x) = f int Df(x+s f w).w ds`; reports `d^(-15/2)` in the full relative `C^5`; the exact zero normal-form drift. |
| [h4-k2-graph-cmp-lambda-row](h4-k2-graph-cmp-lambda-row.md) | **Read in full.** An independent real-band comparison for the lambda row; the `d^(-5/2)` count and the `j`-reimbursement are its, extended here to the patch and the consolidation. |
| [r2-g2-one-frequency-averaging-explicit](r2-g2-one-frequency-averaging-explicit.md) | **Read.** The one-step averaging primitive behind `NFP`. |
| [H-ROUND3.md](H-ROUND3.md), "k2" section | **Read.** Lists E1 to E3 as open and the section patch among the k2 obligations. |
| Notes 95, 183, 184, 185; Neishtadt 1984; Arnold-Kozlov-Neishtadt; Sanders-Verhulst-Murdock | **Not read.** Nothing here rests on them; the apse-drift bound is taken from `NFP`'s field bound, not from note 183. |

**Joins made only by reading.** The single named sorry `NFP` (section 0) and the facts inside it. No
other step is taken on trust: the conic identity, the gap, the Gronwall, the integral
differentiation, Faa di Bruno and the apocentre integral are written inline. Section 5 records that
the patch no longer carries a read join.

## 0. Statement, notation, and the single named input

Let `y = p^(-3)`, `0 < p < p1`, `0 < d <= d0 < 1`, with the H6 floor `d >= exp(-a y)` used only in
the arithmetic. Write `x = (theta, t, z)`, `m = dim x = 8`, with `theta` the outer angle, `t` the
centred action, `z` the remaining slow variables (including the outer apse angle `phi`). Write
`j = t/d` for the relative action and `lambda` for the inner mean longitude. On the real band

    u = 1 + e cos(theta - phi),        f = K^2 u^2 / (H^3 n(a)),        |f| <= C_f p^3.

The lambda clock is `lambda' = 1`, `x' = f Ghat(lambda, x)`, with `f` independent of `lambda`. The
two candidate return sections are `theta = 0` and `theta = pi`, patched as in section 5.

> **E3 (comparison, power loss only, no `n`-Gronwall).** Assume `NFP` (below). Let `Rhat_n` be its
> `d`-free remainder, `R_n = f Rhat_n`, and put `eps_hat = ||Rhat_n||_{C^9} <= C exp(-c0/p^3)` with
> `c0` free of `d`. For both patched sections, over one circuit, the real and normal return maps
> differ by `e = (e1, e2)` with

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps_hat,
    ||e2||_{C^5(lambda,j)} <= C d^(-1) eps_hat,

> and therefore `||e||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) exp(-c0/p^3) <= C p^(-3) d^(-17/2) exp(-c0/p^3)`.
> The Gronwall exponent is a mass-only constant, independent of `n` and of `d`.

**NFP (the normal-form primitive, the one named sorry).** There are `c0, C, C_f, g0, L > 0`, free of
`d`, and for every small `p` an integer `n ~ p^(-3)`, such that on a `d`-free tube `U` around the
real band the lambda-clock field is

    lambda' = 1,        x' = f (Fhat_n(x) + Rhat_n(lambda, x)),

with `f, Fhat_n, Rhat_n` holomorphic and `d`-free, real on the band, `2 pi`-periodic in `lambda`,
`f` independent of `lambda`, `|f| <= C_f p^3`, `Fhat_n^theta in [0.9, 1.1]`,
`||Fhat_n||_{C^9} <= C`, and `R_n = f Rhat_n`, `||Rhat_n||_{C^9(U)} <= C exp(-c0/p^3)`. Moreover
`U` carries the explicit chart data the comparison uses: `u = 1 + A.N` is a trigonometric
polynomial, `1/R = K u/H^2`, `1 - e^2 = 2 t H^2 p^2/(rho K^2)` (linear in `t`), the tide is rational
in `w = q K u/H^2` with `|N +- c w| >= 1/2` and `|w| <= C p^2`, `1/H <= C p`, `e^2 >= 5/12` on the
real band, and `H, l` are bounded below, so `Ghat` never takes `1/u` or a fractional power of `u`.

`NFP` is Theorem A of [r3-k2-graph-nf-chart-bounds](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) and
of [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md) (its module half, `MOD-est`, is
section 5 there). Its own proof needs the `d`-free analytic chart `CH-lie/CH-lambda`, which
[h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) reduces to the read
primitive `OSC-CHART` of notes 95/183/184. **This is the one place a full polydisc is used**; it is
needed to *prove* the exponential size of `Rhat_n`, not to bound the comparison. Since `Fhat_n` and
`Rhat_n` are holomorphic and `d`-free on `U`, Cauchy there gives `D B` and `D A_real` `d`-free on
the real band, with `B = Fhat_n^x/Fhat_n^theta`, `A_real = Ghat^x/Ghat^theta`,
`Ghat = Fhat_n + Rhat_n`, and `Ghat^theta >= 1/2`.

## 1. The comparison: the slow rows (Gronwall, length `2 pi`, no `n`)

Use `theta` as the independent variable over exactly one circuit, `theta_s <= theta <= theta_s + 2 pi`.
Both circulations are total (their rates are `f Ghat^theta` and `f Fhat_n^theta`, and `f > 0`,
`Ghat^theta, Fhat_n^theta >= 1/2`), so `theta` is a valid clock over the whole circuit. Both orbits
start at the same real `x_0` on the section. Write `delta x = x_real - x_norm`. In the theta clock,

    d(delta x)/dtheta = D B(x_norm) delta x + [A_real(x) - B(x)] + O(|delta x|^2),       (1.1)

with `B = Fhat_n^x/Fhat_n^theta` and `A_real = Ghat^x/Ghat^theta` the normal and real slow angular
fields. The bracket is

    A_real - B = (Rhat_n^x Fhat_n^theta - Fhat_n^x Rhat_n^theta) / (Ghat^theta Fhat_n^theta)
               = O(eps_hat),                                                             (1.2)

because `Ghat^theta = Fhat_n^theta + Rhat_n^theta >= 1/2`, `Fhat_n^theta >= 0.9`, and `Fhat_n^x`
is `d`-free bounded. `D B` is `d`-free (`NFP`); let `L = ||D B||`, a mass-only number. Gronwall
over `[0, 2 pi]` gives

    |delta x| <= (2 pi) C eps_hat exp(2 pi L) <= C eps_hat,        d-free.                (1.3)

This is the point of the leaf: the **length is `2 pi` in `theta`**, not the lambda-length `T ~ p^(-3)`
of one circuit. The exponent is `2 pi L` with `L` mass-only — it carries neither `n` nor `d`. (A
lambda-length Gronwall would give `exp(C p^(-3))`, with no `d` either but a much larger mass
constant; the module property is what makes the forcing `O(eps_hat)` with a `d`-free constant —
section 4.)

## 2. The apocentre gap and the field bound are consequences of `NFP`

The previous version named these separately (`BAND-REAL`). They follow from the chart data in `NFP`:

* **The gap.** The conic identity `1 - e^2 = 2 t H^2 p^2/(rho K^2)` is **linear in `t`**. On the
  band `t >= d/4`, `1 - e^2 >= c d` for a mass-only `c > 0`; and `1 - e = (1-e^2)/(1+e) >=
  (1-e^2)/2 >= c' d`, since `1 + e <= 2`. Near apocentre `u = 1 - e + O(s^2) >= c''(d + s^2)`, `s`
  the signed angle from apocentre; the `s^2` coefficient is `e/2 >= 0.32`, so this needs `e` bounded
  below, and `e^2 >= 5/12` (`e >= 0.64`) holds on the real band (`t` real in `[d, 7d]`, so `1 - e^2`
  is `O(d)`). Program: `the_apocentre_gap_follows_from_the_conic_identity`.
* **`D^j u = O(1)`.** `u = 1 + e cos(theta - phi)`; `d_theta u = -e sin(theta-phi)`, and
  `d_t u = e'(t) cos(theta-phi)` with `e' = H^2 p^2/(rho K^2 e) = O(1)` since `e >= 0.64`; the same
  `e >= 0.64` keeps the coefficient of `s^2` above zero. All real derivatives of `u` are `d`-free
  bounded.
* **`|X_z| <= C p^3`, `X_theta = 1 + O(p^3)`.** Each slow row of the reduced field is
  `(1/H) x hol` with `hol` bounded, `|1/H| <= 4p/sqrt(K)`, and the tide carrying a factor
  `|w| <= C p^2`, giving `O(p^3)`. The rates `1/H <= C p` and `|w| <= C p^2` are part of `NFP`'s
  explicit chart data (proved in
  [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md) section 2, read in full);
  the star-tube statement is also recorded in
  [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) section 5.

So `NFP` alone supplies both the exponential remainder *and* the real-band facts the comparison
uses. There is no second input.

## 3. The lambda row: two pieces and the uniform derivative count

The lambda advance over one circuit is `T = int dtheta / (f Ghat^theta)`. Write `h = 1/(f Ghat^theta)`
and `h_n = 1/(f Fhat_n^theta)`. Then

    e1 = T_real - T_norm = int [h(x_real) - h(x_norm)] dtheta + int [h(x_norm) - h_n(x_norm)] dtheta.
                                                                                          (3.1)

**Piece 1 (from `delta x`).** `1/f = K^(-2) H^3 n(a) u^(-2)`, so `D(1/f) = O(p^(-3) u^(-3))` (one
`u^(-1)` from `D(u^(-2))`, and `D^j u = O(1)` from section 2). With (1.3),

    |int [h(x_real) - h(x_norm)] dtheta| <= C p^(-3) (int u^(-3) dtheta) eps_hat
                                        <= C p^(-3) d^(-5/2) eps_hat.                     (3.2)

**Piece 2 (from the remainder).** `h - h_n = -(1/f) Rhat_n^theta / (Ghat^theta Fhat_n^theta)`, so
`|h - h_n| <= C p^(-3) u^(-2) eps_hat`, whence `<= C p^(-3) (int u^(-2)) eps_hat = C p^(-3) d^(-3/2) eps_hat`.
Piece 1 dominates (`d^(-3/2) <= d^(-5/2)`), so `|e1| <= C p^(-3) d^(-5/2) eps_hat` in `C^0`.

**Derivatives — the uniform count.** The apocentre estimate is `int (d + s^2)^(-k) ds <= C_k d^(1/2-k)`
for `k >= 1` (substitute `s = sqrt(d) r`). One more `t`-derivative of the integrand costs one more
`u^(-1)` (`D^j u = O(1)`, `d`-free), so `m` `t`-derivatives give `int u^(-3-m) = C d^(-5/2-m)`. In
the relative chart `d/dj = d d/dt`, so `m` `j`-derivatives multiply by `d^m`:

    d^m * d^(-5/2-m) = d^(-5/2),        for every m.                                      (3.3)

A `lambda`-derivative acts on `Rhat_n(lambda, x)` and on the orbit's `lambda`-dependence, which is
`O(eps_hat)`: the field is `lambda`-free except for `Rhat_n`, and the normal orbit is `lambda`-free.
So each `lambda`-derivative carries one factor `eps_hat` and **no** power of `d`; the mixed
derivative `d_lambda^a d_j^m e1` is `O(p^(-3) d^(-5/2-a) eps_hat^(1+a)) <= O(p^(-3) d^(-5/2) eps_hat)`
because `eps_hat/d <= C` on the floor. Hence

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps_hat.                                  (3.4)

If one charges a `C^5` derivative to the other section coordinates (`phi` and the rest of `z`), each
costs a `u^(-1)` with no reimbursement, and the full relative `C^5` loss is `d^(-5/2-5) = d^(-15/2)`;
this is the value of the symplectic-Lie sibling's Theorem C, and it is still below the assigned
`d^(-17/2)`. The target's norm is `C^5(lambda, j)`, so (3.4) is the sharp one for this leaf.

## 4. The `j` row, and why the module removes the `n`-Gronwall

`e2 = delta t / d` and `|delta t| <= |delta x| <= C eps_hat` by (1.3). A `j`-derivative of `e2` is
`d (d/dt)(delta t/d) = (d/dt) delta t`, `d`-free by section 2; a `lambda`-derivative of `e2` costs
the single `d^(-1)` of the `j` units and one `eps_hat`. Hence

    ||e2||_{C^5(lambda,j)} <= C d^(-1) eps_hat.                                           (4.1)

Since `d^(-1) <= d^(-5/2)` for `d < 1`, the combined loss is `d^(-5/2)`.

**Why `NFP`'s module is exactly what removes the `n`-Gronwall.** Contrast the two cases in the
theta clock. With `NFP`, `Ghat = Fhat_n + Rhat_n`, so the normal slow field is `B = Fhat_n^x/Fhat_n^theta`
and the difference is `O(eps_hat)` with a `d`-free constant, (1.2); the Gronwall exponent is `2 pi L`
with `L` mass-only. **Without** the module the averaging gives only `F_n = f Fhat_1 + E_n` with
`|E_n| <= C n p^6`, and `E_n` is **not** an `f`-multiple; the forcing is then `E_n/f`, of size
`n p^3 u^(-2)` and Lipschitz `n p^3 u^(-3)`. The Gronwall exponent is the integral of the Lipschitz
part, `n p^3 int u^(-3) dtheta = n p^3 d^(-5/2)`. At `n ~ p^(-3)` and `d = exp(-a y)` this is
`exp(5 a y/2)`: a double exponential. So "no Gronwall factor growing with the step count `n`" is
exactly the statement that the remainder is an `f`-multiple: the `f` of `R_n = f Rhat_n` cancels
the `f` of `dtheta/dlambda = f Ghat^theta`, and the exponent becomes `2 pi L` with `L` mass-only.
Program: `the_module_makes_the_gronwall_exponent_free_of_n_and_d`,
`the_without_module_exponent_grows_for_s_above_six_fifths`.

## 5. The two patched sections

At `theta = 0`, `u = 1 + e cos phi`; at `theta = pi`, `u = 1 - e cos phi`. Since `e >= 0` and
`|cos phi| <= 1`,

    max(1 + e cos phi, 1 - e cos phi) = 1 + e |cos phi| >= 1.                              (5.1)

So at least one of the two sections has `u >= 1`. Choose it. This is the combinatorial part;
program `one_candidate_section_has_u_at_least_one`, `the_section_choice_is_exhaustive`. On a section
with `u >= 1` the section is transverse with a `d`-free rate `dtheta/dlambda = f Ghat^theta >= c p^3`,
and the reduced chart maps have `d`-free `C^5` norms by section 2 (the section is away from
apocentre).

**The choice is stable over one circuit (shown, no read value).** In the theta clock the outer apse
angle moves by `|d phi/dtheta| = |X_phi|/|X_theta| <= 2 C p^3` on the arc (section 2: `|X_z| <= C p^3`,
`|X_theta| >= 1/2`), and the circuit is theta-length `2 pi`. Hence

    |Delta phi| <= 4 pi C p^3 =: Dphi = o(1).                                              (5.2)

So a section with `u >= 1` at entry keeps `u >= 1 - Dphi >= 1/2` at exit (while `Dphi <= 1/2`), and
**no value from note 183 is used**: the drift is bounded directly from the field bound in `NFP`.
Program: `the_section_choice_survives_one_circuit`.

**The bounds do not depend on the entry section.** Sections 1 to 4 integrate over the whole angular
circuit. The leading apocentre integrals `int_0^(2 pi) u^(-k) dtheta` are `phi`-independent at fixed
`(e, phi)` by the change of variable `theta -> theta + phi`, so they are the same for either
candidate; along the orbit `e` and `phi` drift by `O(p^3)` per circuit, so this is the leading-order
identity and the drift is a lower-order correction (a hand join, section 9). Any subinterval
containing the apocentre has the same `d^(1/2-k)` bound, so moving the endpoint between the two
candidates changes only the constant. Program:
`the_apocentre_integral_is_independent_of_the_entry_section` checks that the exponent `1/2 - k` is
non-positive for every `k >= 1`, i.e. that the bound decays in `d`; the change of variables itself is
not machine-checked. Hence (3.4) and (4.1) hold on the patched section with unchanged powers, and no
case at `phi` near `0` or `pi` is omitted.

**The one remaining reading, named.** What is *not* derived here is that the two return maps (on the
two sections) are related by the flow of `NFP` over the angular shift between the sections — i.e. it
is taken that `E3` on the union section is the same statement as on either section. This is the
"way back through `Phi_n`" of r2-g2 section 6, and it is a d-free reparametrisation (`|dtheta/dlambda|`
bounded above and below by mass-only constants). It is a join of `NFP`, not of the comparison.

## 6. The norm is taken in `j`, and not in `t`

On the real band `u >= c(d + s^2)`, so the closest zero of `u` to the real band is at distance of
order `d` (where `1 - e ~ c d` in the apocentre direction). Differentiating in `t` costs one `u^(-1)`
per derivative, i.e. `d^(-1)` at apocentre; differentiating in `j = t/d` costs `d` times that, so
the `j`-units reimburse exactly the apocentre pole. This is (3.3), the reason `q = 5/2` and not
`5/2 + m`. The same factor is what forces the norm into `j` in the Cauchy-based sibling versions:
complexifying an initial datum in `t` by a `d`-free radius would cross `u = 0`, since
`1 - e^2 = 2 t H^2 p^2/(rho K^2)` is linear in `t`. In the real-band proof here no polydisc is
taken.

## 7. Exponent bookkeeping

Combine (3.4) and (4.1). Since `0 < d < 1` and `0 < p < 1`,

    d^(-1) <= d^(-5/2) <= d^(-17/2) <= p^(-3) d^(-17/2),

so `||e||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps_hat <= C p^(-3) d^(-17/2) exp(-c0/p^3)`. This is
E3 with `m = 3`. The assigned `q = 17/2 = 1 + (5/2 + 5)` is an upper bound on the derived `5/2`;
program `the_assigned_loss_is_seventeen_halves`, `the_sharp_loss_is_below_the_assigned_loss`,
`the_full_relative_loss_is_below_the_assigned_loss`. At the H6 cutoff `a = c0/N_H` with
`N_H = B + J + 11 >= 18`, the sharper rate `c0 - 5a/2` is above `6a` (even `c0 - 15a/2` is), so the
H6 arithmetic is untouched; program `the_floor_turns_the_d_power_into_an_exponent`.

## 8. Precise obstructions

**The `d^(-5/2)` loss cannot be lowered on the arc return.** The apocentre integral `int u^(-3) dtheta`
is of exact order `d^(-5/2)`: near apocentre `u = (1-e) + O(s^2)` with `1 - e ~ c d` and
`d(1-e)/dt = O(1)`, so the substitution `s = sqrt(d) r` gives `int u^(-3) ~ d^(-5/2)` with both
bounds attained. At apocentre `d_t u = -e'(t) + O(s)` has the fixed sign `-e' < 0`, so the
apocentre weight is non-degenerate and the `d^(-5/2)` is attained, not merely an upper bound. Any
comparison that carries the real orbit along the arc against the normal one pays this `d^(-5/2)`;
`q = 5/2` in the `(lambda, j)` norm is optimal **for this method**. This is a limit of the
arc-return comparison, not a claim about the true return map.

**The module cannot be dropped.** Without `NFP`'s module the same route has the Gronwall exponent
`n p^3 d^(-5/2)` (section 4), a double exponential at the floor; the program checks that the
`p`-exponent `3 - 5s/2` of this factor (with `d = p^s`) is positive only for `s < 6/5` and negative
for `s > 6/5`. So E3 as stated — a power loss only, with no `n`-Gronwall — cannot hold on any
module-free comparison of this shape.

**A `d`-dependent tube would also break it.** If the tube width in `NFP` were `sigma = sigma0 d^k`,
then `b0 = c' d^(k + B1)` and no averaging step exists at the floor
([r3-k2-graph-nf-chart-bounds](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) section 7). The `d`-free
width of the analytic tube is thus exactly what the exponential rate `c0` needs, and it is why the
polydisc content of `NFP` cannot be avoided — but it is needed to prove `NFP`, not to bound the
comparison.

**The comparison needs no complexification.** The task's crux was that `CH-lambda` needs a full
polydisc of radius `sigma0` about every real point, because Cauchy needs `Re t` up to `7d + sigma0`.
In the proof above the comparison uses no Cauchy estimate, so it does not need that domain: it needs
only the real-band facts of section 2. The `d`-free tube enters only through `NFP`. (And `CH-lambda`
itself is available on the full polydisc: [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md)
section 3 shows `1 - e^2` stays in `[-1/32, 1/32]` on `Re t <= 8d + sigma0`, so the principal branch
of `e` is single-valued there.)

## 9. What is shown, and what is not

**Shown here, given `NFP`:** the slow-row Gronwall (1.3) with a mass-only exponent; the gap and the
field bound from the conic identity (section 2); the two-piece lambda-row bounds (3.2) and the
uniform derivative count (3.4); the `j` row (4.1); the section patch (5.1)-(5.2) and the
entry-section exponent; the without-module obstruction; the `j`-unit logic; the exponent arithmetic.

**Named sorry:** `NFP`, one, in place of the previous version's two (`AVG-MOD`, `BAND-REAL`).

**Hand joins, written inline, not machine-checked:** Gronwall over the angular circuit;
differentiation under the integral sign; Faa di Bruno for `D^j u^(-2)`; the apocentre integral; the
`phi`-independence of the full-circuit integral; the "way back" between the two sections (section 5).

**Model check:** the program machine-checks one Gronwall instance with a fixed one-sided Lipschitz
constant `3` (no `n`, no `d` in the exponent) to pin the "constant `K`" step; it is a model of the
mechanism, not the comparison itself.

**Not claimed:** that `NFP` holds unconditionally; E2 (the no-`j`-drift of the normal form, a
separate input for the parent's (c)/(d); `NFP` supplies it only in the symplectic-Lie form); the
`d`-uniform all-time invariant graph of H41/J5; `S4(EXCL)`; sharpness of the constants.

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-mod-est-comparison.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-mod-est-comparison.chem.py

The exact output is recorded in the returned structured result. The program checks: the apocentre
integral exponents, the two lambda-row pieces, the uniform `d^(-5/2)` derivative count and the `j`
reimbursement, the `lambda`-derivative count, the `j` row, the assigned-loss comparisons, the floor
arithmetic, the gap from the conic identity, the without-module exponent and its `6/5` threshold,
the section-patch identity, the apse-drift stability, the entry-section exponent, and one Gronwall
model with a fixed constant. Its only `sorry` is `NFP`. No float run.

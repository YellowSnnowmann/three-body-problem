# h4-k2-graph-mod-est-comparison. E3 by a real-band comparison: the module removes the n-Gronwall, the polydisc is dropped, the patch is shown

Leaf `h4-k2-graph-mod-est-comparison`, kind new-math. Program:
[h4-k2-graph-mod-est-comparison.chem.py](h4-k2-graph-mod-est-comparison.chem.py).

**Verdict: proved-conditional. Strictly closed: no.**

E3 is the comparison of the real and normal return maps in the `C^5` norm in `(lambda, j)`, with no
Gronwall factor growing with the step count `n`, on both patched sections. This pass changes the
proof, not the target.

1. **The comparison is made on the real band, and the polydisc is dropped from it.** The required
   `C^5(lambda,j)` bounds are obtained by differentiating the comparison integral in the initial
   data and closing a Gronwall for the variational flow, not by Cauchy on a complex tube. So the
   full-polydisc hypothesis the task calls the crux — `CH-lambda`, needing `Re t` up to `7d+sigma0`
   — is **not a hypothesis of E3 any more**. It survives only inside the averaging input `AVG-MOD`,
   where the sibling chain already needs it, and where (section 7) a `d`-dependent width would
   destroy the rate `c0`. This answers the stated crux directly: the comparison needs no
   complexification at all.
2. **Two inputs, named.** `AVG-MOD` (the module averaging theorem: the lambda-clock field is
   `x' = f (Fhat_n + Rhat_n)` with `Rhat_n` a `d`-free `f`-multiple of exponentially small size) and
   `BAND-REAL` (the real-band tameness of the reduced chart and its rates, with the apocentre gap
   `u >= c(d+s^2)` and the outer field bound `|X_z| <= C p^3`). These replace the previous version's
   three sorries `CHART-TUBE`, `RATES-TUBE`, `COFACTOR`; the transitive dependence on the analytic
   tube is unchanged, but E3 no longer states it.
3. **The loss is `d^(-5/2)` in `C^5(lambda,j)`**, so the assigned `d^(-17/2)` follows a fortiori
   with `m = 3`; the conservative all-variable `d^(-15/2)` is also below the assigned value.
   Section 8 shows both the `d^(-5/2)` and the necessity of the module are genuine, not artefacts.
4. **The section patch is shown in the theta clock** (section 6): `|d phi/dtheta| = |X_phi|/|X_theta|`
   `<= C p^3`, the circuit is theta-length `2 pi`, so `|Delta phi| <= 2 pi C p^3 = o(1)` and the
   chosen section stays away from apocentre. The previous version's outer-apse reading join is gone.
5. **The `j`-units are forced.** The comparison loses one `u^(-1)` per `t`-derivative, so a `t`-norm
   loses `d^(-1)` per derivative at apocentre; the `j`-units (`d/dj = d d/dt`) reimburse it, and the
   norm in `j` is `d`-free. Section 5.

**Why the real-band route is the route to E3 and not a nearby statement.** E3 is a statement about
the difference of two return maps, i.e. about the difference of two flows of the fields
`x' = f(Fhat_n + Rhat_n)` and `x' = f Fhat_n` over one circuit. That difference is an integral along
the real arc of real-band quantities; no analytic continuation is needed to bound it. The `C^5` norm
in `(lambda,j)` is then a finite number of real derivatives of that integral, bounded by the real
variational flow. The only place complexification is used at all is inside `AVG-MOD`, where it is
used to *prove* the size of `Rhat_n`; it is not used to *state or bound the comparison*.

## Sources, and whether they were read

| Source | Status and use |
|---|---|
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **Read in full.** Statement of E1, E2, E3; the assigned `q = 17/2`; the warning that the section patch is an unexamined join. |
| [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 4, 5, 6, 8 | **Read in full.** The lambda-clock factorisation; the `f`-module algebra; the tau-clock comparison; the without-module exponent `n p^3 d^(-5/2)` and its `s = 6/5` threshold. |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md), sections 1 to 8 | **Read in full.** `CH-lambda`; the cofactor recursion with constants; `b0` free of `d`; the width-loss degeneration of section 7. |
| [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 6 | **Read in full.** The clock ratio; the oscillating field `Z_osc` with `b_k = 0`; `u >= c(d+s^2)`; `u >= d/(8 rho K)`. |
| [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) | **Read in full.** The full-polydisc domain of `CH-lambda`, `d0 = min(sigma0/8, rho K/4096)`; reduces the earlier domain crux to `CHART-FIELD`, `IC`. **Its conclusion is now used only as part of `AVG-MOD`, not separately.** |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) | **Read in full.** The star-shaped tube; the real-band reduced rates; the module cancellation of the aborted `1/u`. |
| [h4-k2-graph-cmp-lambda-row](h4-k2-graph-cmp-lambda-row.md) | **Read in full.** An independent real-band comparison for the lambda row `e1`; the `d^(-5/2)` count and the `j`-reimbursement used here are its, extended here to `e = (e1, e2)`, the patch and the module necessity. |
| [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md) | **Read in full.** A symplectic Lie normal form with exact zero drift; proves `MOD-est` from `CH-lie` by the identity `f(x+f w) - f(x) = f int Df(x+s f w).w ds`, so the cofactors carry `Df, D^2 f` and never `Df/f`; reports `d^(-15/2)` in the full relative `C^5` (including the `z` directions). Cited for `AVG-MOD` and for the module half. |
| [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) | **Read in part** (head; the Gronwall length). Its `C^0` loss `d^(-5)` is a conservative overestimate; its lambda-length Gronwall is corrected by [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md). Not imported. |
| [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md) | **Read in part** (head; the `exp(C d^(-3/2))` correction). The tau-clock sibling reaching `d^(-5/2)`. Not imported. |
| [H-ROUND3.md](H-ROUND3.md), "k2" section | **Read.** Lists E1 to E3 as open and the section patch among the k2 obligations. |
| Notes 183, 184, 185 | **Not read.** Nothing rests on them. The previous version's single reading join (note 183 (2)) is removed. |
| Neishtadt 1984; Arnold-Kozlov-Neishtadt; Sanders-Verhulst-Murdock | **Not read.** Nothing rests on them. |

**Joins made only by reading.** The two named sorries `AVG-MOD` and `BAND-REAL` (section 0), and
inside them the facts used: `D B` and `D A_real` `d`-free (from `AVG-MOD`'s `d`-free `C^9` bounds by
Cauchy on `U`), the apocentre gap `u >= c(d+s^2)` with `D^j u = O(1)`, and `|X_z| <= C p^3` on the
arc (from `BAND-REAL`). No other step is taken on trust; Gronwall, the integral differentiation, Faa
di Bruno and the apocentre integral are written inline.

## 0. Statement, notation, and the two named inputs

Let `y = p^(-3)`, `0 < p < p1`, `0 < d <= d0 < 1`, with the H6 floor `d >= exp(-a y)` used only in
the arithmetic. Write `x = (theta, t, z)`, `m = dim x = 8`, with `theta` the outer angle, `t` the
centred action, `z` the remaining slow variables (including the outer apse angle `phi`). Write
`j = t/d` for the relative action and `lambda` for the inner mean longitude. On the real band

    u = 1 + e cos(theta - phi),        f = K^2 u^2 / (H^3 n(a)),        |f| <= C_f p^3.

The lambda clock is `lambda' = 1`, `x' = f Ghat(lambda, x)`, with `f` independent of `lambda`. The
two candidate return sections are `theta = 0` and `theta = pi`, patched as in section 6.

> **E3 (comparison, power loss only, no `n`-Gronwall).** Assume `AVG-MOD` and `BAND-REAL` (below).
> Let `Rhat_n` be the `d`-free remainder of `AVG-MOD`, `R_n = f Rhat_n`, and put
> `eps_hat = ||Rhat_n||_{C^9(U)} <= C exp(-c0/p^3)` with `c0` free of `d`. For both patched sections,
> over one circuit, the real and normal return maps differ by `e = (e1, e2)` with

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps_hat,
    ||e2||_{C^5(lambda,j)} <= C d^(-1) eps_hat,

> and therefore `||e||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) exp(-c0/p^3) <= C p^(-3) d^(-17/2) exp(-c0/p^3)`.
> The exponent in the Gronwall step is a mass-only constant, independent of `n` and of `d`.

**AVG-MOD (the module averaging theorem).** There are `c0, C > 0`, free of `d`, and for every small
`p` an integer `n ~ p^(-3)`, such that on a smaller `d`-free tube `U` the lambda-clock field is

    lambda' = 1,        x' = f (Fhat_n(x) + Rhat_n(lambda, x)),

with `Fhat_n`, `Rhat_n` holomorphic and `d`-free, `Fhat_n` within `g0/31` of `<Ghat>` (so
`Fhat_n^theta in [0.9, 1.1]`), `||Rhat_n||_{C^9} <= C exp(-c0/p^3)`, `||Fhat_n||_{C^9} <= C`, and
`R_n = f Rhat_n`, `Fhat_n = <Ghat> + (mean of the f-multiples)` so that `Fhat_n` and `Rhat_n` are
`f`-free. This is Theorem A of
[r3-k2-graph-nf-chart-bounds](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) section 4 and Theorem A
of [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md); its proof needs `CH-lie`, the
`d`-free analytic tube. The module half (`R_n = f Rhat_n` with a mass-only cofactor bound) is shown
in the symplectic-Lie sibling (section 5 there); the analytic half is the recursion of the
nf-chart leaf. **This is the one place the full polydisc is used**; it is needed to *prove* the
exponential size of `Rhat_n`, not to bound the comparison. Because `Fhat_n`, `Rhat_n` are holomorphic
and `d`-free bounded on the `d`-free tube `U`, Cauchy there gives `D B` and `D A_real` `d`-free on the
real band (`B = Fhat_n^x/Fhat_n^theta`, `A_real = Ghat^x/Ghat^theta`, `Ghat = Fhat_n + Rhat_n`,
`Ghat^theta >= 1/2` since `Fhat_n^theta >= 0.9` and `|Rhat_n^theta| <= C exp(-c0/p^3)`).

**BAND-REAL (real-band tameness of the explicit chart).** On the real band, for every `d` in
`(0, d0]`:

* `u >= c d`, and near apocentre `u >= c(d + s^2)` with `s` the signed angle from apocentre;
* `D^j u = O(1)` uniformly in `d` (a `d`-free tame function of `(theta, t, z)`); more generally the
  explicit chart functions `e, H, phi` and the rates have `d`-free real derivatives;
* `|X_z| <= C p^3` on the arc (every slow row of the reduced field), with `X_theta = 1 + O(p^3)`.

The gap and the `D^j u` bound are [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md)
sections 4 and 5 (with `b_k = 0`); the row shapes and the star-shaped real-band tube are
[h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md). Named `sorry`: `BAND-REAL` and the three
facts inside it.

## 1. The comparison: the slow rows (Gronwall, length 2 pi, no `n`)

Use `theta` as the independent variable over exactly one circuit, `theta_s <= theta <= theta_s + 2 pi`.
Both circulations are total (their rates are `f Ghat^theta` and `f Fhat_n^theta`, and `f > 0`,
`Ghat^theta, Fhat_n^theta >= 1/2`), so `theta` is a valid clock over the whole circuit. Both orbits
start at the same real `x_0` on the section. Write `delta x = x_real - x_norm`. In the theta clock,

    d(delta x)/dtheta = D B(x_norm) delta x + [A_real(x) - B(x)] + O(|delta x|^2),       (1.1)

with `B = Fhat_n^x/Fhat_n^theta` and `A_real = Ghat^x/Ghat^theta` the normal and real slow angular
fields. The bracket is

    A_real - B = (Rhat_n^x Fhat_n^theta - Fhat_n^x Rhat_n^theta) / (Ghat^theta Fhat_n^theta)
               = O(eps_hat),                                                             (1.2)

because `Ghat^theta = Fhat_n^theta + Rhat_n^theta >= 1/2` and `Fhat_n^theta >= 0.9`, and `Fhat_n^x`
is `d`-free bounded. `D B` is `d`-free (`AVG-MOD`); let `L = ||D B||`, a mass-only number. Gronwall
over `[0, 2 pi]` gives

    |delta x| <= (2 pi) C eps_hat exp(2 pi L) <= C eps_hat,        d-free.                (1.3)

This is deceptively simple and it is the point of the whole leaf: the **length is `2 pi` in `theta`,
not the lambda-length `~ p^(-3) d^(-3/2)`** of one circuit. The exponent is `2 pi L` with `L` a
mass-only constant — it carries neither `n` nor `d`. (A lambda-length Gronwall would give
`exp(C p^(-3) d^(-3/2))`, an exponential in a power of `d`; see
[h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md) for the same correction.)

## 2. The lambda row: two pieces and the uniform derivative count

The lambda advance over one circuit is `T = int dtheta / (f Ghat^theta)`. Write `h = 1/(f Ghat^theta)`
and `h_n = 1/(f Fhat_n^theta)`. Then

    e1 = T_real - T_norm = int [h(x_real) - h(x_norm)] dtheta + int [h(x_norm) - h_n(x_norm)] dtheta.
                                                                                          (2.1)

**Piece 1 (from `delta x`).** `1/f = K^(-2) H^3 n(a) u^(-2)`, so `D(1/f) = O(p^(-3) u^(-2))` times
one `u^(-1)`: `|Dh| <= C p^(-3) u^(-3)` (the factor `1/Ghat^theta` is `d`-free and smooth, and
`D^j u = O(1)` by `BAND-REAL`). With (1.3),

    |int [h(x_real) - h(x_norm)] dtheta| <= C p^(-3) (int u^(-3) dtheta) eps_hat
                                        <= C p^(-3) d^(-5/2) eps_hat.                     (2.2)

**Piece 2 (from the remainder).** `h - h_n = -(1/f) Rhat_n^theta / (Ghat^theta Fhat_n^theta)`, so
`|h - h_n| <= C p^(-3) u^(-2) eps_hat`, whence `<= C p^(-3) (int u^(-2)) eps_hat = C p^(-3) d^(-3/2) eps_hat`.
Piece 1 dominates (`d^(-5/2) >= d^(-3/2)` for `d < 1`), so `|e1| <= C p^(-3) d^(-5/2) eps_hat` in `C^0`.

**Derivatives — the uniform count.** The apocentre estimate is `int (d + s^2)^(-k) ds <= C_k d^(1/2-k)`
for `k >= 1` (the integral is finite and the substitution `s = sqrt(d) r` gives the power). One more
`t`-derivative of the integrand costs one more `u^(-1)` (`D^j u = O(1)`, `d`-free), so `m`
`t`-derivatives give `int u^(-3-m) = C d^(-5/2-m)`. In the relative chart `d/dj = d d/dt`, so `m`
`j`-derivatives multiply by `d^m`:

    d^m * d^(-5/2-m) = d^(-5/2),        for every m.                                      (2.3)

A `lambda`-derivative acts on `Rhat_n(lambda, x)` and on the orbit's `lambda`-dependence, which is
`O(eps_hat)` because the field is `lambda`-free except for `Rhat_n` and the normal field is
`lambda`-free; so each `lambda`-derivative carries one factor `eps_hat` and **no** power of `d`. Hence

    ||e1||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps_hat.                                  (2.4)

If one charges a `C^5` derivative to the other section coordinates (`phi` and the rest, i.e. the
directions in `z`), each costs a `u^(-1)` with no reimbursement, and the full relative `C^5` loss is
`d^(-5/2-5) = d^(-15/2)`; this is the value reported by the symplectic-Lie sibling's Theorem C. It is
still below the assigned `d^(-17/2)`. The target's norm is `C^5(lambda, j)`, so (2.4) is the sharp one.

## 3. The `j` row

`e2 = delta t / d` and `|delta t| <= |delta x| <= C eps_hat` by (1.3). A `j`-derivative of `e2` is
`d (d/dt)(delta t/d) = (d/dt) delta t`, `d`-free by `BAND-REAL`; a `lambda`-derivative of `e2` costs
the single `d^(-1)` of the `j` units and one `eps_hat` (the orbit's `lambda`-dependence is `O(eps_hat)`).
Hence

    ||e2||_{C^5(lambda,j)} <= C d^(-1) eps_hat.                                           (3.1)

Since `d^(-1) <= d^(-5/2)` for `d < 1`, the combined loss is `d^(-5/2)`, and

    ||e||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) exp(-c0/p^3) <= C p^(-3) d^(-17/2) exp(-c0/p^3).   (3.2)

This is E3 with `m = 3`.

## 4. Why the module is exactly what removes the `n`-Gronwall

Contrast the two cases in the theta clock, where `dx/dtheta = (field)^x/(field)^theta`.

* **With `AVG-MOD`.** `Ghat = Fhat_n + Rhat_n`, so the normal slow field is `B = Fhat_n^x/Fhat_n^theta`
  and the difference is `O(eps_hat)` with a `d`-free constant, (1.2). The Gronwall exponent is
  `2 pi L` with `L` mass-only: no `n`, no `d`.
* **Without `AVG-MOD`.** The averaging gives only `F_n = f Fhat_1 + E_n` with `|E_n| <= C n p^6`, and
  `E_n` is **not** an `f`-multiple. The forcing is then `E_n/f`, of size `n p^3 u^(-2)` and Lipschitz
  `n p^3 u^(-3)`. The Gronwall exponent is the integral of the Lipschitz part,
  `n p^3 int u^(-3) dtheta = n p^3 d^(-5/2)`. At `n ~ p^(-3)` and `d = exp(-a y)` this is
  `exp(5 a y/2)`: a double exponential. The program checks this exponent and its `s = 6/5` threshold.

So "no Gronwall factor growing with the step count `n`" is exactly the statement that the remainder
is an `f`-multiple: the `f` of `R_n = f Rhat_n` cancels the `f` of `dtheta/dlambda = f Ghat^theta`,
and the exponent becomes `2 pi L` with `L` mass-only. This is the clause E3 asks for, and it is what
`AVG-MOD` supplies.

## 5. Why the norm is taken in `j`, and not in `t`

On the real band `u >= c(d + s^2)`, so the closest zero of `u` to the real band is at distance of
order `d` (where `1 - e ~ c d` in the apocentre direction). Differentiating in `t` costs one `u^(-1)`
per derivative, i.e. `d^(-1)` at apocentre; differentiating in `j = t/d` costs `d` times that, so the
`j`-units reimburse exactly the apocentre pole. This is (2.3), the reason `q = 5/2` and not
`5/2 + m`. The program checks `m + (-5/2 - m) = -5/2` and the `d` reimbursement.

The same factor is what forces the norm into `j` in the earlier, Cauchy-based version of this leaf:
there, complexifying an initial datum in `t` by a `d`-free radius would cross `u = 0`, since
`1 - e^2 = 2 t H^2 p^2/(rho K^2)` is linear in `t`, so a `t`-polydisc of `d`-free radius leaves the
region where `1/f` is holomorphic. In the real-band proof here no polydisc is taken; the `j`-units
appear only as the factor `d` in `d/dj = d d/dt`, and the same factor corrects the count. The two
explanations agree on the exponent.

## 6. The two patched sections

At `theta = 0`, `u = 1 + e cos phi`; at `theta = pi`, `u = 1 - e cos phi`. Since `e >= 0` and
`|cos phi| <= 1`,

    max(1 + e cos phi, 1 - e cos phi) = 1 + e|cos phi| >= 1.                              (6.1)

So at least one of the two sections has `u >= 1`. Choose it. This is the combinatorial part; the
program checks it by cases on `cos phi >= 0`. On a section with `u >= 1` the section is transverse
with a `d`-free rate `dtheta/dlambda = f Ghat^theta >= c p^3`, and the reduced chart maps have
`d`-free `C^5` norms by `BAND-REAL` (the section is away from apocentre).

**The choice is stable over one circuit (shown).** In the theta clock the outer apse angle moves by
`|d phi/dtheta| = |X_phi|/|X_theta| <= C p^3` on the arc (`BAND-REAL`: `|X_z| <= C p^3`, and
`X_theta = 1 + O(p^3)` so `|X_theta| >= 1/2`), and the circuit is theta-length `2 pi`. Hence

    |Delta phi| <= 2 pi C p^3 = o(1).                                                     (6.2)

So a section with `u >= 1` at entry keeps `u >= 1 - e|Delta cos phi| >= 1 - O(p^3) >= 1/2` at exit,
and **no value from note 183 is used**: the drift is bounded directly from the already-used field
bound. This removes the previous version's single reading join.

**The bounds do not depend on the entry section.** Sections 1 to 3 integrate over the whole angular
circuit. The leading apocentre integrals `int_0^(2 pi) u^(-k) dtheta` are exactly `phi`-independent
by the change of variable `theta -> theta + phi`, so they are the same for either candidate; and
moving the endpoint between the two candidates is an angular restriction of the same integrals, away
from apocentre all fields and chart maps being `d`-free. Hence (2.4), (3.1) hold on the patched
section with unchanged powers, and no case at `phi` near `0` or `pi` is omitted.

## 7. Exponent bookkeeping

Combine (2.4) and (3.1). Since `0 < d < 1` and `0 < p < 1`,

    d^(-1) <= d^(-5/2) <= d^(-17/2) <= p^(-3) d^(-17/2),

so `||e||_{C^5(lambda,j)} <= C p^(-3) d^(-5/2) eps_hat <= C p^(-3) d^(-17/2) exp(-c0/p^3)`. This is
E3 with `m = 3`. The assigned `q = 17/2 = 1 + (5/2 + 5)` is an upper bound on the derived `5/2`; the
program checks `5/2 <= 17/2` and `1 + (5/2 + 5) = 17/2`. At the H6 cutoff `a = c0/N_H` with
`N_H = B + J + 11 >= 18`, the exponent is `c0 - 5a/2` (or `c0 - 17a/2` for the assigned form), both
above `6a`; the sharper `5/2` only loosens the requirement on `N_H` (to `N_H >= 9` for the derived
loss), so the H6 arithmetic of the decision leaf is untouched.

## 8. A precise obstruction, and what stays open

**The `d^(-5/2)` loss cannot be lowered on the arc return.** The apocentre integral
`int u^(-3) dtheta` is of exact order `d^(-5/2)`: near apocentre `u = (1-e) + O(s^2)` with
`1 - e ~ c d` and `d(1-e)/dt = O(1)`, so the substitution `s = sqrt(d) r` gives `int u^(-3) ~ d^(-5/2)`
with both bounds attained. Any comparison that carries the real orbit along the arc against the
normal one pays this `d^(-5/2)`; `q = 5/2` in the `(lambda, j)` norm is optimal **for this method**.
This is a limit of the arc-return comparison, not a claim about the true return map.

**The module cannot be dropped.** Without `AVG-MOD` the same route has the Gronwall exponent
`n p^3 d^(-5/2)` (section 4), a double exponential at the floor; the program checks that the
`p`-exponent `3 - 5s/2` of this factor (with `d = p^s`) is positive only for `s < 6/5` and negative
for `s > 6/5`. So E3 as stated — a power loss only, with no `n`-Gronwall — cannot hold on any
module-free comparison of this shape. The module property is not a convenience; it is the content.

**A `d`-dependent tube would also break it.** If the tube width in `AVG-MOD` were `sigma = sigma0 d^k`,
then `b0 = c' d^(k+B1)` and no averaging step exists at the floor
([r3-k2-graph-nf-chart-bounds](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) section 7). The
`d`-free width of the analytic tube is thus exactly what the exponential rate `c0` needs, and it is
why the polydisc content of `AVG-MOD` cannot be avoided — but it is needed to prove `AVG-MOD`, not
to bound the comparison.

**The comparison needs no complexification (why the crux is bypassed).** The task's crux was that
`CH-lambda` needs a full polydisc of radius `sigma0` about every real point, because Cauchy needs
`Re t` up to `7d + sigma0`. In the proof above the comparison uses no Cauchy estimate, so it does not
need that domain: it needs only the real-band facts `BAND-REAL`. The `d`-free tube enters only
through `AVG-MOD`.

**What is shown here**, given the two inputs `AVG-MOD` and `BAND-REAL`: the slow-row Gronwall (1.3)
with a mass-only exponent; the two-piece lambda-row bounds and the uniform derivative count (2.4);
the `j` row (3.1); the section patch and its stability (6.2); the without-module obstruction; the
`j`-unit logic. **Named sorries:** `AVG-MOD`, `BAND-REAL`. **Hand joins, written inline, not
machine-checked:** Gronwall over the angular circuit; differentiation under the integral sign; Faa
di Bruno for `D^j u^(-2)`; the apocentre integral; the `phi`-independence of the full-circuit
integral. **Model check:** the program machine-checks one Gronwall instance with a fixed one-sided
Lipschitz constant `3` (no `n`, no `d` in the exponent) to pin the "constant `K`" step; it is a model
of the mechanism, not the comparison itself.

**Not claimed:** E2 (no `j`-drift of the normal form, which is a separate input for the parent's
(c)/(d)), the `d`-uniform all-time invariant graph of H41/J5, `S4(EXCL)`, or sharpness of the
constants. E3 does not use or prove E2.

## 9. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-mod-est-comparison.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-mod-est-comparison.chem.py

The exact output is recorded in the returned structured result. The program checks: the apocentre
integral exponents, the two lambda-row pieces and their comparison, the uniform `d^(-5/2)`
derivative count and the `j` reimbursement, the `j` row, the assigned-loss comparisons, the floor
arithmetic, the without-module exponent and its `6/5` threshold, the section-patch identity, the
apse-drift inequality, and one Gronwall model with a fixed constant. It has no float run. The two
named sorries `AVG-MOD`, `BAND-REAL` are `sorry` theorems; the analytic steps are `given` assumptions
in the scalar theorems.

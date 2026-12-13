# R3 K1. The constants of the H21 induction do not depend on d

Lemma `r3-k1-data-d-free-induction-constants`, kind reduction. Serves
`r2-g1-h21-induction-and-p-analyticity`. Program:
[r3-k1-data-d-free-induction-constants.chem.py](r3-k1-data-d-free-induction-constants.chem.py).

**Status: proved-conditional, with a gap in hypothesis S (adversarial check, round 3).**
S1 and S2 are assumed and are **not** what the saturated-tube leaf proves: that leaf gives
`S_sigma = union_t g_t(T_sigma) in T_(C sigma)` for the Hermitian-norm tube, not invariance of
the per-coordinate polydisc union `T_tau` of N, and not invariance of each `T_tau(c)` with the
same outer centre `y`. Lemmas M, P and C use exactly that (`g_t z` stays in `T_tau(c)`, norm
not widened). With the plain tube one gets `g_t z in T_(C tau)(c_t)` (same `y`, other inner
centre), so Lemma M needs the norm taken on the saturated tube, with inner widths divided by
`C`. That repair keeps every constant d-free but is not written. Also D1's source tube
(`r3-k1-data-relative-cauchy`, read) is in `(q, Y', t)` with no `V'` width, so the `V'` width
`c_m|y|^-1/2` of N is not tested by D1 (harmless only if Psi does not depend on `V'`). The
d-freeness conclusion rests on these joins. Previous status: Every step from the hypotheses (section 1) to the
conclusion is shown by hand. The program checks the exponent arithmetic, the loss budget, the
weight inequalities and the shape of the recursion. The analytic steps are named `sorry` there.
The hypotheses are not proved here. Two corrections to the statement as given (section 6). The
answer to the question: **beta1 = 0** (and beta0 = 0): the constants do not depend on d at all.
Nothing was weakened.

## 0. Joins by reading, and sources

Joins that no program checks:

* **J1. D1, relative form.** `Psi = p^6 psi`, `|psi| <= M |y|^-3` on the relative tube, `psi`
  holomorphic in `|p| <= p0* = sqrt(t*)`, with `M, r0, Rq0, t*, sigma` free of d. Taken from
  `r3-k1-data-relative-cauchy.md` (**read**, whole), which takes it from the Schwarz and branch
  lemmas. Those two I did not read. So D1 is quoted from a file I read that quotes others.
* **J2. D2 to D4.** D2 (`rho B = p^2 rho J'`) and D3 (the bracket
  `{,}_in + (p/rho) {,}_out`) are as in `r2-g1-h21-induction-and-p-analyticity.md`
  (**read**, sections 0 to 7). D4 is `r3-k1-data-saturated-tube.md`: it appeared in the tree
  while I worked, and I **read** its header, section 1 (the claim), and sections 2 and 4
  (first integrals, Gronwall). From it I take: `S_sigma = union_t g_t(T_sigma)` lies in
  `T_(C sigma)` (`C = exp(2 pi Lambda)`, d-free), `0.60 <= |omega| <= 2.16` on it, `g_t`
  inner only. I did not read its sections 5 to 7. Its tubes use the Hermitian norm, which I
  do not use (hypothesis S, section 1, says what I need). Where S goes beyond what that leaf states, it is
  marked as a hand join in section 7.
* **J3. The circle action.** `g_t` is inner only, `2 pi`-periodic, canonical, and `{H0, F} = omega
  d/dt (F o g_t)` with `omega = I^-3`. This is D4 of the induction leaf (read there).
* **J4. The Lie step.** The scheme (generator `chi Z_s`, time-one flow, Taylor with remainder of
  order 2, the weight table, `delta = sigma/(6n)`, loss `3 delta` per step) is that of
  `r2-g1-h21-induction-and-p-analyticity.md` and `r2-g1-h21-lie-step-cauchy-weights.md` (both
  **read**: the second, sections 1 to 9). I redo the estimates in the relative form. I do not
  reuse their sup-norm constants, which have no `|y|` in them.
* **J5. Textbook, not looked up.** Cauchy on a polydisc, holomorphic dependence of ODE flows,
  Taylor with integral remainder, Riemann's removable singularity (for lemma S).

Sources: no paper. Hand verification. **J8 of the lie-step leaf** (a closed form of the
recursion of constants) is not assumed and not needed: section 5 shows the recursion is a
finite computation on d-free numbers, which is all that d-freeness asks.

## 1. The setting and the hypotheses

**Variables.** Inner `(q, u)`, scaled outer `(Y', V')`, each in `C^3`. `p` complex, `|p| <= p*`.
The Poisson bracket is `{F, G}_p = {F, G}_in + (p/rho) {F, G}_out` (D3), standard in each block:
`{F,G}_in = sum_i (F_qi G_ui - F_ui G_qi)`, six products; the outer one likewise.

**R. The real set.** (From `r3-k1-data-real-set-constants.md` section 1, lines 29 to 34,
**read in part**: on the set `K`, `|Y'| >= 1/16` and `|V'|^2/2 <= K/|Y'|`; the saturated-tube
leaf quotes the same.) A *centre* is a real point `c = (q_r, u_r, y, v)` with `|y| >= r0` and
`|v| <= c2 |y|^-1/2`. Here `r0 = 1/16` and `c2 = sqrt(2K)`, both free of d; the bound on `v` is
`|V'|^2/2 <= K/|Y'|`, read in that leaf. No upper bound on `|y|` is used anywhere, so the bound
`|y| <= 4 rho K / d` of note 183 is never entered. This is where d would come in. It does not.

**N. The relative tube, natural scale.** For `0 < tau <= sigma` and a centre `c` put
`T_tau(c)` = all points with, coordinate by coordinate,

    |q_i - q_ri| <= tau a_q,   |u_i - u_ri| <= tau a_u,
    |Y'_i - y_i| <= tau |y|,   |V'_i - v_i| <= tau c_m |y|^-1/2,

and `T_tau = union_c T_tau(c)`. The four widths are written `a_x(c)`. Numbers `a_q, a_u, c_m`
are free of d. (Per coordinate is the polydisc form. With Hermitian norms every Cauchy
constant below gets the factor `sqrt 3`, as in `r3-k1-data-relative-cauchy.md`.)

**S. The saturated tube (what I use of D4).**
(S1) `T_tau` is invariant under `g_t`, `t` real, and `g_t` leaves `(Y', V', c)`'s outer part
alone. (S2) Cauchy: if `z` is in `T_(tau - delta)(c)`, the closed polydisc about `z` with
radii `delta a_x(c)` lies in `T_tau(c)`. (S3) `omega^-1 = I^3 <= c_omega` on `T_sigma`, with
`c_omega` free of d. The saturated-tube leaf gives (S1) (its claim (i), (iii)) and (S3) (claim (iv): `|omega| >= 0.60`, so
`c_omega = 5/3`; the `Re omega > 0` and `|omega| <= 2.16` are not needed). (S2) is the "nested"
property that J7 of the lie-step leaf flags. It does **not** follow from the statement of that
leaf as written. It follows by its Gronwall step run in reverse time (`g_(-t) = g_(2 pi - t)`):
a ball of radius `delta/C` about `g_t(z0)` lies in `g_t(B(z0, delta))`. So (S2) holds with
inner widths `a_q, a_u` divided by `C`. Hand join, section 7.

**J. The outer Hamiltonian on its scale.** `J' = V'^2/2 - K/|Y'|`, so on `T_sigma`
`|d_V' J'| <= c_J |y|^-1/2` and `|d_Y' J'| <= c_J |y|^-2`, with `c_J` free of d. Follows
from R and N, by `|V'| <= (c2 + c_m sigma)|y|^-1/2` and `|Y'| >= (1 - sigma)|y|`. Shown.

**O. Constants of the masses.** `rho, K, p*_0` depend on masses only (the leaf `r3-k1-data-real-set-constants` has `d` only in the clause `tau in [d/4, 8d]`). Take `p* <= min(1, rho)`.

**D1.** `|psi| <= M |y|^-3` on `T_sigma x P0` for each centre.

## 2. The norm

For `F` holomorphic on `T_tau x P`, weight `a >= 0`, put

    ||F||_(a, tau) = sup over centres c, z in T_tau(c), p in P of  |F(z, p)| |y|^3 |p|^-a,

where `y` is the outer centre of `c`. By lemma S of the induction leaf this is the sup norm of
`F~` with `F = p^a F~`, times `|y|^3`. The weight `|y|^-3` is kept, as the task asks. The
point of the centre-based form: a composition `F o Phi` with `Phi` moving `z` inside the same
`T(c)` is evaluated with the same `y`, so no change of centre ever occurs.

**Lemma C (relative Cauchy).** If `||F||_(a, tau) = N`, then at `z` in `T_(tau-delta)(c)`
every partial satisfies `|d_x F(z)| <= N |p|^a |y|^-3 / (delta a_x(c))`. Proof: (S2) and one
variable Cauchy in the coordinate. QED.

**Lemma M (mean).** `A F = (1/2 pi) int_0^(2 pi) F o g_t dt` has `||A F||_(a, tau) <= ||F||_(a, tau)`
and `A A = A`. Proof: (S1), `g_t` does not move `y`, `p` is a parameter. QED.

**Lemma P (primitive).** Let `A F = 0`. Put `G0 = (1/2 pi) int_0^(2 pi) (t - pi) F o g_t dt` and
`chi F = -omega^-1 (G0 - A G0)`. Then `{H0, chi F} = -F`, `A chi F = 0`, and

    ||chi F||_(a, tau) <= c_chi ||F||_(a, tau),   c_chi = pi c_omega.

Proof. `d/ds (G0 o g_s)|_(s=0) = F`: integrate by parts, the boundary term is
`pi (F o g_(2pi) + F) / (2 pi) = F`, and the mean term `A F = 0` drops. `{H0, G} = omega d/ds
G o g_s` (J3). The sign is fixed by `{H0, chi F} = -F`. The sup of `G0` is at most
`sup|F| (1/2 pi) int_0^(2 pi) |t - pi| dt = (pi/2) sup|F|` (the integral is `pi^2`; the program
checks the same integral for `u = t/pi`). Subtracting the mean doubles it at most. `omega^-1`
is `g`-invariant, so it commutes with `A`, and is at most `c_omega` (S3). Neither `A` nor `chi`
involves `p` or any outer variable. QED. This is the "division lemma constant `omega^-1`". It
is `c_omega`: free of d.

## 3. The two brackets

**Lemma B1 (bracket, weight `a + b`).** For `||F||_(a, tau) = N_F`, `||G||_(b, tau) = N_G`,

    ||{F, G}||_(a+b, tau-delta) <= (beta_0 / delta^2) N_F N_G,
    beta_0 = 6 r0^-3 ( 1/(a_q a_u) + (p*/rho) / (c_m r0^(1/2)) ).

Proof. Six inner products `F_x G_w`, each by Lemma C at most
`N_F N_G |p|^(a+b) |y|^-6 / (delta^2 a_q a_u)`. Multiply by `|y|^3`: the power is `|y|^-3`,
and `|y|^-3 <= r0^-3` by R. Six outer products, each with `(p/rho)` and
`1/(a_Y a_V) = 1/(c_m |y|^(1/2))`: the power of `|y|` after the factor `|y|^3` is `-3 - 1/2`,
so `<= r0^-7/2`, which is `<= r0^-3 r0^(-1/2)`. Sum. (`|p| <= p*`.) QED.
Exponents are checked in the program: inner `-3`, outer `-7/2`.

The outer bracket is thus smaller for large `|y|`, as the task says. The factor is
`1/(sigma |y| sigma c_m |y|^-1/2) = |y|^-1/2/(sigma c_m)`, bounded for `|y| >= r0`.

**Lemma B2 (rho B, weight `b + 3`).** For `||G||_(b, tau) = N_G`,

    ||{rho B, G}_p||_(b+3, tau-delta) <= (beta_1 / delta) N_G,
    beta_1 = 6 c_J max(1, 1/c_m) r0^(-3/2).

Proof. `rho B` has no inner variable, so only the outer bracket acts, with factor
`(p/rho) rho p^2 = p^3` (D2, D3: the `rho` cancels). The six products are
`G_Yi J'_Vi` and `G_Vi J'_Yi`. By Lemma C and J: `G_Y' J'_V'` is at most
`N_G |p|^b |y|^-3 (delta |y|)^-1 c_J |y|^-1/2`, power `-9/2`; `G_V' J'_Y'` is at most
`N_G |p|^b |y|^-3 (delta c_m)^-1 |y|^(1/2) c_J |y|^-2`, power `-9/2`. Times `|y|^3`: `-3/2`,
at most `r0^(-3/2)`. QED. Program: both exponents `-3/2`.

## 4. The flow

For `G = G_s`, `||G||_(s, tau) = g`. The field of `G` is `X = (G_u, -G_q; (p/rho) G_V', -(p/rho) G_Y')`.
By Lemma C on `T_(tau - delta/2)` each component divided by its own width is at most
`(2/delta) g |p|^s` times a power of `|y|`:

* inner (`G_u/a_q`, `G_q/a_u`): `|y|^-3 / (a_q a_u)`, at most `r0^-3/(a_q a_u)`;
* outer, `X^Y'/a_Y = (p/rho) G_V' / |y|`: power `-3 + 1/2 - 1 = -7/2`, and
  `X^V'/a_V = (p/rho) G_Y' / (c_m |y|^-1/2)`: power `-3 - 1 + 1/2 = -7/2`. Both at most
  `(p*/rho) r0^(-7/2) / c_m`.

Put `theta' = max( r0^-3/(a_q a_u), (p*/rho) r0^(-7/2)/c_m )` and

    p*_(s+1)^s = min( p*_s^s,  delta^2 / (4 theta' g) ).

Then for `|p| < p*_(s+1)`, `|X_x|/a_x <= delta/2`: the time-one flow moves every coordinate by
at most `(delta/2) a_x(c)`. It stays in `T_(tau - delta/2)(c)`, **with the same centre**.
Existence and holomorphy in `(z, p)`: as in the lie-step leaf, section 5 (the `delta/2` argument is
the same; widths are per coordinate). So `p*_(s+1)` is a function of `delta, g, theta', s` and
the base constants: no d.

## 5. The induction, with the constants

Write `delta = sigma/(6n)`, `tau_s = sigma - 3(s - 6) delta`. Then `tau_n = sigma - (n-6) sigma/(2n)
> sigma/2`. (Program: `3 (n - 6) delta < sigma/2` for `n` in 7 to 400.) Let `beta = 4 beta_0/delta^2`
(Lemma B1 with loss `delta/2`), `beta_rho = 2 beta_1/delta` (Lemma B2 with loss `delta/2`).

**Invariant `(I_s)` on `T_(tau_s) x P_s`**, `6 <= s <= n - 1`:

    E_s = H0 + rho B - Psibar + M_s + Z_s,
    ||Psibar||_(6) <= M,  ||M_s||_(12) <= m_s,  ||Z_s||_(s) <= z_s,   A M_s = M_s,  A Z_s = 0.

**Base `s = 6`.** `Psibar = A Psi`, `||Psibar||_(6) <= M` (D1, Lemma M). `M_6 = 0`.
`Z_6 = -(Psi - Psibar)`, `z_6 = 2M`.

**Step.** `G_s = chi Z_s`, `||G_s||_(s) <= g_s = c_chi z_s` (Lemma P), `A G_s = 0`. By section 4
the flow `Phi` exists for `|p| < p*_(s+1)`. Taylor of order 2 along `Phi`, as the lie-step leaf:
`F o Phi = F + ad F + R_F`, `R_F = int_0^1 (1-t) (ad^2 F) o Phi^t dt`, `ad F = {F, G_s}`.
The kernel has mass `1/2`. Compositions lose no weight (same centre), so `||R_F|| <= (1/2) ||ad^2 F||`.
Terms and norms (each bracket loses `delta/2`; two brackets lose `delta`, the flow `delta/2`,
margin to the charge `3 delta`):

| piece | `ad F` | norm | `ad^2 F` norm |
|---|---|---|---|
| `H0` | `-Z_s` exactly | `z_s` (weight s) | `beta z_s g_s` (weight 2s) |
| `rho B` | `{rho B, G_s}` | `beta_rho g_s` (s+3) | `beta beta_rho g_s^2` (2s+3) |
| `-Psibar` | `-{Psibar, G_s}` | `beta M g_s` (s+6) | `beta^2 M g_s^2` (2s+6) |
| `M_s` | `{M_s, G_s}` | `beta m_s g_s` (s+12) | `beta^2 m_s g_s^2` (2s+12) |
| `Z_s` | `{Z_s, G_s}` | `beta z_s g_s` (2s) | `beta^2 z_s g_s^2` (3s) |

With `p* <= 1`, every weight in the table other than `-Z_s` and `{rho B, G_s}` is at least
`s + 6` (`s >= 6`; program, `s` up to 119, fails at `s = 5`), so `|p|^w <= |p|^(s+6)`. Let
`r_s` be the sum of the norms of the entries of weight `s + 6` or more (the first-order ones of
`Psibar`, `M_s`, `Z_s`, and all halves of second-order ones):

    r_s = (1/2) beta z_s g_s                         [remainder of H0]
        + (1/2) beta beta_rho g_s^2                  [remainder of rho B]
        + (beta g_s + (1/2) beta^2 g_s^2) (M + m_s + z_s)   [Psibar, M_s, Z_s].

(This is the function `step` of the program.) The `H0` entry `ad F = -Z_s` cancels `Z_s`: the homological equation. Then

    Z_(s+1) = {rho B, G_s} + rest - A rest,   M_(s+1) = M_s + A rest,

    z_(s+1) = beta_rho g_s + 2 r_s,    m_(s+1) = m_s + r_s,

with `||Z_(s+1)||` read in weight `s + 1` (it is in weight `s + 3`, larger). `A M_(s+1) =
M_(s+1)` and `A Z_(s+1) = 0` by W4 of the induction leaf (shown there, uses (S1) and
`g_t rho B = rho B`) and `A A = A`. The tube: `tau_(s+1) = tau_s - 3 delta`.

**Closure.** `z_(s+1), m_(s+1), p*_(s+1)` are built from
`z_s, m_s, M, delta, beta_0, beta_1, c_chi, theta', p*_s, s` by sums, products, quotients and one
`s`-th root. `beta_0` uses `r0, a_q, a_u, c_m, p*, rho`; `beta_1` uses `c_J, c_m, r0`;
`c_chi = pi c_omega`; `theta'` uses `a_q, a_u, c_m, rho, r0`. **None of these is a function of d**
(sections 1 to 4: each came from R, N, S, J, O, D1). Induction on `s` from 6 to `n - 1`:
all `z_s, m_s, g_s, p*_s` are d-free. The map is run in the program on sample rationals with
no argument `d`.

## 6. The result, and the corrections

**Theorem.** Assume R, N, S, J, O and D1 to D3 as in section 1. Fix `n >= 7`. There are
`C_n` and `p*_n > 0` depending on `n, sigma, M, r0, c2, a_q, a_u, c_m, c_omega, c_J, rho, K`
only (so on `n, m, sigma` and the masses once those are, as in the data leaves), such that on
`T_(sigma/2) x {|p| < p*_n}`:

    |Z_n| <= C_n |p|^n |y|^-3,    |G_s| <= C_s' |p|^s |y|^-3   (6 <= s <= n - 1),

with `C_s' = c_chi z_s`. Each step moves every coordinate by at most `(delta/2)` of its width. No `d` occurs. **So the d-slope of every
constant is `beta1 = 0`, and `beta0 = 0`:** the contract S4a may drop the `d`-slope entirely
for this induction, given R, N, S, J, O, D1. Conditional on those, and on (S2) of section 1.

**Corrections to the statement as given.**

1. **`sigma|v|` is the wrong natural scale for `V'`.** The relative width in `V'` must be a
   function of `y`, here `sigma c_m |y|^-1/2`, not `sigma |v|` of the real centre. With
   `sigma |v|` every `V'` Cauchy constant is `1/|v|`, and I have no lower bound
   `|v| >= c |y|^-1/2` on the real set (it fails where the real velocity is small, e.g. at
   a turning point with small angular momentum, **not checked**). On the set where it does hold the
   two choices agree up to constants. `1/(sigma|y| sigma|v|) ~ |y|^-1/2` then holds with
   `c_m` a lower constant of `|v||y|^1/2`; the lemma here does not need it.
2. **"All `G_s` are `<= C_n |p|^n`" is not true.** `G_s` has weight `s`, not `n`:
   `G_s = chi Z_s` and `Z_s` has weight `s` (indeed `s + 2` for `s >= 7`, as `Z_(s+1)` has weight
   `s + 3`). Only `Z_n` has weight `n`. The corrected output is the one in the theorem.
3. **Confirmed.** `delta = sigma/(6n)`, loss `3 delta` per step, total `< sigma/2`: the round 2
   correction is right and used. The disc shrinks (`p*_(s+1) <= p*_s`); it is d-free too.

**Why d does not enter, in one place.** Every product the induction forms has the power of `|y|`
nonpositive after the weight `|y|^-3` is divided out, and `|y| >= r0` is the only fact used about
`|y|`. The two worst cases are the outer bracket, with widths `|y|` and `|y|^-1/2`
(power `-7/2`), and the `rho B` bracket (power `-3/2` in the product). The program shows the outer exponent is
`-3 - x - z` for widths `|y|^x, |y|^z`, so the lemma holds for any widths with
`x + z >= -3`: there is room of `7/2` powers. If a width were taken smaller than `|y|^-3` in
product (nothing in the data asks for it) the lemma would fail.

## 7. Joins by reading, stated exactly

* D1: `M, r0, t*, sigma` free of d (from the relative-cauchy leaf, which quotes Schwarz and
  branch lemmas that I did not read).
* R: `|y| >= 1/16` and `|V'|^2/2 <= K/|Y'|`, read in the real-set-constants leaf (section 1,
  partly). That `K` there is the real set of D1 is a hand join, as in the saturated-tube leaf (its J3).
* S: (S1), (S3) from the saturated-tube leaf (read in part, J2). (S2) is the reverse-time
  Gronwall above, **not written there and not proved here**, only argued in one line. The inner
  widths are then `a_q/C, a_u/C` and the saturated tube sits in `T_(C sigma)` of the plain tube:
  take `sigma` with `C sigma` below the width on which D1 holds, as the induction leaf says.
  `C = exp(2 pi Lambda)` is huge but d-free: the leaf's `K_in` has `a` in `[7/10, 13/10]`,
  `e <= 3/10`, so `eps` stays away from 0 and `I^3` is bounded. Had the data region reached
  `eps -> 0^-` with `d`, `c_omega` would not be d-free and the conclusion would fail.
* J: the form of `J'`, shown from R and N given `B = V^2/2 - K/|Y|`.
* The Lie step: textbook Cauchy, ODE flow, Taylor (J5); no constant tracked in closed form beyond
  the recursion of section 5 (J8 of the lie-step leaf is not needed).

## 8. What the program checks

`uv run chemlean three_bodies/leaves/r3-k1-data-d-free-induction-constants.chem.py`: 8
theorems, 7 pass outright, one rests on `sorry`. `--sorries` lists:

1. relative Cauchy on the nested saturated tubes (hypothesis S) with the widths of N;
2. existence of the time-one flow with displacement at most `delta/2` of each width, and Taylor
   with integral remainder;
3. D1 to D4 in relative form, and R, N, J, O.

Checked in exact rationals: the exponents of `|y|` of every product (all `<= 0`), the flow ratios
(`-3`, `-7/2`, `-7/2`), the room `x + z >= -3` on a grid, the loss budget for `n` in 7 to 400,
the weight inequalities for `s` in 6 to 119 and their failure at `s = 5`, the integral of
`|t - pi|`, and the recursion on sample constants for `n` in 7 to 11. A float run: none.
The program cannot see the tubes or the analysis.

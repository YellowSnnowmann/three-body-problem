# r3-k4-cnew-definition

Round 3 leaf, serves k4-cnew. Kind: new-math (a definition and its checks). Second attempt.
Program: [r3-k4-cnew-definition.chem.py](r3-k4-cnew-definition.chem.py). `uv run chemlean` on it says
"not finished (22 theorems; resting 6 on sorry, 5 on assumptions)". The assumptions are the
`given(rho > 0)`, `given(H > 0)` style hypotheses of the symbolic identities. `--sorries` lists
S-lie, S-K, S-H, S-ecc, S-p and S-D0, and nothing else.

## Verdict

**reduced, with the statement corrected.** The task's `C_new` is a definite smooth function with a
stated domain, norm and constant. The first attempt found three corrections. They stand, and this
attempt adds a missing idea that makes the reduction strictly smaller.

**The missing idea.** The ledger's own `C_new` (S7a, and second-order-averaging section 6) is
`C*`: the formula `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` read in the coordinates of (1). That
function is already explicit. It satisfies (ii) and the differential in (iii) **exactly**, with
no `O(p^12)`. The task's `C_new := C_old o Phi - {C, G}` is a first-order approximation of `C*`.
Because `Phi` keeps `L`, the difference is **exactly** (section 4, program)

    R := C_new - C* = -(rho + C*/H) (t - {H,G}) + t^2 M / (2 rho H^2 (H + t)),
    t := H o Phi - H,   M := |L|^2 - 1.                                            (4.1)

So every claim about `R` is a claim about the one scalar `H` (join S-H). The quadratic part is
`p` times a bounded factor, so it is of weight 13, not 12 (program).

The three corrections of the first attempt, kept:

1. **The bare primitive is not enough.** With `G` only the zero-mean primitive of `Psi_osc`, the
   task's function has `lam`-dependence of weight 9 (section 6, program). `G` must contain the chain
   generator (weights 9, 11). This is ledger S2's `G'`.
2. **`C_new` and `C*` differ by `R`, of weight 12.** Use `C*` where exactness matters.
3. **(iv) loses derivatives for the task's `C_new`:** `D0 R` is `O(p^(9-3j))` in `C^j` (upper bound).
   For `C*` there is no such loss from the function itself (section 8).

New in this attempt, besides (4.1):

- **K is `K0 (1 + O(p^2))`,** not `K0 (1 + O(p))`, given J-weights (section 5).
- **`H = kappa/p + O(p)`,** not `+ O(1)`, on the band (program). It fixes the size of the factors in (4.1).
- **The circular part of the weight-12 second-order term has no `lam`.** It is a holomorphic
  argument on the space of circular inner orbits (section 7, program). So the `lam`-dependence of `R`
  at weight 12 has only two sources: the next generator `G^(12)`, and the inner eccentricity pair
  (S-ecc). This replaces the first attempt's S-rem, a Lie series for `C`, by S-H and S-ecc.

## Joins made by reading, and sources

- [r2-g5-source-ledger](r2-g5-source-ledger.md) sections 2, 3, 6, 7. **Read.** Taken from it: E1, E2,
  `{H,F} = -d_theta F/rho`, `delta = (1 + C/(rho H)) d_theta G`, the scale `P0`, and that `C_new`
  means "the function `C` in those coordinates" (S7a). The ledger program was **not rerun**.
- [Note 183](../notes/183-b-polar-torque.md) sections 1, 2. **Read.** Taken from it: the normal form (1)
  with `D` free of `lam`; rotation invariance of every generator (so `L o Phi = L`); "a bracket with
  `rho B` adds three powers", "brackets between two corrections begin at twelve"; "in outer
  coordinates `p^2 Y`, `V/p` the bracket has factor `p/rho`"; `H = sqrt(K)/p + O(1)`; the shrinking
  domains; "one can use any fixed number of derivatives of the map in the scaled entries".
- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md) section 6. **Read.** `C_old - C_new = O(p^6)`,
  `C_new` defined as `C` in the coordinates of (1).
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 2, 3. **Read.** Sign convention `eps = -1`,
  (3.1), (3.2), and the bound (3.4), which section 5 sharpens.
- [r2-g5-multipole-parity-table](r2-g5-multipole-parity-table.md): **grep only** (first attempt). It covers the
  averaged sector, not `Psi_osc`. Used only for a guess of the weights of `Psi_osc` (J-weights).
- Lie series and Taylor's formula with integral remainder for a time-one map. Textbook, **from memory**.
- Canonical one-form on `T*SO(3)` in the left trivialisation, and the Maurer-Cartan equation
  `d alpha3 = -alpha1 ^ alpha2`. Textbook, **from memory**. The sign is not used; only which pairs of
  forms occur (J-MC).
- No outside paper. No float.

Joins that no program checks:

1. **J-weights.** `Psi_osc` has weights 6, 8, 10 below 12 (no odd weight). From the sizes of the
   multipoles, not derived. Used for the weight list and for `K = K0 (1 + O(p^2))`.
2. **J-conv.** Sign conventions of section 2. They fix the sign of `G`, never a size.
3. **J-domain.** `|A| <= A1 < 1` on the band; note 183 writes `|A| < 1`, which is not uniform (ledger P4).
4. **J-MC.** The symplectic form on circular inner orbits has only `dI ^ alpha3` and `alpha1 ^ alpha2`
   parts (section 7). The program checks the one-form `I alpha3`; the rest is the Maurer-Cartan equation.
5. **J-split.** Near `b = 0` the inner phase space splits, as a symplectic product, into the circular
   orbits and the eccentricity pair (Poincare variables), so a bracket is the circular bracket plus
   the eccentric-pair bracket (section 7).
6. **J-leib.** From bounds on `t` and `t - {H,G}` in `C^k`, bounds on `R` in `C^k` follow from (4.1) by
   the Leibniz rule, since the factors are smooth and bounded on `D_k` (section 4).
7. The six named `sorry` of the program (section 9).

## 1. The statement as posed, and what it means

`Phi` maps **new coordinates to old ones**: a point `z` in the chart of (1) goes to the physical
point `Phi(z)`. `C_old o Phi` is the physical `C` seen from `z`. The ledger writes
`delta := C_old o Phi - C_new`, and says `delta = {C,G} + O(p^12)`. In the ledger, `C_new` is `C`
in the coordinates of (1) (S7a; second-order-averaging section 6). The task turns the equation round
and makes `C_old o Phi - {C,G}` the definition. Both readings are kept here:

- `C* := C(|L|, H)` evaluated at `z`, that is the formula in the new chart (the ledger's `C_new`);
- `C_new := C_old o Phi - {C, G}` (the task's function).

The task's (i) to (iv) are proved below for both, up to the named steps, and (4.1) is the bridge.

## 2. The definition

**Conventions (J-conv).** `{f,g}` is the derivative of `f` along the flow of `g`, and
`Phi_1 = exp(X_G)`, so `f o Phi_1 = f + {f,G} + int_0^1 (1-s) {{f,G},G} o Phi_1^s ds` (Taylor, exact).
The inner flow of `E_0 = -1/(2 I^2)` has `dlam/dt = eps n`, `eps = -1`, `n = I^-3`. If the other sign is
used, `G` changes sign everywhere and no size changes.

**Expansion.** Fix `p`. `|L| = rho kappa / p` with `kappa^2 = K` (exact, `L` is conserved and kept by `Phi`).
In the scaled coordinates of note 183, `Psi_osc` (the part of the potential with zero mean in `lam`)
expands as `p^6 Psi_6 + p^8 Psi_8 + p^10 Psi_10 + O(p^12)` (J-weights).

**Generators.** `S` is the zero-mean primitive in `lam` with `{E_0, S F} = -F`
(`S F = int F dlam / n` for `eps = -1`).

    G_I  = S (p^6 Psi_6 + p^8 Psi_8 + p^10 Psi_10)          weights 6, 8, 10
    G_II = -S {rho B, G_I}, truncated below weight 12       weights 9, 11
    G    = G_I + G_II

The weight 6 part is the circular quadrupole: with `N.i = -c x`, `N.g = y` (ledger section 4),

    A0 = c^2 x^2 - y^2,   B0 = -2 c x y,   G_6 = (3/8) P0 (A0 sin 2lam - B0 cos 2lam),
    P0 = gamma p^6 W^3 (1 + O(p^2)),       W = 1 + X x + Y1 y.

`Phi = Phi_1 o Phi_2 o ... o Phi_m`, `Phi_1 = exp(X_G)`, and `Phi_j = exp(X_{G^(j)})` for `j >= 2` with
`G^(j)` of weight 12 or more, removing the oscillation of the energy at weights 12 to `n - 1` as in note
183 (1). Finitely many maps. Each generator is rotation invariant, so `L o Phi = L` (S-lie).

**The functions.**

    C*    := (|L|^2 - 1 - rho^2 H^2) / (2 rho H)        (H the coordinate H of z)
    C_new := C_old o Phi - {C, G},     {C,G} = -(rho + C*/H) {H,G} = (1 + C*/(rho H)) R_m G.     (2.1)

`R_m` is the rotation of the outer variables about `m` (the flow of `H`, rescaled), so `{H,F} = -R_m F/rho`
(ledger E1). For a function of the outer position only, `R_m` is `d_theta` at fixed `R`; that is how
`d_theta` acts on `G_I`. `G_II` depends on the outer velocity too, and there `R_m` rotates both.

**(i), the finitely many terms.** `C_new` is the sum of:
(a) `C_old o Phi`, the formula `C` composed with `m` explicit time-one maps;
(b) `-(1 + C*/(rho H)) R_m G_6`, with `G_6` above;
(c) the same with `G_8`, `G_10` (multipole and eccentric jets of the potential, one application of `S`);
(d) the same with `G_9`, `G_11` (one more application of `S` and of `{rho B, .}`).
The coefficients of (c) and (d) are finite polynomial expressions in the frame variables; only their
sizes enter (S-K). By (4.1), `C_new = C* + R`, and `C*` is one rational expression in `(|L|, H)`.

## 3. Domain and norm

**Domain.** `D_p`: the band of note 183, `0 < b0 <= -B/p^2 <= b1 < K/2`, inner orbit near circular,
`|A| <= A1 < 1` (J-domain), `|u1|, |u2|, |v|` bounded, `0 < p <= p0`. The maps `Phi_j` live on a finite
chain of shrunk copies; `D_k` is the last one, chosen for `C^k` control (note 183: "on a smaller domain,
with any preassigned finite number of derivatives"). On `D_k`, `H > 0` and `H + t > 0` (since
`H = kappa/p + O(p)` and `t = O(p^6)`).

**Norm.** `||f||_{k,D} = max_{|alpha| <= k} sup_{z in D} |d^alpha f(z)|`, derivatives in the scaled
coordinates of note 183 section 2 (`u1, u2, v, X, Y1, phi`, the outer angle `theta`, the inner `lam, I`,
the frame), `p` a parameter. No weight in `p`: `||f||_{k,D} <= K p^s` means every derivative up to
order `k` is `O(p^s)`. In these coordinates `H` is a smooth function of `v` and `p`.

**Size of `H`.** With `H = kappa/p + h0` the program shows `2 rho H C = -rho^2 h0 (2 kappa/p + h0) - 1`.
Since `C = sigma p + p^2 v = O(p)`, `h0 = O(p)`: `H = kappa/p + O(p)`. Note 183's `+ O(1)` is true but loose.

## 4. The exact remainder

`L o Phi = L`, so `C_old o Phi = C(|L|, H o Phi) = C(H + t)` at fixed `M`. The program shows, for every
`M`, `h1`, and `rho > 0`, `H > 0`, `H + t > 0`,

    C(H + t) - C(H) + (rho + C(H)/H) h1 = -(rho + C(H)/H)(t - h1) + t^2 M / (2 rho H^2 (H + t)).

With `h1 = {H,G}` the left side is `C_new - C*`. That is (4.1). With `h1 = t` it is the exact
expansion `C(H+t) = C(H) - t (rho + C/H) + t^2 M/(2 rho H^2 (H+t))`, so **`dC* = -(rho + C*/H) dH`
exactly** at fixed `|L|`.

**The quadratic factor.** With `H = kappa/p + h0` the program shows

    M / (2 rho H^2 (H + t)) = p (rho^2 kappa^2 - p^2) / (2 rho (kappa + p h0)^2 (kappa + p h0 + p t)),

which is `p` times a smooth bounded factor on `D_k`. So the quadratic term of (4.1) is
`O(p) * t^2 = O(p^13)` once `t = O(p^6)`.

**The linear factor.** `rho + C*/H = rho (1 + O(p^2))`, smooth and bounded on `D_k`.

**So (S-H gives everything).** If

    ||t - {H,G}||_{k,D_k} <= K_H p^12,   ||t||_{k,D_k} <= K_t p^6                         (S-H)

then by (4.1) and the Leibniz rule (J-leib)

    ||R||_{k,D_k} <= rho (1 + O(p^2)) K_H p^12 + O(p^13).                                   (4.2)

S-H is a statement about one scalar and the Lie maps. Its content: `H o Phi_1 = H + {H,G} +
int (1-s){{H,G},G} o Phi_1^s ds`; `{H,G} = -R_m G/rho` has weight 6, and its bracket with `G` has weight
12 (inner pair) or 13 (outer pair, factor `p/rho` of note 183); the later maps add `{H,G^(j)}`, weight
12 and more. It is the first attempt's S-rem, made smaller: no Lie series for `C` is needed.

## 5. The constant K

    sup_{D_k} |C_old o Phi - C_new| = sup |{C,G}| <= K p^6,
    K = K0 (1 + O(p^2)),     K0 = (3/8) gamma (1 + A1)^3 < 3 gamma.                       (5.1)

*Why.* By (2.1), `|{C,G}| = |1 + C*/(rho H)| |R_m G|`, and `C*/(rho H) = O(p^2)`. For `G_6`,
`|R_m G_6| = (3/8) P0 |A0' sin 2lam - B0' cos 2lam| <= (3/8) P0 sqrt(A0'^2 + B0'^2)`. The program shows
`A0' = -2(1+c^2) x y`, `B0' = 2c(y^2 - x^2)`, `A0'^2 + B0'^2 = 4[c^2 + t(1-c^2)^2]` with `t = x^2 y^2 <= 1/4`,
and `(1+c^2)^2/4 - [c^2 + t(1-c^2)^2] = (1-c^2)^2 (1/4 - t)`. So `sqrt(...) <= 1 + c^2 = 1 + O(p^2)`.
With `P0 = gamma p^6 W^3 (1 + O(p^2))` and `W <= 1 + A1` this gives `K0`. The other parts of `G`:
weights 8 and 10 are relative `O(p^2)`, and `G_II` relative `O(p^3)` (S-K). With no odd weight below 9
(J-weights), the correction is `O(p^2)`; without J-weights it is `O(p)`.

`K0` is an upper bound, not the sup: `W = 1 + A1` and `x^2 y^2 = 1/4` need not happen at the same `theta`.
At the sections (`y = 0`) the same formula gives `(3/4) P0 c cos 2lam = O(p^7)` (program), as in
the section-shift leaf (3.2). The section-shift bound `(1+c)^2` is also true, and weaker by `2c >= 0`.

In `C^k`: each derivative of the coefficients costs `O(1)`, so `||{C,G}||_{k,D_k} <= K_k p^6`, `K_0 = K`.

## 6. The chain generator is needed (checked)

After `exp(X_{G_I})` alone the energy keeps `{rho B, G_I}`, an oscillation of weight 9. `G_II` removes
it. If `Phi` contains `G_II` (it must, to reach (1)) but `delta` uses `G_I` only, then
`C_old o Phi - {C, G_I} = C* + {C, G_II} + R`, and `{C, G_II} = (1 + C*/(rho H)) R_m G_II` has weight 9.
At the section its `cos 2lam` coefficient carries `d_theta^2 A0 = -2(1 + c^2) != 0` (program). So
(ii) is false for the bare primitive: the `lam`-dependence is of order `p^9`. Weights of `G` below 12:
`{6, 8, 9, 10, 11}` (program, given J-weights).

## 7. Where the `lam`-dependence of `R` comes from

By (4.1), at weight 12 the `lam`-dependent part of `R` is `-rho` times that of `t - {H,G}`. Its sources:

1. `{H, G^(12)} = -R_m G^(12)/rho`, from the first later map. `G^(12)` has zero `lam`-mean and is not
   zero in general (the energy at weight 12 has `-(1/2){Psi_osc6, G_6}`, whose `4 lam` harmonic is
   proportional to `I^4 (I^7)' - (I^4)' I^7 = 3 I^10`, program; but other weight 12 terms could in
   principle cancel it, and that is not checked).
2. `(1/2){{H,G_6},G_6}`, the second-order term of the first map. Its outer part has weight 13.
   Its inner part splits (J-split) into a circular part and an eccentric-pair part.
3. The eccentric pair: the `b`-linear parts of `G_8` have `b`-derivatives of size `p^6`, so their
   bracket through the pair `{b1, b2} = O(1)` has weight 12. Not computed: **S-ecc**.

**Lemma (circular part has no `lam`).** The circular part of `{F, G_6}`, with `F = {H, G_6}`, is free
of `lam`.

*Proof.* Circular inner orbits are `r = I^2 q`, `v = q_perp / I` (unit inner GM), with
`(q, q_perp, k) = R (e1, e2, e3)`, `R` in `SO(3)`. The canonical one-form there is
`(q_perp/I).(2 I dI q + I^2 dq) = I q_perp.dq = I alpha3` (program), with `alpha` the left Maurer-Cartan form.
So `omega = d(I alpha3) = dI ^ alpha3 - I alpha1 ^ alpha2` (J-MC). It is nondegenerate, and its Poisson
bracket has only an `X3 ^ d_I` part and an `X1 ^ X2` part, `X_a` the fields dual to `alpha_a`.
Put `q_c = q + i q_perp`. The program shows `X1 q_c = i k`, `X2 q_c = -k`, `X3 q_c = -i q_c`. So
`X3 = d/dlam` up to sign, and **`X2 f = i X1 f` for any polynomial `f` in `q_c`**.

The quadrupole part `(q.N)^2 - mean` is `Re (N.q_c)^2 / 2`. So `G_6 = Re (P(I) psi)` and
`F = Re (P(I) phi)` with `psi, phi` quadratic polynomials in `q_c` (coefficients in the outer variables
and `m`), and the **same** factor `P(I)` (here `P` is `I^4 / n = I^7` up to constants; `R_m` acts on outer
variables only). For complex `f, g`, `{Re f, Re g} = (1/2) Re ({f, g} + {f, conj g})`. The term `{f, conj g}`
has `lam`-charge 0. The term `{f, g}` with `f = P phi`, `g = P psi` has charge 4, and it is zero:

- `X1 ^ X2` part: `X1 f X2 g - X2 f X1 g = u (i w) - (i u) w = 0` (program), `u = X1 f`, `w = X1 g`;
- `X3 ^ d_I` part: `(-2i P phi)(P' psi) - (P' phi)(-2i P psi) = 0` (program).

So the circular part of `{F, G_6}` is `(1/2) Re {f, conj g}`, free of `lam`. QED, given J-MC and J-split.

The lemma needs the same `I`-factor. For `{Psi_osc6, G_6}` (factors `I^4` and `I^7`) the charge 4 term
does not vanish (item 1). It also does not cover the eccentric pair (item 3).

**Consequence.** `R = -rho [ {H, G^(12)} + (ecc. part) ]_osc + (lam-free weight 12) + O(p^13)`,
that is, up to `O(p^13)` the `lam`-dependent part of `R` is `R_m G^(12)` (oscillating part) plus the
S-ecc term. If both vanish, the derivative loss of section 8 starts one power later.

## 8. The claims, and (iv)

**(i).** Section 2: `C_new` is smooth on `D_k` (S-lie), a finite sum of the listed terms.

**(ii).** `C*` is **exactly** free of `lam`. `C_new = C* + R`, `||R||_{k,D_k} <= K_R p^12`,
`K_R = rho K_H (1 + O(p))` by (4.2) given S-H. True for `G = G_I + G_II`, false for `G_I` alone (section 6).

**(iii).** `sup |C_old o Phi - C_new| <= K p^6` with (5.1). For the differential:

    dC* = -(rho + C*/H) dH                           exactly (program),
    dC_new = -(rho + C_new/H) dH + dR + (R/H) dH,    ||dR||, ||(R/H) dH|| = O(p^12).

In the sense of the section map: along an orbit `|L|` is fixed, so
`C*(end) - C*(start) = - int (rho + C*/H) dH` exactly, for **any** flow (true or truncated), and
`C_new(end) - C_new(start)` adds `R(end) - R(start)`, `O(p^12)` in `C^0`.

**(iv).** `C*` is rational in `(|L|, H)`, and `|L|`, `H` are smooth in `(z, p)` in the scaled coordinates:
`C*` is smooth in `p`. `C_new = C* + R` is smooth in `p` if `G` and the `Phi_j` are (S-p, H21 J6).
For `D0 f = [f(P z) - f(z)] / (2 pi a0 p^3)`, `P` the return map to `theta = 0`:

- `D0 C*`: `C*` has no `lam`, and in (1) the energy depends on `lam` only through `O(p^n)`, `n` as large
  as wanted. So `lam` does not enter `D0 C*` below `p^n`, and the derivatives of `D0 C*` in the scaled
  entries are the derivatives of the slow return map, which note 183 section 1 says are controlled to
  any fixed order (read, not checked; the content is ledger S7a, a `sorry` there). **No derivative loss
  comes from the function.**
- `D0 C_new = D0 C* + D0 R`. The `lam`-dependent part of `R` (section 7) sits at
  `lam(Pz) = lam(z) + n T(z)`, `T = O(p^-3)` with slope `O(p^-3)` in the slow entries. So
  `||D0 R||_{C^j} <= K p^(9 - 3j)` (S-D0, upper bound). The expansion `D0 C_new = p^4 [T + p T_1 + ...]`
  holds with remainder `O(p^9)` in `C^0`, `O(p^6)` in `C^1`, and **not** in `C^2` (`O(p^3)` beats `p^4`).

**Corrected statement.** For H3 and H4 take the barrier function to be `C*`, the formula `C` in the
coordinates of (1). It is explicit (one rational expression in `(|L|, H)` composed with the chart
`Phi^-1`), equals `C_old o Phi - delta*` with the exact `delta* = C(|L|, H o Phi) - C(|L|, H)`, and has
(ii) and (iii) with zero error and (iv) with no derivative loss of its own. The task's `C_new`
is `C*` plus the explicit `R` of (4.1); it may replace `C*` in any statement that tolerates `O(p^12)`
in `C^k` and needs at most one derivative of `D0`.

## 9. The program, and the named steps

Checked by the program (exact, symbolic where it says "every"):

- (4.1) for every `M, h1` and `rho, H, H + t > 0`; the exact expansion of `C(H + t)`;
- the quadratic factor is `p` times a bounded factor; `2 rho H C = -rho^2 h0 (2 kappa/p + h0) - 1`;
- `A0'`, `B0'` as polynomials; `A0'^2 + B0'^2 = 4[c^2 + t(1-c^2)^2]` at 24 points (the symbolic
  derivatives make it a two-line identity); the maximum at `t = 1/4`; the constants of `K0`;
- at the section, `A0' = 0`, `B0' = -2c`; `d_theta^2 A0 = -2(1 + c^2)` there;
- the weights below 12;
- `X1 q_c = i k`, `X2 q_c = -k = i X1 q_c`, `X3 q_c = -i q_c`; the one-form `I alpha3`;
- the two cancellations of the lemma, for every complex value; the `3 I^10` of the contrast.

Named `sorry`:

| Name | Stands for |
|---|---|
| S-lie | the maps `Phi_j` exist, canonical, rotation invariant, smooth on the shrunk domains |
| S-K | `sup |{C,G}| <= K0 p^6 (1 + O(p^2))`: weights 8, 10 relative `O(p^2)`, `G_II` relative `O(p^3)` |
| S-H | `||t - {H,G}||_k <= K_H p^12`, `||t||_k <= K_t p^6`: the Lie remainder for the one function `H` |
| S-ecc | the eccentric-pair part of `(1/2){{H,G_8},G_8}` at weight 12: its `lam`-dependence |
| S-p | smoothness (analyticity) of the expansions, `G` and `Phi` in `p` (H21 J6) |
| S-D0 | `||D0 R||_{C^j} <= K p^(9-3j)` (upper bound) |

Compared with the first attempt: S-rem (Lie series for `C` to `O(p^12)`) is replaced by S-H (the same for
`H` alone, the rest is exact algebra), and S-ecc is new but only bears on the finer structure of `R`, not
on (i) to (iv). The hand joins J-weights, J-conv, J-domain, J-MC, J-split, J-leib are listed at the top.

## 10. What this does for H3 and H4

- Name the barrier function `C*`. Its identity `dC* = -(rho + C*/H) dH` is exact (shown), and its section
  increment is `p^4 [T + O(p)]` by S7a of the ledger (not here).
- The pullback to the physical `C_old` costs at most `K p^6` between sections, `K` in (5.1), and `O(p^7)`
  at them, so `O(p^5)` in `v` at the sections, as the section-shift leaf says.
- Do not use the bare primitive: it leaves `lam`-dependence of weight 9, which `D0` turns into `p^6`
  per circuit in `C^0` and `p^3` after one derivative.
- `C_new` and `C*` agree to `O(p^12)` in `C^k`. A tube of width at least `p^11` does not see the
  difference. For anything that differentiates `D0` twice, use `C*`.

## Checks

`uv run chemlean three_bodies/leaves/r3-k4-cnew-definition.chem.py`: 22 theorems, 6 `sorry`, 5 resting on
`given` hypotheses. `--sorries` on this file lists exactly S-lie, S-K, S-H, S-ecc, S-p, S-D0.
`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file that program imports.
Ruff and the test suite were not run, as instructed.

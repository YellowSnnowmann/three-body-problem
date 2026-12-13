# r3-k1: reality of the generators, the flows and the C^m bounds

Lemma of round 3, serves `r2-g1-h21-assembly-displacement-inverse-cm` (its section 7, "Reality").
Kind: textbook. Program: [r3-k1-data-reality-of-generators.chem.py](r3-k1-data-reality-of-generators.chem.py).

**Status: proved-conditional.** Every step of the induction is shown by hand below. It rests on
four facts about the data (R1 to R4 in section 1) that are joined by reading and are not proved here.
The program checks only toy exact cases (section 7); the real proof is the markdown.

## Joins by reading, and sources

* R-Psi. `Psi` is real on real points of its domain. This is `r3-k1-data-real-identification`, whose
  `.md` is now in the worktree. Adversarial check: I read its section 1 (corrected statement (ii):
  `psi` is real at every real point of `U` with `t` in `[0, t*]`, and `psi(conj q, conj Y', conj t) = conj psi(q, Y', t)`).
  I did not re-check its proof (it is itself proved-conditional). Caveat: the reality holds only on the real
  points of `U` (`|q| <= Rq`, `r0 <= |Y'| <= R0`), so this lemma needs the real tube `W_real` and the real points of
  `T(sigma)` to lie in `U`; that is a hand join with the weights leaf, not shown here.
* R-I. `I` (so `omega = I^-3`, `H0 = -1/(2 I^2)`) and `rho B = eta^2/2 + y^2` are real on real points.
  From `r2-g1-h21-averaging-primitive-no-small-divisors` (read) and `r2-g1-h21-fixed-parameter-reduction`
  (section 1, read). Not rederived.
* R-g. The circle action `g_t` for real `t` maps real points to real points, and is holomorphic on the
  tube. This is D4 of the circle-action leaf `r2-g1-h21-circle-action-complex-tube` (read: it says
  "for real `s` and real `(A,B)` the map keeps `R`", section 3, and that `g_t` is real-analytic on `Sigma`).
  Not rederived.
* R-pi. The p0-bracket is a constant real matrix for real `p0`: `{q,u} = 1`, `{Y',V'} = p0/rho`
  (D3, `r2-g1-h21-fixed-parameter-reduction` section 1, read). `rho > 0` real.
* The definitions of `A`, `chi`, `rest`, `M_s`, `Z_s`, the tubes `T(w)`, `W_real`: the assembly leaf
  `r2-g1-h21-assembly-displacement-inverse-cm` and `r2-g1-h21-averaging-primitive-no-small-divisors`
  (both read). I use them as written there.
* Textbook, from memory, **not looked up**: the identity theorem for holomorphic functions, existence
  and uniqueness for ODEs with locally Lipschitz fields, Cauchy estimates on a polydisc. Nothing
  rests on a paper.

## 0. The statement, made precise, and three corrections

The task text says "`G_s` solves `omega d_lambda G_s = Z_s - D_s`, `D_s = A(Z_s)`". Three points.

1. **`D_s` is zero in the assembly's bookkeeping.** In the assembly `A Z_s = 0` for every `s >= 6`
   (`A Z_6 = -A(Psi - Psibar) = 0`, and `A Z_{s+1} = 0` by construction). The mean part lives in
   `M_s`, not in `Z_s`. So what must be real is `M_s`, and `D = p0^-12 M_n`. The statement with
   `D_s = A Z_s` is true but trivial (`D_s = 0`).
2. **Use `chi`, not `d_lambda`.** The angle `lambda` is not a global coordinate on the complex
   tube. The generator is `G_s = chi(Z_s)` with
   `chi F = I^3 (1/2pi) int_0^{2pi} (s - pi) (F o g_s) ds`. It solves `{H0, G_s} = -(Z_s - A Z_s)`.
   In Delaunay variables `{H0, G} = -omega d_lambda G`, so this is the same equation as
   `omega d_lambda G = Z - D`. The sign checked in the averaging leaf is the one used.
3. **Index typo.** "`Phi_n = Phi_6 ... Phi_n`" means `Phi = Phi_6 o ... o Phi_{n-1}`.

**Claim (corrected, for real `p0` in `(0, p*]`).** Assume R-Psi, R-I, R-g, R-pi. Then for `s = 6, ..., n-1`:

* (a) `M_s`, `Z_s`, `G_s` are real on real points. Equivalently they are fixed by the reflection
  `F -> F*`, `F*(z) = conj F(conj z)`. (The task's "`G_s(zbar, pbar) = conj G_s(z, p)`" is the same
  for real `p`; see section 6 for complex `p`.)
* (b) `Phi_s` and `Phi_s^-1` map real points to real points. So do `Phi = Phi_6 o ... o Phi_{n-1}` and
  `Phi^-1`.
* (c) `D = p0^-12 M_n` and `R = Z_n` are real, `Phi - id` and `Phi^-1 - id` are real vectors at real
  points, and the real `C^m` bounds of the assembly hold for them on `W_real`, with the same constant.

Nothing is weakened: this is the statement, with the hand joins named.

## 1. Setting and notation

Coordinates `x = (q, u, Y', V')` in `C^N`. Let `c(z) = conj z` (componentwise). The tube is
`T(w) = union over real x0 in the real domain of the closed polydisc of radius w` (sup norm).
`W_real = T(sigma/4) cap R^N`.

* **T1.** `c(T(w)) = T(w)`. Indeed the polydisc around real `x0` goes to the polydisc around `x0`.
* **T2.** Every connected component of `T(w)` contains a real open ball of `R^N`: it is a union of
  polydiscs, each connected and each centred at a real interior point of the real domain
  (the real domain is replaced by its `w`-interior, as in the assembly Part A).

For `F` holomorphic on `U` with `c(U) = U` put `F*(z) = conj F(c z)`.

## 2. Lemma 1: the star calculus

Let `F, G` be holomorphic on `U = c(U)`, `p0` real.

1. `F*` is holomorphic, `(F*)* = F`, `(aF + bG)* = abar F* + bbar G*`, `(FG)* = F* G*`.
2. `(F o Psi)* = F* o Psi*`, where `Psi*(z) = c Psi(c z)` (for a holomorphic map `Psi`).
3. `(d_j F)* = d_j (F*)`, with `d_j = d/dz_j`.
4. `{F, G}_{p0}* = {F*, G*}_{p0}`.
5. If `w(t)` is real for real `t` and `F_t` holomorphic in `z` with `F_t* = F_t`, continuous in `t`, then
   `(int w(t) F_t dt)* = int w(t) F_t* dt`.
6. **Real points.** `F` is real on `U cap R^N` if and only if `F* = F` on `U` (when `U` has the
   property T2 in every component).

Proof. 1: `F*(z) = conj F(conj z)` is a composition of holomorphic with two conjugations; its
Cauchy-Riemann equations hold, and the power series at `a` is the conjugate of the series of `F` at `conj a`
with conjugated coefficients. The algebra rules are direct. 2: `(F o Psi)*(z) = conj F(Psi(c z))`
`= conj F(c (c Psi(c z))) = F*(Psi*(z))`. 3: from the series: `d_j` of a series with conjugated
coefficients. 4: `{F,G} = sum pi_jk d_j F d_k G` with `pi` a constant real matrix (R-pi, real `p0`).
Apply 1 and 3: `{F,G}* = sum conj(pi_jk) d_j F* d_k G* = {F*, G*}`. 5: conjugate under the integral.
6: (only if) `F` real at real `x`: `F*(x) = conj F(x) = F(x)`. (if) `F* = F` gives `F(x) = conj F(x)` at real `x`.
(Converse of "real implies `F* = F`": `F* - F` is holomorphic and vanishes on the real ball of T2 in each component,
so all its derivatives there vanish (they are the real derivatives, which vanish), so it is zero on the component by
the identity theorem.) QED

(Program: toy checks of items 4 and 2/5 on one degree of freedom.)

## 3. Lemma 2: flows of real Hamiltonians

Let `G` be holomorphic on `U = c(U)` with `G* = G`, `p0` real, `X_G(z) = pi grad G(z)` the holomorphic
field of the bracket. Then `X_G*(z) := conj X_G(c z) = X_G(z)`, by Lemma 1 (3, 4) and `pi` real.

Let `phi^t` be the flow (real `t`). **Claim:** if `phi^t(c z0)` exists for `t` in an interval `J` containing 0,
then so does `phi^t(z0)`, and `phi^t(z0) = c phi^t(c z0)`.

Proof. Put `w(t) = c phi^t(c z0)`, `t` in `J`. It stays in `U` (T1). It is differentiable and
`w'(t) = conj(X_G(phi^t(c z0))) = conj X_G(c w(t)) = X_G*(w(t)) = X_G(w(t))`, `w(0) = z0`. The field is
holomorphic, so locally Lipschitz, and solutions of the ODE with the same data coincide. So `w` is the
trajectory through `z0` on `J`. The domain of existence is symmetric by exchanging `z0` and `c z0`.
Hence `phi^t o c = c o phi^t` where defined. If `z0` is real, `c z0 = z0` and so `phi^t(z0)` is real. QED

**Consequence.** `Phi_s = phi^1_{G_s}` and `Phi_s^-1 = phi^-1_{G_s}` map real points of their domains
to real points, and `c Phi_s c = Phi_s`. Compositions of such maps have the same property.
The domains in the assembly (Part B, C) are the tubes `T(omega_s)`, `T(3 sigma/8)`, which are `c`-invariant by T1,
so nothing in the existence argument breaks the symmetry.

## 4. Lemma 3: `A` and `chi` preserve reality

Assume `F* = F` on `T(w)`, with `A F = (1/2pi) int_0^{2pi} F o g_s ds` and
`chi F = I^3 (1/2pi) int_0^{2pi} (s - pi) F o g_s ds`. Then `(A F)* = A F` and `(chi F)* = chi F`.

Proof. First `g_s* = g_s` for real `s`, that is `c g_s c = g_s`: both sides are holomorphic maps on the tube
(the left by Lemma 1.2) that agree on the real points of each component (R-g: `g_s` maps real to real points),
so they agree by the identity theorem (T2). Then `(F o g_s)* = F* o g_s* = F o g_s` (Lemma 1.2). The weights `1/2pi` and
`(s - pi)` are real. `I* = I` by R-I, so `(I^3)* = I^3` (Lemma 1.1). By Lemma 1.5 the claim follows. QED

This is where the proposition "`A` over real `t` preserves reality" of the task sits. It would fail for
a complex time or a complex weight; neither occurs.

## 5. The induction (parts a and b)

Notation as in the assembly Part D. Write `K` for the five pieces
`H0, rho B, -Psibar, M_s, Z_s`, with `Psibar = A Psi`.

**Base `s = 6`.** `H0` is real (R-I, `H0 = -1/(2 I^2)`), `rho B` is real (R-I, `rho` real), `Psi` is
real (R-Psi), so `Psibar = A Psi` is real (Lemma 3). `M_6 = 0`. `Z_6 = -(Psi - Psibar)` is real. Real here means `F* = F`
(Lemma 1.6).

**Step.** Suppose `H0, rho B, Psibar, M_s, Z_s` are star-fixed on `T(omega_s)`.

1. `G_s = chi Z_s` is star-fixed (Lemma 3). `X_{G_s}` is real (Lemma 2), `Phi_s` and `Phi_s^-1` are real maps
   and real points go to real points, as `p0` is real.
2. For each `F` in `K`, `F o phi^1 = F + {F, G_s} + int_0^1 (1 - t) {{F, G_s}, G_s} o phi^t dt` (assembly Part D,
   exact Taylor). By Lemma 1.2, 1.4 and Lemma 2 (`(phi^t)* = phi^t`) every term is star-fixed, and
   the integral is star-fixed by Lemma 1.5 with the real weight `1 - t`.
3. `{H0, G_s} = -Z_s` since `A Z_s = 0` (Lemma `chi`, averaging leaf). The terms `{rho B, G_s}`,
   `{-Psibar, G_s}`, `{M_s, G_s}`, `{Z_s, G_s}` and the Taylor remainders of all five pieces are star-fixed. The assembly sets
   `rest` = the sum of everything except `H0 + rho B - Psibar + M_s`, `{H0,G_s} + Z_s = 0` and `{rho B, G_s}`.
   So `rest` is star-fixed.
4. `M_{s+1} = M_s + A(rest)` and `Z_{s+1} = {rho B, G_s} + (rest - A rest)` are star-fixed (Lemma 3, Lemma 1).
   `Psibar` is unchanged. So the hypothesis holds at `s + 1`.

**(b).** `Phi_s`, `Phi_s^-1` map real points to real points (step 1). So do `Phi = Phi_6 o ... o Phi_{n-1}` and
`Phi^-1 = Phi_{n-1}^-1 o ... o Phi_6^-1`, wherever defined, because the domains in the assembly are tubes `T(omega_s)`
(`c`-invariant). Concretely, a real `x` in `W_real` lies in `T(omega_n)`; the chain `x_s = Phi_s(x_{s+1})`
stays real by step 1; and the real `y` in `T(3 sigma/8)` has `Phi^-1(y)` computed by the reversed chain, real
by the same step. The image of `W_real` under `Phi` is in `R^N cap T(omega_n + delta/4 ...)`; only "real to real" is used.

## 6. Part (c): real `C^m` bounds, and the complex `p`

**Bounds.** Let `F` be one of `D = p0^-12 M_n`, `R/p0^n = Z_n/p0^n`, a component of `Phi - id` or of `Phi^-1 - id`,
star-fixed with `sup |F| <= C` (or `C p0^6`, `C p0^7`) on `T(3 sigma/8)`. For real `x` in `W_real` and `a` a multi-index,
the real partial derivative `d^a_x (F|_real)(x)` equals the complex derivative `d^a_z F(x)`, because `F` is holomorphic and
the real directions are among the complex ones. It is real, because `F|_real` is real-valued (Lemma 1.6). Cauchy on the polydisc
of radius `r = sigma/8` round `x` (which lies in `T(3 sigma/8)`, assembly Part D) gives

    |d^a F(x)| <= a! r^(-|a|) sup_{T(3 sigma/8)} |F|.

So the assembly's bound (Cauchy) holds for the real restriction, with the same constants. No `p0` enters. In particular
`Phi|_{W_real}` is a real-analytic map `W_real -> R^N` with `||Phi - id||_{C^m} <= C p0^6`, inner part, and
`C p0^7` outer part. The inverse is real-analytic on the real points of `T(3 sigma/8)`. Hence `Phi` is a real `C^m` (indeed real-analytic)
diffeomorphism of `W_real` onto its image, with real inverse `Phi^-1|_real`, as the assembly's statement requires.

What was missing before: the bounds were true, but as bounds on a holomorphic map into `C^N`. Now the same numbers bound a real
map into `R^N`, so S4a and the real `Phi_n^-1` of H41/H43 may use them.

**Complex `p0`, the reflection `G_s(zbar, pbar) = conj G_s(z, p)`.** For complex `p0` in the disc `P` of I5 (a disc symmetric
about the real axis, an assumption of this lemma: **hand join, I5**), `G_s(z, p0)` is holomorphic in `(z, p0)`
(I5). The function `(z, p0) -> conj G_s(c z, conj p0)` is holomorphic and equals `G_s` for real `p0` and real `z`
(real set of dimension `N + 1`, totally real). By the identity theorem they are equal. That is the stated reflection symmetry.
This part is conditional on I5, which the assembly itself only assumed.

## 7. What the program checks, and what is not shown

* Checked (exact rational, one degree of freedom, polynomials with real coefficients): `{F,G}`, `{{F,G},G}`,
  a quarter-turn mean `A` and weighted primitive `chi` all commute with conjugation; the quarter-turn does too.
  This tests the algebra of Lemma 1 and Lemma 3 on a toy. It is **not** the circle average of the leaf.
* `chemlean --sorries` on the program lists one theorem with five `sorry`: the identity theorem on the tube
  (proved by hand in sections 2, 4), the flow lemma (section 3), the data being real (R-Psi, R-I, R-g, joins),
  the induction (section 5), the `C^m` passage (section 6). Each is a proof written above, not a program.
* **Hand joins (no program checks them):** R-Psi (statement read, proof not rechecked; real points of the tubes must lie in `U`), R-I, R-g, R-pi, I5 for complex `p`,
  that the real domain's `w`-interior is nonempty and the tubes are as in the assembly Part A, and that the
  assembly's definitions of `rest`, `M_s`, `Z_s` are the ones used in section 5.
* **Not claimed:** nothing about convergence of `Psi` or analyticity beyond what I1 to I5 give; no new bound.
  The reality of `Psi` is an input. If it failed, `Phi` would still be an analytic map into `C^N`, as before.

## 8. Why the statement is not trivially false

A sign error in the sign of `chi` (weight `pi - s` instead of `s - pi`) does not break reality, only the equation. A complex
weight, a complex-time average, or a non-real bracket constant (`p0` not real, `rho` not real) would. None
is present: `p0` is real by hypothesis, `rho > 0`, the weights are real, `t` runs over `[0, 2pi]`. So the induction closes.

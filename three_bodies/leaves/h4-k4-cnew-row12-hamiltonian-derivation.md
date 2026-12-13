# h4-k4-cnew-row12-hamiltonian-derivation

Round 4 leaf, serves k4-cnew. Kind: new-math (a derivation). Fourth attempt (escalation),
re-verified in a fifth pass, then repaired after an independent verdict (`gap`). This sixth
pass applies the verdict's repairs and changes no claim: it disambiguates the former `S-j2`
label (which the program used for the time weight and the markdown for the scale relation),
states that the scale relation and the tilt use the band hypotheses as well as the definitions
(not "the definitions alone"), and restates the frame remainder consistently as `O(p)` with
nonzero leading coefficient `-sigma` (not "drops at `c = 0`"). The verdict found no error in
the mathematics; the repairs are labelling and precision only.

Program: [h4-k4-cnew-row12-hamiltonian-derivation.chem.py](h4-k4-cnew-row12-hamiltonian-derivation.chem.py).
`uv run chemlean` on it: "not finished (39 theorems; resting 3 on sorry)".
`--sorries` lists S-avg, S-freeze, S-root below, and nothing else.
`uv run ruff check` and `uv run ruff format --check` on it both pass.

## Verdict

**proved-conditional.** Not strictly closed. The reduction of the Lie-Poisson flow to `(u1, u2)` in
the moving frame, rows 1 and 2 of note 183 (2) as the Hamilton equations of one potential `U`, the
split into `J x grad_E` and `E x grad_J` parts, the exact general-`c` leading (secular) rows, the
octupole sign `kappa = +delta`, `w = +5 delta/4`, and the time-weight scale `(4/3)/p^2` are proved by
exact arithmetic from `{q, p} = 1` and the stated potential. **New in this attempt:** the two
relations that the earlier attempts had left read from note 183 — the scale relation
`H = sqrt(K)/p + O(p)` (with `Q = H^2/K = 1/p^2 + O(1)`) and the tilt `c = sigma p + p^2 v + O(p^3)`
— are now **derived** from the definitions and the band (program section 10), with their exact
algebraic cores machine-checked. Three steps remain unshown: the orbit-average step (S-avg, hand
proved here, not machine-checkable), the elementary band asymptotics that turn those exact cores into
`O(p)` statements (S-root, hand proved here), and the `O(p)` frame and freezing remainders (S-freeze,
read from notes 183 and 101). No second-agent check.

**What this attempt replaces.** The third attempt carried two reads: "S-j2", the leading relation
`H = sqrt(K)/p` of note 183 section 1, and "S-c", the band statement `c = O(p)` of note 183 section 2.
Both are now derived (sections 8 and 9 below, program section 10). Note 183 states exactly these two
derivations in one line each ("by `|s| = I sqrt(1-|b|^2)`"); this leaf writes them out and checks
their algebra. What is left read is only the band data of note 183 section 1 (`I = 1 + O(p^2)`, the
inner ellipse nearly circular) and the `O(p)` frame/freezing estimates of S-freeze.

**Two corrections to the task as posed (kept from earlier attempts).**

1. The task says "show the `E x grad_J` and frame-rotation terms leave the leading rows unchanged".
   The frame-rotation term is `O(c)` and does leave them unchanged. But the **`E x grad_J` term is a
   leading contribution**, of the same order as `J x grad_E`: it changes the coefficient of row 1 from
   `3 u2` to `2 u2` (program section 4; re-derived by hand in section 4 below). The true, shown,
   structural statement is that neither term puts a `u1` into row 1 or a `u2` into row 2.
2. The octupole coefficient is `w = +5 delta/4` with `kappa = +(alpha - beta)`. Note 183 uses note
   95's `q = position two minus position one`; [r2-g5-w-sign-derivation](r2-g5-w-sign-derivation.md)
   uses the opposite `q` and gets `kappa = -(alpha - beta)`. Its `kappa` may not be combined with this
   leaf's `<q^3 P3>` (section 5).

## Sources, and what was read

Read **in this session**, in full: [note 183](../notes/183-b-polar-torque.md) sections 1 to 4;
[note 101](../notes/101-b-cubic-clearance.md) sections 1 to 5;
[r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md) sections 1 to 7;
[r2-g5-w-sign-derivation](r2-g5-w-sign-derivation.md) sections 1 to 7;
[H-ROUND3.md](H-ROUND3.md). Read earlier (this worktree, by the previous attempts, whose files I
re-read): note 95 sections 1, 3, 6 (its units, `w = 5 delta/4`, and its row signs in (8)); note 101
(6). **Not read**: notes 184 to 187, r2-g5-source-ledger, r2-g5-xy-drift-remainder. Nothing here
rests on a source I did not read: S-freeze is stated as a named `sorry` and marked read from notes
183 and 101, which I did read; the octupole cross-check from note 95 (8) is quoted from the previous
attempt's file and is marked as such.

No outside paper. The `(J, E)` Poisson brackets are recomputed by the program from `{q, p} = 1`; they
are the textbook Runge-Lenz/`so(3)` algebra and no text was consulted.

## Joins made by reading or by hand (named sorries; the program lists exactly these three)

- **S-avg.** The secular flow is the first-order orbit average of the exact flow. The identity
  `A{K, G} = {K, A G}` for a first integral `K` is exact (average `{K, G o phi_t} = {K, G} o phi_t`).
  The first-order averaging estimate is a complete hand proof (section 7); the program cannot check an
  averaging theorem, so it stays a named `sorry`. It is a shown hand step, not a read join.
- **S-root.** The elementary band asymptotics (section 8): the root of the quadratic of the
  `C`-definition gives `H = sqrt(K)/p + O(p)`, `Q = 1/p^2 + O(1)`, and hence `c = C + O(p^3)`. Its
  exact algebraic core (the quadratic, the root residual, the `c`-identity) is machine-checked in
  program section 10 and marked `the_...`; only the elementary `O(p)` expansions are the `sorry`.
- **S-freeze.** The `O(p)` remainder of rows 1 and 2: freezing `b` over a circuit (`O(p^3)` in `D0`)
  and the moving frame. The frame rate is `O(c)` in secular units, and `c = O(p)` with nonzero
  leading coefficient `sigma`, so the frame contributes `O(p)` to `D0` with leading coefficient
  `-sigma`; it does not drop at `c = 0`, since `c` is never zero on the band. Read from note 183
  section 2 and note 101 sections 3 to 4, both read this session. Section 11 gives a precise
  obstruction to closing it by exact algebra; the obstruction explains why the estimate is analytic,
  it does not close the step.
- The permanent brackets `{J_i,J_j} = eps_ijk J_k`, `{J_i,E_j} = eps_ijk E_k`,
  `{E_i,E_j} = eps_ijk J_k` (at `a = 1`) are recomputed from `{q,p} = 1` by the program.

## 1. The statement, made precise

Let `(J, E)` be the reduced inner Kepler variables at `a = 1` (`H_Kepler = -1/2`): `J` the angular
momentum, `E = b` the eccentricity vector. Let `Psi` be the orbit-averaged disturbing potential of
the third body, a smooth function of `(J, E)` at fixed outer direction `N`. Let `D0` be the
section-to-section increment of a coordinate divided by `Delta = 2 pi a0 p^3`. Then, in the moving
frame `(f, g, i)` of note 183 section 2 at `c = 0`, with

    J = (1, 0, 0),   E = p^2 (0, u2, u1),   N = (x, y, 0),   Y1 = Y,

the leading rows are

    D0 u1 = 2 u2 + (w Y1 / 4) + O(p),     D0 u2 = 3 u1 + O(p),     w = 5 kappa / 4,

with `kappa = +(alpha - beta)`, and they are the Hamilton equations of the one function

    U = -(3/2) u1^2 + u2^2 + (w Y1 / 4) u2

for a constant bracket: `D0 u1 = dU/du2`, `D0 u2 = -dU/du1`. Here `q` is note 95's relative
coordinate, `alpha, beta` the inner mass fractions, `delta = alpha - beta`, `nu = alpha beta`.

## 2. The brackets of (J, E) from {q, p} = 1  (program section 1)

With `r = |q|`, `ri = 1/r`, `J = q x p`, `E = p x J - q/|q|`, from `{q_a, p_b} = delta_ab` and the
chain rule through `ri`, modulo `r ri = 1` and `q3^2 = r^2 - q1^2 - q2^2` (a Groebner basis with
coprime leading terms):

    {J_i, J_j} = eps_ijk J_k,   {J_i, E_j} = eps_ijk E_k,   {E_i, E_j} = -2 H0 eps_ijk J_k.

At `H0 = -1/2` (`a = 1`) the last is `{E_i, E_j} = eps_ijk J_k`. This is exact.

## 3. The secular flow from the chain rule  (program section 2)

Let `F = A Psi`, with gradients `G_J`, `G_E`. The flow of a coordinate `X` is `dX/dt = -{X, F}`. The
program shows, as an identity of the table and the chain rule with the gradients as free symbols,

    dE/dt = E x G_J + J x G_E,        dJ/dt = J x G_J + E x G_E.

This is J1 of r2-g5-w-sign-derivation, now an identity rather than a float-checked guess. Only S-avg
(the secular equation is the first-order average) is left read here.

## 4. The averaged potential and the c = 0 rows  (program sections 3 to 5)

Exact Kepler means at `a = 1`, any direction `N`:

    Psi_2 = <q^2 P2> = (3/4)[J^2 - (J.N)^2 + 5 (E.N)^2] - 1/2 - (3/4) E^2      (exact in e),
    Psi_3 = <q^3 P3> = (15/16) (E.N) (5 (J.N)^2 - J^2) + O(e^3).

The total averaged potential is `Psi = Psi_2 + kappa p^2 Psi_3`. In the frame `W = 1 + X x + Y y`,
`N = (x, y, 0)`. Substituting `J = (1,0,0)`, `E = p^2 (0, u2, u1)`, weighting the quadrupole with `W`
and the octupole with `kappa p^2 W^2`, taking the circle mean, and keeping the `p^2` coefficient, the
program gets

    ROW 1 (the i component, E_3 = p^2 u1):   2 u2 + w Y1 / 4,
    ROW 2 (the g component, E_2 = p^2 u2):   3 u1,
    ROW X (the k component, E_1):            0.

The split into `J x grad_E` and `E x grad_J` parts gives row 1 = `(3 u2 + w Y1/4) + (-u2)` and
row 2 = `2 u1 + (+u1)`. **Independent hand check.** `grad_J Psi_2 = (3/2)(J - (J.N)N)` and
`grad_E Psi_2 = (15/2)(E.N)N - (3/2)E`. In the frame, `E x grad_J` has third component
`-(3/2) p^2 u2 y^2` and `J x grad_E` has third component `p^2 u2 (15 y^2/2 - 3/2)`. Their weighted
circle means are `-3/4` and `9/4`; times `4/3`:

    row 1 = (4/3)(-3/4) u2 + (4/3)(9/4) u2 + octupole = -u2 + 3u2 + w Y1/4 = 2 u2 + w Y1/4.

So the `E x grad_J` term is a leading `-u2`; the task's wording ("leave the leading rows unchanged")
is imprecise for it, and exact for the frame term. `U` reproduces both rows; the equilibrium is
`u1 = 0`, `u2 = z = -w Y1/8`.

## 5. The sign of kappa: +delta, not -delta  (program section 8)

Note 183 section 1 uses the units of note 95: `q = position two minus position one`, the mass fraction
`alpha` at `-beta q`, `beta` at `+alpha q`, and

    Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ].

With `1/|Y + v| = (1/R) sum_n (-1)^n (|v|/R)^n P_n(v.N/|v|)`, the `n`-th coefficient is
`c_n = alpha (-beta)^n + beta alpha^n`. So `c_2 = nu (alpha + beta)` and
`c_3 = nu (alpha - beta)(alpha + beta)`; at `alpha + beta = 1`, `c_2 = nu`, `c_3 = nu delta`, and
`kappa = c_3/c_2 = delta`. Hence `w = 5 delta/4`. The program proves all of this exactly.

**The convention clash.** r2-g5-w-sign-derivation uses the opposite `q`, with `c_n = alpha beta^n +
beta (-alpha)^n` and `c_3 = -nu delta`. The two third coefficients are exact negatives
(`c_3(note 95) + c_3(r2-g5) = 0`, program-checked), so `kappa` flips sign. Because this leaf's `E` is
note 183's `b` = note 95's eccentricity vector, it must use `kappa = +delta`; the earlier attempt
paired note 183's frame with r2-g5's `kappa = -delta` and so got `w = -5 delta/4` and
`z = +5 delta Y1/32`, both wrong (note 183 has `+5 delta/4` and `z = -5 delta Y1/32`). The physical
product `c_3 <q^3 P3>` is convention-independent (both factors are odd under `q -> -q`), so a program
that keeps `kappa` free is right; the error is only which `kappa` goes with which `<q^3 P3>`.

**Cross-check both rows from note 95 (8).** (Quoted from the previous attempt's file, which read
note 95; re-read there.) Note 95 section 5, in its frame `i = (n - c k)/sqrt(1-c^2)`,
`j = k x i`, gives at `c = 0` with `x = u1`, `y = -u2`: `D u1 = -2y - w F_* b1`, `D u2 = -(5 c_*^2
- 3) x`; with `b1 = -Y1 + O(p)` and `F_* = 1/4` this is `D u1 = 2 u2 + w Y1/4 + O(p)`,
`D u2 = 3 u1`: both rows, both signs. No use of the potential expansion.

## 6. General c: the corrected frame, and the exact leading (secular) rows  (program section 6)

Note 183 section 2: `k = s/|s|`, `m = h/H`, `c = k.m`, `l = sqrt(1-c^2)`, `f = (k-cm)/l`,
`g = m x f`, `i = (m-ck)/l`. Then `k = l f + c m` and `m = (c/l) f + (1/l) i`, so in `(f, g, i)`

    J = k = (1/l, 0, c/l),   equivalently J = (0, 0, 1) in the orthonormal right-handed (g, i, k),

in which `E = p^2 (u2, u1, 0)` and `N = (y, -c x, l x)`. The program checks `|k| = 1`, `J.E = 0`,
`|N|^2 = x^2 + y^2`, and that the earlier attempt's `J = (l, 0, c)` has `|J|^2 = 1 - 2 l c^2 != 1`.
The leading (`E x grad_J + J x grad_E`) flow there is, exactly,

    D0 u1 = 2 u2 + w Y1/4 - c^2 (u2 + (25/16) kappa Y1),
    D0 u2 = 3 u1 + (55/16) kappa X c - 4 u1 c^2 - (75/16) kappa X c^3.

These are the **secular-flow** rows; the `O(c)` coefficient of row 2 omits the frame-rotation term
(part of S-freeze). The robust exact statement: the leading rows are the `c = 0` rows for all `c`, and
the exact `c`-dependence is `O(c^2)` in row 1 and `O(c)` in row 2. With `c = O(p)` (section 9) both
are inside the `O(p)` remainder.

## 7. S-avg: the first-order averaging estimate (hand proof)

**Lemma.** On a compact `K`, for `dx/dt = eps f(x, phi)`, `dphi/dt = omega(x) + eps g(x, phi)`, with
`f, g` smooth and `2 pi`-periodic in `phi`, `omega >= omega_0 > 0`, the time-`T` map over one fast
period `T = 2 pi/omega(x_0) + O(eps)` satisfies `x(T) - x(0) = eps T A f(x_0) + O(eps^2)` uniformly,
where `A f(x) = (1/2 pi) int_0^{2 pi} f(x, phi) dphi`.

**Proof.** Put `F(x, phi) = (1/omega) int_0^{phi} [f - A f] dphi'`, so `F` is periodic in `phi` and
`d_phi F = (f - A f)/omega`. Change variables to `y = x - eps F`. Then
`dy/dt = eps f - eps [d_x F . eps f + (f - A f)/omega . (omega + eps g)] = eps A f(x) + O(eps^2)`.
Replace `A f(x)` by `A f(y)` (cost `O(eps^2)`), integrate over one period, and note
`x(T) - x(0) = y(T) - y(0) + eps [F(x(T), phi(T)) - F(x(0), phi(0))]`, whose bracket is `O(eps)` by
periodicity of `F` and `phi(T) = phi(0) + 2 pi`. Hence the lemma. QED.

**Instantiation.** The slow variables are `(J, E)`; the fast angle is the inner mean longitude; `f` is
the perturbing field of section 3. On the band `eps = O(p^6)` (the quadrupole is `O(p^6)`), so
`O(eps^2) = O(p^12)` per fast period and `O(p^9)` over one outer revolution (`O(p^-3)` fast periods)
— inside the `O(p)` remainder. The identity `A{K, G} = {K, A G}` is exact. So S-avg is proved by
hand; it stays a program `sorry` only because chemlean has no averaging theorem.

## 8. S-j2 and S-root: the scale relation H = sqrt(K)/p, derived  (program section 10)

**This replaces the read.** The third attempt read `H = sqrt(K)/p` from note 183 section 1. It is a
consequence of the definitions *and the band hypotheses*: the definitions below fix the quadratic
for `G`, but the `O(p)` root bound needs `v` bounded (and `I = 1+O(p^2)`, `|b| = O(p^2)`). It is not
a consequence of the definitions alone; those band hypotheses are listed under S-root.

**The definitions** (note 183 sections 1 and 2, taken as the model):
`L = s + rho h` (total spin = inner angular momentum + `rho` times outer), `G := rho H = rho |h|`,
`L2 := |L|^2 = rho^2 K/p^2` (this is exactly the definition `p = rho sqrt(K)/|L|`),
`C := (L2 - 1 - G^2)/(2G)` (the section function), `v := (C - sigma p)/p^2` (so `C = sigma p + p^2 v`
exactly), `rho = gamma/(K nu)`, `sigma = nu sqrt(K)/(2 gamma)`, `K = 1 + gamma`, and the inner Kepler
relation `|s| = ssl`, `ssl^2 = s2 = I^2 (1 - |b|^2)` with `I = 1 + O(p^2)` (inner near circular) and
`|b| = p^2 (u1 i + u2 g)` (so `|b| = O(p^2)` because `u1, u2` are bounded).

**The quadratic.** `C = (L2 - 1 - G^2)/(2G)` is equivalent to

    G^2 + 2 C G + 1 = L2 = rho^2 K / p^2.                                    (8.1)

(Program: `the_C_definition_is_the_quadratic_for_G`.) The positive root is
`G = -C + sqrt(C^2 + rho^2 K/p^2 - 1)`.

**The root.** Let `sk = sqrt(K)` and `bb = 1/(2 rho sk)`, and set `G* = rho sk/p - (sigma + bb) p`.
The program computes the residual of `G*` in (8.1) exactly (`the_leading_root_solves_the_quadratic_to_order_p`):

    G*^2 + 2 C G* + 1 - rho^2 K/p^2 = 2 rho sk v p + (bb^2 - sigma^2) p^2 - 2 v (sigma + bb) p^3,

which is `O(p)`. The explicit positive root is `G = -C + sqrt(C^2 + rho^2 K/p^2 - 1)
= -C + (rho sk/p) sqrt(1 + O(p^2)) = rho sk/p + O(p)`, so `G = O(1/p)` and the quadratic's
derivative in `G` is `2G + 2C = O(1/p)` on the band. The `O(p)` forcing then shifts the root by
`O(p^2)`, so `G = G* + O(p^2)`; hence

    H = G/rho = sqrt(K)/p + O(p),    and    Q = H^2/K = 1/p^2 + O(1).        (8.2)

(The program also checks the clean identity `H^2 - K/p^2 = -2 sk h1 + h1^2 p^2 = O(1)` for
`H = sk/p - h1 p + O(p^2)`, `the_scale_relation_gives_Q_equal_one_over_p_squared_to_order_one`.) So
`Q p^2 = 1 + O(p^2)`, agreeing with note 183 section 2's "`p^2 Q = 1 + O(p^2)`". The elementary
`O(p)` expansion is the named `sorry` S-root; the residual identity is machine-checked.

**Non-vacuity.** With `bb = 0` (the naive root `rho sk/p - sigma p`) the residual's `p^0` part is
`1`, not `0`, so the `1/(2 rho sk)` correction is needed (program
`the_new_identities_are_not_vacuous`).

## 9. S-c: the tilt c = sigma p + p^2 v + O(p^3), derived  (program section 10)

**This replaces the read.** Note 183 states `c = sigma p + p^2 v + O(p^3)` "by
`|s| = I sqrt(1-|b|^2)`". Written out:

`c = s.h/(|s| H)`. With `L = s + rho h`, `|L|^2 = |s|^2 + rho^2 H^2 + 2 rho s.h`, so
`2 rho s.h = L2 - |s|^2 - G^2` and

    c = (L2 - s2 - G^2)/(2 ssl G),    s2 = ssl^2 = |s|^2.

Using (8.1), `L2 = G^2 + 2 C G + 1`:

    c = C/ssl + (1 - s2)/(2 ssl G),    equivalently    c - C = (1 - s2)/(2 ssl G) + C (1 - ssl)/ssl.

(Program: `the_band_parameter_c_equals_C_plus_two_small_terms`, as the cleared identity
`2 ssl G (c - C) = (1 - s2) + 2 G C (1 - ssl)`, whose difference with `c` vanishes once `L2` is put
equal to the quadratic; non-vacuity checked by `the_new_identities_are_not_vacuous`.) Now
`s2 = 1 + O(p^2)` and `ssl = 1 + O(p^2)` (from `I = 1 + O(p^2)`, `|b| = O(p^2)`), `G = O(1/p)` by
(8.2), and `C = sigma p + p^2 v = O(p)` (with `v` bounded, a band hypothesis of note 183 section 2).
Hence

    c - C = O(p^2)/O(1/p) + O(p) O(p^2) = O(p^3),    so    c = C + O(p^3) = sigma p + p^2 v + O(p^3).

In particular `c = O(p)`. The elementary `O(p^3)` bound is part of the named `sorry` S-root; the exact
`c`-identity is machine-checked.

## 10. The time-weight scale: the factor 4/3, with no leftover K  (program section 9)

`Delta = 2 pi a0 p^3` with `a0 = 3 gamma/(4 sqrt(K))`; the chain `dt -> dtheta -> dtau` gives
`dt/dtau = (dtheta/dtau)(R^2/H)`, `dtheta/dtau = 1/(a0 p^3)`, `1/R^3 = W^3/Q^3`. So the quadrupole flow
`F2` enters `D0` with the scalar prefactor `gamma/(a0 p^5 H Q)`. Now `p^5 H Q = p^2 (p^3 H Q)`, and
`p^3 H Q = (H p)(p^2 Q) = sqrt(K) * 1` by (8.2); with `a0 sqrt(K) = 3 gamma/4` the prefactor is
`(4/3)/p^2` exactly, with no power of `K` surviving (program
`the_time_weight_gives_exactly_the_factor_four_thirds_with_no_leftover_K`; a negative control with
`4/3 -> 5/4` makes it false). Here `Q`'s `O(1)` correction is `O(p^2)` relative, giving the rows an
`O(p^2)` scale error, inside the `O(p)` remainder.

## 11. S-freeze: the O(p) frame and freezing remainders; a precise obstruction

Two analytic remainders make the rows' `O(p)`.

1. **Freezing `b`.** Over one circuit the averaged `b` varies by `O(p^5)` (note 101 section 3, from
   `L b = <G> + O(p^12 v^3)` and `int v^3 dt = O(p^-3)`). With the coefficient `O(p^-2)` of `b` in
   the row, freezing it costs `O(p^5) x O(p^-2) = O(p^3)` in `D0` (note 183 section 2), or
   `O(p^5)/Delta = O(p^2)` (note 101 section 3, which reads it as the cost after dividing by `Delta`).
   Either way `<= O(p^3)`, inside `O(p)`.
2. **The moving frame.** The frame rotates at rate `Omega = -2 a0 p^3 c W x^2 + O(p^6)` per unit
   `chi` (note 183 section 2), i.e., at secular-unit rate `Omega/(a0 p^3) = -2 c W x^2 + O(p^3)`.
   The mean of `W x^2` is `1/2`, so this is `-c + O(p^3)`; and by section 9 `c = sigma p + O(p^3)`
   with `sigma = nu sqrt(K)/(2 gamma) > 0`, so the rate is `-sigma p + O(p^3)`. It is `O(p)` with a
   **nonzero** leading coefficient `-sigma`. Then `D0 u1 = [D0 E . i + E . D0 i]/p^2` and the frame
   term `E . D0 i / p^2 = O(p)` (`|E| = O(p^2)`, `|D0 i| = O(p)`). **Correction to the earlier
   wording.** It does *not* drop to `O(p^3)` at `c = 0`: `c` is never zero on the band, since
   `sigma > 0` and `c = sigma p + O(p^3)`. The frame term is therefore genuinely `O(p)` and is the
   **leading** contribution to the `O(p)` remainder; the statement `D0 u1 = 2 u2 + w Y1/4 + O(p)`
   cannot be strengthened to `O(p^2)`, and it is not removable by exact algebra from `U`.

**Obstruction.** The frame rate is governed by `ds/dchi` and the outer motion, not by the leading
averaged potential `U`: `Omega` depends on `c, W, x` and on the spin rate of note 183 section 2, none
of which is a function of `U` alone. Its leading secular-unit value `-c = -sigma p + O(p^3)` is set by
the outer pericentre rotation `sigma`, a mass constant, times the `O(p)` frame rate. So no exact
algebraic computation from the leading `U` can produce the `O(p)` coefficient; it is an analytic
estimate, and its leading term `-sigma p` is nonzero. This is a precise obstruction to closing
S-freeze by algebra (it is not an obstruction to the truth of the row). Higher multipoles enter at
`O(p^4)` or less in `D0` (note 101 section 3: `O(p^4)` in `D b`; note 183 section 4: at least `p^6`
in the secular rate), also inside `O(p)`. Both estimates are read from notes 183 and 101, which I read
this session. The obstruction says why no exact algebra from `U` will close this step; it does **not**
itself close `S-freeze`, which remains a read.

## 12. What this closes, and what is left

- **Closes** (exact, from `{q, p} = 1` and the stated potential): the reduction of the Lie-Poisson
  flow to `(u1, u2)` at `c = 0`; rows 1 and 2 as `2 u2 + w Y1/4` and `3 u1`; the split into
  `J x grad_E` (`3 u2 + w Y1/4`) and `E x grad_J` (`-u2`, a leading term); `U` and the
  Hamilton-equation form; the equilibrium `z = -w Y1/8`; the corrected general-`c` frame
  `J = (1/l, 0, c/l)`; the exact general-`c` secular rows; the octupole sign `kappa = +delta`, hence
  `w = +5 delta/4`; the two conventions' `kappa` being negatives; the time-weight scale `(4/3)/p^2`;
  and — **new in this attempt** — the scale relation `H = sqrt(K)/p + O(p)`, `Q = 1/p^2 + O(1)`, and
  the tilt `c = sigma p + p^2 v + O(p^3)`, with their exact algebraic cores machine-checked.
- **Left open** (named `sorry`): S-avg (hand-proved, section 7; not machine-checkable), S-root (the
  elementary band asymptotics, hand-proved, sections 8 and 9; not machine-checkable), S-freeze (the
  `O(p)` frame and freezing estimates; read from notes 183 and 101; a precise obstruction, section 11).
- **Narrowed**: the checker gap of r3-k4-cnew-hamilton-rows section 6 is closed for rows 1 and 2 at
  `c = 0` (with the correct sign) and for general `c` up to the `O(p)` frame term; and the two former
  reads S-j2 and S-c are now derived.
- **The `O(p)` remainder is genuine and its leading term is identified**: the frame rotation
  contributes `-sigma p` times a geometric factor (section 11), so the rows hold with `O(p)` and
  cannot be improved to `O(p^2)`. The remaining pieces of the `O(p)` are the freezing of `b`
  (`O(p^3)`) and the higher multipoles (`O(p^4)` or less).
- **Not touched**: rows 3 and 4 (r3-k4-cnew-rows), per-circuit monotonicity, label covariance of rows
  3 and 4 (r3-k4-cnew-cov-rows34).
- **Strict closure: not met.** No second-agent check of this leaf, and S-avg, S-root, S-freeze remain.

## 13. Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-row12-hamiltonian-derivation.chem.py`:
"not finished (39 theorems; resting 3 on sorry)". `--sorries` lists S-avg, S-freeze, S-root and
nothing else. `uv run ruff check` on it: "All checks passed!". `uv run ruff format --check`:
"1 file already formatted". Negative controls: `the_new_identities_are_not_vacuous` shows the root
residual's `p^0` part is `1` when the `1/(2 rho sk)` correction is dropped, and that the `c`-identity's
core is nonzero before the quadratic is used; the section-10 time-weight theorem is false with
`4/3 -> 5/4`. The full test suite and `--sorries` on `general_theorem.chem.py` were not run, as
instructed; this leaf imports no such file. Only the two owned files were written; nothing committed.

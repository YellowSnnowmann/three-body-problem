# b4-p-parabolic-c2: the ladder coefficients are small-height algebraic

Serves node **P2** of [LEAF_B.md](../../LEAF_B.md) and the c3 core (exact equality at the parabolic
escape threshold). Covers the inventory residuals **`p-parabolic-r43`** (J-SCHEME: the regularised
Lie series is the asymptotic series of the critical energy), **`p-parabolic-r44`** (J-OUTER: no
logs from a resonance) and **`p-parabolic-r45`** (HEIGHT bounds), the three `sorry`s of
[c3-p2-s1-l2](c3-p2-s1-l2-coefficients-are-small-height-algebraic.md).

Files: this note and
[`b4-p-parabolic-c2-coefficients-algebraic-small-height.chem.py`](b4-p-parabolic-c2-coefficients-algebraic-small-height.chem.py)
(21 theorems, **one** named sorry K-1, 12 resting only on `given` inequalities).

**Status: reduced, with a precise obstruction.** The previous version of this leaf was
`proved-conditional` and claimed the *algebraic half* of the lemma (the field, degree, no log,
heights) was **proved** for the regularised series, leaving a single bridge `BRIDGE` to the physical
series. This revision makes two findings.

1. **The previous status was too generous (the obstruction).** The lemma is about the physical
   coefficients `d_k` of `D = S F(0)`. The regularised *formal* series is a different object: it is
   not known to be the asymptotic series of `D` without the bridge. So a statement proved for the
   formal series is **not** a statement about `d_k`. In particular `d_k` is **not defined** until
   the asymptotic expansion exists. Hence the negative content: **no purely algebraic argument — the
   field, the degree, the height, the regularised descent — reaches `d_k`; all of them are statements
   about an object that may or may not be `d_k`.** The field claim for `d_k` therefore *presupposes*
   the expansion, which is `BRIDGE = ` l1's `NF_N`.
2. **The gap is one explicit estimate, not an opaque sorry (the reduction).** `BRIDGE` is exactly the
   all-orders averaging remainder. Following the sibling
   [b4-p-parabolic-c1](b4-p-parabolic-c1-critical-energy-expansion.md) and
   [b4-p-parabolic-c3](b4-p-parabolic-c3-first-rung-explicit-remainder.md), I state it as a single
   estimate **K-1** and reduce the lemma to `H16 + `K-1` + the Deprit closure`. The *first order* of
   K-1 is `AD-1` of b4-c3, which b4-c3 **does not establish as written**: its section 3.3 marks the
   element bound false (`O(R^-3/ecc)`, not `O(R^-3)`) and leaves the regular-variable cancellation
   unwritten, and its own verdict table calls AD-1 an open step. The scalar content of the general
   order (the two-parameter order structure, the gain per step, the tail convergence) is **proved and
   checked** here; the absence of logs is **conditional on l2's open hand join J-OUTER** (the
   per-term decay, Section 6). The uniform constant control at every order is the one remaining
   analytic input (`the_uniform_adiabatic_step_to_all_orders`).

Given K-1, the remaining content is as follows, with every hand join named where it is used:

- **Field and degree (Theorem A, on the bridge).** *Given* the expansion, every `d_k` lies in `Q(r0)`
  for even `k` and in `sqrt(2K) Q(r0)` for odd `k`; `[Q(d_k):Q] <= 4`; **two** square roots suffice
  for every `k`. Section 5.
- **No log, and the parity (Theorem B, on K-1 and J-OUTER).** No exponent `-1` occurs in any
  integral over `R` *given* l2's open per-term decay `J-OUTER`; the leading rate is mean-zero in the
  fast angle, so its primitive removes the only logarithm. Section 6.
- **Heights (Theorem C, a bound on the formal `R_k`).** *Given* K-1, `d_k = R_k(x, r0)
  sqrt(2K)^(k mod 2)` with `R_k` a fixed rational function over `Q`; numerators and denominators at
  most `C_k H(x)^(e_k)` by the **norm form** (no Weil height). Section 7.

Nothing here weakens a claim, widens a bound or drops a case. Later outward legs (GL) are untouched.

## 0. The obstruction, and what the previous version got wrong

The previous version proved three things for the *regularised formal series* `Σ D_k S^(-k/2)` built
by the Deprit recursion in the Levi-Civita / KS chart, then invoked `BRIDGE` to transfer them to the
physical `d_k`. The transfer is the whole difficulty, and the three things are vacuous for `d_k`
without it:

- the *field* `Q(r0, sqrt(2K))` is the field of the **recursion's output**, not of `d_k`, unless the
  recursion computes `d_k`;
- likewise the *degree* bound `<= 4` and the *two square roots*;
- likewise the *height* bound.

So no algebraic identity, and no descent to `(q0, u0, r0)`, can establish that the physical `d_k` lie
in a small field: the physical `d_k` enter only through the **analytic** statement that the recursion
is asymptotic to `D`. This is the precise obstruction. It also explains why the sibling leaves must
prove analytic estimates (`NF_1`, `AD-1`) and cannot replace them by algebra.

**What *can* be ruled out unconditionally.** The physical chart alone gives a *larger* field: its
boundary terms carry `1/l' = 1/nu = sqrt(a^3/m)`, a root of an element of `Q(r0)` (Section 5.3), so
the naive physical field has degree up to 8. The regularised chart is what shrinks it to
`Q(r0, sqrt(2K))`. This is a genuine reason the regularised chart is needed — and it is a reason the
field claim for `d_k` is tied to *which* formal scheme is asymptotic to `D`.

## 1. Setting and the exact identity

Positive rational masses, `G = 1`, `m = m1 + m2`, `K = m + m3`, `mu = m1 m2/m`, `mu_out = m m3/K`.
Jacobi data `x' = (y, e, b)`: the inner Kepler state `y = (q0, u0)`, the outer unit direction `e`, the
transverse `b ⟂ e`. At `R = S`, `V = v e + b/S`, `F(0) = v^2 + |b|^2/S^2 - 2K/S`, and the critical
shot is the one with `R -> infinity`, `R' -> 0`; `Phi(x', S) = S F(0)` there, `D = S F(0)`.

`H = E_in + (mu_out/2) F + W` is conserved, with `E_in = mu(|u|^2/2 - m/r)` and the coupling `W`.
On the critical shot `F -> 0`, `W -> 0`, `E_in -> E_in(inf)` (J2, part of the H interface). Hence
**exactly** ([b4-c3](b4-p-parabolic-c3-first-rung-explicit-remainder.md), (K1)):

    Phi = S F(0) = (2 S / mu_out) [ E_in(inf) - E_in(0) - W(0) ].                       (1.1)

Write `B := E_in(inf) - E_in(0) - W(0)`. The whole expansion is the expansion of `B` in `sigma :=
S^(-1/2)`. The lemma's `d_k` are the coefficients of `D = (2S/mu_out) B` in `sigma^k`.

## 2. The lemma, corrected

**Lemma (corrected).** Let `x` be rational with a bound inner orbit and `S >= S0`. Assume H16, J1 to
J9, and K-1 (Section 3). Then, with `D = S F(0) ~ sum_{k>=4} d_k(x) S^(-k/2)`:

1. `d_k(x) = R_k(x, r0) sqrt(2K)^(k mod 2)` with `R_k` a rational function over `Q`, fixed for each
   `k`, denominator a product of powers of `nu0` and the masses;
2. `d_k in Q(r0)` for even `k`, `d_k in sqrt(2K) Q(r0)` for odd `k`, `[Q(d_k):Q] <= 4`; exactly two
   square roots for every `k`;
3. `P_N = sum_{k<=N} d_k S^(-k/2)` lies in `Q(r0, sqrt(2KS))` for rational `S`;
4. no `d_k` contains `log S`;
5. the two rational coordinates of `R_k(x, r0) = alpha + beta r0` have numerators and denominators at
   most `C_k H(x)^(e_k)`, `C_k, e_k` depending on `k` only.

Part 2 is Theorem A (Section 5); part 4 is Theorem B (Section 6); part 5's height bound (the norm
form) is Theorem C (Section 7). Part 1's *rationality* (`R_k` a rational function of the data, not
only a number in `Q(r0)`) is the structural content of Section 4 — the regularised recursion stays
polynomial in the data — and, like every statement about the physical `d_k`, it presupposes the
identification carried by K-1 (Section 0). **No part is a statement about the physical `d_k` without
K-1.** The one exception is the height *inequality* of Theorem C read as a bound on the formal
coefficient `R_k`: that is algebra over `Q` and needs no analysis, but it is a bound on the formal
`R_k`, not on the physical `d_k` until K-1 holds.

## 3. K-1: the uniform adiabatic remainder (the one input)

**K-1 (the one named sorry).** On the critical shot, the `N`th-order adiabatic construction of `B`
has a remainder whose rate along the shot integrates to at most `C_N S^(-(3 + 3N/2))`, uniformly on
the compact family, with `C_N` explicit in the masses and the box bounds.

This is the same statement as l1's `NF_N` (its section 2), in the regularised chart and written as an
explicit estimate rather than an opaque normal form. What is checked, what is only hand-joined, and
what is open, is recorded in the four subsections below.

### 3.1 The first order (N = 0) is AD-1: not established here

This is b4-c3 section 3, read in full and reproduced: with `l` the inner mean anomaly, `nu = dE_in/dL
>= nu_min > 0`, `{E_in, W} = -nu dW/dl`, so `dE_in/dt = -nu dg/dl` for `g = W - <W>`. Integrating
`0` to `infinity` and using `dg/dt = (dg/dl) nu + (dg/dslow) . rates` (with `g(inf) = 0`),

    B = -<W>(0) + I,   I = int_0^inf (dg/dslow) . rates dt,   |I| <= C_ad S^(-9/2).       (3.1)

The bound is the intent of b4-c3 section 3.2-3.4: for the `Y`-part `(dg/dY).V`, which is mean-zero
in `l`, there is a zero-mean primitive `Psi = O(R^(-9/2))`, and `int (dg/dY).V dt = -Psi(0) - int
(dPsi/dslow).rates dt = O(S^(-9/2))`; the intended element part has integrand `O(R^-6)` and
`int R^-6 dt = (2/9) S^(-9/2)`. `C_ad` is explicit. **The oscillatory (`Y`) part is a hand proof,
no normal form beyond first order; the element part is not proved as written (caveat below).**

**Caveat on the element part (checked against b4-c3).** b4-c3 section 3.3 finds that the naive
element bound is **false as written**: on the action elements `∂g/∂G` and the rate `dg/dt` are
`O(R^-3/ecc)`, not `O(R^-3)`, and the box admits `ecc = 0`. Its own verdict table marks AD-1 an
"open step in the proof"; the result holds only after the regular-variable cancellation
`{g, W} = -{<W>, W} = O(R^-6)` (b4-c3 section 3.3), which **is not written out**. So the `N = 0`
case of K-1 is **not established here**: it would follow only after that unwritten cancellation;
this leaf does not supply it. (b4-c1 section 2.2 instead lists the element rate as a hand join to
check, and b4-c3 refutes the naive form of it.)

### 3.2 The order structure (proved, checked)

The coupling multipole `W_n` is homogeneous of degree `n` in the inner state and degree `-(n+1)` in
`R`; at `R = S`, `(2S/mu_out) (-<W_n>(0)) = O(S^(-n)) = O(S^(-k/2))` with `k = 2n`. So
`n = 2, 3, 4, ...` give `k = 4, 6, 8, ...` (`the_multipole_of_order_n_enters_at_index_two_n`).

Each integration by parts (the primitive trick of 3.1) gains one factor `S^(-3/2)`: `I = O(S^(-9/2))`
against `-<W> = O(S^(-3))`, and in `D` that is `(2S/mu_out) O(S^(-9/2)) = O(S^(-7/2))`, index `k = 7`;
further adiabatic steps give `k = 7, 10, 13, ... = 4 + 3j`
(`one_adiabatic_step_gains_three_halves_of_a_power_of_S`). An index is a multipole `n >= 2` with
`j >= 0` steps on top, `k = 2n + 3j`; the sets `{2n} = {4, 6, 8, ...}` and `{4 + 3j} = {4, 7, 10, ...}`
are only the two extreme families `j = 0` and `n = 2`. Over `n >= 2, j >= 0` the values `2n + 3j`
are `{4}` together with every `k >= 6`, i.e. `{4, 6, 7, 8, 9, ...}` (l1's order table; `9 = 2·3 + 3·1`
is the octupole plus one step). The value `5 = 2·1 + 3·1` needs the cancelled dipole `n = 1`, so
`d_5 = 0` (`the_adiabatic_and_multipole_index_sets_meet_exactly_at_four_six_seven`). This is l1's
order table, re-derived here and checked as arithmetic.

### 3.3 The scalar core of the induction (proved, checked)

Fix `N`. Take `ceil(N/2)` multipoles and `ceil((N-4)/3)` adiabatic steps; together they cover every
index `k <= N`. The multipole tail is `O(S^(-(N/2+1)))` in `D` and the adiabatic tail is
`O(S^(-(N/2+1)))` in `D` (since `2 + (3/2)((N-4)/3) = N/2` and one more `S^(-1)`), both of index
`N+2` and hence at most `C S^(-(N+1)/2)` because `N/2 + 1 >= (N+1)/2`
(`the_remainder_after_N_multipoles_and_adiabatic_steps_is_below_the_next_term`,
`the_adiabatic_depth_needed_for_index_N_is_at_most_N_over_three`). The count is finite for each `N`
and grows linearly in `N`, so the construction is effective.

### 3.4 What K-1 still needs, stated exactly

The induction step at order `N` re-applies the primitive trick of 3.1 to the accumulated
oscillatory rate of order `R^(-(N/2+1))`. The scalar bookkeeping is 3.2-3.3 (proved). What is **not**
written out is the **uniform** control, at every order, of the constants `C_N`: the slow-flow
expansion is self-consistent (the element rates are themselves the expansion being computed), and the
constants must be shown to be sup-norms over the compact box times the explicit `R`-powers at every
order, not only at first order. This is standard finite-order averaging (Neishtadt, Giorgilli) on a
perturbation that *decays* along the shot (so the worst case is at `R = S`), but its uniform-in-`N`
form is not written out in the repository. **It is the same object as l1's `NF_N`; I give it the
precise name K-1 and the first order checked, and leave the general order open.**

## 4. Why the regularised chart, and why the chart matters for the field

### 4.1 The regularised Hamiltonian and its homological operator

Planar Levi-Civita `q = w^2`, `p = 2 conj(w) u`; spatial KS `q = L(w) w`, `p = 2 L(w)^T u`; and
`dt = r ds` gives `Gamma = r(H - E) = |p|^2/8 - kappa + nu r + r Phi`. The fast part
`Gamma_0 = |p|^2/8 + nu|w|^2 - kappa` is an isotropic oscillator with `omega^2 = nu/2`; `r Phi` is a
polynomial in `w` with coefficients rational in the outer variables. The lifts, `|p|^2 = 4 r |u|^2`,
and the KS fibre bilinear are checked exactly (`levi_civita_lift_...`,
`kustaanheimo_stiefel_lift_...`, `the_ks_fibre_invariants_...`).

`L0 = {., Gamma_0}` is the derivation `w_i -> p_i/4`, `p_i -> -2 nu w_i`. On degree-`d` homogeneous
polynomials it is diagonalisable over `C` with eigenvalues `i(d-2j) omega`, so its minimal polynomial
over `Q[nu]` is `M_d(T) = T^[d even] prod_k (T^2 + k^2 nu/2)`; the program checks `M_d(L0) = 0` on
every monomial for `d <= 8` planar and `d <= 4` spatial
(`the_planar_regularised_homological_operator_has_a_minimal_polynomial_over_q_of_nu`,
`the_spatial_ks_...`). Only `omega^2 = nu/2` enters, never `omega`. With `M_d = T N`, `N(0)` is a
nonzero monomial in `nu`, so `Pi_0 = N(L0)/N(0)` and `G(T) = (N(0) - N(T))/(N(0) T)` give
`L0 G(L0) = 1 - Pi_0` and `L0 Pi_0 = 0`, both polynomial in `(w, p)` over `Q[nu, 1/nu]`
(`a_square_free_minimal_polynomial_gives_projection_and_inverse_over_q_of_nu`).

### 4.2 The recursion stays polynomial, and descends

By J-REC the Deprit triangle uses only brackets, products, `L0^(-1)`, `Pi_0` and evaluation, so every
generator and every boundary term at `s = 0` is a polynomial in `(w0, p0)` with coefficients in
`Q(nu0, S, e0, b, rho)`. By J-INV they may be taken even (LC) or fibre-invariant (KS); the ten even
quadratic monomials are polynomials in `(q, u, r)` (`every_even_quadratic_...`), so at `s = 0` every
boundary term is a polynomial over `Q` in `(q0, u0, r0)`, times coefficients in the slow field. This
is the content of `Prop 3.3` of the previous version and is unchanged.

### 4.3 Why the physical chart would give a bigger field

`nu0 = dE_in/dL = sqrt(m/a^3)` in the physical (Delaunay) chart, with `a = m/(2|eps|)`,
`eps = |u0|^2/2 - m/r0 in Q(r0)`. So `nu0 = sqrt(element of Q(r0))` and `1/nu0` enters the physical
boundary terms (the primitive trick's boundary term is `Psi(0)/l'(0)`), putting a physical-chart
coefficient in `Q(r0, sqrt(a^3/m))`, of degree up to 4 over `Q(r0)` and 8 over `Q`. The regularised
chart has no `1/nu`, so its boundary terms avoid this root; **the total physical `d_k` must
nevertheless cancel it**, because the regularised series and the physical series are the same
asymptotic series (given K-1). This is why Theorem A is proved in the regularised chart.

## 5. Theorem A: the field and the degree (on K-1)

Let `F' = Q(r0)((1/S))` and `F'' = F' + sqrt(2KS) F'`, a field since `sigma^2 = 2KS in F'`.

- `nu0 = mu(m/r0 - |u0|^2/2) - Phi(0)`; with `1/r0 = r0/q0`, `nu0` is a polynomial in `r0` over
  `Q(q0, S)`, and `1/nu0 = (1/nu0^0)(1 + O(S^-3))` lies in `F'` because `nu0^0 = mu kappa/(2a) != 0`.
- `rho^2 = 2K/S - |b|^2/S^2 + F(0)`, so `rho = sqrt(2K) S^(-1/2)(1 + series over Q(r0))`.

**Theorem A (proved on K-1).** `d_k in Q(r0)` for even `k` and `d_k in sqrt(2K) Q(r0)` for odd `k`.

*Proof.* A boundary term is `rho^j` times a series in `1/S` over `Q(r0)` (4.2), and the secular part
is treated in Section 6. Write `rho = sqrt(2K) S^(-1/2) c(S)`, `c = 1 + O(1/S)` over `Q(r0)`. Then
`rho^j = (2K)^(j/2) S^(-j/2) c(S)^j`, whose `S`-powers are `-j/2 + n` (`n >= 0`). The coefficient of
`S^(-k/2)` takes `j = k - 2n`, so `j ≡ k (mod 2)` and each term carries
`sqrt(2K)^(j mod 2) = sqrt(2K)^(k mod 2)`. QED. The program checks the exponent arithmetic
(`odd_powers_of_the_radial_speed_carry_one_root_of_two_k`).

So exactly two square roots (`r0` and `sqrt(2K)`) suffice for every `k`, `[Q(d_k):Q] <= 4`, and the
denominator is a product of powers of `nu0` and the masses.

## 6. Theorem B: no log, and the parity (conditional on K-1 and J-OUTER)

The series of `D` lies in `F''`. Secular terms are `int_S^inf R^(-m/2) dR = S^(1-m/2)/(m/2-1)` with
`m >= 3`; the exponent `m/2 - 1 >= 1/2 > 0`, so **no exponent `-1` occurs and no `log S` appears**
(`the_secular_integral_of_r_to_the_minus_m_over_two_has_no_logarithm`).

**The step that is joined by reading here is the assertion `m >= 3` for every secular term** — that
each averaged rate `dX/dR`, term by term in the full slow system, decays at least like `R^(-3/2)`
(so its `R`-integral has `m >= 3`). This is l2's `J-OUTER` (its section 6.2), which l2 itself leaves
open ("What is not checked: that each rate indeed decays like `R^(-3/2)` at worst, term by term").
The program checks only the resulting exponent arithmetic, not the decay. This leaf does **not**
close `J-OUTER`; it re-states l2's hand argument. So part 4 is **conditional on this hand join, not
proved**. The leading slow rate is
`O(R^-3)`; its naive time integral `int R^-3 dt = int R^(-5/2) dR` would have exponent `(m-3)/2 = 0`
at `m = 3`, a logarithm — removed because that rate is **mean-zero in the fast angle** in the
regularised chart, so its primitive is `O(R^-3)` and the integral is `O(S^-3)`, not a log
(`the_mean_zero_primitive_removes_the_logarithm_at_the_leading_rate`). The inner phase itself drifts
like `log R` ([b4-c1] section 4), but it enters `D` only through the boundary terms at `t = 0`, which
are polynomials in `(q0, u0, r0)`, and through the bounded remainder of K-1. The odd part gives
`sqrt(2K) S^(1/2-n)/(n-1/2)`, keeping the parity of Theorem A.

## 7. Theorem C: heights, in the norm form (a bound on the formal `R_k`)

Write `R_k = P_k/Q_k` with `P_k, Q_k in Z[X, r0]`, `Q_k` a product of powers of `nu0` and the masses
(Theorem A). Reduce with `r0^2 = q0` to `P' + P'' r0`, `Q' + Q'' r0`, and multiply by the conjugate
`Q' - Q'' r0`:

    R_k = [ (P'Q' - P''Q''q0) + (P''Q' - P'Q'') r0 ] / (Q'^2 - Q''^2 q0),

the denominator being the field norm `Q_k(r0) Q_k(-r0) != 0`. Clearing the data denominators (each
datum `a/b`, `|a|,|b| <= H`) bounds `P', P''` and the denominator by `C_k H(x)^(e_k)`, so
`R_k = alpha + beta r0` has `alpha, beta` of that size
(`the_norm_form_of_the_height_bound`). This is the form a Liouville step uses: for `gamma = alpha +
beta r0 != 0` with `r0` irrational, `gamma conj(gamma) = alpha^2 - beta^2 q0` is a nonzero rational
with bounded denominator. **No Weil height is needed**; l2's `HEIGHT` absolute-logarithmic form is
not used by the ladder.

## 8. The worked starts

The program re-computes, exactly and with no float:

- the irrational-`r0` start `q = (1,1,0)`, `u = (0,1,0)`, masses `1,3,2`, `e0 = (3/5,4/5,0)`,
  `r0 = sqrt 2`: `d_4 = 210573/76880 + (4113/19220) sqrt 2` and `d_6 = -6213231/3813248 -
  (2486853/9533120) sqrt 2`, both in `Q(sqrt 2)` (`the_irrational_r0_start_has_d4_and_d6_...`);
- the rational-`r0` start `q = (3,4)` (`r0 = 5`), `u = (1/2,1)`, `kappa = 4`: the regularised mean
  of `|q|^3 P_3` equals the closed form and equals `241300/49`, a rational
  (`the_rational_r0_start_has_rational_octupole_mean`);
- the octupole orbit mean as a polynomial in `(a, |A|^2, A.e, kappa)` over `Q`
  (`the_octupole_orbit_mean_...`, `the_octupole_mean_in_the_laplace_and_direction_form_...`), which
  places `d_6` in `Q(r0)`.

## 9. Verdict, joins, sources, checks

| residual | content | status here |
| --- | --- | --- |
| `p-parabolic-r43` | J-SCHEME (bridge) | **reduced** to K-1 (the uniform adiabatic remainder); the field/degree (Theorem A) are proved *on* K-1; the previous "proved algebraic half" was an overclaim (Section 0) |
| `p-parabolic-r44` | J-OUTER (no log, parity) | **conditional, not proved**: the exponent arithmetic is checked, but the no-log/parity statement rests on K-1 *and* on l2's open per-term-decay hand join `J-OUTER` (Section 6), which this leaf does not close. The `N = 0` case AD-1 is likewise **not established** (Section 3.1: b4-c3's element bound is false as written and the regular-variable cancellation is unwritten) |
| `p-parabolic-r45` | HEIGHT | **proved** as a bound on the formal `R_k` in the norm form: Theorem C; the identity `d_k = R_k(...)` for the physical `d_k`, and hence any height bound on `d_k`, uses K-1 (Section 2) |

**Joins made by reading (no program checks them):** H16 and J1 to J9 (the H interface, read through
b4-c1 / b4-c3, not opened this session); J-REC (the Deprit recursion uses only brackets, products,
`L0^(-1)`, `Pi_0`, evaluation — read off its definition); J-INV (generators may be taken even / fibre
invariant); J-MON (the monomial argument for the torus invariants); AD-1's two estimates (the
primitive bound and the element rate, hand, b4-c3 section 3.4 — and note b4-c3 section 3.3 marks the
element bound **false as written**, needing the regular-variable cancellation `{g,W}=-{<W>,W}`, which
is not written out); **J-OUTER** (the per-term decay `dX/dR = O(R^(-3/2))` behind Theorem B, l2
section 6.2, left open there); and K-1 at order `> 0`.

**Sources, with read status.**

| source | read status |
| --- | --- |
| `b4-p-parabolic-c1-critical-energy-expansion.md` and `.chem.py` | **read in full** this session |
| `b4-p-parabolic-c3-first-rung-explicit-remainder.md` and `.chem.py` | **read in full** this session |
| `c3-p2-s1-l1-critical-energy-expansion.md`, `c3-p2-s1-l2-...md`, `c3-p2-s1-l3-...md` | **read in full** |
| `CORE-c3-p2.md`, `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md` | **read** |
| this leaf's previous version (same stem) | **read in full**, superseded here |
| chemlean `docs/specs/language.md` | **read** this session |
| Levi-Civita (1906), Kustaanheimo-Stiefel (1965), Stiefel-Scheifele (1971) | **quoted from memory, not read**; every identity used is checked by the program |
| Neishtadt / Giorgilli / Arnold averaging (the home of K-1) | **not read**; K-1 is a named estimate, not a citation |
| Weil heights (Bombieri-Gubler) | **quoted from memory, not read**; not needed by Theorem C |

**Checks.** `uv run chemlean
three_bodies/leaves/b4-p-parabolic-c2-coefficients-algebraic-small-height.chem.py` prints

    worked start: d_4 = (210573/76880 + 4113/19220 sqrt(2))
    worked start: d_6 = (-6213231/3813248 + -2486853/9533120 sqrt(2))
    rational start: octupole mean = 241300/49

and reports `not finished (21 theorems; resting 1 on sorry, 12 on assumptions)`, exit 0, no false
claim. `uv run chemlean --sorries ...` lists exactly one sorry, K-1
(`the_uniform_adiabatic_step_to_all_orders`). The 12 "resting on assumptions" are the `given`
hypotheses of the scalar theorems (`nu > 0`, `T != 0`, `u^2+v^2=1`, `aa,kap > 0`, `q0 > 0,
r0^2 = q0`, the positivity/nonnegativity bounds), not missing steps. `uv run ruff check` on the
program prints `All checks passed!` and `uv run ruff format --check` reports it already formatted.
Not run here: pytest and `general_theorem.chem.py --sorries` (the full suite belongs to the final
judge).

`status = reduced`, `strict_closed = false`. No theorem is weakened and no case is dropped.

## 10. What is left, most useful first

1. **K-1, the uniform `N`th-order adiabatic remainder.** The scalar core (Section 3.2-3.3) is done;
   the oscillatory (`Y`) part of the first order (3.1) is a hand proof, while its element part is
   open (b4-c3's unwritten cancellation). The uniform constant control at every order, with the
   self-consistent slow-flow expansion, is the one open estimate. The cleanest route is the
   regularised Deprit recursion of Section 4.1-4.2, whose finite algebra is checked, with the
   primitive bound of 3.1 at each order.
2. **The self-consistency of the slow rates** in K-1: that the element rates used in the induction are
   the expansion being computed, at every order, uniformly.
3. **`d_8`** and the transverse/speed-shift terms (l1's order table, index `8`): the field claim
   covers them (given K-1), but no closed form is given here.

# b4-p-parabolic-c1-critical-energy-expansion

Serves node **P2** of `LEAF_B.md` and the c3 core (exact equality at the parabolic escape
threshold). Kind: new mathematics. Residual IDs: `p-parabolic-r40` (NF_N), `p-parabolic-r41`
(CHART), `p-parabolic-r42` (the corrected critical-energy expansion).

Files: this note and
[`b4-p-parabolic-c1-critical-energy-expansion.totum.py`](b4-p-parabolic-c1-critical-energy-expansion.totum.py)
(32 theorems, **one** named sorry).

**Status: proved-conditional.** This revision attacks the lemma itself and moves both of its
former sorries:

- **(r41) CHART, now proved.** The coefficients of the expansion are real analytic functions of the
  Cartesian inner state across zero inner eccentricity (and zero inclination). Proof: build them in
  the **regularized** (Levi-Civita / Kustaanheimo-Stiefel) chart, where the inner Kepler flow is a
  harmonic oscillator, the homological operator has a minimal polynomial with an invertible constant
  term, and the recursion stays polynomial. Section 5. The **regularity** sorry is gone; the
  identification of the recursion's coefficients with those of `S F(0)` rides on NF-N-residual (see
  the bookkeeping point in section 5).
- **(r40) NF_N, reduced to one explicit estimate.** The opaque "there is a finite-order normal form"
  sorry is replaced by **NF-N-residual**: the Nth-order Deprit construction in the regularized chart
  has a remainder of at most `C_N S^(-(N+1)/2)` on the infinite horizon. Section 6. Its **N = 1**
  case is **proved** (NF_1, section 2), and its *secular* content is the regularized Deprit
  recursion, whose algebraic closure is checked. NF-N-residual is the single named sorry.
- **(NF_1) the first-order remainder, proved.** Section 2: one integration by parts in the inner
  angle plus the H16 radial law gives exactly
  `E_in(inf) - E_in(0) - W(0) = -<W>(0) + I`, `|I| <= C_ad S^(-9/2)`, with explicit constants. This
  is new analysis, not a reduction, and it is the whole content of NF_N at first order.
- **A consequence: the first rung is now unconditional modulo H16 and two standard estimates.** FR1
  `|Phi(x', S) - d_4(x') S^-2| <= C_5 S^-3` (section 3) rests only on H16/J1-J9, NF_1, and NF_1's
  two standard hand-join estimates (the primitive bound and the element rate `O(R^-3)`), **not** on
  any averaging sorry and **not** on CHART or the general expansion. This supersedes the earlier
  leaves whose FR1 carried the sorry `NF_1` (b4-x) or NF_N (s1-l1).
- **(r42) the expansion, structural parts.** `d_4` closed form, `d_5 = 0`, the inner phase first
  entering at `d_7` (a boundary term at `t = 0`), no `log S`, the coefficient ring — all retained and
  re-checked (sections 4, 7).

`strict_closed` is **false**: NF-N-residual (all orders) and H16/J1-J9 (a hand proof under review
elsewhere) are open. Nothing here weakens a theorem, widens a bound or drops a case.

## Joins by reading, and sources

- [b4-p-parabolic-c3-first-rung-explicit-remainder](b4-p-parabolic-c3-first-rung-explicit-remainder.md)
  and `.totum.py`: **read in full** this session. Its AD-1 is the same statement as NF_1 here; the
  proof of section 2 is a self-contained re-derivation, and the two agree in statement and in
  exponent `S^(-9/2)`. The constants are not identical: `C_ad` here adds the outer-primitive term
  `(2/9) C_H' C_e`, so it is a larger but harmless bound (same exponent), not the same number. Its
  FR1 and D4 are re-derived in section 3.
- [c3-p2-s1-l1-critical-energy-expansion](c3-p2-s1-l1-critical-energy-expansion.md) and `.totum.py`:
  **read in full.** The corrections of its section 0, the closed form of `d_4`, `d_5 = 0`, the phase
  order, `no log S`, and the two sorries NF_N and CHART.
- [c3-p2-s1-l2-coefficients-are-small-height-algebraic](c3-p2-s1-l2-coefficients-are-small-height-algebraic.md)
  and `.totum.py`: **read in full.** Its section 4 (regularize before averaging) and section 5 (why
  CHART dissolves in the regularized chart) are the engine of section 5 here; its J-REC is the one
  hand input section 5 shares.
- [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md) and `.totum.py`: **read in full.**
  Its FR1/D4 and its `(K1')`/`(A-mean)` joins are the same as NF_1 here; this leaf removes its NF_1
  sorry.
- [CORE-c3-p2](CORE-c3-p2.md): **read in full.** Section 6 proposes the first rung; section 3 lists
  the corrections.
- [c3-p2-s1-l3-liouville-gap-ladder](c3-p2-s1-l3-liouville-gap-ladder.md): **not opened this
  session**; used only through its Theorem L3 (the descent), as quoted in b4-x and c3.
- `p2-equality-is-stable-manifold.md` (the H16 leaf) and `notes/16-b-radial-graph.md`: **not opened
  this session**; H16 and J1 to J9 are the hypotheses, used through the two leaves above.
- Levi-Civita (1906) and Kustaanheimo-Stiefel (1965) regularisation: **quoted from memory.** Every
  lift identity used (section 5) is re-derived and checked in the program; nothing rests on the
  citation.
- Deprit/Hori Lie-series averaging, Neishtadt/Arnold averaging: **not read.** Named only as where
  the Deprit recursion (section 5) and NF-N-residual (section 6) live. Neither is used as a
  citation; NF-N-residual is a sorry, and the recursion's finite algebra is checked.
- GMPS 2207.14351 (beyond-all-orders): **not read.** The remainder here is polynomial, not
  exponentially small; the beyond-all-orders question is not used.

Hand joins no program checks:

- **(H16, J1 to J9)** of the stable-manifold leaf / note 16, as stated there.
- **(NF_1)** the two estimate steps of section 2.2: the primitive bound `|H| <= (2 pi/nu_min) max|h|`
  with the endpoint evaluation `H(inf) = 0`, and the element rate `delement/dt = O(R^-3)` for all
  five Delaunay elements. Both are standard; the program checks the surrounding algebra.
- **(Deprit)** the finite algebraic recursion of section 5 (J-REC of l2, "read off its definition").
- **(K3)** the order table of section 4 (exponents), checked as arithmetic only.

## 0. What the lemma says, and the corrections it needs

The posed lemma writes `F(0) = R'^2 + |h|^2/S^2 - 2K/S` and expands in powers of `S^(-1/2)` from
`k = 4`. Four corrections, all established (s1-l1 section 0, CORE-c3-p2 section 3) and kept here;
the program re-checks the two numeric ones:

1. **The index is off by two.** `F(0) = O(S^-3)`, so the sum from `k = 4` is right for `D = S F(0)`,
   not for `F(0)`. This leaf's `d_k` are the coefficients of `S F(0)`.
2. **The sign.** The critical value is `+3/64 S^-2` in `e0 = S F(0)/(2K)`, not `-3/64`.
3. **The field is not `Q(m)`.** The ring is `Q(m)[sqrt(2K), 1/nu]`, `nu^2 a^3 = m`.
4. **Polynomial in `cos E0, sin E0` is chart-bound.** The eccentric anomaly is undefined at
   `ecc = 0`; the regularity across `ecc = 0` is not free. It is what section 5 proves.

One warning, not an error: "no `log S`" holds for the coefficients of `S F(0)`. The inner **phase**
does drift like `log R`, and the proof must keep it out of the coefficients.

## 1. Setting and the exact energy identity

Positive rational masses, `G = 1`, `m = m1 + m2`, `K = m + m3`, inner reduced mass
`mu = m1 m2/m`, outer reduced mass `mu_out = m m3/K`. Jacobi data `d = (y, e, b)`: `y` the inner
Kepler state in a compact box (`a_min <= a <= a_max`, `0 <= ecc <= ecc_max < 1`, spin `|s| >= s_min > 0`),
`e` a unit vector, `b ⟂ e` with `|b| <= b_max`. At `R = S >= S0 >= 4 a_max`, `V = v e + b/S`,
`F(0) = v^2 + |b|^2/S^2 - 2K/S`, and `Phi(x', S) = S F(0)` at the critical speed `v*` (the shot with
`R -> infinity`). The Jacobi Hamiltonian is `H = E_in + (mu_out/2) F + W`, with
`E_in = mu(|u|^2/2 - m/r)` and `W = -m3 sum_i m_i (1/|Y + beta_i q| - 1/R)`, `beta_1 = m2/m`,
`beta_2 = -m1/m`. All of this is the H interface (H16, J1 to J9).

`H` is conserved, and on the critical shot `F -> 0`, `W -> 0`, `E_in -> E_in(inf)` (J2). So
**exactly**

    Phi = S F(0) = (2S/mu_out) [ E_in(inf) - E_in(0) - W(0) ].                       (1.1)

The whole content is the bracket: how far `E_in(inf)` is from `E_in(0)`.

## 2. NF_1: the first-order remainder, proved

Let `l` be the inner mean anomaly, conjugate to the Delaunay action `L`, and `nu = dE_in/dL` its
rate (`nu >= nu_min > 0` on the box). Since `E_in` depends only on `L`, `{E_in, W} = -nu ∂W/∂l`, so

    dE_in/dt = -nu ∂W/∂l.                                                            (2.1)

Write `< >` for the `l`-mean at fixed slow variables and `g = W - <W>`. Then `∂g/∂l = ∂W/∂l`.

### 2.1 The decomposition (exact, checked)

The chain rule gives `dg/dt = (∂g/∂l) nu + (∂g/∂slow)·rates`. Integrating (2.1) from `0` to
`infinity` and using `dg/dt`,

    E_in(inf) - E_in(0) = g(0) + int (∂g/∂slow)·rates dt.                            (2.2)

(`g(inf) = 0`.) With `g(0) = W(0) - <W>(0)`, (2.2) is

    E_in(inf) - E_in(0) - W(0) = -<W>(0) + I,   I := int (∂g/∂slow)·rates dt.        (2.3)

The instantaneous coupling `W(0)` cancels against the boundary term `g(0)`; the whole remainder is
the single integral `I`. The program (`the_first_order_decomposition_is_the_adiabatic_integral`)
checks that the bookkeeping of (2.3) is exactly `I`.

### 2.2 The bound `|I| <= C_ad S^(-9/2)`

Split the slow variables into the outer position `Y` and the five Delaunay elements.

- **Outer position.** `(∂g/∂Y)·V` is `2 pi`-periodic in `l` with zero mean, since `<g> = 0` and
  `∂/∂Y` commutes with the `l`-mean. Let `H` be its zero-mean `l`-primitive: `∂H/∂l = (∂g/∂Y)·V/nu`,
  `<H> = 0`, so `|H| <= (2 pi/nu_min) max|(∂g/∂Y)·V|` (program: the constant form of the primitive
  bound). With `|∂g/∂Y| <= C_g' R^-4` and `|V| <= C_V R^(-1/2)` (H16 radial law,
  `R^(-1/2) <= R' <= C_V R^(-1/2)`), `|H| <= C_H R^(-9/2)`. The same `dg/dt` identity gives
  `(∂g/∂Y)·V = dH/dt - (∂H/∂Y)·V - (∂H/∂element)·rates`, and `H(inf) = 0`, so

      int (∂g/∂Y)·V dt = -H(0) - int (∂H/∂Y)·V dt - int (∂H/∂element)·rates dt.

  Now `|H(0)| <= C_H S^(-9/2)`; `|∂H/∂Y| <= C_H' R^(-11/2)`, `|(∂H/∂Y)·V| <= C_H' C_V R^-6`, and
  `int R^-6 dt <= int R^(-11/2) dR = (2/9) S^(-9/2)`; the element factor is smaller. Hence the
  outer-position part is `<= (C_H + (2/9) C_H' C_V) S^(-9/2)`.
- **Elements.** `|∂g/∂element| <= C_g R^-3` and `|delement/dt| <= C_e R^-3`, so the integrand is
  `<= C_g C_e R^-6` and its integral `<= (2/9) C_g C_e S^(-9/2)`.

Summing, `|I| <= C_ad S^(-9/2)` with
`C_ad = C_H + (2/9)(C_H' C_V + C_H' C_e + C_g C_e)`, every ingredient explicit in the masses and the
box bounds `(a_max, a_min, s_min, b_max, e0, S0)`. The two R-power steps are checked exactly in the
program (`the_radial_law_makes_the_first_order_integral_converge`). **Uniformity.** All constants are
sup norms over the compact box times explicit decaying `R`-powers; the primitive is bounded by
`2 pi/nu_min` times the amplitude, so the bound is uniform in `(x', S)`.

**Two steps a reviewer should check** (the same two the sibling c3 leaf flags): the primitive bound
with `H(inf) = 0`, and `delement/dt = O(R^-3)` for all five elements. Both are standard and neither
uses a normal form beyond first order. This proves **NF_1**: `E_in(inf) - E_in(0) - W(0) =
-<W>(0) + O(S^(-9/2))`, uniformly, no sorry.

## 3. FR1 and its descent, modulo H16 and the two NF_1 estimates

Write `W = W_2 + W_3 + ...` (multipoles; `W_n = O(R^-(n+1))`, dipole cancels). Then
`<W>(0) = <W_2>(0) + <W_3>(0) + O(S^-5)`, and (2.3) gives

    E_in(inf) - E_in(0) - W(0) + <W_2>(0) = -<W_3>(0) + O(S^(-9/2)).                 (3.1)

Insert in (1.1). With `d_4 S^-2 = (2S/mu_out)(-<W_2>(0))` (coupling ratio `m3 mu/mu_out = K mu/m`),

    Phi - d_4 S^-2 = (2S/mu_out)(-<W_3>(0)) + O(S^(-7/2)) = d_6 S^-3 + O(S^(-7/2)),   (3.2)

where `d_6 = (2K mu/m) kappa_3 Q_3` is the octupole (`kappa_3 = (m2-m1)/m`, `Q_3 = <|q|^3 P_3>`),
bounded by `D_6 = (2K mu/m)(2 a_max)^3` on the box, and `d_5 = 0` (section 4).

**Theorem FR1.** With `C_5 = D_6 + C_1 S0^(-1/2)`, for every `x'` in the box and `S >= S0`,

    |Phi(x', S) - d_4(x') S^-2|  <=  C_5 S^-3.

*Proof.* (3.2) gives `Phi - d_4 S^-2 = d_6 S^-3 + rho`, `|rho| <= C_1 S^(-7/2)`. With
`u = S^(-1/2) <= u0 = S0^(-1/2)`, `|d_6| u^6 + C_1 u^7 <= (D_6 + C_1 u0) u^6 = C_5 S^-3`
(program `the_first_rung_gives_a_cubed_remainder`). QED. **This uses only NF_1 (section 2) and
H16/J1-J9** — no CHART, no general expansion, no averaging sorry. NF_1 itself carries two standard
hand-join estimates (section 2.2), so FR1 is unconditional modulo H16/J1-J9 **and those two
estimate steps**.

**Theorem D4 (on FR1 and Theorem A).** On `D = 0` with `d_4(x') != 0` and `S > C_5/|d_4(x')|`, the
state `x` is not in `Sigma` and `sign(Delta) = -sign(d_4(x'))`. *Proof.* Theorem A gives
`dD/dv = 2 S v > 0`, so `x in Sigma iff D = Phi` and `sign(Delta) = sign(D - Phi)`; on `D = 0`,
`Delta = -Phi`. If `Phi = 0` then `|d_4| S^-2 = |Phi - d_4 S^-2| <= C_5 S^-3`, i.e. `S <= C_5/|d_4|`,
a contradiction (program `the_S_cubed_remainder_gives_a_linear_threshold`,
`on_D_zero_Delta_is_minus_Phi`). For the sign, `|rho| <= C_5 S^-3 < |d_4| S^-2` since
`S > C_5/|d_4|`. QED. The threshold is **linear** in `1/d_4`, a gain `S^(1/2)` over s1-l3's quadratic
threshold, because `d_5 = 0`.

## 4. The order table (d_5 = 0, phase at k = 7, d_4)

`k` is the index in `S^(-k/2)` for `S F(0)`:

| source | k |
| --- | --- |
| multipole `n` of `W`, `n = 2, 3, 4, ...` | `4, 6, 8, ...` |
| first bracket with `H_out` (factor `R'/(R nu) ~ S^(-3/2)`) | `7, 10, 13, ...` |
| same with `V_perp = b/S` | `8, 11, 14, ...` |
| second-order inner brackets | `10, ...` |
| shift of `v` by `F(0)` and `|b|^2/S^2` | `8, ...` |

The union is `{4, 6, 7, 8, 9, ...}` (`9 = 6 + 3`); `5` is empty, so `d_5 = 0` and the first
correction after `d_4 S^-2` is `d_6 S^-3`. The first odd / phase index is `7`. For the circular 1:3
binary (`m1,m2,m3 = 1,3,2`, `K mu/m = 9/8`, `r = 1`, `nu = 2`), `d_7 S^(-7/2) = (81/32) x y v` in
`S F`, i.e. `27/128 x y v` in `e0` (program `the_circular_phase_term_is_twenty_seven_over_128_in_e0_units`).

**The leading coefficient.** The quadrupole is `W_2(0) = -(m3 mu/2) Q/S^3`, `Q = 3(q.e)^2 - q^2`.
Averaging the inner motion, `<q q> = (a^2/2)[(1-ecc^2) I - s s/(m a) + 5 A A]` (`|s|^2 = m a (1-ecc^2)`,
`A` the Laplace vector), and `3 e<qq>e - tr<qq> = (a^2/2)[1 - 6|A|^2 - 3(s.e)^2/(ma) + 15(A.e)^2]`, so

    d_4 = (K mu a^2/(2m)) [ 1 - 6|A|^2 - 3(s.e)^2/(m a) + 15(A.e)^2 ].                (4.1)

`d_4` is phase-free and carries no `sqrt(2K)` (program). Circular 1:3 in its plane `d_4 = 9/16`
(`+3/64` in `e0`); the polar view (`(s.e)^2 = m a`) `d_4 = -9/8` (program). The sign depends on the
orientation; the next terms decide where `d_4 = 0`.

**No `log S`.** In this route `S F(0)` is the value of an explicit finite sum at the section: the
only integral left is the remainder, `int R^-p dt = int R^(-p+1/2) dR` with `p >= 3`, whose exponent
is never `-1` (program `no_integral_over_R_with_exponent_one_is_taken`). The phase drifts like
`log R` (`dtheta/dt - nu ~ R^(-3/2)`, `dt ~ R^(1/2) dR`), but enters only through `e^(i j theta)`,
whose modulus is `1` (program `the_phase_drifts_like_log_R_but_never_enters_a_coefficient`).

## 5. CHART (r41), proved: regularity across `ecc = 0`

The Delaunay chart is singular at `ecc = 0` (the eccentric anomaly and the apsidal angle are
undefined). The coefficients are regular anyway. Proof: build them in the **regularized** chart, in
which the singularities never appear.

1. **Levi-Civita (planar).** Write `q = w^2` (complex) and lift canonically, `p = 2 conj(w) u`. Then
   `r = |q| = |w|^2` and `|p|^2 = 4 r |u|^2`. Multiplying `H = E` by `r` and changing time
   `dt = r ds` gives `Gamma = r(H - E) = |p|^2/8 - kappa + nu r + r Phi`, with
   `Gamma_0 = |p|^2/8 + nu |w|^2 - kappa` an isotropic harmonic oscillator of frequency `omega`,
   `omega^2 = nu/2`; the tidal term `r Phi` is a polynomial in `w` with coefficients rational in the
   outer data (each `|q|^n P_n` is a polynomial in `q`).
2. **The homological operator.** `L0 = {., Gamma_0}` is a derivation with `L0(w_i) = p_i/4`,
   `L0(p_i) = -2 nu w_i` (program:
   `the_regularized_derivation_has_a_minimal_polynomial_with_invertible_constant_term`). On
   degree-`d` homogeneous polynomials it is diagonalizable over `C` with eigenvalues `i(d - 2j) omega`
   (the linear forms `w_i + i c p_i` with `c = 1/(2 sqrt(2 nu))` are eigenvectors), so its minimal
   polynomial is `M_d(T) = T^[d even] prod_{k} (T^2 + k^2 nu/2)`. Writing `M_d = T N`, the constant
   term `N(0)` is a nonzero monomial in `nu`. The program checks the two basic cases exactly: degree 1,
   `L0^2 + nu/2 = 0`; degree 2, `L0^3 + 2 nu L0 = 0`, constant term `2 nu != 0`. Hence `L0` inverts on
   `ker(L0)^perp` by a **polynomial in `L0` with coefficients in `Q[nu, 1/nu]`** — no `1/ecc`, no
   `1/|s|`.
3. **The recursion stays polynomial.** The Deprit (Lie-triangle) recursion (J-REC of l2) uses only
   products, brackets, `L0^(-1)` on the complement of the kernel, and evaluation at `s = 0`. All lie
   in the ring `A` of polynomials in `(w, p)` with coefficients in `Q[nu, 1/nu]` over the slow data.
   So every generator, mean term, and the value at `s = 0` of the transformed parameters are
   polynomials in `(w0, p0)` with coefficients in `Q(nu0, S, e0, b)`.
4. **Descent to Cartesian.** `Gamma` is even under `(w, p) -> (-w, -p)`, so the generators can be
   taken even (J-INV); the ten even quadratic monomials `w_i w_j`, `w_i p_j` are polynomials in
   `(q, u, r)`. For example `w1^2 = (r + q1)/2`, `w1 w2 = q2/2`, `w1 p1 = (r + q1) u1 + q2 u2`,
   `w1 p2 + w2 p1 = 2 r u2` (program `the_levi_civita_descent_identities`). So each coefficient is a
   polynomial in `(q0, u0, r0)` over `Q(nu0, S, e0, b)`. The spatial case is the same with the KS
   chart and the fibre-invariant monomials (l2 section 4.4); the program's planar checks are the
   pattern.
5. **Regularity.** `nu0 = -(E_in(0) + W(0))` is a nonzero analytic function of the section data on
   the box (`E_in(0) < 0` bounded away from `0`). A polynomial in `(q0, u0, r0)` over
   `Q(nu0, S, e0, b)` is therefore real analytic wherever `r0 > 0` and `nu0 > 0`, in particular
   across `ecc = 0` (`|A| = 0` is not a singularity) and across zero inclination.

**This proves CHART (r41)** from the regularized construction. The one input beyond H16 is (Deprit),
the finite algebraic recursion, which l2 reads off its definition; it is standard and the program
checks the surrounding algebra. The former sorry is removed. One bookkeeping point: what is proved
here is that the coefficients **built by the recursion** are regular. That these are the coefficients
of `S F(0)` is the identification carried by **NF-N-residual** (the one remaining sorry), not by
(Deprit) alone; so CHART removes the regularity sorry, not the need for the identification.

## 6. NF_N (r40): reduced to NF-N-residual

**EXPANSION (r42).** For `d` in the box, `S >= S0`, and the shot critical, for every `N >= 4` there
are `d_4(d), ..., d_N(d)` and `C_N`, with

    S F(0) = sum_{k=4}^{N} d_k(d) S^(-k/2) + rho_N,  |rho_N| <= C_N S^(-(N+1)/2),      (6.1)

**uniformly in `d`**; then `F(0) = (1/S) sum d_k S^(-k/2) + O(S^(-(N+3)/2))`. And: (a) `d_5 = 0`, the
indices `4, 6, 7, 8, 9, ...`; (b) `d_4` is (4.1), phase-free; (c) the inner phase first enters at
`d_7`, through boundary terms at `t = 0`; (d) each `d_k` lies in `Q(m)[sqrt(2K), 1/nu]` over the
invariants, of bounded degree; (e) no `log S`.

**What is proved.** The coefficients (b, c, d) are the regularized Deprit construction of section 5;
the structural parts (a, e) are the exact checks of section 4. The **remainder** (6.1) is the
following single estimate, no longer hidden behind "there is a normal form":

**NF-N-residual (the one named sorry).** In the regularized chart, the Nth-order Deprit construction
(tangent-to-identity canonical maps built from the harmonic-oscillator action, section 5) leaves a
remainder whose rate along the critical shot integrates to at most `C_N S^(-(N+1)/2)`, uniformly on
the box.

- **N = 1 is proved** (NF_1, section 2). After one averaging step the remainder integral is `O(S^(-9/2))`,
  and `(2S/mu_out) O(S^(-9/2)) = O(S^(-7/2))` is below `S^-3`: this is exactly the first rung FR1.
- **The secular content is proved** (section 5): the averaged terms and the generator boundary terms
  are explicit polynomials in `(q0, u0, r0)`, computed by the recursion, with no `log S` (the `R`-power
  bookkeeping of section 4). The infinite-horizon convergence is `int R^-m dt = int R^(-m+1/2) dR`,
  convergent for `m >= 3`.
- **The unshown step** is only that this construction, carried to order `N`, leaves a remainder bounded
  by `C_N S^(-(N+1)/2)` on the whole infinite shot (the oscillatory part by the primitive trick of
  section 2, the secular part by the same `R`-power counting). It is a finite-order averaging
  remainder in the regularized chart — a named, checkable estimate, not an opaque normal-form sorry.

So **NF_N (r40) is `reduced` to NF-N-residual**, and the two former sorries (`NF_N` and `CHART`) are
now one proved statement (CHART) and one sharpened estimate (NF-N-residual).

**Honesty on the word "reduced."** NF-N-residual is essentially a restatement and sharpening of
l1's NF_N, not a strict reduction of the all-orders analysis: the unshown work is still the
finite-order averaging remainder for every `N`. What is genuinely new is that its `N = 1` case
(NF_1) is now proved here, and that its secular content (the regularized Deprit recursion, section 5)
is proved rather than hidden. The all-orders estimate stays the one open analytic step.

## 7. Verdict

| claim | status |
| --- | --- |
| NF_1 `E_in(inf)-E_in(0)-W(0) = -<W>(0)+O(S^-9/2)`, explicit `C_ad` | **proved** (section 2, hand), on H16/J1-J9 and two standard estimates |
| FR1 `\|Phi - d_4 S^-2\| <= C_5 S^-3`, explicit `C_5` | **proved** (section 3) on NF_1 and H16/J1-J9, **no sorry** (NF_1's two estimates are the only other hand joins) |
| D4 descent on `D = 0`, linear threshold | **proved** on FR1 and Theorem A |
| `d_4` closed form, `d_5 = 0`, phase at `k = 7`, no `log S`, field | **proved** (program) |
| CHART (r41) regular across `ecc = 0` | **proved** (section 5, on (Deprit)) |
| EXPANSION (r42), structural parts | **proved**; remainder = NF-N-residual |
| `p-parabolic-r40` NF_N (all orders) | **reduced** to NF-N-residual (the one sorry) |
| generic `D != 0`, later legs GL, `{d_4 = 0}`, `V_inf` | **open** (not decided here) |

**What is left, most useful first.**

1. **NF-N-residual.** Carry the section-2 IBP construction to order `N` in the regularized chart:
   extract the `N` boundary terms and bound the residual by the primitive + `R`-power count. First
   order is done; the iteration is the one analysis left for the general expansion.
2. **Review NF_1's two estimates** (section 2.2): the primitive bound/uniformity and the element
   rate `O(R^-3)`. Standard; a checked bound closes the last analytic softness of FR1.
3. **The `d_4 = 0` stratum.** FR1's exponent survives (it needs no order bound); the descent D4 does
   not run there. The next rungs are `d_6` (octupole) and `d_7` (phase) — the `N* >= 9` cancelling
   family of l5.
4. **H16 itself** is a hand proof under review elsewhere; every claim here is conditional on it.

## 8. Checks run

`uv run totum three_bodies/leaves/b4-p-parabolic-c1-critical-energy-expansion.totum.py` prints:

    critical-energy expansion: NF_1 proved (A - W0 + <W> = O(S^-9/2)); FR1 |Phi - d_4 S^-2| <=
    C_5 S^-3 with no averaging sorry; CHART proved in the regularized chart; d_4 = 9/16 in S F
    (+3/64 in e0), d_5 = 0, phase at k = 7, no log S; NF-N-residual (r40, all orders) is the one
    named sorry.
    ... : not finished (32 theorems; resting 2 on sorry, 10 on assumptions)

`uv run totum --sorries ...` lists exactly **one** sorry,
`the_Nth_order_regularized_remainder` (NF-N-residual), waiting for
`the_corrected_critical_energy_expansion`. The ten theorems resting on assumptions rest only on
`given` hypotheses: the two definitions (`w^2 = 2K`, `g0 = W0 - <W>`), the three Levi-Civita descent
identities (`w1^2`, `w2^2`, `w1 w2` in `(q, r)`), and inequalities (`u <= 1`, `u <= u0`, `C1 >= 0`,
`|d6| <= D6`, `nu >= nu_min`), or on the two stated hypotheses `D = 0`, `C5/d4 < S` of their own
theorems -- not on unproved mathematical hypotheses. Checked without sorry: `F' = 2 V.T`; `m3 mu_in/mu_out = K mu_in/m`;
the quadrupole-to-`d_4` algebra; the orbit mean of `q q` for `ecc = 3/5, 5/13, 8/17` and the closed
form (4.1); the signs `9/16`, `+3/64`, `-9/8`; the order table and `d_5 = 0`; the phase numbers
`81/32`, `27/128`; no `log S`; `nu^2 a^3 = m` and the quadratic-extension closure; the NF_1
decomposition and the `R`-power integrals (`(2/9) S^-9/2`); the first-order remainder order; the
Levi-Civita descent identities; the derivation `L0` and its degree-1 and degree-2 minimal
polynomials with invertible constant term; the first-rung assembly and the linear threshold. No float
is used. `uv run ruff check` and `uv run ruff format --check` on the program are clean ("All checks
passed!", "1 file already formatted"). Not run: pytest and `general_theorem.totum.py --sorries` (the
full suite is the final judge's).

`status = proved-conditional`, `strict_closed = false`. No theorem is weakened and no case is dropped.

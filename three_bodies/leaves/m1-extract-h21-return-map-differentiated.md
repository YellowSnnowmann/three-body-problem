# m1-extract-h21-return-map-differentiated: mechanical micro-ledger

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `h21-return-map-differentiated` under parent **H2** into elementary
obligations with one proof step each, and names every piece that is not eligible and why. It claims
no strict closure.

## Sources read

- [`h21-return-map-differentiated.md`](h21-return-map-differentiated.md), the whole child.
- [`h21-return-map-differentiated.chem.py`](h21-return-map-differentiated.chem.py), the whole
  program.
- [`h21-equivariant-normal-form.md`](h21-equivariant-normal-form.md), header, joins J1 to J6 and the
  section 4 note, to confirm N1 is the sibling's join J6 (analyticity of the multipole series in
  `p`) and N2 is the sibling's section 4 (proved-conditional, hand estimates).
- The child's own quotations of notes 183, 184 and 95; I did not reopen those notes beyond the
  child's text.

No outside paper was read. The child uses no numerical run; every program number is an exact
integer or fraction.

## The exact remaining claim of the child

The child's verdict is **proved-conditional**. It rests on exactly two inputs, both `sorry` in the
program:

- **N1**, `truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients`: `E_tr = -1/(2I^2) +
  rho B - sum_{w=6}^{n-1} p^w E_w(zeta;p)`, each `E_w` smooth through `p = 0`, independent of
  `lambda`, rotation invariant. This is the sibling leaf's join J6.
- **N2**, `remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables`: the remainder of
  (1) and its derivatives to order 9 are `O(p^n)` on a smaller domain. This is the sibling leaf's
  section 4, conditional there.

Given N1 and N2, the claim is (A), (B), (C) of section 1:

- **(A)** the truncated return map `Pi(z;p)` exists on `D0`, is `C^infinity` in `(z,p)` through
  `p = 0`, equals `id + p M` with `M` smooth, and has a `p`-Taylor expansion of every fixed order
  with `C^m`-bounded coefficients.
- **(B)** the `p^12` term changes `Pi` by `O(p^7)` in the `u,v` rows and `O(p^9)` in the `phi`
  row, so `Pi_j` is free of `D` for `j <= 6`.
- **(C)** for each `N` there is an order `n` making the true return map `C_N p^N` close to `Pi` in
  the skew product over `(z,j,lambda)`, `j` the change of the scaled action `t = (I-1)/p^2`.

Sections 2 to 7a carry the hand proof. Only the finite algebra, order and exponent pieces are
eligible below. The existence, smoothness, Taylor, bracket-size, Gronwall and coordinate-expansion
arguments are dropped, as are N1, N2 and the joins J1 to J7.

## Coverage of the claim

Every clause is either an eligible row or a named dropped piece. None is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | s.1 (A) existence, smoothness, Taylor of `Pi` | dropped D-EXIST (J6, IFT, Hadamard) |
| C02 | s.1 (A) `Pi = id + p M` with `M` smooth | dropped D-HADAMARD (analysis) |
| C03 | s.1 (B) `p^12` costs `p^9` spin/b, `p^10` scaled outer, `p^7` chart `u,v`, `p^9` `phi` | D1 (exponents); the `C^m` propagation dropped D-GRONWALL |
| C04 | s.1 (B) `Pi_j` free of `D` for `j <= 6` | dropped D-GRONWALL |
| C05 | s.1 (C) true map `C_N p^N` close, `kappa = 5`, `n = N + 29` | D3 (exponent budget); the induction dropped D-INDUCT |
| C06 | s.2 step 1 two outer Kepler identities | A1, A2, A3 (plane algebra); identification with note 95 dropped D-JOIN |
| C07 | s.2 step 2 `eta` near one, `eta < 2`, `\|eta^2 - 1\| <= 5 eps` | B1, B2, B3, B4 |
| C08 | s.2 step 3 band gives `0 < a0 <= \|A\| <= a1 < 1`; `W >= 1 - a1 > 0` | C1, C2 |
| C09 | s.2 step 4 band persists for all time | dropped D-PERSIST (N1, estimates) |
| C10 | s.3 chart smooth through `p = 0`, inverse from note 184 | dropped D-CHART (J3, IFT) |
| C11 | s.4 key fact: Kepler part moves no slow variable | dropped D-KEY (Poisson bracket, J2) |
| C12 | s.4 field sizes `du/ds = p F`, `dv/ds = p F`, `dphi/ds = p^3 F`, `dA/ds = p^4 F` | dropped D-FIELD (J4, N1) |
| C13 | s.5 return map exists, smooth, Taylor in `p` | dropped D-EXIST |
| C14 | s.6 `p^12` below the stated errors of (2) | D2 (exponents); sharpness example dropped D-SHARP |
| C15 | s.7 true map against truncated map, `C^8`, `kappa = 5` | D3; the Gronwall/Faa-di-Bruno induction dropped D-INDUCT |
| C16 | s.7a `j` is the scaled action `t = (I-1)/p^2`, not raw `I` | dropped D-ACTION (asymptotic energy relation) |
| C17 | s.8 the two `sorry`s N1, N2 | dropped D-N1, D-N2 |
| C18 | s.9 consequences for H3, H4, and all-time band persistence | dropped D-CONSEQUENCE and D-PERSIST |
| C19 | `lambda` component, iterates, orders of (2), `Pi = id + p^3 M` | not claimed by the child; no obligation (D-OUT) |
| C20 | any route through A06, A15, wave-integral composition | no eligible row uses them (D-ROUTE) |
| C21 | cited sources and read-only joins J1 to J7 | dropped D-JOIN, D-N1, D-N2 |
| C22 | numerical evidence | none used (D-FLOAT) |

## Eligible obligations

Each row is one self-contained implication over the reals. The hypotheses are exact scalar or
plane-geometric antecedents of that implication. Definitions (such as `h = y1 v2 - y2 v1` or
`e2 = 1 - 2 beta eta2/k`) are part of the statement, not assumptions of its conclusion. No row
assumes a bound, a floor, a smoothness or its own conclusion. The route names the child's own
chemlean theorem; all twelve eligible rows are already machine-checked there, resting only on
their stated `given`s.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H21R-01 | `k > 0`, `r > 0`, `r^2 = y1^2 + y2^2`; `h = y1 v2 - y2 v1`; `a1 = v2 h/k - y1/r`, `a2 = -v1 h/k - y2/r` | `r + a1 y1 + a2 y2 = h^2/k` | expand `a1 y1 + a2 y2`, use `r^2 = y1^2 + y2^2`, collect over `k` | C06, the conic-radius identity of section 2 | `osculating_conic_radius` |
| H21R-02 | `k > 0`, `r > 0`, `r^2 = y1^2 + y2^2`; `h = y1 v2 - y2 v1`; `a1 = v2 h/k - y1/r`, `a2 = -v1 h/k - y2/r`; `b = (v1^2 + v2^2)/2 - k/r` | `a1^2 + a2^2 = 1 + 2 b h^2/k^2` | expand both squares, use `r^2 = y1^2 + y2^2`, collect over `k^2` | C06, the eccentricity identity of section 2 | `eccentricity_from_energy` |
| H21R-03 | `k > 0`, `p > 0`, `e2 k^2 = k^2 + 2 b hh^2`, `b = -beta p^2`, `eta2 k = p^2 hh^2` | `e2 k = k - 2 beta eta2` | substitute `b`, divide by `k > 0`, substitute `eta2 k = p^2 hh^2` | C06, rewrite `\|A\|^2` in band variables | `eccentricity_in_band_variables` |
| H21R-04 | `rho > 0`, `k > 0`, `p > 0`, `rk > 0`, `rk^2 = k`; `rho^2 hh^2 + 2 rho c hh = rho^2 k/p^2 - 1`; `eta = p hh/rk`, `t = p c/(rho rk)`, `q = p^2/(rho^2 k)` | `eta^2 + 2 t eta = 1 - q` | substitute the three definitions into the left and right sides; divide by `rho^2 k` | C07, the `eta` quadratic | `scaled_definition_of_c_gives_the_eta_equation` |
| H21R-05 | `eta > 0`, `eta^2 + 2 t eta = 1 - q`, `-eps <= t <= eps`, `0 <= q <= eps`, `0 < eps <= 1/8` | `eta < 2` | if `eta >= 2` then `eta^2 = 1 - q - 2t eta <= 1 + 2 eps eta`, so `eta(eta - 2 eps) <= 1`, yet `eta >= 2` gives `eta(eta - 2 eps) >= 2(7/4) = 7/2 > 1`; contradiction | C07, the upper root bound | `scaled_outer_spin_is_near_one`, first block |
| H21R-06 | `eta > 0`, `eta < 2`, `eta^2 + 2 t eta = 1 - q`, `-eps <= t <= eps`, `0 <= q <= eps`, `eps > 0` | `eta^2 <= 1 + 5 eps` | `eta^2 = 1 - q - 2t eta <= 1 + 2 eps eta < 1 + 4 eps <= 1 + 5 eps` | C07, upper half of `\|eta^2 - 1\| <= 5 eps` | `scaled_outer_spin_is_near_one`, second block |
| H21R-07 | `eta > 0`, `eta < 2`, `eta^2 + 2 t eta = 1 - q`, `-eps <= t <= eps`, `0 <= q <= eps`, `eps > 0` | `eta^2 >= 1 - 5 eps` | `eta^2 = 1 - q - 2t eta >= 1 - eps - 2 eps eta > 1 - eps - 4 eps = 1 - 5 eps` | C07, lower half of `\|eta^2 - 1\| <= 5 eps` | `scaled_outer_spin_is_near_one`, second block |
| H21R-08 | `b0 > 0`, `b0 <= beta`, `beta <= b1`, `k > 0`, `0 <= d < 1`, `2 b1 (1+d) < k`, `eta2 <= 1+d`, `eta2 >= 1-d`; `e2 = 1 - 2 beta eta2/k` | `e2 >= 1 - 2 b1 (1+d)/k`, `1 - 2 b1 (1+d)/k > 0`, `e2 <= 1 - 2 b0 (1-d)/k`, `1 - 2 b0 (1-d)/k < 1` | from `0 < beta <= b1`, `eta2 <= 1+d`, bound `beta eta2 <= b1(1+d)`; from `beta >= b0`, `eta2 >= 1-d >= 0`, bound `beta eta2 >= b0(1-d)`; then compare, using `2 b1(1+d) < k` and `b0(1-d) > 0` | C08, `\|A\|^2` strictly inside `(0,1)` | `band_gives_eccentricity_strictly_inside_zero_one` |
| H21R-09 | `a > 0`, `x^2 + y^2 = 1`, `bx^2 + by^2 <= a^2`; `W = 1 + bx x + by y` | `W >= 1 - a` | Cauchy-Schwarz in the plane: `\|bx x + by y\| <= sqrt(bx^2+by^2) sqrt(x^2+y^2) <= a`, so `bx x + by y >= -a` | C08, `W = 1 + A.N >= 1 - a1 > 0` | `conic_factor_is_bounded_below` |
| H21R-10 | `p > 0` | `p^12/p^3 = p^9`, `p p^12/p^3 = p^10`, `p^9/p^2 = p^7` | exponent arithmetic; cancel the powers of `p > 0` | C03 and C14, the `p^12` costs in the chart | `d_term_in_the_slow_chart` |
| H21R-11 | `p > 0` | `p^7/(p^3 p) = p^3`, `p^7/(p^3 p^4 p/p^2) = p`, `p^9/(p^3 p^3) = p^3` | exponent arithmetic; cancel the powers of `p > 0` | C14, `D` below the stated errors of (2) | `d_term_is_below_the_stated_errors_of_2` |
| H21R-12 | `p > 0` | `p^33/p^3/p^2/p^24 = p^4`, `p^37/p^3/p^2/p^24 = p^8`, `p^41/p^3/p^2/p^24 = p^12` | exponent arithmetic; cancel the powers of `p > 0` | C05 and C15, `kappa = 5`, `n = N + 29` for `N = 4, 8, 12` | `remainder_budget_with_kappa_five` |

## What the rows give and do not give

- They give the finite skeleton of sections 2, 3 and 6: the three Kepler plane identities
  (H21R-01 to H21R-03), the `eta` quadratic and its root bounds (H21R-04 to H21R-07), the band
  bounds on `|A|^2` and `W` (H21R-08, H21R-09), and the three exponent counts (H21R-10 to
  H21R-12). These are exactly the twelve program theorems that rest on assumptions.
- They do **not** prove the child. Every dynamical input is dropped below: N1, N2, the joins J1
  to J7, the bracket-size computations, smooth dependence, the implicit function theorem,
  Hadamard's lemma, Gronwall, Faa di Bruno, and the scaled-action expansion. No eligible row
  establishes that the return map exists, is smooth, has a Taylor expansion, or is close to the
  truncated map on a real orbit.
- **No strict closure.** `strict_closed` is not asserted. The child's own `proved-conditional`
  verdict stands.

## DROPPED (ineligible, with reason)

- **D-N1 the truncated-Hamiltonian normal form.** `E_tr` is a polynomial in `p` with smooth
  coefficients, independent of `lambda` and rotation invariant. It is a named `sorry` in the
  child's program; the sibling leaf carries it as its join J6 (analyticity of the multipole series
  in `p`) and does not check it there either. Reason: unproved read-only join and external
  analysis. Ineligible.
- **D-N2 the remainder `C^9` bounds.** The remainder of (1) and its derivatives to order 9 are
  `O(p^n)` uniformly. It is a named `sorry`, the sibling leaf's section 4, proved-conditional
  there by hand estimates. Reason: unproved read-only join and external analysis. Ineligible.
- **D-JOIN the joins J1 to J7.** J1 (the setting and band of note 183), J2 (that the plane
  vectors are the note 95 vectors of note 183), J3 (the section chart of note 184 and smoothness
  of the regular inner longitude), J4 (the scaled outer bracket), J5 (the Laplace-Runge-Lenz
  inner brackets, from memory), J6 (smooth dependence, the implicit function theorem, Taylor's
  formula, Gronwall, from memory), J7 (the in-circuit `dC/dtheta` rate of note 183). Reason:
  read-only joins and cited standard analysis, none checked by a program. H21R-01 to H21R-09 take
  the algebraic consequences as explicit hypotheses; they do not produce them.
- **D-EXIST the existence, smoothness and Taylor expansion of `Pi` (sections 5, C01, C13).**
  Existence of the flow to `theta = 2 pi`, smooth dependence on data and parameters, the return
  time by the implicit function theorem, and the `p`-Taylor expansion with integral remainder.
  Reason: external analysis (J6). Ineligible.
- **D-HADAMARD `Pi = id + p M` (C02).** Writing `Pi - id` as an integral of `g = p g1` and
  dividing by `p`. Reason: Hadamard's lemma, a cited analytic step (J6). Ineligible.
- **D-GRONWALL the `C^m` propagation of the `p^12` bound to `Pi`, and `Pi_j` free of `D`
  (C03, C04).** Gronwall on the `theta`-equation with a perturbation `p^7 g_D` in the `u,v` rows
  and `p^9` in `phi`. Reason: external analysis. H21R-10 only checks the per-unit-time powers;
  it does not produce the return-map difference or the coefficient-independence. Ineligible.
- **D-PERSIST the all-time band persistence (C09, C18).** In the truncated system `rho p^2 beta`
  changes by `O(p^4)` over any time by N1; a band with margin stays inside. Reason: depends on
  N1 (D-N1) and on asymptotic estimates. Ineligible.
- **D-CHART the chart is smooth through `p = 0` (section 3, C10).** Each slow quantity as a
  smooth function of `(zeta,p)`, the inverse from note 184 section 3, and the implicit-function
  solution for `beta`. Reason: J3 and the implicit function theorem (J6), external analysis.
  Ineligible.
- **D-KEY the key fact that the Kepler part moves no slow variable (section 4, C11).** The
  Poisson brackets `{Zq, -1/(2I^2) + rho B} = 0` for `Zq` in `{b, C, A.f, A.g, phi}`. Reason:
  a Hamiltonian structural computation that needs the definitions and Poisson structure of notes
  183 and 95 (J1, J2), not a self-contained scalar implication in the child's variables.
  Ineligible.
- **D-FIELD the slow-field sizes (section 4, C12).** `dZq/ds = p^3 F`, `dA/ds = p^4 F`, and in
  the chart `du/ds = p F`, `dv/ds = p F`, `dphi/ds = p^3 F`, `dtheta/ds = Theta`. Reason: uses
  the bracket sizes of J4 and the normal form N1; it also carries the transversality estimate.
  Ineligible.
- **D-SHARP the sharpness example of section 6 (C14).** `D = (b.N) f(R~)` and the claim that `u`
  moves by a nonzero multiple of `p^7`. Reason: uses J5 (Laplace-Runge-Lenz brackets, from
  memory) and a Poisson-bracket computation; it is a demonstration, not the lower bound in the
  claim's conditional part. Ineligible.
- **D-INDUCT the Gronwall/Faa-di-Bruno induction of section 7 (C05, C15).** The `k`-th
  derivative bound `d_k <= C_k eps p^(-3k)` for `k <= 8`, worst term `(d_lambda^k r)(d lambda)^k`,
  and the closing induction. Reason: external analysis (Faa di Bruno, Gronwall, J6). H21R-12
  checks only the exponent bookkeeping. Ineligible.
- **D-ACTION the scaled-action correction of section 7a (C16).** `beta = (t-e)/rho + O(p^2)` and
  the `O(p^-2)` derivative loss for raw `j`, read from note 184 line 72. Reason: an asymptotic
  expansion and a cited read join (J1, J3). Ineligible. No eligible row uses `j`.
- **D-CONSEQUENCE the consequences for H3 and H4 (C18).** Treating `Pi` as a smooth chart map,
  dropping `D` from `Pi_j`, and replacing the true map by `Pi` with error `p^N`. Reason: these
  inherit D-EXIST, D-GRONWALL, D-INDUCT and D-PERSIST; they are not independent proof steps.
  Ineligible.
- **D-OUT the parts the child does not claim (C19).** The `lambda` component, any iterate of the
  true map, the orders of (2), and `Pi = id + p^3 M` with `Pi_1 = Pi_2 = 0`. Reason: explicitly
  not claimed by this child or consequences of (2) alone. No obligation. Ineligible.
- **D-ROUTE any route through A06, A15, or wave-integral composition (C20).** No eligible row
  uses a definite integral (A06), a symbolic angle (A15), a trigonometric parametrisation, or a
  phase/wave composition. Such a route is excluded. Ineligible.
- **D-FLOAT numerical evidence (C22).** The child uses no float run; every program number is an
  exact integer or fraction. Numerical evidence would be ineligible in any case.

## What this ledger does not do

No row closes a node, and no row is a strict closure. The child's `proved-conditional` verdict
stands: it rests on N1 (D-N1) and N2 (D-N2), and its hand proof (D-JOIN, D-EXIST, D-HADAMARD,
D-GRONWALL, D-PERSIST, D-CHART, D-KEY, D-FIELD, D-SHARP, D-INDUCT, D-ACTION) is not
machine-checked here. The eligible rows are only the finite algebra, order and exponent subset,
recorded so a reviewer can see exactly what is left.

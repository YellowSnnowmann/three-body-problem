# r2-g6c-h61-centred-action-identity: the single centred inner action

Leaf of H61 in [LEAF_B.md](../../LEAF_B.md), kind new-math. It serves H62 to H66 of
[note 185](../notes/185-b-shrinking-band.md), section 2. Program:
[r2-g6c-h61-centred-action-identity.totum.py](r2-g6c-h61-centred-action-identity.totum.py).

**Verdict: proved-conditional.** The statement is true as far as I can tell, with two
corrections of wording (section 6). Every step after four named black boxes is shown, by
hand or by program. The black boxes are J1 to J4 below. Nothing here is a float run.

## Joins made by reading (no program checks these)

- **J1 (prefix).** A safe prefix with `|E+1/2| <= eta p^2` has `r, |s| = O(1)`,
  `H = sqrt(K)/p + O(1)`, `R >= c p^-2`, `|V| = O(p)`, `|b| = O(p^2)`, for small `p`.
  This is the sibling leaf `r2-g6c-h61-prefix-bounds` (program only when this was written;
  its own proof rests on note 89 (3), a named `sorry` there). Not rechecked here.
- **J2 (averaging).** Note 52, sections 2 to 4, applied in its first chart with
  `S = c p^-2`, `eps = S^(-1/2) = p/sqrt(c)`. I read note 52 in this session. I did not
  re-derive its Cauchy estimates (its eq. (1)), its domain ledger, or its `t^3`
  divisibility step. This is the largest black box.
- **J3 (second-order Lie remainder).** `||P G - G - {G, chi}|| <= (K/delta)^2 ||chi||^2 m(G)`
  with two Cauchy losses of `delta/2` each. Same proof as note 52 (1), one more
  derivative. Stated here, not written out.
- **J4 (Poisson weights).** The brackets of note 52 section 1, first chart:
  `{t, f zeta_j} = -eps t^2 e_j`, `{e_k, f zeta_j} = eps t (delta_kj - e_k e_j)`,
  `B = eps^2 (|zeta|^2/2 - t)`, position components commute, momenta commute. Here `t`
  of note 52 is `xi` of note 185 and `e` is `N`.
- **J5 (zero mean of a bracket).** If `B` is invariant under the circle action `g_s` and
  `chi` has zero mean, then `A{B,chi} = {B, A chi} = 0`. Proof in section 4, step (a).
  Short, by hand, not by program.
- **J6 (units).** Units, `E = eps + rho B - Psi`, and `L` of note 95 section 1. Read in
  note 95 lines 36 to 60 and note 183 section 1. Not rechecked.
- **J7 (p fixed).** `p = rho sqrt(K)/|L|` is constant along an orbit. The canonical change
  is built for each fixed `p`, so it is a symplectic map of the phase space at that `p`.
  No smoothness of the change in `p` is claimed or needed (the integer `N` jumps).

## Sources

| Source | Status |
|---|---|
| Note 185 section 2 (the statement) | read |
| Note 52 (averaging, `t^3` divisibility, displacements) | read in this session, estimates not re-derived |
| Note 183 section 1 (eq. (1), the order twelve term) | read (first 110 lines) |
| Note 95 section 1 (definitions) | read, lines 1 to 120 |
| Note 89 (3), note 95 section 2 | not reopened. Enter only through J1. |
| Nekhoroshev, Poeschel averaging | not read. Nothing rests on it. Note 52 is self-contained. |

## 1. Statement, in a form that can be checked

Fix positive masses (unequal inner), floor one, units of note 95. For `p` small write
`xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`. Let `Omega` be the compact set of
`(inner Kepler state, N, zeta, xi)` with `xi in [0, 1/c]`, `|zeta| <= C`, inner semimajor
axis `1 + O(p^2)`, `|b| <= C p^2`, plus the usual complex tube around it.

**Claim H61.** There are `p0, b0 > 0` and `C` so that for `0 < p < p0`:

* **(a) Domain.** Every point of a safe prefix with `|E+1/2| <= eta p^2` is in `Omega`.
* **(b) Normal form.** There is a symplectic change `Phi_p`, preserving the vector `L`,
  a composite of `N_p` time-one maps (`N_p` fixed by uniform majorants), such that in the
  new coordinates

      E = -1/(2 I^2) + rho B + U + F,     U free of inner longitude,
      U = -<Psi> + O(p^12 xi^3),          F = O(exp(-b0/p^3) xi^3),

  with any fixed finite number of derivatives on a smaller tube. Here `I` is the new inner
  action, `B = p^2(|zeta|^2/2 - K xi)` in the new coordinates, and `<Psi>` is the inner
  average of `Psi`, evaluated at the new point.
* **(c) Displacements.** The change moves inner entries by `O(p^6 xi^3)`, `N` and `zeta` by
  `O(p^7 xi^4)`, and `xi` by `O(p^7 xi^5)`; the inverse obeys the same bounds on a
  smaller tube.
* **(d) Centring.** With `I_inf = (-2E)^(-1/2)`, `t = (I - I_inf)/p^2` and
  `D(t) = [-1/(2I^2) - E]/p^2`:

      D(t) = t (I + I_inf)/(2 I^2 I_inf^2)             (exact)
      D(t) = -rho B_phys/p^2 + O(p^4 xi^3).

## 2. The sublemmas

| Id | Statement | Status |
|---|---|---|
| A0 | Claim (a). | J1, sibling leaf |
| A1 | Note 52's hypotheses hold in the first chart with `S = c p^-2`, with `b = m(rho B) = O(p^3)`, `d = ||U|| = O(p^6)`, both with a factor `xi^3`. | by hand, section 3 |
| A2 | Note 52 sections 3 and 4 then give `E o P = Hi + rho B + Z + D`, `Z = A U + O(p^9 xi^3)`, `D = O(exp(-b0/p^3) xi^3)`, `L` preserved, total displacement `O(p^6)`. | J2 |
| A3 | Sharpening of A2: `Z = A U + O(p^12 xi^3)`. | by hand, section 4, uses J3, J5 |
| A4 | Claim (c). | by hand, section 5, uses J4 |
| A5 | Claim (d), the identity and the estimate. | shown, section 6; program |

## 3. A1. Hypotheses of note 52 in the first chart

Take `S = c p^-2` where `R >= S` on the prefix by A0. Then `t_52 = S/R = c xi`, so
`xi in [0, 1/c]` is note 52's `t in [0, 1]` after a constant rescaling, and `t = 0` is
allowed. `N = Y/R` is note 52's `e`, and `zeta = V/p = V/(sqrt(c) eps)` is a bounded
rescaling of its `zeta`. The Hamiltonian is `H = Hi + f B + U` with `f = rho` and `U` the
tidal part (note 52 sections 1 and 2; note 95's `E` gives the same with `-Psi` for `U`).

* `H0 = Hi`. Its flow is the Kepler circle action, of period `2 pi` in mean anomaly, on a
  compact family of ellipses that includes the circle (the family `a = 1 + O(p^2)`,
  `|b| = O(p^2)` sits in a fixed compact set). `1/omega` is bounded. This is what note
  52 section 2 requires. Note 52 says the family may include circles.
* `F = rho B` commutes with `Hi`: `B` depends only on outer variables. Its Hamiltonian
  field has size `O(eps^3)` (note 52 section 1), so `b = O(p^3)`, while the function has
  size `O(p^2)`.
* `U = -Psi`, with `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`. For
  `R >= 2 r`, the second-order Taylor remainder of `1/|y|` gives `|Psi| <= C r^2/R^3`
  (the first-order terms cancel because the two offsets are `beta q` and `-alpha q`
  with weights `alpha, beta` multiplied by `beta, alpha`: `alpha beta - beta alpha = 0`; the identity
  `alpha beta^2 + beta alpha^2 = nu` only fixes the constant of the second-order remainder;
  see the sibling leaf prefix-bounds, tidal term). So
  `|Psi| <= C p^6 xi^3`, and note 52 section 1 says the field of `U` is `O(eps^6)` with
  a factor `t^3`. Hence `d = O(p^6)`.
* Complex tube: `Psi` extends analytically as long as `|Y +- q| != 0`, which holds on
  a complex neighbourhood of fixed size since `R >= c p^-2` and `r = O(1)`.

Nothing here uses `|E+1/2| <= eta p^2` except through A0.

## 4. A3. The mean is `-<Psi>` up to `O(p^12 xi^3)`

Note 52 section 3 gives only `Z = A U + O(eps^9)`. Note 185 argues the improvement in a
paragraph. Here is the argument written as an induction.

Write step `k` of note 52 section 3 as follows. The current Hamiltonian is
`Hi + F + Z_k + D_k`, with `F = rho B`. Let `D~_k = D_k - A D_k`, let `chi_k` solve
`{chi_k, Hi} = D~_k` by the formula of note 52 section 2 (`A chi_k = 0`), and let
`P_k` be the time-one map of `chi_k`. The new Hamiltonian is

    Hi + F + (Z_k + A D_k) + R_k,
    R_k = (P-1)(F+Z_k) + (P-1)D_k - int_0^1 (P_v - 1) D~_k dv.             (4.1)

So `Z_{k+1} = Z_k + A D_k` and `D_{k+1} = R_k`. Therefore

    Z_final = A D_1 + A R_1 + A R_2 + ...,        D_1 = U.                 (4.2)

**(a) First-order terms of `R_k` have zero mean.** Expand (4.1) to first order in
`chi_k`: the linear part is `L_k = {F + Z_k, chi_k}` plus the terms in `D_k`, which are
quadratic in the small quantities (they are `{D_k, chi_k} - (1/2){D~_k, chi_k}`, with
`D_k` and `chi_k` both of size `r_k`). Now `F` and `Z_k` commute with `Hi`, so both are
invariant under `g_s`, the circle action of `Hi`. Since `g_s` is symplectic,

    (F ∘ g_s, chi ∘ g_s) -> {F, chi} ∘ g_s = {F ∘ g_s, chi ∘ g_s} = {F, chi ∘ g_s}.

Average over `s`: `A{F, chi_k} = {F, A chi_k} = 0`. The same holds for `Z_k`. So
`A L_k = 0` exactly. This is J5. (A Fourier picture: `F` has no `lambda`-dependence and
the bracket of `F` with a mode `e^{i m lambda} c(y)` is `e^{i m lambda}{F, c}`; the
`m = 0` mode of `chi_k` is zero.)

**(b) What is left is quadratic.** Put `Q_k = R_k - L_k`. By J3 and note 52's first-order
estimate, with a loss `delta_k` split in halves,

    ||Q_k|| <= C [ (b + m(Z_k)) r_k^2/delta_k^2 + r_k^2/delta_k ],            (4.3)

where `b = m(F) = O(p^3)`, `m(Z_k) = O(p^6)`, and `r_k = ||D_k||`. Then
`A R_k = A Q_k`, and `|A Q_k| <= ||Q_k||` (note 52: `A` costs no loss).

**(c) The sum.**

* Step 1: `delta_1 = 1/2`, `r_1 = ||U|| = O(p^6)`. So `||Q_1|| <= C p^12`.
* Step `k >= 2`: `delta_k = 1/(2 N_p)`, which is at least a constant times `p^3`. This needs `N_p <= C p^-3`, so a
  LOWER bound on `mu`: take `b = c0 p^3` exactly (note 52 allows any `b >= m(F)`), so that
  `K M c0 p^3 <= mu <= m p^3`. The program checks only the upper bound `mu <= m p^3`, which gives
  `N_p >= c p^-3` and hence the exponential rate; the lower bound is read off the choice of `b`,
  `N_p = floor(1/(4 mu))` and `mu = O(p^3)` (program, theorem
  `the_number_of_halvings_gives_the_exponent_one_over_p_cubed`). By (a) applied to
  `R_1 = L_1 + Q_1`, `r_2 = ||R_1|| <= ||L_1|| + ||Q_1||`, and `||L_1|| <= C b r_1/delta_1
  = O(p^3 p^6) = O(p^9)`. Note 52 says every step at least halves the norm, so
  `r_k <= r_2 2^(-(k-2))` with `r_2 = O(p^9)`.
  In (4.3), `b r_k^2/delta_k^2 <= C p^3 p^18/p^6 = C p^15` and `r_k^2/delta_k <= C p^18/p^3 = C p^15`.
  The exponents are checked by the program (theorem
  `the_second_order_mean_is_of_order_twelve_or_more`). The sum over `k` of `4^(-(k-2))` is
  at most `4/3` (program).
* `m(Z_k)` stays `O(p^6)` by note 52 section 3 (`||Z|| <= 2 M d`).

So `sum_k |A R_k| <= C p^12 + C p^15`, and by (4.2) `Z_final = A U + O(p^12)`. Every
function here carries the factor `xi^3` by note 52 section 4: brackets of `xi^3`-divisible
functions with analytic functions stay divisible, since the coefficient of `d/dxi`
is `O(xi^2)` (J4 gives `{xi, f zeta} ~ eps xi^2`). So the bound is `O(p^12 xi^3)`.

Last, `A U` is the average of `U = -Psi` over the *starting* coordinates. In the final
coordinates `Z_final` is a function of the new point. The two differ by
`grad(A Psi) . displacement`. By A4, inner displacement is `O(p^6 xi^3)` against an
inner gradient `O(p^6 xi^3)`, and outer displacement `O(p^7 xi^5)` against a scaled outer
gradient `O(p^6 xi^2)`. Both products are `O(p^12 xi^3)`. So `U = -<Psi>(new point) + O(p^12 xi^3)`.

That is claim (b) apart from `F`, which is `D_final` of A2: `||D|| <= C p^6 exp(-c'/p^3) xi^3`,
and `p^6 exp(-c'/p^3) <= exp(-b0/p^3)` for `b0 < c'` and small `p`. The exponent comes from
`2^(-N_p)` with `N_p ~ 1/(4 m p^3)` (program). One caveat: `N_p` depends on `p` through a
floor, so `Phi_p` is not continuous in `p`. J7 says this is harmless.

## 5. A4. The displacements

Section 2 of note 52 (2): the total displacement is at most `2 M d` with `d = O(p^6)`.
That only gives `O(p^6)` for everything. The finer orders use J4.

* **Step 1.** `chi_1 = (1/omega) A[(s - pi) U o g_s]`. `U` does not depend on `zeta`, and
  `g_s` moves only inner variables, so `chi_1` does not depend on `zeta`. It is
  `O(p^6 xi^3)` with a factor `xi^3`. Its field in the inner pair is `O(p^6 xi^3)`:
  this is the inner displacement. Its `N`-component of displacement is zero (positions
  commute). Its `zeta`-component is `{zeta, chi_1} ~ eps xi (d chi_1/d N) = O(p^7 xi^4)`.
  Its `xi`-component is `{xi, chi_1} ~ eps xi^2 (d chi_1/d zeta) = 0`.
* **Steps `k >= 2`.** `chi_k` may depend on `zeta`, but `||chi_k|| <= M r_k` with
  `r_k <= C p^9 2^(-(k-2))` (section 4). Its `xi`-displacement is `eps xi^2 * O(p^9 xi^3)
  = O(p^10 xi^5)`, its `N` and `zeta` displacements are `eps xi * O(p^9 xi^3) = O(p^10 xi^4)`,
  and its inner displacement is `O(p^9 xi^3)`. These sum to a geometric total.
* The orders `eps * eps^6 = eps^7` and `xi^2 * xi^3 = xi^5`, `xi * xi^3 = xi^4` are checked by
  the program. They match note 185 section 2: `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`.
* `Phi_p` as a whole: composition of `N_p` maps of total displacement `O(p^6)`.
  The `xi^3` factor and the finer orders survive a composition because the displacement of
  each outer entry is an explicit multiple of `xi^m`, and the next map evaluates its
  generator at the displaced point (still within a factor `1 + O(p^7)` of `xi`).
* Inverse: same sum on a smaller tube (note 52 section 3, last paragraph).

A caveat. Here `eps = p/sqrt(c)`, so a factor `c^(-7/2)` hides in the constants. Fine.

## 6. A5. Claim (d), and two corrections of wording

**The identity.** Put `I = I_inf + p^2 t`. With `E = -1/(2 I_inf^2)`:

    D = [-1/(2 I^2) + 1/(2 I_inf^2)]/p^2 = (I^2 - I_inf^2)/(2 I^2 I_inf^2 p^2)
      = t (I + I_inf)/(2 I^2 I_inf^2).

The program checks this as an exact equality of rational functions (theorem
`the_centred_coordinate_is_an_exact_energy_difference`).

**The estimate.** By (b), `-1/(2I^2) - E = -(rho B + U + F)`, so
`D = -(rho B_new + U + F)/p^2` (program, theorem `the_defining_energy_relation_...`).
Now:

* `rho B_new - rho B_phys`. `B = p^2(|zeta|^2/2 - K xi)`. By (c), `|zeta| = O(1)`:
  `B_new - B_phys = p^2 [zeta . d zeta - K d xi] = O(p^9 xi^4)`. After dividing by `p^2`
  this is `O(p^7 xi^4)`. This is the only place the outer displacement enters.
* `U/p^2 = O(p^4 xi^3)`: `U = -<Psi> + O(p^12 xi^3)` and `|<Psi>| <= C p^6 xi^3` by the
  tidal bound of section 3. This is the leading error.
* `F/p^2 = O(p^-2 exp(-b0/p^3) xi^3)`, which is `O(p^4 xi^3)` for small `p`.

With `xi <= 1/c`, `p <= 1`, the budget is `(c1 + rho c2/c) p^4 xi^3` (program, theorem
`the_budget_of_the_error_in_D`). So `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`.

**Correction 1 (a stronger line than needed).** Claim (d) needs only `U = O(p^6 xi^3)`,
which is already in note 52's (3). The order twelve (A3) is not used by (d). It is used
if a later leaf wants the `p^12` term of note 183 (1) with exponentially small
remainder. Note 185 states both in one display; they are two statements.
**Moreover**, the order twelve is not in note 52. It is in note 183 (1) (finite order, `O(p^n)`),
and A3 above is the first place it is shown for the exponential remainder.

**Correction 2 (what `<Psi>` means).** In note 185 (1), `<Psi>` is the inner average of
`Psi`, read as a function of the point in the *new* coordinates. If one reads it as the
same average taken at the old point, the two differ by `O(p^12 xi^3)` (end of section 4),
so (b) holds either way. Say which is meant.

**What the lemma does not give.** It does not say `t` is bounded on the prefix.
It says `D(t)` differs from the physical outer energy by `O(p^4 xi^3)`. Boundedness of `t`
follows from `D` through the exact identity, since `(I + I_inf)/(2 I^2 I_inf^2)` is
bounded below, but needs `|E+1/2| <= eta p^2` and `rho B_phys/p^2` bounded: both are in J1.
At a point with `xi` of order one the error `p^4 xi^3` is not smaller than `d` if
`d < p^4`. So the lemma is useful at the remote turn (`xi` small) and in the band
`d >= exp(-a/p^3)` only when `xi^3 <= d p^-4`. This restates note 185's last line of
section 2, and it is a real restriction for H63 and H64. It is not a flaw in the lemma.

## 7. What is shown and what is not

Shown by program: the exact identity; `D = -(rho B + U + F)/p^2`; the error budget; every
exponent count (displacements, first-order bracket of order nine, second-order means of
order 12 and 15); the geometric sum; the bound `mu <= m p^3`; the domain ledger `1/2 + N/(2N) = 1`.

Shown by hand: the hypotheses of note 52 in the first chart (section 3); the induction
(4.1) to (4.3) and its sum (section 4); the displacement orders (section 5).

Not shown (`--sorries` lists four):

1. `prefix_points_lie_in_the_fixed_domain` (J1, sibling leaf).
2. `the_averaging_theorem_of_note_52_in_the_first_chart` (J2): the Cauchy estimates, domain
   margins, `xi^3` extraction, and the compatibility of the family with circles.
3. `the_second_order_lie_series_estimate` (J3).
4. `the_mean_of_the_first_order_bracket_vanishes` (J5): the proof is in section 4(a); the
   program does not carry it.

Not claimed: any smoothness of `Phi_p` in `p`, any bound on the number of revolutions,
anything for `xi` large (`R < c p^-2`).

## 8. What could break it

* If note 52's estimate (1) has a hidden `p`-dependence in `K` or `M`, `N_p` is not
  `~ p^-3` and `F` is not `exp(-b0/p^3)`. Check: `K, M` depend on the compact set only
  (J2), and the set is fixed. I did not re-derive this.
* If the circular inner orbit is not in the family (the Kepler action `g_s` is singular
  in Delaunay variables at `e = 0`), the generator is ill defined. Note 52 says circles
  are included and works with the flow, not with angles. I take that as read.
* The `|b| = O(p^2)` bound needs note 89 (3) in J1.

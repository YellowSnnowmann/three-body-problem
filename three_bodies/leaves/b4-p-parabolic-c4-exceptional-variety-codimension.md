# b4-p-parabolic-c4: the exceptional variety of the gap ladder, re-checked and corrected

Group p-parabolic (node P, node P2, core c3-p2). Kind: computation / audit and correction.
Residuals covered: **p-parabolic-r49** (the averaging identities), **p-parabolic-r50** (the
higher-order identity J-AV-high), **p-parabolic-r51** (the "uniform order" Theorems E/U).
Files: this note and [the program](b4-p-parabolic-c4-exceptional-variety-codimension.chem.py).

**Status: proved-conditional, with one refutation, and one open item closed.** The lemma is a
bundle. Three of its claims are now proved (given named hand joins): through `a_6` the ladder
coefficients **are** the averaged multipole means (`a_4 = C Q_2`, `a_5 = 0`, `a_6 = C kappa_3
Q_3`); the unequal-mass exceptional set is `C_circ ∪ C_ap` (codimension 3) and the equal-mass set
is `{Q_2 = 0}` (codimension 2); `C_ap` has no rational point with `e > 0`; and no datum has
`Q_2 = Q_4 = Q_6 = Q_8 = 0`. The lemma's headline "the ladder coefficients are the averaged
multipole means" as a *general* statement is **false**: at `a_8` a torque boundary term joins the
hexadecapole mean, and there is an exact real section point with `a_4 = … = a_8 = 0`, so no
uniform ladder order `≤ 8` exists. Item 18 of `CORE-c3-p2` — does that point lie in the H16
family? — is **closed: yes** (given the H16 statement). `strict_closed` is **false**: the
phase-mean identity is one named `sorry`, and J-RED, J-ORD and the H16 reading are hand joins.

This leaf supersedes the *status* of `c3-p2-s1-l4-exceptional-variety-codimension` (it edits
nothing; it re-checks and corrects). It closes no parent node. The H dependency is stated as an
interface in section 9 and left to the H fleet.

## 0. Joins by reading, and sources

Read in full this session: `CORE-c3-p2.md`; `c3-p2-s1-l4-exceptional-variety-codimension` (`.md`
and `.chem.py`); `c3-p2-s1-l5-beyond-all-orders-remainder` (`.md`); `c3-p2-s1-l1-critical-energy-
expansion` (`.md`); `r2-g5-p2-first-return-defect-all-orders` (`.md`); `b4-p-parabolic-c5-beyond-
all-orders-corrected` (`.md`, `.chem.py`); `b4-x-integration-p2-equality` (`.md`); `m1o-equal-
mass-octupole-vanishing` (`.md`); `LEAF_B.md`; `CONTINUE.md`; `three_bodies/leaves/
README.md`.

| Source | Status |
| --- | --- |
| `c3-p2-s1-l1-critical-energy-expansion` (energy identity (2.1), the ring, the order table) | **read**; the exact identity and the closed form of `d_4`. |
| `r2-g5-p2-first-return-defect-all-orders` (Prop. 1, 3) | **read**; J-AV lives there. |
| `b4-p-parabolic-c5-beyond-all-orders-corrected` (Lemma 4.2, the phase mean) | **read**; the same content as section 2 here, from the sibling fleet. |
| `b4-x-integration-p2-equality` section 5 (item 18) | **read**; the source for the H16 membership. |
| `c3-p2-s1-l5-beyond-all-orders-remainder` (order table, torque term, the exact point) | **read**. |
| `m1o-equal-mass-octupole-vanishing` (the weights `kappa_l`) | **read**; `kappa_l = beta^(l-1) - (-alpha)^(l-1)`. |
| Silverman, *AEC* X.1.4 (complete 2-descent, full 2-torsion) and VII.3.1 (torsion injects at good odd `p`) | **recalled, not re-read.** Used in section 5 (J-DESC). |
| Kozai, Lidov, Neishtadt, Pila-Wilkie, GMPS, Arnold/Giorgilli (averaging) | **not read.** Named only; nothing here rests on them. |

Hand joins no program checks them:

- **J-PHASE-MEAN (r49, the sharpened residual).** In the first-order tide model (H-MOD) the
  `M0`-mean of the inner-action change vanishes at first order in the tide, by FUBINI (the mean of
  a full-turn phase derivative is zero, the `t`-integral absolutely convergent). A complete hand
  proof is section 2. It replaces l4's un-named J-AV/J-AV3 and l5's H-SEC/H-IBP for the first two
  rungs.
- **J-ORD.** The order table (l5 section 2): a secular `l`-pole reaches `k = 2l`; an oscillatory
  `l`-pole first reaches `k = 2l+3` (radial) or `k = 2l+4` (tangential), then further steps
  `+3, +4, +2`. The program re-checks the enumeration; the step sizes are l5's H-ORD.
- **J-L.** Legendre expansion and the weights `kappa_l` (leaf `m1o-equal-mass-octupole-vanishing`).
- **J-RED.** Section data to reduced coordinates `(e, N)`: a submersion where `e > 0`; at `e = 0`
  the condition `A = 0` is two conditions. Hand proof, section 4.
- **J-DESC.** The two Silverman results above, recalled.
- **J-H16 (item 18).** The H16 family `K` as stated imposes only inner-state bounds (no
  outer-periapse clause), so the exact `a_4 = … = a_8 = 0` point lies in `K`. The H16 text is the
  H fleet's hand proof; the reading is a hand judgment. Section 7.

No float run is used. No outside source was read.

## 1. The statement, made exact

Write `D = S F(0)` and expand at a section on the critical shot (l1): `D = sum_{k>=4} a_k(d)
S^(-k/2)`, `d` the section data. The ladder coefficients `a_k` are the object. The lemma is a
list of claims about them. Some are about the **means** `Q_l(d)` (the orbit averages of
`|q|^l P_l(q.N/|q|)`), which are exact polynomials; the rest are about the **true** `a_k`. The
program separates the two.

The means (all exact, program section 1): with `x = e^2`, `P = Np^2`, `Z = Nn^2 = 1 - P - Y`,
`Y = Ny^2`, and `a = 1`,

    Q_2 = (1/4)(15 P x + 3 Z x - 3 Z - 6 x + 1),
    Q_3 = e Np G,   G = -(5/16)(35 P x + 15 Z x - 15 Z - 24 x + 3),
    Q_4 = (3/64)( ... )   (the polynomial of l4 section 3),

and every even `Q_l` has `x`-degree `l/2`. With the mass shares `alpha = m1/m`, `beta = m2/m`
(`alpha + beta = 1`), `lambda = alpha - beta` and `nu = alpha beta`, the mass weights are `kappa_2
= 1`, `kappa_3 = beta^2 - alpha^2 = -lambda` (zero iff the inner masses are equal; only its
vanishing is used), and `kappa_4 = alpha^3 + beta^3 = 1 - 3 nu >= 1/4` (program; this is m1o's
convention `kappa_l = beta^(l-1) - (-alpha)^(l-1)`).

## 2. The first two rungs are the averaged multipole means (r49, sharpened)

This is the new content. l4 and the first pass of this leaf rested the identification of the
ladder with the means on the un-named normal-form join J-AV/J-AV3 (l1's NF_N). That join is about
the **remainder** (the size of the oscillatory part, on an infinite horizon). For the first two
rungs it is not needed: the **mean** is elementary, and the phase dependence enters only later.

**The exact identity (l1 (2.1)).** With `mu_out = m m3/K`, `E_in` the inner Kepler energy, `W` the
coupling, total energy conservation gives, exactly,

    F(0) = (2/mu_out) [ E_in(inf) - E_in(0) - W(0) ].                                   (2.1)

**The coupling's multipole series (program).** The `l`-th Legendre weight of `W` is `w_l =
sum_i m_i (-beta_i)^l` (`beta_1 = m2/m`, `beta_2 = -m1/m`), clearing to `m^l w_l = m1 (-m2)^l +
m2 m1^l`. It is `m` at `l = 0`, `0` at `l = 1` (the dipole cancels, so the monopole cancels
against `-m/R` in `Phi`), and `mu kappa_l` for `l >= 2` up to the sign of the odd weights
(`w_3/mu = alpha^2 - beta^2 = lambda = -kappa_3`; only whether `kappa_3` vanishes is used below),
with `kappa_2 = 1`, `kappa_4 = 1 - 3 m1 m2 /m^2 >= 1/4`. Hence, exactly,

    <W(0)> = -m3 Phi(S) = -m3 mu sum_{l>=2} kappa_l Q_l S^(-(l+1)),                       (2.2)

a convergent series for `S > R_c = max_i |beta_i| a (1 + ecc)`.

**Lemma (J-PHASE-MEAN; the phase mean is the secular coefficient).** In the first-order tide
model, `<Delta E_in> := <E_in(inf)> - E_in(0)> = 0` to first order in the tide; the true value is
`O(tide^2)`. So the phase mean of the defect is

    <D> = S <F(0)> = (2 K mu/m) sum_l kappa_l Q_l S^(-l) + O(S^-5).                      (2.3)

*Proof.* `dL/dt = -dH/dM = -dW/dM` (the inner energy depends on the action `L` only, the outer
part on `M` not at all), so to first order in the tide `Delta L = -int_0^inf (dW/dM) dt` along
the **frozen** inner Kepler orbit and the monopole parabola. Changing the initial phase `M0`
shifts the argument of `dW/dM` by the same constant: `M(t) = M0 + phi(t)` with `phi` independent
of `M0` at this order. So for each `t`,

    (1/2pi) int dM0 (dW/dM)(M0 + phi(t), Y(t)) = 0

(the mean of a full-turn phase derivative; program:
`the_phase_mean_of_a_derivative_over_a_turn_is_zero`). The `t`-integral converges absolutely
(`|W| <= C R^-3` and `R ~ t^(2/3)` along the parabola), so Fubini applies and `<Delta L> = 0`.
Now `Delta E_in = E_in(L(inf)) - E_in(L(0)) = E_in'(L0) Delta L + (1/2) E_in''(L0) (Delta L)^2
+ …`, with `Delta L = O(tide)`; the linear term has zero mean, and the quadratic term is
`O(tide^2)`. The true `Delta L` differs from the frozen one by `O(tide^2)` (the frozen orbit is
the `O(tide)` perturbation and `dW/dM` is `O(tide)`). So `<Delta E_in> = O(tide^2)`. Averaging
(2.1) and using (2.2) gives (2.3), with `m3 mu/mu_out = K mu/m` (program:
`the_coupling_ratio_is_K_mu_over_m`). QED

**The correction is higher order.** Two multipoles `l, l' >= 2` pair at second order in the tide
to `k = 2(l + l' + 1) >= 10` (program: `the_second_order_in_the_tide_enters_first_at_k_ten`). So
the `O(tide^2)` correction in (2.3) is `O(S^-5)`, and does not touch `k = 4, 6, 8`.

**The first two rungs are the means.** The first oscillatory piece is at `k = 7` (J-ORD), so
`a_4, a_5, a_6` carry no phase dependence (program:
`the_order_table_has_nothing_at_five_and_only_the_quadrupole_at_four`). Hence `a_k = <a_k>` for
`k = 4, 6`, and reading the coefficients off (2.3),

    a_4 = (2 K mu/m) kappa_2 Q_2 = (2 K mu/m) Q_2,   a_5 = 0,   a_6 = (2 K mu/m) kappa_3 Q_3.

This is theorem `the_ladder_coefficients_through_a6_are_the_averaged_multipole_means`. The
residual is the one named model input, not the un-named normal form. **The universal claim "the
ladder coefficients are the means" is false** from `a_8` on (section 7); this section pins only
`a_4, a_5, a_6`.

**What this does not claim.** `a_7` (the radial boundary term) and every later coefficient are
not the means, and nothing here bounds them. The model (H-MOD: rigid inner orbit, outer on the
monopole parabola, first order in the tide) is the hand join; its error is `O(tide^2)`, which is
why the first two rungs are clean.

## 3. The exceptional set through a_6 (proved, given section 2)

**Theorem 3.1 (program).** *`Q_2 = 0` and `G = 0` have no common point of the physical domain
`0 < x < 1`, `P > 0`, `Z >= 0`, `P + Z <= 1`.* Both are linear in `x`; eliminating `x` gives
`R = 60 P Z - 5 P - 6 Z - 3 = 0`, and the cases `Z != 1/3`, `Z = 1/3` are closed by the identities
`15P+3Z-6 = (3Z-1)(3-20P) + R` and `6(10P-1)(1-P-Z) = -QUAD - R` (`QUAD = 60P^2 - 61P + 9`), with
`QUAD > 0` on `[1/10, 3/20]`.

**Theorem 3.2 (program, given section 2).** *Through `a_6`, on the true ladder:*

1. `a_5 = 0` identically.
2. *Unequal inner masses (`kappa_3 != 0`):* `{a_4 = a_5 = a_6 = 0} = {Q_2 = 0} ∩ ({e = 0} ∪
   {Np = 0}) = C_circ ∪ C_ap`, where `C_circ: e = 0, cos^2 i = 1/3` and `C_ap: Np = 0, x =
   (1-3Z)/(6-3Z)`, `0 <= Z <= 1/3`.
3. *Equal inner masses (`kappa_3 = 0`):* `{a_4 = a_5 = a_6 = 0} = {Q_2 = 0}`.

*Proof.* `a_4 = C Q_2` and `a_6 = C kappa_3 Q_3` with `C = 2 K mu/m != 0` (section 2), and `Q_3 =
e Np G`, so `{Q_3 = 0} = {e = 0} ∪ {Np = 0} ∪ {G = 0}`; Theorem 3.1 empties the `G` piece on the
domain; and `Q_2` at `P = 0` is `x(6-3Z) = 1-3Z`. QED

**Remark (a sharpening of l4).** l4's through-`a_6` theorem rested on its J-AV/J-AV3 sorry (a
second sorry carried J-AV-high). Section 2 shows the identification needs only J-PHASE-MEAN (the
first-order phase mean), not J-AV-high; J-AV-high is false (section 7).

## 4. Codimension (J-RED, hand)

In the reduced space `(e, N)` (3-dimensional, `N` a unit vector): `C_circ` and `C_ap` are each
codim 2 (curves). In the section data `(s, A, N, …)`: where `e > 0` the map `(s, A, N) ->
(e, N_frame)` is a submersion (fix `s` and the direction of `A`; scaling `A` moves `e` alone; for
fixed `(s, A)`, `N -> N_frame` is a rotation), so `C_ap` keeps codim 2; at `e = 0` the frame is
undefined and `C_circ` pulls back to `{A = 0, 3(s.N)^2 = |s|^2}`, which is codim 3 (`A = 0` is two
conditions in the plane `s^perp`, the cone is a third). Adding `F(0) = 0` (one more condition)
gives: unequal masses codim **3** (from `C_ap`; `C_circ` gives 4), equal masses codim **2**. So
"codimension at least 3" holds for unequal masses and fails for equal masses — the correction of
`CORE-c3-p2` section 3, item 4. J-RED is a hand argument; the program checks only the algebraic
set equality, not the submersion.

## 5. Rational points of the set through a_6 (exact)

"Rational" means `s, A, N` are rational vectors.

**Theorem 5.1 (program).** *`C_circ` has rational points and a rational family.* Point: `m = 3`,
`a = 1`, `s = (1,1,1)`, `N = (1,0,0)` (`|s|^2 = m a`, `3(s.N)^2 = |s|^2`). Family: `s = sigma
(1, X(t), Y(t))` with `X^2 + Y^2 = 2`.

**Theorem 5.2 (program, given J-DESC).** *`C_ap` has no rational point with `e > 0`.* `s` is
perpendicular to `A`, and `N` is too (the branch `Np = 0`), so `s = sigma N + t(A x N)` with
`sigma, t` rational and `|s|^2 = sigma^2 + X t^2`, `X = |A|^2 = e^2`. On `Np = 0`, `Q_2 = 0` reads
`X(1-6X) t^2 = (2+3X) sigma^2`.

- `sigma != 0`: `X(1-6X)(2+3X)` is a nonzero rational square, `0 < X <= 1/6`; with `X = -x/18`
  this is a point of `E: Y^2 = x(x+3)(x-12)` with `-3 <= x < 0`, `Y != 0`.
- `sigma = 0`: `X = 1/6`, and `|A|^2 = 1/6` is a sum of two rational squares (a rational
  Householder reflection carries `e_2, e_3` to a rational basis of `N^perp`), i.e. `6 r^2 = p^2 +
  q^2` with `r != 0`; squares mod 3 force `3 | p, q`, then `3 | r`: infinite descent. None.

**Theorem 5.3 (program, exact 2-descent).** *`E(Q) = {O, (0,0), (-3,0), (12,0)}`.* Complete
2-descent with roots `0, -3, 12`: of the 256 squarefree pairs `(b_1, b_2)`, exactly four pass the
real test and the local tests mod `2^6, 3^3, 5^2` (an exhaustive search; "none" is an exact proof
of no local point) — the images of the four 2-torsion points. So `|E(Q)/2E(Q)| = 4 = |E(Q)[2]|`,
rank 0. Torsion injects into `E(F_7)` (order 4) and `E(F_11)` (order 8), so it has order 4. The
2-torsion points have `Y = 0`; hence no point with `Y != 0`, and `C_ap` has no rational point with
`e > 0`. The bad primes are `2, 3, 5` (`Delta = 2^8 3^6 5^2`).

So the rational points of `{a_4 = a_5 = a_6 = 0}` with unequal masses are exactly the circular
ones. For equal masses the set is `{Q_2 = 0}`, with rational points for many `e`.

## 6. Theorems E and U: no common zero of the means (exact)

**Theorem E (program).** *No `(x, P, Y)` in `R^3` has `Q_2 = Q_4 = Q_6 = Q_8 = 0`.* Write `Q_2 =
0` as `x DEN = NUM`, `DEN = 12P - 3Y - 3`, `NUM = 2 - 3P - 3Y`. If `DEN != 0` then `x = NUM/DEN`
and `H_l = DEN^(l/2) Q_l(NUM/DEN)` vanish for `l = 4, 6, 8`; two Sylvester identities give
`h_{46}(P)`, `h_{48}(P)` with `s h_{46} + t h_{48} = (P - 1/3)^6`, so `P = 1/3`; then `H_4(1/3, Y)
= c(3Y-1)^2` forces `Y = 1/3`, but then `DEN = 0`. If `DEN = 0` then `NUM = 0` forces `P = Y =
1/3`, where `Q_4 = -(7/48)(15x^2 + 5x + 1)`, whose discriminant `25 - 60 < 0`. QED

**Theorem U (program).** *For unequal masses no reduced datum with `0 <= e < 1` has `Q_2 = Q_3 =
Q_4 = Q_6 = 0`.* By sections 3 and 5, `e = 0` or `Np = 0`. At `e = 0`, `Q_2 = 0` is `Z = 1/3`
where `Q_4 = -7/48`. On `Np = 0`, `Q_2 = 0` gives `x = (1-3Z)/(6-3Z)`, and the numerators of
`Q_4, Q_6` are `f_4 = 98Z^2 - 142Z + 17` and `f_6 = 372Z^3 - 657Z^2 + 264Z - 1`, with `gcd(f_4,
f_6) = 1` (Euclid certificate). QED

These are the "uniform order" statements. They are about the **means** `Q_l`. Their transfer to
the true ladder is exactly what section 7 refutes.

## 7. The correction: a torque term at a_8, an exact counterexample, and item 18

**The order table (program, J-ORD).** At `k = 4` only the secular quadrupole; at `k = 5` nothing;
at `k = 6` only the secular octupole; at `k = 7` only the radial first boundary term of the
quadrupole (l1's `d_7`); at `k = 8` the secular hexadecapole **and** the tangential (torque)
first boundary term of the quadrupole. So `a_4, a_6` are the means, `a_5 = 0` for the true ladder
too, but

    a_8 = C [ kappa_4 Q_4 + (1/nu) * (tangential boundary factor, linear in the outer spin b) ],

which is **not** the mean. This is where J-AV-high fails: l4's `a_8 = C kappa_4 Q_4` leaves out
the torque term.

**The primitive identity (program).** For a circular inner orbit, with `g = Im[e^{2i theta}(N_1 -
i N_2)^2] = (N_1^2 - N_2^2) s_2 - 2 N_1 N_2 c_2` (`c_2 = cos 2theta`, `s_2 = sin 2theta`),

    P_2(q.N) - <P_2> = (3/8) dg/dtheta,

checked as an exact polynomial identity (both sides equal `(3/4)[(N_1^2-N_2^2)c_2 + 2 N_1 N_2
s_2]`). The oscillatory quadrupole is a zero-mean phase primitive: it produces `a_7` (radial) and
the `a_8` torque term.

**Theorem 7.1 (program, conditional on J-ORD).** *The exact point `e = 0`, `cos^2 i = 1/3`,
`h^2 = 49/3456` has `a_4 = a_5 = a_6 = a_7 = a_8 = 0`.* Circular orbit `r = 1`, equal masses
`m_1 = m_2 = 2` (`m = 4`, `nu = 2`, `kappa_4 = 1/4`), `N = (rho, 0, N_3)`, `rho^2 = 2/3`,
`N_3^2 = 1/3`, phase chosen so `a_7 = 0`. Then `Q_2 = 0` (magic angle), `Q_3 = e Np G = 0`
(`e = 0`), and `a_8 = C[ kappa_4 (-7/48) + (3h/(4nu)) rho ]`; with `h^2 = 49/3456` and `rho^2 =
2/3`, `(h rho)^2 = 49/5184`, so `h rho = 7/72` and the bracket is `-7/192 + 7/192 = 0`. The
program checks `h rho = 7/72` and the cancellation in exact fractions.

**Corollary 7.2 (the refutation of J-AV-high, r50).** *No uniform ladder order `<= 8` exists for
the true ladder.* At the point of Theorem 7.1 the true `a_8` is `0`, while the mean part `kappa_4
Q_4 = -7/192` is not zero. So the true `a_8` is not the mean, and the ladder does not end at
`S^-8`. Theorems E and U are about the means and do not contradict this: at the point `Q_2 = 0`
but `Q_4 = -7/48 != 0`, so the point is not a common zero of `Q_2, Q_4, Q_6, Q_8`.

**Item 18 (program; was a sorry, now resolved given the H16 statement).** The point of Theorem
7.1 **does** lie in the H16 family `K`. H16's family `K` requires only: inner Kepler state with
energy negative and bounded away from 0, spin bounded away from 0, `e` a unit vector, `b ⟂ e`
bounded — **no outer-periapse clause**. The point has inner energy `-m/(2a) = -2`, `|s|^2 = m a =
4`, `e = N` a unit vector and `b ⟂ N` with `|b| = h`; `h^2 = 49/3456`, `rho^2 = 2/3` (program:
`the_counterexample_lies_in_the_H16_family`). Its outer Kepler periapse `h^2/(2K) = 49/(6912 K) <
a = 1` sits inside the binary, which H16 as stated does not forbid; the one-sided ladder uses only
`R >= S`. So l4's "the circular magic angle dies at `a_8`" is refuted on the very set c3-p2 is
about. (Read in `b4-x-integration-p2-equality` section 5; the H16 text itself is the H fleet's
hand proof, and the reading of "no periapse clause" is a hand judgment. This is the one place the
correction touches the H interface.)

**What this does not say.** If H16 were *re-read* to impose an outer-periapse condition, the
point would fall outside `K` and a uniform order might survive there; nothing here settles that
alternative reading, which belongs to the H fleet.

## 8. What the program checks, and its sorry

`uv run chemlean three_bodies/leaves/b4-p-parabolic-c4-exceptional-variety-codimension.chem.py`
reports `not finished (25 theorems; resting 3 on sorry)`, exit 0. The shown theorems are exact
rational or symbolic identities: the means `Q_2, Q_3, Q_4` and the `x`-degree of `Q_2..Q_8`; the
weights `kappa_2, kappa_3, kappa_4` and the coupling ratio `m3 mu/mu_out = K mu/m`; the
phase-mean of a full-turn derivative is zero (the discrete FUBINI content); the second order in
the tide enters first at `k = 10`; the order table; the elimination `R` and the empty `{Q_2 =
G = 0}`; the circular rational family; the apsidal reduction to `E`; the rank-0 2-descent and the
point counts; Theorems E and U by Bezout and Euclid certificates; the primitive identity; the
exact counterexample arithmetic; and the item-18 arithmetic.

`uv run chemlean --sorries …` lists exactly **one** sorry:

- `the_first_order_tide_model_gives_the_averaged_coupling_in_the_mean` (**J-PHASE-MEAN**, r49;
  the model input of section 2), with its two dependents `the_ladder_coefficients_through_a6_…`
  and `the_exceptional_set_through_a6_…`.

Item 18 is no longer a sorry (it is now `the_counterexample_lies_in_the_H16_family`). So the
sorries go from two to one, and the one names the sharp elementary residual.

Not run, as instructed: ruff, pytest, `general_theorem.chem.py --sorries`. This file changes no
program of the repository, so the sorry list of `general_theorem.chem.py` is unchanged (sole
sorry `what_is_left_is_open`).

## 9. Status, residuals, and the H interface

| Claim | Status |
| --- | --- |
| Means `Q_2, Q_3, Q_4, Q_6, Q_8` and `Q_3 = e Np G` | proved (program) |
| Multipole weights `kappa_l` and the coupling ratio `K mu/m` | proved (program) |
| Phase mean of a full-turn derivative is zero (discrete FUBINI) | proved (program) |
| Through `a_6` the ladder is the means: `a_4 = C Q_2`, `a_5 = 0`, `a_6 = C kappa_3 Q_3` | proved-conditional (J-PHASE-MEAN, J-ORD; section 2) |
| `{Q_2 = 0, G = 0}` empty on the domain | proved (program) |
| Exceptional set through `a_6` = `C_circ u C_ap` / `{Q_2 = 0}` | proved-conditional (section 2; program) |
| Codimension 3 (unequal) / 2 (equal) in section data | proved-conditional (J-RED, hand) |
| `C_ap` has no rational point with `e > 0` | proved (program; J-DESC recalled) |
| Theorem E: no real `Q_2 = Q_4 = Q_6 = Q_8 = 0` | proved (program) |
| Theorem U: unequal masses, no `Q_2 = Q_3 = Q_4 = Q_6 = 0` | proved (program) |
| Order table: `a_4, a_6` means, `a_5 = 0`, `a_8` has a torque term | proved-conditional (J-ORD; program) |
| The exact point `a_4 = ... = a_8 = 0` | proved-conditional (J-ORD; program) |
| **J-AV-high is false**; no uniform order `<= 8` for the true ladder | **refuted** (Cor. 7.2) |
| Theorems E/U say nothing about the true ladder | proved (Cor. 7.2) |
| **Item 18**: the point lies in the H16 family `K` | proved-conditional (J-H16 reading; program) |
| **J-PHASE-MEAN** (r49) | **one named sorry** |

**Residuals.** `p-parabolic-r49` is the phase-mean identity J-PHASE-MEAN. It is now a single,
sharply stated elementary lemma (section 2), with a complete hand proof; the program keeps it as
one sorry because it is a model/analytic step, not exact algebra. It replaces l4's un-named
J-AV/J-AV3 and is the same content as l1's NF_N and l5's H-SEC/H-IBP — but only for the first two
rungs, where the remainder's size is irrelevant. `p-parabolic-r50` (J-AV-high) is **refuted** at
`k = 8`: the true `a_8` carries a torque term, and there is an exact point with `a_4 = … = a_8 =
0`. `p-parabolic-r51` (Theorems E/U) is proved **about the means**, with the refuted uniform-order
claim removed: the theorems stand, but they do not transfer to the true ladder.

**H interface.** Everything here is about section data and the ladder coefficients. The set
`Sigma` on which c3-p2 uses the ladder is defined inside the compact H16 family (note 16, a hand
proof under review). This leaf supplies the algebraic exceptional set and the order table for the
ladder, and (item 18) reads the H16 statement to place the counterexample in `K`. H16 itself, and
any periapse clause its authors intended, remain the H fleet's; no H result is used or claimed
here.

**What is left, most useful first.**

1. **J-PHASE-MEAN (r49).** The first-order phase-mean identity. A hand proof is section 2; the
   remaining work is to make it a chemlean proof (or to fold it into the shared NF_N/H-SEC leaf),
   which would make the through-`a_6` identification unconditional.
2. **The next rung.** Push the circular magic-angle family to `k = 9, 10` (l5's next leaf): the
   radial octupole boundary term and the `v`-corrected radial quadrupole term. If they vanish too,
   the search for a point of `V_inf` begins.
3. **Item 18 alternative reading.** If H16 is meant to require the comparison family's outer
   periapse outside the binary, the counterexample is off `K` and a uniform order may survive
   there. The H fleet decides.

No node is closed. `strict_closed` is false: J-PHASE-MEAN is a named sorry, and J-RED, J-ORD and
the H16 reading are hand joins.

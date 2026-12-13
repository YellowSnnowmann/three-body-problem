# b4-s1-excursions-next-order-and-regress

Serves node S1 of `LEAF_B.md`; covers residual IDs **s1-excursions-r12** (the next-order
coefficient of `J`) and **s1-excursions-r13** (no finite order of the same expansion closes
the band). It attacks the lemma as given, not an easier nearby statement.

**Status: part B (the regress, r13) is proved; part A (the next-order coefficient, r12) is
reduced.** Part A exhibits `B5` as five explicit terms and reduces the remainder `|R5| <= C
S^-3` to two named inputs, but the exact octupole Kepler mean and the general-mass remainder
constant are named sorries. No claim here is joined into `general_theorem.chem.py`. Hand joins
are listed in section 0; the three named sorries are in section 9. Program:
`b4-s1-excursions-next-order-and-regress.chem.py`. `uv run chemlean` on it says: **ok, 14
theorems, resting 3 on sorry and 3 on assumptions**; `--sorries` lists the three, named in
section 9. No float run was made; every number below is exact.

## 0. Joins by reading, and sources

Sources (what was actually read):

- `notes/87-b-grazing.md`: **read in full** (sections 1 to 10). I use: the polynomial `P`, `J`,
  `B` and the error `|J-B| <= 10^6 S^(-5/2)` (eq 4), the estimates `|1/R-P| <= 216/S^2`,
  `|N-N0-wD| <= 1000/S`, `|Lambda-1| <= 26/S`, and the exact arithmetic of section 6. I did not
  redo its proofs.
- `notes/18-b-kepler-mean.md`: **read** (sections 1 to 5). I use only the radial clock
  `dt/R^2 = dw/Lambda`, the primitive identity `DP = (1-h)(qq-M)`, and the bound `|J-J(0)| <=
  K nu A^2/S^3 (14400 b + 43000 z)`. The Kepler-mean tensors `M`, `M2`, `M4` are from the m1o
  leaf, not re-derived here.
- `leaves/m1o-equal-mass-octupole-vanishing.md`: **read**. I use the octupole weight `kappa_3 =
  -lambda` and its parity, that at equal masses every odd multipole vanishes while `kappa_4 =
  1-3 nu` stays, and that the next even term is the hexadecapole at `S^(-7/2)`.
- `leaves/s1-tidal-force-and-potential-bounds-general.md`: **read**. I use the general-mass
  constants `C1..C5` and the octupole form `|T-T0-(m3 delta/2)D^2F(Y)[q,q]| <= C2' r^3/R^5`,
  `delta = l2-l1 = -lambda`.
- `leaves/s1-averaging-remainder-many-revolutions.md`: **read**. I use its Theorem
  (`|Delta s - A| <= C S^(-5/2)`, general masses, under (K),(R),(V),(I)) as the leading
  averaging estimate, one order below what `R5` needs.
- `leaves/s1-far-gaps-and-pair-identity.md`: **read**. The apsidal factorisation `J =
  kappa (p-d)(2-(p+d)/a)` and the corrected threshold `d <= a`.
- `leaves/s1-degenerate-torque-and-high-eccentricity.md`: **read in full**. Its section 5 item
  (a) is exactly the statement reduced here; its part 2 is the regress proved here.
- `notes/183`, `notes/184` (polar band): **not read.** The polar case belongs to subtree H; this
  leaf touches it only through the exact interface of section 8. Nothing here rests on them.

Hand joins (no program checks them):

- **J1.** The tide on the inner relative vector is the outer field at the two offsets
  `-l2 q`, `l1 q`, so `T = m3[F(Y-l2 q) - F(Y+l1 q)]` and the multipole weights are `kappa_l`
  (from the m1o leaf). The pair's own force is central, so `s' = q x T`.
- **J2.** The radial clock: `w = v0 - v` is strictly increasing, `dt/R^2 = dw/Lambda`,
  `Lambda = 1 - |h|^2/R - R^2 N.U`, `|Lambda-1| <= 26/S` (note 87 section 2). Used throughout.
- **J3.** The Kepler mean of the degree-three tide is a bounded polynomial in `e0` and the unit
  vectors (m1o sections 3 and 6). Its exact value is a named sorry (section 9).
- **J4.** `J0(d) = |s0|^2 - kappa d (2-d/a0)` is the only place the floor `d` enters `B`, so
  `min_w B_k = J0(d) + m_k` with `m_k` independent of `d` (section 5). The flow itself is
  independent of `d` (note 87 section 1 continues the motion "even past a violation of the
  floor"), so this is definitional. Read from note 87 eq (1).

## 1. Setting and notation

Normalised units `G = 1`, total mass 1, lengths in the initial inner semimajor axis `a0 = 1`.
Let `kappa` be the inner mass fraction and `mu = 1-kappa` the outer. Write `q, u` for the inner
relative displacement and velocity, `s = q x u` (inner spin), `Y, V` for the far body relative
to the pair centre, `r = |q|`, `R = |Y|`, `N = Y/R`, `h = Y x V`, `v = R'`, and the radial
clock `w = v0 - v`. Note 87's objects:

    P(w) = 1/S - v0 w + w^2/2,          (approximate 1/R)
    J    = |s|^2 - kappa d (2 - d/a),   (clearance quantity)
    B(w) = J0 + 15 mu |s0| e0^2 int_0^w P(z) (F + z F1) dz,   J0 = |s0|^2 - kappa d (2-d/a0).

The fixed initial axes are `i = b0/e0`, `j = (s0/|s0|) x i` with `b0 = u0 x s0/kappa - q0/r0`
the eccentricity vector. Put `D = h0 x N0`, `X = N0.i`, `Y1 = N0.j`, `F = X Y1`,
`F1 = (D.i) Y1 + X (D.j)`. The admitted set is note 87's: `kappa >= 1/4`, `1/10 <= e0 <= 9/10`,
`a0 = 1`, `|h0| <= 4`, `S >= 10^12`, `2000/S^2 <= v0 <= 2/sqrt(S)`, `0 < d <= .95`.

## 2. The lemma, split

The lemma has two independent halves.

- **(A, r12) Next order.** For `S >= S0(masses, admitted set)`,
  `J(w) = B(w) + S^(-5/2) B5(w) + R5(w)`, `|R5| <= C S^-3`, with `B5` explicit in
  `(kappa, lambda, q, u, N0, h0, x)`, collecting the octupole, the `w^2` bending of `N`, the
  change of `1/R`, the outer-path feedback, and the averaging remainders.
- **(B, r13) Regress.** For every finite `k`, `min_w B_k` is continuous and strictly decreasing
  in the floor `d`; hence the undecided set is a nonempty band at every order (section 5).

The output policy — only `clear`, `hit`, `undecided` from finite order; never infer true
equality from `min B_k = 0` — is part (C), proved in section 6.

## 3. The radial clock and the two corrections to `1/R`

Note 87 section 2 gives `w' = Lambda/R^2`, so `dt/R^2 = dw/Lambda`. Section 4 gives

    d(1/R)/dw = -(v0 - w)/Lambda,      dN/dw = (h x N)/Lambda.

Write `1/R = P(w) + rho(w)`. Since `P` solves `dP/dw = -(v0-w)` with `P(0) = 1/S`,
integrating the difference gives the exact identity

    rho(w) = int_0^w (v0-z) (Lambda(z)-1)/Lambda(z) dz.

Because `Lambda-1 = -|h|^2/R - R^2 N.U = -|h0|^2 P(w) + O(S^-2)` (the term `R^2 N.U` is
`O(r^2/R^2) = O(S^-2)`, using `|U| <= C3 r^2/R^4`), the leading part of `rho` is

    rho(w) = -|h0|^2 int_0^w (v0-z) P(z) dz + O(S^-3),      (3.1)

a polynomial integral. Its order: `v0 ~ S^(-1/2)`, `P ~ S^-1`, `int dz ~ S^(-1/2)`, so
`rho = O(S^-2)`, agreeing with `|1/R-P| <= 216/S^2`. In the same way
`1/Lambda = 1 + |h0|^2 P(w) + O(S^-2)`, so the `B`-integrand weight is

    1/R^3 dt = P dw / Lambda = P (1 + |h0|^2 P) dw + O(S^-2) dw,
                                 1/Lambda correction = |h0|^2 P^2 dw + O(S^-3) dw.   (3.2)

The program checks the three antiderivatives `int P`, `int P z`, `int P z^2` and the two
`int P^2`, `int z P^2`, and the derivative identities (3.1), (3.2)
(`the_P_antiderivatives`, `the_P_squared_antiderivatives`, `the_one_over_R_correction`,
`the_one_over_Lambda_correction`).

## 4. Part A: the next-order coefficient `B5` (r12)

### 4.1 The five terms

Start from the derivation of `B`: the leading change of `J-J0` is
`15 mu |s0| e0^2 int (N.i)(N.j) R^-3 dt` (note 87 section 3). Keep one order further by expanding
each factor to the needed order and using (3.1), (3.2):

    (N.i)(N.j) = F + w F1 + w^2 (F2 + F_fb/2) + O(S^-3),                            (4.1)
    R^-3 dt    = (P + rho)(1 + |h0|^2 P) dw + O(S^-3) dw,
    with  F2 = (D.i)(D.j),   E = h0 x D,   F_fb = (E.i) Y1 + X (E.j).

The `w^2` term of (4.1) is the **`w^2` bending of `N`** (`F2`) and the **outer-path feedback**
(`F_fb`), the second term `(w^2/2)E` of the rotation `N = N0 + wD + (w^2/2)E + O(S^-3)`. The
program checks (4.1) on rational frames and the vanishing of `F2` on an aligned sample
(`the_direction_bending_coefficients`, `the_feedback_vanishes_when_the_bending_axis_is_aligned`).

Collecting the terms of order `S^(-5/2)` with the common prefactor `Pi = 15 mu |s0| e0^2`, and
adding the octupole (the `R^-4` multipole of the tide),

    B5(w) = T_bend(w) + T_fb(w) + T_rho(w) + T_Lam(w) + T_oct(w),                    (4.2)

    T_bend(w) = Pi F2 int_0^w P(z) z^2 dz,                                          (w^2 bending)
    T_fb(w)   = Pi (F_fb/2) int_0^w P(z) z^2 dz,                                    (outer-path feedback)
    T_rho(w)  = Pi int_0^w rho(z) (F + z F1) dz,   rho as in (3.1),                 (change of 1/R)
    T_Lam(w)  = Pi |h0|^2 int_0^w P(z)^2 (F + z F1) dz,                             (1/Lambda correction)
    T_oct(w)  = Pi kappa_3 int_0^w P(z)^2 G3(z) dz,  kappa_3 = -lambda,             (octupole)

where `G3` is the Kepler mean of the degree-three tide (join J3). The first four are explicit
polynomial integrals in `(S, v0, w, h2, F, F1, F2, F_fb)`; the fifth is explicit up to the mean
`G3`. The program checks the power `S^(-5/2)` of every term by the substitution
`w = c y`, `v0 = u y`, `S = y^-2` (`every_next_order_term_is_of_order_S_to_the_minus_five_halves`)
and the sign/parity of the octupole weight (`the_octupole_weight_is_...`, section 8).

Order check. `int_0^w P z^2 dz = w^3/(3S) - v0 w^4/4 + w^5/10 = y^5 (c^3/3 - u c^4/4 + c^5/10)`,
so `T_bend, T_fb = O(y^5)`. Likewise `rho = O(y^4)` gives `T_rho = O(y^5)`,
`|h0|^2 P^2 = O(y^4)` gives `T_Lam = O(y^5)`, and `P^2 dw` gives `T_oct = O(y^5)`. The
leading `B-J0 = O(y^3) = O(S^(-3/2))`; so `B5` sits one half-power below `B`, exactly as the
lemma asks. No term of (4.2) is smaller than `y^5`.

### 4.2 The remainder `R5`

`R5` collects the discarded orders. Its sources, each `O(S^-3)` or smaller:

1. `|Delta s|^2` in `|s|^2 = |s0|^2 + 2 s0.Delta s + |Delta s|^2`, since
   `|Delta s| <= C S^(-3/2)` (note 87 section 3).
2. the `M -> M0` replacement error, note 87 section 3 (`~ 8*10^4 S^(-3/2) * 8 S^(-3/2)`).
3. the `O(S^-3)` part of the energy correction to `-kappa d^2/a` (note 87 eq (3):
   `|eps-eps0| <= 7300/S^3`).
4. the `O(y^3)` remainder of the direction expansion (4.1) and the `O(S^-2)` parts of `rho`,
   `1/Lambda`.
5. the averaging remainder of the oscillatory primitive `q q^T - M` over one excursion
   (note 87 section 3; general masses in `s1-averaging-remainder-many-revolutions`).

Items 1 to 4 are finite products of the note 87 constants and are explicitly bounded; item 5,
at the next order, is the named input `the_averaging_remainder_is_of_order_S_to_the_minus_three`
(section 9). With it, `|R5| <= C S^-3` for a constant `C` depending only on the admitted masses
and the range. This is the precise content of item (a) of the s1-degenerate statement, reduced
from "redo note 87 one order further" to the two named inputs `G3` and the averaging remainder.

## 5. Part B: the regress (r13), proved

Fix admitted launch data except the floor `d`. Let `B_k` be the order-`k` truncation of `J`
in half-powers of `S`, with uniform remainder `C_k S^(-(k+1)/2)` on the admitted set.

**Lemma (regress).** Write `C_k(w) = B_k(w) - J0(d)`. Then

1. `C_k` is independent of `d`;
2. `min_{0<=w<=W} B_k = J0(d) + m_k`, where `m_k = min_w C_k` is independent of `d`;
3. `d/dd min_w B_k = 2 kappa d / a0 - 2 kappa < 0` for `d < a0`.

*Proof.* (1) In note 87 eq (1) the only dependence of `B` on `d` is the additive term
`J0(d) = |s0|^2 - kappa d (2-d/a0)`. The integral `15 mu |s0| e0^2 int P(z)(F+zF1)dz` carries
no `d`: `P`, `F`, `F1`, `mu`, `|s0|`, `e0`, `v0` are launch data. Every truncated term of `B5`
in (4.2) is likewise a `d`-free integral. So `B_k`'s `d`-dependence is exactly the `d`-part of
`J0`, i.e. `-2 kappa d + kappa d^2/a0`, a polynomial in `d` (join J4).
(2) `J0(d)` does not depend on `w`, so it factors out of the minimum: `min_w (J0 + C_k) =
J0 + min_w C_k`. Set `m_k = min_w C_k`.
(3) Differentiate the quadratic `J0(d) = (kappa/a0) d^2 - 2 kappa d + |s0|^2`:
`dJ0/dd = 2 kappa d/a0 - 2 kappa = -2 kappa (1 - d/a0)` (checked in the program,
`the_launch_margin_is_strictly_decreasing_in_the_floor`). On the admitted range `d <= .95 < a0 =
1` and `kappa >= 1/4`, this is `<= -2 kappa (1/20) = -kappa/10 < 0`. QED.

**Corollary (nonempty band at every `k`).** `d -> min_w B_k(d)` is continuous (a polynomial)
and strictly decreasing on `(0, a0)`. Hence it has at most one zero `d*`. If the admitted
`d`-interval carries an order-`k` verdict `clear` at some `d1` (`min B_k(d1) > C_k
S^(-(k+1)/2)`) and `hit` at some `d2 > d1` (`min B_k(d2) < -C_k S^(-(k+1)/2)`), then by the
intermediate value there is `d*` in `(d1,d2)` with `min B_k(d*) = 0`, and the undecided set
`{|min B_k| <= C_k S^(-(k+1)/2)}` contains the interval around `d*` of width at least
`2 C_k S^(-(k+1)/2) / |dJ0/dd| >= 2 C_k S^(-(k+1)/2) / (2 kappa) = (C_k/kappa)
S^(-(k+1)/2)`. So the band is nonempty and of width `Theta(S^(-(k+1)/2))`. The regress is
uniform in `k`: adding `B_{k+1}` shifts `m_k` by a bounded amount but keeps `C_{k+1}` `d`-free,
so the crossing cannot be removed at any finite order. The arithmetic is checked on a rational
instance (`a_finite_order_leaves_a_nonempty_undecided_band`).

No finite order of this expansion decides every admitted launch. The most the method gives is
the three-valued verdict of section 6. This is exactly residual r13.

## 6. Part C: the three-valued output, and no equality from `min B_k = 0`

The finite test is: if `min_w B_k > C_k S^(-(k+1)/2)` output **clear**; if `min_w B_k < -C_k
S^(-(k+1)/2)` output **hit**; otherwise output **undecided**. Soundness (note 87 eq (4)):
`|J - B| <= C_k S^(-(k+1)/2)` on the excursion, so a `clear` verdict means every gap along the
trip exceeds `d`, and a `hit` verdict means a strict breach.

**At `min B_k = 0` the output is undecided, never equality.** `|0| <= C_k S^(-(k+1)/2)`, so the
test cannot return `clear` or `hit`. The true value is `min J = S^(-5/2) B5 + R5 + ...`, which is
`S^(-5/2) B5` plus a bounded remainder; its sign is decided by `B5`, a nonzero function of the
launch in general. So `min B_k = 0` carries no information about `min J = 0`, and the flow's true
equality is never inferred from the truncation. This is checked as a soundness statement
(`the_truncation_is_never_the_flow_value`). Exact equality `min_t J = 0` on rational data
(residual r14) is **not** claimed here.

## 7. Ranges

- **Equal inner masses (`lambda = 0`).** `kappa_3 = 0`, so `T_oct = 0`; every odd multipole
  vanishes and the next even one is the hexadecapole at `S^(-7/2)`, inside `R5` (m1o). `B5`
  is then `T_bend + T_fb + T_rho + T_Lam`, all mass-even and generally nonzero: the octupole is
  not needed to make `B5 != 0`, and the regress (section 5) holds unchanged, since it uses only
  the `d`-dependence of `J0`.
- **Circular and near-circular (`e0 -> 0`).** Note 87 divides by `e` in its apse-rotation bound
  and assumes `e0 >= 1/10`; its torque amplitude is `e0^2`, so both `B` and `B5` shrink as
  `e0 -> 0`. The regress argument (section 5) is independent of `e`, so it still holds; only the
  order estimates of `R5` need `e0` bounded below, which is a range condition on the admitted
  set. Not extended here.
- **High eccentricity (`e0 -> 1`).** Note 87 stops at `e0 <= 9/10`; its "one passage through
  `r = p` per interval of length 1000" needs `|s| > .2`, failing as `e0 -> 1`. Again the regress
  is `e`-independent; only `R5` needs the `e0` range. Not extended here.
- **Polar band (owned by H).** On special orientations `F = F1 = 0` can hold (the polar example
  of `s1-degenerate` section 4), so `T_rho` and `T_Lam` shrink to their `F2`, `F_fb` parts.
  Subtree H owns the polar geometry; this leaf uses **no** H-specific estimate. The exact
  interface is: the polar launch enters only through the bounded angular functions `F, F1, F2,
  F_fb` and the mean `G3`, all defined for every orientation. Whether H closes the polar band is
  its own obligation; nothing here depends on the outcome, and the regress (section 5) does not
  need the band at all.

The regress is therefore uniform over the equal-mass, circular, high-eccentricity and polar
cases; the next-order remainder `R5` is the only place the range hypotheses `e0 in [1/10,9/10]`,
`|h0| <= 4` are used, exactly as in note 87.

## 8. Odd-multipole parity (m1o, re-derived)

The offset weights `kappa_l = beta^(l-1) - (-alpha)^(l-1)` (`beta = 1-alpha`) give `kappa_2 = 1`,
`kappa_3 = -lambda`, `kappa_4 = al^3 + be^3 = 1-3 nu` (`lambda = al - be`). Swapping the inner
masses sends `alpha -> 1-alpha` and, for every `l = 2..11`, `kappa_l -> -kappa_l` for odd `l`
and `kappa_l` for even `l`. Hence `B5(lambda) - B5(-lambda) = 2 lambda T_oct`: the octupole is
the **only** mass-odd term of `B5`, and it decides the odd part of `min B_k`. It does not decide
the whole sign (the mass-even `T_bend, T_fb, T_rho, T_Lam` remain). Checked in
`the_octupole_weight_is_the_negative_mass_asymmetry_and_is_mass_odd`.

## 9. Named sorries (as listed by `--sorries`)

1. `the_octupole_kepler_mean_coefficient` — the exact coefficient `G3`, the Kepler mean of the
   degree-three tide (join J3). Its order and parity are shown; its value is not derived here.
2. `the_direction_expansion_with_its_remainder` — the direction expansion
   `N = N0 + w D + (w^2/2) E + O(S^-3)` from `dN/dw = (h x N)/Lambda`, with its `O(S^-3)`
   remainder. Only the `w^2` product coefficient is checked.
3. `the_averaging_remainder_is_of_order_S_to_the_minus_three` — `|R5| <= C S^-3` at the next
   order, general masses (note 87 section 3; `s1-averaging-remainder-many-revolutions` gives the
   leading `C S^-5/2`).

## 10. Verdict

- **r12 (next order): reduced.** `B5` is exhibited as five explicit terms — the `w^2` bending of
  `N`, the outer-path feedback, the change of `1/R`, the `1/Lambda` correction, and the octupole
  — each of order exactly `S^(-5/2)`, and `|R5| <= C S^-3` is reduced to the two named inputs
  `G3` and the general-mass averaging remainder. The four non-octupole terms are closed-form
  polynomial integrals; the octupole is explicit up to its Kepler mean.
- **r13 (regress): proved.** `min_w B_k = J0(d) + m_k` is continuous and strictly decreasing in
  `d`; every finite order leaves a nonempty undecided band of width `Theta(S^(-(k+1)/2))`. No
  finite order of the same expansion decides every admitted launch.
- **part C: proved.** The output is three-valued; `min B_k = 0` never yields `clear`, `hit`, or
  the flow's true equality.
- **Not closed strictly.** Three named sorries remain (section 9); the octupole mean and the
  general-mass next-order remainder are the only open *analytic* inputs, and the regress has no
  open input beyond join J4. `strict_closed = false`.

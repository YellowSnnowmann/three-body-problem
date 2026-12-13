# b4-s1-excursions-b4-cert-finite-order-regress: the finite-order regress and the S^-5/2 coefficient

Node S1 of [`LEAF_B.md`](../../LEAF_B.md); residual IDs **s1-excursions-r12** (the next-order
coefficient `B5` of the clearance quantity `J`) and **s1-excursions-r13** (no finite order of
the expansion decides the grazing band). Group `s1-excursions`, Strategy C (finite-order
certificates and the excursion boundary handoff). Kind: computation, tractability 2/5.

Program: [`b4-s1-excursions-b4-cert-finite-order-regress.chem.py`](b4-s1-excursions-b4-cert-finite-order-regress.chem.py)
(24 theorems, **no `sorry`**; 7 rest on their `given` hypotheses).

This leaf **supersedes** the r12/r13 part of `b4-s1-excursions-next-order-and-regress.md` and
corrects three points of it (section 7). The old leaf is not edited.

**Status: proved-conditional.** Both halves of the lemma are proved, each modulo the reading
joins listed in section 0:
- **r13 (regress): proved.** `min_w B_k` is continuous and strictly decreasing in the floor `d`
  for every finite order `k`, and the undecided band is non-empty **in every admitted type**,
  with the crossing floor located explicitly at `d* = 1 - e0 + O(S^-3/2)` (section 4). One
  definitional join (R-a).
- **r12 (next order): proved, modulo the note 87 estimates.** `B5` is now **fully explicit**:
  the octupole's Kepler mean `G3` is computed as an explicit polynomial in the launch data
  (section 5.3), discharging the `sorry` `the_octupole_kepler_mean_coefficient`; and
  `|R5| <= C S^-3` is bounded with explicit constants from note 87's own section 2/3/4
  estimates (section 5.5). Two more reading joins (J-87-2, J-87-3).

No claim is joined into `general_theorem.chem.py`, and no node is closed. `strict_closed = false`
because of the reading joins. No theorem is weakened, no case is dropped, and no float is used
as proof.

## 0. Joins by reading, and sources

Sources, with what was actually read:

- `three_bodies/notes/87-b-grazing.md`: **read in full** (sections 1 to 10). Used: the range and
  the objects `P`, `J`, `B`, `J0` of eq (1); the verdict (2); the estimates of section 2
  (`w' = Lambda/R^2`, `Lambda = 1-|h|^2/R-R^2 N.U`, `|Lambda-1| <= 26/S`, `0 <= w <= 4/S^1/2`,
  `|V| <= 3/S^1/2`, the field bounds `|U| <= 60/R^4`, `|T - mu(3NN^T-Id)q/R^3| <= 300/R^4`);
  section 3 (the torque averaging, the mean `(5/2)|s0| e0^2 (N.i)(N.j)`, the error family
  `10^6/S^3`); section 4 (`d(1/R)/dw = -(v0-w)/Lambda`, `dN/dw = (h x N)/Lambda`,
  `|1/R-P| <= 216/S^2`, `|N-N0-wD| <= 1000/S`, `|h-h0| <= 480 S^-3/2`, the `30000 S^-5/2`
  product bound); eq (3) (`|eps-eps0| <= 7300/S^3`); eq (4) (`|J-B| <= 10^6 S^-5/2`). Its
  proofs are not redone.
- `three_bodies/notes/18-b-kepler-mean.md`: **read** (sections 1 to 5). Used only as the
  mechanism for the averaging: the primitive `W1` with `W1' = q q^T - M` and the
  integration-by-parts structure. No constant is taken from it.
- `three_bodies/leaves/m1o-equal-mass-octupole-vanishing.md`: **read** (sections 0 to 8). Used:
  the multipole weights `kappa_l = beta^(l-1) - (-alpha)^(l-1)`, `kappa_2 = 1`, `kappa_3 = -lambda`,
  `kappa_4 = 1-3nu`; the degree-`l` torque `s'_l = 3 mu kappa_l (dc_l/du) q x N / R^(l+1)`;
  the Kepler-mean tensor `M3 = 5 b^3 - (15/4) b M2`; the moment values `<x>`, `<x^2>`, `<xy^2>`
  (section 3). Its own sample checks are not redone.
- `three_bodies/leaves/s1-degenerate-torque-and-high-eccentricity.md`: **read in full.** Its
  section 2 is the regress restated and its section 5 item (a) is the statement settled here;
  its section 3 (`O(S^-5/2)`) is confirmed by the half-power ladder of section 5.4.
- `three_bodies/leaves/b4-s1-excursions-next-order-and-regress.md`: **read in full** (the leaf
  superseded), plus `s1-averaging-remainder-many-revolutions.md` and
  `s1-tidal-force-and-potential-bounds-general.md` (headers and the results used).
- `three_bodies/notes/183`, `notes/184` (polar band): **not read.** The polar geometry belongs
  to subtree H; this leaf touches it only through the bounded angular functions `F, F1, F2, Ffb`
  and `G3`, defined for every orientation. Nothing here rests on those notes.
- No outside paper is used. The Legendre expansion, the Kepler mean and the Wallis averages
  appear through the m1o leaf, where they are marked recalled, not read.

Hand joins (no program checks them):

- **R-a (definitional engine).** The physical trajectory of the excursion is fixed by the launch
  data; the floor `d` is only the threshold tested. Note 87 section 1 says "for the calculation
  continue under Newton's law even past a violation of the floor". Hence `|s(t)|` and the
  instantaneous inner semimajor axis `a(t)` do not depend on `d`. This is the only join the
  regress needs, and it is a reading of the problem's own definition.
- **J-87-2 (exterior bounds).** `|1/R-P| <= 216/S^2`, `|N-N0-wD| <= 1000/S`, `|Lambda-1| <= 26/S`,
  `0 <= w <= W <= 4/S^1/2`, `|h-h0| <= 480 S^-3/2`, `|V| <= 3/S^1/2` (note 87 sections 2, 4).
- **J-87-3 (averaging).** The errors of section 3 of note 87 — the `M -> M0` replacement
  (`8*10^4 S^-3/2` times `8 S^-3/2`), the `W1` integration-by-parts endpoint (`480/S^3`) and the
  last remainder (`24*10^5 S^-9/2`) — together cost **at most `10^6/S^3` before the factor `6 mu`**;
  and `|Delta s| <= 384 S^-3/2`, `|eps-eps0| <= 7300/S^3` (note 87 eq (3)). Read from note 87
  section 3.
- **J-87-4 (leading term and window).** Note 87 eq (1) defines `B`; its mean is
  `6 mu (5/2)|s0| e0^2 int (N.i)(N.j)/R^3 dt`, and the window endpoint error is below
  `10^4 S^-5/2` (note 87 sections 3, 4).
- **A-a (multipole tide).** The tide on the inner relative vector is the outer field at the two
  offsets from the inner centre of mass, with weights `kappa_l`; the pair's own force is central,
  so `s' = q x T` (m1o).
- **A-c (direction flow).** `dN/dw = (h x N)/Lambda` (note 87 section 4).
- **K2 (Kepler mean).** The Kepler time mean of a function of the instantaneous orbit is the
  mean over the eccentric anomaly with weight `1 - e cos E` (m1o join 4; textbook, recalled).
  This is a definition of the mean, used in section 5.3.

## 1. Setting and notation

Normalised units `G = 1`, total mass 1, lengths in the initial inner semimajor axis `a0 = 1`.
`kappa` is the inner mass fraction and `mu = 1-kappa` the outer. Write `q, u` for the inner
relative displacement and velocity, `s = q x u` (inner spin), `Y, V` for the far body relative
to the pair centre, `r = |q|`, `R = |Y|`, `N = Y/R`, `h = Y x V`, `v = R'`, and the radial clock
`w = v0 - v`. Note 87's objects:

    P(w) = 1/S - v0 w + w^2/2,              (approximate 1/R)
    J    = |s|^2 - kappa d (2 - d/a),       (clearance quantity)
    J0   = |s0|^2 - kappa d (2 - d/a0),     (launch margin)
    B(w) = J0 + 15 mu |s0| e0^2 int_0^w P(z) (F + z F1) dz.

The fixed initial axes are `i = b0/e0`, `j = (s0/|s0|) x i` with `b0 = u0 x s0/kappa - q0/r0` the
eccentricity vector; `i` is the orbit's pericentre direction and `j` its in-plane perpendicular,
so `(i, j, s0/|s0|)` is the orbit frame. Put `X = N0.i`, `Y1 = N0.j`, `F = X Y1`,
`F1 = (D.i) Y1 + X (D.j)`, `F2 = (D.i)(D.j)`, `Ffb = (E.i) Y1 + X (E.j)`, where `D = h0 x N0` and
`E = h0 x D`. The admitted set is note 87's: `kappa >= 1/4`, `1/10 <= e0 <= 9/10`, `a0 = 1`,
`|h0| <= 4`, `S >= 10^12`, `2000/S^2 <= v0 <= 2/sqrt(S)`, `0 < d <= .95`. Write `x = sqrt(a) = v0
sqrt(S)`, so `0 < x <= 2` and `v0 = x S^(-1/2)`.

Note 87's verdict: with `m = min_{0<=w<=W} B(w)`, `m > 10^8 S^(-5/2)` implies every gap strictly
above `d`, and `m < -10^8 S^(-5/2)` implies a strict hit.

## 2. The lemma, split

- **(R, r13) Regress.** For every finite order `k`, `min_t B_k` is continuous and strictly
  decreasing in the floor `d`, and the undecided set is a non-empty band of positive width.
- **(A, r12) Next order.** For `S >= S0(masses, admitted set)`,
  `J(w) = B(w) + S^(-5/2) B5(w) + R5(w)`, `|R5| <= C S^-3`, with `B5` explicit in
  `(kappa, lambda, q, u, N0, h0, x)` (section 5).

The three-valued output policy — only `clear`, `hit`, `undecided` from a finite order, never
equality — is part of (R) and is proved in section 4.3.

## 3. The exact d-decomposition (the engine)

Checked in the program (`the_clearance_decomposes_with_the_floor_only_inside_the_launch_margin`).

**Lemma D.** For every positive `|s|, |s0|, kappa, d, a, a0`,

    J = |s|^2 - kappa d (2 - d/a) = J0(d) + (|s|^2 - |s0|^2) + kappa d^2 (1/a - 1/a0).        (3.0)

*Proof.* Expand both sides: `J0 + (|s|^2-|s0|^2) + kappa d^2/a - kappa d^2/a0 = |s0|^2 - 2 kappa d
+ kappa d^2/a0 + |s|^2 - |s0|^2 + kappa d^2/a - kappa d^2/a0 = |s|^2 - 2 kappa d + kappa d^2/a =
|s|^2 - kappa d (2-d/a)`. QED (an identity, not an approximation).

By join **R-a** the pair `(|s(w)|^2, a(w))` on the excursion is `d`-free. So the second term of
(3.0) is `d`-free and the third is `d^2` times a `d`-free function. Write `h_s(w) := |s|^2 - |s0|^2`
and `g(w) := 1/a - 1/a0`. Then, exactly, `J(w) = J0(d) + h_s(w) + kappa d^2 g(w)`.

**Floor derivative.** Differentiating `J` in `d` at a fixed instantaneous axis `a` gives
`dJ/dd = -2 kappa (1 - d/a)`, strictly negative precisely when `d < a` (program
`the_floor_derivative_at_a_fixed_axis_is_negative`). On the admitted set `a > .99` (note 87 eq (3))
and `d <= .95`, so `d < a` throughout and the derivative is negative.

## 4. Part R: the regress, proved (r13)

### 4.1 The truncation and its minimum

Let `B_k(w; d)` be the truncation of `J` through order `k` in `S^(-1/2)`. The two `d`-free
functions have half-power expansions: `h_s = sum_{j>=3} S^(-j/2) h_j(w)` (leading order `S^(-3/2)`,
section 5.4) and `g = sum_{j>=6} S^(-j/2) g_j(w)` (leading order `S^-3` by note 87 eq (3)).
Therefore `B_k(w; d) = J0(d) + C_k(w) + kappa d^2 g_k(w)` with `C_k, g_k` `d`-free, where `C_k` is
the truncation of `h_s`. Since `g = O(S^-3)`, `g_k = 0` for `k <= 5` and `kappa |g_k| <= Gg S^-3`
for `k >= 6` with `Gg = 14600`. The truncation through order 5 is exactly note 87's `B`.
Define `F_k(d) := min_{0<=w<=W} B_k(w; d)`.

### 4.2 Continuity and strict decrease

- **Orders `k <= 5`.** `g_k = 0`, so `F_k(d) = J0(d) + m_k` with `m_k := min_w C_k`, `d`-free.
  `F_k` is a polynomial in `d`, hence continuous, and

      dF_k/dd = dJ0/dd = -2 kappa (1 - d/a0) <= -2 kappa (1/20) = -kappa/10 < 0

  on `d <= .95`, `kappa >= 1/4` (program `the_launch_margin_is_strictly_decreasing_in_the_floor`).
  This is the heart of r13.
- **All orders `k`.** For `k >= 6` the extra term appears. Each `w`-slice
  `d |-> C_k(w) + kappa d^2 g_k(w)` has derivative `2 kappa d g_k(w)` of modulus
  `<= 2 kappa d Gg S^-3 <= 1.9 Gg S^-3`, so the slice is Lipschitz in `d` with that constant, and
  the pointwise minimum `M_k(d)` is Lipschitz with the same constant. Hence for `d2 > d1`

      F_k(d2) - F_k(d1) <= (d2-d1) [ -kappa/10 + 2 * .95 * 14600 S^-3 ] < 0,

  because `27740 S^-3 < kappa/20 <= 1/80` for `S >= 10^12` (program
  `the_order_six_extra_term_cannot_reverse_the_monotonicity`). So `|F_k'| <= eta := 2 kappa +
  27740 S^-3 <= 2.05 kappa`.

So `F_k` is continuous and strictly decreasing in `d` for **every** finite order `k`.

### 4.3 The non-empty undecided band, in every admitted type

The exact factorisation (program `the_launch_margin_factorizes_and_crosses_inside_the_admitted_range`):

    J0(d) = kappa a0 ((1-d/a0)^2 - e0^2) = kappa (1-d-e0)(1-d+e0)     (a0 = 1).

So `J0` vanishes at the floor `d0 = 1 - e0`, and since `e0 in [1/10, 9/10]`,
`d0 = 1 - e0 in [1/10, 9/10]`, **strictly inside the admitted floor range `(0, .95]`** — for
**every** admitted eccentricity, i.e. every admitted type (program
`the_crossing_floor_lies_in_every_admitted_range`).

The crossing of `F_k` itself is near `d0`. The `d`-free part `C_k(w) + kappa d^2 g_k(w)` is
bounded in modulus by `C_1 S^(-3/2)` with `C_1 = 800` (from `|Delta s| <= 384 S^-3/2`, note 87
section 3, so `|C_k| <= 2|s0| 384 S^-3/2 + (384 S^-3/2)^2 <= 768 S^-3/2`, and the `O(S^-3)` part
of `g` is smaller), so `F_k(d*) = 0` gives `kappa ((1-d*)^2 - e0^2) = -[d-free part] = O(S^-3/2)`,
hence

    (1 - d*)^2 = e0^2 - O(S^-3/2)/kappa = e0^2 - O(S^-3/2),   d* = 1 - e0 + O(S^-3/2).

Because `e0^2 >= 1/100` and the correction is below `1/200` for `S >= 10^12`, `1 - d* in
(0, 19/20)` and `d*` lies strictly inside `(0, .95]`. This is stronger than the previous leaf,
which **assumed** a straddle: here the crossing is located and shown to lie in range, in every
admitted type.

Fix the launch data and let `U_k = { d : |F_k(d)| <= eps_k }`, `eps_k = C_k S^(-(k+1)/2)`. Since
`F_k` is continuous and strictly decreasing, it is injective and `U_k` is a closed interval
containing the unique `d*` with `F_k(d*) = 0`.

**Lemma (band).** `U_k` contains `[d* - eps_k/eta, d* + eps_k/eta]`, so `|U_k| >= 2 eps_k/eta`,
which is `>= eps_k/kappa` for `k <= 5` and `>= (39/40) eps_k/kappa > 0` for all `k`.

*Proof.* `|F_k'| <= eta` on the admitted set (section 4.2), so a function with derivative modulus
at most `eta` cannot change by more than `eta` per unit `d`; for `d` within `eps_k/eta` of `d*`,
`|F_k(d)| = |F_k(d) - F_k(d*)| <= eps_k`. QED. Checked on a rational instance
(`a_finite_order_leaves_a_nonempty_undecided_band`).

**Three-valued output and no equality.** The finite test outputs **clear** if `F_k > eps_k`,
**hit** if `F_k < -eps_k`, else **undecided**. Soundness is note 87 eq (4):
`|J - B| <= 10^6 S^(-5/2)`. At `F_k = 0` the test can output neither clear nor hit, and it never
infers the flow's equality `min J = 0`: the true value is `S^(-5/2) B5 + R5 + ...`, decided by
`B5`, not by `B_k` (program `the_truncation_is_never_the_flow_value`; exact equality is residual
r14 and is **not** claimed here). The undecided locus `{(data, d) : |F_k| <= eps_k}` is a band of
non-empty interior meeting every neighbourhood of each crossing, because `F_k` is continuous in
the launch data and `d*` moves continuously. This is residual r13.

## 5. Part A: the next-order coefficient B5 (r12)

### 5.1 The radial clock and the two corrections to 1/R

Note 87 section 2 gives `w' = Lambda/R^2`, so `dt/R^2 = dw/Lambda`; section 4 gives
`d(1/R)/dw = -(v0-w)/Lambda` and `dN/dw = (h x N)/Lambda`. Write `1/R = P(w) + rho(w)`. Since
`P' = -(v0-w)` with `P(0) = 1/S`, integrating the difference gives the exact identity

    rho(w) = int_0^w (v0-z) (Lambda(z)-1)/Lambda(z) dz.

With `Lambda - 1 = -|h|^2/R - R^2 N.U = -|h0|^2 P(w) + O(S^-2)`, the leading part is
`rho(w) = -|h0|^2 int_0^w (v0-z) P(z) dz + O(S^-3)`, a polynomial integral; `rho = O(S^-2)`,
agreeing with `|1/R-P| <= 216/S^2`. In the same way `1/Lambda = 1 + |h0|^2 P + O(S^-2)`, so
`1/R^3 dt = P dw / Lambda = P (1 + |h0|^2 P) dw + O(S^-2) dw`. The program checks the
antiderivatives of `P, Pz, Pz^2` and `P^2, zP^2` (`the_P_antiderivatives`,
`the_P_squared_antiderivatives`), the derivative identities of `rho` (`the_one_over_R_correction`)
and the expansion `1/(1-t) = 1 + t/(1-t)` (`the_one_over_Lambda_correction`).

### 5.2 The five terms

Start from the leading change of `J - J0`, `15 mu |s0| e0^2 int (N.i)(N.j) R^-3 dt` (note 87
section 3), and keep one order further. Expanding each factor with section 5.1:

    (N.i)(N.j) = F + w F1 + w^2 (F2 + Ffb/2) + O(S^-3/2),
    R^-3 dt    = (P + rho)(1 + |h0|^2 P) dw + O(S^-3) dw,

with `D = h0 x N0`, `E = h0 x D`, `F2 = (D.i)(D.j)`, `Ffb = (E.i) Y1 + X (E.j)`. The `w^2` term is
the **`w^2` bending** (`F2`) and the **outer-path feedback** (`Ffb`). Collecting the terms of order
`S^(-5/2)` with the common prefactor `Pi = 15 mu |s0| e0^2`, and adding the octupole (the `R^-4`
multipole of the tide, weight `kappa_3 = -lambda`),

    B5(w) = T_bend(w) + T_fb(w) + T_rho(w) + T_Lam(w) + T_oct(w),                             (5.2)

    T_bend(w) = Pi F2        int_0^w P(z) z^2 dz,                       (w^2 bending of N)
    T_fb(w)   = Pi (Ffb/2)   int_0^w P(z) z^2 dz,                       (outer-path feedback)
    T_rho(w)  = Pi           int_0^w rho(z) (F + z F1) dz,              (change of 1/R)
    T_Lam(w)  = Pi |h0|^2    int_0^w P(z)^2 (F + z F1) dz,              (1/Lambda correction)
    T_oct(w)  = 3 mu kappa_3 int_0^w P(z)^2 G3(z) dz,   kappa_3 = -lambda.   (octupole)

The first four are closed-form polynomial integrals in `(S, v0, |h0|^2, F, F1, F2, Ffb)`; the
fifth is now explicit too, through `G3` (section 5.3). The program checks the `w^2` product
identity on rational frames (`the_direction_bending_coefficients`) and that the frozen flow
`N* = exp(w h0 x) N0 = N0 + w D + (w^2/2) E + ...` has `(h0 x)^3 N0 = -|h0|^2 D`
(`the_direction_expansion_is_the_exact_solution_of_the_frozen_flow`).

**Octupole prefactor (a correction).** The octupole torque is `s' = q x T_3` with
`T_3 = kappa_3 mu grad c_3 / R^4` and `dc_3/du = (15u^2 - 3w)/2 = 3(5u^2-w)/2` (m1o section 2),
so `s' = 3 mu kappa_3 (5u^2-w)/2 (q x N)/R^4` and `d|s|^2/dt = 2 s0.s' = 3 mu kappa_3 (5u^2-w)
q.(N x s0)/R^4`. Hence the prefactor of `T_oct` is `3 mu kappa_3`, **not** `Pi kappa_3 =
15 mu |s0| e0^2 kappa_3` (program `the_octupole_prefactor_is_three_mu_kappa_3`; they agree only
when `5|s0|e0^2 = 1`). The previous leaves used the quadrupole prefactor; this is corrected here.

### 5.3 The octupole Kepler mean made explicit

This is the new computation. Let the orbit be instantaneous-Keplerian with the launch elements,
in its own frame `(i, j, s0/|s0|)`, and write `x, y` for the components of `q` along `i, j`. The
Kepler mean of `q (x) q (x) q` is the degree-3 moment tensor `M3 = 5 b^3 - (15/4) b M2` (m1o
section 3). Its planar components are the exact polynomials

    <x^3>   = -5 e0 (3 + 4 e0^2)/8,        <x y^2> = -5 e0 (1 - e0^2)/8,                       (5.3)

checked by the program as identities in `e` via the eccentric-anomaly average
(`the_third_moments_are_the_m1o_values`). With `N = N0` and `s0 = |s0| (s0/|s0|)` fixed, the
octupole mean is

    G3 = <(5(q.N)^2 - |q|^2) q.(N x s0)>.

In the orbit frame `N x s0 = |s0| (Y1 i - X j)`, so writing `q = (cos E - e0) i + eta sin E j`
(`eta = sqrt(1-e0^2)`), and keeping only the nonzero moments `<x^3>`, `<x y^2>`,

    G3 = |s0| Y1 [ (5X^2 - 1) <x^3> + (5Y1^2 - 1 - 10X^2) <x y^2> ].                          (5.4)

Substituting (5.3) gives the compact explicit form

    G3 = -(5 e0 |s0| / 8) Y1 [ (5X^2 + 5Y1^2 - 4) + e0^2 (30X^2 - 5Y1^2 - 3) ].               (5.5)

Both (5.4) and (5.5) are checked in the program
(`the_octupole_kepler_mean_is_the_explicit_polynomial`, `the_octupole_closed_form_reduces_to_a_flat_polynomial_in_the_frame`):
the closed form is compared with a **direct exact Kepler average** of
`(5(q.N)^2-|q|^2)(q.(N x s0))` (Wallis-weighted, exact rationals) at every rational frame,
ellipse and unit vector `N` in the program's list. So the coefficient `G3` is no longer a
`sorry`: it is an explicit polynomial in `(e0, X, Y1, |s0|)`, hence in the launch data
`(kappa, lambda, q, u, N0, h0, x)` through `i = b0/e0`, `X = N0.i`, `Y1 = N0.j`, `|s0|`. This
discharges the named `sorry` `the_octupole_kepler_mean_coefficient`.

### 5.4 Order bookkeeping

Under `w = c y`, `v0 = u y`, `S = y^-2` (so `y = S^(-1/2)`), the program checks

    int_0^w P dz     = y^3 (c - u c^2/2 + c^3/6),                    (= O(S^-3/2), the leading term)
    int_0^w P z^2 dz = y^5 (c^3/3 - u c^4/4 + c^5/10),
    int_0^w P^2 dz   = y^5 (c - u c^2 + c^3(u^2+1)/3 - u c^4/4 + c^5/20).

So each of `T_bend, T_fb, T_rho, T_Lam, T_oct` is of order exactly `y^5 = S^(-5/2)`, one
half-power below the leading `B - J0` term, and none is smaller (programs
`the_leading_B_term_is_of_order_S_to_the_minus_three_halves`,
`every_next_order_term_is_of_order_S_to_the_minus_five_halves`). Hence `B5` sits at the same power
`S^(-5/2)` as the band `10^8 S^(-5/2)` of note 87 eq (2), not beyond it: the octupole is one of
several contributions at that order. The half-power ladder of `J - J0` is
`S^(-3/2), S^(-2), S^(-5/2), S^(-3), ...`, where `B` carries the first two and `B5` the third.

### 5.5 The remainder R5

`R5 = J - J0 - (B - J0) - S^(-5/2) B5` collects the discarded orders. By the ladder of
section 5.4, `B5` captures **every** `S^(-5/2)` piece, so each remaining term is `O(S^-3)` or
smaller:

1. the direction-expansion remainder: `|epsilon| <= 6000 S^(-3/2)` pointwise, so at most
   `120000 S^-3` in `R5` (section 5.6);
2. the octupole's lower-order clock `(P+rho)^2` and `1/Lambda` deviations, and `G3`'s own drift
   `O(S^-9/2)`: at most `C S^(-7/2)` (program
   `the_octupole_lower_order_corrections_are_inside_R5`);
3. `|Delta s|^2 <= 384^2 S^-3 = 147456 S^-3` and `kappa d^2 |1/a - 1/a0| <= 2*7300 S^-3 = 14600
   S^-3` (note 87 section 3, eq (3));
4. the averaging remainder of the primitive `q q^T - M` over one excursion: at most
   `6 mu * 10^6 S^-3` (note 87 section 3, join **J-87-3**).

Summing, `|R5| <= C S^-3` with `C <= 10^7`, depending only on the admitted masses and the range
(program `r5_is_of_order_S_to_the_minus_three`). Items 1 and 2 are proved here; items 3 and 4 are
join **J-87-3**, i.e. note 87's own section-3 bound. This is the precise content of item (a) of
the s1-degenerate statement.

### 5.6 The direction-expansion remainder, proved

The frozen flow `N*(w) = exp(w h0 x) N0` (h = h0, Lambda = 1) expands exactly as
`N* = N0 + w D + (w^2/2) E + sum_{j>=3}(w h0 x)^j N0 / j!`, and `(h0 x)^3 N0 = -|h0|^2 D`, so
`|N* - N0 - wD - (w^2/2)E| <= (w|h0|)^3/6 <= 683 S^(-3/2)` on `w <= 4/S^1/2`, `|h0| <= 4`
(program `the_direction_expansion_is_the_exact_solution_of_the_frozen_flow`,
`the_direction_expansion_remainder_has_the_stated_orders`). The deviation `delta = N - N*` obeys
`delta' = (h0 x delta)/Lambda + R` with `R = (h - h0) x N/Lambda + h0 x N* (1/Lambda - 1)`,
`|R| <= 480 S^(-3/2) + 4*(26/S) <= 584 S^(-3/2)` by join **J-87-2**. Integrating and applying
Gronwall (`|h0| W <= 16 S^(-1/2)`, so `e^{|h0|W} <= 2`), `|delta| <= 2 * 4 * 584 S^-2 = 4672
S^-2`. Hence `|epsilon| = |N - N0 - wD - (w^2/2)E| <= 683 + 4672 <= 6000 S^(-3/2)` pointwise, and
its contribution to the `B5` integral against `P dw` (`int P dw <= 4 S^(-3/2)`) is at most
`6000 * 4 * 5 S^-3 = 120000 S^-3`. This discharges the named `sorry`
`the_direction_expansion_with_its_remainder`.

**A correction of order.** The pointwise remainder of `(N.i)(N.j)` is `O(S^-3/2)` (from the
`w^3` term and `delta`), **not** `O(S^-3)` as the superseded leaves wrote; it is only its
**integral** against `P dw` that is `O(S^-3)`. The conclusion is unaffected.

## 6. Ranges and the odd part

- **Equal inner masses (`lambda = 0`).** `kappa_3 = 0` and every odd `kappa_l` vanishes (program
  `the_octupole_weight_is_the_negative_mass_asymmetry_and_is_mass_odd`), so `T_oct = 0` and
  `B5 = T_bend + T_fb + T_rho + T_Lam`, all mass-even and generally nonzero. The regress is
  unchanged (it uses only the floor term). The next even tide term is the hexadecapole at
  `S^(-7/2)`, inside `R5`.
- **The odd part.** `B5(lambda) - B5(-lambda) = 2 lambda T_oct`, so the octupole decides exactly
  the **odd part in `lambda`** of the minimum, not the whole sign.
- **Polar band (owned by H).** On special orientations `F = F1 = 0` can hold, so `T_rho, T_Lam`
  shrink to their `F2, Ffb` parts; subtree H owns that geometry. This leaf uses **no** H-specific
  estimate: the polar launch enters only through the bounded `F, F1, F2, Ffb` and `G3`, defined
  for every orientation, and the regress (section 4) does not need the band at all.

## 7. Corrections to the superseded leaves

1. **Octupole prefactor.** `T_oct = 3 mu kappa_3 int P^2 G3 dz`, not `Pi kappa_3 int P^2 G3 dz`
   (section 5.2). The two agree only when `5|s0|e0^2 = 1`.
2. **Pointwise order of the direction remainder.** `O(S^-3/2)` pointwise, `O(S^-3)` integrated
   (section 5.6).
3. **The "for every `k`" step.** The old leaf's join that the `d`-dependence of `B_k` is exactly
   that of `J0` is exact for `k <= 5`; from `k = 6` the truncation acquires `kappa d^2 g_k`,
   which cannot reverse the strict decrease but must be carried (section 4.2).

## 8. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-finite-order-regress.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-finite-order-regress.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-s1-excursions-b4-cert-finite-order-regress.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-cert-finite-order-regress.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-cert-finite-order-regress.chem.py
```

Results (exact):

- `chemlean`: prints `b4-s1-excursions-b4-cert-finite-order-regress scalar algebra checked`, then
  `ok (24 theorems; resting 7 on assumptions)`. No false theorem.
- `--sorries`: **lists none** (the program has no `sorry`). The three `sorry`s of the superseded
  leaf are resolved: two are proved here (sections 5.3, 5.6) and the third becomes the reading
  join **J-87-3** (note 87 section 3, section 5.5).
- `--evidence`: 7 theorems rest on `given` hypotheses (the floor derivative, the launch-margin
  factorisation, the launch-margin decrease, the order-six domination, the `1/Lambda` expansion,
  the octupole prefactor, and the truncation-versus-flow-value statement); the other 17 rest on
  nothing but their own numbers.
- `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
- No float run was made; every number in the leaf and program is exact.

## 9. Verdict

- **r13 (regress): proved.** `F_k = min_w B_k` is continuous and strictly decreasing in the floor
  `d` for every finite order `k` (orders `k <= 5` from the exact identity (3.0) and
  `dJ0/dd = -2 kappa (1-d/a0) < 0`; all orders from the `O(S^-3)` domination of the order-six
  term). The crossing floor is `d* = 1 - e0 + O(S^-3/2)`, strictly inside `(0, .95]` for every
  admitted `e0`, so the undecided band is non-empty **in every admitted type**, of width
  `>= (39/40) eps_k/kappa`, meeting every open neighbourhood of the crossing. The output is
  three-valued, and `min B_k = 0` never yields clear, hit, or the flow's equality. One
  definitional join (R-a).
- **r12 (next order): proved, modulo the note 87 estimates.** `B5` is five explicit terms
  (5.2), each of order exactly `S^(-5/2)`: four closed-form polynomial integrals and the
  octupole, whose Kepler mean `G3` is the explicit polynomial (5.5) computed here — this removes
  the `sorry`. `|R5| <= C S^-3`, `C <= 10^7`, with items 1 and 2 proved here and items 3 and 4
  from note 87 section 3 (join J-87-3). The octupole sits at the same order as the band.
- **Corrections.** Octupole prefactor `3 mu kappa_3`; direction remainder `O(S^-3/2)` pointwise;
  the `k = 6` extra term (section 7).
- **Not strict-closed.** The regress rests on join R-a; `R5` on joins J-87-2, J-87-3; the source
  reading joins J-87-4, A-a, A-c, K2 are listed in section 0. `strict_closed = false`.

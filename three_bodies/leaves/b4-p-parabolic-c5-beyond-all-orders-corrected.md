# b4-p-parabolic-c5-beyond-all-orders-corrected

Serves node **P2** of `LEAF_B.md` and the c3 core (exact equality at the parabolic escape
threshold). Kind: new mathematics and correction. Residual IDs covered:
`p-parabolic-r52` (H-RA / Prop. S), `p-parabolic-r53` (H-IBP / Prop. F), `p-parabolic-r54`
(V-PH), `p-parabolic-r55` (BS-S), `p-parabolic-r56` (MEL+LW).

Files: this note and
[`b4-p-parabolic-c5-beyond-all-orders-corrected.chem.py`](b4-p-parabolic-c5-beyond-all-orders-corrected.chem.py).

**Status: proved-conditional.** What this round adds, and what stays open:

- **r52 closed, re-derived.** Prop. S (some secular coefficient is non-zero for every bound
  inner orbit) has a complete hand proof (section 3), with the algebraic part checked exactly.
- **r53 sharpened, and closed for `l0 <= 4`.** Prop. F (on each phase circle `V_inf` is finite)
  is proved in the first-order model (section 4). **New:** the phase mean of the first non-zero
  secular coefficient is `(2 K mu / m) kappa_{l0} Q_{l0}`, and the second-and-higher orders in
  the tide enter first at `k = 10`. Hence `<a_{k0}>` is a non-zero constant, so `a_{k0}` is not
  identically zero and **`V_inf` meets each phase circle in finitely many phases**; this is
  unconditional for `l0 <= 4`. The stronger claim that `a_{k0}` is *phase-free* (so `V_inf` misses
  the fibre entirely) is the order-table statement H-ORD — the first oscillatory piece is at
  `k = 7` — which the proof rests on as a hand join. The residual is `l0 >= 5`, named H-IBP-NL.
- **r54 re-framed and reduced to its sharp form (new).** V-PH is *not* an infinite-order
  question. With `V_N = {a_4 = ... = a_N = 0}` nested compact sets and `V_inf = cap_N V_N`,
  Cantor's theorem gives **`V_inf` empty iff some finite `V_N` is empty** (Theorem V-FO,
  section 5). So V-PH is decided at finite order or not at all. It is still open; `V_8` is not
  empty (the exact l5 point), so the first possible terminating order is `N >= 9`.
- **r55 stated exactly; vacuous if V-PH holds.** BS-S is not proved and not refuted (section 6).
  By V-FO, if V-PH holds then BS-S is vacuously true and the beyond-all-orders route has no
  support. The polynomial first rung is independent of BS-S.
- **r56 recorded, not used.** MEL+LW is asserted from literature **not read**, and it concerns
  the return defect `Theta`, not `Delta`; it cannot decide `Z_Q` (section 7).
- **Corrected overclaim.** The previous round said "the beyond-all-orders route is closed."
  That is not a theorem. Section 8 states the honest status: the route's inputs are open and
  no general transcendence method exists, so the route is *not available*, not *closed*.

`strict_closed` is **false**: V-PH (below its finite-order edge) and BS-S are open, H-IBP-NL
(`l0 >= 5`) is open, MEL+LW is asserted from unread sources, and H16 (needed only to identify
`Sigma` with the graph) is a hand proof under review elsewhere. Nothing here weakens a claim,
widens a bound or drops a case.

## 0. What this corrects, and what it keeps

The previous round of this leaf (same file names, now overwritten) proved Prop. S and the model
Prop. F, and recorded V-PH, BS-S, MEL+LW. Two things it got wrong or left too strong:

1. **It treated V-PH as an "infinite-order" question** ("the conditions might not be
   independent"). That is not the right frame: V-PH is equivalent to a *finite-order* statement
   (Theorem V-FO). The conditions may well fail to be independent at every finite order, yet
   `V_inf` is then non-empty. Section 5.
2. **It said "the beyond-all-orders route is closed."** Section 8 corrects this to the precise
   logical status. The route is unavailable, not closed.

Kept: Prop. S (r52), the order table, the model Prop. F, the finite-order algebraicity and flat
ambiguity lemmas, and the recording of V-PH, BS-S, MEL+LW.

## 1. Setting and notation

Positive masses `m1, m2, m3`, `G = 1`, `m = m1 + m2`, `K = m + m3`, inner reduced mass
`mu = m1 m2 / m`, outer reduced mass `mu_out = m m3 / K`. The inner pair is a bound Kepler orbit
`O` (`0 <= ecc < 1`), semi-major axis `a`, spin `s = q x u`, Laplace vector `A` (`|A| = ecc`),
mean motion `nu`, `nu^2 a^3 = m`. The third body is at `Y = R N`, `|N| = 1`; the outer velocity
at a section is `V = v e + b/S`, `e = N`, `b . N = 0`.

The tide, with `beta_1 = m2/m`, `beta_2 = -m1/m`, is `W = -m3 sum_i m_i (1/|RN + beta_i q| - 1/R)`,
Legendre-expanded in `1/R`. Averaging over the inner mean anomaly `M` (`< >`), the `l`-th term
carries `w_l = sum_i m_i beta_i^l`; for `l >= 2` write `w_l = mu kappa_l` and
`Q_l = <|q|^l P_l(sign(beta_i) N.q/|q|)>`. Define

    Phi(R) = sum_i m_i <1/|RN + beta_i q|> - m/R,   R > 0,   R > R_c = max_i |beta_i| a (1 + ecc):

    Phi(R) = mu sum_{l>=2} kappa_l Q_l R^(-l-1).                                            (1.1)

`Phi` is the `Q`-averaged tidal potential on the ray (up to `-m3`); its coefficients
`(2 K mu / m) kappa_l Q_l` are the even ladder coefficients `d_{2l}` (S1-L5, H-SEC).

The ladder is `D = S F(0) = sum_{k>=4} a_k(d) S^(-k/2) + rho_N` (S1-L1), `a_k` the coefficient
of `S^(-k/2)`, `d` the section data including the inner phase `M0`. Write `dbar` for `d` without
`M0`. Set `k0 = 2 l0(dbar)`, `l0 = min{l >= 2 : kappa_l Q_l != 0}`.

    V_N = {d : a_j(d) = 0 for 4 <= j <= N},   V_inf = cap_{N>=4} V_N.

`V_inf^gr` is the smaller set where every secular coefficient vanishes separately.

**H-MOD** (model): rigid inner Kepler orbit, outer motion on the monopole parabola through the
section, first order in the tide. **H16** (note 16, hand proof under review) supplies the
compact family `K` of section data and identifies `Sigma` with the graph `v = v*(d; S)`; the
proofs below use only the compactness of `K` and the expansion, not the identification.

## 2. The algebraic input (program)

Checked in exact rational algebra on symbols, no float:

- `m^l w_l = m1 (-m2)^l + m2 m1^l` is `m` at `l = 0`, `0` at `l = 1` (the dipole cancels),
  `m1 m2 m = m^2 mu` at `l = 2`, and `mu kappa_l` for `l >= 2`, with `kappa_2 = 1` and
  `kappa_4 = 1 - 3 m1 m2 / m^2 >= 1/4` (`the_legendre_weights_show_the_dipole_cancels`,
  `kappa_two_is_one_and_kappa_four_is_at_least_a_quarter`).
- The origin is strictly inside every orbit ellipse; one exact ray meets it once; an
  out-of-plane ray meets the plane only at the origin
  (`the_origin_is_strictly_inside_the_orbit_ellipse`,
  `a_concrete_ray_meets_the_exact_ellipse_once`,
  `an_out_of_plane_ray_meets_the_plane_only_at_the_origin`).
- `<P_2(cos)>` over a full turn is `1/4`, and the circular in-plane 1:3 binary gives
  `d_4 = (2 K mu / m) kappa_2 Q_2 = (9/4)(1/4) = 9/16`
  (`the_quadrupole_mean_and_the_circular_in_plane_leading_coefficient`).
- The order table: at `k0 = 2 l0` the only first-order pieces are one secular `l0`-pole and
  oscillatory pieces of multipoles `l <= l0 - 2`
  (`at_the_first_nonzero_secular_order_the_mean_is_the_secular_coefficient`,
  `the_lowest_orders_have_no_oscillatory_piece_at_the_secular_order`).
- **New:** higher orders in the tide enter first at `k = 10`
  (`higher_orders_in_the_tide_enter_first_at_k_ten`).
- **New:** `a_5 = 0` identically, so `V_5 = V_4` and the `V_N` are decreasing
  (`the_odd_index_five_coefficient_is_zero_so_V5_is_V4`).
- **New:** the exact l5 magic-angle point has `a_4 = ... = a_8 = 0`, so `V_8` is not empty
  (`the_l5_magic_angle_point_has_a4_to_a8_zero`). The program checks only the exact
  arithmetic of that point (`Q_2 = 0` at `Z^2 = 1/3`, `<P_4> = -7/48`, `h rho = 7/72`); the
  coefficient formulas it evaluates, and hence the membership in `V_8`, are S1-L5 section 4
  read under the same H-ORD order-table convention as section 4 — a read join, not an
  independent proof.
- Field closure of `K(s)`, `s = S^(-1/2)`, and powers of `S^(-1/2)`
  (`the_quadratic_extension_K_of_s_is_closed_under_multiplication`,
  `every_power_of_S_minus_a_half_lies_in_K_of_s`, `a_finite_ladder_truncation_lies_in_K_of_s`).

## 3. Prop. S: the secular coefficients never all vanish (r52)

**Proposition S.** For every bound inner Kepler orbit `O` (`0 <= ecc < 1`), positive inner
masses and every unit vector `N`, some `kappa_l Q_l` with `l >= 2` is non-zero.

**Lemma 3.1 (parameter-integral analyticity).** On an open interval `I` of `R` avoiding the
radii where `RN` meets a scaled orbit curve `-beta_i O`, `Phi` is real analytic.

*Proof.* On a compact subinterval the distance from `RN` to each curve is positive, uniformly in
`M`. On a complex neighbourhood `U` small enough that `R^2 + 2 beta_i R (N.q) + beta_i^2 q^2`
stays in a complex neighbourhood of `(0, infinity)` for all `M`, the integrand
`R -> (R^2 + 2 beta_i R (N.q) + beta_i^2 q^2)^(-1/2)` is holomorphic and continuous in
`(R, M)`, bounded on `U x S^1`. By Morera's theorem (integrals over closed triangles, Fubini to
exchange the triangle boundary and the `M`-average) the average is holomorphic on `U`; `-m/R` is
holomorphic on `R > 0`. Finite sums and the real restriction give real analyticity on `I`. QED

**Lemma 3.2 (logarithmic divergence at a crossing).** If `R* N = -beta_{i0} q(M*)` for some `i0`
and `M*`, `R* > 0`, then `<1/|RN + beta_{i0} q|> -> +infinity` as `R -> R*+`, at least like a
logarithm.

*Proof.* In the plane case `N` is a ray from the focus, strictly inside the ellipse; a line
through an interior point of a strictly convex body is not a supporting line, so it meets the
boundary transversally and `N`, `q'(M*)` are linearly independent. Out of plane, `N` is not in
the orbit plane while `q'(M*)` is, so they are again independent. Hence for small `eps = R - R*`,
`delta = M - M*`, `|RN + beta_{i0} q(M)| >= c (|eps| + |delta|)` with `c > 0`, and for `eps > 0`
and fixed small `tau`,

    <1/|RN + beta_{i0} q|> >= (1/2pi) int_{|delta|<tau} ddelta / (c (eps + |delta|))
                            = (1/(pi c)) log(1 + tau / eps) -> infinity.   QED

*Proof of Proposition S.* Suppose all `kappa_l Q_l = 0`, `l >= 2`. By (1.1), `Phi = 0` on
`(R_c, infinity)`. Let `Xi` be the finite set (at most two points) of `R > 0` with `RN` on some
curve `-beta_i O`; `Xi` is empty exactly when `N` is not in the orbit plane. By Lemma 3.1, `Phi`
is analytic off `Xi`.

- `Xi` empty. `Phi` is analytic on `(0, infinity)` and zero on `(R_c, infinity)`, hence zero on
  `(0, infinity)` by the identity theorem. But as `R -> 0+`, `sum_i m_i <1/|beta_i q|>` tends to a
  finite limit (`|q| >= a (1 - ecc) > 0`, `beta_i != 0`) while `-m/R -> -infinity`, so
  `Phi -> -infinity`. Contradiction.
- `Xi` non-empty. Let `R* = max Xi <= R_c`. `Phi` is analytic on `(R*, infinity)` and zero on
  `(R_c, infinity) subset (R*, infinity)`, hence zero on `(R*, infinity)`, so `Phi -> 0` as
  `R -> R*+`. But `R* N` meets some `-beta_{i0} O`, so by Lemma 3.2 the `i0` average diverges to
  `+infinity`; the other averages are finite and non-negative and `-m/R*` is finite, so
  `Phi -> +infinity`. Contradiction.

Both cases contradict, so some `kappa_l Q_l != 0`. The proof covers `ecc = 0`, equal masses (some
`kappa_l` vanish, not all), and both planar and out-of-plane `N`. QED

**Corollary 3.3.** `V_inf^gr` is empty in the model. This is the part of round 1's Proposition 1
that survives; the statement about the whole of `V_inf` is withdrawn (S1-L5 section 6).

**Non-uniformity.** `l0(d)` has no bound in the data; Prop. S gives existence only. The exact l5
point shows `l0 >= 5` occurs. So no `N* <= 8` is claimed, and none is needed in section 4.

## 4. Prop. F, and the unconditional case `l0 <= 4` (r53)

**Model structure (Lemma 4.1, first order in the tide).** For each `k`,
`a_k(dbar, M0) = u_k(dbar) + o_k(dbar, M0)`, where `u_k` is the phase mean and `o_k` is real
analytic in `M0` with `<o_k> = 0`.

*Proof.* In the first-order model the defect is linear in `W`; each integration by parts in the
fast inner phase gives a boundary term at the section plus a smaller integral. A boundary term is
an outer-state combination of a zero-mean primitive of the tide (or of its `Y`-derivatives),
evaluated at `M0`; `<f> = 0` for a zero-mean `f`, and `<grad_Y f> = grad_Y <f> = 0`. At first
order no product of primitives occurs, so the sum of oscillatory terms `o_k` has zero mean and
the phase-independent part is `u_k`. Real analyticity in `M0` is that of Kepler motion composed
with analytic functions. QED

**Prop. F (model).** For each `dbar`, `V_inf ∩ ({dbar} x S^1)` is finite.

*Proof.* With `k0 = 2 l0(dbar)`, Lemma 4.1 and the order table give
`a_{k0}(dbar, .) = u_{k0}(dbar) + o_{k0}(dbar, .)` with `u_{k0} != 0` (Prop. S). A real-analytic
function on the circle that is not identically zero has finitely many zeros, and `V_inf` is
contained in `{a_{k0} = 0}`. QED

**New: the phase mean is the secular coefficient (Lemma 4.2).** In the true problem, for even
`k = 2l`, the phase mean `<a_{2l}>` equals `(2 K mu / m) kappa_l Q_l` **plus** a contribution of
second and higher order in the tide, which enters first at `k = 10`.

*Proof.* Use the exact identity `F(0) = (2/mu_out)[E_in(inf) - E_in(0) - W(0)]` (S1-L1 (2.1)),
where `E_in = mu(|u|^2/2 - m/r)` is the inner Kepler energy. Averaging over `M0`:
`<E_in(0)> = -mu m/(2a) = -m1 m2/(2a)` (the Kepler energy is phase-independent) and
`<W(0)> = -m3 Phi(R)`. Hence

    <F(0)> = (2/mu_out)[ <E_in(inf)> + mu m/(2a) + m3 Phi(R) ].

The first-order-in-tide part of `<E_in(inf)> - <E_in(0)>` is the `M0`-mean of the tidal action
change. To first order in the tide the inner action changes by
`Delta L = -int_0^inf (dW/dM) dt` along the unperturbed ray, so its `M0`-dependence is the fast
oscillation `cos(2M0 + ...)`; averaging over `M0` kills it, and `<Delta L> = 0`. Therefore the
first-order-in-tide mean defect is `<D> = S <F(0)> = (2 K mu / m) sum_l kappa_l Q_l S^(-l)`,
i.e. `<a_{2l}> = (2 K mu / m) kappa_l Q_l` to first order in the tide. The tide is linear in the
multipoles `W_l ~ R^(-(l+1))`; a second-order-in-tide term pairs two multipoles `l, l' >= 2` and
gives `k = 2(l + l' + 1) >= 10` (program), and all such `k` are even. So for `k0 = 2 l0 <= 8` no
higher-order term contaminates `a_{k0}`. QED

**Theorem F-4 (Prop. F for `l0 <= 4`).** Fix `dbar` with `l0(dbar) <= 4`. Then
`<a_{k0}> = (2 K mu / m) kappa_{l0} Q_{l0} != 0`, so `a_{k0}(dbar, .)` is not identically zero
and `V_inf ∩ ({dbar} x S^1)` is finite. This — finiteness on a phase circle — is residual r53,
and it is unconditional in the **true** problem for `l0 <= 4` (Lemma 4.2 plus Prop. S). The
*stronger* statement that `a_{k0}` is phase-free, so that `V_inf` misses the fibre entirely,
holds for `k0 = 4, 6` **given the order-table join H-ORD** (S1-L5): the first oscillatory piece
is at `k = 7`, so `o_k = 0` for `k <= 6` and `a_{k0}` equals its mean. This reconciles H-ORD
with Lemma 4.1, whose `o_k` is zero exactly for `k <= 6`. For `l0 = 4` (`k0 = 8`) the argument
uses H-ORD again: the first-order pieces at `k = 8` are the hexadecapole mean and the (zero-mean)
torque boundary term, so `<a_8> = (2 K mu / m) kappa_4 Q_4 != 0`, and `a_8` is **not** phase-free.

*Proof.* Lemma 4.2 gives `<a_{k0}> = (2 K mu / m) kappa_{l0} Q_{l0}` for `k0 <= 8`, since no
second-order-in-tide term reaches `k0`. The order table (S1-L5) identifies the pieces: at
`k0 = 4, 6` only the secular pole; at `k0 = 8` the secular hexadecapole and the (zero-mean)
torque boundary term. Hence `<a_{k0}> != 0`, so `a_{k0}` is not identically zero, and the
finiteness is the identity theorem on the circle. QED

**Residual H-IBP-NL (`l0 >= 5`).** For `k0 = 2 l0 >= 10`, second-and-higher orders in the tide
enter at the same `S`-order and can shift `<a_{k0}>` away from `(2 K mu / m) kappa_{l0} Q_{l0}`.
Whether `<a_{k0}>` is then still non-zero is **open**; that is H-IBP-NL. It is the true-ladder
version of the model statement and is not implied by Prop. S (which controls only the leading
averaged multipole) or by any finite-order result in the leaves. The exact l5 point lies in this
regime (`a_4 = ... = a_8 = 0`), so the residual is not vacuous.

## 5. V-PH (r54): a finite-order condition

**Statement V-PH.** `V_inf` is empty.

The previous round called V-PH open and said the conditions "might not be independent." The right
frame is finite-order.

**Theorem V-FO.** Let `K` be the compact family of section data (H16) and `V_N`, `V_inf` as in
section 1. Then **`V_inf` is empty if and only if `V_N` is empty for some finite `N`.** If
`V_N != empty` for every `N`, then `V_inf != empty`; in fact any accumulation point of a choice
`d_N in V_N` lies in `V_inf`.

*Proof.* Each `a_j` is continuous, so `V_N` is closed in the compact `K`, hence compact; and
`V_4 sup V_5 sup ...` is decreasing with `V_inf = cap_N V_N`. If every `V_N` is non-empty, the
nested compact sets have non-empty intersection (Cantor's intersection theorem). The
contrapositive is the claim. The last sentence is the same theorem applied to a sequence. QED

**What it does and does not decide.**

1. **It decides the shape, not the value.** V-PH holds exactly when the ladder's exceptional
   cascade terminates at a finite rung. There is no "beyond-all-orders" way for V-PH to fail: if
   `V_inf != empty`, then `V_N != empty` at *every* finite order, and a point of `V_inf` is a
   limit of points of `V_N`.
2. **It is still open.** `V_8` is not empty (the exact l5 point; S1-L5 section 4, read, under
   the H-ORD convention noted in section 2), so the first possible terminating order is
   `N >= 9`, and no `V_N = empty` is known. The exact point's later
   coefficients `a_9, a_10, ...` are not computed (S1-L5's "next leaf").
3. **Consequence for the S1 ladder.** S1 gives
   `Z_sec ∩ {S >= S0} subset {D != 0, ...} ∪ {D = 0, S <= T(x')} ∪ {D = 0, x' in V_inf}`.
   The third set is empty exactly when some finite `V_N` is empty; then the descent at rung `N`
   covers **all** of `{D = 0}`. So V-PH is precisely the statement that the `{D = 0}` exceptional
   set is closed by a finite rung.
4. **Structure already known.** `V_inf` is a real-analytic subset of `K` (the ring of
   real-analytic germs is Noetherian), contained in the hypersurface `{a_{k0} = 0}`, so it is
   null with empty interior; its fibres over `dbar` are finite by Prop. F. Nullness excludes no
   rational point (they are dense).

## 6. BS-S (r55): the flat remainder on `V_inf`

Let `F1(d, S)` be the critical-shot defect minus its asymptotic series. `F1` is **flat** if
`F1 = O(S^(-N))` for every `N`.

**Statement BS-S.** On `V_inf` (if non-empty), either `F1(d, S) = 0` for all large `S`, or `F1`
is of size `exp(-z)` with `z` of order `nu c (S/a)^(3/2)`.

What is recorded (from S1-L5, model, sources **not read**):

- In the first-order model the one-sided defect is the **Borel sum of its own asymptotic series**;
  there is no independent Stokes constant, and the exponentially small size is the
  optimal-truncation floor, not a separate term.
- The Stokes rays of the one-sided endpoint integral, in `D_S` with `S = p (1 + D_S^2)/2`, sit at
  `arg D_S = +-pi/6`, an opening of exactly `pi` in `z`; this is the borderline case of Watson's
  uniqueness theorem (stated from memory, not re-read), so Gevrey asymptotics alone give neither
  "zero" nor "non-zero".

**New: vacuity under V-PH.** By Theorem V-FO, if V-PH holds (`V_inf` empty) then BS-S is
vacuously true, and the beyond-all-orders route of section 8 has no support. So the two open
items are linked: BS-S matters only if `V_inf` is non-empty.

**Independence of the first rung.** The polynomial first rung
`|Phi - d_4 S^-2| <= C_5 S^-3` (c3, `b4-p-parabolic-c3`, and c1) and its descent on
`{D = 0, d_4 != 0}` use only a finite-order normal form with a polynomial remainder. They never
touch `V_inf`, a flat remainder, or Borel summability. So c3-p2's one conditional exclusion is
independent of BS-S.

## 7. MEL+LW (r56): asserted, unread, and about the wrong defect

Round 1 asserted that the two-sided (Melnikov) amplitude has no zero at algebraic data off
`{gamma = 0}`, by Lindemann-Weierstrass in a Kepler-phase model. Status: **asserted from
literature, sources not read**, formula not derived here.

Two corrections (kept from the previous round):

1. It is a statement about the return defect `Theta`, not about `Delta`. The two-sided amplitude
   is the splitting of the outgoing and inbound parabolic rays; it belongs to the return map and
   the later-preimage question, not the one-sided section equality `Delta = v - v* = 0`.
2. It cannot decide `Z_Q`. `Z_Q` is the rational section states on `Sigma`; `Delta` is one-sided.
   An amplitude for `Theta` says nothing about whether a rational section state has `Delta = 0`.
   So r56 is recorded and out of scope; nothing rests on it.

## 8. The beyond-all-orders route: honest status (corrected)

**Theorem 8.1 (finite-order algebraicity, kept).** Fix a rational section state `x'` and rational
`S >= S0`. Each `d_k(x')` lies in a fixed number field `K_x` of finite degree over `Q` (S1-L1
part (d): the field generated by the start's invariants, `sqrt(2K)` and `1/nu`). With
`s = S^(-1/2)`, `s^2 = 1/S`, the set `K_x(s)` is a field of degree at most `2 [K_x : Q]` over
`Q`, and every finite truncation `P_N(x') = sum_{k<=N} d_k(x') S^(-k/2)` lies in `K_x(s)`, hence
is algebraic of degree at most `2 [K_x : Q]`. (Program: field closure, powers of `S^(-1/2)`.)

**Lemma 8.2 (flat ambiguity, kept).** `0` and `g(S) = exp(-S)` both have the zero asymptotic
series at `+infinity` (`S^n e^{-S} -> 0` for every `n`), yet `g != 0`.

**Corrected status of Route R.**

> **Route R.** Decide `x' in Z_Q` by finding a beyond-all-orders term in `Delta` at the section,
> supported at a computable point of `V_inf`, and proving it non-zero.

Route R needs (a) a computable point of `V_inf` (or V-PH, to make the search moot), (b) BS-S with
a non-zero flat part, and (c) a non-vanishing or transcendence theorem for that part.

- (a) and (b) are open (sections 5 and 6). **New:** by Theorem V-FO, (a) is equivalent to "no
  finite `V_N` is empty"; a point of `V_inf` is a limit of points of `V_N`, so the input is a
  definite, in-principle checkable condition, not an infinite-order mystery.
- (c) has no general method. The previous round turned this into the claim that Route R "cannot
  decide `Z_Q`." That is **too strong**: it is a statement about the unavailability of a method,
  not a theorem about the numbers. A specific Borel sum can still be shown transcendental by a
  specific argument; what is true is that finite orders are algebraic (8.1) and the function is
  not determined by finitely many coefficients (8.2), so no *general* coefficient argument
  decides it.

**Honest conclusion.** Route R is **not available** given the current tools; it is not "closed."
What this leaf does close is the *general coefficient route*: no finite number of ladder
coefficients shows `v*` is not algebraic (8.1), and a flat term is invisible to them (8.2).

**What is not closed.** The Liouville-rung route is untouched: it uses `P_N(x') != 0` with a
small remainder and a height bound to conclude `Delta != 0` at a specific rational state.
Theorem 8.1 is exactly what makes that route work. S1-L3's descent and
`b4-x-integration-p2-equality` FR1/D4 are unaffected. This leaf closes the general coefficient
route, not the `Z_Q` problem, and not the generic case `D != 0`.

## 9. The program, and its exact result

`uv run chemlean three_bodies/leaves/b4-p-parabolic-c5-beyond-all-orders-corrected.chem.py`:

    at the first secular order the mean is the secular coefficient: True
    higher orders in the tide enter first at k = 10: True
    a finite truncation lies in one quadratic extension: True
    the l5 magic-angle cascade does not stop by order 8: True
    ...: ok (14 theorems; resting 5 on assumptions)

`uv run chemlean --sorries ...` prints the same and lists **no sorry**. The five theorems resting
on assumptions rest only on `given` inequalities (`m1, m2, a, S > 0`, `0 <= ecc < 1`,
`n1^2 + n2^2 = 1`, `N3 > 0`, `s^2 = 1/S`), not on mathematical hypotheses.

Checked without sorry: the Legendre weights and dipole cancellation; `kappa_2 = 1`,
`kappa_4 >= 1/4`; the origin inside the ellipse and one exact ray; the out-of-plane ray; the
order table at `k0 = 2 l0` for `l0 = 2` to `10`; the phase-free lowest orders; the second-order
entry at `k = 10`; `a_5 = 0`; the exact l5 point (`Q_2 = 0`, `<P_4> = -7/48`, `h rho = 7/72`,
`h^2 rho^2 = (7/72)^2`); `d_4 = 9/16` for the 1:3 binary; and the field closure.

**Not programmed (hand proofs):** Morera analyticity (3.1), the logarithmic lower bound (3.2),
the model structure (4.1), Lemma 4.2, the identity theorem on the circle, Theorem V-FO (Cantor),
and Lemma 8.2. The program is exact algebra only; no float is used anywhere.

## 10. Verdict, joins, sources

| residual | content | status here |
| --- | --- | --- |
| `p-parabolic-r52` | H-RA / Prop. S | **closed**: complete hand proof, section 3; algebra checked |
| `p-parabolic-r53` | H-IBP / Prop. F | **closed for `l0 <= 4`** (Thm F-4, true problem); model closed; residual H-IBP-NL for `l0 >= 5` |
| `p-parabolic-r54` | V-PH | **reduced to its sharp form** (Thm V-FO: finite-order); decision open, first possible order `N >= 9` |
| `p-parabolic-r55` | BS-S | **open**; vacuous if V-PH holds; independent of the first rung |
| `p-parabolic-r56` | MEL+LW | **recorded**: asserted from unread literature, about `Theta` not `Delta`, out of scope |
| general coefficient route | beyond all orders | **closed**: Thm 8.1, Lemma 8.2; Route R restated as *not available* |

**Joins made by reading (no program checks them):** S1-L1's expansion, energy identity (2.1) and
field statement; S1-L5's order table (H-ORD), H-SEC, the exact l5 point, and the Borel-sum /
Stokes-ray statements; note 16 / H16 only for the compact family `K` and `Sigma = {Delta = 0}`
(not used in Prop. S or Thm F-4); `b4-x-integration-p2-equality` section 5 for the l5 point's
H16 membership. The standard-analysis lemmas 3.1, 3.2, 4.1, 4.2, V-FO and 8.2 are proved in full
above, not joined.

**Sources and read status:**

| source | read status |
| --- | --- |
| `c3-p2-s1-l5-beyond-all-orders-remainder.md` and `.chem.py` | **read in full** |
| `c3-p2-s1-l1-critical-energy-expansion.md` (parts 0 to 6) | **read** |
| `CORE-c3-p2.md`, `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `leaves/README.md` | **read** |
| `b4-p-parabolic-c1`, `-c3`, `-c4` (headers, FR1/descent, the correction) | **read** |
| `b4-x-integration-p2-equality.md` sections 5, 6 | **read** |
| Watson uniqueness, Nevanlinna-Sokal | stated from memory, **not re-read** |
| Lindemann-Weierstrass (behind MEL+LW) | stated from memory, **not read** |
| GMPS 2207.14351, BFM, McGehee, Chazy, Marchal-Saari, Pila-Wilkie, van der Hoeven | **not read**; named only, nothing here rests on them |

**What is left, most useful first:**

1. **H-IBP-NL (`l0 >= 5`)**: whether `<a_{k0}>` stays non-zero when second-order-in-tide terms
   enter at `k = 10`. This is what makes Prop. F fully unconditional.
2. **V-PH at finite order**: find `N` with `V_N = empty` (which would prove V-PH), or exhibit a
   point of `V_N` for every `N` (which by Thm V-FO proves `V_inf != empty`). The l5 family pushed
   to `k = 9, 10` is the cheapest test.
3. **BS-S**: the borderline Watson case for the one-sided Borel sum; needed only if `V_inf` is
   non-empty.
4. If MEL+LW is ever to be used, **read a source**; as recorded it is about `Theta`, not `Delta`.

`status = proved-conditional`, `strict_closed = false`. No theorem is weakened and no case is
dropped.

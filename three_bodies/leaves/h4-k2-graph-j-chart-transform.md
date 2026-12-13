# h4-k2-graph-j-chart-transform. The h41 graph transform in the `j = t/d` chart

Lemma `h4-k2-graph-j-chart-transform` (new math, third pass). It serves the core
k2-graph of node H of [LEAF_B.md](../../LEAF_B.md) (H41; note 184 section 3). Program:
[h4-k2-graph-j-chart-transform.chem.py](h4-k2-graph-j-chart-transform.chem.py).

**Status: refuted. Strict closure: no.** The lemma's conclusion is false in the literal
`j = t/d` chart, and the failure is *structural*, not a size effect. h41's A2 is a
statement about the base map `F`: `F - id` has derivatives of orders 1 to 6 of norm at
most `C p^9`, with `C` free of `p` and `d`. In the `j` chart the `(lambda, j)` entry of
`D(F - id)` is `d_j omega = Omega'(j)`, and by note 184 `|Omega'|` is comparable to
`p^-3 d^(-3/2)` on the band. That exceeds `C p^9` for **every** `0 < d <= 1` once `p` is
small, independently of the graph and of the averaging order. So no shrinking of the
forcing can repair it: the failure is in the derivative of the base, not in the size of
what is averaged.

This pass keeps the refutation and, going beyond the previous one, settles the
relationship between the two bookkeepings that the earlier drafts kept apart:

1. **The chart-scale inequality (section 2).** In a chart `T = t/L` the shear row of
   `D(F - id)` is `L omega_t`, so h41's A2 is possible with a `d`-free constant exactly
   when `L <= C0 p^12 d^(5/2)`. The `j` chart has `L = d`; its A2 constant is
   `p^-12 d^(-3/2)`, which is not a fixed number. The p0-ledger chart
   `L = c p^12 d^(5/2)` sits exactly at the threshold, so the inequality is sharp.
2. **The obstruction is not removable by averaging (section 3).** A2 is a property of
   `F`, so it is unaffected by the averaging order `N` that controls `r(x,0) = O(p^N)`.
3. **An exact model (section 4).** A map of the h41 form with A1, A3 to A6 holding with
   `d`-free constants (only A2 fails) has an explicit invariant graph whose `C^5(lambda,j)`
   norm is `eta kappa^-6 p^-45 d^(-15/2)`; its ratio to the claimed bound `C p^(N-5)` is
   `p^-40 d^(-15/2) > 1` for every fixed `N`. The lemma's conclusion is therefore not a
   consequence of A1, A3 to A6.
4. **The `d`-loss is one physical quantity, not two (section 5).** The `j` chart loses
   `d^(-15/2)` in `C^5(lambda,j)`; the physical norm `C^5(lambda,t)` multiplies that by the
   five `t`-derivatives `d^-5`, giving `d^(-25/2)`. The fine chart pays the same `d^(-25/2)`
   directly as its conversion factor. Both are the fifth power of the *same* physical ratio,
   `(omega_t/(kappa p^5))^5 = p^-40 d^(-25/2)`. So the `d`-power is **not** a chart
   artefact: it is present in every chart. What a chart decides is only whether h41's A2
   machinery (Lemmas A and B) applies. This corrects the previous version's remark that
   "the `d`-loss is chart-specific"; the sharp statement is that the loss is physical and
   is beaten only by the exponential restoration rate, under the margin (7).

The correct route to S4 is therefore the fine chart of the sibling leaf
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) and
[h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md) (note 185 section 5's
`eps^12` rescaling or the p0-ledger threshold chart). There A2 holds with `d`-free
constants, and the physical `d^(-25/2)` is beaten by the exponential restoration
`exp(-b0/p^3)` under a fixed scalar condition on the H6 parameters, not on `d`. The `j`
chart never reaches A2, so S4 is served by a *different* chart, and `S4(EXCL)` stays open
(H-ROUND3 obligation 7) for the other reasons named there.

## Sources, read or quoted

* [Note 184](../notes/184-b-polar-band.md), sections 1 and 3. **Read in this worktree.**
  Section 1 gives the band `t in [2d,5d]` and the action coordinate `t = (I-1)/p^2`. Section
  3 gives the chart `T = t/p^12`, the map `x_+ = F(x,y)`, `y_+ = D(T) y + r(x,y)`, the twist
  `p^3 omega -> Omega_0(t) = K(rho/(2t))^(3/2)` with "its derivative in `t` never vanishes
  in the band", the derivative bounds of `F - id` as `O_d(p^9)` (a `d`-dependent constant),
  and the graph iteration, which ends with an `O_d(p^J)` bound for any fixed `J`. The labels
  A1 to A6 and the explicit conversion `J = N-65` are h41's, not the note's.
* [Note 185](../notes/185-b-shrinking-band.md), sections 4 and 5. **Read in this worktree.**
  Section 4 gives the twist formula (5), its derivative bound through eight `j,z`
  derivatives, the absolute twist `p^-3 d^(-3/2)`, and the restoration error
  `C eps^-B exp(-b0/p^3)` (equation (6)). Section 5 rescales the base `j` by `eps^-12`, reads
  the base derivative as `O(eps^9) = O(p^9 d^9)`, and chooses the cutoff `a` so small that
  the margin `a(B+J+10) < b0` holds. Its A2 bound `p^9 d^9` is looser than this leaf's
  `p^9 d^(21/2)`; both are at most `p^9`, so both are admissible.
* [h41-graph-transform-gap](h41-graph-transform-gap.md), all. **Read in this worktree.**
  The statement, A1 to A6, Lemmas A and B, the `C^0` contraction, the `C^5` limit, and
  `J = N-65`. Section 1 writes the twist size `p^-3` under A1 and the derivative bound
  `C p^9` under A2.
* [r2-g2-p0-ledger-h41-h43](r2-g2-p0-ledger-h41-h43.md), section 3. **Read in this worktree.**
  The chart `T = t/ell`, `ell = c p^12 d^(5/2)`, its check `b2 = 0`, the per-order A2
  counts, and "nothing in the graph transform fixes the scale `p^12`". This is
  the scale-optimal chart; the present necessity shows it is sharp.
* [h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md), sections 2, 3 and 4.
  **Read in this worktree.** Its master (2) `A2 constant = L p^-12 d^(-5/2)` is exactly
  section 2 below, and its master (3) `(2/kappa) E L^-5 p^-5` and condition (4)
  `a(N_av+B+c) < b0` are section 5's condition (7). It names the literal `j` chart as
  refuted for A2 (its section 2, first chart row) and the `eps^12` / threshold charts as
  admissible. Used as a cross-check, not a premise.
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) (the sibling round-4 leaf),
  sections 1 to 4. **Read in this worktree.** It runs the transform in note 185's `eps^12`
  chart, verifies A1 to A6 with `d`-free constants (its (7) has the positive `d^(3/2)`
  sign), and concludes `||z - z_*||_{C^5(lambda,t)} <= C p^(N_av-65) d^(N_av-70)` (its
  (17)), conditional on ROWS. Its program fails at line 127
  (`cannot show 'p^65 - p^65 d^65 >= 0'`), so its A1 to A6 verification is written but not
  machine-checked as it stands.
* [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md) and
  [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md).
  **Read in part in this worktree** (head and the cited sections). The `(lambda, r)` shear
  chart, its unit advance derivative, the `C^1` condition `M(||e1||_C1 + ||e2||_C1) <= 1/12`,
  and the decision that the sup-only condition `M sup|e2| <= 1/12` is false for a general
  map but follows from area preservation with zero flux. Used for the candidate route of
  section 6, marked open.
* [CORE-H-k2-graph](CORE-H-k2-graph.md), [H-ROUND2](H-ROUND2.md), [H-ROUND3](H-ROUND3.md).
  **Read in this worktree.** The record that the `j` chart is refuted, that `S4(EXCL)` "is
  not proved" (H-ROUND3 obligation 7), and that `kappa` is mass-only (`1 - e` is the
  `d`-small quantity).
* Hirsch-Pugh-Shub, Fenichel, Faa di Bruno, Arzela-Ascoli. **Named only. Not read, not
  used as proof.** The iteration is h41's; this leaf uses only its scalar bookkeeping.

No external paper is used. A float run is used nowhere; no number here comes from a run.

## Joins that no program checks

* **J1 (twist).** `Omega(j) = p^-3 d^(-3/2) P(j)(1+R(j))` with `P, R` and their
  `j`-derivatives bounded independently of `p, d` (note 184 section 3; note 185 section 4
  formula (5), quoted). Hence `Omega_j ~ p^-3 d^(-3/2)` and, since `Omega'` does not
  vanish on the band, `|Omega'| >= m0 p^-3 d^(-3/2)`. Read, not rederived.
* **J2 (hyperbolicity).** `1 - D = kappa p^5` with `kappa` mass-only, and the band has
  `e(t) >= 1/2`. Read from the p0-ledger (K-unif) and the uniformity-decision leaf section
  3, with the corrected reading of note 184 (`1 - e` is order `d`, not `e`).
* **J3 (the A2 chart-row).** h41's A2 chart-row is the shear row, and the `y`-row
  `d_y F_lambda` is small on the `C^6` ball. A2 is thus a property of `F` alone. Read from
  h41 section 1 and note 184 section 3.
* **J4 (shear chart).** The `(lambda, r)` chart, its unit advance derivative, and the
  relative condition. Read in part from the r3 leaves, not rederived; the graph transform in
  that chart is *not* shown. The sup-only form `M sup|e2| <= 1/12` is false for a general map
  (r3-k2-graph-decision-relative-hypothesis section 1); what the r3 leaves need is the `C^1`
  condition `M(||e1||_C1 + ||e2||_C1) <= 1/12`, and on an area-preserving map with zero flux
  `sup|e2|` is controlled by the flux.
* **J5 (the `C^5` conversion).** Five `t`-derivatives cost `L^-5`, and the
  normal-displacement scale cancels between the graph size and `z - z_*` (h41 section 6;
  hand chain rule). The exact power of the `y`-scaling is not settled in the tree (h41
  section 6 and r2-g2 section 6 read it differently); it changes a fixed mass constant,
  not the `d`-exponent, and section 5 shows the `d`-exponent is fixed regardless.
* **J6 (the margin).** The exact restoration error is `E = C eps^-B exp(-b0/p^3)` with a
  `d`-free rate `b0`, and the H6 cutoff `a` satisfies `a(B+J+10) < b0` at the floor (note
  185 section 5, quoted; the sibling leaf's D4). This is the margin the corrected chart
  needs; whether the H6 band's `a` meets it is not rechecked here.

## 1. The claim, and what "the `j` chart" means

The lemma claims: in `(lambda, j = t/d)` the h41 graph transform has contraction margin
`kappa p^5` and fixed-point size `rho_* = (2C/kappa) p^(N-5)` with `C` and `kappa` free
of `d`, and `j`-derivatives cost no power of `1/d` (`d_j = d d_t`, `d <= 1`); hence
`||h_inf||_{C^5(lambda,j)} <= C p^(N-5)`, uniformly in `d`.

"**The `j` chart**" is read here as the literal chart `T = j` (no base rescaling). This is
the chart the task text describes ("run the h41 graph transform in the `d`-free `j = t/d`
chart instead of `T = t/p^12`"). The ambiguity is real and is flagged by
[h4-k2-graph-uniformity-decision](h4-k2-graph-uniformity-decision.md): "the `j`-chart must
be read as a chart built on `j` **and** rescaled by `eps^-12`". Section 6 below treats that
rescaled reading separately; it is the sibling leaf's chart, and it is the one that works.
The literal chart does not, and sections 2 to 4 refute it.

## 2. The chart algebra: the shear derivative, and the sharp threshold

**Setting.** `x = (lambda, T)` on the cylinder, `T = t/L`, `y` in `R^4`, and
`x_+ = F(x,y)`, `y_+ = D(T) y + r(x,y)`. The band is `t in [2d,5d]` (note 184 section 1),
so `j = t/d in [2,5]`.

**The shear.** The `lambda` row of `F - id` is `omega(t) = p^-3 Omega_0(t)(1+o(1))` with
`Omega_0(t) = K(rho/(2t))^(3/2)` (note 184 section 3; note 185 section 4, quoted). On the
band `t in [2d,5d]`,

    omega ~ p^-3 d^(-3/2),    omega_t = p^-3 Omega_0'(t),    m0 d^(-5/2) <= |Omega_0'| <= M0 d^(-5/2),

with `m0 = (3/2)K(rho/2)^(3/2) 5^(-5/2) > 0` and `M0 = (3/2)K(rho/2)^(3/2) 2^(-5/2)`
(the derivative does not vanish; `J1`). In a chart `T = t/L`, `dt/dT = L`, so

    (the (lambda, T) entry of D(F - id)) = L omega_t.                          (1)

**Theorem (sharp A2 condition).** *If h41's A2 holds with a constant `C0` free of `p` and
`d`, then necessarily*

    L <= C0 p^12 d^(5/2).                                                       (2)

*Proof.* A2 requires the entry (1) to be at most `C0 p^9`. By `J1`,
`|omega_t| >= m0 p^-3 d^(-5/2)`. So `C0 p^9 >= L m0 p^-3 d^(-5/2)`, i.e.
`L <= (C0/m0) p^12 d^(5/2)`; absorb `m0` into `C0`. QED

Equivalently, A2's constant is `L p^-12 d^(-5/2)` up to `m0, M0`. The program checks (1),
the constant, the necessity, and the four charts
(`in_a_chart_T_equals_t_over_L_the_shear_row_derivative_is_L_times_omega_t`,
`A2_in_a_chart_T_equals_t_over_L_has_constant_L_p_minus_twelve_s_minus_five`,
`the_chart_scale_necessary_condition_for_A2`).

| chart | `L = dt/d(chart)` | shear chart-derivative | A2 constant |
|---|---|---|---|
| `j = t/d` | `d = s^2` | `p^-3 d^(-3/2)` | `p^-12 d^(-3/2)` |
| `T = t/p^12` (h41, note 184) | `p^12` | `p^9 d^(-5/2)` | `d^(-5/2)` |
| `T = t/ell`, `ell = c p^12 d^(5/2)` (p0-ledger) | `c p^12 d^(5/2)` | `c p^9` | `c` (mass) |
| `T = j/ell`, `ell = (p d)^12` (note 185) | `p^12 d^13` | `p^9 d^(21/2)` | `d^(21/2) <= 1` |

The program checks each row.

* **`j` chart, `L = d`.** (2) reads `1 <= C0 p^12 d^(3/2)`, i.e. `d >= (1/C0)^(2/3) p^-8`,
  which exceeds `1` for `p < C0^(-1/12)`. So A2 fails for **every** `0 < d <= 1` once `p`
  is small, not merely for small `d`. The A2 constant is `p^-12 d^(-3/2)`; for every fixed
  `C0` and every `s <= 1`, `C0 p^12 s^3 < 1` gives `p^-12 s^-3 > C0`
  (`the_j_chart_A2_constant_is_p_minus_twelve_d_minus_three_halves`,
  `the_j_chart_A2_constant_exceeds_every_fixed_bound`). The lemma's conclusion
  `||h_inf||_{C^5(lambda,j)} <= C p^(N-5)` is therefore false in the `j` chart.
* **h41's own chart, `L = p^12`.** (2) reads `d >= (1/C0)^(2/5)`, a fixed threshold; below
  it A2 fails. This is the known nonuniformity (note 184's `O_d`, r2-g2 `b2 = 5/2`), and
  it is why the `T = t/p^12` chart alone reaches only `d >= const p^(8/5)`.
* **Threshold chart, `L = c p^12 d^(5/2)`.** (2) holds with equality: the chart sits exactly
  at the threshold and its A2 constant is the mass constant `c`. So (2) is **sharp**.
* **Note 185's chart, `L = p^12 d^13`.** `d^13 <= d^(5/2)` for `d <= 1`, so (2) holds a
  fortiori; its A2 constant is `d^(21/2) <= 1`.

The lemma's reasoning is backwards. It reads `d_j = d d_t` and concludes that `j`-derivatives
are cheap, so the `p^12`-per-derivative loss of the `T` chart becomes `p`-free. But the thing
differentiated, `omega(t)`, varies by `O(omega) ~ p^-3 d^(-3/2)` over the whole band (a
`t`-range `~ d`), and the `j` chart compresses that range to `[2,5]`, an interval of length
`3`. So the shear's `j`-derivative is `~ omega` itself, and A2 needs it at most `C p^9`,
which fails since `p^-3 d^(-3/2) >= p^-3 -> infinity`.

## 3. The obstruction is structural, not a size effect

**Theorem (the base is never close to the identity in the `j` chart).** *A2 is a hypothesis
on `F` alone. In the `j` chart the `(lambda, j)` entry of `D(F - id)` is `Omega'(j) + d_j
e1`, where `|Omega'| >= m0 p^-3 d^(-3/2)` and `|d_j e1| = O(p^N)` is the restoring
remainder. Hence for small `p`*

    ||D(F - id)||_{C^1} >= (1/2) m0 p^-3 d^(-3/2)  >>  p^9,                     (3)

*independently of the graph `h` and of the averaging order `N`.*

*Proof.* `F - id = (omega, 0) + (e1, e2)`; the `(lambda, j)` entry is
`omega_j + d_j e1 = Omega'(j) + d_j e1`. By `J1`, `|Omega'| >= m0 p^-3 d^(-3/2)`, and
`|d_j e1| <= C p^N` for every fixed `N` (`J6`). For small `p`, `p^N << p^-3 d^(-3/2)`
(any fixed power of `p` is beaten by `p^-3`), so the entry is at least
`(1/2) m0 p^-3 d^(-3/2)`. QED

This is the whole obstruction in one line. h41's Lemma A uses A2 to get the composition
factor `1 + 300 e` with `e = C p^9`, and Lemma B needs `||D(f_h - id)|| <= e`; both need
the base map close to the identity, i.e. `e <= 1/100`. In the `j` chart (3) holds with a
lower bound that is **not small at all**, and it is a property of `F`, not of `r(x,0)`.
Enlarging the averaging order `N` shrinks `r(x,0) = O(p^N)` but leaves (3) unchanged. So
the `j` chart cannot be repaired by any `N`: the lemma's premise ("`d` enters only through
the twist prefactor `omega0 ~ p^-3 d^(-3/2)`") is right about the twist's *value* (A1
allows a shift of size `p^-3`) and wrong about its *derivative*, which is what A2 bounds.

The program checks the two pieces and the composition
(`the_lambda_row_derivative_is_the_twist_derivative_plus_a_small_remainder`,
`no_forcing_size_makes_the_base_map_close_to_identity_in_the_j_chart`).

## 4. The exact model: the lemma's *conclusion* fails

Section 3 shows A2 fails. That already invalidates the lemma's derivation. This section
shows the conclusion is false too, for a genuine map of the h41 form.

**The model.** On `S^1 x R x R^4`, split the four normal components into a stable pair and
an unstable pair, and take

    M(lambda, j, y) = ( lambda + Omega(j),  j,  D y + eta sin(2 pi lambda) ),

with `Omega(j) = p^-3 d^(-3/2) g(j)`, `g' >= m0 > 0` on `[2,5]` (so
`Omega' >= m0 p^-3 d^(-3/2)`, matching `J1`), `eta = C p^N`, and `D` diagonal with the two
stable entries `1 - kappa p^5` and the two unstable entries `1/(1 - kappa p^5)` (the
reciprocal gap `1 + kappa p^5 + O(p^10)`, exactly as A3 asks).

**A1, A3 to A6 hold with `d`-free constants.** A1: `F - id = (Omega(j), 0)` is bounded
(extend `Omega` constant outside a slightly wider band). A3: `D` is diagonal, its two
stable entries are exactly `1 - kappa p^5` and its two unstable entries are exactly
`1/(1 - kappa p^5)`, all with zero derivatives. A4: `r = eta sin(2 pi lambda)`, so
`||r||_{C^7} = (2 pi)^7 eta <= C' p^12` for `eta <= C p^12`. A5: `r(x,0) = eta sin`, so
`||r(x,0)||_{C^6} = (2 pi)^6 eta <= C' p^N` for `eta = C p^N` (`N >= 12`). A6: `p <= p0`.
**Only A2 fails**, by (3).

**The invariant graphs.** For a stable component (`D_s = 1 - kappa p^5`) put

    h_s(lambda, j) = sum_{k>=1} D_s^(k-1) eta sin(2 pi (lambda - k Omega(j)));      (4)

re-indexing gives `h_s(lambda + Omega(j), j) = sum_{m>=0} D_s^m eta sin(2 pi (lambda - m
Omega(j))) = D_s h_s(lambda, j) + eta sin(2 pi lambda)`. For an unstable component
(`D_u = 1/(1 - kappa p^5) > 1`) put

    h_u(lambda, j) = - sum_{k>=0} D_u^(-(k+1)) eta sin(2 pi (lambda + k Omega(j)));

the same shift gives `h_u(lambda + Omega(j), j) = D_u h_u(lambda, j) + eta sin(2 pi
lambda)`. Each is the unique bounded invariant graph of its one-dimensional equation: two
bounded solutions differ by a bounded `delta` with `delta(lambda + Omega(j)) = D
delta(lambda)`, and iterating `n` times gives `delta(lambda + n Omega(j)) = D^n delta(lambda)`
with `D^n -> 0` (`D = D_s`, or `D = D_u^(-1)` after dividing). So the four-component graph
`h` is the unique bounded invariant graph, and `||h||_{C^5(lambda,j)}` is the maximum over
its components. The finite geometric sums are checked by the program
(`the_model_graph_satisfies_the_invariance_equation`).

**Its size and its blow-up.** For either pair `|1 - D| ~ kappa p^5` (`|1 - D_s| = kappa p^5`
and `|1 - D_u| = kappa p^5/(1 - kappa p^5) ~ kappa p^5`), and `|h| <= eta/|1 - D|`,
`|d_j h| <= eta 2 pi |Omega'|/|1 - D|^2`, so

    |d_j h| / |h| = 2 pi |Omega'|/|1 - D| ~ p^-8 d^(-3/2)/kappa,                  (5)

the `C^1` norm exceeding the `C^0` size by (5)
(`the_model_graph_j_derivative_ratio_is_the_twist_over_the_margin`). Five chart derivatives
therefore carry `(Omega'/(kappa p^5))^5`, and with `Omega' = m0 p^-3 d^(-3/2)`,

    ||h||_{C^5(lambda,j)} >= c (eta/(kappa p^5)) (p^-8 d^(-3/2)/kappa)^5
                          = c eta kappa^-6 p^-45 d^(-15/2).                        (6)

The lower bound is attained, not merely formal. The image `Omega([2,5])` is an interval of
length `>= 3 m0 p^-3 d^(-3/2) > 1`, so it contains an integer `q`; fix `j_0` with
`Omega(j_0) = q`. There every term of the stable series has the same phase
`2 pi (lambda - k q) = 2 pi lambda`, and `d_j^5 h_s(lambda, j_0) = (-2 pi Omega')^5
cos(2 pi lambda) sum_{k>=1} k^5 D_s^(k-1)`, with `sum_{k>=1} k^5 D_s^(k-1) >= c (1 -
D_s)^-6 = c (kappa p^5)^-6` (the terms with `k <= (1 - D_s)^-1`). Choosing
`cos(2 pi lambda) = +-1` gives (6) up to the fixed factors.

**The lemma's conclusion fails.** Compare (6) with the lemma's claimed bound `C p^(N-5)`,
writing `eta = C p^N`: the ratio is `p^-40 d^(-15/2)` times mass constants, and `p^-40 > 1`
(for `0 < p < 1`) times `d^(-15/2) >= 1` (for `0 < d <= 1`) gives `p^-40 d^(-15/2) > 1`.
So `||h||_{C^5(lambda,j)} > C p^(N-5)` for **every** fixed `N`, however large
(`the_model_graph_C5_ratio_is_p_minus_forty_d_minus_fifteen_halves`,
`s_to_the_minus_fifteen_is_at_least_one`,
`the_model_graph_exceeds_the_lemmas_bound_for_every_order`). Hence the lemma's conclusion is
not a consequence of A1, A3 to A6: A2 is the missing and, in the `j` chart, unsatisfiable
hypothesis.

The model satisfies the twist structure the lemma names, with the same `j`-derivative
`~ p^-3 d^(-3/2)`, so this is not an artefact of a toy potential: it is the direct
consequence of putting a band-length-`3` `j` chart on a twist that varies by `p^-3 d^(-3/2)`.

## 5. The `d`-loss is one physical quantity, not a chart artefact

The previous version read the `j` chart's `d^(-15/2)` and the fine chart's conversion as two
different losses, and concluded the `d`-loss was "chart-specific". It is not. The two counts
are the same number, and this settles the relationship between sections 2 and the correction.

**The identity.** Write the shear's *physical* ratio, `R = omega_t/(kappa p^5)`. By `J1`
(`omega_t = p^-3 Omega_0'`, `|Omega_0'| ~ m0 d^(-5/2)`) and `J2`, up to mass constants

    R = m0 kappa^-1 p^-8 d^(-5/2),   so   R^5 = m0^5 kappa^-5 p^-40 d^(-25/2).     (7)

`R` is a product of physical quantities: the twist's `t`-derivative and the contraction
margin. In the `j` chart, the graph's `j`-derivative ratio (5) is `2 pi |Omega'|/(kappa p^5)
= 2 pi d R` (since `Omega' = d omega_t`, `t = d j`), so five `j`-derivatives carry
`(d R)^5 = d^5 R^5`, and `||h||_{C^5(lambda,j)} = (eta/(kappa p^5)) (2 pi d R)^5`, which is
(6) since `d^5 R^5 = p^-40 d^(-15/2) m0^5 kappa^-5`. Passing to `z - z_*` and the physical
norm `C^5(lambda,t)` multiplies by the five `t`-derivatives `d^-5` (`d_t = d^-1 d_j`). The
`d^5` of the `j`-derivative ratio and the `d^-5` of the conversion cancel, leaving `R^5`:

    ||z - z_*||_{C^5(lambda,t)} ~ (eta/(kappa p^5)) (2 pi R)^5 = (eta/(kappa p^5)) (2 pi)^5 m0^5 kappa^-5 p^-40 d^(-25/2).  (8)

Equivalently, `d^-5` times the `j`-chart loss `d^(-15/2)` equals `d^(-25/2)`, and in the fine
chart the conversion factor is `L^-5` with `L = C0 p^12 d^(5/2)`, i.e. `L^-5 = C0^-5 p^-60
d^(-25/2)`, the same `d^(-25/2)`. The program checks (7) and (8)
(`the_physical_shear_ratio_is_p_minus_eight_d_minus_five_halves`,
`the_j_chart_loss_became_the_fine_chart_loss`, `the_chart_scale_cancels_in_the_physical_norm`).

**Consequence.** The `d`-power `d^(-25/2)` is present in **every** chart. A chart decides
only whether h41's A2 machinery (Lemmas A and B) applies, i.e. whether the proof *runs*; it
does not change the physical loss. So the honest statement is not "the `j` chart's loss is
chart-specific" but "the loss is physical and every chart carries `d^(-25/2)`; the fine
chart is the one on which h41's proof runs, because there A2 holds".

**The loss is beaten by the restoration rate, under one margin.** The forcing is the
restoration error `E = C eps^-B exp(-b0/p^3)` with `eps = p d` (`J6`), so the physical
`C^5(lambda,t)` error carries

    E (2 pi R)^5/(kappa p^5) = C eps^-B exp(-b0/p^3) . (2 pi)^5 m0^5 kappa^-5 p^-45 d^(-25/2)
                             = C (2 pi)^5 m0^5 kappa^-6 p^(-B-45) exp(-(b0 - a(B + 25/2))/p^3),   (9)

writing `d = exp(-a/p^3)` and `eps^-B = p^-B exp(aB/p^3)`. This is a fixed `p`-power,
free of `d`, exactly when

    b0 > a (B + 25/2).                                                          (10)

(`the_threshold_margin_is_b_zero_above_a_fixed_multiple_of_a`). This is the same condition
as the uniformity-decision leaf's (4) and the sibling leaf's `a(B+Q+1) < b0`, its constant
differing only by the fixed bookkeeping integer. Note 185 section 5 meets (10) by choosing
`a` small; the H6 cutoff `a` is free, so (10) holds whenever `b0 > 0` is a mass constant.
So the corrected route serves S4 **iff** the restoration rate is a positive mass constant —
a condition on the H6 parameters `(a, b0, B)`, not on `d`.

## 6. The corrected chart, and the shear chart

**The corrected chart.** Making A2 `d`-free forces the chart fine (`L` small, (2)), and (10)
is the price. The sibling leaf's note 185 chart `T = j/ell`, `ell = (p d)^12`, and the
p0-ledger threshold chart `L = c p^12 d^(5/2)` both work: there A2 holds with `d`-free
constants (the sibling leaf's (7), with the positive `d^(3/2)` sign), and (10) makes the
`d^(-25/2)` a `p`-power. This is
[h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md)'s result, **conditional on
ROWS**; its program does not currently run (section "Sources"). It is read here, not
reproved.

**The shear chart is a candidate, not a closed route.** The genuinely different idea is the
`(lambda, r)` chart of the r2/r3 leaves, `r = omega0(j) + e1 - n - gamma0`. There the twist
becomes the coordinate: the lifted `lambda` advance is `lambda + n + gamma0 + r`, whose chart
derivative is `1` (`the_shear_chart_advance_has_unit_derivative`), so A2's shear row is no
longer the problem. But the conversion back to `j` multiplies each `j`-derivative by
`r_j = omega0' = m0 p^-3 d^(-3/2)`, so five carry
`(omega0')^5 = m0^5 p^-15 d^(-15/2)`: the same `d^(-15/2)` that the `j` chart's A2 carried
reappears in the change of coordinate. The shear chart **relocates** the `d`-loss from A2
into the conversion; by (8) the physical loss is `d^(-25/2)` again, so it neither creates nor
removes it (`the_shear_chart_conversion_back_to_j_carries_the_twist_derivative`). Whether
this chart, run as a genuine fixed-point argument, gives a `d`-free bound is **not** settled
here. Its condition is relative, with `M = m0 p^-3 d^(-3/2)`: the arithmetic
`2 M (kappa p^5/(2M)) = kappa p^5` is checked
(`the_shear_chart_graph_transform_needs_a_relative_condition_not_an_absolute_one`). But the
sup-only form `sup|e2| <= kappa p^5/(2M)` is not sufficient for a general map; the r3 leaves
need the `C^1` condition `M(||e1||_C1 + ||e2||_C1) <= 1/12`, and on an area-preserving map
they control `sup|e2|` through zero flux (`J4`,
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md)).
This route is flagged for the parent; it is an open reduction, not closure.

## 7. Consequences for the parent

1. **The `j` chart is refuted, sharply.** In `T = j` the h41 A2 constant is `p^-12 d^(-3/2)`,
   not a fixed number, and the transform's `C^5(lambda,j)` bound is `rho_* p^-40 d^(-15/2)`.
   The lemma's conclusion `||h_inf||_{C^5(lambda,j)} <= C p^(N-5)` is false, for every
   `0 < d <= 1` once `p` is small. The failure is structural (section 3), so it is not
   repairable by any averaging order.
2. **The precise obstruction is a chart-scale inequality.** Any chart with
   `L = dt/dT > C0 p^12 d^(5/2)` fails A2; the achievable charts are those with
   `L <= C0 p^12 d^(5/2)`. The `j` chart (`L = d`) and note 184's `T = t/p^12` chart
   (`L = p^12`) fail; the p0-ledger threshold chart (`L = c p^12 d^(5/2)`) is scale-optimal
   and sharp, and note 185's chart (`L = p^12 d^13`) is finer and valid.
3. **The `d`-loss is physical, not chart-specific (the correction to the previous version).**
   Every chart carries `(omega_t/(kappa p^5))^5 = p^-40 d^(-25/2)` in the physical norm (7),
   (8). The `j` chart shows it in `C^5(lambda,j)` as `d^(-15/2)`; the fine chart shows it in
   `C^5(lambda,t)` as `d^(-25/2)`. They are the same number. What the chart decides is only
   whether h41's proof runs.
4. **The loss is beaten by the exponential restoration, under the margin (10).** At the floor
   `d = exp(-a/p^3)` the loss is `exp(25a/(2p^3))`, which beats every `p`-power
   (`exp_beats_every_power`, sorry); the restoration `exp(-b0/p^3)` beats it exactly when
   `b0 > a(B+25/2)`, which holds for `b0 > 0` mass since `a` is free. So S4 is served by the
   fine chart, not threatened by the `j` chart, and the impossibility witness the task
   anticipated (a genuine `d^(-N(d))` with `N(d) -> infinity`) does **not** materialise —
   consistent with the uniformity-decision leaf's Theorem 1.
5. **But the corrected route is conditional.** It needs the margin (10), the sibling leaf's
   A1 to A6 in the finer chart (whose program does not currently run), and its physical input
   ROWS. `S4(EXCL)` therefore remains **not proved** (H-ROUND3 obligation 7), now with (10)
   named as its analytic condition. This matches [CORE-H-k2-graph](CORE-H-k2-graph.md) and
   [H-CLOSURE](H-CLOSURE.md): "`j`-chart-transform is refuted ... the chart must be note 185's
   `eps^12` rescaling".
6. **The other routes are unaffected.** The drift/flux route of the r3 leaves and the shear
   chart do not run the h41 transform in the `j` chart; nothing here changes them.

## 8. What is not shown, and strict closure

* **J1, J2, J4, J5, J6** are read joins (section "Joins"). J1 and J2 come from notes 184 and
  185 and the p0-ledger; J4 from the r3 leaves; J5 is a hand chain rule; J6 is the sibling
  leaf's D4, read.
* **J3** is read from h41 and note 184.
* **Note 185 sections 4 and 5 and r2-g2 section 3** were read in this worktree this round;
  the values used (`eps^12`, the restoration `C eps^-B exp(-b0/p^3)`, `b0 > 0` mass, the
  threshold `c p^12 d^(5/2)`) are the ones those sources state, and they agree with note 184
  as read.
* **The exact `y`-scaling power.** h41 section 6 and r2-g2 section 6 read it differently, and
  note 184 does write `y = (normal displacement)/p^12`; it shifts a fixed mass constant in
  (9) but, by section 5, not the `d`-exponent. The refutation does not depend on it.
* **The sibling leaf's A1 to A6.** Its argument is read, not rechecked, and its program does
  not currently run. The `j`-chart refutation is unconditional of that leaf.
* **The shear chart's graph transform.** The chart algebra is checked; the transform is an
  open reduction (`J4`), and the r3 relative condition needs the `C^1` bound with area
  preservation and zero flux, not the sup-only bound.
* **The model is a toy.** It shares the `j`-derivative structure of the real twist (which is
  what the lemma's premise invokes) but is not the real return map. It shows the lemma's
  conclusion is not a consequence of A1, A3 to A6; the real map's A2 failure is the content
  of sections 2 and 3.
* **Strict closure is not claimed.** No second agent has checked the whole argument, and six
  joins (`J1` to `J6`) are made only by reading or by hand.

## 9. Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-j-chart-transform.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-j-chart-transform.chem.py

The first prints `not finished (36 theorems; resting 2 on sorry, 31 on assumptions)` and
exits 0. The second lists the two theorems resting on sorry: `exp_beats_every_power` (the
textbook exp-beats-power step) and `open_joins` (`J1` to `J6`). `ruff check` reports "All
checks passed!" and `ruff format --check` reports the file already formatted. No repo-wide
test suite, no `general_theorem --sorries`, and no commit were run, as instructed; the two
files are the ones owned by this leaf.

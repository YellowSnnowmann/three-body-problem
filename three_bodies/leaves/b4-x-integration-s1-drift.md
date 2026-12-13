# b4-x-integration-s1-drift: node S1 assembled — the floor proved, the sharpness and the band split off

Group `x-integration` (cross-node completeness). This leaf assembles **node S1** of
[LEAF_B.md](../../../LEAF_B.md) ("inner passages during an excursion") and separates its three
distinct claims, which the earlier version of this leaf ran together:

* **the floor** — an admitted launch keeps every gap `>= d` over the excursion and the final leg,
  with a fresh re-entry margin `>= 3 j_*/4`. This is node S1's obligation. It is **proved here**,
  in this file, from the tidal bounds, the outer clock, the energy and spin drifts and the loss
  composition. It uses neither the averaging remainder (H3) nor the grazing equality.
* **the sharpness** — the net spin change `ds` has exact size `S^(-3/2)`, so the exponent `5/2` of
  the hand-over is **false**. This is the one place H3 is needed; it is a statement that redirects
  the parent (M1), not a step of the floor.
* **the band** — the launch-admission decision is a three-valued verdict (clear / hit / undecided),
  and its leftover is the exact equality `min_t J = 0`, which is **node P2/P3** (core c3), open.

It covers the audit residuals **x-integration-r29** (S1 DR), **-r30** (the spin/energy drift),
**-r31** (the endpoint hand-over), **-r32** (the compact launch test) and **-r34** (the averaging
remainder), from [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11.

Program: [b4-x-integration-s1-drift.chem.py](b4-x-integration-s1-drift.chem.py). `uv run chemlean`
reports `not finished (20 theorems; resting 3 on sorry, 17 on assumptions)`; `--sorries` lists
exactly **one** named step, H3, waiting only on `s1_sharpness_redirect` and `s1_drift_assembly` —
**not** on the floor theorem `s1_gap_floor_theorem`, which rests on no sorry. `ruff check` and
`ruff format --check` pass.

**Status: proved-conditional. `strict_closed = false`.** The floor obligation is proved here (hand
proofs of the tidal bounds and the clock, scalar algebra in the program); the sharpness rests on H3;
the band equality is open and handed to node P. No rational start is decided; no tree node is
closed. Under the strict rule (no sorry, no read-only join, no open reduction, second-agent check)
the node is not closed, but it is no longer an assembly over four named sorries.

## 1. The obligation, and the answer in one paragraph

An *admitted* launch at `t0` is a state with `R(t0) = S`, `R'(t0) >= 0`, the inner pair `(i,j)`
nearest, `a(t0)` in `[a_lo, a_hi]`, `0 <= e(t0) <= 1 - eta`, and a **launch margin** `J(t0) >= j_l`,
where (`s = q x u`, `kappa = m_i + m_j`)

    J = |s|^2 - 2 kappa d + kappa d^2/a.

Node S1 asks: **keep every pair gap `>= d` up to re-entry, or for the whole final leg.** With
`S >= S_0 = max(S*, (4 C_L/j_l)^(2/3), 2 a_hi + d)`, the floor holds: every gap stays `> d`, the
pair stays nearest, and at re-entry `J >= 3 j_l/4` — a fresh admitted launch. The final leg is the
same statement with the fixed `Loss` replaced by the vanishing tail. The proof is §2 to §6.

The five obligations the task names are disposed of as follows.

| # | Obligation | Disposition |
| --- | --- | --- |
| 1 | DR for one excursion, exponent `3/2` uniform in `B`, plus J-peri | **proved here**: §2 (J-peri), §4 (clock), §5 (exponents `3` and `3/2`), all free of `B`, `v0`, the outer energy, the duration, the trip index |
| 2 | spin/energy drift over the excursion; H3 and Corollary C at `5/2` | **proved here** for the upper bounds; the `5/2` remainder (H3) is the named input, needed **only** for the sharpness (§7) |
| 3 | endpoint hand-over, exponent `5/2` (`3/2` sharp) | **corrected**: the hand-over holds with `3/2` (§6); `5/2` for the net `ds` is **false** (§7) |
| 4 | exact one-excursion launch test; three-valued grazing band | **proved here**: §8 (trichotomy + regress); the equality `min_t J = 0` is node P2/P3, open |
| 5 | many-revolution averaging remainder `C S^-5/2`, zero-energy / hyperbolic | **proved here** as the order fact (§6, §7): the parabolic tail dominates (`y^3 >= y^4`); the `5/2` remainder is H3, with the hyperbolic/zero-energy case the same statement on the true arc |

## 2. Setting, notation, and J-peri

Units `G` absorbed into the masses. `kappa = m_i + m_j`, `q = x_j - x_i`, `u = q'`, `r = |q|`,
`Y` the far body from the pair centre, `R = |Y|`, `h = Y x Y'`, `v = R'`, `s = q x u`,
`eps = |u|^2/2 - kappa/r = -kappa/(2a)`, `e` the osculating eccentricity, `qp = a(1-e)`,
`qapo = a(1+e)`. `y = S^(-1/2)`, so `S^(-3/2) = y^3`, `S^(-3) = y^6`, `S^(-5/2) = y^5`.

**J-peri (the pericentre threshold).** The launch margin factorises exactly:

    J a = kappa (qp - d)(qapo - d).                                       (F)

*Proof.* `qp + qapo = 2a`, `qp qapo = a^2(1-e^2)`; expand `(qp-d)(qapo-d) = a^2(1-e^2) - 2ad + d^2`
and multiply by `kappa/a`. With `d <= a` and `e >= 0` the factor `qapo - d >= a - d >= 0`, so
**`J >= 0` iff `qp >= d`**; and `qapo - d <= 2a`, so `J <= 2 kappa (qp - d)`, i.e.

    qp - d >= J / (2 kappa).                                              (P)

The true gap obeys `r(t) >= qp(t)` because the pair lies on its own osculating ellipse (join
**J-kepler**), so (P) turns a launch margin into a **gap floor**. This is the corrected `d <= a`
branch of [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md) (the `d <= 2a` form is
false; `CONTINUE.md` records the correction). Program: `J_factorisation`,
`J_sign_rule_and_J_peri`.

## 3. The tidal bounds H1/H2 (inlined)

Take the far body to be 3, `M = m_i + m_j`, `m_tot = M + m3`, `l1 = m_j/M`, `l2 = m_i/M`,
`delta = l2 - l1`. With `F(z) = z/|z|^3`, the equations are

    q'' = -kappa q/r^3 + T,   T = m3[ F(Y - l2 q) - F(Y + l1 q) ],
    Y'' = -m_tot[ l2 F(Y + l1 q) + l1 F(Y - l2 q) ].

**Norms.** `DF(z) = (Id - 3 n n^T)/rho^3` has eigenvalues `1, 1, -2`, so `||DF|| = 2/rho^3`. With
`cc = z.h/(rho|h|)`, `|D^2F(z)[h,h]|^2 = 45 cc^4 - 18 cc^2 + 9` (over `rho^4 |h|^4`) and
`|D^3F(z)[h,h,h]|^2/36 = C3^2 + 2 cc C3 C2 + C2^2`, `C2 = (15cc^2-3)/2`, `C3 = (15cc-35cc^3)/2`
(Gegenbauer coefficients of `(1+2cc t+t^2)^(-3/2)`). Both are `<= 36` and `<= 16` on `|cc| <= 1`
(check the program `tidal_second_derivative_bound`, `tidal_third_derivative_bound`), so
`|D^2F[h,h]| <= 6|h|^2/rho^4` and `|D^3F[h,h,h]| <= 24|h|^3/rho^5`.

**Segment.** For `r <= theta R` and `|s| <= 1`, `|Y + s q| >= R - |s| r >= (1 - theta) R =: s R`.
The offsets used are `-l2, l1`, so `|s| < 1`.

**Taylor.** `F(Y+h) = F(Y) + DF(Y)h + int_0^1 (1-t) D^2F(Y+th)[h,h] dt` gives
`|F(Y+h) - F(Y) - DF(Y)h| <= 3|h|^2/(sR)^4`, and the second-order form gives
`|F(Y+h) - F(Y) - DF(Y)h - (1/2)D^2F(Y)[h,h]| <= 4|h|^3/(sR)^5` (join **J-taylor**).

Applying these to the two offsets (`-l2 - l1 = -1`), with `T0 = m3(3NN^T - Id)q/R^3`:

    |T| <= C1 r/R^3,   |T - T0| <= C2 r^2/R^4,   |Y'' + m_tot N/R^2| <= C3 r^2/R^4,

with `C1 = 2 m3/s^3`, `C2 = 3 m3 (l1^2+l2^2)/s^4 <= 3 m3/s^4`, `C3 = 3 m_tot l1 l2/s^4 <= (3/4)
m_tot/s^4`. The potential `Psi*(q,Y) = int_0^1 T(tq,Y).q dt` satisfies `grad_q Psi* = T` and

    |Psi*| <= C4 r^2/R^3,   |grad_Y Psi*| <= C5 r^2/R^4,   C4 = C1/2 = m3/s^3,   C5 = 3 m3/s^4.

At `theta = 1/2`: `C1 = 16 m3`, `C2 = 48 m3`, `C3 <= 12 m_tot`, `C4 = 8 m3`, `C5 = 48 m3`
(program `tidal_constants_at_half`). Nothing here uses `kappa >= 1/4`, `e in [.1,.9]`, `S >= 1e12`
or `|h| <= 5`; only `r <= theta R` enters. This re-derives, for all masses, the note 87 section 2
force bounds the earlier version took as the read-only join `h1_tidal_bounds`.

## 4. The outer clock (Lemma I, inlined)

`Lambda := 1 - |h|^2/R - R^2 N.U`. With `|h| <= h_max` and `|U| <= C3 r^2/R^4 <= C3 r_max^2/R^4`,

    |Lambda - 1| <= h_max^2/S + C3 r_max^2/S^2 <= 26/S   (S >= S_geo),

so `Lambda >= 1/2 > 0`, and `R'' = |h|^2/R^3 - m_tot/R^2 + N.U = -Lambda/R^2` (join **J-vec**).

**(a) One turn.** `v' = -Lambda/R^2 < 0`: `v` falls strictly, `R` turns at most once, each leg is
monotone.

**(b) Speed drop.** `v v' = -Lambda v/R^2 = Lambda d(1/R)/dt`, so `d(v^2/2) = Lambda d(1/R)`.
Writing `Lambda = 1 + lambda`, `|lambda| <= 26/S`, on a leg the variation of `1/R` is at most `1/S`:

    |v^2 - v0^2 - 2(1/R - 1/S)| <= 104 S^-2.                             (J2)

Three exhaustive cases cover every `v0 >= 0` and every energy sign:
*no turn* — `W v0 <= 2/S + 52/S^2`, so `W <= (3/2) y`; *turn, then return to `S`* — at the turn
`v = 0` gives `v0 <= (3/2) y`, and the return gives `W = v0 + |v(T)| <= 3.2 y`; *turn, read before
the return* — the same `W(t) <= 3.2 y`. So `W <= 3.2 y` **for every `v0`**: a fast launch makes `W`
small, a slow one has `W <= v0` small. This is where note 87 needed `v0 <= 2/sqrt(S)`; it is not
needed.

**(c) Clock.** `dt/R^2 = dw/Lambda` with `w = v0 - v`, so `I_2 = int dt/R^2 <= W/(1 - 26/S) <=
3.3 y`; and `R >= S` gives `I_k <= S^-(k-2) I_2`, in particular `I_3 <= 3.3 y^3`, `I_4 <= 3.3 y^5`.

**(d) Exact radial integrals.** On a monotone leg `|v| dt = |dR|`, so `int |v| dt/R^4 =
(1/3) int |d R^-3| <= (2/3) S^-3`, and `TV(R^-3) <= 2 S^-3`.

The arithmetic (`3.2/(1 - 26/1000) <= 3.3`, `(2/3) + 7 <= 8`) is checked in `outer_clock_constants`.
This is `s1-spin-and-energy-drift-whole-excursion` Lemma I, re-derived; it is the earlier
`true_outer_clock` join, now in-file. The only joins are the vector identity **J-vec** and the
textbook smoothness/extension **J-ode**.

## 5. Theorem A (energy, exponent 3) and the spin upper bound (exponent 3/2)

**Energy.** Along the true motion `eps' = u.T` (the Kepler part cancels), and `T = grad_q Psi*`, so
`d/dt Psi* = u.T + grad_Y Psi* . V` and, exactly,

    eps(t) - eps(t0) = Psi*(t) - Psi*(t0) - int grad_Y Psi* . V dt.

With `|V| <= |v| + |h|/R` (join **J-vec**), §3 and §4 give `|eps - eps0| <= 2 C4 r_max^2 S^-3 +
C5 r_max^2 int |V| dt/R^4 <= C_eps S^-3`, `C_eps = 2 C4 r_max^2 + C5 r_max^2 + O(S^-1/2)`, a
finite constant free of `B`, `v0`, the outer energy and the duration. The exact identity
`kappa (a - a0) = 2 a a0 (eps - eps0)` (from `2 a eps = -kappa`; program `energy_to_axis`) with
`a, a0 <= a_hi` gives the axis drift

    |a - a0| <= C_a S^-3,   C_a = 2 a_hi^2 C_eps / kappa.                (a)

**Spin.** `s' = q x T` (the pair force is central), so `|s'| = |q x T| <= r |T| <= C1 r^2/R^3`
(the factor is `r^2`, not `r`), and `r <= 2 a_hi` gives `|s'| <= C1 (2 a_hi)^2 / R^3`. Then

    | |s|(t) - |s|(t0) | <= |s(t) - s(t0)| <= int |s'| dt <= C1 (2 a_hi)^2 I_3 <= C_s y^3,  (b)

`C_s = 3.3 C1 (2 a_hi)^2`. One-sided, no averaging, free of `B`, `v0`, the outer energy and the
duration (program `spin_upper_bound`). The first step is the reverse triangle inequality and the
second the fundamental theorem of calculus; no derivative of `|s|` at `s = 0` is taken.

## 6. The floor: loss, threshold, re-entry margin

With `s0 = |s|(t0)`, `s2 = |s|(t)`, `s_max = sqrt(kappa a_hi) >= |s|`, (b) gives `s2^2 >= s0^2 -
2 s_max ds`, and (a) gives `kappa d^2/a(t) >= kappa d^2/a(t0) - kappa d^2 da/a_lo^2`. Adding,

    J(t) >= J(t0) - Loss,    Loss = 2 s_max ds + kappa d^2 da/a_lo^2.

With `da <= C_a y^6 <= C_a y^3` (raised from `y^6` using `y <= 1`), `d^2/a_lo^2 <= 1`, and
`ds <= C_s y^3`: `Loss <= C_L y^3`, `C_L = 2 s_max C_s + kappa C_a` (program `loss_composition`).
Now `S^(3/2) >= 4 C_L/j_l` is exactly `Loss <= j_l/4` (program `threshold_gives_the_quarter_margin`),
so

    J(t) >= 3 j_l / 4   at every interior time and at re-entry.           (R)

**The floor theorem.** Given an admitted launch, (P) and (R) keep every gap `> d` and give the
re-entry margin `>= 3 j_l/4`. For the final leg, replace `[t0, t]` by `[t0, infinity)`: every
estimate is an integral of a positive integrand, so it only improves. The program's
`s1_gap_floor_theorem` is exactly this, resting on **no sorry**. The exponent facts are
`fractional_power_orders`: `y^6 <= y^3` (the axis term is dominated) and `y^3 >= y^4 >= y^5` (the
parabolic tail `S^(-3/2)` dominates the hyperbolic `S^(-2)`). Obligation 5's order fact is this
comparison; the `5/2` remainder itself is H3 (§7).

## 7. The sharpness that redirects the parent: `5/2` is false

For a radial launch family (`h0 = 0`, `m = |mu| e0^2 |c0| > 0`) one has
`| |s(T)| - |s0| | >= 3 m S^(-3/2)` over every excursion with turn radius `B >= 2S`
([r2-g1-drift-true-exponent-sharp](r2-g1-drift-true-exponent-sharp.md), from the two-sided Theorem
B). Choosing `S > C/(3m)` (equivalently `C y^2 < 3 m`) makes `C y^5 < 3 m y^3` (program
`five_halves_is_false_for_net_spin`), so

> **`ds <= C S^(-5/2)` is FALSE** for any constant `C`. The exponent `5/2` in the endpoint hand-over
> is not available for the net spin change; `3/2` is the true exponent. Averaging removes only the
> fast inner phase; what survives is the slow secular quadrupole torque `A(t)`, of exact size
> `S^(-3/2)`.

The hand-over needs only `Loss < j_l`, and any `gamma > 0` gives that, so `3/2` suffices. What *does*
hold with `5/2` is the **residual** after subtracting the secular term:

    | |s(t)| - |s0| - (15/2) mu e0^2 G(t) | <= C S^(-5/2),   G(t) = int_0^t (N.i)(N.j) dt/R^3.

This is Theorem B / H3, and Corollary C replaces note 87's quartic by the true integral `G(t)` for
**every** `v0` (not only note 87's strip). The matched constants are `7950` for the `|s|^2` form,
`17000` for the two-sided `|s|` form, `2.2*10^5` for Corollary C
([b4-s1-excursions-sharp-drift-constants](b4-s1-excursions-sharp-drift-constants.md)); the hand
proof is in [r2-g1-drift-averaging-remainder-h3](r2-g1-drift-averaging-remainder-h3.md). This is the
**one** named step of the program, `h3_averaging_remainder`, and it is used **only** by
`s1_sharpness_redirect` — the floor theorem does not use it. So obligation 2's upper bounds are
proved in-file; only its `5/2` remainder and obligation 3's sharpness rest on H3.

## 8. The launch-admission band

The compact leaf [s1-compact-launch-set-interval-validation](s1-compact-launch-set-interval-validation.md)
gives an **exact one-excursion test**: a state at `S >= S1` is admitted if `T1` (local), `T2`
(`eps_bar < 0`, `2|eps_bar| d <= kappa`) and `T3` (`|s0| > Delta_s` and `(|s0| - Delta_s)^2 > g(d)`)
hold, with `Delta_s, Delta_eps = O(S^(-3/2))`; the check is finite. The **failing set** `G` is `T1`
with `T2` or `T3` failing. It is not a case to drop, and it is not part of the floor: a launch with
`J(t0) >= j_l` is admitted by hypothesis (the node's "Assume"), and the floor theorem then applies.

For launches in `G`, the band is a trichotomy at order `k` (`min_w B_k = x`, `c = C_k S^(-(k+1)/2)`),
exhaustive and disjoint (program `band_trichotomy`):

* **CLEAR** (`x > c`): `J > 0` everywhere — a sound gap certificate.
* **HIT** (`x < -c`): `min_t J < 0` — a sound breach certificate.
* **UNDECIDED** (`|x| <= c`): the sign is not decided at order `k`.

The **regress** (program `regress_slope`): `min_w B_k = J0(d) + m_k` with `m_k` independent of `d`,
and `dJ0/dd = -2 kappa (1 - d/a0) < 0`, so the undecided set is a **nonempty** band of width
`Theta(S^(-(k+1)/2))` at every finite order. So no finite order closes the band, and the correct
output is three-valued. In the limit the leftover is exactly `{min_t J = 0}` — the equality
`p_infinity = d`, handed to node **P2/P3** ([CORE-c3-p2.md](CORE-c3-p2.md): decided iff a
computable separation exists; no interval verifier accepts such a start; no rational start decided
either way). The band-cover needs the expansion to converge, not merely decay (J-conv); that is a
named gap in [b4-s1-excursions-grazing-complete-triage](b4-s1-excursions-grazing-complete-triage.md),
inherited here. The equality is **not** a step of the floor.

## 9. Cross-node completeness: residuals, corrections, dependencies

**Residuals covered.** `x-integration-r29` (S1 DR) — §3 to §5, exponent `3/2` uniform in `B` on the
true flow. `-r30` (spin/energy drift) — §5. `-r31` (endpoint hand-over) — §6: the hand-over holds
with `3/2`; `5/2` for `ds` is refuted with a redirect. `-r32` (compact launch) — §8: exact test plus
the three-valued band. `-r34` (averaging) — §7: H3, with the zero-energy/hyperbolic case the same
statement on the true arc and the tail order `y^3 >= y^4` (§6).

**Carried corrections.**

* The far-gap test holds for `d <= a`, not `d <= 2a` (§2; `CONTINUE.md`).
* The re-entry loss is `S^(-3/2)`, not `S^(-2)` (§6, §7).
* The `5/2` endpoint exponent is false for `ds`; `3/2` is sharp (§7).
* **New, recorded here because no old leaf is edited.** `b4-s1-excursions-dr-uniform` §3 writes
  `|s'| <= r |T| <= C1 r/R^3` from the tidal bound `|T| <= C1 r/R^3`; that step drops one factor
  `r`. The correct bound is `|s'| <= C1 r^2/R^3`, hence `C_s = 3.3 C1 (2 a_hi)^2`, larger than the
  leaf's `6.6 C1 a_hi` by a factor `2 a_hi`. It is a **constant** slip, not an exponent error: the
  floor's exponent `3/2`, the threshold shape `S^(3/2) >= 4 C_L/j_l`, and the loss composition are
  all unaffected. §5 uses the corrected `r^2`.

**What still blocks the parent, exactly.**

* **(H3) the averaging remainder.** The one named step of the program. It is needed **only** for the
  sharpness (§7); the floor does not use it. Its own proof rests on the zero-mean Kepler primitive
  `W` (textbook smoothness/compactness, constant not explicit) and the note 87 mean tensor `Mbar`
  (quoted, join **J-mean**).
* **(c3) the grazing equality** `min_t J = 0` (node P2/P3). Open; no rational start decided.
* **(J-conv) the convergence of the band expansion.** If only asymptotic, the undecided branch is
  larger than the tangent set. A real gap, inherited from the triage leaf.
* **(M) a fresh uniform margin at every launch.** S1 produces `3 j_l/4` at one re-entry; the
  encounter must restore `j_l`, and `r2-g1-drift-uniform-S-star` §4 lists this as obligations
  (O1)-(O4) of node M1, not S1. `m1o-no-summable-shortcut` shows no summable shortcut closes it.
* **Standard-fact joins.** `J-vec`, `J-taylor`, `J-ode`, `J-kepler`, `J-mean` (§Sources). The floor
  rests on these; they are textbook and stated, not proved from a named source.

No node of the tree is closed, and `D` remains open.

## 10. Sources, with read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes S, S1, S2, R, M, P), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` §3, §11, `CORE-c1-drift.md`, `CORE-c3-p2.md` | **read** |
| `s1-spin-and-energy-drift-whole-excursion`, `s1-tidal-force-and-potential-bounds-general`, `b4-s1-excursions-true-outer-clock`, `b4-s1-excursions-dr-uniform`, `r2-g1-drift-averaging-remainder-h3`, `r2-g1-drift-true-exponent-sharp`, `b4-s1-excursions-next-order-and-regress`, `b4-s1-excursions-grazing-complete-triage`, `b4-s1-excursions-b4-cert-s1-assembly`, `s1-far-gaps-and-pair-identity` | **read in full** (the parts used are re-derived in §2 to §8, or named) |
| `s1-compact-launch-set-interval-validation`, `s1-escape-and-return-endpoint-hypotheses`, `b4-s1-excursions-sharp-drift-constants`, `b4-s1-excursions-final-tail-p-interface` | **read** (statement and the parts used) |
| `notes/87`, `notes/18`, `notes/16`, `notes/89`, `notes/108`, GMPS, Chazy, McGehee, Herman | **quoted only, not read**; they stand behind H3 and the band only through the sibling leaves above. Nothing in this leaf rests on their wording. |

No float run is used in any claim; every number in the program is an exact rational or an inequality
between exact values. The program re-derives, for all masses, the note 87 section 2 force bounds
(§3) that the earlier version took as the read-only join `h1_tidal_bounds`, and the outer clock (§4)
that it took as `true_outer_clock`.

## 11. What is not claimed

* No rational start is decided, in either direction: the band equality and the rational points of
  `T_d` are open (`CORE-c1-drift`, `CORE-c3-p2`).
* No uniform margin over all trips (M1); the per-trip loss `C S^(-3/2)` is constant in the trip
  index and does not shrink.
* Subtree H is not used and not crossed: S1 is outside the polar band, and the one positive
  isosceles instance is inside H and not shown to be in M1. The H interface is stated, not assumed.
* No proof rule was added to chemlean, and none was weakened. The program uses only `given`, `show`,
  `if` on unknowns, and `sorry`. This leaf edits only its two owned files.

## 12. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-x-integration-s1-drift.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-s1-drift.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-s1-drift.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-s1-drift.chem.py
```

Exact results:

* `uv run chemlean`: prints `Node S1 drift assembly: floor proved in-file; sharpness needs H3; band
  equality is node P`, then `not finished (20 theorems; resting 3 on sorry, 17 on assumptions)`.
  (`not finished` is the expected report when a `sorry` remains; every theorem is `True`.)
* `--sorries`: lists exactly **one** named step, `h3_averaging_remainder`, `waiting for it: theorem
  's1_sharpness_redirect', theorem 's1_drift_assembly'` — it does **not** wait on
  `s1_gap_floor_theorem`, which rests on no sorry.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.chem.py` was **not** run: no file there changed, and the full
  suite belongs to the final judge.

# b4-x-integration-effective-node-computations: the effective computations of the non-H nodes

Group **x-integration**. Covers the computation/textbook residuals **r33** (tidal Taylor
remainder, constants 2, 6, 24), **r38** (Cartesian 3D validated segment floor, its width
recurrence, a cost bound, and the interval-Newton enclosure of the exit time), **r40**
(exit-margin Lipschitz constant with `A(x)` defined), **r42** (r1 parabolic asymptotics, joins
J1-J4), **r43** (later-crossing hypotheses, notes 132/178/182), **r73** (o3 Sitnikov shift
theorem) and **r74** (o4 note-39 `Lam` constant).
Program: [b4-x-integration-effective-node-computations.chem.py](b4-x-integration-effective-node-computations.chem.py).

**Status: proved-conditional, with the two r38 `sorry`s now resolved.** What changed from the
first version of this file, and why it is not the same reduction:

1. **The discrete Gronwall step is no longer a gap.** The first version held the unroll of
   `width(Z_{k+1}) <= (1 + 2 L h) width(Z_k) + 2 C h^{p+1}` as the `sorry`
   `validated_enclosure_width_tends_to_zero`. It is now shown for every number of steps at once
   by the induction rule `repeats` (theorem
   `the_width_recursion_unrolls_for_every_number_of_steps`), carrying the width together with
   the geometric factor `g_{k+1} = r g_k`. The closing comparison `r^N <= e^{2 L T0}` is one
   elementary calculus join, `J-exp`, proved below.
2. **The interval-Newton step is no longer a gap.** The first version held it as the `sorry`
   `exit_time_enclosure_by_interval_newton`, treating the root's existence as needing an
   intermediate-value theorem. It does not: the crossing time `T*` exists by the node's own
   hypothesis (the first transversal crossing). The interval Newton only **encloses** it, which
   is the mean value inequality (join `J-mv`) plus the two scalar facts machine-checked here
   (`the_root_lies_in_the_newton_image`, `the_newton_image_contracts`).
3. **The optional spatial Kustaanheimo-Stiefel `sorry` is dropped.** Form 1 (Cartesian) covers
   `D = 3` verbatim, so the regularised 3D system is not needed; leaving it unwritten does not
   weaken the lemma, it only removes a step nothing uses.

The two remaining `sorry`s are the two genuinely external inputs: the quoted Sitnikov shift
theorem (r73) and the missing explicit note-39 constant (r74). `strict_closed = false`: no
second-agent sound check has run, and `J-exp`, `J-mv`, `J-taylor`, `J-cheb`, `J-r1`, `J-notes`
and the source leaf's continuum joins are the steps the program cannot check. No node is
closed, no case is dropped, no bound is widened. None of the seven pieces depends on subtree
**H**; the H interface is not used anywhere here.

## The seven pieces, their carrying leaves, and this leaf's addition

| residual | piece | carrying leaf (its status) | this leaf adds |
| --- | --- | --- | --- |
| r33 | tidal Taylor remainder, constants 2, 6, 24 | [b4-s1-excursions-tidal-source-audit](b4-s1-excursions-tidal-source-audit.md) (proved, no sorry); source [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) | constant `2` as an inequality (section 1); the J1 link |
| r38 | Cartesian 3D validated segment floor | [b4-s2-tail-validated-segment-and-enclosure](b4-s2-tail-validated-segment-and-enclosure.md) and [s2-validated-segment-floor](s2-validated-segment-floor.md) (proved-conditional, the width unroll a sorry there) | **the machine-checked unroll** (section 2), the closing comparison, the **cost bound**, and the machine-checked **enclosure+contraction** |
| r40 | exit-margin Lipschitz, `A(x)` defined | [b4-m2-transfers-exit-margin-defined-and-lipschitz](b4-m2-transfers-exit-margin-defined-and-lipschitz.md) (proved-conditional, 3 sorries); source [s2-exit-margin-lipschitz](s2-exit-margin-lipschitz.md) | one consolidated statement (section 3) |
| r42 | r1 parabolic asymptotics, joins J1-J4 | [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) (proved, 4 hand joins) | J1 discharged to r33 (section 4) |
| r43 | later-crossing hypotheses | [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) (proved-conditional); [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) | notes 132/178/182 read here (section 5) |
| r73 | o3 Sitnikov shift | [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) (gap, quoted); [b4-o-oscillatory-c5-alekseev](b4-o-oscillatory-c5-alekseev.md) | named sorry, quoted source, and the O1 obstruction (section 6) |
| r74 | o4 note-39 `Lam` constants | [o4-derivative-or-sign-test-checkable](o4-derivative-or-sign-test-checkable.md) (proved-conditional); [b4-o-oscillatory-b3-n39-steps](b4-o-oscillatory-b3-n39-steps.md) | named sorry, missing input, and its source (section 6) |

This leaf owns none of those leaves and edits none of them. It re-derives their computation
content in one program, states each join once, and gives the pieces the fleet had left unsaid
(the cost bound, the machine-checked unroll, the machine-checked interval-Newton enclosure).

## Sources: what was read for this leaf

| Source | Status |
| --- | --- |
| `three_bodies/notes/132-b-integer-crossings.md` | **read in full** (this worktree) |
| `three_bodies/notes/178-b-space-record.md` | **read in full** (this worktree) |
| `three_bodies/notes/182-b-small-spin-transition.md` | **read in full** (this worktree) |
| `three_bodies/notes/39-b-reentry.md` (sections 1-4) | **read in full** (this worktree); its estimate 1 is only a big-O |
| the 13 carrying leaves (b4-s1-excursions-tidal-source-audit, s1-tidal-force-..., s2-validated-segment-floor, b4-s2-tail-validated-segment-and-enclosure, b4-m2-transfers-exit-margin-..., s2-exit-margin-lipschitz, r1-parabolic-asymptotics, r2-hypotheses-at-later-crossings, b4-r-return-later-crossing-joins, o3-sitnikov-prototype-model, o4-derivative-or-sign-test-checkable, b4-o-oscillatory-b3-n39-steps, b4-o-oscillatory-c5-alekseev) | read in full for this leaf |
| `notes/87-b-grazing.md`, `notes/18-b-kepler-mean.md` | quoted by the s1 leaf; **not** read here; nothing here rests on their constants |
| `notes/38-b-critical-time.md` | **grepped, not read in full.** Its bounds use unnamed uniform constants (`C`, "a large constant", line 102 `tau <= C r^(3/2)`, line 208), so note 39 estimate 1's constant is a genuine missing input (r74), not merely an unread line |
| notes 41, 143, 142 | read earlier by r1/r2 and the o4 leaf; used only through those leaves |
| Sitnikov 1960; Alekseev, *Quasirandom dynamical systems* I-III; Moser 1973; McGehee 1973 | **quoted, not read.** Sources of the o3 shift theorem, a named sorry |
| no paper, no book, no float run | used as proof anywhere in this leaf |

## Joins made by reading (no program checks them)

- **J-cheb.** The `< 1, 1, -2 >` eigen-structure of `Id - 3 n n^T` is replaced by the direct
  squared-norm identity of the program (section 1); no eigenvalue theory is used.
- **J-taylor.** Taylor's theorem with integral remainder for a `C^3` map of one real variable
  (`g(t) = F(Y + t h)`), and the segment bound `|Y + s q| >= (1-theta) R`. Standard; the
  constant reductions `(1/2)*6 = 3`, `(1/6)*24 = 4` are machine-checked.
- **J-gronw.** Gronwall's inequality is **no longer used for the width**: the recurrence is
  unrolled by `repeats` (section 2), which is an induction, not Gronwall. Nothing divides by `L`.
- **J-exp.** The two elementary calculus facts `1 + x <= e^x` and `(e^u - 1)/u <= e^u`, proved
  in section 2 below. These are the only non-polynomial inputs of the width bound.
- **J-mv.** The mean value theorem on an interval (`f(r) - f(m) = f'(xi)(r - m)`), and the
  gradient formulas for `E_pair` and `|r x v|^2`, the Lagrange identity in space, and the
  cross-product bilinear bound. The mean value theorem is used twice: once for the tidal
  remainder (section 1), once for the interval-Newton enclosure (section 2).
- **J-r1.** r1's joins J2 (the integrations in `R`), J3 (the concavity argument that
  `s_inf != 0`) and J4 (the extension to space) are hand analysis, as r1 states.
- **J-notes.** Notes 132, 178 and 182 are hand arguments (r2's J4). Their hypotheses are checked
  against the true orbit by reading, below.
- **J-continuum.** The source leaf's continuum joins (Picard-Lindelof a priori enclosure, the
  Lagrange remainder of the vector Taylor step, real analyticity, the compactness constants).
  They are unchanged from `s2-validated-segment-floor` / `b4-s2-tail-validated-segment-and-enclosure`
  and are not re-proved here; the r38 statements below are conditional on them.
- **J-quote.** The Sitnikov shift theorem and the note-39 `Lam` constant are quoted external
  facts, named as the two sorries.

## 1. Tidal Taylor remainder: constants 2, 6, 24, and the reductions to 3 and 4

`F(z) = z/|z|^3`. For `|n| = 1`, `DF(z) n = (Id - 3 n n^T) n`, and the program shows the
squared-norm identity `|h - 3(n.h)n|^2 = |h|^2 + 3(n.h)^2` and the inequality
`|h|^2 + 3(n.h)^2 <= 4 |h|^2` (from the Lagrange identity in space, `(n.h)^2 <= |n|^2|h|^2`).
So `||DF(z)|| = 2/rho^3` — **constant 2, now proved as an inequality**. The second derivative
satisfies `D^2F[h,h] = rho^-4 |h|^2 [ (15 c^2 - 3) n - 6 c hhat ]` with `c = z.h/(rho |h|)`, so
`|D^2F[h,h]|^2/|h|^4 = 45 c^4 - 18 c^2 + 9 <= 36` (constant `6/rho^4`); the derivation is the
direct expansion `|(15c^2-3)n - 6c hhat|^2 = 45c^4 - 18c^2 + 9` using `n.hhat = c`, checked
against the machine identity `36 - (45c^4-18c^2+9) = 9(1-c^2)(5c^2+3)`. The third derivative
gives `|D^3F[h,h,h]|^2/|h|^6 = 36 (C3^2 + 2c C3 C2 + C2^2)` with `C2 = (15c^2-3)/2`,
`C3 = (15c-35c^3)/2`; the program checks `C3^2 + 2c C3 C2 + C2^2 <= 16`, hence `|D^3F| <= 24/rho^5`.
The two integral-remainder coefficients are `(1/2)*6 = 3` and `(1/6)*24 = 4`. The segment bound
`R - r >= (1-theta)R` for `r <= theta R`, the mass-fraction facts (`l1 l2 <= 1/4`, `l1^2+l2^2 <= 1`,
`l1^3+l2^3 <= 1`, `delta = l2-l1`), and the constant table at `theta = 1/2` (`C1 = 16 m3`,
`C2 = 48 m3`, `C2' = 128 m3`, `C3 <= 12 m_tot`, `C4 = 8 m3`, `C5 = 48 m3`) are machine-checked.

**This discharges r33.** The program holds no sorry for it. The only unshown steps are J-taylor
and J-cheb, both textbook. The source leaf proves the same by hand; the dedicated
[b4-s1-excursions-tidal-source-audit](b4-s1-excursions-tidal-source-audit.md) re-derives it
machine-checked, except that its `first_derivative_norm_is_two` only asserts `4 == 2**2`. The
inequality `|h|^2 + 3(n.h)^2 <= 4|h|^2` here closes that gap. **Nothing rests on a quoted paper.**

## 2. The Cartesian 3D validated segment floor, its width recurrence, and its cost

Form 1 of [s2-validated-segment-floor](s2-validated-segment-floor.md) covers the planar and
spatial case (no regularisation needed: the field is polynomial after adding `rho_ij = 1/r_ij`,
whose constraint is invariant). The step of `s2-validated-segment-floor` Part E that was a
`sorry` is the unroll of the interval width. It is resolved in two parts.

**(a) The recurrence and its unroll (machine-checked).** Interval evaluation of the field on a
box of width `w` gives

    width(Z_{k+1}) <= (1 + 2 L h) width(Z_k) + 2 C h^{p+1},     r := 1 + 2 L h >= 1,

with `L` the Lipschitz bound of the field and `C` the size of the `(p+1)`-th Taylor coefficient
on the tube. Write `c := 2 C h^{p+1}` and `D := c/(r-1) = C h^p / L`. The theorem
`the_width_recursion_unrolls_for_every_number_of_steps` proves, by the induction rule `repeats`
and for **every** number of steps, carrying `w_{k+1} = r w_k + c` together with the geometric
factor `g_{k+1} = r g_k`, `g_0 = 1`:

    w_k <= delta g_k + D (g_k - 1)   and   g_k >= 1,     from   w_0 = delta,   D (r-1) = c.

This is the discrete Gronwall unroll. It is an induction on the step, not the continuous
Gronwall inequality, and nothing divides by `L`: `D` enters only through the product relation
`D (r-1) = c`. At the last step (`k = N`, `g_N = r^N =: G`),

    w_N <= delta G + D (G - 1).

The case `L = 0`, where `r = 1` and `D = c/(r-1)` is undefined, is handled separately and
machine-checked: the recurrence is `w_{k+1} = w_k + c`, and the theorem
`the_unit_factor_recursion_grows_only_by_the_additive_part` shows `w_N <= delta + N c` by
carrying the count `b_{k+1} = b_k + c` as a second variable; then
`the_additive_part_is_at_most_two_c_t_zero_h_p` shows `N c = 2 C h^{p+1} N <= 2 C T0 h^p`
(from `N h <= T0`). So the `L = 0` bound is `w_N <= delta + 2 C T0 h^p = G (delta + 2 C T0 h^p)`
with `G = 1`. Nothing in either case divides by `L`.

**(b) The closing comparison (join J-exp, with proof).** Two elementary facts.

*Fact 1.* For `x >= 0` and integer `n >= 0`, `(1 + x)^n <= e^{n x}`. Proof: `f(x) = e^x - 1 - x`
has `f(0) = 0` and `f'(x) = e^x - 1 >= 0` for `x >= 0`, so `1 + x <= e^x`; raising to the `n`-th
power gives `(1+x)^n <= (e^x)^n = e^{nx}`.
*Fact 2.* For `u >= 0`, `(e^u - 1)/u <= e^u` (the value `1` at `u = 0` by continuity). Proof: it
is equivalent to `1 - e^{-u} <= u`; `g(u) = u - 1 + e^{-u}` has `g(0) = 0` and `g'(u) = 1 - e^{-u} >= 0`
for `u >= 0`, so `g(u) >= 0`.

With `N h <= T0` and `x = 2 L h`, Fact 1 gives `(1 + 2 L h)^N <= e^{2 L h N} <= e^{2 L T0} =: G`
(monotone `e`). With `u = 2 L T0`, Fact 2 gives `(G - 1)/(2 L T0) <= G`, i.e. `G - 1 <= 2 L T0 G`.
The bound `D L = C h^p` is the definition of `D`. Then the theorem
`the_endpoint_growth_factor_gives_the_width_bound` shows, from `w_N <= delta G + D(G-1)`,
`G >= 1`, `G - 1 <= 2 L T0 G` and `D L = C h^p`:

    w_N <= G (delta + 2 C T0 h^p) = e^{2 L T0} (delta + 2 C T0 h^p).

This is exactly the bound of `s2-validated-segment-floor` Part E, with the constants now
**tabulated** — which that leaf said were not. The step `J-exp` is the only non-polynomial input;
it is the two facts above, proved, not a quoted result.

**(c) The step ceiling and the cost bound (machine-checked).** The uniform recurrence uses the
step ceiling

    h <= h_1 = r/(4 M)          (Picard: `the_picard_inclusion_needs_a_small_step`),
    h <= h_w = ( m_r / (4 C T0 G) )^(1/p),  delta <= m_r/(2 G)   (`the_width_budget_is_met`),

with `M = sup |F|` and `m_r = min(r/2, eps/2)`. Hence `h_min = min(h_1, h_w) > 0` when `eps > 0`
(`the_cost_bound_is_finite`), and the finite list has length

    N <= T0/h_min + 1 = T0 * max( 4 M/r , ( 4 C T0 G / m_r )^(1/p) ) + 1   (`the_number_of_steps_is_bounded`).

Each step costs `O(p)` exact-rational evaluations of degree-`p` polynomials, so the total is
`O(p N)` rational operations. This closes the "no bound on `N`" half of the source leaf's "Does
not follow". It does **not** make `(M, L, C, r, T0)` computable from the raw rational start:
they need an a priori tube and exit time, which the start does not supply. That remains the
source leaf's genuine obstruction, and it is not repaired here. **r38's width half is therefore
conditional only on J-exp and the source leaf's continuum joins (J-continuum).**

**The exit-time enclosure (machine-checked enclosure, no new sorry).** Part D of the source leaf
encloses the first transversal crossing time `T*`. The first version of this file held this step
as the `sorry` `exit_time_enclosure_by_interval_newton`, as if it also had to prove that `T*`
exists. It does not: `T*` exists by the node's own hypothesis (the first crossing of an exact
orbit). The interval Newton only **encloses** the already-existing `T*`, so no intermediate-value
theorem is needed. Let `X = [m - e, m + e]` be a bracket around `T*`, `f` the crossing function
(transversal: `f' > 0` on the band, so `f'(X) ⊆ [lo, hi]` with `0 < lo <= hi`).

- *Enclosure (join J-mv).* If `f(m) = fm >= 0` and the mean slope is `sl = f'(xi) ∈ [lo, hi]`,
  the mean value theorem gives `f(T*) - f(m) = sl (T* - m)`, and `f(T*) = 0`, so
  `T* = m - fm/sl ∈ [m - fm/lo, m - fm/hi] = N(X)`. The program checks the two scalar
  inequalities (`the_root_lies_in_the_newton_image`). The sign case `fm < 0` is symmetric.
- *Contraction (machine-checked).* If `lo <= hi <= 2 lo` and `|f(m)| <= hi e`, the image width is
  `fm (1/lo - 1/hi) <= e`, half the width `2e` of `X` (`the_newton_image_contracts`). Replacing
  `X` by `N(X) ∩ X` keeps `T*` inside (it is in both) and at least halves the width, so iterating
  gives an enclosure of `T*` of any chosen width, which is the exit box Part D needs.

So the interval-Newton step is the mean value theorem (`f' > 0` transversal, `J-mv`) plus the two
machine-checked scalar facts. **No sorry, and no intermediate-value theorem, is needed.**

## 3. The exit-margin Lipschitz constant, with A(x) defined

The source leaf [s2-exit-margin-lipschitz](s2-exit-margin-lipschitz.md) proved the Lipschitz
bound and the box implication but left `A(x)` undefined (its hypothesis H-A). The dedicated leaf
[b4-m2-transfers-exit-margin-defined-and-lipschitz](b4-m2-transfers-exit-margin-defined-and-lipschitz.md)
**defines `A`** by one formula and replaces H-A by the fixed section set `Sigma_A = [S_1, S_hi]`
with Lipschitz constant exactly `1`. Here I only record the scalar shell that leaf machine-checks
and re-check the parts it names by hand:

    A(z) = min( j_E(z), min_ab j_f^{ab}(z), j_R(z) ),
    j_E = E_ij - E - theta_E,   j_f^{ab} = |r_ab x v_ab|^2/(2 kappa_ab) - theta_ab,
    j_R = dist(|Y|, Sigma_A) - theta_R.

Machine-checked here: `n_ab/k_ab = 1/(m_a+m_b)`; the Jacobi row norm squared `1 + a^2 <= 2`
(so every `c_ab <= sqrt 2`); the two-term Cauchy-Schwarz behind the spin-slot gradient
`|grad G| <= 2 c Delta V sqrt(Delta^2+V^2)`; and the box implication
`j(c) > L w, |j(x)-j(c)| <= L w => j(x) > 0`. The three steps that leaf names as sorries
(the gradient formulas with the mean value inequality, the 1-Lipschitz distance to a fixed set,
and the reduction of H-box/H-vel/H-label to finitely many exact inequalities) remain
`J-mv` join / sorries there. **r40 is discharged to that leaf, conditional on J-mv; no new open
step is added here.**

## 4. r1 parabolic asymptotics, joins J1-J4, and the link to r33

r1's four joins are J1 (Taylor bounds on the tidal terms), J2 (integration in `R` and the
limits), J3 (concavity giving `s_inf != 0`) and J4 (plane to space). **J1 is exactly the tidal
constant chain of section 1**: it needs `||DF|| = 2/|x|^3` (inner tide) and `||D^2F|| <= 6/|x|^4`
(outer remainder), which are r33's constants `2` and `6`. So J1 is discharged to section 1; the
numerical outer remainder `C_W = 48 K a^2` follows. J2, J3 and J4 are hand analysis and stay
joins, as r1 states. The program re-checks the scalar chain r1's own program checks
(`A0^2 = 9K/2`; `c/R <= K/2`; the speed factor losing exactly a quarter; the radial error terms
below half the Kepler term; `n kappa^2 = m1 m2 m` and the limiting-spin inequality `e_inf^2 < 1`;
the circular condition `s^2 = kappa a`). **r42 is proved with joins J2-J4**, unchanged from r1.

## 5. Later-crossing hypotheses, notes 132/178/182

I read notes 132, 178 and 182 in full. The result of
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) holds, with its two
corrections. Checked against the notes:

- **132/178 inequality (2), the eccentricity condition.** 132 needs
  `|u x (q x u)/m - q/|q|| >= eta` at the crossing; 178 the same in space; 182 relaxes it to
  `R^(-1/2-delta)` in the plane and adds `|Proj e| >= eta` in space. r1(c) supplies
  `|A-m| = O(R^(-3/2))` so `eta = e_inf/2` is a constant, which beats 182's `R^(-1/2-delta)` for
  large `R` and satisfies 132/178 outright. **Not missing.**
- **The height and `C` are not hypotheses on the orbit.** 132/178 say the record `X(R)` is far
  from *low-height* algebraic tuples; they give no approximate low-height record, so a second
  input (r4) is needed. The corrections: `E` is algebraic (not rational) — a real multiquadratic
  field of degree `<= 8`; and `C` depends on the orbit data `(H, D, E, L, d, eta, masses)`, not
  on `(eta,H,D,masses)` alone.
- **Floor, spin slack, bounded `|Y x V|`.** Supplied by NOHIT and notes 41/132 sections 1. The
  spin-slack compactness argument (132 section 1) for a one-sided infinite leg is r2's J2 and is
  a read join. The space equal-mass case goes through note 179 (proposed hand result, unread
  proof).
- **The true hypotheses are hand arguments** (r2's J4): notes 132, 178, 182 themselves are
  proposed hand proofs. **r43 is conditional on J-notes and the r1 interface.** The dedicated
  leaf [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) closes r2's open
  sub-lemmas S2-S4 (S2 refuted in general, the note-179 route named; S3 explicit; S4 arithmetic).

## 6. o3 Sitnikov shift theorem, and o4 note-39 Lam constants

**o3.** The Sitnikov prototype (two primaries on a Kepler ellipse, massless body on the axis)
reduces to `z'' = -z/(z^2 + r(t)^2)^(3/2)` with `r(t) = (1-e cos E)/2`. The theorem the node
needs — Alekseev's Theorems 8, 9 (and Moser Ch. 3): for `0 < e < e0` the return map is a full
shift on unbounded symbols — is **quoted from unread literature** and is the named sorry
`sitnikov_shift`. What the o3 leaf and this program do show is the bookkeeping: the excursion
size law `peak^3 = 8 n^2` (`a^3 = n^2`, peak `= 2a`; exact case `a = 4, n = 8`), the exact
reduction `1/2 + 1/2 = 1` of the axis force coefficient, and the dimension count showing the
planar 3-body section needs 2 extra directions. **r73 stays a quoted, named sorry** — and, more
sharply, quoting it would not close O1: the shift set is uncountable and chaotic orbits carry no
chosen rational point, while O1 needs a *prescribed rational start* with divergent peaks (the
o3 leaf's item 7). So even a read Sitnikov theorem leaves the O1 obligation open; the obstruction
is exactly that no rational point of the shift set is exhibited.

**o4.** The note-143 derivative/sign test is a finite exact-rational certificate (the o4 leaf's
Theorem O4) **once** note 39 estimate 1 is made explicit: `d(beta) = d(1 - x^2/2) + O(S^(-1/2))`
with a rational constant, so that the covector `d(beta)` at a section state lies in a rational
box. Note 39 states only the big-O, and its own constants are inherited from note 38, whose bounds
are themselves written with unnamed uniform constants (`C`, "a large constant"; grepped, not read
in full here). So the constant is **not in note 39** and o4's single non-finite input `Lam` would
need a from-scratch quantitative version of notes 38 and 39. It is
the named sorry `note_39_estimate_one_has_an_explicit_constant`; the dedicated leaf
[b4-o-oscillatory-b3-n39-steps](b4-o-oscillatory-b3-n39-steps.md) reduces the eight note-39 steps
from nine sorries to six. **r74 stays a named sorry.**

## 7. The named sorries in this program (`--sorries`, exact)

```
b4-x-integration-effective-node-computations.chem.py: not finished
  (35 theorems; resting 2 on sorry, 28 on assumptions)
  theorem 'sitnikov_shift'                               (r73; Alekseev 1968-69, quoted)
  theorem 'note_39_estimate_one_has_an_explicit_constant' (r74; missing input Lam)
```

**Two** named sorries, both genuinely external (one quoted theorem, one missing constant). The
first version held five: the given above plus `validated_enclosure_width_tends_to_zero`,
`exit_time_enclosure_by_interval_newton` (both now resolved, section 2) and the optional
`spatial_ks_equations_with_third_body` (dropped, Form 1 covers 3D). No sorry is hidden inside a
shown claim. The 28 "on assumptions" are the `given(...)` side conditions of the machine-checked
theorems, not gaps.

## 8. What is discharged, what is not

- **Discharged (machine + textbook joins):** r33 tidal constants 2, 6, 24 and the reductions 3,
  4; r1's J1 (via r33); the scalar shells of the exit margin and the r1 chain; the r38 width
  recurrence unroll, the closing comparison, the cost bound, the interval-Newton enclosure and
  contraction.
- **Conditional on external joins:** r38 on J-exp and J-continuum; r40 on J-mv; r42 on joins
  J2-J4; r43 on J-notes and the r1 interface.
- **Quoted / missing, not dischargeable here:** r73 (Sitnikov shift; and no rational point of
  the shift set), r74 (note-39 `Lam`).
- **Not closed:** no node. No second-agent sound check has run; the joins above are listed, not
  machine-checked, and the width bound is not uniform over the admitted family. `strict_closed = false`.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-effective-node-computations.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-effective-node-computations.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-effective-node-computations.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-effective-node-computations.chem.py
```

The first reports 35 theorems, 2 on `sorry`, 28 on assumptions; the second lists exactly the two
above; ruff passes and the file is formatted. No float run. No other file was edited; nothing was
committed. Full repo checks (ruff over `.`, `pytest`, `chemlean --sorries general_theorem.chem.py`)
are reserved for the final judge.

# b4-m2-transfers-b3-trichotomy: the B/O trichotomy for all pair histories

Group `m2-transfers`, residual ids **m2-transfers-r30** (Theorem T/A/V) and **m2-transfers-r31**
(the pair-change trichotomy B4). Serves node M2 of [LEAF_B.md](../../LEAF_B.md) and the S2/M2
interface. Program: [b4-m2-transfers-b3-trichotomy.chem.py](b4-m2-transfers-b3-trichotomy.chem.py).

**Status: proved-conditional.** The trichotomy is proved for all pair histories, with the section
`S = max(S1, 6 b0, 2 b0/delta)` and no gate and no switch. Theorem A (`u_n R_n -> c_k` on a
fixed-far-body subsequence), Theorem V (the pair virial at a far turn, with pair changes), the sharp
pinch, the Case I exclusion, and the new Case II **limit axis** are proved. The energy split and the
angular-momentum split, which the sibling leaves left as the hand joins `J2` and half of `J5`, are
here **machine-checked algebra** (section 4); the former `J2` is discharged. What remains is six
named steps -- `J1`, `J3` (hand calculus and hand real analysis), `J4` (a reading), `J5`, `J6`, `J7`
(conservation and hand calculus and hand analysis) -- plus the open question `Q_II`. No second agent
has checked the file, so `strict_closed = false`. The trichotomy itself is a theorem; it **reduces**
node M2 to one per-orbit question, `Q_II` (is kind O empty in Case II?), which is named and left
open. No rational start is decided, and kind O is not asserted empty.

The program runs and reports
`not finished (46 theorems; resting 13 on sorry, 36 on assumptions)`. `--sorries` lists exactly
seven: `J1`, `J3`, `J4`, `J5`, `J6`, `J7` and `is_kind_O_empty_in_case_II`. No false claim; no float
run.

## 1. What is proved, and what is not

| Piece | Status |
| --- | --- |
| **Energy split** `E = E_pair + K - Phi`, `u = Phi - K` | proved (algebra, checked) -- the former `J2` |
| **Angular-momentum split** `L = mr q x q' + nu Q x Q'` (space) | proved (algebra, checked) -- the split half of `J5` |
| Nearest-gap bound `g <= b0`, no gate | proved (algebra checked) |
| Strict far body beyond `S` | proved (algebra checked) |
| `(U)` and `(L)` with `b0`, `c_min`, `c_max` | proved (algebra checked) |
| **Lemma B4**: trichotomy, margin iff B, all pair histories | proved on `J1`, `J3` and the checked split |
| **Prop B4'**: sup turn radii = bounded diameter | proved on `J1`, `J3`, `J4` |
| **Theorem A**: `u_n R_n -> c_k` on a fixed-far-body subsequence | proved on `J5`, a turn (`R' = 0`) and the checked splits |
| **Theorem V**: pair virial at a far turn, pair changes | proved on `J5`, `J6`, `J7` and the checked split |
| Sharp pinch `104 c_min/441 <= u_n R_n`, `limsup <= c_max` | proved (algebra checked) |
| **Corollary**: kind O empty in Case I (`2 W d > max m_a m_b`) | proved on Theorem V |
| **Case II limit axis**: `d <= m_i m_j/(2W) <= b0` | proved (algebra checked) |
| `Q_II`: kind O empty in Case II for rational starts | **open** (`is_kind_O_empty_in_case_II`) |
| Existence of any kind-O orbit | **open**, not asserted either way |

## 2. Sources, and joins made by reading

| Source | Read status |
| --- | --- |
| `r2-g3-s2-caseII-restated-trichotomy.md` | **read in full.** Theorem T, (U), (L), Theorem A, Theorem V, the Case I/II split, section 8.3. |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` | **read in full.** Lemma B4 and Prop B4' are the same statement as sections 5 and 6 here. |
| `b4-m2-transfers-all-pair-trichotomy.md` and `.chem.py` | **read in full.** The sibling Rmax leaf; this file re-derives its algebra and adds the window proof (Theorem V) and the checked splits. |
| `b4-m2-transfers-jacobi-chart-and-energy.md` and `.chem.py` | **read in full.** The model for the checked energy split and angular-momentum split of section 4. |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | **read in full.** Its section 3.1 checks the same Jacobi energy split; the form is re-derived here in this file's own coordinates. |
| `b4-m2-transfers-a1-turn-sandwich.md` | **read in full.** The frozen turn identity and the `0.74 w <= u <= 1.01 w` sandwich (a different, spin-route proof). |
| `b4-m2-transfers-b5-interface-completion.md` | **read.** The far-set/kink facts and the `S1 = 8 P/e` section. |
| `b4-m2-transfers-b10-parent-assembly.md` | **read in full.** It states the M2 `<=>` diameter equivalence and names `Q_II` as M2's open core (it cites `b4-r-return-diameter-trichotomy-assembly` and `CORE-c5-s2tail`, not this file). |
| `b4-m2-transfers-section-and-kink-repair.md` | **read, sections 1 to 5 and the section lemma.** The `delta` section. |
| `CORE-c5-s2tail.md` | **read in full.** The verdict on core c5; the open items `NB`, `Q_II`, `ID`. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` (section 7) | **read.** The tree, the residual ids r30, r31. |
| `m2-frozen-reduces-to-M1.md` | **read in excerpts** (status, sections 4, 5). The Case II escaping start. |
| chemlean `docs/specs/language.md` | **read in full.** |
| note 107, notes 183, 184, GMPS 2207.14351, Zhao, Fejoz, Herman, the O literature | **not read.** The gate is dropped here; the literature is named only where the open items live. Nothing rests on any of them. |

Joins made only by reading (no program checks them):

1. **R1.** The tree's M2 obligation is `M2.MARGIN_ACROSS_CHANGES` (a common positive margin at
   every turn, across every nearest-pair change), and B is the bounded-diameter side of the B/O/P
   classification. Read from `LEAF_B.md`, `b4-m2-transfers-b10-parent-assembly` section 3, and the
   `t1-hypothesis-ledger` row.
2. **R2.** The definitions of `Rmax`, `turn`, `u`, `b0`, `delta`, `S`, and the section `S1` of
   `the_end_state`, taken as `r2-g3` and `b4-m2-transfers-section-and-kink-repair` state them. We
   raise `S1` once to `S1 >= 8 b0`; raising a section is allowed, and `b4-m2-transfers-b5` uses
   `S1 = 8 P/e`.
3. **R3.** The residual ids `m2-transfers-r30` and `m2-transfers-r31` (from `B-NONH-AUDIT.md`,
   section 7). The frozen Case I exclusion of `r2-g3` section 8.3 is **superseded** by Corollary 10.1
   here, which holds with pair changes.
4. **R4.** A vector statement is the sum of its Cartesian components. The program checks one
   Cartesian component of the kinetic split and all three components of the angular-momentum split
   (section 4); the summation of the components and the assembly of the space vector from its
   coordinates is the reading, exactly as in `b4-m2-transfers-jacobi-chart-and-energy`.

## 3. Setting

`G = 1`, masses `m_1, m_2, m_3 > 0`, centre of mass at rest, `E = -W < 0`. **NOHIT(d):** the
forward solution is defined for all `t >= 0` and every pair gap is `>= d > 0`. Put

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of m_a / (m_a + m_b)   in (0, 1/2],
    S1 >= 8 b0,   S = max(S1, 6 b0, 2 b0/delta),   so S >= 8 b0,
    Rmax(t) = max over the three pairs {a,b} of R_ab(t).

For the pair `{i,j}` with third body `k`: `mu = m_i + m_j`, `q = x_j - x_i`, `r = |q|`,
`Q = x_k - (m_i x_i + m_j x_j)/mu`, `R = |Q|`, `c_k = m_k mu`, `u = E_pair(i,j) - E`. A **turn**
is a time `t_n` with `Rmax(t_n) > S` that is a local maximum of `Rmax`; `R_n = Rmax(t_n)`.

## 4. The energy split and the angular-momentum split, as checked algebra (the former `J2`)

The sibling leaves left the **energy split** as the hand join `J2` and the **split of the angular
momentum** as half of `J5`. Both are kinematics, not calculus: they are polynomial identities in the
position and velocity variables, for all masses, and chemlean checks them.

**Kinetic split.** With `q' = v_j - v_i`, `Q' = v_k - (m_i v_i + m_j v_j)/mu`,
`Vcm = (m_i v_i + m_j v_j + m_k v_k)/M`, `M = mu + m_k`, `mr = m_i m_j/mu`, `nu = mu m_k/M`, one
Cartesian component gives

    mr q'^2/2 + nu Q'^2/2 + M Vcm^2/2 == (m_i v_i^2 + m_j v_j^2 + m_k v_k^2)/2.

Program: `the_kinetic_energy_splits_in_jacobi_variables`. Summing the three components gives the
vector identity (R4 assembles the space vector from its coordinates).

**Energy split.** With `T` the total kinetic energy, `U = m_i m_j/r + Phi`,
`Phi = m_k(m_i/r_ik + m_j/r_jk)`, `E = T - U`, `E_pair = mr|q'|^2/2 - m_i m_j/r`,
`K = nu|Q'|^2/2`, the residual is the centre-of-mass term:

    E - (E_pair + K - Phi) == M Vcm^2/2.

With the centre of mass at rest (`Vcm = 0`) this is `E = E_pair + K - Phi` exactly, so
`u = E_pair - E = Phi - K`. Programs:
`the_energy_split_residual_is_the_centre_of_mass_term`; `the_energy_split_in_the_centre_of_mass_frame`;
`the_margin_is_the_far_pull_minus_the_outer_kinetic`. This is `J2` of the sibling leaves, now a
computation; it holds at every state, not only at turns. (The sibling `c2-m1-a1` section 3.1 and
`b4-m2-transfers-jacobi-chart-and-energy` section 7 check the same identity.)

**Angular-momentum split.** In space, with the centre of mass at the origin,
`x_k = mu Q/M`, `x_i = -m_k Q/M - (m_j/mu) q`, `x_j = -m_k Q/M + (m_i/mu) q` (the same linear map on
the velocities), all three components of the total angular momentum split:

    L := sum_l m_l (x_l x v_l) = mr (q x q') + nu (Q x Q').

Program: `the_angular_momentum_splits_in_space` (checked coordinate by coordinate). So `L = Lp + Lo`
with `Lp = mr q x q'` and `Lo = nu Q x Q'` is a computation; only the conservation of `L` (and of
`E`) stays hand, and it is `J5` below.

## 5. The far body, (U), (L), and the trichotomy (J1, J3)

**J1 (Jacobi equations and the turn radius identity).** From `x_i = x_k - Q - a_j q` and
`x_j = x_k - Q + a_i q` (`a_i = m_i/mu`), the Newton equations give

    q'' = -mu q/r^3 + tau,   tau = m_k[ (Q - a_i q)/r_jk^3 - (Q + a_j q)/r_ik^3 ],
    Q'' = -(M/mu)[ m_i F(Q + a_j q) + m_j F(Q - a_i q) ],   F(x) = x/|x|^3,  M = mu + m_k.

*Derivation of `Q''`.* `x_k'' = -m_i(Q+a_j q)/r_ik^3 - m_j(Q-a_i q)/r_jk^3`, and
`(m_i x_i'' + m_j x_j'')/mu = (m_k/mu)[m_i(Q+a_j q)/r_ik^3 + m_j(Q-a_i q)/r_jk^3]` (the `q` terms
cancel). Subtracting gives `Q'' = -(1 + m_k/mu)[...] = -(M/mu)[...]`. The `q''` form follows the
same way. With `R^2 = Q.Q`, differentiating twice gives `R R'' + R'^2 = |Q'|^2 + Q.Q''`; at a turn
`R' = 0`, so `R R'' = |Q'|^2 + Q.Q''`. Hand calculus.

**J3 (turns).** `Rmax` is continuous (a max of three continuous functions). On a compact interval
`[s_1, s_2]` it attains its maximum; if that maximum exceeds both endpoint values it is attained at
an interior time `t_0`. Near `t_0` the maximising body `k` has `R_k <= Rmax <= Rmax(t_0) = R_k(t_0)`,
so `R_k` has a local maximum; `R_k > 0` there, so `R_k` is smooth and `R_k'(t_0) = 0`,
`R_k''(t_0) <= 0`. Hand real analysis.

**Lemma 5.1 (nearest gap, (N)).** `K >= 0` and `E = -W` give `U = W + K >= W`; each term is at most
`m_a m_b/g` for the smallest gap `g`, so `W <= U <= Sigma/g`, hence `g <= b0` at every time. No gate,
no hit distance, no history. Program: `the_nearest_gap_is_at_most_b0`.

**Lemma 5.2 (strict far body).** Let `Rmax > S >= 2 b0/delta`. Let `{i,j}` be a nearest pair,
`g = r_ij <= b0`, and `k'` the third body. First, `D >= Rmax`: for any pair `{a,b}` with third body
`k`, `x_k - c_ab = (m_b/mu)(x_k-x_a) + (m_a/mu)(x_k-x_b)` is a convex combination, so
`R_ab <= max(r_ka, r_kb) <= D`. Hence `D >= Rmax > S`, so `D delta > 2 b0`. The largest gap `D` is
not `g` (as `D > 2 b0 >= b0 >= g`), so it is `r_{k'i}` or `r_{k'j}`, say `r_{k'i} = D`; the reverse
triangle inequality gives `r_{k'j} >= D - g >= D - b0 > b0 >= g`, so `{i,j}` is the **unique** nearest
pair. Also `R_{k'} = |x_{k'} - c_{ij}| >= r_{k'i} - (m_j/mu) r >= D - b0`. For a pair member,
`x_i - c_{jk'} = -q + (m_{k'}/(m_j+m_{k'}))(x_j - x_{k'})`, so `R_i <= b0 + (1 - delta) D` (and the
same for `j`), because `m_{k'}/(m_j+m_{k'}) = 1 - m_j/(m_j+m_{k'}) <= 1 - delta`. Finally
`D - b0 > b0 + (1-delta)D` (`delta D > 2 b0`), so `R_{k'} > R_i, R_j` and `Rmax = R_{k'}`. Programs:
`the_far_body_is_strict_beyond_the_section`, `a_far_gap_exceeds_the_nearest_gap`.

**Lemma 5.3 ((U) and (L)).** At a turn, `r = r_ij <= b0` and `R = R_n > S >= 6 b0`.
`r_ik, r_jk` lie in `[R - r, R + r]`, so `c_k/(R+r) <= Phi <= c_k/(R-r)` and

    (U)  u = Phi - K <= Phi <= c_k/(R - r).

At `R' = 0`, `R'' <= 0`, J1 gives `|Q'|^2 <= -Q.Q''`. Each force term obeys
`F(x).Q <= |Q|/|x|^2 <= R/(R-r)^2`, so `-Q.Q'' <= M R/(R-r)^2` and `K <= c_k R/(2(R-r)^2)`. With
`Phi >= c_k/(R+r)`,

    (L)  u >= c_k/(R+r) - c_k R/(2(R-r)^2) = c_k (R^2 - 5 r R + 2 r^2)/(2(R+r)(R-r)^2)
           >= (2/21) c_k / R   for R >= 6 r.

The numerator is positive from `5r` (root `r(5 + sqrt 17)/2`, about `4.56 r`). Programs:
`the_interaction_is_between_two_bounds`, `the_upper_bound_u_le_c_over_R_minus_r`,
`the_margin_at_a_turn_is_positive_from_six_r`, `the_numerator_is_positive_from_five_r`. With
`c_min <= c_k <= c_max`:

    (2/21) c_min / R_n <= u_n <= c_max / (R_n - b0),   in particular u_n > 0.   (2)

**Lemma B4 (trichotomy, all pair histories).** Let `E = -W < 0`, NOHIT(d), the nearest pair free
to change, and `S`, turn, `R_n` as above. Then exactly one of:

* **(B)** `sup_n R_n < infinity` (an empty turn set counts), and every turn has
  `u_n >= (2/21) c_min / sup_n R_n > 0`;
* **(O)** the `R_n` are unbounded (so there are infinitely many turns), every `u_n > 0`, and
  `inf_n u_n = 0`, with `u_n -> 0` along every subsequence with `R_n -> infinity`.

A common turn margin (some `e > 0` with `u_n >= e` at every turn) holds **iff** (B).

*Proof.* Exclusive and exhaustive: `sup_n R_n` is finite or not.

*(B gives a margin.)* If there are no turns the margin is vacuous. Otherwise every turn has
`R_n <= sup R_n`, so (2) gives `u_n >= (2/21) c_min/sup R_n > 0`.

*(Margin gives B.)* Suppose `u_n >= e > 0` at every turn. By (2), `e <= c_max/(R_n - b0)`, so
`R_n <= b0 + c_max/e` for every turn (`a_margin_bounds_the_turn_radius`). Hence
`sup_n R_n <= b0 + c_max/e < infinity`.

*(O has the stated properties.)* Suppose `sup_n R_n = infinity`. Then there are turns, and
`u_n > 0` for all of them by (2). Along a subsequence with `R_n -> infinity`, the upper side of
(2) gives `u_n <= c_max/(R_n - b0) -> 0`, so `inf_n u_n = 0`. A small margin forces a large radius:
`u_n <= e` gives `R_n >= (2/21) c_min/e` (`a_small_margin_means_a_large_radius`). QED

Lemma B4 needs only `J1`, `J3`, the checked energy split of section 4 and the algebra; it does
**not** use NOHIT(d), NFD or the gate. The program assembles it as
`lemma_B4_trichotomy_with_pair_changes`.

## 6. Turns and the diameter (Prop B4')

**J4 (definitions).** Define **NFD** as `liminf_t Rmax(t) < infinity`. A final departure is some
`R_k -> infinity` (a positive or zero limit speed), which is `Rmax -> infinity`; conversely if
`Rmax -> infinity` then `D >= Rmax -> infinity`, and for all large `t` the far set `{Rmax > S}`
contains a tail on which the nearest pair is locally constant (Lemma 5.2 and continuity), hence
constant, so one far body has `R_k = Rmax -> infinity`. So no final departure is
`liminf Rmax < infinity`. Reading / definitions.

**Proposition B4'.** Under NOHIT(d) and NFD, `sup_n R_n < infinity` iff `sup_t Rmax(t) < infinity`
(the diameter is bounded).

*Proof.* (Right to left) every turn radius is a value of `Rmax`. (Left to right) suppose
`sup_t Rmax = infinity`. NFD gives a number `C` with `Rmax < C` at arbitrarily late times; fix
`t_3` with `Rmax(t_3) < C` and `M_0 > max(C, S, sup_{[0,t_3]} Rmax)` (finite by continuity on the
compact `[0, t_3]`). There is `t_1 > t_3` with `Rmax(t_1) > M_0`, and `t_2 > t_1` with
`Rmax(t_2) < C`. On `[t_3, t_2]` the continuous `Rmax` exceeds `M_0` at `t_1` and is below `C < M_0`
at both ends, so its maximum is attained at an interior time `t_0` with `Rmax(t_0) > M_0 > S`; by
J3, `t_0` is a turn with `R_n > M_0`. As `M_0` is arbitrary, `sup_n R_n = infinity`, a
contradiction. QED

So the margin question for an orbit with pair changes is **exactly** "is `sup_t Rmax < infinity`",
the bounded-diameter question that M1 and M2 already carry. Program:
`prop_B4_turn_sup_and_diameter_sup_are_bounded_together`.

## 7. Theorem A: `u_n R_n -> c_k` (J5)

**J5 (conservation).** The total energy `E = T - U` and the total angular momentum `L` are constant
along the flow (central forces, centre of mass at rest). The *splits* of `T` and `L` are checked in
section 4; only the conservation is hand.

**Lemma 7.1 (angular form of the outer kinetic energy).** Lagrange's identity
`|Q|^2 |Q'|^2 = (Q.Q')^2 + |Q x Q'|^2` at a turn (`Q.Q' = R R' = 0`) gives
`|Q'|^2 = |Q x Q'|^2/R^2`, so with `Lo = nu Q x Q'`,

    K = nu |Q'|^2/2 = |Lo|^2/(2 nu R^2) <= Lam^2/(2 nu R^2).

Only `R' = 0` is used, not `R'' <= 0`. Programs: `lagrange_identity_in_space`,
`at_a_turn_the_outer_kinetic_energy_is_angular`.

**Lemma 7.2 (outer angular momentum).** By the checked split, `|Lp| = mr |q x q'| <= mr r |q'| <=
mr b0 V`, where `V^2 = 2(Um - W)/mr`, `Um = Sigma/d`, is the global pair-speed bound from J5 and
NOHIT. Hence `|Lo| <= Lam := |L| + mr b0 V`. Programs: `the_outer_angular_momentum_is_bounded`,
`the_pair_speed_is_bounded`, `the_angular_momentum_splits_in_space`.

**Theorem A.** Along turns with `R_n -> infinity` whose far body `k` is fixed, `u_n R_n -> c_k`.
Along the whole sequence, `liminf_n u_n R_n >= (2/21) c_min` and `limsup_n u_n R_n <= c_max`.

*Proof.* At a turn, `u = Phi - K` with `c_k/(R+b0) <= Phi <= c_k/(R-b0)` (Lemma 5.3) and
`K <= Lam^2/(2 nu R^2)` (Lemmas 7.1, 7.2). Multiplying by `R` and using `R >= 2 b0`,

    c_k - (c_k b0 + Lam^2/(2 nu))/R <= u R <= c_k + 2(c_k b0 + Lam^2/(2 nu))/R,

so `u_n R_n -> c_k` when the far body is fixed. The bounds on `liminf` and `limsup` follow from
(2). Program: `u_times_R_tends_to_c_k_on_a_fixed_far_body`,
`theorem_A_u_times_R_tends_to_c_k`. QED

The far body can change, so `u_n R_n` need not converge along the whole sequence; it converges to
`c_k` on each fixed-far-body subsequence, and `c_k` takes one of three values. This is the honest
form of "`u_n R_n -> c_k` along far turns".

## 8. Theorem V: the pair virial at a far turn, with pair changes (J6, J7)

**J6 (pair equation and its identities).** From J1, `q'' = -mu q/r^3 + tau` with
`|tau| <= m_k(1/r_ik^2 + 1/r_jk^2) <= 2 m_k/(R - r)^2` (since `r_ik, r_jk >= R - r`), and
`|Q''| <= M/(R - r)^2`. With `e = |q'|^2/2 - mu/r`: `e' = q'.tau` and
`(q.q')' = 2 e + mu/r + q.tau`. Hand calculus.

**J7 (window bootstrap).** Let `t_n` be a turn with far body `k`, pair `{i,j}`, `R_n = Rmax(t_n)`,
`r_n = r_ij(t_n) <= b0`. Put the explicit threshold

    R_* = max(16 b0, 16 M, (112/5) m_k V mr / W),

depending only on the data (`M`, `m_k`, `mr`, `W`, `b0`, and `V` through `Um = Sigma/d`). If
`R_n >= R_*`, then on `[t_n, t_n + R_n]`:

    R(t) >= 3 R_n/4,   r(t) <= 2 b0,   R(t) - r(t) >= R_n/2,   |e(t) - e_n| <= 8 m_k V/R_n.

*Proof (bootstrap).* Let `C(t)` be the open condition `R(t) >= 3R_n/4` and `r(t) <= 2b0`; it holds
at `t_n`. Let `s*` be the largest `s <= R_n` with `C` on `[t_n, t_n+s]`. On `[t_n, t_n+s*)`,
`R - r >= 3R_n/4 - 2b0 >= R_n/2` (using `2b0 <= R_n/8`), so `|Q''| <= M/(R_n/2)^2 = 4M/R_n^2` and
`|tau| <= 2m_k/(R_n/2)^2 = 8m_k/R_n^2`.

*R stays up.* With `Q(t_n).Q'(t_n) = 0`, `|Q(t_n) + sQ'(t_n)|^2 = R_n^2 + s^2|Q'(t_n)|^2 >= R_n^2`.
Taylor with integral remainder and the bound on `|Q''|` give
`R(t_n+s) >= R_n - (s^2/2)(4M/R_n^2) >= R_n - 2M >= 7R_n/8 > 3R_n/4` for `s <= R_n`, since
`R_n >= 16M`.

*e stays negative, so r stays small.* `|e'| = |q'.tau| <= V |tau| <= 8 m_k V/R_n^2`, so
`|e(t) - e_n| <= s* 8 m_k V/R_n^2 <= 8 m_k V/R_n`. At the turn, `u_n <= c_k/(R_n - r_n) <=
c_k/(R_n - b0) <= c_k/(7 b0)`, and `c_k = m_k(m_i+m_j) < Sigma = W b0`, so `u_n < W/7` and
`e_n = (-W + u_n)/mr <= -(6/7) W/mr`. If `R_n >= (112/5) m_k V mr/W` then
`|e - e_n| <= (5/14) W/mr`, so `e <= -(6/7)W/mr + (5/14)W/mr = -W/(2mr) < 0`. The exact radial
identity then gives `r <= mu/|e| <= 2 mu mr/W = 2 m_i m_j/W <= 2 b0`.

The exact radial identity is `r^2 rdot^2 = 2 e r^2 + 2 mu r - h^2` with `h = |q x q'|` and
`h^2 >= 0` (Lagrange's identity). If `e < 0` this gives `|e| r^2 - mu r <= 0`, hence `r <= mu/|e|`
-- no nearest-pair hypothesis and no bound on `h`. Programs:
`a_negative_pair_energy_bounds_the_pair_radius`, `the_turn_pair_energy_is_negative`,
`a_small_energy_drift_keeps_the_pair_negative`.

So `C` holds on `[t_n, t_n + s*]`; maximality forces `s* = R_n`. The bounds on `R - r` and on
`|e - e_n|` follow with `s = R_n`. QED

**Theorem V.** At a far turn with `R_n >= max(S, R_*)`, put `G_n = integral_{t_n}^{t_n+R_n} |tau| <=
8 m_k/R_n` and

    err_n = 2 b0 V/R_n + b0 G_n/R_n + V G_n,   so err_n -> 0.

Then

    W - m_i m_j/(2d) - mr err_n <= u_n <= W - m_i m_j/(4 b0) + mr err_n.

*Proof.* On the window, `d <= r <= 2b0` (NOHIT and J7). Integrate `(q.q')' = 2 e + mu/r + q.tau`
over `[t_n, t_n + R_n]` (J6): with `P = q.q'`, `I_1 = integral mu/r`, `I_e = integral e`,
`I_q = integral q.tau`,

    P_1 - P_0 = 2 I_e + I_1 + I_q.

The bounds are `mu T/(2b0) <= I_1 <= mu T/d` (with `T = R_n`), `|P_0|, |P_1| <= 2 b0 V`,
`|I_q| <= 2 b0 G_n`, and `T(e_n - V G_n) <= I_e <= T(e_n + V G_n)` (from `e' = q'.tau`). The
algebra (`the_pair_virial_over_a_window`, checked) gives

    mu/(4 b0) - err_n <= -e_n <= mu/(2d) + err_n.

Multiplying by `mr` and using `u_n = W - mr(-e_n)` (section 4) gives the stated window. Program:
`the_pair_virial_over_a_window`, `theorem_V_pair_virial_at_a_far_turn`. QED

In words: at a far turn the pair, averaged over a window long for the pair and short for the outer
orbit, has its Kepler axis `a_p = m_i m_j/(2|E_pair|)` between `d` and `2 b0`, up to `O(1/R_n)`.
The `2 b0` (rather than `b0`) is the price of allowing the pair to change: only `r_n <= b0` is
known at the turn, and the window bootstrap gives `r <= 2b0` on it. The sibling
`c5-s2tail-B4-trichotomy-with-pair-changes` (section 7) flagged the window step -- that
`[t_n, t_n + R_n]` stays far -- as "a guess from reading"; section 8 here proves a window bound
(`R >= 3 R_n/4`, `r <= 2 b0`) without needing the nearest pair to stay constant.

## 9. The pinch

**Theorem (pinch).** At every far turn with `R_n >= 8 b0` (so `R_n >= 8 r_n`):

    104 c_min/441 <= u_n R_n,   and   u_n R_n - c_max <= b0 c_max/(R_n - b0) -> 0.

*Proof.* `Phi >= c_k/(R+r) >= 8 c_k/(9R)` and `K <= c_k R/(2(R-r)^2) <= 32 c_k/(49R)`, so
`u_n R_n >= (8/9 - 32/49) c_k = 104 c_k/441 >= 104 c_min/441`. The upper side is (U):
`u_n R_n <= c_max R_n/(R_n - b0) = c_max + b0 c_max/(R_n - b0)`. Programs:
`the_sharp_pinch_constant_is_104_over_441`, `the_pointwise_sharp_sandwich`,
`the_pinch_lower_bound_is_positive`, `the_pinch_upper_tends_to_c_max`. QED

So `u_n R_n` stays between two positive constants in both B and O. No inequality on `u` alone
separates the two kinds; this is the sharper no-go of `CORE-c5-s2tail` section 4.

## 10. Case I is empty of kind O; Case II is `Q_II`

**Corollary 10.1.** Let `m_max = max over pairs m_a m_b`. If `2 W d > m_max`, then kind O is empty
(even with pair changes): every orbit with NOHIT(d) and NFD is of kind B.

*Proof.* At any turn, the pair `{i,j}` has `m_i m_j <= m_max < 2 W d`, so
`delta_pair := W - m_i m_j/(2d) > 0`. By Theorem V, `u_n >= delta_pair - mr err_n`. Since
`err_n -> 0`, for `R_n >= R_*` large enough `mr err_n <= delta_pair/2`, so `u_n >= delta_pair/2`.
By (U), `u_n <= c_max/(R_n - b0)`, so `R_n <= b0 + 2 c_max/delta_pair`. Turns below `R_*` are
bounded by it, so `sup_n R_n < infinity` and the orbit is B. QED

Programs: `case_one_pair_margin_is_positive`,
`a_margin_of_the_pair_bounds_the_turn_radius_in_case_one`, `corollary_O_is_empty_in_case_I`. This
supersedes the frozen Case I exclusion of `r2-g3` section 8.3 (which used the gate `r_ij <= b`):
the exclusion now holds with pair changes and the single constant `m_max`.

**The Case II limit axis (checked).** In Case II (`2 W d <= m_i m_j`) the limit pair Kepler axis
`a_W := m_i m_j/(2W)` satisfies `d <= a_W` and `a_W < b0` (the second half holds for every datum).
Program: `the_case_two_limit_axis_lies_in_the_window`. In kind O, `u_n -> 0` along far turns, so the
far pair's specific energy `e_n = (u_n - W)/mr -> -W/mr` and its axis
`a_n = mu mr/(2(W - u_n)) = m_i m_j/(2(W - u_n))` decreases to `a_W`; at any finite margin it is
above the limit. Program: `the_kind_O_axis_at_a_finite_margin_is_above_its_limit`. So a kind-O orbit
is one whose far pair is asymptotically at the escape boundary `a = a_W`, with `a_W >= d` exactly
the Case II inequality.

**`Q_II` (open).** In Case II (`2 W d <= m_i m_j` for some pair), is kind O empty for exact
rational starts? Equivalently: is `sup_n R_n < infinity` always? The static bounds cannot answer
it: as `R_n -> infinity`, Theorem V gives `W - m_i m_j/(2d) <= liminf u_n` and
`limsup u_n <= W - m_i m_j/(4b0)`, and an O orbit has `u_n -> 0` along a subsequence, which needs
`d <= m_i m_j/(2W) <= b0` -- exactly the Case II window (the right half always holds). So in Case
II the energy split, Theorem A and Theorem V are all consistent with `u_n -> 0`. This is
`is_kind_O_empty_in_case_II`, named and not asserted. The trichotomy does not depend on it; it is the
remaining step of the parent.

Note: kind B need not hold on all of Case II. The exact Case II start of
`m2-frozen-reduces-to-M1` section 5 escapes (a final departure), so it has no diameter bound; but
it is excluded from `Q_II`, which is stated for NFD orbits.

## 11. The parent assembly

The parent claim is `M2.MARGIN_ACROSS_CHANGES`: one common positive margin at every turn beyond
`S`, across every nearest-pair change. By Lemma B4 this holds **iff** B, i.e. `sup_n R_n <
infinity`; by Proposition B4' this is **iff** the diameter is bounded. So

    M2.MARGIN_ACROSS_CHANGES  <=>  sup_n R_n < infinity  <=>  sup_t Rmax(t) < infinity,

with the common margin `u* = (2/21) c_min/sup R_n` (or the sharp `104 c_min/(441 sup R_n)`), and
no gate, no switch and no carried per-trip loss. The two certificates are:

* **B certificate.** A finite `D` with `sup_n R_n <= D`, hence `diam <= D + b0` and
  `u* = 104 c_min/(441 D) > 0`. A compact forward-invariant set with gaps `>= d` containing the
  start supplies `D` by compactness.
* **O certificate.** `sup_n R_n = infinity`; infinitely many turns with `R_n` unbounded;
  `inf_n u_n = 0`; the pinch `104 c_min/441 <= u_n R_n` and `limsup u_n R_n <= c_max`; and
  `u_n R_n -> c_k` on each fixed-far-body subsequence. Deciding the orbit is then node O's job.

**Interface to H.** Where an outside-H theorem needs the H uniform bound, it enters through the B
certificate: H supplies a finite `D`, hence `u* = 104 c_min/(441 D)`. H itself is left to the H
fleet and is neither used nor renamed here. Outside H and for equal inner masses the general M1
problem, and `Q_II` here, stay open.

## 12. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-b3-trichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b3-trichotomy.chem.py
```

Results, recorded exactly:

    b4-m2-transfers-b3-trichotomy: trichotomy, A, V, pinch, Case I and Case II axis checked; 7
    named steps (joins J1, J3-J7 and the open Q_II).
    ...: not finished (46 theorems; resting 13 on sorry, 36 on assumptions)

`--sorries` lists exactly seven: `J1` (hand calculus: the Jacobi equations and the turn radius
identity), `J3` (hand real analysis: the compact maximum and the derivative tests), `J4`
(definitions/reading: NFD and final departure), `J5` (hand: conservation of `E` and `L`), `J6` (hand
calculus: the pair equation and its two identities), `J7` (hand analysis: the window bootstrap), and
`is_kind_O_empty_in_case_II` (the open parent step, not used by the trichotomy). The former `J2`
(the energy split) and the split half of the former `J5` (the angular-momentum split) are now
machine-checked algebra (section 4). Every number is an exact rational or a symbolic bound; no root
is evaluated; no float run is used. `ruff format --check` is clean on the program; `ruff check`
reports only the SIM300 (Yoda-condition) style notes that every `*.chem.py` in the tree carries, no
`E`/`F` error. `general_theorem.chem.py` was not touched, so its `--sorries` check was not run. No
other file was edited; nothing was committed. `strict_closed = false`: the six named steps are hand
or reading, no second agent has checked the file, and `Q_II` is open.

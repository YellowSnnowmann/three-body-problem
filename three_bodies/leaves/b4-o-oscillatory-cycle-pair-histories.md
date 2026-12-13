# b4-o-oscillatory-cycle-pair-histories: the pair history of a first-return rule

Serves the O group of `LEAF_B.md` (rows O1, O2, O3), as the pair-history half of the
first-return rule set the O fleet builds. Program:
`b4-o-oscillatory-cycle-pair-histories.chem.py`.
`uv run chemlean` on it prints
`ok` in the sense `not finished (18 theorems; resting 2 on sorry, 10 on assumptions)`;
`--sorries` lists exactly the two open cores of section 7. Every other theorem of the
program passes with no `sorry`.

**Status: reduced.** The lemma is a reduction (its own kind), and it is attacked as one.
The gate re-derivation, the forbidden-exchange proof on gated levels, the one-factor
Jacobi restart and the tie-routing arithmetic are **proved** (section 6 lists the joins).
The ungated-level transfer is **reduced** to two named open cores: a label-free
phase-saturated certificate, and the closure of the passage map. No state-level margin
carry is used anywhere — it was refuted by `m2-band-transfer` and is not resurrected here.

The reduction has to cover pair changes without the false state-level margin carry, and
without pretending a tie is decidable. It also keeps the note-107 source join separate
from the 12-of-195 arithmetic table.

## Sources, and what was read

| Source | Status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md` | **read in full this run.** sections 1-3 re-derived in section 1. |
| `three_bodies/notes/41-b-matched-limits.md` | **read** (through the O leaves; not reopened). |
| `three_bodies/leaves/r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | **read in full.** The decision/route at re-entry, the tie example, the L4 handoff. |
| `three_bodies/leaves/s2-jacobi-change-map.md` | **read** (norm statements, sections 2-5). |
| `three_bodies/leaves/s2-switch-gate-all-levels.md` | **read.** The 12-of-195 gate table (quoted, not recomputed there). |
| `three_bodies/leaves/s2-switch-certificate-carry.md` | **read.** Theorem A (gated shared body forbids the switch). |
| `three_bodies/leaves/m2-band-transfer.md` | **read.** The state-level carry refutation and the orbit-level open core. |
| `three_bodies/leaves/m2-gate-exact-decision.md` | **read.** The gate equivalence and the table. |
| `three_bodies/leaves/r2-g8-o-close-encounter-transitions.md` | **read.** (HN1)-(HN3), the label-free certificate (HN2), the closure (HN3). |
| `three_bodies/leaves/b4-o-oscillatory-cycle-calculus.md` | **read.** The time/binding calculus this file is a sibling of. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` | **read.** |
| Note 107's own `b_handover_gate.py`, `tests/test_b_handover_gate.py` | **not read.** Nothing rests on them. |
| Any outside paper | none used. |

`m2-gate-exact-decision` records that it did **not** re-derive the note-107 mechanics and
left them as one `sorry`. Here sections 1.1-1.2 re-derive them from the integrals of
motion, so the arithmetic table no longer rests on that `sorry`.

## 1. The gate, re-derived (note 107)

Use `G = 1`, positive masses. Let `W = -E > 0` and `L` be the angular momentum. For a
middle body `i` put

    m = m_j + m_k,   M = m_i + m,   A = m_j m_k,   B = m_i m,
    n = A / m,   f = B / M,   K = 2 W M L^2,
    p = min(r_ij, r_ik),   l = r_jk,   y = l / p.

Consider the band `max(r_ij, r_ik) <= h p`, `h >= 1`; for `h = 1` the two distances
coincide. Every exchange of their order passes through this set. Choose `0 < t < 1` and
test

    K > (A/y + B)^2 (A y^2 + B h^2)     at both y = t and y = 1 + h.        (1)

### 1.1 The arithmetic of (1)

Write `f(y) = (A + B y)^2 (A y^2 + B h^2)` and `F_h = f / y^2`. The program's
`the_gate_ratio_has_the_derivative_of_note_107` checks, as a polynomial identity in
`A, B, y, h` (with symbolic differentiation `change(f, [(y, 1)])`),

    y f' - 2 f = 2 A B (A + B y) (y^3 - h^2),      so   y^3 F_h' = y f' - 2 f.  (2)

For `A, B, y, h > 0` the factor `2 A B (A + B y)` is positive, so the sign of `F_h'` is
the sign of `y^3 - h^2` (`the_gate_ratio_decreases_where_the_numerator_is_negative`).
The turn of `F_h` is at `y = h^{2/3}`. Since `h >= 1`, `F_h` strictly decreases on
`(0, 1]`. The step "checked sign of the derivative implies monotone" is elementary
calculus, by hand; nothing in the table depends on it (join J-mono).

Consequences, all checked for every value:

* `below_one_the_gate_ratio_exceeds_its_value_at_one`: for `0 < t < 1`, `h >= 1`,
  `F_h(t) > F_h(1)`. So `K > F_h(1)` is the whole condition at the left end, and the best
  `t` is the smallest feasible one, `t -> t*` (the root in `(0,1)` of `F_h(t) = K`).
* `at_h_equal_one_the_two_ends_are_the_closed_forms`: `F_1(1) = (A+B)^3` and
  `F_1(2) = (A/2 + B)^2 (4A + B)`. Hence **the gate at `h = 1` is exactly**

        K > max( (A+B)^3, (A/2 + B)^2 (4A + B) ).                         (3)

### 1.2 The two quantities `eta` and `G0`

The mechanics of note 107 sections 1-2 give, from `L^2 <= 2 T I`, `W = U - T`,
`K <= M I U^2` and a Cauchy split of the two angular momenta, that throughout the band

    E_jk <= -eta W / (1 - y) < -eta W,     eta = 1 - (A+B)^2 C / K,        (4)

with `z = min(t, M/(2 m_i))` and `C = B h^2 + n (M z - m_i z^2)`; and the absolute gap
bound

    l <= A / (W (1 - B^2 D / K)) = G0,     D = B h^2 + A t^2.              (5)

The program checks the arithmetic around (4)-(5):

* `a_gate_at_t_makes_the_gap_denominator_positive`: `(A/t + B)^2 > B^2`, so `K > F(t) >=
  B^2 D` gives `1 - B^2 D/K > 0`; `G0` is well defined whenever the gate holds.
* `the_gap_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared`:
  `W(1 - B^2 D/K) = W - B^2 D/(2 M L^2)` when `K = 2 W M L^2`.
* `g0_grows_with_t_so_the_smallest_feasible_t_is_best`: `D = B + A t^2` rises with `t`,
  and `G0` rises with `D`; so the infimum of `G0` is at `t -> t*`.

The mechanics themselves, (4) and (5), are the note-107 source join (`note-107-mechanics`,
join J-gate). They are re-derived here from the note-107 text, not from any outside paper.

### 1.3 The 12-of-195 arithmetic table

`the_gate_table_reproduces_the_12_of_195_count` recomputes, from the exact start rows of
`three_bodies/data/any_start_longer.csv`, for each of the 195 starts and each middle body,
the class `gate / neither / frozen` at both ends of a rational interval for `W`:

* 585 cases decided, no cell `undecided` and no cell `open`;
* **26 (start, i) pairs on 12 starts** have a gate:
  101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987;
* the other **559 cells, on 183 starts**, are `neither` (`most_starts_are_ungated_...`);
* `the_gate_never_freezes_the_order_at_the_floor`: no cell has `d > G0` at the floor
  `1/1000`, so the freezing route is empty here.

This reproduces `m2-gate-exact-decision` and `s2-switch-gate-all-levels` independently (its
own copy of the `draw` rows, its own count). The four sampled levels of note 107 section 3
(101, 551, 1059, 1561) are among the 12, with the same middle bodies. The note-107 source
join of sections 1.1-1.2 is thus kept separate from the table of section 1.3: the table is
pure exact rational arithmetic and rests only on the arithmetic of (2)-(3).

## 2. Gated levels: the forbidden exchange (proved)

On a level gated for the shared body `i`, with the hysteresis rule of
`s2-hysteresis-dwell-time` (`r_P = h gmin`, change to a pair `Q` with `g_Q = gmin`), a
change `(ij;k) -> (ik;j)` at time `t1` has

    r_ij = h r_ik,    r_jk >= r_ik.                                        (S)

With `p = r_ik` and `hg >= h`, the state is in the gate band, so (4) gives `y = r_jk / p
< t < 1`, i.e. `r_jk < t p`. But (S) gives `r_jk >= p`.

**Claim.** The two are incompatible. Proof. `0 < t < 1` and `p > 0` give `t p < p`, so
`r_jk < t p < p <= r_jk`, a contradiction. The program checks the positive arithmetic:
`a_third_pair_below_t_p_cannot_be_the_nearest` shows `r3 < t p` and `r >= p` imply
`r3 < r` (here `r = p`, `r3 = r_jk`), and `the_gate_band_contains_every_equality_state`
checks that an equality state `r_ij = r_ik = p` lies in the band `max <= h p`
(`p <= h p`).

So on a gated level **the two pairs through the gated body never exchange nearest status
after time 0**. This is Theorem A of `s2-switch-certificate-carry`; the arithmetic above
is its program-level core. The step `r_jk >= r_ik` uses the rule (S), i.e. that the new
pair is a nearest of all three — a join (J-rule) read from `s2-hysteresis-dwell-time`.
On the seven levels gated for all three bodies (314, 341, 376, 1102, 1544, 1947, 1987) no
exchange occurs at all; on 101, 551, 1059, 1320, 1561 only exchanges through the ungated
bodies remain; on the 183 ungated starts the gate says nothing and section 3 applies.

## 3. Ungated levels: label-free transition boxes (reduced)

On the 183 ungated starts there is no gate. The reduction uses the compact passage as it
is set up in `r2-g8-o-close-encounter-transitions`: the passage is `(E)` the excursion
`R = S1 -> peak -> R = S1`, controlled by the drift lemma for every peak at once, and
`(C)` the compact passage from re-entry to the next launch, covered by a **finite** union
of rational boxes.

**Why the boxes are label-free.** A certified box bounds **all three** gaps, not the
current nearest pair. So a change of the nearest pair inside the compact passage does not
touch the gap floor: the floor is a minimum over all three pair distances. The nearest
label is not an input to the box certificate, and the certificate need not be
recomputed when the label changes.

**Where the label enters.** Only at the section `R = S1`, where the Jacobi variables are
defined. There the state is written in the new Jacobi variables (section 4), compared
with the stored box `N_(label)` — `N` is the union over labels — and restarted with the
fresh constants of the rule. Nothing is carried.

This is the reduction. Its two open pieces are exactly the sorries of section 7:

* **`the_ungated_transition_certificate_is_not_shown`** — a finite label-free box cover of
  the **phase-saturated** re-entry set `Q` (inner phase over the whole circle, launch
  speed up to the parabolic value). This is (HN2) of
  `r2-g8-o-close-encounter-transitions`. That leaf showed (HN2) may fail for deep
  encounters: the collision set is codimension 1 on the section, so a phase circle
  generically meets it, and a phase-saturated `Q` of positive width contains a colliding
  orbit. So (HN2) is a strong hypothesis, not a mild restriction.
* **`the_passage_map_returns_to_the_rule_set`** — the exit state lies in `N` again, with
  the launch margin restored and the peak growing. This is (HN3) / `F(N) in N`, the
  closure of the passage map, and it is node M1 (same inner pair) or the orbit-level pair
  carry of `m2-band-transfer` (change of pair).

## 4. One Jacobi isometry factor at each genuine label change

When the nearest pair genuinely changes at the exit section, the state is re-expressed by
the map of `s2-jacobi-change-map`: for `(ij;k) -> (ik;j)`,

    q' = Y + (m_j / kappa) q,    Y' = (m_i M / (kappa kappa')) q - (m_k / kappa') Y,
    kappa = m_i + m_j,   kappa' = m_i + m_k.

The program checks two exact pieces of why this costs one factor and no more:

* `the_jacobi_change_determinant_is_minus_one`: `m_j m_k + m_i M = kappa kappa'`, so
  `det A = -1`. Hence `A^{-1}` is the same change with `j` and `k` swapped: applying the
  change twice returns the same form.
* `the_jacobi_weights_carry_the_inertia_form`: the `(1,2)` entry of `A^T W' A = W`,
  `n' a - f' b c = 0` (`n' = m_i m_k / kappa'`, `f' = kappa' m_j / M`), is a mass-only
  identity. With the other two entries (also checked in `s2-jacobi-change-map`) it makes
  `A` an isometry of the weighted forms `W = diag(n, f)` and `W' = diag(n', f')`.

Consequences (join J-norm, read from `s2-jacobi-change-map` sections 3-5):

* **Weighted norm:** width is preserved **exactly** (`sigma = 1`). No factor, if widths
  are stated weighted.
* **Euclidean norm:** the factor is `sigma_1(m) <= phi = (1 + sqrt 5)/2`, an explicit
  bound with no mass dependence (their `a^2 + b^2 + c^2 <= 2`). So a Euclidean box is
  widened by at most `phi` in the **description**.
* **Applied once.** The exit box is widened by that factor, compared with the stored box
  `N_(label)`, and not carried on. So factors do not multiply
  (`the_jacobi_change_is_a_one_time_factor` of `r2-g8-o-close-encounter-transitions`).
  This is the opposite of the additive `per-switch` loss which
  `s2-switch-certificate-carry` section 4 and `m2-band-transfer` refuted: there is no
  carry at all.

## 5. The next-launch identity L4: propagate every candidate, do not select

At an inward re-entry crossing the launch pair's identity for the next launch is a
conclusion of S2, not of the box. The route is the one of
`r2-g4-ledger-L4-reentry-pair-identity-handoff`:

**At the re-entry crossing.** `decide(B)` outputs the unique nearest pair with a rational
squared margin, or `undecided`. `route(B, L)` outputs `M1` (launch pair `L` certified
strictly nearest, with a margin), `M2` (with the list of candidate pairs `B` cannot
exclude from the minimum), or `undecided`. Both are sound for every box `B`. The program
re-checks the two arithmetic facts behind them:
`a_positive_margin_gives_the_pair_order` (a certified squared margin is sound for the gap
order) and `a_tie_is_never_certified_with_a_positive_margin` (a tie of the two smallest
gaps gives `undecided` for every box, since the two answers differ).

**At a tie, carry both branches.** `route` never needs to choose: at a tie it returns
`M2` with the tie candidates, and each candidate is passed **separately** through the M2
gate. There is no selection from an enclosure. The gate reads the masses, an interval for
`W` and `L^2` — first integrals of the start, fixed — not the enclosure width
(`m2-gate-exact-decision`; `r2-g4-ledger-L4` section 8). Admission is proved for **each**
branch; a branch whose gate fails stays open, exactly as for a single candidate.

**Propagate through S2.** `next_launch_pair_is_the_s2_conclusion` is the S2 step: the
nearest pair at the next outward crossing. For each candidate branch this is exactly the
closure question of section 3. If a strict sign is available before the exit section, it
fixes the label arithmetically (`a_positive_margin_gives_the_pair_order`); otherwise both
branches are carried.

**The exact tie is not decidable from the box.** `r2-g4-ledger-L4` section 6 gives an
exact rational start with `E < 0` whose re-entry has `r_ca = r_cb` exactly (an isosceles
mirror symmetry), so `decide` is `undecided` for every box there. The reduction handles
this by carrying both branches, not by widening a box until the tie separates. Whether a
rational start can re-enter with the launch pair `r_L` exactly equal to the smallest other
gap (a non-symmetric codimension-1 coincidence) is open (their section 9); the reduction
does not need it to separate.

## 6. What this does and does not use

The reduction is assembled from proved pieces plus named joins. It does **not**:

* carry a state-level margin across a change of pair — `m2-band-transfer` refuted that
  (an exact gate state has `u_ik < 0`), and section 4 carries none;
* sum a per-switch loss — `s2-switch-certificate-carry` section 4 shows the additive form
  uses up any margin; section 4 restarts with fresh constants instead;
* pretend the tie is decidable — section 5 carries both branches;
* treat "gate fails" as "no exchange occurs" — it only means the note-107 test is silent.

Joins made by reading (no program checks them):

* **J-mono.** Checked sign of `F_h'` implies `F_h` is monotone. Elementary calculus.
* **J-gate.** Note 107 sections 1-2: (1) excludes the band `y in [t, 1+h]`, and (5)
  bounds `l` by `G0`. Read and re-derived as text; the inequalities `L^2 <= 2 T I`,
  `K <= M I U^2` and the Cauchy split are note 107's.
* **J-rule.** The hysteresis rule (S) is `s2-hysteresis-dwell-time` section 3, read.
* **J-norm.** The weighted isometry (`sigma = 1`), the Euclidean factor `sigma_1 <= phi`,
  and the "one factor" reading are `s2-jacobi-change-map` sections 3-5, read.
* **J-vectors.** The scalar identities are about components; the vector case (plane or
  space) is the standard polarisation argument. Read.
* **J-L4.** The `decide`/`route` soundness and the tie example are `r2-g4-ledger-L4`,
  read; the program re-checks only the two scalar arithmetic facts.

Named `sorry`s (the only two in the program):

1. `the_ungated_transition_certificate_is_not_shown` — the label-free phase-saturated box
   certificate (HN2). May fail for deep encounters.
2. `the_passage_map_returns_to_the_rule_set` — the closure `F(N) in N` (HN3), node M1 /
   the orbit-level carry.

## 7. Interface to the O parent, and to H

* **To O1.** The return structure is the rule's (N2), not this lemma's; this lemma supplies
  the pair-history bookkeeping: on gated levels the label is fixed after time 0; on
  ungated levels the label changes are handled label-free and restarted once.
* **To O2.** Peak divergence needs the binding contraction of `b4-o-oscillatory-cycle-calculus`
  section 2; this lemma does not supply it.
* **To O3.** This is the lemma that O3 needs: every compact transition, including changes
  of pair, is either forbidden (gated, section 2) or covered by label-free boxes with a
  one-time Jacobi restart (sections 3-4). The open piece is exactly the certificate
  existence (HN2) plus the closure (HN3), both named above.
* **To H.** Nothing here depends on H. Where the O orbit enters the polar band, H's
  interface is `s2-transversal-exit-section` and the closure (HN3); that dependency is left
  to the H fleet, as instructed.

## 8. Honest status

Proved (program-checked, no `sorry`): the gate arithmetic of section 1 (derivative,
monotonicity, `h = 1` closed forms, positivity and monotonicity of `G0`); the forbidden
arithmetic of section 2; the Jacobi determinant/weight identities of section 4; the two
routing facts of section 5; the 12-of-195 table of section 1.3.

Reduced, not proved: the ungated-level transfer (section 3) and the next-launch identity
L4 (section 5), to the two named cores. So `strict_closed = false`: there is an open
reduction and two read-only joins.

A second agent should check, in particular: (a) that section 2 covers both directions of
the exchange (it does, by swapping `j` and `k`); (b) that section 3's "label-free" claim
really is independent of the nearest label at every time inside the passage, including at
the section itself; (c) that the two routing facts of section 5 are the whole of `route`'s
soundness (they are, with `r2-g4-ledger-L4`'s join J-L4); (d) that no constant from this
file silently depends on the peak.

Not run: the full test suite and ruff (deferred). `general_theorem.chem.py` was not
touched, so its `--sorries` is unchanged.

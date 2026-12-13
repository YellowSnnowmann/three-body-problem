# r2-g1-drift-uniform-S-star: one section radius for the margin of a single trip

Serves g1-drift. Kind: computation. Program: `r2-g1-drift-uniform-S-star.chem.py`.

**Status: proved-conditional.** Given DR with a loss `C_L S^-3/2`, the one-trip statement is
proved by algebra in the chem file, with the corrections in section 3. DR is the one named
`sorry` (`DR_uniform_in_B`). The second part (what S2 and M1 must still deliver) is a statement
of obligations, not a proof. It is stated exactly in section 4.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `leaves/s1-escape-and-return-endpoint-hypotheses.md` sections 2, 3, 6 item 4, and its chem file | read |
| `notes/108-b-tail-work.md` section 5 | read in part (section 5 only) |
| `leaves/m1o-no-summable-shortcut.md` | index status read (first lines). Not re-read. Nothing here rests on it. |
| `r2-g1-drift-pointwise-from-integrals`, `r2-g1-drift-scaling-general-range` | **are in this repo** (an earlier version of this note said they were not). Header and statements of DR read in review (pointwise: `ds <= 160 S^-3/2`, `da <= 540 a_hi^2 S^-3/kappa`, constants free of B; they are proved-conditional on H1/H2, Lemma I, Theorem A, named sorries there, in normalised units). Not re-derived, and `C_L` below is not yet matched to their constants. `C_L` stays an input. The general range `a0` in `[a_lo,a_hi]` is the scaling leaf's, by hand there. |

Joins that no program checks:

1. **DR with exponent 3/2, uniform in B, for every `S >= S*`.** Not shown here. Named sorry.
   The two r2-g1 leaves above derive it conditional on their own named sorries. `S*` must also
   cover their NOHIT floor (`|s0| >= 320 S^-3/2`, and `|s0| >= S^-1/2` for the `|s|` form, in
   `a0` units). The launch spin floor `s0^2 >= kappa d + j_*/2 > 0` supplies it once `S` is large.
2. `T = S^(3/2)`. "`S >= (4 C_L/j_*)^(2/3)`" is "`T >= 4 C_L/j_*`" because `x -> x^(3/2)`
   is increasing. The chem file works with `T`.
3. The generic theorems are used at `s0 = |s|(t0)`, `s2 = |s|(t)`, `a0 = a(t0)`, `a2 = a(t)`,
   and `J(t)` for the excursion. chemlean does not link the unknowns of different theorems.
   The assembly theorem `uniform_S_star_one_trip` joins its parts with `and`.
4. Textbook Kepler: `r >= a(1-e)`, `|s|^2 = kappa a (1-e^2)`, so `|s0|^2 <= kappa a_hi`
   (so `s_max = sqrt(kappa a_hi)` bounds the launch spin).
5. The same section radius `S` is used at launch and re-entry (read from `LEAF_B.md`).
6. Section 4 is by hand.

`uv run chemlean` on the file: "not finished", 14 theorems, 2 resting on sorry (the sorry and
the assembly). `--sorries` lists one: `DR_uniform_in_B`. The other 13 rest only on assumptions.

## 1. Setting

Constants fixed once for all trips, none depending on B or on the trip:
`kappa = G(m_i+m_j)`, the floor `d > 0`, the interval `d <= a_lo < a_hi`, the launch margin
`j_* > 0`, and the DR constants `C_s, C_a` (so `ds <= C_s S^-3/2`, `da <= C_a S^-3/2` for
`S >= S*`). Put

    s_max = sqrt(kappa a_hi),
    C_L   = 2 s_max C_s + kappa d^2 C_a / a_lo^2,
    Loss(S) = 2 s_max ds + kappa d^2 da / a_lo^2  <=  C_L S^-3/2.        (1)

(1) is `loss_coefficient`. The formula for `Loss` is the one of `J_loss_under_drift` in the s1
leaf. If the other two r2-g1 leaves give a different explicit `C_L`, replace it. Nothing below
uses its form, only `Loss(S) <= C_L S^-3/2` with `C_L` free of `B`, `S`, `j_*` and the trip.

`J = |s|^2 - 2 kappa d + kappa d^2 / a` as in the s1 leaf. A trip is *launched with margin*
`>= j_*` if `J(t0) >= j_*`, `a(t0)` in `[a_lo + da, a_hi - da]`, `R = S` at `t0`.

    S_0 = max( S*, (4 C_L / j_*)^(2/3), 2 a_hi + d ).

## 2. Theorem (one trip)

Assume DR. For every `S >= S_0`, every trip launched with margin `>= j_*` and
`a(t0)` in `[a_lo+da, a_hi-da]`, and every `t` in the excursion, in particular at re-entry:

1. `J(t) >= 3 j_*/4 >= j_*/2`. So the re-entry margin is at least `j_*/2`.
2. inner gap `a(1-e) - d >= j_*/(4 kappa)`.
3. spin floor `|s|^2 >= kappa d + j_*/2`.
4. eccentricity cap `1 - e^2 >= d/a >= d/a_hi`.
5. far gaps `R - r >= d` (since `r <= a(1+e) < 2 a_hi <= S - d`).

All bounds depend only on `(kappa, d, a_lo, a_hi, j_*)` and on `C_L`. None depends on B.
(They are as independent of B as DR is. This is where DR's uniformity enters.)

Proof.

* DR gives `|a(t) - a0| <= da`, so `a(t)` in `[a_lo, a_hi]`, and `| |s|(t) - s0 | <= ds`.
  Since `a_lo >= d`, `d <= a(t)`.
* `spin_square_loss_no_floor`: `s2^2 >= s0^2 - 2 s_max ds`. `inverse_axis_loss`:
  `kappa d^2/a2 >= kappa d^2/a0 - kappa d^2 da/a_lo^2`. Adding, `J(t) >= J(t0) - Loss`
  (same two-line sum as `J_loss_under_drift`, joined by reading).
* `T = S^(3/2) >= 4 C_L/j_*` since `S >= (4C_L/j_*)^(2/3)`. By (1), `Loss <= C_L/T`, so
  `Loss <= j_*/4` (`loss_below_quarter_margin`). With `J(t0) >= j_*`, `J(t) >= 3 j_*/4`
  (`margin_halved_not_lost`). This is item 1.
* Item 2: `inner_gap_from_margin`. `J >= j_*/2 >= 0`, `d <= a(t)`, `0 <= e < 1` give
  `a(1-e)-d >= J/(2 kappa) >= j_*/(4 kappa)`. (`e < 1` holds because `|s|^2 > 0` by item 3.)
* Item 3: `spin_floor_from_margin`, using `a(t) >= d`.
* Item 4: `eccentricity_cap_from_margin`, `inverse_axis_cap`, with `a(t) <= a_hi`.
* Item 5: `far_gap_at_S0` with `S >= 2 a_hi + d`. QED, modulo DR and the joins of the header.

## 3. Corrections to the statement as given

1. **The factor 4 is not sharp.** `Loss <= j_*/2` suffices for items 1 to 4: `(2 C_L/j_*)^(2/3)`
   would do, with `J(t) >= j_*/2` exactly. The task's `4` gives `Loss <= j_*/4` and
   `J >= 3 j_*/4`. The statement is true as given (it is the safer, larger `S_0`).
2. **The condition `ds <= |s(t0)|` of the s1 leaf is not needed.** If `ds >= s0`,
   `s0^2 - 2 s_max ds < 0 <= s2^2`. So `spin_square_loss_no_floor` needs only `s0 <= s_max`,
   `s2 >= 0`. This removes a hidden extra requirement on `S`.
3. **`S*` must absorb everything DR needs** (its range of validity, and that `da, ds` are small
   enough that `[a_lo+da, a_hi-da]` is non-empty). The statement is not false without this
   (an empty interval makes it vacuous), but then it says nothing. I add no clause for it. It is
   part of `S*`, and `S*` is whatever DR gives.
4. **The re-entry margin is `j_*/2` or better, not `j_*`.** This is the point of section 4.
5. **"All independent of B" is conditional on DR being uniform in B.** That is the sorry. The
   algebra adds no `B` dependence.

## 4. What S2 and M1 must still deliver

Take trips `n = 1, 2, ...` through the same section `S >= S_0`.

**4a. Inheriting the margin does not work with one fixed S.** Suppose the only thing known about
the next launch is that it is the re-entry state, `j_{n+1} >= j_n - L` with
`L = Loss(S) > 0` fixed. Then after `n` trips the guaranteed margin is `j_1 - n L`, which is
`<= 0` once `n L >= j_1` (`inherited_margin_after_n_trips`). The loss per trip is a constant
for a fixed `S`: it does not shrink with `n`, and does not need a divergent series to fail.
(This is a statement about what the argument guarantees, not a dynamical counterexample.)
The same conclusion holds with growing returns: note 108 section 5 gives `W(S) = infinity` for
unbounded returns, read, not rechecked, so no total drift over all trips can be bounded.

**4b. One S for all trips needs a fresh `j_*` at every launch.** If every launch has
`J >= j_*`, `a` in `[a_lo+da, a_hi-da]` and `R = S`, the theorem of section 2 applies to each
trip alone, and the losses never add (`fresh_margin_each_trip`). So what S2 and M1 must give is:

* (O1) at **every** launch (the exit from each close encounter, not only the first), the
  margin `J >= j_*` with one number `j_*` for all trips;
* (O2) at every launch, `a` in `[a_lo + da(S), a_hi - da(S)]` with one pair `a_lo >= d`, `a_hi`;
* (O3) the section radius is `S >= S_0` for all trips, and `S*` of DR covers them all;
* (O4) `j_*` is **not** obtained from the previous re-entry state. The re-entry margin
  `j_*/2` (or `3 j_*/4`) is strictly below `j_*`, and the encounter must restore it. What
  the encounter does to `J` is not in this leaf. It is the open gap that
  `m1o-no-summable-shortcut` (index status only) says has no summable shortcut.

(O1) to (O4) are not proved here, and I do not know them to be true. M1 is not closed by this
leaf. DR is also not closed.

## 5. Variable section radius: a remark, not a claim

One might choose `S_n` growing with `n` so that `sum C_L S_n^-3/2 < j_*/2` and inherit.
It needs the n-th excursion to reach out to `S_n` at least. Trips with a small turn radius
(bounded returns that keep recurring) would not, and then they are charged at a smaller
section. I did not work this out. No result here depends on it.

## 6. Left, as sublemmas

* DR, uniform in B, with exponent 3/2 and explicit `C_s`, `C_a` (named sorry).
* (O1) and (O2): a uniform launch margin and axis interval from S2 at every launch.
* (O4): the effect of a close encounter on `J`; whether `j_*` can be restored.

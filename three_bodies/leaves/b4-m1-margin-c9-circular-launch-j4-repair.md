# b4-m1-margin-c9-circular-launch-j4-repair: the mode-separated J4, J5', and range (iii)

Node M1 of `LEAF_B.md`, kind computation. Serves `m1o-equal-mass-circular-launch.md` section 5
(range (iii)) and repairs its audit `r2-g2-m1-circular-launch-j4-order-audit`. Program:
`b4-m1-margin-c9-circular-launch-j4-repair.chem.py`.

**Status: proved-conditional, reduced to J4'-mode.** Range (iii) closes for every failing arc **only
given J4'-mode** (mode separation): the arc must force the `+-2p` Fourier component of `J` to vanish,
so that the residue (5.1) is `0` as a series. That interface is **not** shown here and is **not**
inherited: the audit's "Scope of the refutation" explicitly leaves it open and states that at
`w = 1` the modes do not separate. It is the one real remaining knot. What this file does settle: the
previous attempt (this same file) repaired the order count J4 mode by mode, proved J5', then read the
residue (5.1) *at the constant point*, found `0` on the arcs whose transverse tilt has order `m > 0`,
and left range (iii) "reduced to J7m". That reading is wrong. The residue restricted to the arc is a
**power series in the arc parameter**, and it is its **leading term**, not its constant term, that
the equation `J = 0` constrains. At the leading term the two clock equations reappear with the
**leading coefficients of the transverse tilt** in place of the constant-point values, and J6's
nonvanishing applies to those. So the extra constant-point hypothesis J7 is not needed: **given
J4'-mode**, the residue argument excludes every arc of finite tilt order `m >= 0`, and the tilt
condition (1) of note 129 is used only to exclude the identically zero case `m = infinity` (the
circular Sitnikov family, `e` on the normal axis). The J7/J7m open knot is dissolved. The named
interfaces that remain are J4'-mode (open, the crux), J5' (textbook), R1 and J-e.

## Joins by reading, and sources

Read in full in this task: note 129 (all), note 125 (all), note 124 (all), and the leaves
`m1o-equal-mass-circular-launch.md`, `r2-g2-m1-circular-launch-j4-order-audit.md`,
`r2-g2-m1-circular-launch-j5-j6-joins.md`. Read now for the first time: notes 124 and 125, which the
previous attempt left unread. This matters: note 125 sections 1 to 6 fix the arc as a **real
algebraic power series** and give the height descent, and note 124 section 4 fixes the reduction to
a prime field and reads the residue of `pJ` at a **single coefficient of `t`** at the constant point.
Both confirm the framework below, and neither supplies the constant-point tilt nonvanishing. Not
read: note 74, note 130, notes 127, 128, 181. No outside paper. No float is used anywhere; every
number in the program is a `Fraction`.

Joins that no program checks:

1. **J-a (hand).** Planar slice: the spatial `J` restricted to planar data is the planar `J`.
2. **J-b (hand).** The zero-mean primitive is the flow average and is chart-independent.
3. **J-c (hand).** Truncation: a term with `order + 6(a+b) > N` cannot reach the circle at order
   `<= N`. The audit's program re-checks `J` with weight 3; this file keeps weight 6 and does not
   repeat that re-check (program docstring, "J-c ... unchanged").
4. **J-d (hand).** The complex base points give a polynomial identity; the same reader `circle` as
   the audit. See the caveat in section 8.
5. **J4'-mode (interface, open).** The `2p` clock reads the `+-2p` Fourier component, and on the arc
   that component is `(5.1)`. This needs mode separation: at the launch `lambda = 0`, `w = 1`, so
   the *value* of `J` sums every mode (audit section 1, "Scope of the refutation"). The audit records
   that if the clock could separate modes, only `0` and `+-2p` would matter --- but it explicitly
   does **not** establish that separation, and says the modes do **not** separate at `w = 1`. This
   file does not re-derive it and must not be read as inheriting it; it is assumed and named in
   section 7. It is the `sorry` inside the theorem `range_iii_closes_for_every_failing_arc`, and the
   crux of the whole conditional closure.
6. **J5'-textbook (recalled).** A rational prime has a prime above it in `O_F[1/N]`; residue degrees
   multiply; Frobenius is injective on a finite field. Proven-conditional (section 3).
7. **R1 (interface).** The failing arc is real and its limit point lies in the closed note-129 box
   with `z.z = 2K`; arithmetic re-checked in this program. Read now in note 125 sections 1 to 6
   (the arc is a real algebraic power series), still taken as an interface for the box.
8. **J-e (computation).** The pole law J4' is computed at `p = 7` for `j = 1, 2`; nothing is shown
   for all `p`. Held as the `sorry` `the_mode_2p_pole_law_for_every_prime`.

## 1. What the audit refuted, and the repair J4'

The old leaf's **rule B** said `p^j J`, read at the launch (all modes summed), is `p`-integral
through `N' = 4p+2+3j` with residue (5.1). The audit refuted exactly this: at `p = 7` the whole `J`
has poles of valuation `-1, -2, -3` at orders `26, 29, 32 < N' = 33`, in the modes
`+-(p-3), +-(p-1), +-(p+1) = +-4, +-6, +-8`, from the **quadrupole** paired with the tide
`l = p-1 = 6`.

The repair is the **mode-separated** statement, which is all the clock uses:

> **J4'.** Equal masses, planar slice, exactly circular launch (`xi = 0`), `p = 7`, `j = 1, 2`. In
> the Fourier modes `+-2p` of the inner longitude, on the circle: `p^j J` is `p`-integral through
> order `N' = 4p+2+3j`, vanishes modulo `p` at every order below `N'`, and its `p^(-j)` part at order
> `N'` equals the single tide `l = 2p`'s residue (5.1). The residue is nonzero at some base point.

Program theorems `mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j1` and `..._j2`
compute this exactly at the four base points `(Y,A,B) in {(2,2,1),(3,1,1),(5,2,3),(2,3,5)}`:

| j | `N'` | `+-14` integral below `N'` | residue at `N'` | matches single `l = 14` tide |
| --- | --- | --- | --- | --- |
| 1 | 33 | `p J` integral, `= 0 mod p` below 33 | `p^(-1)` at 33 | yes (mod p) |
| 2 | 36 | `p^2 J` integral, `= 0 mod p` below 36 | `p^(-2)` at 36 | yes (mod p^2) |

The contrast theorem `mode_summed_rule_B_fails_while_the_2p_clock_mode_is_clean_p7` reproduces the
false part: the whole `J` is `p`-integral below `26`, has its first poles at `26` in the modes
`+-4, +-6, +-8` and never `+-14`, and the `+-14` mode has no pole below `33`. So the failure is real,
lies outside the clock mode, and the true part J4' holds there. Nothing is claimed for `p = 11` or
for all `p` in the program (J-e).

The audit names mode `0` together with `+-2p` as the only modes a separated clock could read, but it
does not compute mode `0` itself. Theorem `mode_0_is_p_integral_through_33_at_p7` now checks it
directly at `p = 7`: in mode `k = 0`, `J` is `p`-integral through order `33` at all four base points,
with the order-`33` coefficient integral. So at `p = 7` mode `0` is benign and the first `p`-pole
sits in the clock modes `+-14`. This is an exact check at one prime; it supports, but does not
replace, the open mode separation J4'-mode.

## 2. J5': a prime p = 3 mod 4 works without note 124's choice

The earlier `r2-g2-m1-circular-launch-j5-j6-joins` proves this; the program re-checks the elementary
parts. `-1` is a square mod `p` iff `p = 1 mod 4` (checked for `p < 400`), which is why note 124
section 4 --- a map to `F_p` with `i` in it --- forces `p = 1 mod 4`. The leaf needs only a **ring map
to some `F_q`**: for `p = 3 mod 4` not dividing `N`, take a maximal ideal of `R = O_F[1/N]`, get
`F_q = R/m` of characteristic `p`, `q = p^f` with `f` even, units nonzero, and Frobenius `x -> x^p`
injective. Program `J5_prime_a_prime_3_mod_4_works_via_a_ring_map_to_F_q` (before its `sorry`) and
`infinitely_many_primes_3_mod_4`. **Proved-conditional** on J5'-textbook.

## 3. J6: the constant-point factors are nonzero

`w^2 = 2K - |e x z|^2` and `3w^2 - K = 5K - 3|e x z|^2` (Lagrange; checked on `{-1,0,1}^6`). With
`z.z = 2K` and the box `|e x z|^2 <= 3K/32`: `w^2 >= 61K/32 > 0` and `3w^2 - K >= 151K/32 > 0`. So
`w` and `3w^2 - K`, evaluated at the **constant point**, are nonzero real algebraic numbers, hence
units of `R` after inverting finitely many primes. Theorem
`J6_w_and_three_w_squared_minus_K_are_nonzero_in_the_box`. This is J6' of the j5-j6 leaf, an
interface on R1.

## 4. Why the previous reading was wrong, and the corrected residue lemma

Put `e = Y/R`, `e.e = 1`, and for `sigma = +-` let `g_sigma = (1, -sigma i, 0)/2`, so that
`e.g_sigma = (e_1 - sigma i e_2)/2` and

    (e.g_+)(e.g_-) = (e_1^2 + e_2^2)/4.                              (4.1)

Write the arc as in note 125: an algebraic power series in an **arc parameter `tau`** with
`e.e = 1`, exactly circular (`xi = 0`), and `J = 0` identically. The residue (5.1) of the previous
attempt is

    Res_j = (c M_(2p) a_(2p)) sum_{sigma} (-1/(2 sigma i))^j (e.g_sigma)^(2p)
                    * (B0^j (1/R))|_{(e,z)} ,      read at order N' = 4p+2+3j,      (4.2)

a fixed polynomial in the launch data, with `B0(1/R)| = -w` and `B0^2(1/R)| = 3w^2 - K` at the
constant point. Forced to the arc, `Res_j` becomes a power series in `tau`. The previous attempt read
`Res_j` **at the constant point** (`tau = 0`) and, seeing `Res_j(0) = 0` whenever `e.g_sigma(0) = 0`,
concluded the `m > 0` class open. But the equation the arc actually gives is

    Res_j(tau) = 0      as a power series in tau,   j = 1, 2,   (J4'-mode),                  (4.3)

so the constraint is on the **leading coefficient** of `Res_j`, not on its constant term.

> **Lemma J7m' (the corrected reading).** Let the arc be as above, with the tilt `e_1^2 + e_2^2` **not
> identically zero**, and suppose (4.3) holds for `j = 1, 2`. Write `e.g_sigma = alpha_sigma
> tau^(mu_sigma) + ...`, with `alpha_sigma != 0` its leading coefficient (finite because the tilt is
> not identically zero). Then `Res_1(tau) = 0` is impossible; hence the tilt is identically zero.

*Proof.* `(e.g_sigma)^(2p) = alpha_sigma^(2p) tau^(2 p mu_sigma) (1 + ...)^(2p)`, so this factor has
exact order `2 p mu_sigma` in `tau` and leading coefficient `alpha_sigma^(2p) != 0`. The other factor
`(B0^j(1/R))|_(e,z)` is a fixed polynomial in `(e,z)`, analytic along the arc, equal at `tau = 0` to
`-w` (for `j = 1`) and `3w^2 - K` (for `j = 2`), both nonzero by J6.

On a **real** arc (R1) the two orders are in fact equal. Since `e_1, e_2` are real, `e.g_+ = (e_1 -
i e_2)/2` and `e.g_- = (e_1 + i e_2)/2` each have order `min(order e_1, order e_2)`: a real leading
term cannot cancel an imaginary one, and when the orders agree the leading term `(theta_1 -+ i
theta_2)/2` is nonzero because `(theta_1, theta_2) != (0,0)`. Hence `mu_+ = mu_-` on a real arc, and
the first case below is vacuous there. It is kept because the lemma is stated for a general (possibly
complex) arc, where the program checks it.

*Case `mu_+ != mu_-`.* By symmetry say `mu_+ < mu_-`. Then `(e.g_+)^(2p)` has the lower order, so the
leading coefficient of `Res_1` is `(c M_(2p) a_(2p)) (-1/(2i)) alpha_+^(2p) (-w)`, a nonzero
element of `R`. Hence `Res_1 != 0`, contradicting (4.3). (Vacuous for a real arc, as just noted.)

*Case `mu_+ = mu_- = mu`.* The leading coefficient of `Res_1` is
`(c M_(2p) a_(2p)) (-w) [(-1/(2i)) alpha_+^(2p) + (1/(2i)) alpha_-^(2p)]`, which vanishes only if
`alpha_+^(2p) = alpha_-^(2p)`. The leading coefficient of `Res_2` is
`(c M_(2p) a_(2p)) (3w^2 - K) (-1/4) [alpha_+^(2p) + alpha_-^(2p)]`, which vanishes only if
`alpha_+^(2p) + alpha_-^(2p) = 0`. Together, `alpha_+^(2p) = 0`. This forces `alpha_+ = 0` after
reduction, because in the field `F_q` the equation `x^(2p) = 0` has only the solution `x = 0` (a
field has no nilpotents; this zero-detection is all J5' needs --- the map `x -> x^(2p)` itself is
only 2-to-1, since `(-1)^(2p) = 1`). But `alpha_+` is the leading coefficient of `e.g_+` at a finite
order, so `alpha_+ != 0`; put its reciprocal into `N` (section 2) so `alpha_+ != 0` in `F_q`.
Contradiction. `End of proof.`

So, **given J4'-mode (4.3)**, on any range-(iii) arc `e_1^2 + e_2^2` **is identically zero**. Since
`e` is real (`R1`) and `e.e = 1`, this forces `e_1 = e_2 = 0` identically: `e = (0, 0, +-1)`, the
**circular Sitnikov family**, the outer vector on the normal axis. Program theorem
`shifted_leading_residue_forces_the_uniform_tilt_to_vanish` checks this algebraic core over
`F_(p^2)` at `p = 7, 11, 19, 23, 31, 43`: the zero-detection `x^(2p) = 0` only for `x = 0` on all of
`F_(p^2)`, and, for a real tilt, that no pair `(alpha_+, alpha_-)` with `alpha_+ alpha_- != 0`
satisfies both leading equations.

## 5. Range (iii) closes, conditional on J4'-mode

The circular Sitnikov family (`e` on the normal axis, `e_1 = e_2 = 0`) is exactly invariant and has
`J = 0`; the sibling leaf `m1o-equal-mass-circular-launch.md` (section 7) names it. Note 129 section 6
is the height descent and does **not** name it. It is the only arc left by Lemma J7m'. But it
**violates the tilt condition (1) of note 129**:

    e_1^2 + e_2^2 >= R^(-beta),     beta > 0.                        (T)

On the normal axis the left side is identically `0`, while `R^(-beta) > 0`; the hypothesis fails at
every launch. Program theorem
`sitnikov_normal_axis_fails_the_tilt_condition` checks that `e_1 = e_2 = 0` gives left side `0` for
every `beta`. So no range-(iii) arc satisfies the hypotheses of Lemma L, and with sections 1 to 3:

* J4' (mode-separated, computed at `p = 7`, `j = 1, 2`; all-`p` is J-e),
* J4'-mode separation (section 7, **open**),
* J5' (section 2), J6 (section 3), R1 (section 7),

the assembly `range_iii_closes_for_every_failing_arc` runs the section-5.2 contradiction:
`Res_1 = 0` and `Res_2 = 0` at the leading order force `alpha_+^(2p) = alpha_-^(2p) = 0`, hence
`e.g_+ = e.g_- = 0`, contradicting `(e.g_+)(e.g_-) = (e_1^2+e_2^2)/4` on any arc whose tilt is not
identically zero; the identically zero case is J7m' and (T). Theorem
`J7_and_J7m_are_not_needed_the_arc_forces_the_uniform_tilt_to_vanish` states the dissolution of the
old obstruction.

So **range (iii) is closed only conditionally: on J4'-mode (the open mode separation), J4'/J-e, J5'
and R1.** The leaf's Lemma L is no longer blocked by J7m, but it is now blocked by J4'-mode, which
the audit leaves open. The previous attempt's `range_iii_is_reduced_to_J7m_...` is superseded: it read
a series at its constant term where the proof needs its leading term. It is replaced by a reduction to
J4'-mode, not by an unconditional closure.

## 6. What this changes in the parent leaf

* Section 5.2 of `m1o-equal-mass-circular-launch.md` says `e_1^2 + e_2^2` is "a unit by tilt
  condition (1)". The correct statement (given the open J4'-mode): after the clock, `e_1^2 + e_2^2`
  is *forced to vanish identically*, and condition (1) then excludes the arc. The parent uses the
  same factor, in the strong direction; the phrase "at the constant point" should read "on the whole
  arc".
* J7 is not a separate join. It was listed in `r2-g2-m1-circular-launch-j5-j6-joins` section 6 and in
  the previous attempt as an open hypothesis. It is now a consequence of `J = 0` plus the clock.

## 7. The named interfaces that remain

1. **J4'-mode (the `sorry` in `range_iii_closes_for_every_failing_arc`, and the crux).** At
   `lambda = 0` the value of `J` sums all modes; the clock uses the `+-2p` component. A reason that
   the arc forces that component to vanish (or that lower modes cannot reach order `N'`) is assumed,
   not shown. The audit explicitly does **not** provide it and states that at `w = 1` the modes do
   **not** separate, so this is not inherited from it. This is the real remaining knot; the previous
   attempt folded it into J4' without naming it. The mode-`0` check (`mode_0_is_p_integral_through_33_at_p7`)
   removes one alternative at `p = 7`; it does not establish the separation.
2. **J5'-textbook.** The recalled algebra of section 2.
3. **R1.** Real arc, box, `z.z = 2K` (note 125 sections 1 to 6 read; box taken as interface).
4. **J-e.** J4' for all primes and all `j`.

## 8. Program results, and the reader caveat

`uv run chemlean three_bodies/leaves/b4-m1-margin-c9-circular-launch-j4-repair.chem.py` runs the
exact checks and ends `not finished (16 theorems; resting 4 on sorry)`. `--sorries` lists the
four named gaps of section 7. Every non-sorry theorem is an exact `Fraction` check and passes; none
is false; no float is used. At `p = 7` it prints the mode-summed first pole at order `26` in the
modes `+-4, +-6, +-8` and the clean `+-14` clock at `33, 36`, exactly as J4'. It also checks that
mode `0` is `p`-integral through order `33` at the four base points.

**Caveat (J-d).** `circle` reads `J` at `r = 1` with `Y = Y0 in Q` using the stored `Y` exponent.
For the outer complex combination this is the same reader the audit used; the p-adic comparison is
self-consistent under it. Whether it reads the true `J` on the circle at a generic complex base point
rests on the audit's J-d, inherited unchanged.

## 9. What would refute this

* **J7m'.** A range-(iii) arc, finite tilt order, with `Res_1(tau) = 0` as a series. Lemma J7m' says
  none exists; the program finds the algebraic core intact at six primes.
* **J4'-mode.** A failing arc on which the `+-2p` component is nonzero while the summed value is
  zero. This is the interface, not a claim.
* **The closure.** An exactly circular, tilted, equal-mass arc with `J = 0` and `e_1^2+e_2^2` not
  identically zero. **Given J4'-mode**, Lemma J7m' forbids it; the identically zero case is the
  excluded Sitnikov family. Without J4'-mode the refutation would also need a failing arc whose
  `+-2p` component is nonzero while the summed value is zero (bullet above).

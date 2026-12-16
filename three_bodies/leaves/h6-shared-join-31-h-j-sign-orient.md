# h6-shared-join-31-h-j-sign-orient: the sign of the cos 2 lam ripple is a recorded convention that no consumer conclusion uses

Shared join **h-j-sign-orient**, of type **J-source**. The source is
[r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) section 1: the frame and the
orientation that fix `eps = -1`, and with it the sign `+` of the section ripple (3.2)/(5.1).
The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
which reads that sign in its section 2 and repeats the agreement of two routes in section 11.
The route asked for by the task is: record the convention, and show the inessentiality that
the consumer states in one sentence ("Nothing below depends on it, since the bracket `B`
carries both signs"). This file does both, once. It also verifies that the consumer's own
program is sign-free: the orientation sign appears nowhere in it, only in the prose.

**Status: proved for the inessentiality; the convention is a recorded reading and is inert.**
Every step of the inessentiality is shown below and checked by the companion program
[h6-shared-join-31-h-j-sign-orient.totum.py](h6-shared-join-31-h-j-sign-orient.totum.py).
There is no `sorry`, no new join made only by reading, no open reduction and no missing case.
The one reading this leaf records is the source's own convention (the prograde identification
and the frame algebra); it is recorded because the consumer names it, and the proof below
shows that no consumer conclusion uses its value. So the convention adds no proof burden.
[H-CLOSURE](H-CLOSURE.md) also asks for an independent second-agent recheck of every node;
this pass is a single agent and does not claim one. That recheck is owed by the tree, not by
this file, and no statement below depends on it.

## The shared statement

Write `lam` for the inner longitude, `n = 1 + O(p^2) > 0`, and let `eps in {+1, -1}` be its
rate, `dlam/dt = eps n`. Let `P0 = gamma p^6 W^3 > 0`, `c = sigma p > 0`, and let `K0` be the
positive number `K0 = (3/4) P0 c = (3 nu sqrt(K)/8) W^3 p^7` at `n = 1`.

**(S) The convention.** The source's frame gives `q x dq/dlam = i x g = -k`. The inner spin
is along `+k`, so the inner motion is prograde, `q x qdot` along `+k`. Then `eps = -1`, and
the ripple of `C` at the section is

    C_old - C_new = +(3/4) P0 c cos 2 lam + O(p^8) = +K0 cos 2 lam + O(p^8).      (S)

**(I) The inessentiality.** Let `s in {+1, -1}` be the sign of the ripple coefficient, so that
the section ripple is `s K0 cos 2 lam` with `K0 > 0`. The consumer's per-circuit object is
`J = s C0 B`, with `C0 = (nu K/(4 pi gamma)) W^3 > 0` and `B = cos 2(lam_0 + A) - cos 2 lam_0`.
Then every conclusion the consumer draws is the same for `s = +1` and `s = -1`. Precisely:

1. **Both phases, one pair.** `B(0) = cA - 1` and `B(pi/2) = 1 - cA = -(cA - 1)`, `cA = cos 2A`
   (the consumer's `J-TRIG`). For either `s`, the two values of `J` are `s C0 (cA - 1)` and
   `-s C0 (cA - 1)`; their product is `-C0^2 (cA - 1)^2 < 0` when `cA < 1`. So they carry both
   signs for either `s`.
2. **Only the labels swap.** `J(-1, 0) = J(+1, pi/2)` and `J(-1, pi/2) = J(+1, 0)`. Flipping
   the sign interchanges the two phases and changes no value.
3. **The region.** `J0 := C0 (1 - cA) > 0` does not involve `s`, so
   `R_region = {J0 > M p + Lambda |s_slow|}` is the same set. The deterministic increments at
   the two phases are `p^2 (Lambda s_slow - s J0)` and `p^2 (Lambda s_slow + s J0)`: at
   `s = +1` the first is negative and the second positive, at `s = -1` the labels swap. Same
   region, same pair, either sign.
4. **The quarter-turn saddle.** At `cA = -1` the phases give `J = -2 s C0` and `+2 s C0`.
   With the combined error `d + e`, `|d + e| <= M p^3`, and `M p < 2 C0`, one phase is
   negative and the other positive for either `s`, again with only the labels swapped.
5. **The static size.** At a section `v_old - v* = s A p^5 cos 2 lam_0 + O(p^6)` with
   `A = (3 nu sqrt(K)/8) W^3 > 0`. The two deterministic phase values are `{+A p^5, -A p^5}`
   for either `s`; with error `M p^6` and `M p < A`, one phase is at least `A p^5 - M p^6 > 0`
   and the other at most `-A p^5 + M p^6 < 0`, and the oscillation is
   `2 A p^5 - 2 M p^6 > 0`, independent of `s`.
6. **The rest.** The `lam_0`-average of `B` is zero, so the average increment is
   `p^2 Lambda s_slow + e0` for either `s`. On the degenerate locus `cA = 1` both phases give
   `J = 0` for either `s`. The telescoping and the total-shift bound use only
   `|s x| = |x|` and `|delta| <= K p^7`, so they too are sign-free.

The only sign-dependent items in the consumer are (a) the displayed phase assignment, which
phase carries `+`, in (3.1)-(3.2) and in section 5, and (b) the corroboration sentence of
section 11. No later step uses either.

## The convention, recorded

The frame of the source leaf section 1 is

    k = l f + c m,  l^2 + c^2 = 1,  m unit,  g = m x f,  i = (m - c k)/l = -c f + l m,

with `(f, g, m)` orthonormal and right handed. In those coordinates

    k = (l, 0, c),  g = (0, 1, 0),  i = (-c, 0, l).

The program checks the right-handed relations `f x g = m`, `g x m = f`, `m x f = g` and the
two displays for `k` and `i` at twelve exact rational points of `l^2 + c^2 = 1`, with `l > 0`
and `c` of both signs.

For a general longitude write `q = cos(lam) i + sin(lam) g` and
`dq/dlam = -sin(lam) i + cos(lam) g`. The program checks, with `co = cos(lam)`,
`si = sin(lam)` free subject to `co^2 + si^2 = 1` and every `c` subject to `l^2 + c^2 = 1`,

    q = (-co c, si, co l),   dq/dlam = (si c, co, -si l),
    q x dq/dlam = (-l, 0, -c) = -k.                                             (C1)

This is every longitude and every frame inclination, not a sample. Since
`q x qdot = (dlam/dt)(q x dq/dlam)`, (C1) gives

    q x qdot = -(dlam/dt) k.                                                    (C2)

The inner spin is along `+k`, and the orbit is prograde: the `k`-component of `q x qdot` is
positive. With `dlam/dt = eps n` and `n > 0`, that component is `-eps n`, so
`-eps n > 0` and `eps = -1`. The program checks both possible signs: it shows
`eps * (-(eps n)) = -n < 0`, so `eps` and the `k`-component have opposite signs; `eps = +1`
would put the inner angular momentum along `-k`, against the spin, and only `eps = -1` is
prograde. The prograde identification is the source's convention; it is what this leaf
records, and it is not re-derived from any other premise.

The source's zero-mean primitive at the section is

    C_old - C_new = -(3 P0 c / (4 eps n)) cos 2 lam + (slow).

For either `eps`, the program writes the coefficient as `s K0` with `s = -eps`, `s^2 = 1` and
`K0 = 3 P0 c/(4 n) > 0`. Hence `eps = -1` is exactly `s = +1`, the positive ripple, and
`eps = +1` would be `s = -1`. With `eps = -1`, `n = 1`, the coefficient is `+3 P0 c/4`, and
the program checks

    (3/4) P0 c = (3/4) gamma sigma W^3 p^7 = (3 nu sqrt(K)/8) W^3 p^7,            (C3)

using `P0 = gamma p^6 W^3`, `c = sigma p` and `2 gamma sigma = nu sqrt(K)`. So (S) is exactly
the source's (3.2)/(5.1), with its sign now fixed by the orientation and by nothing else.

## The inessentiality, proved in every case

**E1. The two phase values.** By the consumer's `J-TRIG`, `B(0) = cA - 1` and
`B(pi/2) = 1 - cA`, with `cA = cos 2A`. Its `J` is `s C0 B`. So the two phase values are
`J_0 = s C0 (cA - 1)` and `J_1 = s C0 (1 - cA) = -J_0`. Their product is

    J_0 J_1 = -s^2 C0^2 (cA - 1)^2 = -C0^2 (cA - 1)^2 < 0     (cA < 1, C0 > 0).

Thus exactly one is negative and one positive, for `s = +1` and for `s = -1`. The program
checks `J_1 = -J_0` and `J_0 J_1 < 0` for both `s`. This is the consumer's part (i); the
program of the consumer proves the same product from the same `cA` and `C0`.

**E2. Only the labels swap.** Directly from E1, `J` at `s = -1` and phase `0` equals `J` at
`s = +1` and phase `pi/2`, and vice versa. The program checks both identities. So the pair of
values is invariant and the phase labels are the only thing the sign changes.

**E3. The region.** Put `J0 = C0 (1 - cA) = -C0 (cA - 1) > 0`, which contains no `s`. The
consumer's deterministic increment at a phase is `p^2 (Lambda s_slow + J)`. At phase `0`,
`J = s C0 (cA - 1) = -s J0`; at phase `pi/2`, `J = +s J0`. Hence the pair is
`p^2 (Lambda s_slow - s J0)` and `p^2 (Lambda s_slow + s J0)`. For `s = +1` the first is
`p^2 (Lambda s_slow - J0) < 0` and the second `p^2 (Lambda s_slow + J0) > 0`, because
`J0 > M p + Lambda |s_slow|` on `R_region`; for `s = -1` the two are interchanged. So the
region and the both-signs conclusion are the same, and the program checks both inequalities
for both `s`.

**E4. The quarter-turn saddle.** At `cA = -1`, E1 gives `J = -2 s C0` at phase `0` and
`+2 s C0` at phase `pi/2`. Adding the combined error `d + e` with `|d + e| <= M p^3`, the
phase values are at most `-2 s C0 p^2 + M p^3` and at least `+2 s C0 p^2 - M p^3` when
`s = +1`, and the negatives of these when `s = -1`. Since `M p < 2 C0`, one is strictly
negative and the other strictly positive for either `s`. The program carries the error
explicitly in both branches with the two-sided bound, and checks the two signs for both `s`.

**E5. The static size.** Here the deterministic phase values are `s A p^5` and `-s A p^5`,
`A > 0`. For either `s` the pair is `{u, -u}` with `u = A p^5 > 0`: the program checks
`|s u| = u` and `(s u)(-s u) = -u^2`. With the error at most `M p^6`, the phase carrying `+u`
is at least `u - M p^6 > 0` and the phase carrying `-u` is at most `-u + M p^6 < 0`. The
separation of these two bounds is `2u - 2M p^6 = 2 A p^5 - 2 M p^6 > 0`, independent of `s`.
The program checks all four inequalities. This is the consumer's part (iv), including its
oscillation size.

**E6. The average, the degenerate locus, the telescoping.** The `lam_0`-average of `B` is
zero (the consumer's elementary integral); the program checks `s C0 * 0 = 0` for both `s`, so
the average increment `p^2 Lambda s_slow + e0` is unchanged. On the degenerate locus
`cA = 1`, both `cA - 1` and `1 - cA` vanish, so `J = 0` for either `s`; the program checks
both products. For the sum, each increment is `s` times the same ripple increment, so the
partial sums telescope to `s (delta(end) - delta(start))`; the program checks the four-term
identity and `|s x| = |x|` for both `s`. The total-shift bound `|delta| <= K p^7` gives
`|v_old - v*| <= 2 K p^5` with either sign; the program checks the resulting two-sided
inequality with the signed end values `s a` and `s b`.

No case is dropped: the program enumerates both values of `s` and both values of `eps`, and
each claim is checked exactly. No inequality is reversed: the only multiplications are by
`s = +-1`, whose square is one.

## How the consumer's instance is covered

The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md);
I read the whole markdown and the whole program.

1. **Section 2, (2.1)-(2.3).** (2.1) is the source's (S). The consumer's `J` is defined with
   the positive coefficient `C0 > 0`, i.e. it writes the `s = +1` case of `J = s C0 B`.
   (2.3), `D0 v_old = p^2 (Lambda s + J) + O(p^3)`, is `E3` with that `J`. The physical
   left-hand side is fixed by the dynamics; the sign enters only in how the ripple is named.
2. **Section 3, part (i).** The displayed values `B(0) = cA - 1` and `B(pi/2) = 1 - cA` are
   `J-TRIG`, taken as the two phase values. The conclusion `B` takes both signs is `E1`,
   which uses only that the two values are negatives of each other. The amplitude identity
   `(cA - 1)^2 + sA^2 = 2 - 2 cA` is about `B` and is untouched by the coefficient sign.
   The quarter-turn case `|B| = 2` is likewise sign-free.
3. **Section 5, parts (ii) and (iii).** The region statement is `E3`; the pointwise statement
   at the saddle is `E4`. The displayed assignment `J(0) = -J0`, `J(pi/2) = +J0` is the
   `s = +1` labelling; `E2` swaps it for `s = -1`, and `E3`/`E4` prove the same conclusion.
4. **Section 6, part (iv).** The static oscillation `2 A_delta p^5 (1 - o(1))` with
   `A_delta = (3 nu sqrt(K)/8) W^3 > 0` is `E5`, where the coefficient sign only decides
   which phase carries `+u`.
5. **Section 7.** The average is `E6`: `avg_B = 0`, so `s C0 avg_B = 0`.
6. **Section 8, part (v).** The telescoping and `O(p^5)` total shift are `E6`; the per-circuit
   `p^2 J` term cancels in the sum for either sign.
7. **Section 9.** The degenerate locus `A in pi Z` has `B = 0`, hence `J = 0`, for either `s`;
   the boundary `rho_A = 1 - cos 2A` and the region size do not involve the sign.
8. **Section 10, the class-C consequences.** Every statement there is a size or an interval:
   the `O(p^5)` slack, the `p^M` tube (`M > 12`), the Z1/Z2 reading, and the summed H3/H4
   transfer. None names the sign; the consumer itself says at (d) that "the sign structure of
   `J` never enters there."
9. **Section 11.** The second, normal-form route is asserted to give the same coefficient. I
   read its statement at
   [r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 5: at the section the exact
   identity gives `{C,G} = (3/4) P0 c cos 2 lam` with the same `P0 = gamma p^6 W^3` and
   `c = sigma p`, so the two routes agree at `s = +1`. That agreement is corroboration, not a
   premise of any conclusion here: even if the routes disagreed in sign, `E1`-`E6` show every
   consumer conclusion would be unchanged.
10. **The consumer's program.** The orientation sign `eps` appears nowhere in
    `h4-k4-cnew-physical-per-circuit-impossible.totum.py`: `eps` there is only the residual
    error symbol. The program's theorems take `C0 > 0` and `cA = cos 2A` as unknowns and
    prove the sign consequences from `cA < 1`; they are already sign-free. In particular
    `the_per_circuit_increment_of_v_old_takes_both_signs`,
    `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`,
    `the_physical_v_at_a_section_is_not_a_function_of_the_slow_data`,
    `the_oscillation_of_v_old_at_fixed_slow_data_has_size_two_A_delta_p5`,
    `the_average_increment_is_p2_Lambda_s_plus_error`, the telescoping theorems and
    `the_total_shift_in_v_is_bounded_by_the_two_end_values` each match one of `E1`-`E6`.

So the shared join covers the consumer's every use of the sign, and the consumer's one
sentence in section 2 is now a proved statement rather than an observation.

## What is not claimed

* This file does not re-derive the source's convention from note 183. The prograde
  identification ("the inner spin is along `+k`, so `q x qdot` is along `+k`") is the
  source's reading, recorded as such. What is proved is the algebra from that identification
  (C1)-(C3) and the inessentiality.
* The consumer's displayed phase assignments are **not** sign-free; `E2` says they swap. The
  consumer's conclusions are sign-free, and that is all this join claims.
* The second route of section 11 is not reproved here, and its own sorries are untouched.
* The consumer is not closed by this file. It still rests on `S-SHIFT`, `S-ROWS`, `J-NFLAM`
  and `J-KEPLER`; this join removes only the sign as a dependency.
* No new totum proof rule is needed. Every claim is exact ordered-field arithmetic on
  `s = +-1`, plus the consumer's existing trig join.

## Joins made by reading

* **The convention itself.** The source's frame and the prograde identification, from
  `r3-k4-cnew-section-shift` section 1 (which records note 183 sections 1 to 3). This is the
  join being propagated; it is recorded once here. It is inert: no consumer conclusion uses
  the value `s = +1`, so it does not block a consumer.
* **J-TRIG.** The two phase values `cos 0 = 1`, `cos pi = -1`, `cos(pi + x) = -cos x` are the
  consumer's existing join, used only to supply `B(pi/2) = -B(0)`. This file adds no new trig
  reading.
* No other join is made. `E1`-`E6` use only `C0 > 0`, `cA < 1`, `s = +-1` and the given
  inequalities.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, all sections, the joins and the checks. The relevant places are section 2
  (the sign sentence and (2.1)-(2.3)), section 3 (part (i)), section 5 (parts (ii), (iii)),
  section 6 (part (iv)), sections 7-10, and section 11.
* [h4-k4-cnew-physical-per-circuit-impossible.totum.py](h4-k4-cnew-physical-per-circuit-impossible.totum.py):
  **read in full**, including the theorems named in section 10 above and the `S-SHIFT`,
  `S-ROWS` sorries.
* [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md): **read in full**. The frame and
  orientation of section 1, the primitive and the sign of section 3, and (3.1)-(3.4),
  (4.1), (5.1), (6.1).
* [r3-k4-cnew-section-shift.totum.py](r3-k4-cnew-section-shift.totum.py): **read in full**,
  especially `the_frame_identities_at_twelve_points`,
  `the_inner_orbit_runs_from_g_to_i_so_the_longitude_from_i_to_g_decreases`,
  `the_ripple_of_C_at_the_section_has_coefficient_three_quarters_P0_c`, and
  `the_derivative_of_the_ripple_matches_the_torque_for_either_sign_of_eps`.
* [r3-k4-cnew-definition](r3-k4-cnew-definition.md): **read section 5** for the normal-form
  route's section value `{C,G} = (3/4) P0 c cos 2 lam`, and its statement that this is the
  same as the section-shift leaf (3.2). The rest of that leaf is not a premise here.
* [H-CLOSURE](H-CLOSURE.md): **read** the strict-closure rule and the second-agent rule.
* totum's `docs/specs/language.md`, `docs/specs/every-case.md` and `docs/specs/cases.md`:
  **read** before writing the program.
* Note 183 itself was **not read this pass**. Its frame and orientation are quoted through
  the source leaf; nothing else here rests on it.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run totum three_bodies/leaves/h6-shared-join-31-h-j-sign-orient.totum.py
    # ok (15 theorems; resting 13 on assumptions), exit 0

    uv run totum --sorries three_bodies/leaves/h6-shared-join-31-h-j-sign-orient.totum.py
    # ok (15 theorems; resting 13 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h6-shared-join-31-h-j-sign-orient.totum.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h6-shared-join-31-h-j-sign-orient.totum.py
    # 1 file already formatted, exit 0

The thirteen "resting on assumptions" are the `with given` proofs, each with an exact
`example`; two theorems (the telescoping identity and the frame check's twelve exact
instances) rest on nothing beyond their own numbers. The full pytest suite and
`general_theorem.totum.py --sorries` were not run: this leaf edits nothing that either
program imports. No file other than the two owned ones was written; nothing was committed.

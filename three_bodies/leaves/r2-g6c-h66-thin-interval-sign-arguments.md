# r2-g6c-h66-thin-interval-sign-arguments

Leaf for H66 (round 2). Program:
[chem.py](r2-g6c-h66-thin-interval-sign-arguments.chem.py).

**Status: proved-conditional.** Every step of the two sign arguments is
shown, given four inputs that are not proved here (S1 to S4 below). Two
places in note 185 section 7 were too short and are repaired here (see
"Corrections"). The statement is not false. It is well posed once the
parameter hypotheses of H64 are written out.

## Joins by reading, and sources

- Note 185 sections 1 to 7: **read in full.** Section 2 (equations (1), (2)),
  section 3 (equations (3), (4), the angular rates, the drift of t), section 5
  (choice of `a`, `J`), section 6 (H65), section 7 (the claim).
- Note 95 section 2, the definition of "recurrent": **read** (lines 61 to 64):
  a future is recurrent if it has points in a bounded region of relative
  position space at arbitrarily late times. The rest of note 95 is only
  quoted through note 185.
- [r2-g6c-h65](r2-g6c-h65-turn-radius-diameter-bound.md): **read.** The
  radial-maximum computation in the corollary is the one there.
- J1. `R'' = H^2/R^3 - K/R^2 + O(R^-4)` for the radial equation. Textbook
  calculus plus the vanishing dipole. Not looked up.
- J2. `t` is continuous in time on a safe future (it is a smooth function of
  the state in the chart of note 52). By reading.
- J3. `|V| = O(p)` and `dR/dtime` bounded by it on a safe future (note 185
  section 2, `|V| = O(p)`). Quoted through note 185.
- J4. The constants (`C1`, `c1`, `b0`, `a`, `p0`, `d0`) come from H61, H64 and
  are not made effective. Nothing here is effective.

Four inputs used as given (the `sorry` in the program):

- **S1 (H64).** For `0 < p < p0`, `|E+1/2| <= eta p^2` and
  `h* = exp(-a/p^3) <= d <= d0`: no safe segment goes from `t = 5d` to
  `t = 2d`, or the reverse, when every point has the short binary test in one
  time direction. **A hand proposal.** It rests on H41 to H44 and Herman's
  theorem, which are themselves conditional (see the README).
- **S2 (H61 (2)).** `D(t) = -rho B_ph/p^2 + O(p^4 xi^3)` on a safe prefix of
  length at least 40; hence `t <= C1 xi_ph` at every point.
- **S3 (H62 angular equations).** Equation (3) with remainder
  `O(p^4 W^3)`, and `dpsi/dchi = 1 + O(p^4)` while `e >= 1/2`.
- **S4 (H62 drift).** Along the slow equations, `|dt/dchi| = O(p^-5
  exp(-b0/p^3))` (F is the only source), with `a < b0`. Note 185 section 5
  chooses `a(B+J+10) < b0`, so `a < b0`.

No float is used. Nothing here is a numerical run.

## 1. The statement, made precise

Notation of note 185. `h* = exp(-a/p^3)`. `t = (I - I_inf)/p^2`,
`D(t) = t (I+I_inf)/(2 I^2 I_inf^2)`. Because `I` lies near 1 on the prefix,
`D/t` is bounded above and below by positive constants. So `t` and `D` have
the same sign and are comparable.

**Lemma (conditional on S1 to S4).** Let `0 < p < p0`, `|E+1/2| <= eta p^2`,
`h* <= d0`. Let the safe future be recurrent (note 95: bounded region visited
at arbitrarily late times) and unbounded. Then at every time
`-h* < t < 5 h*`. Further, every physical radial maximum of radius `M` has
`M > c p^-2 exp(a/p^3)` for a fixed `c > 0`.

Written out, what the note leaves implicit:

1. The segments H64 forbids need the short binary test in one direction at
   each point. On a safe future this is automatic (forward length 40 exists).
2. `h* <= d0` holds for `p` small. This puts `d = h*` in the range of S1.
3. "Recurrent" is used as defined in note 95. Both words, recurrent and
   unbounded, are needed. Unbounded alone allows an escape. See Step L2.

## 2. Upper side: `t < 5 h*` at every time

Suppose `t(s) >= 5h*` at some time `s` on the future.

**Step U1. t drops below 2h* later.** The future is unbounded, and the
radius is bounded on `[0, s]` (compact). So there are times `s' > s` with
`R_ph(s')` as large as we like. By S2, `t <= C1 xi_ph = C1/(p^2 R_ph)`. Take
`R_ph(s') >= C1/(2 p^2 h*)`: then `t(s') <= 2h*`.
Chemlean: `t_bound_at_unbounded_radius_drops_below_2h`.

**Step U2. A first-passage segment.** Let `s2` be the first time after `s`
with `t <= 2h*` (it exists by U1; `t(s2) = 2h*` by continuity, J2, since
`t(s) >= 5h* > 2h*`). Let `s1` be the last time in `[s, s2]` with
`t >= 5h*`; then `t(s1) = 5h*`. On `(s1, s2)` we have `2h* < t < 5h*`.
Chemlean: `first_passage_segment_has_t_between_2d_and_5d`.

**Step U3. Contradiction.** The segment `[s1, s2]` is a safe segment from
`t = 5h*` to `t = 2h*`. Take `d = h*` in S1. This is forbidden. So
`t < 5h*` at every time. (The reverse direction of S1 is not needed here.)

This step is only as strong as S1. If S1 fails, the upper side fails.

## 3. Lower side: `t > -h*` at every time

Suppose `t(s) <= -h*` at some time `s`. Write `chi` for the outer clock,
`dchi/dtime = sqrt(K q0) p^3 xi^2` (note 185 section 3), and `q0 = p^2 H^2/K`,
which lies between positive constants.

**Step L1. t stays below -h*/2 on every chi-interval of length at most 4 pi.**
By S4, `|t(chi) - t(chi0)| <= C P exp(-b0/p^3)` over such an interval, with
`P = p^-5`. Put `u = p^-3`, `g = exp(-b0 u)`, `h = exp(-a u)`,
`r = exp(-(b0-a) u)`. Then `g = h r`, and `C P r <= 1/2` for `p` small
because `b0 > a` (the factor `p^-5` loses to `exp(-(b0-a)/p^3)`). So the
drift is at most `h/2` (chemlean: `drift_is_half_the_cutoff`), and
`t <= -h*/2` afterwards (`t_stays_below_minus_half_h_after_drift`). Here
`s` is the starting point, and the bound holds on all later times of the
interval. No elapsed physical time enters, only the chi-length.

**Step L2. The future chi-extent is infinite (recurrence).** This step is
missing in note 185. It says "recurrence gives infinite future chi" with no
argument. Here is one. Let `R0` be a radius bound and `t_n -> infinity`
times with `R(t_n) <= R0` (recurrence). Physical speed is at most
`Cp` (J3, `|V| = O(p)`), so `|dR/dtime| <= Cp`, and `R <= 2 R0` on a window of
length `R0/(Cp)` around `t_n`. There `xi >= 1/(2 p^2 R0)` (up to the
`1 + O(p^7)` factor between the two coordinates, note 185 section 2). The
window adds at least `w = sqrt(K q0) p^3 (R0/(Cp)) (1/(2p^2 R0))^2 > 0`
to chi. Pass to a subsequence with the windows disjoint. For any `n` the
extent is at least `n w`. So it is infinite
(`recurrence_makes_chi_diverge`). Hence the future does contain a chi
interval of length `4 pi` starting at `s`. Without recurrence this fails:
a hyperbolic escape has finite chi-extent. This is exactly where
"recurrent" is used.

**Step L3. e stays above 1/2 on that interval.** By (3), with `D < 0` (the
sign of `t`),
`e^2 = 1 + 2 q0 |D|/(rho K) - 2 q0 (U+F)/(rho K p^2)`, and the last term is
`O(p^4 W^3)` by S3 with `W <= 1 + e <= 2` if `e <= 1/2`. So `e^2 >= 1/2` for
small `p`: if `e <= 1/2` the remainder is below 1/2 and `e^2 >= 1/2`
contradicts `e <= 1/2`. So `e > 1/2` at each point
(`e_stays_above_one_half`).
Note that **e may be larger than 1.** The remainder is of order `p^4`,
which dwarfs `h*`, so (3) does not say `e > 1` at periapsis. The argument
needs only `e > 1/2`.

**Step L4. psi reaches pi mod 2 pi.** On the interval `psi` (oriented angle
from `A` to `N`) is defined because `A != 0`, and `dpsi/dchi = 1 - kappa`
with `0 <= kappa = O(p^4) <= 1/4` (S3). So the total increase over chi-length
`4 pi` is at least `3 pi >= 2 pi`
(`angle_gain_exceeds_two_pi`). By continuity it takes the value `pi` mod
`2 pi` at some point `P`.

**Step L5. Sign contradiction at P.** At `P`, `cos psi = -1`, so
`W = 1 - e`. The point is a real orbit point with finite radius, so
`W = q0 xi > 0`. Hence `e < 1`, and (3) gives
`D = rho K W (1+e)/(2 q0) + err`, `|err| <= c0 p^4 W^3`. With
`c = rho K/(2 q0)` and `c0 p^4 W^2 <= c/2` (since `W <= 2` and `p` small),
`err <= cW/2` (`apocentre_branch_error_term_is_small`). Then
`D >= cW/2 > 0` (`d_is_positive_at_the_apocentre_direction`,
`d_negative_and_d_positive_are_exclusive`). But `t <= -h*/2`, so
`D <= -m2 < 0` by L1 and the comparability of `D` and `t`. Contradiction.
So `t > -h*` at every time.

This does not need the outer energy to keep one sign. It also does not
require the chart to be defined at `W = 0`: the contradiction is at a
point with `W > 0`, which is a real orbit point.

## 4. Corollary: every radial maximum is large

Existence. On a recurrent unbounded future, `R` takes values `>= M` for
arbitrarily large `M` and returns to `R <= R0`. Between a return and a later
time with `R` very large and the next return, `R` is continuous on a compact
interval and attains an interior maximum, a radial maximum with
`R' = 0`, `R'' <= 0`. So there are radial maxima of arbitrarily large
radius. (The corollary is a statement about every one of them.)

Bound. At a maximum of radius `M`, step B and C of the H65 leaf give
`t_turn >= c1 y`, `y = 1/(p^2 M)`, `c1 = rho K/6` after absorbing the factor
between `D` and `t`. This uses S2 and J1. By section 2, `t_turn < 5h*`. So
`c1 y < 5 h*`, i.e. `c1 < 5 h* p^2 M`
(`radial_maximum_lower_bound`), and
`M > (c1/5) p^-2 exp(a/p^3)`. Take `c = c1/5`.

## 5. Corrections to note 185 section 7

1. The text of the lower side says "Then (3) gives `e >= 1/2`" and "There
   `W = 1 - e > 0`". The second is true only because `W` is positive at a
   real orbit point. It forces `e < 1`. It is not a consequence of (3). L5
   says this.
2. The text says "Recurrence gives infinite future chi" with no proof. L2
   gives one. It needs `|V| = O(p)` (J3). It needs recurrence in the sense
   of note 95, not only unboundedness.
3. The drift in L1 needs `a < b0`. Note 185 section 5 gives it, but section 7
   does not say so.
4. The claim "at `t >= 5h*` anywhere" needs the segment from first passage,
   with `t` strictly between `2h*` and `5h*` inside it. U2 gives it. H64 is
   stated for exactly such segments.

None of these changes the claim.

## 6. What is not shown

- S1 (H64) is the whole content of the upper side. It is conditional on the
  invariant circle argument. If H64 fails, so does the upper side.
- S3 and S4 are the whole content of the lower side beyond the algebra. The
  extension of the angular equations to `t < 0` and the drift bound were
  read from note 185 section 3, not rederived. The size of the remainder
  `2 q0 (U+F)/(rho K p^2) = O(p^4 W^3)` is read: the note uses it in the
  `D` formula and in (4), and I did not check it against note 183.
- The step "t comparable to D" uses `I` near 1. This is by reading (note 185
  section 2).
- The statement is about a hypothetical survivor. It does not prove one does
  not exist. It restricts it to `-h* < t < 5 h*` and `M > c p^-2 e^(a/p^3)`.
- Constants are ineffective.

## 7. What was checked by program

`uv run chemlean` on the chem file: 12 theorems, no failed proof.
Eleven are scalar steps named above. The last holds four named `sorry`
(`--sorries` lists exactly S1 to S4). They stand for general statements, not
for a few cases.

The theorems check the scalar steps only: `t <= 2h*` from the radius
bound, the first-passage strictness, the drift bound, `e > 1/2`, the angle
gain, the sign of `D` at `psi = pi`, the divergence of chi, and the
radial-maximum bound. The link from each to the orbit is by reading.

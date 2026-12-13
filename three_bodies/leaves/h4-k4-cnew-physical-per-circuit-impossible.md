# h4-k4-cnew-physical-per-circuit-impossible

Round 4 leaf, serves k4-cnew (the H3/H4 barrier reading) and the class-C consumers of H5.
Kind: impossibility (a refutation carried through to its consequences). Escalation attempt 2; repair round 2 applies the independent verdict's cosmetic fixes.
Program: [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py).
`uv run chemlean` on it says "not finished (24 theorems; resting 3 on sorry, 19 on assumptions)".
`--sorries` lists exactly S-SHIFT, S-ROWS and the collecting theorem, and nothing else.
`uv run ruff check` and `uv run ruff format --check` on the program: both clean.

**Verdict: proved-conditional.** The impossibility is established: the leading per-circuit
term of the physical `C_old` is `p^4 J`, `J = (nu K/(4 pi gamma))(1+X)^3 B`,
`B = cos 2 lam_1 - cos 2 lam_0`, and `B` takes both signs at the SAME slow data, at the two
exact inner phases `lam_0 = 0` and `lam_0 = pi/2`, whenever the advance `A = lam_1 - lam_0` is
not in `pi Z`. So `D0 v_old = D0 v* + p^2 J + O(p^3)` has uncontrolled per-circuit sign, and
**no per-circuit sign statement on `v_old` that is a function of the slow data can hold: no
monotonicity, no one-sided bound, and no "sign of `s`" rule.** (A size bound such as
`D0 v_old = O(p^2)` is a slow-data function and does hold; what fails is every statement about
the sign.)

The escalation moves two steps from asserted to shown and splits the conclusion into two:

1. **The advance is settled, not assumed.** Its independence of `lam_0` is DERIVED from the
   normal form (1) of note 183 being free of the inner mean longitude (J-NFLAM, a reading of
   note 183 (1)); the tree's old S-ADVANCE asserted it. Its quarter-turn value on the band is
   PROVED (theorem `the_kepler_period_spread_makes_the_advance_spread_exceed_pi`) from the
   outer-Kepler limit: the advance is the outer revolution period,
   `A = 2 pi / (p^3 sqrt(K) (1 - e^2)^(3/2)) (1 + O(p^2))` with `e = |A_ecc|`, `A_ecc = X f + Y1 g`
   the outer eccentricity vector (distinct from the advance `A`), of size `p^-3`; on the
   band `e` runs over the fixed interval `[d, 1-d]`, so `A` runs over `Theta(p^-3) >> pi` and
   `A mod pi` attains every residue. The ledger R1 (iii) asserted this existence; here it is
   reduced to the single reading J-KEPLER.
2. **The pointwise impossibility needs only the slow drift at the saddle.** At the saddle
   (`phi in pi Z`, `v = 0`) the drift is `D0 v* = O(p^3)`: the slow field (5) has a fixed point
   there, so the slow drift vanishes by itself. With a quarter turn both signs of the increment
   occur whenever `M p < 2 C0`, with no mass-ratio condition (theorem
   `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`). The refined row (R)
   with its `s`-structure is needed only for the region statement covering a `p`-neighbourhood.

The section shift (2.1) has **two independent derivations that agree** on the leading
`cos 2 lam` coefficient: the torque route of [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md)
(5.1)/(3.2) and the normal-form route of [r3-k4-cnew-definition](r3-k4-cnew-definition.md)
section 5, through `R = C_new - C*` (section 11). So the obstruction does not hinge on one branch.

The consequences are carried: the physical `v` may be compared with the `C*` barrier only at
section times, with slack `O(p^5)`; it is never localizable inside the `p^M` tube of H44
(`M > 12`); the class-C consumers `h5-graph-crossing` Z1, Z2 must read the orbit in the
coordinates of note 183 (1); and the H3/H4 positive route runs on the summed (telescoping)
statement, which needs only Lipschitz content.

Four statements are now proved inside the program (no `sorry`, exact arithmetic): the sharp "iff"
of the both-signs bracket (section 3), the pointwise both-signs at the saddle (section 5), the
oscillation size of the static statement (section 6), and the quarter-turn existence given the
Kepler spread (section 4). The leaf is still not strict closure; the boundary is in section 12.

## Sources, with read status

**Read** means I opened the named lines this session. **Quoted** means I repeat what another
leaf says; nothing beyond the named join rests on it.

- [note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The coordinates and
  "All coordinates henceforth refer to (1)"; the section `theta = 0 mod 2 pi`; `D0` as the
  increment divided by `Delta = 2 pi a0 p^3`; the frame `k, m, c, l, f, g, i`, the eccentricity
  vector `A_ecc = X f + Y1 g` (written `A` in note 183; not the advance), `N = x f + y g`, `W = 1 + X x + Y1 y`, `H = sqrt(K)/p + O(1)`; the slow field (5)
  `phi' = v, v' = Lambda X Y1`, `Lambda = (15 - 35 nu + w^2)/32 > 0`; the sentence "in time
  `p^3` times physical time the slow equations ... their limit is the outer Kepler equation";
  the ellipse shape `R = Q/W`, `Q = H^2/K`, and `d chi/dt = H/R^2`. Section 3 (`dC/dtheta`) is
  **quoted** through the section-shift leaf.
- [r2-g5-source-ledger](r2-g5-source-ledger.md), section 6 (6.1), (6.2), section 7. **Read.**
  The section-shift identity `D0 C_old = D0 C_new + [delta(end) - delta(start)]/(2 pi a0 p^3)`,
  the form `J = +- (nu K/(4 pi gamma))(1+X)^3[cos 2 lam_1 - cos 2 lam_0]`, R1 (i) to (iii), and
  "there are band points where the advance is a quarter turn modulo pi".
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md), sections 1 to 8. **Read.** (3.2),
  (3.4), (4.1), (5.1), (6.1), section 7's "per circuit the physical `v` still is not monotone",
  and section 1's orientation `eps = -1` fixing the sign of the ripple. It rests on its five
  sorries S-torque, S-ripple, S-other, S-spin, S-cross.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), sections 1, 2, 4, 5, 10. **Read.** The exact
  identity `R := C_new - C* = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H + t))`,
  `t = H o Phi - H`; `C_new = C* + R`, `||R||_{k} <= K_R p^12` given S-H; section 5's section
  value `{C,G} = (3/4) P0 c cos 2 lam`, `P0 = gamma p^6 W^3`, `c = sigma p`.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md), statement, sections 1, 3, 4, 7. **Read.** The row
  `D0 C_new = p^4[T + O(p)]`, `T = Lambda X Y1` on the graph, `25/128 <= Lambda <= 265/512`;
  the `v`-non-uniformity `p v Theta`. Status `reduced`.
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md), verdict, joins, sections
  1 to 4. **Read.** Part B is the same refutation as a contrast statement; its correction 1
  (`X Y1 = |A_ecc|^2 sin phi cos phi`) is used in section 3; its section 4 is the region boundary.
- [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md), section 5 (class C) and section 6. **Read.**
  The class-C reading table: `h5-graph-crossing` Z1, Z2 and the `p^M` tube cannot be pulled back;
  the hit tests are pulled back by route B of `h4-pullback`.
- [h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md), verdict and
  sections 1, 6, 8. **Read.** The parallel refutation for `v*` itself: on the strips
  `Lambda |s| > M_r p` the increment of `v*` takes both signs, and its `p^5 v` term `Theta` is
  not needed (section 6). This leaf's section 10 states the consistency.
- [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md), Z1, Z2 and the head.
  **Read.** Z1 (shadow) and Z2 (tube entry) are the class-C consumers.
- [h44-tube-entry-growth](h44-tube-entry-growth.md), section 1. **Read.** The tube of radius
  `p^M`, `M > 12`, in the weighted normal coordinates.
- [CORE-H-k4-cnew](CORE-H-k4-cnew.md), section 5, refutations 5 and 6, section 8. **Read.** The
  judge's verdict on the whole core and the named blocker S_avg.
- [H-README](H-README.md) and [H-ROUND2](H-ROUND2.md) lines 250 to 280. **Read.** The status
  words and the strict closure rule.
- No outside paper. No float run. The ellipse integral `int_0^{2 pi} dtheta/(1 + e cos theta)^2
  = 2 pi/(1 - e^2)^{3/2}` (J-KEPLER) is standard and elementary; it is used only in the
  quarter-turn lemma, as a read join.

## Joins made by reading (no program checks these)

- **J-NFLAM.** The normal form (1) of note 183 is free of the inner mean longitude `lam` (the
  oscillation is removed at each order from six). So the slow field is `lam`-free and
  `lam' = n = 1 + O(p^2)` is a slow function. Hence `lam_0` is a coordinate of the section and
  the circuit advance `A = lam_1 - lam_0` is a function of the slow data alone, independent of
  `lam_0`. Read from note 183 (1) and section 1. This is the tree's normal-form premise, not a
  new `sorry`.
- **J-KEPLER.** The outer limit of note 183 (1) is the Kepler equation, and in it
  `d chi/dt = H/R^2 = sqrt(K) p^3 W^2`, `d theta/d chi = 1 - Omega` with `Omega = O(p^4)`, so the
  circuit time is `Delta t = (1/(p^3 sqrt(K))) int_0^{2 pi} d theta/W^2 (1 + O(p^4))`, and the
  ellipse integral gives `A = 2 pi/(p^3 sqrt(K) (1 - e^2)^{3/2}) (1 + O(p^2))`, `e = |A_ecc|`,
  with `A_ecc = X f + Y1 g` the outer eccentricity vector (distinct from the advance `A`).
  Read from note 183 (1), (2). Used only in section 4.
- **J-TRIG.** `cos 0 = 1`, `cos pi = -1`, `cos(pi + x) = -cos x`, and `sin 2 phi = 2 sin phi
  cos phi`. Exact, elementary. Used in sections 3 and 9.
- **J-DEF.** `C_new = C* + R`, `||R|| = O(p^12)`, so `D0 C_new - D0 C* = O(p^9)` and
  `D0 v_new = D0 v* + O(p^7)`. From `r3-k4-cnew-definition` section 4. `C_new` and `C*` are
  interchangeable for everything below.
- **J-CLASS-C.** `h5-graph-crossing` Z1, Z2 are class-C statements; the h44 tube radius is `p^M`,
  `M > 12`, in weighted normal coordinates. Read.
- **J-H3.** `h3-transfer` section 4 uses only the size of `D0 C_new`; and
  [h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md) runs H3/H4 on
  the summed statement. Read.

## 1. Notation and the statement

Coordinates of note 183 (1). `L` is conserved and kept by every generator;
`C* := C(|L|, H) = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`. `sigma = nu sqrt K/(2 gamma)`,
`v* = (C* - sigma p)/p^2`, `v_old = (C_old - sigma p)/p^2`. `Delta = 2 pi a0 p^3`,
`a0 = 3 gamma/(4 sqrt K)`. `D0` is the increment between consecutive sections of the true flow
divided by `Delta`. `s := X Y1`, `phi = arg(X + i Y1)`, `Lambda = (15 - 35 nu + w^2)/32`,
`C0 := (nu K/(4 pi gamma)) W^3` with `W = 1 + X` at the section. `lam_0` is the inner longitude at
the current section, `lam_1` at the next, `A := lam_1 - lam_0` the advance. `A_ecc := X f + Y1 g`
is note 183's outer eccentricity **vector** and `e := |A_ecc|` its size; they are distinct
throughout, so `e` is never the advance. (The generic `O(p^3)` residual below is written `eps`.)

> **Lemma.** Assume S-SHIFT, S-ROWS, J-NFLAM, J-KEPLER.
> (i) `B(lam_0) = C0^{-1} J(lam_0)` takes both signs as `lam_0` varies iff `cos 2A < 1` (`A` not
> in `pi Z`); at the two exact phases `B(0) = cos 2A - 1 <= 0` and `B(pi/2) = 1 - cos 2A >= 0`.
> (ii) On the region `R_region = {|Lambda s| < J0 - M p}`, `J0 = C0 (1 - cos 2A)`, the per-circuit
> increment of `v_old` takes both signs at the SAME slow data. So no per-circuit sign statement on
> `v_old` that is a function of the slow data holds on `R_region`; a size bound such as
> `D0 v_old = O(p^2)` is not refuted.
> (iii) On the band there is a slow point with `s = 0` and `A` a quarter turn, and there the
> both-signs conclusion holds from the slow drift at the saddle alone.
> (iv) At any section, `v_old` is not a function of the slow data to better than `O(p^5)`: its
> oscillation over `lam_0` has size `2 A_delta p^5 (1 - o(1))`, `A_delta = (3 nu sqrt K/8) W^3 > 0`.
> (v) Over any number `N` of circuits, `v_old - v* = O(p^5)` at the sections.

Part (i) is section 3, (ii) section 5, (iii) sections 4 and 5, (iv) section 6, (v) section 8;
sections 7, 9, 10, 11 give the average form, the boundary, the consequences, the cross-check.

## 2. The leading per-circuit term; S-J discharged

At a section of the true flow the ripple of the physical `C` is (S-SHIFT)

    C_old - C* = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8),   W = 1 + X.        (2.1)

Between sections the same quantity is `O(p^6)` (S-SHIFT, section-shift (3.4)). Dividing the
increment of (2.1) between two consecutive sections by `Delta`:

    D0 C_old - D0 C* = (1/Delta)(delta_1 - delta_0) + O(p^5) = p^4 J + O(p^5),
    J = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0].                                  (2.2)

The coefficient: `delta/Delta = [(3 nu sqrt K/8) W^3 p^7]/[2 pi a0 p^3]
= (3 nu sqrt K/(16 pi a0)) W^3 p^4`. The program proves the pi-free identity
`3 nu sqrt(K)/(16 a0) = nu K/(4 gamma)` with `a0 = 3 gamma/(4 sqrt K)`
(`the_leading_coefficient_is_nu_K_over_four_pi_gamma`, and the `W^3` form in
`the_per_circuit_ripple_coefficient_is_nu_K_over_four_gamma_times_W_cubed`). The `1/pi` cancels.
The remaining `(1 + O(p))` and the variation of `W` over a circuit are inside the `O(p^5)`.
This is the ledger's `J`; its hand step R1 (i) to (iii) is the join S-SHIFT.

Since `D0 v = D0 C/p^2` (`sigma p` is constant) and `D0 v* = p^2 Lambda X Y1 + O(p^3)` (S-ROWS),

    D0 v_old = D0 v* + p^2 J + O(p^3) = p^2 (Lambda s + J) + O(p^3).                          (2.3)

**The sign of the coefficient, and the second derivation.** The torque route fixes the sign `+`
by its orientation `eps = -1` (section-shift section 1); the ledger left the sign open. Nothing
below depends on it, since the bracket `B` carries both signs (section 3). The normal-form route
agrees: `C_old o Phi - C_new = {C,G}` (definition leaf section 1), and at the section
`{C,G} = (3/4) P0 c cos 2 lam` with `P0 = gamma p^6 W^3`, `c = sigma p` (definition leaf section
5). Hence `{C,G} = (3/4) gamma sigma W^3 p^7 cos 2 lam = (3 nu sqrt K/8) W^3 p^7 cos 2 lam`,
using `2 gamma sigma = nu sqrt K`. This is exactly (2.1), with `R = C_new - C* = O(p^12)` (J-DEF)
absorbed. Two independent derivations, one coefficient. Section 11 records this.

## 3. B takes both signs at fixed slow data (part (i))

The advance `A` is a function of the slow data alone (J-NFLAM); `lam_0` is free (J-NFLAM). Write
`cA = cos 2A`, `sA = sin 2A`. Evaluate `B = cos 2(lam_0 + A) - cos 2 lam_0` at `lam_0 = 0` and
`lam_0 = pi/2`, using the exact identities `cos 0 = 1`, `cos pi = -1`, `cos(pi + x) = -cos x`
(J-TRIG):

    lam_0 = 0:      B = cos 2A - cos 0       = cA - 1,                                        (3.1)
    lam_0 = pi/2:   B = cos(pi + 2A) - cos pi = -cA + 1 = 1 - cA.                              (3.2)

Both are read at the SAME advance `A`, hence at the SAME slow data, with `lam_0` free. So if
`cA < 1`,

    B(0) = cA - 1 < 0,     B(pi/2) = 1 - cA > 0,     |B| = 1 - cA at both.                     (3.3)

The program checks the sign statement (`nondegenerate_advance_gives_both_signs_of_the_bracket`),
taking `cA` as an unknown. The values (3.1), (3.2) themselves are not proved: they rest on the
hand join J-TRIG, not machine-checked because chemlean's `cos` carries a bound at `pi`, so
`cos(pi) == -1` is an error, not a check. The first attempt's two vacuous placeholders
(`show(cA - 1 == cA - 1)` and `show(-cA + 1 == 1 - cA)`) were listed among proved statements; they
are removed, and the program now claims only the sign consequence.

**The `lam_0`-dependence.** Writing `c0 = cos 2 lam_0`, `s0 = sin 2 lam_0`, the addition formula
gives `B = (cA - 1) c0 - sA s0`. Its amplitude squared on `c0^2 + s0^2 = 1` is
`(cA - 1)^2 + sA^2 = 2 - 2 cA` (program,
`the_lam0_dependence_vanishes_exactly_at_a_multiple_of_pi`). This is zero exactly when `cA = 1`
and `sA = 0` (`degenerate_advance_forces_the_sine_to_vanish`), i.e. `A in pi Z`; it is positive
exactly when `cA < 1` (`nondegenerate_advance_has_positive_amplitude`).

**The quarter turn.** At `A = pi/2 mod pi`, `cA = -1`, so `1 - cos 2A = 2` and `|B| = 2` at both
phases: the maximal case (`the_quarter_turn_is_the_maximal_nondegenerate_case`), attained on the
band by section 4. The two witnesses work for every `A` not in `pi Z`; the magnitude shrinks as
`A` approaches `pi Z` (section 9).

## 4. The advance is settled: independence and the quarter turn

**Independence (J-NFLAM).** By note 183 (1) the normal form's right side is free of `lam` (the
oscillating part of each power is removed from order six). Hence the slow field (5) `phi' = v`,
`v' = Lambda X Y1` is `lam`-free and `lam' = n = 1 + O(p^2)` is a slow function. Starting at a
section `(slow_0, lam_0)`, the slow part reaches `P(slow_0)` (independent of `lam_0`) and
`lam_1 = lam_0 + int_0^{Delta t} n dt = lam_0 + A(slow_0)`. So `A` is a function of the slow data
alone, independent of `lam_0`. The tree's old S-ADVANCE asserted this; it is a consequence of the
normal-form premise the whole tree already uses.

**The quarter turn (J-KEPLER), proved.** In the outer-Kepler limit of note 183 (1),
`d chi/dt = H/R^2 = sqrt(K) p^3 W^2` and `A = int n dt` with `n = 1 + O(p^2)`. The circuit time
is the outer revolution period,

    Delta t = (1/(p^3 sqrt(K))) int_0^{2 pi} d theta / W^2 (1 + O(p^4)),
    W = 1 + e cos(theta - theta_0),   e = |A_ecc|,  A_ecc = X f + Y1 g,
    X = e cos theta_0,  Y1 = e sin theta_0.

The elementary ellipse integral `int_0^{2 pi} d theta/(1 + e cos theta)^2 = 2 pi/(1 - e^2)^{3/2}`
gives

    A = Delta t (1 + O(p^2)) = 2 pi/(p^3 sqrt(K) (1 - e^2)^{3/2}) (1 + O(p^2)).                 (4.1)

The band constrains `e = |A_ecc|` to the fixed interval `[d, 1 - d]` (note 183 (1), rows section 1).
The factor `(1 - e^2)^{-3/2}` is smooth and strictly increasing in `e` on `[d, 1-d]`, from
`(1 - d^2)^{-3/2}` to `(1 - (1-d)^2)^{-3/2}`; the difference of the two is at least a positive
constant `c(d)` (it is `Theta(d^{-3/2})` for small `d`). So

    range(A) >= (2 pi/(p^3 sqrt(K))) c(d) (1 - o(1)) = Theta(p^-3)  >>  pi  for small p.

Since `A` is continuous in `e` (the slow data), `A mod pi` covers all of `[0, pi)` and attains
`pi/2`. The program checks the arithmetic
(`the_kepler_period_spread_makes_the_advance_spread_exceed_pi`): if `p^3 (2 PI) <= c0` with
`PI = pi > 3`, then the spread `c0/p^3 >= 2 PI > PI`. The occurrence of every residue in an
interval of length `>= PI` is the intermediate value fact; the ellipse integral and the outer
limit are the read join J-KEPLER. This replaces the ledger's assertion R1 (iii).

## 5. The impossibility (parts (ii) and (iii))

**(iii) Pointwise, at the saddle, with no mass-ratio condition.** Take the slow point of section 4
at the saddle of the slow field (5): `phi in pi Z` (so `s = X Y1 = 0`) and `v = 0`. The field (5)
`phi' = v`, `v' = Lambda X Y1` has a fixed point there, so the true slow drift is `D0 v* = O(p^3)`
(the row at `s = 0`, which is note 183 (5)). Take the advance a quarter turn (`rho_A = 2`); then
`J(0) = -2 C0`, `J(pi/2) = +2 C0`. With `D0 v_old = D0 v* + p^2 J + eps` and
`|D0 v*| + |eps| <= M p^3`,
the two values are at most `-p^2(2 C0 - M p)` and at least `+p^2(2 C0 - M p)`; if `M p < 2 C0` (small
`p`), one is negative and the other positive, at the SAME slow data. The program checks this
(`the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`) with the combined error
`d + eps`, `|d + eps| <= M p^3`, carried explicitly in the inequalities. No condition on the mass
ratios enters: the saddle kills the slow drift by itself. So `v_old` takes both signs of its
increment at one slow point: no per-circuit sign statement on `v_old` that is a function of the
slow data holds there. (This is sharper than the first attempt, which used the size row
`|D0 v*| <= K_r p^2` and so needed a condition on `gamma`.)

**(ii) Region, from the refined row.** At the general slow data of section 3, `s` is fixed and
`J = C0 B` with `C0 > 0`. By (2.3),

    D0 v_old = p^2 (Lambda s + J) + eps,     |eps| <= M p^3.

At `lam_0 = pi/2`, `J = +J0`; at `lam_0 = 0`, `J = -J0`, `J0 = C0 rho_A > 0` by (3.3). If
`|Lambda s| < J0 - M p`,

    D0 v_old(pi/2) >= p^2 (J0 + Lambda s - M p) > 0,
    D0 v_old(0)    <= -p^2 (J0 - Lambda s - M p) < 0.

So `D0 v_old` has opposite signs at the two phases at the SAME `(phi, v, u, X, Y1, p)`, on
`R_region = {|s| < (J0 - M p)/Lambda}` (theorem
`the_per_circuit_increment_of_v_old_takes_both_signs`). The program also checks the region size
(`the_both_signs_region_covers_the_p_neighbourhood_when_the_advance_is_bounded_away`): `R_region`
contains the whole `p`-neighbourhood `{|s| <= S p}` iff `rho_A >= (M + Lambda S) p/C0`, i.e. iff
`1 - cos 2A` is bounded below by a fixed multiple of `p`. The quarter turn gives `rho_A = 2`, so
`J0 = 2 C0 = O(1)` and `R_region` contains every `|s| <= S` for small `p`.

**What fails, precisely.** The per-circuit increment of `v_old` is not a function of the slow
data: at one fixed slow state it takes both signs as `lam_0` varies, on `R_region` (and at the
quarter-turn point of (iii), with no `s`-restriction beyond `s = 0`). Therefore no statement about
the sign of the increment whose content is a property of the slow region can hold: "`v_old` is
per-circuit monotone" is false;
"the increment has the sign of `s`" is false on `R_region`, since `p^2 J` beats `p^2 Lambda s`;
any one-sided sign bound is false. A size bound such as `D0 v_old = O(p^2)` is a slow-data
function and is not refuted here.

**Contrast, and consistency with the sibling.** The new variable's increment is
`D0 v_new = p^2 Lambda s + O(p^3)`, one-signed by `s` once `Lambda |s| >= 2 M_r p`. For `v_old`
the extra term `p^2 J` is absent. Even `v*` itself loses a region-wide per-circuit sign on the
strips `Lambda |s| > M_r p` ([h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md),
from the row alone, with no `lam_0` input); `v_old` fails earlier, at fixed slow data. The two
refutations are consistent: `v*` loses the sign as `s` varies over the slow phase space, `v_old`
loses it as the free phase `lam_0` varies at one slow point.

## 6. The static statement (part (iv)): `v_old` is not a function of the slow data

This needs no non-degeneracy of the advance, only that `lam_0` is a free phase (J-NFLAM). At a
fixed section, by (2.1),

    v_old - v* = (C_old - C*)/p^2 = A_delta p^5 cos 2 lam_0 + O(p^6),
    A_delta = (3 nu sqrt K/8) W^3 > 0.                                                         (6.1)

At `lam_0 = 0` the value is at least `A_delta p^5 - M p^6 > 0`; at `lam_0 = pi/2` it is at most
`-A_delta p^5 + M p^6 < 0` (program, `the_physical_v_at_a_section_is_not_a_function_of_the_slow_data`).
The oscillation between the two phases is `2 A_delta p^5 - 2 M p^6 = 2 A_delta p^5 (1 - o(1))`, a
definite size (program, `the_oscillation_of_v_old_at_fixed_slow_data_has_size_two_A_delta_p5`). So
at fixed slow data the physical `v` varies by `2 A_delta p^5 (1 + o(1))`: it is not a function of
the slow data to better than `O(p^5)`, and every slow-function approximation errs by at least
`A_delta p^5` on the section. This is the strongest form of the impossibility: no advance input at
all, and it forbids reading a pointwise physical `v` as slow data (the class-C reading).

## 7. The average statement: one-sided monotonicity fails without non-degeneracy

This needs the phase freedom and the `lam_0`-independence of `A` (J-NFLAM) but NOT `cos 2A < 1`.
The `lam_0`-average of `J` over a full turn vanishes, because `avg cos 2(lam_0 + A) = 0` and
`avg cos 2 lam_0 = 0` (elementary: the integral of a cosine over a period). So the average
increment is

    avg_{lam_0} D0 v_old = p^2 Lambda s + e0,     |e0| <= M p^3.                                (7.1)

On `Lambda s < -M p` this is strictly negative (program,
`the_average_increment_is_p2_Lambda_s_plus_error`). If every increment were `>= 0`, their average
would be `>= 0` (program, `a_negative_average_forces_a_negative_increment`; the passage from a
finite sum to the `lam_0`-average is the monotonicity of the integral). So on `s < -M p/Lambda`
some increment is negative: `v_old` is not per-circuit monotone increasing there, with no
non-degeneracy of the advance assumed. Symmetrically on `s > M p/Lambda` it is not monotone
decreasing. This is the one-sided half, and it holds even on the degenerate locus `A in pi Z`.

## 8. Telescoping: the total shift is `O(p^5)` (part (v))

The per-circuit difference between `v_old` and `v*` is `p^2 J = O(p^2)` in `D0`, i.e. `O(p^5)` in
the increment `Delta D0 v_old`. It is the increment of the ripple `delta = C_old - C*` divided by
`p^2`, and the ripple increments telescope. Summing (2.2) over `N` consecutive sections
`0, 1, ..., N`:

    sum_{j=0}^{N-1} [delta(end_j) - delta(start_j)] = delta(end_{N-1}) - delta(start_0),       (8.1)

because `end_j = start_{j+1}` (the sections of the true flow are consecutive). Since
`|delta| <= K_d p^7` at the sections (S-SHIFT), the total change of `C_old - C*` over any `N`
circuits is at most `2 K_d p^7`, i.e.

    v_old - v* = O(p^5)   at the sections, for every N,                                          (8.2)

which is part (v). The program checks (8.1)
(`the_ripple_increments_telescope_over_any_number_of_circuits`) and (8.2)
(`the_total_shift_in_v_is_bounded_by_the_two_end_values`).

**The contrast that makes it an impossibility.** Each single circuit contributes `p^2 J = O(p^2)`
to `D0 v_old`, an order-one factor in `s` that flips sign with `lam_0`; the accumulated difference
is only `O(p^5)`. So the per-circuit increments cancel in a telescoping sum, and no single
circuit's sign is meaningful. This is why (ii) and (v) are two halves of one statement: the sign
is uncontrolled per circuit, but the sum is controlled.

## 9. The degenerate locus and the exact boundary

**The vanishing locus.** By section 3 the `lam_0`-dependence of `B` vanishes identically exactly
when `cos 2A = 1` and `sin 2A = 0`, i.e. `A in pi Z`. There `J = 0` and the increment is
`p^2 Lambda s + O(p^3)`, one-signed by `s`: on `Lambda s > M p` it is strictly positive (program,
`on_the_degenerate_locus_the_increment_keeps_the_sign_of_s`). So the per-circuit sign statement that
the impossibility forbids **does** hold on the degenerate locus. This is not an artefact.

**The boundary.** The vanishing locus is `{A in pi Z}`, but the set on which the both-signs
argument gives an uncontrolled sign is `R_region` of (5). Its size is controlled by
`rho_A = 1 - cos 2A = 2 sin^2 A`: `R_region` is empty exactly inside the `O(sqrt p)`-neighbourhood
of `{A in pi Z}` (program,
`the_both_signs_region_is_empty_inside_a_sqrt_p_neighbourhood_of_pi_Z`), and it contains the whole
`p`-neighbourhood of `s = 0` exactly when `rho_A >= c p`. So:

- on `{A in pi Z}` the impossibility genuinely fails (the increment keeps the sign of `s`);
- off the `O(sqrt p)`-neighbourhood of `{A in pi Z}` the region `R_region` contains the whole
  `p`-neighbourhood of `s = 0`, and the impossibility holds there;
- in the intermediate `O(sqrt p)`-shell the region is nonempty but may be smaller than a
  `p`-neighbourhood; the argument does not decide it.

The quarter-turn point of section 4 has `rho_A = 2`, far outside the shell, so the pointwise
impossibility of (5)(iii) is unaffected. The precise obstruction is therefore the single
dynamical non-degeneracy "`A` avoids `pi Z` on the barrier region", which section 4 shows holds
(the advance attains a quarter turn), not the codimension-one coincidence the first attempt
needed.

## 10. Consequences carried (the class-C consumers)

**(a) Sections only, slack `O(p^5)`.** By (8.2) the physical `v` may be compared with the `C*`
barrier only at section times, at a cost of `O(p^5)` in `v`. Between sections the shift is
`O(p^4)` in `v` (S-SHIFT, (3.4)), so no comparison is possible off the sections at all (program,
`the_between_sections_slack_is_even_larger`). Every class-A and class-B leaf that states a bound
or a limit of `v` (h331, h332, h64 L4/S3) is a proof in the coordinates of (1), i.e. about
`v*`/`v_new`; its conclusion passes to `v_old` with the additive `O(p^5)`. This agrees with the
audit leaf's one-sentence transfer, sharpened to `O(p^5)` at sections.

**(b) Never inside the `p^M` tube (`M > 12`).** The H44 tube (h44-tube-entry-growth section 1)
has radius `p^M`, `M > 12`, in the weighted normal coordinates. The comparison slack `O(p^5)` is
larger: `p^5 > p^M` for `0 < p < 1` and `M > 5` (checked at `M = 13`,
`the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`). Hence physical data cannot be localized
inside the `p^M` tube: the tube statement (about `v*`) does not pull back to `v_old`. The `p^M`
tube must be read in the coordinates of (1).

**(c) `h5-graph-crossing` Z1, Z2 read the orbit in coordinates (1).** Z1 (shadow bound) and Z2
(tube entry) compare a graph orbit of `G` with the actual orbit. By (b) both must be statements
about the orbit written in the coordinates of (1); if read as physical data, the `O(p^5)` shift
would exceed the tube radius and the comparison would be vacuous. This is the class-C rewrite of
the audit leaf, here forced by (b). The general `h5`/`h44` hit tests must be pulled back by route
B of `h4-pullback`, and a tube of radius `p^M`, `M > 12`, cannot be pulled back beyond `d < p^5`
in `v`-units.

**(d) The positive half is untouched.** Because the negative route is chosen, the H3 transfer and
H4 pullback run on the summed (telescoping) statement, which needs only Lipschitz content:
h3-transfer uses only the sizes `|D0 C_new| <= M_1 p^4` and `|D0 phi - (C_new - sigma p)| <=
M_2 p^3` (h3-transfer section 4), and
[h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md) runs H3/H4 on
`sum_j D0 v*_j = v*(N) - v*(0)`. The sign structure of `J` never enters there, so this refutation
does no damage to H3 or H4; it removes a whole class of wrong readings.

## 11. The leading coefficient has two independent derivations

The obstruction rests on (2.1), the leading `cos 2 lam` coefficient of the section shift. It has
two routes:

- **Torque route** (S-SHIFT): the instantaneous torque gives `dC/dtheta = -2 a0 p^3 W x y + O(p^5)`
  (note 183 section 3); its zero-mean primitive gives `C_old - C_new = (3/4) P0 c cos 2 lam + O(p^9)`
  at the section, `P0 = gamma p^6 W^3` (section-shift (3.2)). Rests on S-torque, S-ripple,
  S-other, S-spin, S-cross.
- **Normal-form route** (J-DEF): the exact identity `C_old o Phi - C_new = {C,G}` (definition leaf
  section 1), whose section value is `(3/4) P0 c cos 2 lam` with the same `P0, c` (definition leaf
  section 5), computed from the explicit quadrupole generator `G_6`. Rests on S-lie, S-K, S-H,
  S-ecc, S-p, S-D0.

Both give `(3 nu sqrt K/8) W^3 p^7 cos 2 lam`; the program's coefficient identity checks the
shared numerical constant `3 nu sqrt(K)/(16 a0) = nu K/(4 gamma)` pi-free. If one route is
repaired, the other still gives the leading coefficient.

## 12. What blocks strict closure

The impossibility rests on two named `sorry` steps, each a lemma of another file, and two named
read joins:

1. **S-SHIFT** (the section shift (2.1)), resting on `r3-k4-cnew-section-shift`'s five sorries
   S-torque, S-ripple, S-other, S-spin, S-cross. It blocks the parent as much as this leaf. The
   normal-form route (section 11) corroborates the coefficient but carries its own sorries.
2. **S-ROWS** (`D0 v* = p^2[Lambda X Y1 + O(p)]`), of `r3-k4-cnew-rows` (status `reduced`). The
   pointwise impossibility uses only the saddle value `D0 v* = O(p^3)` (note 183 (5)); the region
   statement uses the refined form.
3. **J-NFLAM** (the normal-form premise (1) is `lam`-free, so `A` is a slow function): the tree's
   own normal-form premise, not a new obligation.
4. **J-KEPLER** (the outer-Kepler limit and the ellipse integral, giving the quarter-turn
   existence): a reading of note 183 (1) plus an elementary integral.

The old S-ADVANCE is dissolved: its independence clause becomes J-NFLAM, provable from the
normal-form premise; its quarter-turn clause becomes the proved theorem of section 4, resting on
J-KEPLER. Given these, every step of sections 3 to 11 is shown, and the trig is the only hand
join (section 3). By the strict rule this is **not closure**: it is a refutation conditional on
two named `sorry` steps and two named read joins, and no second agent has re-checked the
conjunction. It does not weaken any claim of H3, H4 or H5; it removes a whole class of wrong
readings (any per-circuit sign statement about the physical `v`).

The dynamical content genuinely owed and not proved anywhere in the tree: the section shift (2.1).
The non-constancy of the advance is now proved (section 4), modulo the outer-Kepler limit.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-physical-per-circuit-impossible.chem.py`:
exit 0, "not finished (24 theorems; resting 3 on sorry, 19 on assumptions)"; the `@main` function
prints the eight-line summary. `uv run chemlean --sorries ...`: exit 0, lists exactly
`S_SHIFT_the_section_shift_is_the_ripple_of_the_physical_C`,
`S_ROWS_the_new_variable_has_the_refined_row`, and the collecting theorem
`the_physical_per_circuit_impossibility_collects_the_steps`, and nothing else. `uv run ruff check`
-> All checks passed (exit 0). `uv run ruff format --check` -> 1 file already formatted (exit 0).
The program checks, on exact arithmetic with no floats: the pi-free coefficient (two forms), the
both-signs sign statement with `cA` an unknown (the values themselves are the hand join J-TRIG),
the quarter-turn amplitude, the amplitude
identity `(cA-1)^2 + sA^2 = 2 - 2 cA`, the degenerate and non-degenerate directions, the
per-circuit both-signs inequality and the region size, the pointwise both-signs at the saddle with
the combined error `|d + eps| <= M p^3`,
the Kepler-spread arithmetic `c0/p^3 >= PI`, the static both-signs and the oscillation size
`2 A_delta p^5 - 2 M p^6`, the average sign, the telescoping sum, the `O(p^5)` total shift,
`p^5 > p^13`, and the between-sections exponent count. The full pytest suite and
`general_theorem.chem.py --sorries` were NOT run (full-repo checks belong to the final judge; this
leaf imports nothing it edits). Only the two owned files were written; no round-1/2/3 leaf and no
file outside them was edited; nothing was committed; the main checkout, other worktrees,
`/home/ubuntu/work/three-body-polar` and chemlean were untouched.

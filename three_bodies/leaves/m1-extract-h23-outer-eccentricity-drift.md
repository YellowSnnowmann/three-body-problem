# m1-extract-h23-outer-eccentricity-drift: mechanical micro-ledger for child h23 under parent H2

**Scope.** Child **h23-outer-eccentricity-drift** of node **H2** under **H**
("Compute the motion over one revolution in the band"), with its statement in
[h23-outer-eccentricity-drift.md](h23-outer-eccentricity-drift.md) and its algebra in
[h23-outer-eccentricity-drift.chem.py](h23-outer-eccentricity-drift.chem.py). This is a ledger,
not a proof: it writes no chemlean program, edits no existing file, and closes no node. h23 stays
**proved-conditional** on its two `sorry` steps. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `three_bodies/leaves/h23-outer-eccentricity-drift.md` (203 lines) and
  `three_bodies/leaves/h23-outer-eccentricity-drift.chem.py` (223 lines).
- Read as the directly linked dependency for the two blockers: the J5 serving leaf
  [r2-g5-scale-factors-frozen.md](r2-g5-scale-factors-frozen.md) (sections 1 to 7) and the J3
  serving leaf [r2-g5-xy-drift-remainder.md](r2-g5-xy-drift-remainder.md) (sections 1 to 8), plus
  `LEAF_B.md` lines 140 to 144 (the H2 node and its children).
- Read for standing only: `H-README.md` line 105 (the h23 status row) and
  `m1-micro-inventory.md` line 231.
- Not opened here: note 183, notes 100, 105, 95, any outside paper. h23 quotes note 183 as its
  statement and marks notes 100 and 105 as not re-read; nothing rests on them. The two standard
  formulas of J1 are from memory and are marked so in h23. No source supports an eligible row.

**Method.** Each eligible row is one self-contained elementary implication: exact hypotheses,
one exact conclusion, exactly one proof step. The step is a finite polynomial identity, a
substitution, a quotient identity, or an order/exponent comparison. A scalar or geometric
hypothesis is admitted only as the exact antecedent of the implication, never as a desired
conclusion. No new or lax proof rule is proposed.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can
check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2), A15 (symbolic
trigonometry), wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence, or is the open conclusion itself.

## 0. The exact remaining claim

h23's algebra is closed by the program (section 3). What remains is three named steps, and they
are the exact claim this ledger decomposes:

- **R1 (J3, program `the_remainders_and_the_exhaustion_of_p4_terms`).** On the compact band,
  every term neglected in `d(X, Y1)/dtheta` and in `dC/dtheta` is `O(p^5)`: the inner `|b| =
  O(p^2)`, the tilt `c = O(p)`, the octupole (relative `p^4`), the hexadecapole (relative
  `p^4`), and the change of `Q, H` inside a circuit. No other `p^4`-order correction acts in a
  circuit.
- **R2 (J5, program
  `the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation`).** Each
  relative-`p^2` factor in note 183 equation (3) — `C/(rho H)`, `a^2 l^2`, `p^2 Q` — equals its
  circuit mean plus a relative-`p^4` variation (order `p^7` in `dC/dtheta`, the order of `T`,
  which (3) keeps); what remains after those is `O(p^8)` in `dC/dtheta`.
- **R3 (the note's hand join).** `|s|` changes over a circuit by `O(p^7)`.

Notation is h23's: `K = 1 + gamma`, `nu = alpha beta`, `a0 = 3 gamma/(4 sqrt K)`,
`rho = gamma/(K nu)`, `sigma = nu sqrt K/(2 gamma)`, `p^2 Q = 1 + O(p^2)`, `W = 1 + X x + Y1 y`,
`O0 = -3 W x^2/4`, `T1 = x(15 x^2 - 9)`, `T2 = y(15 x^2 - 3)`. The small parameter `p > 0`, and
on the band `0 < p <= 1` may be assumed for every order comparison below.

## 1. Case coverage of h23's claim

Every part of the child's statement is assigned eligible rows, marked already machine-checked, or
entered in section 4. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | ring second moment `alpha beta^2 + beta alpha^2 = nu` (§2) | E01; program |
| C02 | ring potential `Phi = nu a^2 (3(k.N)^2-1)/(4R^3)` and `a_pert` (§2) | dropped (D01) |
| C03 | `-grad` of the quadrupole is `(T1, T2)` (§2) | E07, E08; program |
| C04 | `x T2 - y T1 = 6 x y` (§2) | E06; program |
| C05 | `de/dt = (a x h + v x (r x a))/K` (§3) | dropped (D01) |
| C06 | prefactor `(K nu/4)(K/H^4) = nu p^4/4` (§3) | E02; program |
| C07 | `F, G` assembly from the rate and the moving frame (§3) | dropped physical pieces (D09); polynomial identity `program` |
| C08 | `Omega = nu p^4 O0`, `O0 = -3 W x^2/4` (§3) | coefficient derivation dropped (D08); `2 a0 sigma = 3 nu/4` E04 |
| C09 | torque constant `2 a0 = 3 gamma/(2 sqrt K)` (§3) | E03; program |
| C10 | `dH/dchi = (2 a0 p^3/rho) W x y` (§4) | read torque join (D08); `m.(k x N) = y` E09 |
| C11 | `d log H/dtheta` constant `3 nu/2` (§4) | E05; program |
| C12 | `dC/dtheta = -2 a0 p^3 W x y + O(p^5)` (§4) | E10 (order step) |
| C13 | `dl^2 = -2 c dc` (§4) | elementary differentiation; not used by R1 or R2 |
| C14 | R1: neglected terms are `O(p^5)` in `d(X,Y1)/dtheta` (§5) | dropped (D02); order arithmetic E11, E12 |
| C15 | R1: neglected terms are `O(p^5)` in `dC/dtheta` (§5) | dropped (D02); order arithmetic E11, E12 |
| C16 | R2: constant parts of the scale factors have zero mean (§5) | dropped (D04, D07); product arithmetic E17 |
| C17 | R2: kept relative-`p^4` variations are order `p^7` (§5) | dropped (D04); order arithmetic E13 |
| C18 | R2: leftover after kept terms is `O(p^8)` (§5) | dropped (D04); order arithmetic E14 |
| C19 | `1/(1-Omega) = 1 + Omega + Omega^2/(1-Omega)` (§5, r2-g5 §4) | E15 |
| C20 | `Omega^2 = O(p^8)` from `Omega = O(p^4)` (§5, r2-g5 §4) | E16 |
| C21 | `S~0 = 1 + O(p^2)` makes `S~0 M0` differ from `M0` by `O(p^2)` (§5) | E17 |
| C22 | R3: `|s|` changes by `O(p^7)` over a circuit (§5) | dropped (D05); order E18 |
| C23 | the Taylor expansion with integral remainder and its order table (§5) | dropped (D06) |
| C24 | the corrections to the statement wording (§6) | comments, no obligation (D10) |
| C25 | the three "smaller statements" (§7) | R1 D02, R2 D04, R3 D05 |
| C26 | any route through A06, A15, or wave-integral composition | excluded (D13) |
| C27 | cited sources, notes 183, 95, 100, 105 | dropped (D14) |
| C28 | float runs, order tests, numerical evidence | none in h23; excluded (D12) |

## 2. Eligible obligations

**H23-E01. The ring second moment reduces to `nu`.**
*Hypotheses:* `alpha, beta` real, `alpha + beta = 1`, `nu = alpha beta`.
*Conclusion:* `alpha*beta^2 + beta*alpha^2 = nu`.
*Step:* `alpha beta (alpha + beta) = alpha beta * 1 = nu`, factoring `alpha beta`.
*Route:* `show`; polynomial identity. Program `the_ring_moment_of_two_masses_is_nu_a_squared`.

**H23-E02. The acceleration prefactor is `nu p^4 / 4`.**
*Hypotheses:* `s > 0`, `n > 0`, `p > 0`.
*Conclusion:* `(s^2 n/4) * s^2 / (s/p)^4 = n p^4 / 4`.
*Step:* `(s/p)^4 = s^4/p^4`, so the left side is `(s^4 n/4)(p^4/s^4) = n p^4/4`.
*Route:* `show`; quotient identity. Program
`the_spin_torque_gives_dC_and_dlogH_with_the_stated_constants` (prefactor).

**H23-E03. The torque constant is `2 a0`.**
*Hypotheses:* `a0 = 3 g/(4 s)`.
*Conclusion:* `3 g/(2 s) = 2 a0`.
*Step:* multiply `a0 = 3 g/(4 s)` by two.
*Route:* `show`; substitution. Program (torque constant).

**H23-E04. The `Omega` constant is `3 nu/4`.**
*Hypotheses:* `a0 = 3 g/(4 s)`, `sigma = n s/(2 g)`.
*Conclusion:* `2 a0 sigma = 3 n/4`.
*Step:* substitute: `2 * 3 g/(4 s) * n s/(2 g) = 3 n/4`; `g` and `s` cancel.
*Route:* `show`; substitution. Program (omega constant).

**H23-E05. The `log H` constant is `3 nu/2`.**
*Hypotheses:* `a0 = 3 g/(4 s)`, `rho = g/(s^2 n)`, `s^2 = K`.
*Conclusion:* `2 a0/(rho s) = 3 n/2`.
*Step:* substitute: `(3 g/(2 s)) * (s^2 n/(g s)) = 3 n/2`; `g` and `s` cancel.
*Route:* `show`; substitution. Program (logH constant).

**H23-E06. The in-plane cross product is `6 x y`.**
*Hypotheses:* `T1 = x(15 x^2 - 9)`, `T2 = y(15 x^2 - 3)`.
*Conclusion:* `x T2 - y T1 = 6 x y`.
*Step:* `x y (15 x^2 - 3) - x y (15 x^2 - 9) = x y * 6`; the `15 x^2` terms cancel.
*Route:* `show`; polynomial identity.
Program `the_cross_product_x_T2_minus_y_T1_is_6xy`.

**H23-E07. The gradient along `q` gives `T1`.**
*Hypotheses:* on the circle `q = x`, `r = y`, `rho = 1`, `y^2 = 1 - x^2`;
`Phi = (2 q^2 - r^2) rho^-5`.
*Conclusion:* `-d/dq Phi` on the circle `= x(15 x^2 - 9)`.
*Step:* differentiate monomials by `d(q^a r^b rho^-n) = a q^(a-1) r^b rho^-n - n q^(a+1) r^b rho^(-n-2)`:
`-d_q Phi = -4x + 10x^3 - 5x y^2`; reduce `y^2 = 1 - x^2`: `-4x + 10x^3 - 5x + 5x^3 = 15x^3 - 9x`.
*Route:* `show`; polynomial differentiation and reduction. Program
`the_ring_quadrupole_acceleration_is_T1_T2`.

**H23-E08. The gradient along `r` gives `T2`.**
*Hypotheses:* the same circle facts and `Phi = (2 q^2 - r^2) rho^-5`.
*Conclusion:* `-d/dr Phi` on the circle `= y(15 x^2 - 3)`.
*Step:* `-d_r Phi = 10x^2 y + 2y - 5y^3`; reduce `y^3 = y(1 - x^2)`:
`10x^2 y + 2y - 5y(1 - x^2) = 15x^2 y - 3y`.
*Route:* `show`; polynomial differentiation and reduction. Program
`the_ring_quadrupole_acceleration_is_T1_T2`.

**H23-E09. The torque sees only `y` at `c = 0`.**
*Hypotheses:* `k = f = (1, 0, 0)`, `N = (x, y, 0)`, `m = (0, 0, 1)`.
*Conclusion:* `m.(k x N) = y` and the other two components of `k x N` vanish.
*Step:* the cross product is `(0*0 - 0*y, 0*x - 1*0, 1*y - 0*x) = (0, 0, y)`.
*Route:* `show`; polynomial cross product. Program (the `ok_cross` factor of
`the_spin_torque_gives_dC_and_dlogH_with_the_stated_constants`).

**H23-E10. The `O(p^2)` factor puts `dC/dtheta` within `O(p^5)`.**
*Hypotheses:* `0 < p <= 1`, `dC = -2 a0 p^3 W x y (1 + eps)`, `|eps| <= M p^2`.
*Conclusion:* `dC = -2 a0 p^3 W x y + r` with `|r| <= |2 a0| M p^5`.
*Step:* `r = -2 a0 p^3 W x y eps`, so `|r| <= |2 a0| |W||x||y| M p^5`; `p^3 * p^2 = p^5`.
*Route:* `show`; multiplication and order. This is the mechanical content of §4's last bullet.

**H23-E11. A relative-`p^4` neglect of a `p^4` field is `O(p^5)`.**
*Hypotheses:* `0 < p <= 1`, `|delta| <= A p^4`, `|L| <= B p^4`.
*Conclusion:* `|L delta| <= A B p^8` and `p^8 <= p^5`, so `|L delta| <= A B p^5`.
*Step:* multiply the bounds: `|L delta| <= A B p^8`; `p^8 = p^5 p^3 <= p^5`.
*Route:* `show`; multiplication and order. Covers the octupole, hexadecapole and `Q, H`
neglects in `d(X, Y1)/dtheta`.

**H23-E12. A relative-`p^2` neglect of a `p^4` field is `O(p^5)`.**
*Hypotheses:* `0 < p <= 1`, `|delta| <= A p^2` (the tilt, `c = O(p)`), `|L| <= B p^4`.
*Conclusion:* `|L delta| <= A B p^6` and `p^6 <= p^5`, so `|L delta| <= A B p^5`.
*Step:* multiply: `|L delta| <= A B p^6`; `p^6 = p^5 p <= p^5`.
*Route:* `show`; multiplication and order. Covers the tilt neglect in `d(X, Y1)/dtheta`.

**H23-E13. A kept relative-`p^4` variation of a `p^3` scale is order `p^7`.**
*Hypotheses:* `p > 0`, `|delta| <= A p^4`, `|L| <= B p^3`.
*Conclusion:* `|L delta| <= A B p^7`.
*Step:* multiply: `p^3 * p^4 = p^7`.
*Route:* `show`; exponent/multiplication. This is R2's "kept variation is order `p^7`, the order
of `T`", as arithmetic only.

**H23-E14. The leftover after the kept variations is `O(p^8)`.**
*Hypotheses:* `p > 0`, `|delta| <= A p^5`, `|L| <= B p^3`.
*Conclusion:* `|L delta| <= A B p^8`.
*Step:* multiply: `p^3 * p^5 = p^8`.
*Route:* `show`; exponent/multiplication. This is R2's "what remains is `O(p^8)`", as arithmetic
only.

**H23-E15. The `1/(1 - Omega)` split is exact.**
*Hypotheses:* `Omega != 1`.
*Conclusion:* `1/(1 - Omega) = 1 + Omega + Omega^2/(1 - Omega)`.
*Step:* combine over `1 - Omega`: `(1 - Omega)(1 + Omega) + Omega^2 = 1 - Omega^2 + Omega^2 = 1`.
*Route:* `show`; rational identity.

**H23-E16. `Omega^2` lies beyond `O(p^5)`.**
*Hypotheses:* `0 < p <= 1`, `|Omega| <= C p^4`.
*Conclusion:* `|Omega^2| <= C^2 p^8` and `p^8 <= p^5`.
*Step:* square the bound; `p^8 = p^5 p^3 <= p^5`.
*Route:* `show`; order. Shows the `Omega^2/(1 - Omega)` term is `O(p^5)`-negligible in R2.

**H23-E17. `S~0 = 1 + O(p^2)` perturbs `M0` by `O(p^2)`.**
*Hypotheses:* `|S~0 - 1| <= A p^2`, `|M0| <= B`.
*Conclusion:* `|S~0 M0 - M0| <= A B p^2`.
*Step:* `S~0 M0 - M0 = (S~0 - 1) M0`; multiply the bounds.
*Route:* `show`; multiplication and order. This is R2's frozen-mean product step.

**H23-E18. `p^7` is inside `p^5`.**
*Hypotheses:* `0 < p <= 1`.
*Conclusion:* `p^7 <= p^5`.
*Step:* `p^7 = p^5 p^2 <= p^5`.
*Route:* `show`; order. Makes an `O(p^7)` `|s|'` contribution `O(p^5)`-negligible.

## 3. Already machine-checked, not open obligations

The program h23-outer-eccentricity-drift.chem.py already closes E01, E02, E03, E04, E05, E06,
E07, E08 and E09 as the theorems `the_ring_moment_of_two_masses_is_nu_a_squared`,
`the_spin_torque_gives_dC_and_dlogH_with_the_stated_constants`,
`the_ring_quadrupole_acceleration_is_T1_T2`, and
`the_cross_product_x_T2_minus_y_T1_is_6xy` (the last three combine several of these rows). The
assembly identity `the_eccentricity_rate_with_the_moving_frame_is_F_G` is also closed by the
program: it is the polynomial statement `4F = W^2 T2 + 6Wxy(X+x) + 4 O0 Y` after the pieces of
`a x h` and `v x (r x a)` are substituted. E10 to E18 are order and rational steps of the same
kind, not yet written as programs; none is a dynamical claim.

## 4. Dropped pieces, with reasons

- **D01. J1, the standard formulas.** The ring quadrupole potential `Phi = nu a^2(3(k.N)^2-1)/(4R^3)`,
  the eccentricity rate `de/dt = (a x h + v x (r x a))/K`, and the spin torque `-k x dU/dk` are
  quoted from memory and marked not looked up. A cited/read formula, not re-derived. Ineligible;
  E07 and E08 keep only the polynomial differentiation once `Phi` is given.
- **D02. R1, the J3 remainder bounds.** Bounding the inner `|b|`, the tilt, the octupole, the
  hexadecapole and the `Q, H` variation with explicit constants on the compact band is external
  analysis resting on unproved band joins. Ineligible. Only the order arithmetic E11 and E12 is
  eligible; it does not establish that any term really is relative `p^4` or `p^2`.
- **D03. J4, circle algebra is the true flow.** That the reduced polynomial rate equals the rate
  along the true three-body flow, with `c = O(p)` giving relative `O(p)` errors, is a read join
  between the model and the flow. Ineligible.
- **D04. R2, the J5 frozen-scale-factor claim.** That each relative-`p^2` scale factor equals its
  circuit mean plus a relative-`p^4` variation, with the mean of `W x y` zero and the leftover
  `O(p^8)`, needs the flow ODEs, the hand estimates A1 to A6, Taylor's formula, and exact
  trigonometric moments. External analysis plus A06/A15. Ineligible as a fact; only E13, E14,
  E15, E16 and E17 are eligible arithmetic, and none asserts the mean vanishes.
- **D05. R3, the note's hand join `|s|' = O(p^7)`.** A read-only join quoted from note 183, not
  proved in h23 or r2-g5. Ineligible; E18 keeps only `p^7 <= p^5`.
- **D06. Taylor's formula with integral remainder.** The expansion `f(u) = f(u0) + grad f(u0).Du +
  int_0^1 (1-s) D^2 f[...] ds` and its second-derivative sup norm are external calculus and use
  A06. Ineligible.
- **D07. The circuit-mean vanishing.** `int W0 x y = 0`, `int x y W0 = 0`, and `int P' P = 0`
  need exact trigonometric moments (A15 symbolic trigonometry) and the fundamental theorem (A06).
  Ineligible; no eligible row performs an integral.
- **D08. The `Omega` and `dH`, `dC`, `d log H` derivations.** Deriving `Omega = nu p^4 O0` from
  `ds/dchi`, using `(k.N)(k x N)_g = c l x^2`, `l = 1 + O(p^2)`, and the read torque, and
  deriving the three scalar rates from `m.ds`, are read-join plus symbolic-trig steps. Ineligible.
  E04, E05 and E09 keep only the exact constants and the cross product; E10 keeps only the
  `O(p^2) -> O(p^5)` order step for `dC`.
- **D09. The `F, G` physical assembly.** Identifying the `a x h` and `v x (r x a)` pieces with
  coefficients `W^2 T2`, `W^2 T1`, `6Wxy(...)` uses J1 and `v = (K/H)(-(Y1+y), x+X)`, a read
  join. Ineligible as a physical step; the resulting polynomial identity is closed by the
  program (section 3).
- **D10. The corrections to the statement (§6).** "Relative order `1/R^2`" is misleading, the
  expansion is exact only at `c = 0`, and the `dC/dtheta` remainder needs J5. These are prose
  corrections, not obligations.
- **D11. Effective constants and the band.** The uniformity of every constant on a compact band,
  the effective `p0`, and Lipschitz bounds are external analysis and an ineffective choice.
  Ineligible.
- **D12. Float runs and order tests.** A float run is a guess, not a proof. h23 states no float
  run is used; recorded as ineligible evidence, and no row rests on one.
- **D13. Any route through A06, A15, or wave-integral composition.** No eligible row uses a
  definite integral, a symbolic angle, a trigonometric parametrisation, or a phase average. Such
  a route is excluded by the round rule.
- **D14. Cited sources.** Note 183 is read as the statement; notes 100, 105 and 95 are marked not
  re-read and nothing rests on them. h23 states no outside paper is used. A quoted result
  supports no eligible row.
- **D15. R1, R2 and R3 as unconditional facts.** Taking "every neglected term is `O(p^5)`",
  "the scale factors are frozen to relative `p^4`", or "`|s|' = O(p^7)`" as a hypothesis would
  assume the conclusion. Only the conditional arithmetic rows E11 to E18 are eligible.

## 5. What the eligible rows give, and what they do not

- They give the **arithmetic skeleton** of h23: the mass and constant identities (E01 to E05),
  the in-plane cross product (E06), the two gradient identities (E07, E08), the torque cross
  product (E09), the `O(p^5)` order steps for `dC/dtheta` (E10), the remainder-size bookkeeping of
  R1 (E11, E12), the kept/leftover power count of R2 (E13, E14), and the rational and product
  steps of the `1/(1 - Omega)` and frozen-mean machinery (E15 to E18).
- They do **not** prove h23. The missing inputs are exactly the dropped ones: the standard
  formulas (D01), the physical remainder bounds R1 (D02), the circle-to-flow reading (D03), the
  frozen-scale-factor claim R2 (D04, D06, D07), the note's hand join R3 (D05), and the `Omega`
  and scalar-rate derivations (D08). No eligible row establishes that any neglected term is
  actually relative `p^4`, that any circuit mean vanishes, or that `|s|' = O(p^7)`.
- **No strict closure.** `strict_closed` is not asserted. h23 remains conditional on R1, R2 and
  R3; the child is `proved-conditional`, and parent H2 stays open.

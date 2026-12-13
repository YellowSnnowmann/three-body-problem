# b4-a-admission-effective-transversal-exit

Node A, kind new-math. Carries residual `a-admission-r33` of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2 (the transversal exit leaf) and the S2 interface of
[s2-transversal-exit-section.md](s2-transversal-exit-section.md).

**Status: reduced.** The structural repair asked for is proved, and the exact decisions for grazing
and for collinear homothetic degeneracies are given. One quantitative core is open and named: the
uniform positive energy margin over the downstream launch family. `status=proved` and
`strict_closed=true` would need that core shown with no `sorry` and no read-only join; that is false
here and is reported false.

The lemma asks for four things and offers two routes:

1. replace the discontinuous assigned far-body radius by a continuous label-independent section, or
   prove (H-jump) for the hysteresis section;
2. verify (H-lab) and (H-simple) for the actual rule, including collinear homothetic degeneracies;
3. prove the three-way finite-transversal-exit / compact-tail / collision dichotomy and the analytic
   exit map;
4. produce a specific section and a positive uniform derivative bound for every downstream launch
   family, with grazing and non-simple switches decided exactly.

Route taken: **the continuous-section repair (item 1).** It makes (H-jump) unnecessary and makes
(H-lab) and (H-simple) unnecessary for the section itself; those two are still decided exactly
(item 2) because downstream needs the pair label. Items 3 and the structural half of 4 are proved;
the quantitative half of 4 is the open core.

The repair also **supersedes** the "Adversarial correction" of `s2-transversal-exit-section.md`,
which concluded that the hysteresis section needs a fresh hypothesis (H-jump). That conclusion holds
only for the far-body radius `R_{j(t)}`; it is an artefact of using a discontinuous function. On a
continuous section function there is no jump, and no (H-jump) is needed.

## Joins made by reading, and sources

No program checks the joins. They are listed here and named in the program docstring.

- **J-mean.** `I` (moment of inertia about the centre of mass), `rho = sqrt(I)`, the gaps `g_ab`,
  the Jacobi coordinates `r`, `R`, and the reduced masses `mu`, `M3` are the flow quantities of
  LEAF_B nodes S1/S2 and of note 107. Each program theorem is a scalar statement about those
  numbers. That they equal the flow quantities is read.
- **J-analytic.** `rho` is real analytic on the collision-free window: `I` is a polynomial in the
  positions and `I > 0` off the collision set. Textbook; program `sorry`
  `the_flow_and_section_function_are_real_analytic_off_collisions`.
- **J-flow-cont.** The flow `Phi(t, y)` is continuous in `(t, y)`. This is what makes the
  first-crossing persistence argument of Proposition 3 a genuine local statement (a compact window
  with `rho < S` by a margin `eta`, and fixed signs of `rho'` near the ends). Read as part of
  J-analytic; no program checks it.
- **J-count.** A nonzero real-analytic function has finitely many zeros on a compact interval; a
  countable exhaustion of `[0, T*)` then gives countability of the critical values. Textbook;
  program `sorry` `a_nonzero_analytic_function_has_finitely_many_zeros_on_a_compact_interval`. The
  polynomial scalar core is proved (`a_nonzero_quadratic_has_at_most_two_roots`,
  `a_parabolic_moment_of_inertia_gives_two_transversal_crossings_or_one_graze`).
- **J-painleve.** The only finite-time singularities of the three-body flow are collisions
  (Painleve). Quoted, **not read**; program `sorry`
  `the_only_singularities_of_the_three_body_flow_are_collisions`.
- **J-ift.** The analytic implicit function theorem. Textbook, **not read**; program `sorry`
  `the_analytic_implicit_function_theorem`.
- **J-exact.** a1 (square-root independence) and a2 (radical sign sound) give the exact equality test
  for a rational combination of square-free radicals. Read as files, not re-proved; program `sorry`
  `the_graze_equality_is_decided_by_the_multiquadratic_sign_characters`.
- **J-a4.** `c1-a4` supplies the scaling family that empties the interior of the tangency class. Read;
  program `sorry` `no_open_test_decides_a_grazing_crossing`.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes A, S1, S2; the S2 row) | read |
| `s2-transversal-exit-section.md` | read in full |
| `s2-hysteresis-dwell-time.md` (section 3, the actual rule) | read |
| `a7-section-propagation.md` (D2/D3) | read |
| `B-NONH-AUDIT.md` section 2 (a-admission, r33) | read |
| `a1-sqrt-independence.md`, `a2-radical-sign-sound.md` | read |
| `c1-a4-tangency-class-has-no-open-certificate.md` | read |
| notes 107, 87, 89 | read only where the two leaves above read them |
| Painleve, Cauchy-Kovalevskaya, analytic IFT, Sard | quoted, **not read**. Nothing rests on them except through a named `sorry`. |

No float run is used as proof. The program is exact.

## 1. The section: continuous and label-independent

**Definition (the section function).** For positions `x = (x_1, x_2, x_3)` let

    I(x) = sum_a m_a |x_a - x_cm|^2 = (1/M) sum_{a<b} m_a m_b g_ab^2,   M = m1 + m2 + m3,

be the moment of inertia about the centre of mass, and let `rho = sqrt(I)`. The section is
`Sigma_S = { rho = S }` for a fixed `S > 0`.

`I` is a global polynomial in the positions. It does not mention a label, so `rho` is
**label-independent**. Program `the_moment_of_inertia_is_the_mass_weighted_sum_of_squared_gaps`
checks `M I = sum_{a<b} m_a m_b g_ab^2`; `the_moment_of_inertia_splits_into_inner_and_outer_jacobi_parts`
checks `I = mu r^2 + M3 R^2`. The second identity is the point: the same global `I` equals the Jacobi
form `mu r^2 + M3 R^2` for whichever pair is inner. So `rho` carries the far-body distance `|R|`
correctly (as the dominant term when `|R| >> |r|`) **without** jumping when the inner pair changes.

**Contrast with the assigned far-body radius.** The S2 leaf used `R_{j(t)}`, the distance of the
assigned far body `j(t)` from the inner-pair centre of mass. Under hysteresis `j(t)` is piecewise
constant, so `R_{j(t)}` jumps by the gap factor at every switch. `rho` has no jumps: it is a single
continuous (indeed analytic off collisions) function.

**Proposition 1 (critical values are countable — replaces Claim A).** Fix a non-collision orbit
`x(t)`, `t in [0, T*)`. Let `B = { S > 0 : exists t in [0, T*) with rho(t) = S and rho'(t) = 0 }`
be the set of critical values of `rho`. Then `B` is countable. Consequently, for every `S` outside
the countable set `B`, every crossing of `Sigma_S` has `rho' != 0`: it is transversal. In particular
there are no jump crossings, because `rho` is continuous.

*Proof.* Exhaust `[0, T*)` by the compacts `[0, T_n]`, `T_n` increasing to `T*`. Fix `n`. The
function `rho` is real analytic on `[0, T_n]` (J-analytic and J-mean). If `rho` is constant on
`[0, T_n]`, its only critical value there is that constant (one value). Otherwise `rho'` is analytic
and not identically zero, so its zero set is discrete, hence finite on the compact `[0, T_n]` (J-count);
the critical values on `[0, T_n]` are finite. The union over `n` of finite sets is countable. QED.

*Why (H-jump) is unnecessary.* The S2 leaf's "Adversarial correction" showed that if the section is
the assigned radius `R_{j(t)}`, then at a switch `R` jumps from `a_k` to `b_k`, and every `S` in the
open interval between them is crossed with no derivative, so the jump intervals can cover the whole
candidate range and no `S` need be transversal without a new hypothesis (H-jump). With the
continuous `rho` there are no jump crossings at all; the only non-transversal crossings are the
graze crossings, and those are the critical values, countable by Proposition 1. So (H-jump) is
dispensed with, not assumed. This is the "replace the discontinuous assigned far-body radius by a
continuous label-independent section" route, carried out.

## 2. The three-way dichotomy

**Proposition 2.** Fix `S` outside the critical-value set `B` of Proposition 1, and let `x(t)` be a
non-collision orbit on `[0, T*)`. Suppose an inward crossing at `t0`: `rho(t0) = S` and `rho < S`
just after `t0`. Define `T_out = inf { t > t0 : rho(t) = S }`, with `inf` of the empty set equal to
`T*`. Then exactly one of the following holds.

1. **Finite transversal exit:** `T_out < T*`. Then `rho(T_out) = S`, `rho < S` on `(t0, T_out)`, and
   `rho'(T_out) > 0`.
2. **Compact tail:** `T_out = T* = infinity`. Then `rho(t) < S` for all `t > t0`.
3. **Collision:** `T_out = T* < infinity`. The orbit ends in a collision before returning to `S`.

*Proof.* The three cases are exclusive because `T_out` is a single extended number in `(t0, T*]`:
either it is below `T*`, or it equals `T*`, and `T*` is finite or infinite. (J-painleve: a finite
`T*` is a collision.)

Case 1. By definition `T_out = inf A` with `A = { t in (t0, T*) : rho(t) = S }`, and `T_out < T*`.
`A` is relatively closed in `(t0, T*)` (preimage of the closed set `{S}` under the continuous `rho`),
so there is a sequence in `A` tending to `T_out`, whence `rho(T_out) = S` and `T_out in A`. Since
`T_out` is the infimum and `rho(t0) = S` with `rho < S` just after `t0`, `rho < S` on `(t0, T_out)`.
So `rho(t) < S = rho(T_out)` for `t` just below `T_out`, giving `rho'(T_out) >= 0`. As `S` is not a
critical value (Proposition 1), `rho'(T_out) != 0`, hence `rho'(T_out) > 0`.

Case 2. `T_out = T* = infinity` means the return set `A` is empty, so `rho(t) != S` for `t > t0`;
by continuity from `rho < S` just after `t0`, `rho(t) < S` for all `t > t0`.

Case 3. `T_out = T* < infinity`: the orbit does not reach the section again and ends at `T*`, a
collision (J-painleve). QED.

This is Part B of the S2 leaf, but with **no jump case** and **no (H-lab)** needed for the section
statement. Program checks the arithmetic core: the scalar model
`a_parabolic_moment_of_inertia_gives_two_transversal_crossings_or_one_graze` shows two transversal
crossings, a graze, and a compact tail for `I(t) = t^2 - 2t + 3`.

## 3. The analytic exit map

**Proposition 3.** Let `S` be outside `B`, and let `x0` be a state whose orbit has a finite
transversal exit `T_out(x0) < T*(x0)` with `rho'(T_out(x0)) > 0`. Let `Phi(t, y)` be the flow and
`F(t, y) = rho(Phi(t, y)) - S`. Then `F` is real analytic near `(T_out, x0)` (J-analytic), `F = 0`
and `F_t = rho'(T_out) > 0` there. By the analytic implicit function theorem (J-ift) there is a
neighbourhood `U` of `x0` and a real analytic function `tau` on `U` with `F(tau(y), y) = 0`,
`tau(x0) = T_out`.

**First-crossing persistence.** On the compact window `[t0 + delta, T_out - delta]`, `rho < S` and
strictly below by some `eta > 0`; near `t0` and near `T_out` the sign of `rho'` is fixed by
transversality. By continuity of the flow, for `y` in a smaller `U` the perturbed orbit reproduces
the same three properties, so `tau(y)` is the first return time. Hence `tau` is the analytically
varying first-exit time near a transversal exit.

**Derivative formula.** With `D_y Phi` the variational flow,

    d tau(y) . v = - ( grad rho(x(T_out)) . D_y Phi(T_out, y) v ) / rho'(T_out).

Program `the_exit_time_derivative_cleared_of_division` checks the cleared form
`rho' dtau = -(grad rho . DPhi v)`. The exit state `P(y) = Phi(tau(y), y)` is analytic with
`DP = D_y Phi + (d/dt Phi)(d tau)`.

**No (H-simple) needed.** The S2 leaf had to assume (H-simple): every label switch on `[t0, T_out]`
is a simple zero of `g_ij`, because otherwise the return map is discontinuous even though every
`S`-crossing is transversal. With the label-free `rho` there are no labels in the section function,
so `F` is a single analytic function and Proposition 3 needs no simplicity hypothesis on any switch.
(H-simple) is thus unnecessary for the section; it is decided exactly in section 4 only because
downstream reads the pair.

## 4. (H-lab) and (H-simple) for the actual rule; collinear homothetic degeneracies

The rule (`s2-hysteresis-dwell-time.md` section 3): the current pair `P` changes when
`g_P = h g_min`, `h > 1` fixed, to a pair `Q` of minimal gap. So switch times are zeros of
`g_P - h g_Q` for `Q` a minimising pair, and (H-lab) reads: the zeros of `g_P - h g_Q` are the
switch times and `g_P - h g_Q` is not identically zero.

**Proposition 4.** (H-lab) fails on an interval iff `g_P/a` and `g_Q` are in the constant ratio `h`
on that interval, i.e. `g_P = h g_Q` identically there. For a homothetic orbit all gaps are one
common scale factor times fixed configuration lengths, so every ratio is constant; (H-lab) then fails
exactly when the fixed ratio equals `h`. For a collinear (Euler) central configuration with
`x1 < x2 < x3`,

    g13 = h g23  identically   <=>   (h-1) x3 = h x2 - x1.

Program `the_h_lab_degeneracy_is_a_fixed_gap_ratio` checks this equivalence and
`the_h_lab_degeneracy_is_decidable_over_the_rationals` checks a rational instance (`h = 2`,
`x1 = 1`, `x2 = 2` forces `x3 = 3`, and then `g13 = 2 g23`).

*Decision.* The collinear central configurations have gap ratios algebraic in the masses (Moulton's
quintic). The condition `(h-1) x3 = h x2 - x1` is a rational linear equation in the configuration
positions; for rational masses and rational `h` it is decided exactly by a1/a2. So "does (H-lab) fail
for this orbit" is a **decidable** predicate on a finite algebraic datum, not merely an open
exclusion. (The Lagrange equilateral configuration has all gap ratios equal to `1`, excluded since
`h > 1`.)

**Proposition 5.** (H-simple) holds at a switch `t_k` iff `g_P - h g_Q` has a simple zero there,
i.e. `g_P' - h g_Q' != 0`. If `g_P - h g_Q` vanishes and its derivative is nonzero, the zero is
simple. (H-simple) therefore fails exactly where the switch function and its derivative vanish
together — the same degeneracy as in Proposition 4. Program
`a_transversal_switch_zero_is_simple` checks the scalar core.

**Consequence for the section.** By Propositions 1 to 3, the exit map of the `rho`-section is
analytic with **neither** (H-lab) **nor** (H-simple). Those two are still decided (Propositions 4 and
5) so that downstream, which must name the inner pair at an exit, has an exact test. On the collinear
homothetic orbit with ratio `h` the hysteresis label is genuinely ill-defined; the `rho`-section is
unaffected, because `rho` is monotone along a homothetic orbit off the single apocentre instant, and
its crossings off the apocentre are transversal.

## 5. Grazing and non-simple switches: exact separate decisions

**Grazing.** A crossing at `T_out` with `rho'(T_out) = 0` is exactly a critical value: program
`grazing_is_exactly_a_critical_value` shows transversal and grazing are exhaustive and exclusive, so
grazing is exactly "`S` is a critical value of `rho` along the orbit". At a graze the implicit
function theorem fails and `tau` need not be continuous: nearby orbits may skip the crossing and exit
much later. `c1-a4` (read) supplies the scaling family `s_lam(q, v) = (lam q, lam^{-1/2} v)` with
`rho(s_lam x) = lam rho(x)`; at a tangency `lam < 1` stays inside and `lam > 1` exits, so the
tangency class has empty interior and **no open (interval) test is sound there**. The graze equality
is instead decided exactly by a1/a2, the multiquadratic sign characters
(`the_graze_equality_is_decided_by_the_multiquadratic_sign_characters`). So grazing receives an exact
decision and never a validated enclosure.

**Non-simple switches.** Decided by Proposition 5: `g_P' - h g_Q' != 0` is an exact test at the
switch instant, and failure is the degeneracy of Proposition 4, decidable by a1/a2.

**Count of the exceptions.** The grazing section values form the countable set `B` of Proposition 1;
on a compact time window they are finite; the non-simple switch instants of one orbit are likewise
finitely many on a compact window (zeros of the analytic function `g_P' - h g_Q'`). So the bad
events are countable in `S` and finite per compact window in time, and each is decided exactly.

## 6. A specific section, and the uniform derivative bound

**The section.** `Sigma_S = { rho = S }` with any `S > 0` outside the countable set `B` of
Proposition 1. This is specific (a single explicit function `rho = sqrt(I)`), label-free, and
transversal off `B`.

**Converse obstruction (why a uniform bound is not free).** For a *family* of orbits the bad sets
`B(y)` are countable individually but their union over `y` can be everything: if the map
`(t, y) -> rho(Phi(t, y))` has a fold, then every `S` in an interval is a critical value for some
`y`. This is the S2 leaf's D2 and it stands: a certificate for a **set** of starts needs a
transversality lower bound, not just the choice of `S`.

**Proposition 6 (uniform bound on a compact grazing-free family).** Let `K` be a compact family of
initial states, all with orbits crossing `Sigma_S` transversally (no orbit in `K` grazes `Sigma_S`).
Then `inf_{y in K, tau a crossing} |rho'(tau)| > 0`, and `tau` is analytic on `K` and Lipschitz
there.

*Proof.* By Proposition 3 the crossing time `tau(y)` is analytic in `y` near each transversal
crossing, so `tau` is continuous on `K`; `K` compact gives a compact set of crossing states
`{ (y, tau(y)) }`. The function `|rho'|` is continuous and strictly positive on that compact set, so
its infimum is attained and positive. The Lipschitz bound follows from `|dtau| = |grad rho . DPhi| /
|rho'| <= C / c` with `C` the max of `|grad rho . DPhi|` on the compact set. Program
`a_positive_floor_on_a_compact_family_is_attained` checks the scalar core.

**Quantitative form of the bound (the exact interface).** In Jacobi form `rho^2 = mu r^2 + M3 R^2`
with `R` the far-body coordinate, `rho' = (mu r . r' + M3 R . R') / rho`. At the section `|R| ~ S`,
so the inner term is `O(S1 |r'|)` against `M3 R (R-hat . R')`; the dominating term is the far-body
radial speed. With the far-body energy balance `(M3/2) v^2 = thr - u` (where `thr = (m1+m2)m3/|R|`
and `u = E_pair - E` is the inner-pair energy margin), a strict margin `thr - u >= delta > 0` gives

    v^2 >= 2 delta / M3  and hence  rho' >= c_0 sqrt(delta / M3)  on the family,

for a constant `c_0` set by the compactness constants. Program
`a_strict_energy_margin_is_a_strict_speed_floor` checks `v^2 = 2(thr-u)/M3 >= 2 delta/M3`.
Conversely `thr - u = 0` is exactly the graze `v = 0`: the far body's apocentre equals the section
radius.

**The open core.** Proposition 6 needs the family to be grazing-free, equivalently a uniform positive
margin `thr - u >= delta > 0` over the downstream launch family. Producing that uniform margin from
the admission data of node A / S1 is **not shown here**. It is the named `sorry`
`uniform_transversality_bound_for_the_family_of_launches` (S2's D2/D3, and `a-admission-r33`). The
interface is exact: the downstream leaves must supply a compact launch family and a uniform positive
`thr - u`; Proposition 6 then gives the uniform route. Without it, no single `S` is certified
grazing-free for the family, exactly as the S2 leaf concluded.

## 7. What is proved and what is open

**Proved (hand, plus the exact program cores):**

- Proposition 1: the repair. The continuous label-free section `rho = sqrt(I)` has countably many
  critical values; off them every crossing is transversal, with no jump crossings; (H-jump) is
  dispensed with.
- Proposition 2: the three-way dichotomy (finite transversal exit / compact tail / collision) for
  the `rho`-section, with no jump case.
- Proposition 3: the analytic exit map and derivative formula, with neither (H-lab) nor (H-simple)
  needed for the section.
- Propositions 4 and 5: (H-lab) and (H-simple) failure are exactly the collinear homothetic orbit
  with gap ratio `h`, and the condition is decidable over the rationals.
- Section 5: grazing is exactly a critical value, has no open certificate (c1-a4), and is decided
  exactly (a1/a2); non-simple switches are decided by `g_P' - h g_Q' != 0`.
- Proposition 6: the uniform transversality bound on a compact grazing-free family, with the explicit
  bound `rho' >= c_0 sqrt(delta/M3)`.

**Open, and named:**

- `uniform_transversality_bound_for_the_family_of_launches`: the uniform positive margin `thr - u >=
  delta` over the downstream launch family (S2 D2/D3). This is the only genuinely open step; it is
  not a proof of the lemma's quantitative half.
- Textbook `sorries`: analytic flow / section function, Painleve, analytic IFT, finitely many zeros
  of a nonzero analytic function (J-count), the a1/a2 exact test, and c1-a4. Each names a source; the
  unread ones say so.

**Parent consequence.** The lemma supplies node A / S2 with a continuous section and an analytic
exit map, so the unhandled-label objection of `s2-transversal-exit-section.md` (Claim A false under
label jumps) is repaired. It does **not** close node A or S2: the effective uniform transversality
(the margin over the family) remains open, so no rational start is decided and the parent
`what_is_left_is_open` is untouched. This is reported as `reduced`, not `proved`.

## 8. Chemlean results

Command:

    uv run chemlean three_bodies/leaves/b4-a-admission-effective-transversal-exit.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-a-admission-effective-transversal-exit.chem.py

Both report `20 theorems; resting 7 on sorry, 7 on assumptions` and print `done`. The 7 `sorries`
are exactly: `the_flow_and_section_function_are_real_analytic_off_collisions`,
`the_only_singularities_of_the_three_body_flow_are_collisions`, `the_analytic_implicit_function_theorem`,
`a_nonzero_analytic_function_has_finitely_many_zeros_on_a_compact_interval`,
`no_open_test_decides_a_grazing_crossing`,
`the_graze_equality_is_decided_by_the_multiquadratic_sign_characters`,
`uniform_transversality_bound_for_the_family_of_launches`. No float run is used.

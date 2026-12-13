# b4-m2-transfers-section-and-kink-repair: the section, the far set, and the B3 walk

Group `m2-transfers`. Residuals **m2-transfers-r11** ("section constant") and
**m2-transfers-r37** ("K3"). Program:
[b4-m2-transfers-section-and-kink-repair.chem.py](b4-m2-transfers-section-and-kink-repair.chem.py).
`uv run chemlean FILE` reports `ok (15 theorems; resting 15 on assumptions)`; `--sorries` lists
nothing (the 15 rest on `given` assumptions, not on `sorry`).

This leaf does two things the M2 transfer needs.

* **Part A.** It re-derives the *section* and the *far set* from the definitions of B4 and B5, and
  makes B4's `delta` explicit: `delta = min over ordered pairs (a,b) of m_a/(m_a+m_b)`, a mass
  ratio in `(0, 1/2]`. So `S = max(S1, 6 b0, 2 b0/delta)` is a finite number fixed by the masses
  and `W = -E` alone, with **no all-time gap floor**. It then proves the far-set facts and shows
  that every maximum of `Rmax` above `S` is a smooth turn, which closes K3's switch-kink exclusion
  in the M2 reading.
* **Part B.** It re-derives B3's four-phase walk with explicit `T_ax`, `T_spin`, `T* = max` and
  `S*`, and identifies the one non-state input to admission as the gap floor on the bounded window
  `[t_L, t_L + T*]`. The four-phase walk is a hand proof (B3's J7); the program checks its
  arithmetic.

**Status: proved-conditional, for Part A proved up to its hand geometry, Part B proved up to a
finite hand comparison.** Part A rests on the vector Jacobi identities and the triangle
inequalities between `R_k` and the gaps (hand proofs, sections 4 to 5); Part B rests on the
four-phase sign walk and its comparison lemmas (hand proof, section 7) and on the bounded-window
floor (the S2 interface, not proved here). No step is a `sorry`. Nothing here is strict-closed: no
second agent has checked it, and Part B's floor input is the open S2 obligation `NB`.

## 1. Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all) | **read in full**. Its sections 1 to 5 are re-derived here. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | **read in full**. Its section 3 (the far set) is re-derived with `delta`. |
| `c5-s2tail-B1-gap-bound-from-energy.md` (all) | **read in full**. Its `gmin <= b0` is reused and corrected in reading (section 6). |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` (all) | **read in full**. Its Theorem F, its constants and its phase walk are re-derived in Part B. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all) | **read in full**. Its join 3 (the kink, left to M2) is what section 5 closes. |
| `b4-s1-excursions-k3-turn-margin.md` (all) | **read in full**. It closes the same kink for group s1-excursions with `S1 = 8P/e`; section 5 here is the `delta` form that M2 (B4) uses. |
| `CORE-c5-s2tail.md`, sections 1, 2B, 6 | **read**. Names the kink, `NB`, and the S2 interface. |
| `B-NONH-AUDIT.md`, group 7 (`m2-transfers`) | **read**. Fixes the residual IDs r11, r37. |
| `the_end_state.chem.py` | **quoted only, not re-read** here; the return convention is taken as the B4/B5 leaves state it. |
| Note 107 | **not used**: the point of B4 and this leaf is that the gate is not needed. |
| Outside literature | **none** read or used. |

Joins that no program checks. Each is a hand proof in the sections named, not a quoted claim.

1. **J-Jacobi.** The Jacobi split and the radial identity `R^2 = Q.Q`, `R'^2 + R R'' = |Q'|^2 +
   Q.Q''` (sections 4, 7). Hand calculus, derived.
2. **J-triangle.** The distance from a point to a point of a segment is at most the larger of its
   distances to the ends, and the reverse triangle inequality `r_{k'i} >= r_{k'j} - r_ij`
   (section 4, Lemmas A and B). Hand, derived.
3. **J-flow.** With NOHIT the motion is analytic, so each `R_k` is smooth where positive and
   `Rmax`, `g`, `diam` are continuous (section 5). Standard.
4. **J-compare.** The four comparison lemmas of the phase walk: a rise bounded by rate, a fall
   `J <= -beta(t-t1)` over a height `<= rho0`, and a crossing monotone in each sign region
   (section 7). Hand, derived; this is B3's J7.
5. **J-floor.** Part B (and B3) take the gap floor on `[t_L, t_L + T*]` as hypothesis (NH). It is
   the S2 obligation `NB`, not proved here.

## 2. Setting and notation

`G = 1`. Masses `m_1, m_2, m_3 > 0`, energy `E = -W < 0`.

    Sigma = m1 m2 + m1 m3 + m2 m3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of m_a / (m_a + m_b).

For a pair `{i,j}` with third body `k`: `mu = m_i + m_j`, `q = x_j - x_i`, `r = r_ij = |q|`,
`c = (m_i x_i + m_j x_j)/mu`, `Q = x_k - c`, `R_k = |Q|`, `c_k = m_k mu`,
`u = E_pair(i,j) - E`. Here `R_ab` means the Jacobi distance of the third body of pair `{a,b}`, and

    Rmax(t) = max over the three pairs {a,b} of R_ab(t),   D(t) = the largest of the three gaps.

**Turn.** A time `t_n` with `Rmax(t_n) > S` that is a local maximum of `Rmax`. `S` is the section
of section 3. `R_n = Rmax(t_n)`. `Rmax` is continuous, not smooth (a max of three smooth
functions), so a turn needs no pair chosen in advance.

## 3. The section is finite from the data alone

**Lemma 3.1 (delta is a mass ratio).** `delta = min_{a<b} min(m_a, m_b)/(m_a + m_b)`, and
`0 < delta <= 1/2`.

Proof. For one ordered pair the ratio is `m_a/(m_a+m_b)`. Over the two orders of a fixed pair the
two ratios are `m_i/(m_i+m_j)` and `m_j/(m_i+m_j)`; both are positive and they sum to 1, so the
smaller of the two is at most `1/2`. The min over the three pairs of that smaller value is exactly
`min_{a<b} min(m_a,m_b)/(m_a+m_b)`, and it is positive because every mass is. Program:
`delta_is_a_mass_ratio_in_the_half_open_interval`. QED

**Lemma 3.2 (the section needs no floor).** With `b0 = Sigma/W`, `W > 0`, `Sigma > 0`, `delta > 0`:
`b0`, `6 b0` and `2 b0/delta` are finite positive numbers. So `S = max(S1, 6 b0, 2 b0/delta)` is a
finite positive number fixed by the data. None of `b0`, `6 b0`, `2 b0/delta` mentions the hit
distance `d`, so the section is finite **without any all-time gap floor**.

Proof. `W > 0` and `Sigma > 0` give `b0 = Sigma/W > 0` finite; `delta > 0` gives `2 b0/delta > 0`
finite. `S1` is the fixed section of `the_end_state`. Program:
`the_section_is_finite_from_the_data_alone`. QED

Remark. `delta` is the only place masses enter the section. For equal masses `delta = 1/2` and
`2 b0/delta = 4 b0`, so `S = max(S1, 6 b0)`; for very unequal masses `delta -> 0` and the
`2 b0/delta` term dominates. This is the explicit form the task asks for: B4's `delta` is the mass
ratio, not a gap quantity.

## 4. The far body at a turn

**Lemma 4.1 (radius at most diameter, (F4) of K3/B5).** For every pair `{a,b}` and its third body
`k`, `R_{ab} <= D`. Hence `Rmax <= D`.

Proof. `c` is a convex combination of `x_a, x_b`:
`x_k - c = (m_b/mu)(x_k - x_a) + (m_a/mu)(x_k - x_b)`. Taking norms and using
`m_a/mu + m_b/mu = 1`, `R_{ab} <= max(r_{ka}, r_{kb}) <= D`. Standard (J-triangle). QED

**Lemma 4.2 (the nearest gap is at most b0, (N) of B4 / B1).** At every time `gmin <= b0`.

Proof. `K >= 0` and `E = K - U = -W` give `U = W + K >= W`. Each term `m_a m_b/r_ab <= m_a m_b/gmin`,
so `W <= U <= Sigma/gmin`, hence `gmin <= Sigma/W = b0`. Program:
`the_nearest_gap_is_at_most_the_width_b0`. QED

**Lemma 4.3 (strict far body beyond S).** Suppose `Rmax > S >= 2 b0/delta`. Let `{i,j}` be a
nearest pair, `g = r_ij <= b0`, and `k'` the third body. Then
`R_{k'} >= D - b0` and `R_i, R_j <= b0 + (1 - delta) D`, and `R_{k'} > R_i, R_j`. So `Rmax = R_{k'}`,
realised by the third body of the **strictly** nearest pair.

Proof. By Lemma 4.1, `D >= Rmax > S >= 2 b0/delta`, so `D delta > 2 b0`, and `D > 2 b0 >= b0 >= g`.
Hence the largest gap `D` is `r_{k'i}` or `r_{k'j}`; say `r_{k'i} = D`. The reverse triangle
inequality gives `r_{k'j} >= r_{k'i} - r_ij = D - g >= D - b0 > 2 b0/delta - b0 >= b0 >= g`
(using `delta <= 1`). So both far gaps exceed `g`: `{i,j}` is the **unique** nearest pair.

*Lower bound for `k'`.* `Q_{k'} = (x_{k'} - x_i) - (m_j/mu) q`, so
`R_{k'} >= r_{k'i} - (m_j/mu) g >= r_{k'i} - g = D - g >= D - b0`.

*Upper bound for `i`.* `x_i - c_{jk'} = -q + (m_{k'}/(m_j+m_{k'}))(x_j - x_{k'})`, so
`R_i <= r + (m_{k'}/(m_j+m_{k'})) r_{jk'} <= b0 + (1 - delta) D`,
since `m_{k'}/(m_j+m_{k'}) = 1 - m_j/(m_j+m_{k'}) <= 1 - delta`. The same for `j`.

*Conclusion.* `D delta > 2 b0` gives `D - b0 > b0 + (1 - delta) D` (the difference is
`delta D - 2 b0 > 0`), so `R_{k'} > R_i, R_j`. Programs:
`a_turn_above_the_section_is_in_the_far_regime`,
`the_far_body_is_strict_when_delta_D_exceeds_two_b0`. QED

Both sibling leaves agree here: `b4-s1-excursions-k3-turn-margin` Lemma 5.1 gets the same strictness
with `S1 = 8P/e` and the cruder gap bound `r <= R/8`; the `delta` form above is what B4 needs
because it compares the far body's Jacobi distance to a pair member's.

## 5. The far set has no kinks (K3's switch-kink exclusion, closed)

**Lemma 5.1 (open far set, locally constant pair).** Let `F = {t : Rmax(t) > S}`. Then `F` is
open, and the nearest pair is locally constant on `F`. On each component (an open interval) one
pair `{i,j}` is fixed, `Rmax = R_{k'}` for its third body, and this equals a smooth (analytic)
function of `t`.

Proof. `Rmax` is continuous (J-flow), so `F = Rmax^{-1}(S, infinity)` is open. At `t in F`,
Lemma 4.3 gives a strict nearest pair, and gaps are continuous, so the strict inequalities persist
on a neighbourhood: the nearest pair is locally constant. On that neighbourhood `Rmax = R_{k'}`,
and `R_{k'} > 0` is smooth because the motion is analytic with no collision (J-flow). A locally
constant function on a connected open interval is constant. QED

**Lemma 5.2 (component endpoints sit at Rmax = S).** Let `(a,b)` be a component of `F`. If `a > 0`
then `Rmax(a) = S`; if `b < infinity` then `Rmax(b) = S`.

Proof. On `(a,b)` the pair is fixed (Lemma 5.1), so `Rmax = R_{k'}` is continuous. As `t -> a+`,
`Rmax(t) > S` gives `Rmax(a) >= S`. If `Rmax(a) > S` then `a in F`, and since `F` is open `a` is not
a left endpoint of a component — a contradiction. So `Rmax(a) = S`. The same at `b`. QED

**Lemma 5.3 (every relevant maximum is a smooth turn — the kink case is excluded).** Let
`s_1 < s_2` lie in the closure of one component of `F` (or `s_1 = 0` with `Rmax(0)` for the left
value). If the maximum of `Rmax` on `[s_1, s_2]` is larger than `max(Rmax(s_1), Rmax(s_2))` and
larger than `S`, it is attained at an interior time `t_0`, and at `t_0` the fixed pair of the
component has `R' = 0` and `R'' <= 0`. So `t_0` is a **smooth** turn of one pair.

Proof. The maximum is larger than both endpoint values, so it is attained at an interior point
`t_0 in (s_1, s_2)`. It is larger than `S`, so `t_0 in F`, and by Lemma 5.1 `Rmax = R_{k'}` for a
fixed pair on a neighbourhood of `t_0`, with `R_{k'}` smooth. An interior maximum of a smooth
function has `R' = 0` and `R'' <= 0`. QED

**Corollary (K3 join 3 closed).** A "kink" of `Rmax` is a time where the maximising body switches,
i.e. where two `R_k` are equal and both maximal. By Lemma 4.3 no such tie occurs at a time with
`Rmax > S`. So every local maximum of `Rmax` with value `> S` is a smooth local maximum of one
fixed pair, and K3's exclusion of the switch kink (its join 3, left to M2) is closed by
Lemma 5.3. This is the same fact proved for group s1-excursions by
`b4-s1-excursions-k3-turn-margin` section 5, in the `delta` form that B4 uses.

## 6. The floor question: B1 is an upper bound, not a floor

`gmin <= b0` (Lemma 4.2) bounds the smallest gap **above**, never below. It gives no positive
all-time floor: for any `f > 0`, choosing `W > Sigma/f` makes `b0 < f`, and `gmin <= b0` is
consistent with `gmin < f`. Program: `the_width_bound_is_an_upper_bound_not_a_floor`.

So a consumer that needs an independent positive all-time gap floor (not the bounded-window floor of
Part B) cannot read it off B1. It must come from the **tail decision**: the S2 obligation
`NB(d, S1)` (a `Pi_1` statement, equivalently the spin floor `|ell_P(t)| >= sigma_0 > 0` for all
time), which is the S2 core. This leaf uses only the section `S = max(S1, 6 b0, 2 b0/delta)`, which
needs no floor, and the bounded-window floor `(NH)` of Part B, which S2 must supply anyway.

## 7. Part B: the B3 constants and the four-phase walk

`t = 0` is the launch, `(NH)` is: every gap is `>= d` on `[0, T*]`. Put `d1 = (1 - theta/2) d`,
`d_adm = (1 - theta) d`, `kappa = m_i + m_j`, `eps_t` the pair energy per reduced mass,
`h_t = |q x u|`, `J = r r'`, and the parabola `P_t(r) = 2 eps_t r^2 + 2 kappa r - h_t^2`, so
`J^2 = P_t(r)` (B3 section 6.2, hand identity). The top is at the axis `a_t = kappa/(2|eps_t|)`,
`P_t(a_t) = kappa a_t - h_t^2`. Let `eps_min = (13/15) W/m_r` (binding), `rho0 = Sigma/W`,
`h_max = rho0 vm` (speed bound `vm` from J4 of B3), and

    G_theta = theta^2 d^2 eps_min,   gamma* = G_theta/2,   j* = sqrt(gamma*/2),
    beta = eps_min sigma/2,           sigma in (0,1] with kappa a_max sigma^2 <= gamma*/4,
    a_max = kappa/(2 eps_min),        b_t = (1+sigma) a_t.

**Lemma 7.1 (constants).** `gamma* > 0`, `j*^2 = theta^2 d^2 eps_min/4 > 0`, `beta > 0`. Program:
`the_spin_constants_are_consistent`.

**Lemma 7.2 (Part (A), the axis; B3 section 6.3).** Under `(NH)` on `[0, T_ax]`,
`a_0 >= (1 - theta/4) d`, with `T_ax = 2(X + Y)/c`, `c = eps_min theta/4`, `X = 2 rho0 vm`,
`Y = rho0 sqrt(c)`.

Proof. Suppose not: `kappa < 2|eps_0|(1 - theta/4) d`. By the drift of `eps_t` (B3 section 6.1,
`|eps_t'| <= tau_e`, both `O(S^-3)`), the same holds with `theta/4` replaced by `theta/8` for `t`
in the window, once `S` is large. With `r >= d` and `|q.T| <= tau`, `J' <= eps_t theta/4 + tau`, so
`J' <= -eps_min theta/8 = -c/2` once `tau <= eps_min theta/8`. With `w = r^2`, `w'' = 2 J' <= -c`,
so `w(t) <= w(0) + w'(0) t - c t^2/2`. Here `|w'(0)| <= X` and `w(0) = r(0)^2 <= rho0^2` (the pair
is nearest, `r <= b0 = rho0`, Lemma 4.2). At `t = T_ax = 2(X+Y)/c`,

    w(T_ax) <= rho0^2 + X T_ax - c T_ax^2/2 = rho0^2 - 2(X+Y)Y/c <= rho0^2 - 2Y^2/c = -rho0^2 < 0,

using `Y^2 = rho0^2 c`, i.e. `2Y^2/c = 2 rho0^2`. But `w = r^2 >= 0`, absurd. So the claim holds.
Program: `the_axis_time_makes_the_square_negative`. QED

**Lemma 7.3 (Part (S), the spin; B3 section 6.4).** Under `(NH)` on `[0, T_spin]`,
`P_0(d1) < gamma*`, with `T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta) + 1`.

Proof (the four-phase walk, B3's J7). Suppose `P_0(d1) >= gamma*`. By the drift of `P` (B3
section 6.4) `P_t(d1) >= 3 gamma*/4` on the window for `S` large; and `d1 <= a_t` by Lemma 7.2.
Three facts.

1. **Above the chord on `[d1, b_t]`.** `P_t` is a downward parabola, so
   `P_t >= min(P_t(d1), P_t(b_t))` on `[d1, b_t]`. `P_t(d1) >= 3 gamma*/4`, and
   `P_t(b_t) = P_t(a_t) - kappa a_t sigma^2 >= P_t(d1) - gamma*/4 >= gamma*/2`. So on `[d1, b_t]`,
   `|J| = sqrt(P_t) >= j*`, and with `r <= rho0`, `|r'| = |J|/r >= j*/rho0`.
2. **`J` falls beyond `b_t`.** For `r >= b_t = (1+sigma) a_t`: `kappa/r <= 2|eps_t|/(1+sigma)`, so
   `2 eps_t + kappa/r <= -2|eps_t| sigma/(1+sigma) <= -2 eps_min sigma/(1+sigma)`. With
   `|q.T| <= tau <= beta = eps_min sigma/2`, `J' <= eps_min sigma(3 - sigma)/(2(1+sigma)) <= -beta`
   for `sigma <= 1`.
3. **Crossings.** `J` vanishes only where `r > b_t` (fact 1, and `r >= d >= d1` by `(NH)`). At a
   zero, `J' <= -beta < 0`, so `J` crosses zero at most once, from `+` to `-`. While `J > 0`,
   `r - b_t` crosses zero upward (at `r = b_t`, `r' >= j*/rho0 > b_t' = (1+sigma)|a_t'|`, the
   choice of `S`); while `J < 0`, downward.

So the walk visits these phases in this order, each with a length bound:

* **P1** (`J > 0`, `r <= b_t`): `r' >= j*/rho0`, `r` rises within `[d, rho0]`, length `<= rho0^2/j*`.
* **P2** (`J > 0`, `r > b_t`): `J` falls at rate `>= beta` from at most `h_max`, length `<= h_max/beta`.
* **P3** (`J < 0`, `r > b_t`): `J <= -beta(t-t_1)`, so `r' <= -beta(t-t_1)/rho0`; `r` falls by at
  most `rho0`, length `<= sqrt(2 rho0^2/beta)`.
* **P4** (`J < 0`, `d1 <= r <= b_t`): `r' <= -j*/rho0`, length `<= rho0^2/j*`; it ends at `r = d1`
  with `r' < 0`, so `r < d1 < d` just after.

The order is forced by facts 2 and 3, and the phases cannot repeat (P2 to P1 excluded by fact 3,
P3 to P2 by fact 2, P4 to P3 by fact 3). So `T_spin = 2 rho0^2/j* + h_max/beta + rho0 sqrt(2/beta)`
(plus one for room) covers the whole walk, `(NH)` fails, and the claim holds. The walk can start in
any phase; this is a finite case analysis (J-compare). Program: `the_spin_time_is_positive_and_finite`.
QED

**Lemma 7.4 (`T*`, `S*`).** `T* = max(T_ax, T_spin)` is positive and finite; `S*` is the least
`S >= max(S1, 32 rho0)` with `S^3 >= 5 M T*^2`, `tau <= min(eps_min theta/8, beta)`, the drift
bounds of Lemmas 7.2 and 7.3, `j*/rho0 > (1+sigma) kappa tau_e/(2 eps_min^2)`, and the S1 drifts
below `G_theta/2`. Each is a power bound in `S`, so `S*` is finite. Program:
`the_window_time_is_the_larger_of_the_two`.

Both `T_ax` and `T_spin` are fixed by the data, `d` and `theta`; neither asks for history. This is
the identification the task asks for: **the only non-state input to admission is the gap floor
`(NH)` on the bounded window `[t_L, t_L + T*]`.** Every other row of admission is a condition on
the state (with B1 and B2), and the spin slack, the Case I axis row, the boundary axis row and
`H_{n+1}` are all consequences of that one floor (B3 Theorem F).

## 8. What this closes, and what it does not

**Closes.** K3's switch-kink exclusion in the M2 reading (Corollary, section 5): beyond the section
`S = max(S1, 6 b0, 2 b0/delta)` no maximum of `Rmax` sits on a change of the nearest pair, with
`delta` made explicit (Lemma 3.1). It supplies the finite section `S` from the data alone
(Lemma 3.2), the strict far body at a turn (Lemma 4.3), the far-set facts (Lemmas 5.1 and 5.2), and
the B3 constants `T_ax`, `T_spin`, `T*`, `S*` with the phase walk (section 7).

**Does not.** It does not prove the trichotomy `sup R_n < infinity` or kind O (that is B4's Lemma
B4, open). It does not prove the bounded-window floor `(NH)` (S2 obligation `NB`, open), nor the
all-time floor (`NB` / spin floor, open). It does not prove RETURN, H, or the pair identity ID. No
`R_n` bound is claimed.

## 9. Residual IDs

* **m2-transfers-r11** ("section constant"): the section is `S = max(S1, 6 b0, 2 b0/delta)` with
  `delta` the explicit mass ratio (Lemma 3.1) and finite from the data (Lemma 3.2). Covered.
* **m2-transfers-r37** ("K3"): the switch-kink exclusion beyond the section is proved (section 5),
  in the M2 pair-change reading. Covered.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m2-transfers-section-and-kink-repair.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-section-and-kink-repair.chem.py
```

Both report:

    three_bodies/leaves/b4-m2-transfers-section-and-kink-repair.chem.py: ok (15 theorems; resting 15 on assumptions)

No `sorry`; no false claim; the 15 rest on their `given` assumptions (the hypotheses the theorems
state), not on `sorry`. No float run is used: every number here is exact rational, or a symbolic
bound (the `Y`, `s` roots are carried by their defining squares `Y^2 = rho0^2 c`, `s^2 beta =
2 rho0^2`, so nothing rests on an inexact root). Full checks (ruff, pytest, `--sorries` on
`general_theorem.chem.py`) were not run: no file there changed.

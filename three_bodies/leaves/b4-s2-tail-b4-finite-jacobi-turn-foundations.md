# b4-s2-tail-b4-finite-jacobi-turn-foundations: the finite substrate of S2

Group s2-tail, residual ids **s2-tail-r13** (B1 far geometry), **-r14** (B2 turn
margin), **-r37** (turn-margin formula / m2 sandwich), **-r38** (K3), **-r63** (Jacobi
change map), **-r64** (hysteresis dwell).  Kind: textbook foundations, tractability 2/5.

Program: [b4-s2-tail-b4-finite-jacobi-turn-foundations.chem.py](b4-s2-tail-b4-finite-jacobi-turn-foundations.chem.py).
`uv run chemlean` reports `ok (28 theorems; resting 27 on assumptions)`; `--sorries`
lists none.  The "on assumptions" count is the `given(m_i, m_j, m_k > 0)` hypothesis of
every lemma, not a sorry.

**Status: proved, up to the hand joins listed in section 12.**  Every step of the
finite substrate is shown below, with the exact rational algebra checked by the
program.  This leaf converts B1, B2, B4, K3, `m2-turn-margin-formula`,
`s2-jacobi-change-map` and `s2-hysteresis-dwell-time` from conditional hand joins into
checkable lemmas **with one consistent radius and one consistent set of constants**:
the same masses, the same `b0`, the same section, the same `104/441`, everywhere.

## Sources, read or quoted

| Source | Status |
| --- | --- |
| `CONTINUE.md`, `LEAF_B.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | read in full |
| `CORE-c5-s2tail.md` | read in full |
| `c5-s2tail-B1-gap-bound-from-energy.md` | read in full |
| `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | read in full |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` | read in full |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` | read in full |
| `b4-s1-excursions-k3-turn-margin.md` | read in full |
| `m2-turn-margin-formula.md` | read in full |
| `s2-jacobi-change-map.md` | read in full |
| `s2-hysteresis-dwell-time.md` | read in full |
| `three_bodies/notes/107-b-handover-gate.md` | read in full; its facts are re-derived in section 11, not quoted |
| Outside literature | none read, none used.  Nothing here rests on a quoted-only source. |

## 0. Setting and notation

`G = 1` (put `G` back in every `B`).  Masses `m_1, m_2, m_3 > 0`, centre of mass at
rest.  Total mass `M = m_1 + m_2 + m_3`; for a pair `{i,j}` write `mu = m_i + m_j` and
`f = m_k mu / M` (the far-body coupling).  Energy `E = T - U = -W < 0`,
`Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3`, `b_0 = Sigma / W`.  For a nearest pair `{i,j}`
with far body `k`:

    q = x_j - x_i,   r = |q|,   n = m_i m_j / mu,
    Y = x_k - c_ij,  c_ij = (m_i x_i + m_j x_j)/mu,   R = |Y|,
    d_i = |x_k - x_i|,  d_j = |x_k - x_j|,   B_k = m_k mu,   u = E_pair(i,j) - E.

`gmin = g` is the least of the three gaps, `diam` the largest.  `NOHIT(d)`: every gap
is `>= d > 0` for all `t >= 0`, so the motion is analytic.

## 1. The one consistent radius: the three readings

Three definitions of the outer radius are in use: **Reading A** `R_A = |x_k - c_ij|`,
the far body to the pair centre; **Reading B** `R_B = diam`, the largest gap;
**Reading C** `R_C = |x_k - c_G|`, the far body to the total barycentre
`c_G = (m_i x_i + m_j x_j + m_k x_k)/M`.  B1 left Reading C open ("equivalent up to a
factor ... I did not do this").  It is in fact exact.

**Lemma 1.1 (C is a mass multiple of A).** `R_C = (mu/M) R_A`, where `mu = M - m_k`.
Proof.  `M(x_k - c_G) = M x_k - (m_i x_i + m_j x_j + m_k x_k) = (M - m_k) x_k -
(m_i x_i + m_j x_j) = mu x_k - mu c_ij = mu (x_k - c_ij)`.  Take lengths.
Program: `reading_C_is_a_mass_multiple_of_reading_A`.  ∎

**Lemma 1.2 (A and B are within the gap).** `R_A <= R_B <= R_A + r`.
Proof.  `c_ij` lies on the segment `[x_i, x_j]`, so `c_ij - x_i = (m_j/mu) q`.  Hence
`x_k - x_i = (x_k - c_ij) + (c_ij - x_i) = Y + (m_j/mu) q`, with `|(m_j/mu) q| <= r`;
likewise `x_k - x_j = Y - (m_i/mu) q`.  The reverse triangle inequality gives
`R_A - r <= d_i, d_j <= R_A + r`, and the distance from a point to a point of a segment
is at most the larger of its distances to the ends, so `R_A <= max(d_i, d_j) <= R_B`.
Also `R_B = max(r, d_i, d_j) <= R_A + r` (the term `r` is `<= R_A + r`).  ∎
Program: `the_far_gaps_are_reading_A_plus_a_pair_vector` checks the two vector
identities; the triangle step is the hand join **J-norm** (section 12).

**Corollary 1.3 (one radius).**  Suppose `{i,j}` is the nearest pair and `R_A > S >= b_0`.
Then `r = g <= b_0 <= S < R_A`, so `R_A <= R_B <= R_A + r < 2 R_A`, and
`R_C = (mu/M) R_A = R_A / rho` with `rho = M/mu = M/(M - m_k) <= M/(M - m_max)`.
So all three readings lie within the mass-only factor `max(2, rho)` of each other.  A
bound stated in one reading transfers to the others by a mass constant.  ∎

**Use.**  The leaves disagree on which reading of `R` they use (B1 flagged this).  With
Lemma 1.1 and 1.2 they may use any of the three: the section `S`, the width `b_0`, and
every margin below are the same up to `max(2, rho)`.  This is the "one consistent
radius" the group needed.

## 2. The constants: `b_0` versus the gate width

**Lemma 2.1 (`b_0` from energy alone).**  At every time `g <= b_0 = Sigma/W`.
Proof.  `E = T - U = -W` with `T >= 0` gives `U = T + W >= W`.  Each term of
`U = sum_{a<b} m_a m_b / r_ab` is at most `m_a m_b / g`, so `U <= Sigma / g`.  Hence
`W <= Sigma/g`.  ∎  Program: `the_nearest_gap_is_below_b0`.

**Definition (gate width).**  Note 107 uses `b = B/(W - A/d)` with `A = m_j m_k` (the
other pair), `B = m_i(m_j + m_k)`, and `d` the hit floor.  Globally `Sigma = A + B`,
`A = m_j m_k`, `B = m_i(m_j+m_k)`.

**Lemma 2.2 (`b` versus `b_0`, exact).**  `b <= b_0` if and only if `d >= b_0`.
Proof.  `b <= Sigma/W` `<=>` `B W <= Sigma (W - A/d)` (clear `W(W - A/d) > 0`) `<=>`
`(Sigma - B) W >= Sigma A/d` `<=>` `m_j m_k W >= Sigma m_j m_k /d` `<=>` `d >= Sigma/W`.
Program: `gate_width_below_b0_when_the_floor_exceeds_b0`,
`b0_below_gate_width_when_the_floor_is_below_b0`.  ∎

**Use.**  The S2 statement raises the section to `S = max(S_1, 6 b)` with `b` the gate
width.  Lemma 2.2 says this equals `max(S_1, 6 b_0)` exactly when `d >= b_0`; otherwise
the gate width is larger and the section must be raised to `6 b`, with `b` still given
by the same mass constants.  No mass factor is lost: the two widths are ordered by the
single comparison `d` vs `b_0`.

## 3. The Jacobi split: energy, angular momentum, the RR'' identity

**Lemma 3.1 (energy split).** `E = E_pair + (f/2)|Y'|^2 - m_k(m_i/d_i + m_j/d_j)`,
so `u = E_pair - E = m_k(m_i/d_i + m_j/d_j) - (f/2)|Y'|^2`.
Proof.  Standard Jacobi variables: the centre-of-mass kinetic energy splits as
`T = (n/2)|q'|^2 + (f/2)|Y'|^2` (the cross term vanishes because `c_ij` is the pair
centre), and the potential is unchanged.  `E_pair = (n/2)|q'|^2 - m_i m_j/|q|`.  Subtract.
Hand join **J-split-energy**.  ∎

**Lemma 3.2 (angular-momentum split).** `L = n q x q' + f Y x Y'`, and with
`L_p = n q x q'`, `h = |Y x Y'|`, one has `|L_p| <= |L| + f h`.
Proof.  `L = sum_a m_a x_a x v_a` in the centre frame.  Substituting the Jacobi
variables and collecting gives the two terms; the second equality is the triangle
inequality.  Hand join **J-split-L**.  ∎

**Lemma 3.3 (the RR'' identity).**  From `R^2 = Q.Q` (with `Q = Y`, `Q' = Y'`):
`R R' = Q.Q'` and `R'^2 + R R'' = |Q'|^2 + Q.Q''`.  At a turn `R' = 0`, `R'' <= 0`, so
`|Q'|^2 <= -Q.Q''`.
Proof.  Differentiate `Q.Q = R^2` twice.  Program:
`the_rr_double_prime_identity` checks the scalar rearrangement.  ∎

**Lemma 3.4 (the turn bound).**  Newton gives `Y'' = F_k / f` with
`F_k = -m_k[m_i (Y + a_j q)/d_i^3 + m_j (Y - a_i q)/d_j^3]`, `a_j = m_j/mu`,
`a_i = m_i/mu`.  Then `f R'' = f h^2/R^3 + Yhat.F_k`, and with `d_i, d_j >= R - r`,
`-Yhat.F_k <= B_k/(R - r)^2`.  At a turn `R'' <= 0`, so `f h^2/R^3 <= B_k/(R-r)^2`,
i.e. `(f/2)|Y'|^2 = f h^2/(2 R^2) <= B_k R/(2 (R - r)^2)`.
Proof.  Cauchy-Schwarz on each force term, `|Yhat.(Y + a_j q)| <= d_i`.  Hand join
**J-radial** (J1/J2 of B2, J1 of B4).  ∎

## 4. Local constancy of the strict innermost pair

**Lemma 4.1.**  Let `S_1 = 8 Sigma/W = 8 b_0`.  At every time with `R > S_1` the
nearest pair is strict, and it is locally constant; `R_max` is analytic where
`R_max > S_1`, and a local maximum of `R_max` above `S_1` is a smooth local maximum of
the fixed nearest pair (`R' = 0`, `R'' <= 0`).
Proof.  If `{i,j}` is nearest with `R > S_1`, then `r = g <= b_0 = S_1/8 < R/8`, so
`R - r >= 7R/8 > R/8 >= r`.  By the reverse triangle inequality the other two gaps
exceed `R - r > r`, so `{i,j}` is the strict nearest pair.  Both inequalities are
strict and the gaps are continuous, so they hold on a neighbourhood: the pair is
locally constant and `R_max` equals one smooth `R_ij` there.  ∎
Program: `beyond_the_section_the_pair_is_strict`.  This is the no-kink step that K3
left to M2 (K3 join 3; B5 section 3).

## 5. The two-sided turn sandwich (B2, K3, m2)

**Theorem 5.1 (sandwich).**  At a turn with `R >= S_1 = 8 b_0` (so `R >= 8 r`), for
every choice of nearest pair and far body,

    (2/21) c_k / R  <=  u  <=  c_k / (R - b_0),        c_k = B_k = m_k mu,

and more sharply `104 B_k / (441 R) <= u <= B_k/(R - b_0)`.  Along turns with
`R -> infinity`, `u R -> c_k`; the two-sided pinch is
`104 B_min/441 <= u_n R_n` and `u_n (R_n - b_0) <= B_max`.
Proof.  **Upper:** by Lemma 3.1, `u = Phi - T_out` with `T_out >= 0`,
`Phi = m_k(m_i/d_i + m_j/d_j) <= B_k/(R - b_0)` (Lemma 3.4's distance bounds).
**Lower:** `Phi >= B_k/(R + r) >= 8 B_k/(9 R)` (`R + r <= 9R/8`) and
`T_out <= B_k R/(2(R-r)^2) <= 32 B_k/(49 R)` (`R - r >= 7R/8`), so
`u >= (8/9 - 32/49) B_k/R = 104 B_k/(441 R)`.  The weaker `2/21` is the same
computation with `R >= 6 b_0`.  Program: `the_turn_margin_lower_bound`,
`the_energy_split_and_the_upper_turn_bound`, `the_two_margin_constants_agree`.  ∎

**Corollary 5.2 (common-margin and radius equivalence, K3 both directions).**
(a) A uniform diameter bound `diam <= D_max` on every safe prefix gives the common
margin `u >= u_* := 104 B_min/(441 D_max) > 0` at every turn.  (b) Conversely `u >=
u_*` at every turn gives `R_n <= P/e + B_max/u_*` and `diam <= P/e + B_max/u_* + P/e`.
Proof.  (a) `R_n <= diam <= D_max` and Theorem 5.1.  (b) the upper half of Theorem 5.1
with `r = g <= P/e`.  Program: `B4_turn_margin_bounds_the_radius`, `the_two_margin_constants_agree`.
∎

## 6. K3: both directions, with the no-kink case

Reproduce K3 (`r2-g4-ledger-K3`) from the Jacobi split, corrected to `R_max` turns:

**Claim A.** Let `S_1 = 8P/e`.  At every turn with `R >= S_1`, `u >= 104 B_k/(441 R)
>= 104 B_min/(441 R)`; with `R <= D_max`, `u >= 104 B_min/(441 D_max) = u_* > 0`.

**Claim B.** With RETURN (every excursion beyond `S_1` ends in a turn) and `u_n >= u_*`:
`R_n <= P/e + B_max/u_*`; then `R_max(t) <= S := max(S_1, R_max(0), P/e + B_max/u_*)`
and `diam(t) <= S + P/e`.

Both are Theorem 5.1 and Corollary 5.2.  **Caveat K3 needed:** its turn was a smooth
maximum of `R` for one fixed pair and its join 3 left a maximum on a change of pair to
M2; Lemma 4.1 removes that case beyond `S_1` (no kink), because the nearest pair is
strict and locally constant there.  The two directions are pointwise in time apart from
**J-kink** (Lemma 4.1) and RETURN.

## 7. B4's joins J1–J5

B4 extends the trichotomy to orbits with pair changes.  Its five joins, now supplied:
**J1** Jacobi equations and `R R''` — Lemma 3.4 (J1).  **J2** energy split — Lemma 3.1.
**J3** real analysis: a continuous `R_max` on `[s_1, s_2]` above both ends has an
interior maximum, a smooth turn — hand join **J-calc**.  **J4** "final departure" is
`R_max -> infinity` — hand join **J-def**, the reading of definitions.  **J5** the
geometry at a turn:

**Lemma 7.1 (J5).**  With `S = max(S_1, 6 b_0, 2 b_0/delta)`, `delta = min_a m_a/(m_a+m_b)`,
at a turn `Rmax > S` the far body `k` is the third body of the unique nearest pair
`{i,j}`, and `R_k > R_i, R_j` strictly.
Proof.  `R_k >= D - b_0` and `R_i <= b_0 + (1 - delta) D` from the triangle inequality;
`D delta > 2 b_0` gives `R_k > R_i`.  Program: `B4_far_body_has_the_largest_radius`.  ∎

Then `sup R_n < infinity` (kind B, common margin `(2/21) c_min/sup R_n`) or kind O
(`inf u_n = 0`, `u_n R_n` pinched) — the dichotomy of B4, with the constants of
section 5.

## 8. The two hypotheses `R >= 8 r` and `R >= 2 h^2/(G M)`

The m2 sandwich (`0.74 w <= u <= 1.01 w`, `w = B_k/R`) needs both.

**Lemma 8.1 (`R >= 8 r`).**  At a turn beyond `S_1 = 8 b_0`, `r = g <= b_0 = S_1/8 <= R/8`.
Proof.  Lemma 2.1.  Program: `beyond_the_section_the_pair_is_strict`.  ∎

**Lemma 8.2 (`R >= 2 h^2/(G M)`).**  Let `Lambda := |L| + max_P sqrt(2 m_r b_0 (c_k/5 + m_i m_j))`
(the explicit outer-angular-momentum bound of B2 step 5).  Then `f h <= Lambda`, so
`h <= Lambda/f`; hence at every turn with `R >= R_0 := 2 Lambda^2/(f^2 M)` one has
`R >= 2 h^2 / M`, and then `(f/2)|Y'|^2 = f h^2/(2R^2) <= B_k/(4R)`.
Proof.  Lemma 3.2: `f h = |L_outer| <= |L| + |L_p| <= Lambda`.  Then
`2 h^2 / M <= 2 Lambda^2/(f^2 M) = R_0 <= R`, and
`f h^2/(2R^2) <= f M/(4R) = B_k/(4R)`.  Program:
`the_two_hypotheses_hold_beyond_the_threshold`, `the_motion_term_under_the_spin_hypothesis`.  ∎

**Remark.**  Lemma 8.2 is a *threshold* statement, not a consequence of `R > S_1`: the
constant `h` is bounded by `Lambda/f`, and the threshold `R_0` depends only on the
masses, `W` and `|L|`.  Folding `R_0` into the section (`S = max(S_1, R_0, 6 b_0)`) is
harmless, and this is how `m2-turn-margin-formula` join 3 is to be read.  It is *not*
derivable from the radial equation alone, which only gives `h^2 <= M R^3/(R-r)^2`.

## 9. The Jacobi change isometry (two weighted forms)

**Lemma 9.1 (change of variables).**  From `(i,j;k)` to `(i,k;j)`, `(q', Y') = A (q, Y)`
with `a = m_j/kappa`, `b = m_i M/(kappa kappa')`, `c = m_k/kappa'`, `A = [[a,1],[b,-c]]`,
`kappa = m_i+m_j`, `kappa' = m_i+m_k`.  Then `det A = -1` (`m_i M + m_j m_k = kappa kappa'`),
so `A` is invertible with rational entries and `A^{-1}` is the same change with `j,k`
swapped.  Program: `jacobi_change_determinant_is_minus_one`.  ∎

**Lemma 9.2 (weighted form, isometry).**  With `W = diag(n,f)`, `W' = diag(n',f')`,
`n = m_i m_j/kappa`, `f = kappa m_k/M`, `n' = m_i m_k/kappa'`, `f' = kappa' m_j/M`:
`A^T W' A = W`, the three entries being `n' a^2 + f' b^2 = n`, `n' a - f' b c = 0`,
`n' + f' c^2 = f`.  Hence `n|q|^2 + f|Y|^2 = n'|q'|^2 + f'|Y'|^2`; the weighted norm is
carried exactly, so the map is an isometry of `(R^d)^2` with the form `W` onto the form
`W'` (operator norm 1 in the weighted norms).  Program:
`jacobi_change_weights_carry_the_metric`.  ∎

**Lemma 9.3 (Euclidean form).**  For the plain norm, the operator norm is the spectral
norm `sigma_1(A) = ((F^2 + sqrt(F^4 - 4))/2)^{1/2}`, `F^2 = 1 + a^2 + b^2 + c^2`.  Since
`a^2 + b^2 + c^2 <= 2` for all positive masses, `F^2 <= 3`, so
`sigma_1 <= phi = (1+sqrt 5)/2 = 1.6180...`, and the same bound holds for `A^{-1}`.
Program: `jacobi_change_frobenius_bound`.  ∎

**Use (two weighted forms).**  A transfer lemma states its widths either in the weighted
norm (no loss, Lemma 9.2) or in the Euclidean norm (loss `phi`, Lemma 9.3).  This is
exactly the "two weighted forms" `s2-jacobi-change-map` writes; the two form matrices
`W = diag(n,f)` and `W' = diag(n',f')` are the two weighted forms.

## 10. The global-minimum hysteresis dwell bound

Rule: the current pair `P` is abandoned at the first time `t` (at or after it was taken)
with `g_P(t) = h gmin(t)` (`h > 1`); the new pair is a minimizing pair.  `gmin` is the
**global** smallest gap.

**Lemma 10.1 (speed bound).**  With gaps `>= d` and `E = -W < 0`,
`|v_a - v_b|^2 <= 2U/mu_ab <= 2 Sigma/(d mu_min) = V^2`, `mu_min = min` pair reduced
mass.  Proof: Lagrange identity `(m_a+m_b)(m_a|u_a|^2 + m_b|u_b|^2) >= m_a m_b|u_a-u_b|^2`
per coordinate, so `T >= mu_ab|v_a-v_b|^2/2`, and `T < U <= Sigma/d`.  Program:
`hysteresis_speed_constant`.  ∎

**Lemma 10.2 (dwell).**  Consecutive changes `t_1 < t_2` satisfy `t_2 - t_1 >= tau_h =
(h-1) d/(2V)`.
Proof.  `f = g_Q - g_X` (`Q` the pair taken at `t_1`, `X` a minimizing pair at `t_2`) has
`f(t_1) <= 0`, `f(t_2) = (h-1) g_X(t_2) >= (h-1) d`, and `|f'| <= 2V` (Lemma 10.1 and
gaps are `C^1`, join **J-calc**).  Program:
`hysteresis_dwell_time_is_the_gap_change_over_twice_the_speed`.  ∎

**Corollary 10.3 (count / finiteness).**  In `[0,T]` at most `1 + T/tau_h = 1 + 2VT/((h-1)d)`
changes occur; on `[0, infinity)` the change times are locally finite.  Program:
`hysteresis_change_count_is_finite_on_compacts`.  ∎

**Lemma 10.4 (band part).**  At every change at `t_1 > 0`, `g_P = h g_Q` with `g_Q = gmin`
and the third gap `>= gmin`, so `max(g_P, g_Q) = h min(g_P, g_Q)` and the state lies on
the boundary of the closed band `max(r_ij, r_ik) <= h p` (`p = min(r_ij, r_ik)`) of note
107 for the shared body `i`.  (At `t = 0` only `g_P >= h g_Q` is known; require
`g_{P_0}(0) < h gmin(0)` to exclude a change at `0`.)
Proof.  Arithmetic of the `gmin` minimum.  ∎

## 11. Note-107 facts, re-derived

`A = m_j m_k`, `B = m_i(m_j+m_k)`, `m = m_j+m_k`, `n = A/m`, `f = B/M`, `p = min(r_ij,r_ik)`,
`l = r_jk`, `y = l/p`.  Band: `max(r_ij, r_ik) <= h p`.

**Lemma 11.1 (moment).**  With the centre of mass at `0`, `M I = m_i m_j r_ij^2 +
m_i m_k r_ik^2 + m_j m_k r_jk^2` (`I = sum m_a |x_a|^2`).  Program:
`the_moment_of_inertia_is_the_pair_sum`.  ∎

**Lemma 11.2 (shape bound on I).**  In the band, `r_ij, r_ik <= h p` and `r_jk = y p`
give `M I <= p^2 (A y^2 + B h^2)`.
Proof.  Lemma 11.1 and `m_i m_j h^2 p^2 + m_i m_k h^2 p^2 + m_j m_k y^2 p^2 =
p^2( m_i(m_j+m_k) h^2 + m_j m_k y^2 )`.  Program: `note107_shape_bound_moment`.  ∎

**Lemma 11.3 (potential bound).**  In the band, `U = m_i m_j/r_ij + m_i m_k/r_ik +
m_j m_k/r_jk <= (A/y + B)/p`.  Proof: the first two terms sum to `<= B/p`, the third is
`A/(y p)`.  Program: `note107_potential_bound`.  ∎

**Lemma 11.4 (`K` bound).**  `L^2 <= 2 T I` (Cauchy-Schwarz on the angular momentum) and
`W = U - T` give `K = 2 W M L^2 <= M I U^2`, since `4 T (U - T) = U^2 - (U - 2T)^2 <= U^2`.
With Lemmas 11.2–11.3: `K <= (A/y + B)^2 (A y^2 + B h^2)`.  Program:
`note107_amgm_gives_the_K_bound`.  ∎

**Lemma 11.5 (interval exclusion).**  Let `g(y) = (A/y + B)^2 (A y^2 + B h^2)`.  Then
`g'(y) = (A/y + B) · 2 A B (y^3 - h^2)/y^2`, so `sgn g' = sgn(y^3 - h^2)`.  For `h >= 1`
and `t > 1`, `g` is increasing on `[t, 1+h]`; so if `K > g(y)` at both `y = t` and
`y = 1+h`, then `K > g(y)` throughout `[t, 1+h]`, contradicting Lemma 11.4.  Hence no
band configuration has `y in [t, 1+h]`, and since `y <= 1+h` (triangle inequality),
`y < t`.  Program: `note107_band_threshold_derivative_sign`.  ∎

**Lemma 11.6 (binding E_jk).**  With `T_1 = n|q'|^2/2`, `T_2 = f|Y'|^2/2`, `E_jk = T_1 - A/l`:
the weighted Cauchy bound `L^2 <= 2(y T_1 + T_2)(n l^2/y + f|Y|^2)` and `I = n l^2 + f|Y|^2`
give `-W >= (1-y) E_jk + M L^2/(2 C p^2) - (A+B)/p`, `C = B h^2 + n(M z - m_i z^2)`,
`z = min(t, M/(2m_i))`.  The quadratic in `1/p` is minimized at `p = 2X/Y`, giving the
completion of squares `X/p^2 - Y/p >= -Y^2/(4X)`.  Hence with
`eta = 1 - (A+B)^2 C / K > 0`, `E_jk <= -eta W/(1-y) < -eta W` throughout the band.
Program: `note107_binding_completes_the_square`.  ∎

**Lemma 11.7 (gap bound G_0).**  `W l^2 - A l - B l y + M L^2 y^2/(2D) <= 0`,
`D = B h^2 + A t^2`, minimized in `y` gives `l <= A/(W(1 - B^2 D/K)) = G_0`, the
denominator positive by Lemma 11.5.  Program: `note107_diameter_bound_G0`.  ∎

The dwell statement uses only Lemma 10.4 (band membership, now re-derived from the shape
arithmetic) and Lemma 10.1 (the speed constant `V`); Lemmas 11.1–11.7 are the §1–§2
mechanism the S2 core cites, now re-derived rather than quoted.

## 12. Joins, sorries, status, residual ids

**Joins made by reading (no program checks them; each is standard and proved above):**
J-norm (reverse triangle in Lemmas 1.2, 4.1), J-split-energy, J-split-L (Lemma 3.1, 3.2),
J-radial (Lemma 3.4, J1/J2), J-calc (mean value / intermediate value / differentiability
implies Lipschitz, interior maximum of a `C^2` function is a turn; Lemmas 10.2, 7.1 J3),
J-def (reading of NOHIT, turn, excursion, final departure, B4 J4), and the Jacobi-variable
construction itself.  **No `sorry`.**  No open reduction, no missing case, no float used
in a claim.

**Residual ids covered:** s2-tail-r13 (B1 far geometry; sections 1, 2, 4 — including the
open Reading C), s2-tail-r14 (B2 turn margin; section 5), s2-tail-r37 (turn-margin
formula / m2 sandwich; sections 5, 8), s2-tail-r38 (K3 both directions and the no-kink
case; section 6), s2-tail-r63 (Jacobi change map, two weighted forms; section 9),
s2-tail-r64 (hysteresis dwell and band; section 10).  Section 11 re-derives the note-107
facts.

**What this leaf does not do.**  It does not prove `NB(d, S_1)`, `Q_II`, `ID`, RETURN or
H: those stay with the core.  It shows that the finite substrate those rest on is sound
and uses one radius and one set of constants.  In the strict rule a node closes only if a
second agent checks it and no join remains; the joins above are listed, so this leaf is
**proved but not strict-closed**.

## 13. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-finite-jacobi-turn-foundations.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-finite-jacobi-turn-foundations.chem.py
```

Result: `ok (28 theorems; resting 27 on assumptions)` and no sorries (the "assumptions"
are the `m_i, m_j, m_k > 0` hypothesis).  No float run is used.  No other file was
edited, and nothing was committed.

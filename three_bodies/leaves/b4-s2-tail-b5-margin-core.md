# b4-s2-tail-b5-margin-core: the margin core of S2 and M2, proved

Group **s2-tail** (S2 compact encounters and infinite tails). Covers the inventory residual
**s2-tail-r17** (B5 margin core) of `B-NONH-AUDIT.md` node-S2. Kind: **reduction** (a theorem,
with the obligation it names left open).
Program: [`b4-s2-tail-b5-margin-core.chem.py`](b4-s2-tail-b5-margin-core.chem.py)
(`uv run chemlean` and `--sorries`; exact results in section 10).

**Status: proved-conditional, strict_closed = false.** The three claims of the lemma are **proved**,
every step shown: the arithmetic and order logic of each step is checked by the program (14
theorems, **no `sorry`**, ruff clean); the three real-analysis steps the program cannot check are
proved **by hand here**, in full, in sections 2 to 4 (the far-set topology J1, the Jacobi radial
equation and the turn bound J2, the interior-maximum calculus J3). The file rests on those three
hand joins and on **two reading joins** (J4, the definitions; J5, the code against the theorem), so
it is conditional,
not closed. It also **corrects** the task statement (and clarifies B5's section 7): the equivalence
`MG <=> BR` needs **no** NFD; only the diameter half does, and the orbit-dependent `L` must be chosen
**strictly** above `max(S, liminf rho)` (section 6).

The honest residual is the **precise obstruction** of section 8: the margin part of S2 and M2 is
*the same statement* as the bounded half of the dichotomy (`Sigma < infinity` = `Q_II` =
statement P), so no far-turn-local proof of a margin exists and closing this node needs the open
core. That is why the inventory calls it a reduction. **No second-agent sound check has been run.**
No node closes. No theorem is weakened, no bound widened, no case dropped, no refutation is used
as closure.

## Sources, read or quoted

| Source | Status |
| --- | --- |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all, sections 1 to 9) | **read in full.** The far-set lemmas 3.1-3.3, Theorem 4.1, Corollary 5.1, section 7. |
| `c5-s2tail-B4-trichotomy-with-pair-changes.md` (all, sections 1 to 9) | **read in full.** The `Rmax` turn, (N), (U), (L), the trichotomy, joins J1-J5, section 3. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all, sections 1 to 6) | **read in full.** Its sections 1 to 4 are reused; program not re-run. |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read in full.** Theorem T, (U), (L), section 8 outer identity. |
| `b4-s2-tail-b4-finite-jacobi-turn-foundations.md` (all, sections 0 to 13) | **read in full.** The one radius, `b_0`, the Jacobi split, the sandwich `104/441`. |
| `b4-s2-tail-b4-finite-turn-margin-no-carry.md` (all) | **read in full.** The state-function form and the consumer rewrite. |
| `b4-s2-tail-spin-floor-all-time.md` (all) | **read in full.** The recipient of NB; the interface of section 9. |
| `b4-x-integration-fix-s1-s2-drift.md` (all, sections 1 to 8) | **read in full.** The S1-feed proviso (`s1_turn_margin_feed_open`, the join `J-INT`) and its owner. |
| `three_bodies/leaves/B-NONH-AUDIT.md` (node-S2 index r13-r17, §4) | **read in full.** Defines r17. |
| `CORE-c5-s2tail.md` (all) | **read in full.** Section 2B B4/B5 verdicts, section 3 item 6, section 5 P. |
| `LEAF_B.md` (S2/M2 rows), `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | **read.** |
| GMPS 2207.14351, Zhao, Fejoz, Herman, Moeckel | **quoted only, not read.** Nothing here rests on them. |

### Joins that no program checks

The algebra of every step is checked exactly in the program. The rest are the joins below. J1, J2,
J3 are **proved in full in this file** (sections 2 to 4); J4 and J5 are reading.

1. **J1. Far-set topology.** Continuity of the gaps and `R`; the strict inequalities of Lemma 2.1
   hold on a neighbourhood, so `F` is open and the nearest pair is locally constant; a bounded
   component's end has `R = S`. Hand, **proved in section 2**.
2. **J2. The Jacobi radial equation and the turn bound.** `f R'' = f h^2/R^3 + Yhat.F_k`, the
   Jacobi split `E = E_pair + (f/2)|Y'|^2 - Phi`, and at a turn
   `(f/2)|Y'|^2 <= B R/(2(R-r)^2)`. Hand, **proved in section 3**.
3. **J3. Turn calculus.** An interior maximum of a `C^2` function has `R' = 0`, `R'' <= 0`; under
   no hit the flow is analytic, so `R` for a fixed pair is `C^2` where `R > 0`. Hand, **proved in
   section 4**.
4. **J4. Definitions (reading).** `NOHIT(d)`, `NFD` (`liminf diam < infinity`), the far set, the
   turn, and `Rmax = R` of the nearest pair beyond `S` (B4 section 3; needs `S >= 2 b_0/delta`).
   Read from `the_end_state`, K3 and B4 section 3.
5. **J5. Code against the theorem (reading).** The program checks numbers; that its symbols are
   the quantities of section 1 is read. Not a `sorry`, but a reading join (as `J-instantiate` in
   `b4-x-integration-fix-s1-s2-drift`).

## 1. Setting and definitions

`G = 1`. Masses `m_1, m_2, m_3 > 0`, exact rational start. `E = T - U = -W < 0`; write
`e := W`. Fixed hit distance `d`. **`NOHIT(d)`:** every gap is `>= d > 0` for all `t >= 0`, so the
motion is analytic and global. **`NFD` (no final departure):**
`liminf_{t -> infinity} diam(t) < infinity`, `diam` the largest gap.

    P = m_1 m_2 + m_1 m_3 + m_2 m_3,   b_0 = P/W,   S_1 = 8 P/e,   e = W,
    S >= max(S_1, 6 b_0, 2 b_0/delta),   delta = min over ordered pairs m_a/(m_a+m_b) in (0, 1/2].

For a nearest pair `{i,j}` with far body `k`:

    q = x_j - x_i,  r = |q|,  Y = x_k - cm_{ij},  R = |Y|,  B = B_k = m_k (m_i + m_j),
    d_i = |x_k - x_i|,  d_j = |x_k - x_j|,  u = E_pair(i,j) - E.

`B_min <= B <= B_max` over the three far-body choices. Nothing below assumes the pair is fixed.

**Far time:** a time `t` where some nearest pair `{i,j}` has `R(t) > S`. **Far turn:** a far time
with `R' = 0` and `R'' <= 0` for that fixed pair. `R_n`, `u_n` are the values there.
`Sigma := sup_n R_n < infinity` is **BR (kind B)**; `Sigma = infinity` is **kind O**. (When there are
no far turns the sup is read as `S`, as in B5, so `BR` holds; `MG` is then vacuous.) **MG (the
margin):** some `u* > 0` with `u_n >= u*` at every far turn. `rho(t) :=` the `R` of a nearest pair
at `t`; `g` is the smallest gap.

The task's turn is a local maximum of `Rmax = max_k R_k`. Beyond `S` the two agree: B4 section 3
shows the far body of `Rmax` is the third body of the unique nearest pair, so `Rmax = R` for that
pair and `R` is the quantity above; that uses `S >= 2 b_0/delta`. Its arithmetic is checked
(`the_far_body_has_the_largest_radius`): with `D` the largest gap, `R_k' >= D - b_0`,
`R_i <= b_0 + (1 - delta) D`, and `D delta > 2 b_0` (from `D > S >= 2 b_0/delta`), so `R_k' > R_i`.

Two elementary facts used throughout. **(`N`)** `g <= b_0` at every time: `U = W + T >= W` and
`U <= P/g`, so `g e <= P`. **(`F4`)** `R <= diam`: `cm_{ij}` lies on `[x_i, x_j]`, so
`R <= max(d_i, d_j) <= diam`.

## 2. J1: the far set has no kinks (proved)

Gaps are `|x_a - x_b|`, continuous functions of `t`; `R = |x_k - cm_{ij}|` is continuous, and on
`NOHIT(d)` the flow is analytic, so all are analytic.

**Lemma 2.1 (B5 3.1).** At a far time the nearest pair is strict, and it stays strict nearby.

*Proof.* Let `{i,j}` be a nearest pair with `R > S >= S_1 = 8P/e`. By `(N)`, `r = g <= P/e =
S_1/8 <= R/8`, so `R >= 8r`. The pair centre `c = cm_{ij}` is on `[x_i, x_j]`, so
`x_k - x_i = Y + (m_j/(m_i+m_j)) q` with `|(m_j/(m_i+m_j)) q| <= r`; the reverse triangle
inequality gives `d_i, d_j >= R - r >= 7R/8 > r`. So the other two gaps strictly exceed `r`: the
nearest pair is strict. Both inequalities are strict and all gaps are continuous, so they hold on
a neighbourhood of `t`: the same pair is the strict nearest pair there. Program:
`a_far_time_has_a_strict_nearest_pair`. ∎

**Corollary 2.2.** `F = {t : some nearest pair has R > S}` is open, and the nearest pair is locally
constant on `F`, hence constant on each component (an interval).

*Proof.* At `t in F` pick the nearest pair `{i,j}`, `R > S`. Lemma 2.1 gives a neighbourhood where
`{i,j}` is the strict nearest pair and `R > S` still holds (continuity), so the neighbourhood is in
`F` and the pair is the same. ∎

**Lemma 2.3 (B5 3.2).** If a component `(a, b)` of `F` has `a > 0`, then `R(a) = S`; likewise
`b < infinity`.

*Proof.* At `a` the pair `p` of the component is still a weakly nearest pair with `R_p(a) >= S`, by
continuity. If `R_p(a) > S`, Lemma 2.1 applies at `a`, so `a` is in `F` and the component extends
to the left, contradicting that `a` is an end. So `R_p(a) = S`. ∎

**Conclusion (J1).** `F` is open with the pair locally constant (Corollary 2.2), so on a component
`R` is a single analytic function of one fixed pair, and a bounded component's ends satisfy
`R = S` (Lemma 2.3).

## 3. J2: the Jacobi radial equation and the turn bound (proved)

Write `M = m_1 + m_2 + m_3`, `mu = m_i + m_j`, `n = m_i m_j/mu`, `f = m_k mu/M`, `B = m_k mu`.

**Lemma 3.1 (energy split).** In the pair-centre frame,
`E = E_pair + (f/2)|Y'|^2 - m_k(m_i/d_i + m_j/d_j)`, so with
`Phi := m_k(m_i/d_i + m_j/d_j)` and `K := (f/2)|Y'|^2`,

    u = E_pair - E = Phi - K.                                            (U)

*Proof.* The centre-of-mass kinetic energy splits as `T = (n/2)|q'|^2 + (f/2)|Y'|^2` (the cross
term vanishes because `c = cm_{ij}` is the pair centre) and the potential is unchanged;
`E_pair = (n/2)|q'|^2 - m_i m_j/r`. Subtract. ∎

**Lemma 3.2 (the radial equation at a turn).** `Y'' = F_k/f`, where `F_k` is the force on `k`,
`F_k = -m_k[m_i (Y + a_j q)/d_i^3 + m_j (Y - a_i q)/d_j^3]`, `a_j = m_j/mu`, `a_i = m_i/mu`. From
`R^2 = Y.Y`, differentiating twice, `R R' = Y.Y'` and `R'^2 + R R'' = |Y'|^2 + Y.Y''`. At a turn
`R' = 0`, so `Y'` is perpendicular to `Y`, `h := |Y x Y'| = R|Y'|`, and

    R'' = h^2/R^3 + Yhat.Y'' ,   so   f R'' = f h^2/R^3 + Yhat.F_k.       (R)

*Proof.* `c'' = -F_k/mu` (the pair is isolated from `k` in its own motion), so
`Y'' = x_k'' - c'' = F_k/m_k + F_k/mu = F_k(1/m_k + 1/mu) = F_k/f`. The scalar identities are the
two derivatives of `Y.Y = R^2`, with `|Y'|^2 = |Y x Y'|^2/R^2 = h^2/R^2` at `R' = 0`. ∎

**Lemma 3.3 (the turn bound).** With `d_i, d_j >= R - r`,
`-Yhat.F_k <= B/(R - r)^2`. At a turn `R'' <= 0`, so `f h^2/R^3 <= B/(R - r)^2`, i.e.

    K = (f/2)|Y'|^2 = f h^2/(2 R^2) <= B R / (2 (R - r)^2).               (K)

*Proof.* `|Yhat.(Y + a_j q)| <= d_i` (both `Y + a_j q = x_k - x_i` and `Yhat` are unit-scaled:
`Yhat.Y = R`, `|Yhat.a_j q| <= |a_j q| <= r`, and `|Y + a_j q| = d_i`), so by Cauchy-Schwarz each
term of `-Yhat.F_k` is at most `m_k m_i/d_i^2 <= m_k m_i/(R-r)^2`, and the same for `j`; summing,
`-Yhat.F_k <= m_k mu/(R-r)^2 = B/(R-r)^2`. Then `f h^2/R^3 <= B/(R-r)^2` from (R) with
`R'' <= 0`, and `K = f h^2/(2R^2)`. ∎

## 4. J3: the turn calculus (proved)

**Lemma 4.1.** Let `s_1 < s_2` lie in one component of `F` or be its ends (with `R(0)` at `t = 0`
if the component starts there). If the maximum of `R` on `[s_1, s_2]` is larger than
`max(R(s_1), R(s_2))`, it is attained at an interior time, which is a far turn.

*Proof.* On the compact `[s_1, s_2]` the continuous `R` attains a maximum (extreme value theorem);
it exceeds both ends, so it is at an interior point `t*`. By Corollary 2.2, `R` is that one fixed
pair's analytic function on the component, and `R(t*) > S` so `t*` is a far time. An interior
maximum of a `C^2` function has `R'(t*) = 0` and `R''(t*) <= 0` (second-derivative test). So `t*`
is a far turn. ∎

## 5. Claim (i): no kink beyond `S_1`

**Claim (i).** On the far set `F` the nearest pair is strict and locally constant on each
component, and an interior maximum of `R` on a component is a far turn; hence no maximum of `R`
sits on a change of the nearest pair.

*Proof.* Corollary 2.2 gives openness and local constancy; Lemma 4.1 makes every interior maximum
a far turn. A change of the nearest pair happens only at a time where two gaps are equal, which is
not in the interior of `F` (there the pair is strict and locally constant), so it is at a component
boundary, never at an interior maximum. This closes the kink case K3 (join 3) left to M2, for
`R > S_1`. No pair label or history appears. ∎

## 6. Claim (ii): the equivalence

**Claim A (a diameter bound gives a margin; K3 section 3, B5 4.1(a)).** At a far turn
(`r <= b_0 <= R/8`), `Phi >= m_k(m_i/d_i + m_j/d_j) >= 8B/(9R)` (since `d_i, d_j <= R + r <= 9R/8`)
and `K <= B R/(2(R-r)^2) <= 32B/(49R)` (Lemma 3.3, `R - r >= 7R/8`). Hence by (U)

    u = Phi - K >= (8/9 - 32/49) B/R = (104/441) B/R >= (104/441) B_min/R.

Program: `the_sharp_far_turn_edge_is_104_over_441`,
`the_lower_bound_from_the_potential_and_kinetic_edges`,
`the_two_margin_constants_agree` (the weaker `2/21 = 42/441 <= 104/441` is below the sharp
constant). With `R_n <= Sigma`, `u_n >= u* := 104 B_min/(441 Sigma) > 0`. Program:
`a_bound_on_turn_radii_gives_a_common_margin`.

**Claim B (a margin gives a radius bound; K3 section 4, B5 4.1(b)).** At a turn
`u = Phi - K <= Phi <= B/(R - r)` (drop `K >= 0`, use `d_i, d_j >= R - r`). With `u_n >= u* > 0`,
`R_n - r_n <= B_max/u*`, and `r_n = g <= P/e`, so `R_n <= P/e + B_max/u*`: `Sigma < infinity`.
Program: `a_common_margin_gives_a_bound_on_turn_radii`.

**Corollary 6.1 (the equivalence, with no NFD).** At every far turn, whatever the nearest pair and
however often it changed,

    (104/441) B_min/R_n <= u_n <= B_max/(R_n - r_n),   and   u_n > 0,      (P)

so `MG <=> Sigma < infinity`. Program:
`the_turn_margin_is_pinched_between_two_over_R_laws` (both edges and `u > 0`). **Neither direction
uses NFD**, and neither uses a gate, a switch time or a pair label.

**Claim C (the diameter; B5 4.1(c)).** `rho <= diam <= rho + g` with `g <= P/e` (program:
`the_nearest_pair_radius_and_the_diameter_differ_by_at_most_the_gap`), so `diam` is bounded exactly
when `rho` is.

*[Only if.]* A diameter bound bounds every `R_n`, so `Sigma < infinity`. (No NFD.)

*[If.]* Assume `NFD` and `Sigma < infinity`. Let `L_0 := liminf rho < infinity` (`rho <= diam`).
**Choose `L` STRICTLY above `max(S, L_0)`.** Then `liminf rho = L_0 < L`, so there are arbitrarily
large times with `rho < L`; and `L > S`. Suppose `sup_t rho = infinity`. Pick `T` with
`rho(T) > max(Sigma, L, R(0))`. The time `T` is far (as `rho(T) > L > S`), in a component `C` of
`F`. Let `s_1` be the left end of `C`: `R(s_1) = S` if `s_1 > 0` (Lemma 2.3) or `s_1 = 0`,
`R(s_1) = R(0)`; in both cases `R(s_1) <= max(L, R(0)) < rho(T)`. Choose `s_2 > T`: if `C` has a
right end, let `s_2` be it, `R(s_2) = S <= L < rho(T)`; if `C` is unbounded it contains every time
after `T`, so (as `rho < L` at arbitrarily large times) it contains `s_2 > T` with
`rho(s_2) < L < rho(T)`, and there `R(s_2) = rho(s_2) < L`. So the maximum of `R` on `[s_1, s_2]`
exceeds both ends and, by Lemma 4.1, is a far turn with `R_n >= rho(T) > Sigma`, contradicting
`Sigma = sup_n R_n`. Hence `sup_t rho <= max(Sigma, R(0), max(S, L_0))` (take `L` down to
`max(S, L_0)`), and

    diam(t) <= max(S, R(0), Sigma, L_0) + P/e   for all t,   L_0 = liminf rho.

Program: `an_interior_maximum_is_a_far_turn_above_the_turn_bound` (the order logic). The proof does
not need `F` to have finitely many components.

**Theorem 6.2 (claim ii).** Under `E < 0`, `NOHIT(d)`:

    MG  <=>  Sigma = BR < infinity;      and, if NFD holds,   <=>  sup_t diam(t) < infinity.

*Proof.* Corollary 6.1 gives the first equivalence (no NFD). Claim C gives the second (NFD), with
`diam <= max(S, R(0), Sigma, L_0) + P/e`. Holds for frozen pairs and for pair changes alike, because
(P) and Lemmas 2.1 to 4.1 are pointwise in the nearest pair. ∎

**The equivalence needs `NFD` for the diameter, and the bound needs `L_0`.** Drop `NFD`: a final
departure has `s`-large `rho -> infinity` with no far turn, so `MG` (and `BR`) can hold while `diam`
is unbounded — the third equivalence fails, the first does not. Keep `NFD`: a monotone rise of `R`
to a finite limit `L` with **no turn** has `sup rho = L`, while the constants give only
`max(S, R(0), Sigma)`; there is no bound in the constants alone. Program:
`a_monotone_rise_to_a_finite_limit_needs_the_orbit_L`. **This is the honest residual of claim
(ii).** (Correction to B5: it wrote `L >= S`; the argument needs `L > S` strictly, else an unbounded
component has `R > S` everywhere and no time with `rho <= L`.)

## 7. Claim (iii): the kind-O pinch

**Corollary 7.1 (B5 5.1, no NFD needed).** Under `E < 0`, `NOHIT(d)` and `Sigma = infinity`: there
are infinitely many far turns with `R_n -> infinity` along them, and along them

    104 B_min/441  <=  u_n R_n,    and    limsup u_n R_n <= B_max.

*Proof.* `Sigma = sup_n R_n = infinity` says the turn radii are unbounded above, so the far turns are
infinite and there is a sequence of them with `R_n -> infinity` along it. This needs no NFD: `Sigma`
is defined by the turns themselves. At every far turn (P) of Corollary 6.1 (which also needs no NFD)
gives `u_n R_n >= 104 B_min/441`, and `u_n (R_n - r_n) <= B_max` with `r_n <= P/e` gives
`u_n R_n = u_n(R_n - r_n) + u_n r_n <= B_max + (B_max/w_n)(P/e)` with `w_n = R_n - r_n -> infinity`
(since `R_n -> infinity` and `r_n <= P/e`), so `limsup u_n R_n <= B_max`. Program:
`kind_o_pinches_u_times_R` (the exact inequality `u_n R_n <= B_max + B_max (P/e)/w_n`). ∎

So `u_n = Theta(1/R_n)`, pinched between `104 B_min/(441 R_n)` and `B_max/(R_n - r_n)`, with
constants independent of the pair and of how often it changed.

## 8. The precise obstruction (the no-go)

**Theorem 8.1 (the margin is exactly the boundedness question).** Under `E < 0` and `NOHIT(d)`,
over the far turns of any one orbit: `MG <=> BR`. Quantitatively `u* = 104 B_min/(441 Sigma)` is a
common margin (so the largest common margin is at least this, and is a function of `Sigma` alone),
and at every far turn `u_n R_n` lies in the window

    104 B_min/441  <=  u_n R_n  <=  B_max + B_max (P/e)/(R_n - r_n),

so `u_n = Theta(1/R_n)` and the margin is `Theta(1/Sigma)`. In kind O, `R_n -> infinity` along far
turns and `u_n -> 0`, so **no positive uniform margin exists**; in kind B the margin exists but its
value is `Theta(1/Sigma)`. Hence the margin is **not a far-turn-local quantity**: a candidate `u*`
is a function of `Sigma` alone, and `Sigma` is not read off the local turn data `(R_n, r_n, B_k)`.

*Proof.* `MG <=> BR` is Corollary 6.1 (with the constants of Claims A and B). The window is (P) with
`r_n <= P/e`. Along turns with `R_n -> infinity`, `u_n <= B_max/(R_n - r_n) -> 0` and
`u_n R_n -> [104 B_min/441, B_max]`. Program: `the_no_go_no_margin_separates_kind_b_from_kind_o`
(the two-sided window and the monotonicity of the upper edge in `R_n`). ∎

**Consequence.** The margin part of S2 and M2 is exactly `Sigma < infinity` for the given start. To
return the explicit `u* = 104 B_min/(441 Sigma)` one must already know `Sigma`; and `Sigma < infinity`
is the bounded half of the trichotomy. In the frozen Case II it is exactly `Q_II` of
`r2-g3-s2-caseII-restated-trichotomy` section 7, i.e. **statement P** of `CORE-c5-s2tail` section 5,
open for rational starts. Claim 6.2 says the margin cannot be used to prove boundedness: it is
equivalent to it. This is the precise obstruction, and it is why `B-NONH-AUDIT.md` classifies the
node as a reduction. `per_switch_loss_c` and the switch hypothesis `(Sw)` are **retired** as inputs
to this margin (B4, B5): the margin is read off the far turn, and a switch is not an event the turn
sees.

## 9. The interface left of S2 (stated, not claimed here)

The three items below are **not** steps of the three claims; they are the interface, named so the
parent can see what is left. None is a `sorry` of this lemma.

1. **`NB(d, S_1)`** (open). For all `t >= 0`, every gap `>= d` and `R <= S_1`. A `Pi_1` statement;
   a failure is a finite witness. Case (b) of S2, the infinite compact tail with no turn; **not
   reduced here** (a `Sigma < infinity` orbit with no turn has a vacuous margin). Owned by
   `b4-s2-tail-spin-floor-all-time` (equivalently `b4-x-integration-fix-s1-s2-drift` §5.1).
2. **`ID`** (open). The nearest pair at the next outward crossing of `R = S` (L4 of the ledger).
   M1 and M2 are distinguished by the pair at the next launch; the margin does not touch it. Owned
   by `b4-s2-tail-next-launch-id`.
3. **The S1 turn-margin feed** (open proviso). The S1 drift leaves (`DR`, uniform `S*`) use a launch
   margin; whether they can be fed by `u*` at turns in place of a carried launch margin is unchecked
   (B5 section 7(ii); `s1_turn_margin_feed_open`, the join `J-INT` of
   `b4-x-integration-fix-s1-s2-drift`).

**H is not used.** H (the polar band, subtree owned elsewhere) supplies only the uniform
safe-prefix diameter route to M1, never S, T2 or T3. If H holds it gives one number `D_max` with
`diam <= D_max` on every safe prefix, and then Claim A gives `u* = 104 B_min/(441 D_max)` with
`Sigma <= D_max`. Nothing here proves or assumes H; where an outside-H statement needs H, only this
interface is named.

## 10. Joins, checks, and status

**Joins.** J1, J2, J3 are hand (real analysis), proved in full in sections 2 to 4. J4 and J5 are
reading. All five are listed in the table at the top. **No `sorry`** appears in the program.

Checks (run in the worktree):

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s2-tail-b5-margin-core.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b5-margin-core.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-b5-margin-core.chem.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-b5-margin-core.chem.py
```

Exact results:

* `uv run chemlean` prints `b4-s2-tail-b5-margin-core checked`, then
  `far-turn edge 8/9 - 32/49 = 104/441 = 104/441`, then
  `the weak constant 2/21 = 2/21 <= 104/441 = 104/441`, then
  `three_bodies/leaves/b4-s2-tail-b5-margin-core.chem.py: ok (14 theorems; resting 12 on assumptions)`.
  The "on assumptions" are the `given` hypotheses of each lemma, not a sorry. **No false step.**
* `--sorries` lists **no sorry** (it prints the same `ok (14 theorems; resting 12 on assumptions)`).
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

Every number is exact (`Fraction`); no float literal and no float run is used.

**Status.** The three claims are proved; every arithmetic and order step is machine-checked; the
three real-analysis steps are proved by hand in this file. The file rests on those hand joins and
the reading joins J4 and J5, and no second agent has checked it, so **`status = proved-conditional`**,
**`strict_closed = false`**. No node closes; the residual is the precise obstruction of section 8.

## 11. Summary

* **Proved:** (i) on the far set `F` beyond `S_1` the nearest pair is strict and locally constant on
  each component and an interior maximum of `R` is a far turn, so no maximum sits on a pair change
  (section 5); (ii) `MG <=> BR` with **no NFD**, and under NFD `<=> sup_t diam < infinity`, for
  frozen pairs and pair changes, with `diam <= max(S, R(0), Sigma, L_0) + P/e` (section 6);
  (iii) in kind O the pinch `104 B_min/441 <= u_n R_n` and `limsup u_n R_n <= B_max` (section 7).
* **Corrected from B5:** the equivalence `MG <=> BR` does not need NFD (only the diameter half
  does), and the orbit-dependent `L` must be chosen strictly above `S` (section 6).
* **Precise obstruction:** the margin core is *exactly* `Sigma < infinity` = `Q_II` = statement P,
  so the margin cannot be proved without proving boundedness; the pinch shows the margin is
  `Theta(1/Sigma)`, hence not a far-turn-local quantity (section 8). `per_switch_loss_c` and `(Sw)`
  are retired.
* **Interface named, not claimed:** `NB(d, S_1)` (to `b4-s2-tail-spin-floor-all-time`), `ID` (to
  `b4-s2-tail-next-launch-id`), and the S1 turn-margin feed (B5 section 7(ii)). H is not used.
* `status = proved-conditional`, `strict_closed = false`. No second-agent check; three hand joins
  (J1, J2, J3, proved here), two reading joins (J4, J5), one open reduction (section 8).

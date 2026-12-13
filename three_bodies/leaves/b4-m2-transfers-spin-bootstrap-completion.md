# b4-m2-transfers-spin-bootstrap-completion: the spin rate, the continuation, and the next step after Theta*

Group **m2-transfers** (M2, changes of the nearest pair), residual id **m2-transfers-r25**. Serves
node M2 and the compact half of node S2 of [LEAF_B.md](../../LEAF_B.md). Program:
[b4-m2-transfers-spin-bootstrap-completion.chem.py](b4-m2-transfers-spin-bootstrap-completion.chem.py).

**Status: proved-conditional.** Three things are shown, and one is proved impossible.

* **(V) The spin-rate identity, exact vectors.** Proved by the program (V1-V4), modulo two
  elementary calculus facts held as the named `sorry` V5 (the product rule and the reverse
  triangle inequality). This retires the bare `sorry` J1 of
  [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md).
* **(N) The limitation.** Proved (N1-N4): iterating the *linear* spin loss alone cannot extend the
  certified time beyond Theta*. The restart reproduces the original horizon identically. So the
  task's "repeating the same short interval" is now a theorem, not a worry.
* **(N3, N4) The missing global quantity.** Identified exactly: the *net* (signed) loss over the
  segment, `rho = (s0 - s1)/(K h)`, the net exchange over the absolute loss. The extension a
  restart buys is exactly `h (1 - rho)`; only cancellation (`rho < 1`) helps. This is note 13's
  "the torque must cancel from trip to trip".
* **(C) The continuation.** `the_set_of_good_times_is_open_and_closed` stays a named `sorry`. It is
  a textbook ODE fact (continuity of the flow, local existence, the blow-up criterion), which
  chemlean has no rule for. The hand proof is section 4.
* **(R) The three branches.** Restart from a validated state (R1), the invariant tail giving a spin
  floor (R2), or an exhibited hit (R3, corrected: the spin only *permits* a hit, never forces one).

The statement as worded asks "either restart ... or ... or exhibit a hit; if iteration ... is
impossible, prove that limitation". The program proves the limitation and shows the first branch
works, and pins the other two to their exact open interfaces. **No node closes. Nothing here is a
statement for all time about a real orbit.**

## 1. Sources and joins

Read this pass:

| Source | Status |
| --- | --- |
| [s2-compact-spin-bootstrap.md](s2-compact-spin-bootstrap.md) | **read in full.** Its J1 (spin rate), J3 (continuation), the corrected threshold, the refined size form, and the theorem of section 2. |
| [notes/13-j-nohit.md](../notes/13-j-nohit.md) | **read in full.** The spin torque `ds/dt = n G m3 r x (g(a) - g(b))`, Lemma T, the spin-floor implication, and "the torque must cancel from trip to trip" (section 1, last paragraph). |
| [s2-jacobi-change-map.md](s2-jacobi-change-map.md) | **read.** The exact change `(q,Y) -> (q',Y')`, `det A = -1`, the weighted-metric identity `A^T W' A = W`, the norm bounds `sigma_1 <= phi`. |
| [m2-turn-margin-formula.md](m2-turn-margin-formula.md) | **read.** The turn sandwich (S), the tide bound T1/T2. |
| [m2-band-transfer.md](m2-band-transfer.md) | **read.** The state-level counterexample and the gate/band interface (note 107). |
| [s2-hysteresis-dwell-time.md](s2-hysteresis-dwell-time.md) | **read.** The switch-to-smallest-gap rule, the dwell time, local finiteness of changes. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read.** The open core: `spin_floor_for_all_time` (T), kind O (Q_II), the 183 ungated levels. |
| [ROUND2.md](ROUND2.md) | **read.** Round-2 status, the hard cores. |
| [b4-m2-transfers-dwell-and-reentry-interface.chem.py](b4-m2-transfers-dwell-and-reentry-interface.chem.py) | **read (header and parts).** The dwell/re-entry interface; not re-proved here. |

Textbooks (Jacobi coordinates, the product rule, ODE continuation): **not read here.** Used as
standard facts. Marked where used.

Joins made by reading, checked by no program:

* **J-eom.** The equations of motion are Newton's: the relative acceleration is
  `q'' = -G(m_i+m_j) g(q) + G m_c (g(a) - g(b))`, `g(x) = x/|x|^3`. This is the hypothesis of V4,
  not a theorem of the program.
* **J-deriv.** `d/dt (q x q') = q x q''`, because `q' x q' = 0`. The product rule. (V5.)
* **J-norm.** `|d|v|/dt| <= |v'|` for `v = q x q' != 0`. The reverse triangle inequality. (V5.)
* **J-ode.** In C: continuity of the flow and the gaps; local existence; and the blow-up criterion
  (a solution with all gaps `>= d` extends, since `U <= K_tot/d` bounds the speeds by the energy).
* **J-map.** The Jacobi change map and its weighted-metric identity, from
  [s2-jacobi-change-map](s2-jacobi-change-map.md). Cited, not re-proved.
* **J-gap.** The three physical gaps are labeling-independent: `r_ij, r_ik, r_jk` are the same three
  distances whichever is called the pair and whichever the far body. This is why H1 (diameter
  `<= S1`) transfers across a change with no loss (section 6).
* **J-turn.** A turn is `R' = 0` with `R'' <= 0`, as in LEAF_B.md and K6.

No float run is used in any claim.

## 2. Notation

Three bodies, masses `m_i, m_j, m_k > 0`, constant `G`, Newtonian motion, centre of mass at rest,
total energy `E`. For a pair `{i, j}` with third body `c`:

    n = m_i m_j / (m_i + m_j),   k = G m_i m_j,   q = x_i - x_j,   r = |q|,
    s = n |q x q'|,   E_pair = (1/2) n |q'|^2 - k / r.

The spin bootstrap of [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) fixes `d > 0`,
`S1 >= d`, and for each pair puts `E_cap = max(0, E + (k_ic + k_jc)/d)`,
`sigma^2 = 2 n d (k + d E_cap)`, `K = min(2 n G m_c S1^2/d^3, 4 n G m_c S1/d^2)`, and proves: if
all gaps `<= S1` on `I = [t0, t0+Theta]`, all gaps `>= d` at `t0`, and `Theta K <= s(t0) - sigma`,
then the solution exists on `I`, all gaps `>= d` on `I`, and `s(t) >= s(t0) - K(t-t0)`. Its
`Theta* = min_ij (s_ij(t0) - sigma_ij)/K_ij` is the certified horizon. This leaf re-works its two
`sorry`s and then asks the next-step question.

## 3. The spin-rate identity (V), and what it rests on

**Theorem V4 (proved, exact vectors).** With `q, a, b` as in J-eom and `g(q) = lam_q q`,
`g(a) = lam_a a`, `g(b) = lam_b b` (the pulls written with their scalar `1/|.|^3`), we have

    q x q'' = G m_c ( q x g(a) - q x g(b) ).                                    (SR)

**Proof.** By J-eom, `q'' = -G(m_i+m_j) g(q) + G m_c (g(a) - g(b))`. The pull `g(q)` is parallel
to `q` (it is `lam_q q`), so by V3 its torque `q x g(q) = 0` (V1, V2). The remaining terms are
`G m_c (q x g(a)) - G m_c (q x g(b))` by V2. [] The program checks V1 (antisymmetry), V2
(bilinearity), V3 (parallel pull), and V4 (SR), each componentwise over the reals.

**Corollary (the spin floor rate).** `d/dt (q x q') = q x q'' = G m_c (q x g(a) - q x g(b))`, so

    | d s_ij / dt | = n | d/dt (q x q') | = n G m_c | q x (g(a) - g(b)) |
                    <= n G m_c r | g(a) - g(b) | <= n G m_c r^2 (a+b) / (a^2 b^2) =: K_ij,

using J-deriv, J-norm, and Lemma T of [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md)
(the last step is its item 1). The program does not check J-deriv or J-norm: chemlean is an exact
real-algebraic prover with no rule for a derivative or a norm inequality. They are the named
`sorry` V5.

**What this changes.** [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) held the whole
spin rate as one bare `sorry` (its J1). Here the *algebraic* content — that cross with the
relative position annihilates the central pair force and leaves the tide — is checked exactly for
every pair of vectors and every mass. What remains is the two calculus facts, which every other
leaf in this repository also holds by hand. This is a strict reduction of J1, not a closure.

**Lemma T, re-derived (not merely quoted).** With `A = |x|, B = |y|, c = |x - y|` and
`2 x.y = A^2 + B^2 - c^2`,

    A^4 B^4 |g(x) - g(y)|^2 = A^4 + B^4 - A B (A^2 + B^2 - c^2)
                            = (A-B)^2 (A^2 + AB + B^2) + A B c^2 <= c^2 (A+B)^2,

the last step by `c^2 >= (A-B)^2` and `A^2 + AB + B^2 <= (A+B)^2`. This is the identity of
[s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) item 1, re-read there. I state it here
because the corollary above reads off it; I do not re-check it (it is checked in that leaf).

## 4. The continuation (C)

**What is needed.** Let `I = [t0, t0+Theta]` and `A = {t in I : all three gaps are >= d on
[t0, t], and the solution exists there}`. Then `A = I`.

**Proof (hand).**

* **U1 (nonempty, closed).** `t0` is in `A` by H2. If `t_m` in `A` increases to `t`, then each gap
  is `>= d` on `[t0, t_m]` and continuous, so `>= d` on `[t0, t]`; the solution exists on `[t0, t]`
  by local existence up to the limit. So `t` is in `A`: `A` is closed in `I`.
* **U2 (open in I at each interior t).** Fix `t < t0 + Theta` in `A`. The chain (N/R machinery, or
  [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) step 4) gives all three gaps *strictly*
  above `d` at `t`. By continuity of the flow, all gaps are `>= d` on `[t, t+eps]` for some
  `eps > 0`.
* **U3 (the solution extends).** On `[t, t+eps]` all gaps `>= d`, so `U <= K_tot/d` with
  `K_tot = k_12 + k_13 + k_23`. Energy conservation bounds `T = E + U` from above, hence each speed
  from above. The standard ODE continuation theorem then extends the solution to `t + eps`
  (finite-time blow-up needs a collision). This is J-ode.

`A` is a nonempty closed-and-open subset of the connected interval `I`, so `A = I`. The endpoint
`t0 + Theta` is covered by closedness (U1). []

**Why it is a `sorry`.** U1-U3 use continuity of the flow, local existence, and the blow-up
criterion. These are elementary ODE facts, but chemlean has no rule for them (no derivative, no
limit). The whole content is therefore a named `sorry` C. It is not new mathematics; it is a
tooling gap. It does not weaken the theorem: the theorem is stated for the maximal interval, which
is what U1-U3 deliver.

## 5. The next step after Theta*: the limitation and the missing quantity

The bootstrap concludes the linear bound `s(t) >= s0 - K(t-t0)` on `[t0, t0+Theta0]`, where
`Theta0 = (s0 - sigma)/K`. The natural next step is to restart at `t1 = t0 + h < Theta0` and hope
to pass Theta0.

**Theorem N1 (proved, no sorry).** A restart at `t1 = t0 + h` starts only from the linear loss
`s1 >= s0 - K h`. The largest start value it can use is `s0 - K h`. The restarted certified interval
then ends at

    t1 + (s0 - K h - sigma)/K = t0 + (s0 - sigma)/K = t0 + Theta0,

identically. On the overlap the restarted bound `(s0 - K h) - K(t - t1)` equals the original bound
`s0 - K(t - t0)`; the restart proves only a restriction of the first run.

**Theorem N2 (proved).** Two restarts at `t1 = t0 + h1`, `t2 = t1 + h2` reach
`t0 + h1 + h2 + (s0 - K(h1+h2) - sigma)/K = t0 + Theta0`. Telescoping: any number of restarts
reaches exactly `Theta0`.

So **iteration from the linear spin loss alone is impossible**: it is a theorem, not a worry. The
certified horizon is a fixed point of the restart. This is the task's "prove that limitation".

**The missing global quantity (N3, N4, proved).** A restart can help only if the *actual* net loss
`s0 - s1` is strictly below the absolute loss `K h`. Write the ratio

    rho = (s0 - s1) / (K h)    in [0, 1]     (the net exchange over the absolute loss).

Then (N3) `h + Theta1 >= Theta0 + (1 - rho) h`, and (N4) if `rho < 1` and `h > 0` the restart ends
*strictly* later, `h + Theta1 > Theta0`. The extension is exactly `h (1 - rho)`. So:

* `rho = 1` (absolute loss, no cancellation): N1, no gain.
* `rho = 0` (full cancellation): the segment costs nothing, and the restart reaches `t0 + h +
  Theta0`, i.e. linear in the elapsed time.

The whole remaining problem is therefore a bound `rho < 1` on the **signed accumulated exchange**

    Delta = s(t1) - s(t0) = - integral_{t0}^{t1} (ds/dt) dt,

which is a function of the *whole orbit segment*, not of the state. The absolute bound
`|ds/dt| <= K_ij` gives only `|Delta| <= K h`, i.e. `rho <= 1`. To get `rho < 1` one needs the
torque `ds/dt = n G m_c q x (g(a) - g(b))` to change sign within the segment and the *net* integral
to cancel. This is exactly the object note 13 section 1 names ("needs the torque to cancel from
trip to trip ... a statement about the whole motion") and the object [CORE-c5-s2tail](CORE-c5-s2tail.md)
puts beyond semialgebraic certificates. **Naming it is the deliverable; supplying it is the hard
core.**

**State of the art on `rho`.** [ROUND2.md](ROUND2.md) records: the per-trip loss is `S^-3/2`,
constant in the trip index `n`, so summing absolute losses diverges (K1, `m1o-reentry-...`); and
`m1o-no-summable-shortcut` shows error control alone cannot produce cancellation. So `rho < 1` is
not obtained from any bound in the notes. This leaf's contribution is to show that `rho` is
*exactly* the quantity needed, so no other route to iteration exists.

## 6. Transfers across a change of nearest pair (M2)

At a change the pair `{i, j}` becomes `{i, k}` (shared body `i`). Two exact facts control the
transfer.

**The map is exact and preserves the metric (J-map).** By
[s2-jacobi-change-map](s2-jacobi-change-map.md), `(q, Y) -> (q', Y') = A (q, Y)` with
`det A = -1` and `A^T W' A = W`, `W = diag(n, f)`, `W' = diag(n', f')`. Every physical gap is a
function of the positions and does not depend on the labeling (J-gap): the set `{r_ij, r_ik, r_jk}`
is the same in both Jacobi charts. Consequences:

* **H1 transfers with no loss.** A diameter bound `diam <= S1` is a statement about the physical
  configuration, so it holds in the new chart identically. In the weighted norm the change is an
  isometry; in the Euclidean norm its operator norm is `sigma_1 <= phi = (1+sqrt 5)/2`, so an
  enclosure transfers with that factor at worst.

* **The spin is *not* preserved**, only the covariates are. At the change the new pair's spin
  `s' = n' |q' x q'.|` is a different number, and the transfer of a *spin floor* requires its own
  bound. [m2-band-transfer](m2-band-transfer.md) section 3 gives an exact state where the old
  margin is positive and the new margin is negative, so **the floor does not transfer at the level
  of the state.** The transfer that S2/M2 needs is the gap floor on the *compact stretch* between
  the change and the next launch, which is a history quantity (its Theorem F / B3).

**Handover gates (note 107).** The gate `K <= max((A+B)^3, (A/2+B)^2(4A+B))` excludes a change
`ij -> ik` through the shared body `i` on gated levels; on the 183 ungated levels a change is
possible, and [s2-switch-gate-all-levels](s2-switch-gate-all-levels.md) shows an exact switch state
has `u_Q < 0`, so **no margin that is a function of the switch state exists there** (Theorem B3 of
[CORE-c5-s2tail](CORE-c5-s2tail.md)). The spin bootstrap is consistent with this: it is a floor
test on the *history*, not on the switch state.

**Edge cases.** (i) *Ties.* At a tie (`r_ij = r_ik`) the hysteresis rule of
[s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md) switches to a *global minimum* pair; if the
tie is not the minimum, no switch occurs, and the geometric set `r_ij = r_ik` is crossed without a
change (the remark of [m2-band-transfer](m2-band-transfer.md) section 3). The bootstrap's
continuation C is unaffected: it never uses the labeling, only the gaps. (ii) *Grazing.* A graze
(`R' = 0` at the section, or a tangential crossing) is where the turn definition `R' = 0, R'' <= 0`
is borderline; the spin rate V4 is a smooth identity there (it uses only `q != 0`, i.e. no
collision), so the floor test still applies. (iii) The dwell time `(h-1)d/(2V)` keeps changes
locally finite, so the transfer is a well-defined sequence even for infinite switch histories.

## 7. The three branches, as precise obligations

Given a state at `t0` with H1-H3 of the bootstrap, the certified horizon is `Theta*`. Exactly one of
the following holds on the compact set, and the program pins each to its interface:

* **(Restart, R1, proved).** If a validated state at `t1 < t0 + Theta*` supplies a fresh
  `s(t1) >= sigma + delta` (`delta > 0`) and all gaps `>= d`, then R1 restarts the bootstrap on
  `[t1, t1 + delta/K]`. Interface: an enclosure at `t1` (leaf `s2-validated-segment-floor`,
  conditional on Gronwall and interval Newton). This reaches the next launch **iff** the enclosure
  covers `[t1, t_launch]`; chaining enclosures is the L1/L2 ledger route.
* **(Invariant tail, R2, proved conditionally on the floor).** If there is no launch (a compact
  tail) then the needed object is a spin floor `s(t) >= sigma_0 > 0` for all `t`. R2 shows: a spin
  floor for all time *is* the gap floor `r(t) >= d` for all time. Supplying `sigma_0` is
  `spin_floor_for_all_time` of [CORE-c5-s2tail](CORE-c5-s2tail.md), open, and equal to the `rho < 1`
  problem of section 5.
* **(Hit, R3, corrected).** R3 shows that a spin below the threshold only *permits* a hit: for a
  bound pair (`E_cap <= 0`), `s^2 <= 2 n k r`, so a small spin is compatible with small `r` but
  forces nothing. To claim this branch one must **exhibit an actual gap `< d`** (a real hit), not
  merely a low spin. A spin that falls below `sigma` is necessary for a hit, not sufficient.

The three are exhaustive on the compact set: either the orbit reaches a launch (branch 1, decided by
the enclosure), or it does not (branch 2, the tail, decided by the floor), and within branch 1 the
floor either holds to the launch (R1) or a gap drops (branch 3). The only open inputs are the two
named `sorry`s (V5 calculus, C continuation) and the two hard-core items (`rho < 1` cancellation,
the validated enclosure).

## 8. Verdict

* Checked exactly (program): V1-V4 (the spin rate, exact vectors), N1-N4 (non-iterability and the
  signed-exchange extension), R1-R3 (the three branches).
* Named `sorry`s (program; lists exactly these two): **V5** the calculus of the spin rate (product
  rule and reverse triangle); **C** the open-and-closed continuation.
* Joins by reading: J-eom, J-deriv, J-norm, J-ode, J-map, J-gap, J-turn (section 1).
* Cited and not re-proved: the exact Jacobi map and its metric identity (J-map); Lemma T (item 1 of
  [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md)).

**No node closes.** The spin rate J1 is reduced to two textbook calculus facts. The iteration
question is answered: iteration from the linear loss alone is impossible (N1, N2), and the missing
global quantity is the net accumulated exchange (N3, N4). The rest is the hard core of
[CORE-c5-s2tail](CORE-c5-s2tail.md).

Check:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-spin-bootstrap-completion.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-spin-bootstrap-completion.chem.py

The first prints `... not finished (7 assertions, 13 theorems; resting 2 on sorry, ...)`. The
second lists exactly V5 and C.

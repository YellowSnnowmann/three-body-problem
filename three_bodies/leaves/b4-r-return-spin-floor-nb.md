# b4-r-return-spin-floor-nb: the compact-tail floor, its localisation, and the obstruction

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md), residual **r-return-r11**
(`NB(d, S1)` on the compact tail). Kind: new math. Program:
[`b4-r-return-spin-floor-nb.chem.py`](b4-r-return-spin-floor-nb.chem.py) (`uv run chemlean FILE`,
then `--sorries`; 14 theorems, 2 named `sorry`, 4 resting on their `given(...)` hypotheses, no
error).

**Status: reduced, strict_closed = false.** The earlier pass on this leaf gave the reduction
`spin floor => NB`, the osculating relation, the isolated-pair radial criterion, and the
characterisation `spin floor <=> A ∩ {s_P = 0} = empty`. It left the floor open. This pass does
**not** repeat that reduction; it adds the following, and it corrects one claim of the earlier pass:

1. **The reading of the lemma (§1).** Read literally, `NB(d, S1)` is the *definition* of a
   compact-tail start: its hypotheses "no hit" and "no final departure" are its conclusions. So
   the lemma has no content as an implication; its content is the **certificate** problem (decide
   `NOHIT(d)` for a rational start of that fate). This is what the leaf must attack.
2. **The state-level threshold is complete (§3).** By the sibling
   [`b4-m1-margin-c7-compact-tail-spin-floor`](b4-m1-margin-c7-compact-tail-spin-floor.md)
   (read), the region floors the pair spin whenever `|L| > Hc = S1 sqrt(2 mu_out mu_s / d)`, and no
   state-level inequality can floor it in the complement `|L| <= Hc`.
   Below `Hc` a genuine zero-spin state of the region exists
   ([`b4-m2-transfers-b5-spin-floor`](b4-m2-transfers-b5-spin-floor.md), W1), so **no state-level
   inequality clocks the spin there**. The state-level method is complete; the complement
   `|L| <= Hc` is orbit-level only.
3. **Theorem L: a new localisation of near-radial passages (§4, proved).** On the compact region,
   every state with pair spin `|s| <= sigma` obeys

   ```
   R  >=  S1 (ell - mu_in sigma) / Hc,        Hc = S1 sqrt(2 mu_out mu_s / d).
   ```

   So a near-radial passage of the kept pair (`sigma -> 0`) can only occur at the **outer apsis**
   (`R >= S1 ell / Hc`, a computable fraction of `S1`), where the third body is far and the tidal
   force `O(a/R^3)` on the pair is **smallest**.
4. **A corrected heuristic and a conditional floor (§4.3).** The earlier pass's Corollary 4.2
   heuristically placed a floor failure "where the tide is *not* negligible" (third body close).
   Theorem L points the other way: the failure mode is localised to the **weakest** tide, `R` near
   its maximum. That is exactly where the isolated-pair radial criterion of §3 of the earlier pass
   applies. Combining the two gives a **new conditional floor** (Corollary L') in the sub-complement
   `ell >= c_0 Hc`, resting on one named, well-posed robustness estimate **R1** in the strengthened
   form **R1+** (§4.3), which also supplies the within-elapsed-time clause the finite-time case
   needs.
5. **The obstruction (§5).** The general complement `ell <= Hc` is not closable by any object in
   the classes the leaves have: invariants of `(E, L, masses, S)` (N1), a continuous explicit bound
   (`m0` Theorem E), a region-type or strictly-decreasing certificate (`m0` Theorem B, Corollary
   B'), an algebraic/semialgebraic barrier (C2, C3\*, C4). The only surviving object is a thin,
   non-semialgebraic invariant set through the start — subtree H — and the residual is exactly
   statement **P** / **N2** of [`CORE-c5-s2tail`](CORE-c5-s2tail.md).

Nothing is weakened, no bound widened, no case dropped, and no refutation is treated as closure.
No rational start is decided; no node is closed; no timeout is used as proof. The dependency on
subtree H is stated, not assumed.

## 0. Joins made by reading, and sources

No program checks these; the `.chem.py` checks the exact algebra of Theorem L and of the cited
threshold, at explicit rational data, and nothing more.

| Join | Statement | Status |
| --- | --- | --- |
| J1 | Jacobi angular-momentum split `L = mu_in s + mu_out h` (`s = q x u`, `h = Y x V`). | hand; checked exactly at datum D1 in the program |
| J2 | Jacobi kinetic split `T = (1/2) mu_in |u|^2 + (1/2) mu_out |V|^2`. | hand (standard) |
| J3 | `T = E + U`, `U > 0`; on the compact tail `K_out <= T < U <= mu_s/d`. | hand; `E` sign and `U <= mu_s/d` used in §3-§4 |
| J4 | Lagrange identity in the plane `h^2 <= R^2 |V|^2`. | hand; elementary |
| J5 | Reverse triangle inequality `|mu_in s| = |L - mu_out h| >= ell - mu_out |h|`. | hand; elementary |
| J-red | The reduction `spin floor => gap floor` (Theorems 1, 1' of the earlier pass). | proved in the sibling [`b4-r-return-all-time-encounter-floor`](b4-r-return-all-time-encounter-floor.md); cited, re-checked as one step here |
| J-tri | The threshold chain of §3 (`mu_out|h| <= Hc`, `ell > Hc => |s| >= (ell-Hc)/mu_in`). | proved in the sibling `b4-m1-margin-c7`; cited and re-checked here as a chain |
| J-fail | "the all-time floor fails iff the orbit closure meets `{ell_P = 0, I_P = 0}`". | read from [`b4-m2-transfers-b5-spin-floor`](b4-m2-transfers-b5-spin-floor.md) |
| J-plunge | Isolated-pair radial criterion: an isolated pair with `s = 0`, `r > 0` collides at a finite time or escapes. | hand, **not read in a text**; proved in the earlier pass of this leaf |

Sources, with read status ("read" = read in this worktree by me).

| Source | Status |
| --- | --- |
| [`b4-m1-margin-c7-compact-tail-spin-floor`](b4-m1-margin-c7-compact-tail-spin-floor.md) | **read in full.** The cap (Thm 1), the large-`L` floor (Thm 2), the boundary (Thm 3), W1. The threshold `Hc` and §3 of this leaf come from there |
| [`b4-m2-transfers-b5-spin-floor`](b4-m2-transfers-b5-spin-floor.md) | **read in full.** The refutation of "equivalent to NB", the parabolic zero-spin failure state W1, the characterisation J-fail |
| [`b4-r-return-all-time-encounter-floor`](b4-r-return-all-time-encounter-floor.md) | **read in full.** The reduction and its one-directionality; the non-summability of the local tide route |
| [`m0-tail-spin-floor`](m0-tail-spin-floor.md), [`m0-pair-floor-from-spin`](m0-pair-floor-from-spin.md), [`m0-confinement-bound`](m0-confinement-bound.md) | **read in full.** Theorems A, B, B', E; Lemma S'; the diameter bound; the corrected `eps <= 0` floor |
| [`r2-g3-s2-tail-floor-invariant`](r2-g3-s2-tail-floor-invariant.md), [`b4-s2-tail-spin-floor-all-time`](b4-s2-tail-spin-floor-all-time.md), [`b4-s2-tail-b4-analytic-spin-omega-and-w`](b4-s2-tail-b4-analytic-spin-omega-and-w.md) | **read in full** (heads and the cited sections). Prop. N1; the invariant-region / KAM structure; W and N2 |
| [`b4-r-return-trichotomy-routing`](b4-r-return-trichotomy-routing.md), [`b4-r-return-t1-interface-and-ret`](b4-r-return-t1-interface-and-ret.md), [`b4-r-return-isosceles-and-tangency-class`](b4-r-return-isosceles-and-tangency-class.md) | **read** (heads and status lines). The assembly layer R/M0 feed; not re-derived here |
| [`CORE-c5-s2tail`](CORE-c5-s2tail.md), `LEAF_B.md`, `CONTINUE.md`, `README.md`, `B-NONH-AUDIT.md` §6 | **read.** The core statement, statement P, residual r11, the audit row r40 |
| notes 41, 89, 105-109, 183, 184; GMPS (arXiv 2207.14351), Zhao (CPAM), Fejoz, Herman, Sundman, Painleve, Liouville, Bruns | **quoted only, not read.** Nothing proved here rests on them; they appear only inside the cited leaves |

No float run is used as proof. Every number the program checks is an exact `Fraction`.

## 1. The lemma, and the two readings

`G = 1`, masses `m_i > 0`, exact rational start, centre of mass at rest. For a pair `P = {i,j}`
with third body `k`: `q = x_i - x_j`, `u = v_i - v_j`, `r = |q|`, `kappa = m_i + m_j`,
`s_P = q x u`, `eps_P = |u|^2/2 - kappa/r`. `gmin = min(r_12, r_13, r_23)`; `R` is the distance of
the third body from the kept (nearest) pair's centre.

**Definition.** A start `x0` is a **compact-tail start** at floor `d > 0`, size `S1` when
`NOHIT(d)` holds (every gap `>= d` for **all** `t >= 0`) and, after some `t_0`, `R(t) <= S1` for
all `t >= t_0`. Then `NB(d, S1)` is the statement that both hold for all `t >= t_0`.

**Proposition 1 (reading; new).** Read with "no hit" and "no final departure" as *hypotheses*,
`NB(d, S1)` is a restatement: `NOHIT(d)` **is** the first conjunct, and "no final departure" **is**
the second. The lemma therefore carries no content as an implication. Its content is the
**certificate** problem of S2(b):

> for a given rational `x0` whose fate is "no hit, no later launch", produce a finite certificate,
> checkable in finitely many exact operations, of `NOHIT(d)` and of `R <= S1` for all later time.

*Proof of the restatement.* Immediate from the definition. Program: the finite model
`the_reading_is_a_restatement`, which checks only that the two definitions coincide; it is not
evidence for the general claim, which is immediate from the definition. `[]`

This is the sense in which the task's phrase "**prove** ... for all `t >= t_0`" is read: `NOHIT(d)`
is the conclusion to be **certified**, not a hypothesis. The certificate existence for every input
is T3, and by [`CORE-c5-s2tail`](CORE-c5-s2tail.md) §5 it is equivalent to statement **P**. The
rest of the leaf attacks the certificate.

## 2. The reduction (restated, cited; not re-derived as new)

**Fact 2 (the sibling's reduction).** Let `kappa_3 = m_k kappa`, `mu_in = m_i m_j / kappa`. On the
compact tail with the far condition `min(r_ik, r_jk) >= R - gmin`, `R >= 2 gmin`, and `E < 0`,

```
|u|^2 <= C / r,   C = (2 / mu_in)( m_i m_j + 2 kappa_3 ) > 0,   so   gmin = r >= s_P^2 / C,
```

and if `eps_P <= 0` then `s_P^2 <= 2 kappa r`, i.e. `r >= s_P^2 / (2 kappa)`. Hence a **spin floor**
`s_P(t)^2 >= sigma_0^2` for all `t >= t_0` gives the gap floor `gmin >= sigma_0^2 / C` and, with the
case hypothesis `R <= S1`, gives `NB(sigma_0^2/C, S1)` — that is, `NB(d, S1)` whenever the derived
floor `sigma_0^2/C` is at least `d` (the sibling states the proviso this way). This is Theorems 1, 1' of the earlier pass, proved in
[`b4-r-return-all-time-encounter-floor`](b4-r-return-all-time-encounter-floor.md) (read); the
program re-checks the monotone step (`cap_and_lagrange_give_the_gap_floor`). The reduction is
**one-directional** (the sibling refutes the converse with an exact zero-spin state), so the spin
floor is a sufficient route to `NB`, not an equivalent restatement. No new claim here.

## 3. The state-level threshold is complete (cited; re-checked)

This is the sibling [`b4-m1-margin-c7-compact-tail-spin-floor`](b4-m1-margin-c7-compact-tail-spin-floor.md)
Theorems 1-3, restated because the whole complement is defined by it.

Let `mu_out = m_k kappa / M`, `M = m_1 + m_2 + m_3`, `mu_s = m_1 m_2 + m_1 m_3 + m_2 m_3`,
and

```
Hc^2 := 2 mu_out mu_s S1^2 / d,        (Hc = S1 sqrt(2 mu_out mu_s / d)).
```

**Fact 3.1 (cap).** On the compact region (all gaps `>= d`, `R <= S1`, `E < 0`),
`(mu_out |h|)^2 <= Hc^2` at every state (J2, J3, J4). *State-wise; no dynamics.*

**Fact 3.2 (floor above the threshold).** If `ell = |L| > Hc`, then `|s_P| >= (ell - Hc)/mu_in > 0`
at every state (J1, J5, Fact 3.1). Hence with the reduction of §2, the compact tail with
`ell > Hc` has the gap floor `(ell - Hc)^2/(mu_in^2 C)` and is `NB(d, S1)` whenever that floor is
at least `d`.

**Fact 3.3 (the boundary).** At a state with `s_P = 0`, `L = mu_out h`, so `ell = mu_out |h| <= Hc`.
Contrapositive: `ell > Hc` excludes every zero-spin state of the region.

**Fact 3.4 (the complement is attained).** The parabolic zero-spin state `W1` of the sibling
[`b4-m2-transfers-b5-spin-floor`](b4-m2-transfers-b5-spin-floor.md) (masses `(1,1,2)`, `|L| = 15/16`,
`ell^2 = 225/256 < Hc^2 = 10`) is a **genuine state of the region with `s_P = 0`**. Therefore:

* **no** inequality of `(masses, E, L, d, S1)` alone floors `|s_P|` in the complement `ell <= Hc`
  — the state-level method gives nothing there. `Hc` is a proved **ceiling** of the failure set
  (`ell > Hc` excludes every zero-spin state, Fact 3.3), not a proved exact boundary: the sibling
  [`b4-m1-margin-c7`](b4-m1-margin-c7-compact-tail-spin-floor.md) §4 leaves open whether the
  ceiling is attained (W1 sits at `ell = 15/16`, far below `Hc`);
* the complement residual is **orbit-level only**: whether the *orbit* avoids the zero-spin set
  `{s_P = 0}` (equivalently, by J-fail, avoids the parabolic unbound set `{ell_P = 0, I_P = 0}`, the
  orbit-closure statement).

Program: `a_large_total_angular_momentum_floors_the_pair_spin`, `a_zero_spin_state_lies_below_the_threshold`,
`the_known_failure_state_lies_in_the_complement`.

## 4. Theorem L: the localisation of near-radial passages (new, proved)

### 4.1 The theorem

**Theorem L.** On the compact region (all gaps `>= d`, `R <= S1`, `E = -W < 0`), for the kept pair
`P = {i,j}` and every `sigma >= 0`, at every state whose pair spin satisfies `|s_P| <= sigma`,

```
R  >=  S1 (ell - mu_in sigma) / Hc,        ell = |L|.
```

In particular, if `ell > mu_in sigma`, a state can be `sigma`-near-radial only at outer radius at
least this. As `sigma -> 0` the passage is confined to `R >= S1 ell / Hc`.

*Proof.* J1 gives `mu_in s_P = L - mu_out h`, so by J5
`mu_in |s_P| >= ell - mu_out |h|`, i.e. `mu_out |h| >= ell - mu_in |s_P| >= ell - mu_in sigma`.
J4 gives `mu_out |h| = mu_out |Y x V| <= mu_out R |V| = R sqrt(2 mu_out K_out)` (using
`K_out = (1/2) mu_out |V|^2`), and J3 gives `K_out <= T < U <= mu_s/d`, so
`sqrt(2 mu_out K_out) <= sqrt(2 mu_out mu_s/d) = Hc / S1`. Chaining:
`ell - mu_in sigma <= mu_out |h| <= R Hc / S1`. `[]`

Checked: `the_localisation_bound_general` (the abstract chain J5 + J4 + J3, as a `given`/`show`)
and `datum_d1_obeys_the_localisation_bound` (an exact rational datum, below).

**Datum D1** (exact, in the program). Masses `(1,1,1)`, pair `{1,2}`, `x_1 = (-3,-4/3)`,
`x_2 = (3,-4/3)`, `x_3 = (0,8/3)`, `v_1 = v_2 = (1/5,0)`, `v_3 = (-2/5,0)`. Then `r_12 = 6`,
`r_13 = r_23 = 5`, `R = 4`, `s_P = 0`, `L = 8/5`, `K_out = 3/25 <= mu_s/d = 3`, `E = -67/150 < 0`.
With `d = 1`, `S1 = 4`: `Hc^2 = 64`, `Hc = 8`, and the theorem gives `R >= S1 ell / Hc = 4/5`, met
by `R = 4`. Checks: `datum_d1_has_centre_of_mass_at_rest_and_gaps_at_least_d`,
`datum_d1_jacobi_split_holds`, `datum_d1_has_zero_pair_spin_and_negative_energy`,
`datum_d1_obeys_the_outer_cap`, `datum_d1_obeys_the_localisation_bound`.

### 4.2 What Theorem L says, and what it does not

* It is a **state-wise** inequality (every inequality is at one state), so it holds at every state
  of the region regardless of the orbit, and needs no turn, launch, trip index or hierarchy.
* It localises a *near-radial passage* of the pair — the one known way the spin floor can fail —
  to the **outer apsis**, `R` a computable fraction of `S1`. There the third body is far, so the
  tidal force on the pair, `O(a/R^3)`, is at its **smallest**.
* It does **not** prove the floor. It says where a failure, if any, must live; it does not exclude
  the failure. The step from "near-radial at large `R`" to a contradiction is named R1 in §4.3 and
  is not shown.

### 4.3 Correction of the earlier heuristic, and the conditional floor

The earlier pass, Corollary 4.2, proposed as a **heuristic** that a floor failure "can live only
where the tide is **not** negligible: at a passage where the third body is close enough that
`|U_pert|` is comparable to `kappa/r^2`". Theorem L points the **other way**: a near-radial passage
requires `R >= S1 ell / Hc`, so the third body is **far**, and (by the momentum bound of Theorem L)
the passage is at the **weakest** tide, not the strongest. The rigorous localisation therefore does
not support Corollary 4.2's direction; it says the failure mode sits exactly where the **isolated**-
pair radial criterion of the earlier pass's §3 is the relevant tool. This is a correction of a
heuristic, not of a theorem: Corollary 4.2 carried nothing (it was marked so), and no step there or
here rested on it.

**Named residual R1.** *An isolated-pair radial criterion stable under the `O(a/R^3)` tide at large
`R`: there are explicit `R_star < infinity` and `sigma_1 > 0` such that a state with `|s_P| <=
sigma_1`, gaps `>= d`, and `R >= R_star` reaches a gap `< d` in finite forward **or** backward
time.* The isolated criterion (J-plunge) is the `R = infinity`, `sigma_1 = 0` case; R1 is the
robustness bridge, and it is open because the pair's approach is singular at `r -> 0` and a naive
Gronwall estimate fails there. The small neighbourhood `sigma_1` is needed so that a *sequence* of
near-radial states, not only an exact zero, is covered.

**The form used, R1+.** In one respect plain R1 is too weak for a forward-orbit argument: it gives
a backward reach from a state `x(t)` but says nothing about whether that reach lies at a non-negative
time, and `NOHIT(d)` constrains only `t >= 0`. The corollary therefore uses the strengthening

> **R1+**: R1 holds, **and** whenever a state `x(t)` of a compact-tail orbit, `t >= 0`, meets R1's
> hypotheses, a reach to a gap `< d` that is backward occurs at time `t - T_b` with `T_b <= t`
> (equivalently, that reach lies on the forward orbit `[0, t]`).

R1+ is a property of an orbit segment, not of one state, and it is stated here as a hypothesis. It
is not read in any source and not proved; it is open in the same sense as R1. Under plain R1 alone
the argument below would settle only small-spin sequences, and the finite-first-failure case would
stay open; R1+ is exactly what removes that gap, so it is the form the corollary is stated with.

**Corollary L' (new, conditional on R1+).** Fix `c_0` in `(0,1]` and the region data. If `R1+`
holds with `R_star <= c_0 S1`, then the compact tail with `ell >= c_0 Hc` has the all-time spin
floor (hence, by §2, is `NB`). *Proof.* Suppose the floor fails, i.e. `inf_{t >= t_0} |s_P(t)| = 0`.
Two cases cover every failure. *(a) A sequence to infinity:* there are `t_n -> infinity` with
`|s_P(t_n)| -> 0`. Put `sigma_n = |s_P(t_n)|`. For `n` large, `sigma_n <= sigma_1`, and Theorem L
at `sigma_n` gives

```
R(t_n)  >=  S1 (ell - mu_in sigma_n) / Hc  ->  S1 ell / Hc  >=  c_0 S1  >=  R_star,
```

so `x(t_n)` has gaps `>= d` (NOHIT(d), until `t_n`) and `R >= R_star` for all large `n`; it meets
R1+'s hypotheses. The reach to a gap `< d` is forward, contradicting `NOHIT(d)` after `t_n`, or
backward, and then R1+ puts it at `t_n - T_b` with `T_b <= t_n`, contradicting `NOHIT(d)` at a
non-negative time. *(b) A first failure at finite time:* if no sequence tends to infinity, then
`|s_P|` attains the value `0` at some finite `t*` (it is continuous), so `x(t*)` is an exact
zero-spin state with gaps `>= d`; Theorem L at `sigma = 0` gives `R(t*) >= S1 ell / Hc >= R_star`.
It meets R1+'s hypotheses at `t = t*`, and the same forward/backward alternative contradicts
`NOHIT(d)` (backward: `T_b <= t*`, so the hit is at `t* - T_b >= 0`). Every case is excluded. `[]`

Corollary L' is **strictly beyond** the sibling threshold Fact 3.2: it covers a sub-complement
`c_0 Hc <= ell <= Hc` of the small-`|L|` regime, at the sole price of R1+. It is stated in the
`.md` only, because R1 is a `sorry` in the program; nothing else in the leaf rests on it. With
plain R1 instead of R1+, case (b) would not be excluded (R1's backward reach from `x(t*)` may fall
before `t = 0`), which is why the strengthened form is named separately.

## 5. The obstruction: why the complement resists every available class

The complement `ell <= Hc` is where the certificate of §1 must be produced and the state-level
method of §3 is silent. Assembling the leaves read, the residual admits no certificate in any of
the classes the repo uses; each line is a cited theorem, and their conjunction is the precise
obstruction.

* **Integrals do not floor it.** Prop. N1 of [`r2-g3-s2-tail-floor-invariant`](r2-g3-s2-tail-floor-invariant.md)
  (read): for every `delta` there is a phase point with the given `(E, L)`, diameter `< S`, and a gap
  `< delta`. So no `d(masses, E, L, S)` bounds the gap; the floor is orbit-wise.
* **No continuous explicit bound.** `m0` Theorem E: a continuous `f <= gmin` (with `gmin = 0` on the
  hitting set) is `<= 0` on `closure(Hit)`. So a rational start that is a limit of hitting starts —
  hypothesis **W**, open — gets no continuous lower-bound function.
* **No region-type or decreasing certificate.** `m0` Theorem B: a region-type forward-invariant `J`
  is invariant **both ways**, so its whole past is safe; a start that has a prior close pass admits
  none. Corollary B': a continuous certificate that falls strictly along the flow on positive
  measure is a first integral there. The certificate must be thin (`mu(J) = 0`).
* **No algebraic / semialgebraic barrier.** C2: a collision-free fibre has no compact open-and-closed
  subset (subharmonicity). C3\* (open, and containing Moeckel's conjecture): every invariant algebraic
  subset of dimension `<= 5` lies in the collinear, mirror-isosceles and homographic families. C4:
  under C3\*, for `L != 0`, a class-K certificate exists **iff** the start is homographic. An exact
  non-homographic Euler start does have the floor, so class K is not empty, but it decides exactly
  the homographic starts. The surviving object is a **non-semialgebraic** invariant torus through
  `x_0` — Herman's circle, subtree H.

**Consequence.** In the complement `ell <= Hc` the floor is a `Pi_1` statement, and every tool in
the repo's classes is provably inapplicable to it: no function of the invariants, no continuous
bound, no region, no semialgebraic barrier. The only surviving mechanism is the thin, non-semialgebraic
invariant set of subtree H, and Theorem L sharpens *where* such a set would have to act: at the
outer apsis, `R >= S1 ell / Hc`. This reduction of "a floor failure" to "a near-radial passage at
the outer apsis" is the substantive localisation of this pass, and it is the input R1 must use.

## 6. What is left, by name

* **`spin_floor_for_all_time`** (`the_all_time_spin_floor_on_the_compact_tail` in the program):
  `inf_t |s_P(t)| > 0` for the kept pair on the compact tail. Proved for `ell > Hc` (§3, cited);
  open for `ell <= Hc` (§5). The same object as `spin_floor_for_all_time` of
  [`r2-g3-s2-tail-floor-invariant`](r2-g3-s2-tail-floor-invariant.md) §7 and `the_open_core` of
  [`m0-tail-spin-floor`](m0-tail-spin-floor.md) §8.
* **`NB_the_floor_on_the_compact_tail`**: the gap floor `gmin >= d` on the tail. Sufficient via the
  spin floor (§2). Open on the complement.
* **R1 / R1+** (`the_isolated_pair_robustness_estimate_at_large_R` in the program): the
  robustness bridge of §4.3. Proving it would give Corollary L' and the floor in the sub-complement
  `ell >= c_0 Hc`. The corollary uses the strengthened form R1+, which adds that a backward reach
  lies at a non-negative time on the forward orbit; with plain R1 the finite-first-failure case
  stays open. This is the **new, sharper residual** of this pass. Neither form is proved.
* **Statement P / N2** of [`CORE-c5-s2tail`](CORE-c5-s2tail.md) §5: the general complement. Equals,
  by J-fail, "the orbit closure avoids `{ell_P = 0, I_P = 0}`". Open; over the reals likely false
  (Zhao, Fejoz, quoted only).

**Interface to H (stated, not assumed).** Where the start lies in the polar band, the proposed
mechanism for the floor is the invariant-circle construction of subtree H (H41-H44, Herman's
invariant circle, `CONTINUE.md` items 6 and 7). Every theorem above is independent of H, and the H
dependency is left entirely to the H fleet.

## 7. Program and checks

`uv run chemlean three_bodies/leaves/b4-r-return-spin-floor-nb.chem.py` and `--sorries` both report,
exactly:

```
b4-r-return-spin-floor-nb checked
three_bodies/leaves/b4-r-return-spin-floor-nb.chem.py: not finished (14 theorems; resting 2 on sorry, 4 on assumptions)
  ...:262: theorem 'the_all_time_spin_floor_on_the_compact_tail'
    to show: the all-time spin floor of the nearest pair on an M0 compact tail; equivalently the gap floor NB(d, S1); the c5/M1 hard core, not proved
  ...:278: theorem 'the_isolated_pair_robustness_estimate_at_large_R'
    to show: R1: an isolated-pair radial criterion stable under the O(a/R^3) tide at large R (explicit R_star and sigma_1); it would give the floor in the sub-complement ell >= c_0 Hc with c_0 S1 >= R_star, and is the missing step of Theorem L'
```

The 2 `sorry`s are `spin_floor_for_all_time` (§6, cited open core) and the new R1 (§4.3). The 4
"assumptions" are the `given(...)` hypotheses of the Theorem L chain, the large-`L` floor, the
boundary, and the reduction step. No theorem is false. `ruff check` and `ruff format --check` pass
on the program. Full checks (`pytest`, `--sorries` on `general_theorem.chem.py`) belong to the final
judge and were not run: no file there was changed.

## 8. Verdict

`status = reduced`, `strict_closed = false`. This pass does not repeat the earlier reduction. It
(1) fixes the **reading** of the lemma — its content is the certificate of §1, not an implication;
(2) records that the **state-level method is complete** at the threshold `Hc` (§3), so the residual
is orbit-level only; (3) proves the new **Theorem L**, which localises every near-radial passage of
the kept pair to the outer apsis `R >= S1 ell / Hc`; (4) **corrects** the earlier pass's heuristic
direction and gives the new **conditional floor** Corollary L', resting on the single named and
well-posed estimate **R1**, used in the strengthened form **R1+** (a backward reach lies at a
non-negative time on the forward orbit). Under R1+ the proof covers both a small-spin sequence and
a finite first failure; under plain R1 the finite case would stay open, and §4.3 says which form
is used; and (5) assembles the leaves' negative results into the precise
**obstruction** of §5. The complement `ell <= Hc` remains open, equivalent to statement P / N2, not
refuted, and not made smaller by any argument here. No rational start is decided; no node is closed;
no timeout is used as proof; the H dependency is stated, not assumed.

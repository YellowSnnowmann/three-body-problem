# h4-k9-uc-all-return-alternatives: the exact interface for a U_c launch, and the obstruction to certifying its bounded branch

Leaf `h4-k9-uc-all-return-alternatives` (serves k9-uc, kind impossibility).
Program: [h4-k9-uc-all-return-alternatives.chem.py](h4-k9-uc-all-return-alternatives.chem.py)
(33 theorems; `uv run chemlean` reports "not finished (33 theorems; resting 12 on sorry, 8 on
assumptions)"; the nine named sorries are in section 9).

**Status: reduced, with a new unconditional obstruction on the bounded branch.** The leaf fixes
what a `U_c` launch's fate analysis can and cannot conclude, and what a *finite test* can certify.
It proves: the exact five-way fate partition (Theorem A); the bounded branch lies in a fixed
compact set (Theorem B); the interface claim is exactly three open exclusions (Theorem C); the
naming requirement (Theorem F); the exact parabolic Kepler orbit (section 6); and, new in this
pass, **Theorem G: a finite-horizon rule cannot certify the bounded fate S1 on any `U_c` launch
unless Herman's open question on the non-wandering set is answered negatively** — because a sound
certificate of S1 gives a nonempty open cell of bounded NOHIT launches, and by the mechanism of
[c2-m1-c1](c2-m1-c1-certifying-set-with-interior-is-nonwandering.md) (flow sweep + Baire +
Liouville + Poincaré recurrence) that forces the non-wandering set to have an interior in the
energy level. So the only branch a finite test can certify is the escape branch S2. This is a
route to the lemma's impossibility that is independent of the three exclusions and does not
repeat the prior pass's reduction.

The lemma as worded makes five assertions. The verdict on each, and how it differs from the
prior pass, is in section 0.

## 0. The lemma, and the verdict on each of its five assertions

The task's lemma: for a `U_c` launch the exhaustive alternative is hit (some pair distance
`<= 1`), certified positive-speed escape, or membership in a non-wandering compact set; the
original trichotomy hit / escape / compact is non-exhaustive because Sitnikov-Alekseev-type
oscillatory motions are neither compact nor escaping; a finite horizon decides nothing about
later pericentres; hence "no hit in the window implies S1 or S2" is false as worded, and any
sound certificate must name the case it settles.

1. **"The exhaustive alternative is hit / certified positive-speed escape / membership in a
   non-wandering compact set."** The three-way form is not a partition: a parabolic escape is
   neither a hit, nor positive-speed, nor bounded, and an oscillatory orbit lies in no compact
   set (Theorem A, five branches). **But this refutes only the *scheme*, not its non-emptiness on
   `U_c`.** The prior pass read the scheme-refutation as a refutation of the lemma's first
   sentence; it is not one, because whether the parabolic and oscillatory classes are nonempty
   *among `U_c` launches* is exactly `(PB)` and `(KM-iv)`, still open. This is corrected here
   (program `the_lemmas_proposed_alternative_is_not_exhaustive_as_a_scheme`).
2. **"The trichotomy is non-exhaustive."** True for the general Newtonian problem: GMPS Theorem
   1.3 gives oscillatory motions (statements read this session and in the prior pass). Inside
   `U_c` it is exactly `(PB) ∨ (KM-iv)`, open. Nothing here constructs one in `U_c`.
3. **"A finite horizon decides nothing about later pericentres."** Partly false, partly made
   precise. A certified hit is an all-time fact, so `HIT` is decided (section 5); and the escape
   leaf's trapping cell decides `esc+` in finite time (given its hypothesis `H`). The correct
   statement is: on the CLEAR value of the window the fate is undetermined, `CLEAR` is silent
   (section 5) — **and, new here, the bounded fate `S1` can never be certified by *any*
   finite-horizon rule at all** (Theorem G, section 7).
4. **"'No hit in the window implies S1 or S2' is false as worded."** It is not refuted as a
   material implication; it is equivalent to the three open exclusions `(LateHit)`, `(PB)`,
   `(KM-iv)` (Theorem C). What fails is the *inference* from the window output to the fate, not
   the conditional.
5. **"Any sound certificate must name the case it settles."** Proved (Theorem F). Strengthened
   by Theorem G: a certificate that names `S1` cannot be a finite test at all, so on the CLEAR
   set the only nameable fate is `S2`.

What is not proved: `(LateHit)`, `(PB)`, `(KM-iv)`, and the c2-m1-c1 analysis named in Theorem G
(flow box, Baire, Liouville, Poincaré). Strict closure is not met.

## 1. Setting and definitions

As in the k9 leaves. Units `G(m1+m2) = 1`, masses `m1, m2, m3`, `K = 1 + gamma`,
`rho = gamma/(K nu)`, `nu = m1 m2`. Jacobi coordinates: inner relative position `x`, `r = |x|`,
inner energy `eps`; outer `Y` of body 3 from the pair centre, `V = Y'`, `R = |Y|`,
`B = |V|^2/2 - K/R`, `h = Y x V`, and the conserved energy `E = eps + rho B - Psi` (join 1).

**U_c** is the data class of [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) and
[r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md):
launches with `Y.V = 0` and derivative negative, all gaps above one, `E <= -1/4`, and low spin
`P = S T / K <= C0 (ln S)^(2/3) / K`, where `S = |Y|`, `T = |V|^2 S`. **U_c^N** is its NOHIT
part. The **section** is `Sigma = {Y.V = 0, d/dt(Y.V) < 0}`; `U_c` lies in it, so
`d/dt(Y.V) = |V|^2 + Y.Y'' < 0` at a launch: `Sigma` is transverse to the flow there.

**N** is the rational horizon of the near-exact leaf (its section 2), `N = N0 + W` with
`W = 18`; `N` covers the full first outer period. **HIT** is "some pair distance `<= 1` at some
`t >= 0`"; **NOHIT** its negation; **CLEAR(N)** is "no pair distance `<= 1` on `[0, N]`". So
NOHIT implies CLEAR(N).

The fate predicates on a NOHIT launch are the scalar statements about `R = |Y|`:

```
bounded       sup_{t >= 0} R(t) < infinity;
escape        R(t) -> infinity as t -> infinity;
positive      liminf_{t -> infinity} R'(t) > 0.
```

`R` is smooth along a NOHIT orbit, so `R'` exists everywhere. By Painlevé's theorem (join 7) a
NOHIT forward solution exists for all `t >= 0`. **S1** is bounded motion; **S2** is positive-speed
escape; both are the near-exact leaf's labels (join 3).

## 2. Theorem A: the exact partition (proved)

**Theorem A.** For a `U_c` launch exactly one of: (H) HIT; (B) NOHIT and bounded; (E+) NOHIT,
escape, and positive; (P) NOHIT, escape, and not positive (parabolic); (O) NOHIT, not escape, and
not bounded (oscillatory: `sup R = infinity`, `liminf R < infinity`). The five cases are
exhaustive and pairwise disjoint.

*Proof.* Excluded middle on HIT (H versus NOHIT). Given NOHIT, excluded middle on escape. If not
escape, `liminf R < infinity`; excluded middle on bounded splits (B) and (O), and (O) has
`sup R = infinity`. If escape, excluded middle on positive splits (E+) and (P). Disjointness is
immediate from the negations. QED. The program checks the partition as a finite model over every
consistent triple; nothing dynamical enters. The corollary: `S1 or S2` is the sub-alternative
"bounded or positive-speed escape" and omits exactly the parabolic and oscillatory classes
(`s1_or_s2_is_a_proper_sub_alternative`).

## 3. Theorem B: the bounded branch lies in a fixed compact set (proved)

**Theorem B.** Let `x` be a NOHIT `U_c` launch with `E <= -1/4`. Write `M12 = m1 + m2` and let
`Rm` bound the outer radius. Put `U0 = m1 m2 + m1 m3 + m2 m3`,
`C = m1 m2 + 2 M12 (m1 m3 / m2 + m2 m3 / m1)`, `r0 = 2 M12 Rm / min(m1, m2)`. If `R(t) <= Rm`
at some time then at that time `r <= max(r0, 4C)`, the positions are bounded by
`(m3/Mtot) Rm + Rm + max(r0, 4C)`, and every speed satisfies `m_i |v_i|^2 <= 2(U0 - 1/4)`. So
the state lies in a fixed compact set `K(Rm)`. Hence a *bounded* NOHIT orbit (one with
`sup R < infinity`) stays in a compact set for all time.

*Proof.* In the centre-of-mass frame `R <= Rm` gives `|c| = (m3/Mtot) R <= (m3/Mtot) Rm` for the
pair centre and `|x3| = |c + Y| <= |c| + Rm`. The separations from body 3 are `x3 - x1 = Y +
(m2/M12) x` and `x3 - x2 = Y - (m1/M12) x`, so for `r >= r0` they exceed `(m2/(2M12)) r` and
`(m1/(2M12)) r`. Then `U >= -C/r` and `T = E - U <= -1/4 + C/r`; since `T >= 0`, `C/r >= 1/4`,
so `r <= 4C`, hence `r <= max(r0, 4C)`. For velocities `T <= U0 - 1/4` and
`m_i |v_i|^2/2 <= T`. The scalar steps are exact rational algebra; the mass algebra giving `C`
and `r0` is by hand (join 9). QED.

The inner-pair bound uses only `E < 0`; `rho` and the low spin are not used. In particular a
bounded outer radius gives a compact state set, which is what Theorem G needs (a bounded NOHIT
launch is a complete orbit in a compact set).

## 4. Theorem C: the exact interface is three exclusions (proved)

Let `U_c` be the launch class. The interface claim, as the near-exact leaf words part (b), is
`P`: for every launch `x` of `U_c` with `CLEAR(N)(x)`, `S1(x)` or `S2(x)`.

**Theorem C.** `P` holds if and only if all three of

```
(LateHit)  no launch of U_c has CLEAR(N) and HIT;
(PB)       no launch of U_c is NOHIT and parabolic;
(KM-iv)    no launch of U_c is NOHIT and oscillatory.
```

*Proof.* Take `x` in `U_c`. If `CLEAR(N)(x)` and `not NOHIT(x)`, then `x` hits at some time
`> N`; by Theorem A `x` is of fate (H), so both `S1(x)` and `S2(x)` are false and this `x`
violates `P`. Such an `x` is the negation of `(LateHit)`. If `NOHIT(x)` then `CLEAR(N)(x)` holds,
so `P` requires `S1(x)` or `S2(x)`, i.e. (Theorem A) not parabolic and not oscillatory. A NOHIT
parabolic `x` is the negation of `(PB)`; a NOHIT oscillatory `x` is the negation of `(KM-iv)`.
The two cases cover all of `U_c`. QED.

The program checks the equivalence as exact set logic over the six launch kinds, and the mutual
independence of the three conjuncts (each fails alone on a family where the other two hold). So
`P` is a conjunction of three independent, open, all-time statements. `P` is *not* refuted by
this; it is exactly as hard as the three together. This is the prior pass's reduction, kept.

**A late hitter would refute `P` directly** (a CLEAR launch that hits later is of fate (H), not
S1 or S2), but none is known. `(LateHit)` is the finite-horizon gap: it asks whether the window
`N`, sized to cover the first outer period, also catches every hit; a hit in a later period is
not excluded.

## 5. The use principle, and what the window decides (proved)

A **name** of a launch `x` is a list of rational vectors with `|q_i - x| < 2^-i`. A
**finite-horizon rule** reads a name, halts, and outputs a verdict, extensionally. Every
interval-enclosure kernel run on a box is of this kind.

**Theorem E (use principle).** If a finite-horizon rule halts on `x` with verdict `v`, there is an
open set `C(x)` about `x`, the cell of `x`, on which every launch gets verdict `v`.

*Proof.* The rule halts after reading `q_1..q_n`. Each query is an open interval containing `x`;
let `d > 0` be the least slack over the finitely many queries and coordinates. Every `y` within
`d` of `x` satisfies the same inequalities, so the rule runs as on `x` and halts with `v`; by
extensionality the verdict on `y` is `v`. The program checks the one-query step and a concrete
six-query run. QED. This is the use principle of
[c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe](c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.md)
section 2, re-derived here.

**What the window decides.** The window of the near-exact leaf reads out `HIT` (a hit certified
inside `[0, N]`) or `CLEAR`. `HIT` is decided: a certified hit is an existence-in-finite-time
fact and an all-time fact (the launch is of fate (H), not S1 or S2). `CLEAR` is silent: a bounded
launch and an oscillatory launch both read `CLEAR` while their fates are opposite, so no rule
that reads only the window output can be sound and complete. This is what is right in the lemma's
"a finite horizon decides nothing" (the CLEAR value decides nothing) and what is wrong in it (HIT
is decided). The program checks the two halves
(`the_window_output_decides_hit_and_is_silent_on_clear`).

**Theorem F (naming requirement).** Let a finite-horizon rule be sound for S1: whenever it
accepts `x`, the launch `x` is bounded. Then for every accepted `x` the cell `C(x)` is contained
in the bounded set; being open it avoids the closure of the escaping set.

*Proof.* By Theorem E the rule accepts every `y` in the open cell `C(x)`; by soundness each such
`y` is bounded. QED. This is the lemma's last sentence, proved.

## 6. The parabolic Kepler orbit: escape is not positive-speed escape (proved)

The exact parabolic Kepler orbit with nonzero angular momentum has `R -> infinity` and
`R' -> 0`. With `v = tan^2(nu/2) >= 0`, periapsis `r_p > 0`: `R = r_p (1 + v)`,
`h^2 = 2 K r_p`, `R'^2 = 2 K v / (r_p (1 + v)^2)`. The radial identity `R'^2 = 2K/R - h^2/R^2`
and `B = R'^2/2 + h^2/(2R^2) - K/R = 0` hold identically, and `R'^2 <= 2K/(r_p v)` tends to zero
while `R` tends to infinity. So `R -> infinity` does not imply `liminf R' > 0`. This is a two-body
statement; it shows the inference "escape implies positive-speed escape" is false in the class of
Newtonian motions, and the fifth and sixth sorries record the three-body classes (Chazy's `PE`,
GMPS's `OS`) that realize the same absence in the planar three-body problem — outside `U_c`.

Does a parabolic escape fit NOHIT on `U_c`? It is not excluded by NOHIT (the inner pair can stay
bound with its periapsis above one while the third body recedes with `R' -> 0`); the escape leaf's
Lemma A does not apply (it needs `R' >= v > 0`), and no leaf excludes it. Excluding it on `U_c`
is `(PB)`, a sorry.

## 7. Theorem G: the bounded branch is not certifiable by a finite test (new)

This is the new content, and it is methodologically independent of Theorem C.

**Theorem G.** Suppose a finite-horizon rule halts on some `U_c` launch with verdict `S1`, and is
sound for `S1` (it accepts only launches whose orbit is NOHIT and bounded). Then the
non-wandering set of the three-body flow has a nonempty interior in the energy level, i.e.
Herman's question (quoted in c2-m1-c1 section 5, one of the standard open problems on the planar
problem) is answered negatively. Consequently no finite-horizon rule — hence not the window test
— can certify `S1` on a `U_c` launch unless that open question is resolved negatively.

*Proof, in three steps.*

* **Step 1 (Theorem E).** The rule halts on `x` after finitely many queries, so by Theorem E it
  gives the same verdict `S1` on an open cell `C(x)`. By soundness every `y` in `C(x)` is a
  bounded NOHIT launch. So a nonempty **open set of bounded NOHIT launches** exists. The program
  checks that "a sound-and-accepting S1 rule exists" is exactly "a nonempty open bounded cell
  exists" (`a_sound_accepting_S1_rule_is_exactly_a_nonempty_open_bounded_cell`).
* **Step 2 (c2-m1-c1, read).** Restrict to launches of a fixed energy `E0 <= -1/4` inside
  `C(x)` (they fill a nonempty relatively open subset). The section `Sigma` is transverse to the
  flow (`d/dt(Y.V) < 0`), so the flow sweeps the cell to a nonempty **open set `V` of the energy
  level** `H^{-1}(E0)`, and every point of `V` has a bounded NOHIT forward orbit (the tail of a
  bounded launch orbit). `V` is the union over `n` of the closed sets `F_n` of points whose whole
  forward orbit stays in `{diam <= n, gap >= 1/n}`; `V` is a complete metric space, so by Baire
  some `F_n` has an interior `W`. `W` lies in the compact forward-invariant set `R_{n,1/n}`, and
  by the Lemma of [c2-m1-c1](c2-m1-c1-certifying-set-with-interior-is-nonwandering.md) (Liouville
  + Poincaré recurrence) every point of `int R_{n,1/n}` is non-wandering. So the non-wandering set
  has a nonempty interior in the level.
* **Step 3.** The non-wandering set is closed; for a closed set a nonempty interior is not nowhere
  dense. So a nonempty interior is a negative answer to Herman's question
  (`a_nonempty_interior_is_not_nowhere_dense`).

The program collects the chain
(`a_finite_horizon_S1_certificate_resolves_herman`). QED, modulo the three named sorries of
Step 2 and the textbook facts they use (flow box, Baire, Liouville, Poincaré; joins 5 and 7).

**Why this is a different route from Theorem C.** Theorem C is logical and reduces `P` to three
open statements about `U_c`'s launches. Theorem G is analytic and says something unconditional:
whatever `P`'s truth value, the bounded branch `S1` cannot be *certified* by a finite test unless
a known open problem is resolved. So the interface, if it is to be a decision procedure, must
avoid certifying `S1`: it can only certify `S2` (escape), on the escape open set, or fail.

**The dichotomy this leaves (program `the_bounded_branch_of_U_c_is_either_open_or_empty`).** On
`U_c` either

* **(alpha)** some nonempty open set of launches at an energy `E0 <= -1/4` is NOHIT and bounded —
  in which case the non-wandering set has an interior in that level and Herman's question is
  answered negatively; or
* **(beta)** no nonempty open set of `U_c` launches is NOHIT and bounded — in which case no
  finite-horizon rule certifies `S1` anywhere on `U_c`, and the `S1` branch of the interface is
  reachable only by an infinite-horizon (invariant-set) argument, if at all.

Under (beta) the interface `P`, if it holds, does so without any certified bounded launch: its
content is the escape branch `S2` plus the three exclusions of Theorem C.

**What Theorem G does not say.** It does not say `S1` is empty on `U_c`; `P` may hold with `S1`
true and never certified (a bounded orbit is wandering and carries no neighbourhood of bounded
orbits). It does not resolve `(PB)` or `(KM-iv)`, and it does not touch the disjunction
`S1 or S2` — which is sound-certifiable on any cell that holds no parabolic or oscillatory
launch, and whose truth is therefore still exactly Theorem C's three exclusions.

## 8. Consequences for the parent proof

1. **The interface must not be cited as a decision.** "No hit in the window implies S1 or S2" is
   `(LateHit) and (PB) and (KM-iv)` (Theorem C), and by Theorem G its bounded side cannot be
   certified by a finite test. The correct interface is the near-exact leaf's return map `Phi`
   plus KM, with the fate partition of Theorem A.
2. **The only finite open certificate the `U_c` toolkit produces is the escape branch `S2`**, on
   the escape leaf's trapping set `W` (its Lemma A and B, given hypothesis `H`). `W` is a
   sufficient certificate for one fate on one open set; it is not the interface `P`, and reading
   it as a complete decision is what this leaf forbids.
3. **The "exhaustive alternative" that may be cited is five-way**: hit / bounded / positive-speed
   escape / parabolic / oscillatory (Theorem A). Both three-way forms are not exhaustive as
   schemes (section 2), and both the parabolic and the oscillatory classes are open in `U_c`.
4. **The bounded branch must be named `sup R < infinity`**, not "membership in a compact set":
   the orbit in case (O) is unbounded and lies in no compact set (section 3), and the omega-limit
   set's compactness is unproved.
5. **A finite test cannot decide the fate.** `HIT` and `S2` are certifiable; `S1` is obstructed
   (Theorem G); `CLEAR` decides nothing (section 5). A finite certificate of boundedness would
   answer Herman's question negatively.

## 9. Named sorries and program results

`uv run chemlean three_bodies/leaves/h4-k9-uc-all-return-alternatives.chem.py`:

```
three_bodies/leaves/h4-k9-uc-all-return-alternatives.chem.py: not finished (33 theorems; resting 12 on sorry, 8 on assumptions)
```

`uv run chemlean --sorries` lists exactly nine named sorries:

1. `an_open_bounded_cell_gives_the_nonwandering_set_an_interior` — **new**. The c2-m1-c1 analysis
   of Theorem G: flow sweep + Baire + Liouville + Poincaré give the non-wandering set an interior
   in the level from an open set of bounded NOHIT launches.
2. `no_late_hit_clearing_launch_in_U_c` — `(LateHit)`. Open.
3. `no_oscillatory_unbounded_return_launch_in_U_c` — `(KM-iv)` on `U_c`. The heart. Open.
4. `no_parabolic_escape_launch_in_U_c` — `(PB)` on `U_c`. Open, codimension one.
5. `chazy_parabolic_escape_motion_exists_in_the_planar_problem` — Chazy `PE`, read from GMPS
   Theorem 1.1; outside `U_c`.
6. `sitnikov_alekseev_oscillatory_motion_exists` — `OS`, read from GMPS Theorem 1.3; regime
   `Theta >> 1`, outside `U_c`.
7. `the_omega_limit_set_is_nonempty_closed_and_invariant` — textbook, not read.
8. `nohit_implies_global_existence_without_collision` — Painlevé, textbook, not read.
9. `the_gmps_horseshoe_mixes_the_fates_in_every_cell_meeting_X` — read through c2-m1-a4; outside
   `U_c`.

Three more theorems rest (transitively) on these: `the_interface_on_U_c_is_the_three_open_exclusions`,
`a_finite_horizon_S1_certificate_resolves_herman`, and
`the_recurrent_branch_is_recurrence_to_a_compact_set` (12 resting on sorry in all). Everything
else is checked: the fate partition and its truth tables, the state bounds, the exact parabolic
Kepler identities, the strict narrowing of certified escape, the interface equivalence and the
independence of its three conjuncts, the window-output theorem, the use principle with its finite
model, the S1-cell model of Theorem G, and the dichotomy. Seven theorems carry a `given` hypothesis (a
`given` is an implication, not an unchecked case); the eighth theorem counted "on
assumptions", `the_recurrent_branch_is_recurrence_to_a_compact_set`, inherits that status
by calling four of them.
`uv run ruff check` on the program: "All checks passed!".

## 10. Sources, and whether they were read

Read in full this session: [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7;
[H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md),
[CORE-H-k9-uc.md](CORE-H-k9-uc.md);
[r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md);
[r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md);
[r3-k9-uc-uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md);
[h4-k9-uc-exit-trapping-or-return](h4-k9-uc-exit-trapping-or-return.md);
[h4-k9-uc-kick-remainder-exponent](h4-k9-uc-kick-remainder-exponent.md) (header and sections 0
to 1);
[c2-m1-c1-certifying-set-with-interior-is-nonwandering](c2-m1-c1-certifying-set-with-interior-is-nonwandering.md);
[c2-m1-a4-no-open-certificate-near-the-horseshoe](c2-m1-a4-no-open-certificate-near-the-horseshoe.md);
[c2-m1-a5-which-repo-starts-are-in-the-gmps-regime](c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md);
[c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe](c1-c2-finite-horizon-rules-are-defeated-near-a-horseshoe.md);
`chemlean` `docs/specs/language.md` and `docs/specs/every-case.md`.

Read, statements only: GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara), Theorems 1.1
(Chazy's list), 1.3 (OS) and 1.4 (the horseshoe); the regime is masses `m0 != m1`, negative energy
of order one, large total angular momentum `Theta >> 1`, read as outside the low spin of `U_c`.
Nothing here constructs an oscillatory motion in `U_c`. c2-m1-c1's quoted Herman question is read
through that leaf, which read it from web snippets; nothing here rests on the full paper.

Quoted only, nothing rests on them: notes 183 to 187, `general_theorem.chem.py`,
`r3-k9-uc-uc-fall-tracks-kepler.md`, `r3-k9-uc-uc-p0-threshold-computation.md`, the `U_b` leaves,
and the Heggie / Roy-Haddow / Neishtadt / Lazutkin / Gelfreich / Treschev / Petrosky-Broucke
literature.

Textbook, not read: Painlevé's theorem; the omega-limit set is closed and invariant for a complete
collision-free flow; the intermediate value theorem; the Archimedean property; continuous
dependence on initial data; Liouville's theorem; Baire's theorem; the flow box theorem; a compact
subset of a Euclidean space is closed and bounded. A float run is evidence, not proof; no float
run is used here. `general_theorem.chem.py` was not run; full-repo checks belong to the final
judge.

## 11. Joins made by reading (no program checks them)

1. Units, symbols, the conserved `E = eps + rho B - Psi`, and the definition of `U_c`: read
   through r2-g6b and the near-exact leaf, not from note 95.
2. NOHIT means no pair distance reaches one, and the hit size is one; a hit removes a launch from
   the fate analysis, so the first branch of the partition is HIT. Read from the near-exact leaf
   and the escape leaf.
3. S1 = compact motion, S2 = positive-speed escape are the near-exact leaf's labels (its section
   5); both are NOHIT fates. The escape leaf's trapping set is a certificate for S2 and is
   narrower.
4. The escape leaf's Lemma A (trapping) and Lemma B (openness) are read, not re-proved.
5. The c2-m1-c1 Lemma and its Corollaries 3.2 and 5.1 are read, not re-proved. Theorem G's Step 2
   is exactly their argument; its named sorry carries the reading.
6. The kick hypothesis `(H)` and its range are read from the kick leaves; used only to say the
   escape open set is conditional on `(H)`.
7. Painlevé, the omega-limit facts, the intermediate value theorem, the Archimedean property,
   continuous dependence, Liouville, Baire, the flow box: textbook, not read from a source.
8. `R` is smooth along a NOHIT orbit, so `R'` exists everywhere: elementary, by hand.
9. The mass algebra collecting `U0`, `C`, `r0` and the position/velocity bounds of Theorem B: by
   hand (the program checks only the generic scalar steps).
10. The use principle is c1-c2 section 2, re-derived here; the partition convention (S1, S2 are
    NOHIT fates; a hit is the first branch) is read from the near-exact leaf.
11. The window-output theorem of section 5 is a model over the launch kinds; that the kinds are
    exhaustive and disjoint is Theorem A plus the CLEAR/HIT split.
12. The transversality of `Sigma` (`d/dt(Y.V) < 0` at a launch) and the restriction of the
    obstruction to a fixed energy `E0 <= -1/4` (the cell meets every level in its energy range):
    elementary, by hand (join 11 of the program docstring).

## 12. Residuals

* `(LateHit)`, `(PB)`, `(KM-iv)`: open, mutually independent, all-time statements. No
  counterexample (late hitter / parabolic / oscillatory `U_c` launch) is exhibited.
* The c2-m1-c1 analysis of Theorem G: open (flow box, Baire, Liouville, Poincaré), and rests on
  the `(E, L)`-level caveat noted in c2-m1-c1 section 7, item 2.
* Whether the interface conditional `P` is false vs true is exactly `(LateHit)` and `(PB)` and
  `(KM-iv)`; Theorem G narrows only *how* `P` could be decided, not whether it is true.
* Compactness of the omega-limit set of a recurrent NOHIT `U_c` launch is unproved.
* The escape open set is conditional on the escape leaf's hypothesis `H` (the kick lemma).
* GMPS oscillatory motions lie in the `Theta >> 1` regime, outside the low spin of `U_c`, so
  non-exhaustiveness inside `U_c` is not settled here.
* Degenerate `U_c` cases (grazing launch, tangential section, circular inner pair) are not
  settled.

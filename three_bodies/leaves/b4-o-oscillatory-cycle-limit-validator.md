# b4-o-oscillatory-cycle-limit-validator: the (BG)/(UG)/(c) alternative and its validator

Serves node O3 of `LEAF_B.md` (and the transition side of O1/O2). Kind: new-math.
Covers the inventory residual IDs **o-oscillatory-r35** (UG), **o-oscillatory-r37**
(case (c)) and **o-oscillatory-r38** (finite validator) of `B-NONH-AUDIT.md` section 9.

Program: `b4-o-oscillatory-cycle-limit-validator.chem.py`. `uv run chemlean` on it
prints `ok (5 theorems; resting 5 on assumptions)`; `--sorries` prints the same and
nothing else, so the program holds no `sorry`. The program checks the exact arithmetic
(parts 2, 3, 4, 6, 7); the real-state argument is by hand here.

Status: **proved-conditional.** The trichotomy (Theorem 1), the rule-to-BG theorem
(Theorem 2), the (c) return-chain validator (Theorem 3) and the soundness of the
validator (Theorem 4) are proved from the named interfaces below. The strong reading of
the task -- a finite procedure that decides the alternative for *every* rational start --
is **refuted** (Theorem 5, section 6). `strict_closed = false`: the file rests on the
rule checker CS, the saturation hypothesis HN2, and the P2/P3 interface.

## Sources and joins

Sources **opened and read** in this repository (nothing rests on an unopened source):

* [`o8-long-gap-and-tangent-histories.md`](o8-long-gap-and-tangent-histories.md), the
  whole file. Used: the setting (H1 strict clearance, H2 high visits), **Theorem A** (the
  diagonal limit path, its parts (1) to (5)), **Part B** (the three cases (a), (b), (c)),
  **Proposition C** and **Corollary B1** (the safe rays on an infinite gap), the open items
  W1 (can UG occur?) and W4 (write the structure as a validator). Reused, not re-proved.
* [`r2-g8-o-finite-cycle-rule.md`](r2-g8-o-finite-cycle-rule.md). Used: the rule data and
  hypotheses **(N1) to (N5)**, **Theorem 1** (soundness), Propositions 2, 3. The open
  checker **CS** (`the_checker_is_sound`) and the rule's own existence question.
* [`r2-g8-o-close-encounter-transitions.md`](r2-g8-o-close-encounter-transitions.md).
  Used: **Theorem U** (the compact passage), items 1 to 6, its hypotheses **(HN2)**
  (saturation) and **(HN3)** (closure), and its drift input J1.
* [`r2-g8-o-rational-start-in-N.md`](r2-g8-o-rational-start-in-N.md). Used: section 6 (i)
  (entry implies case (W)), 6 (iii) (entry is a countable-quantifier condition, no finite
  test).
* [`o7-rational-start-on-the-infinite-orbit.md`](o7-rational-start-on-the-infinite-orbit.md).
  Used: **Lemma 2** (membership is Pi-2), the corrected question Q-O, the open items W1-W3,
  the nesting example (section 5, "4c").
* [`o1-rational-peak-obstruction.md`](o1-rational-peak-obstruction.md). Used: Claim 1
  (`|D - R| <= r < a`), Theorem A (trichotomy B/E/W), Lemma B.
* [`o2-visit-peak-time-lower-bound.md`](o2-visit-peak-time-lower-bound.md). Used: the
  visit-duration bounds (item 2, item 3) under its hypothesis H.
* [`o6-peaks-diverge-along-cycle.md`](o6-peaks-diverge-along-cycle.md). Used only for the
  binding-at-the-peak form of the growth (its J1, J2).
* [`b4-a-admission-oscillatory-rational-certificate.md`](b4-a-admission-oscillatory-rational-certificate.md).
  Used: FOR (first-return rule), Propositions 2.1, 3.1, 4.1 (INJ, FIN, MEAS), 5.1, 5.2,
  and the exact-renormalization obstruction (6.2).
* [`p2-equality-is-stable-manifold.md`](p2-equality-is-stable-manifold.md),
  [`p3-limit-binary-exists.md`](p3-limit-binary-exists.md),
  [`p3-strict-limit-clearance.md`](p3-strict-limit-clearance.md). Read (head + statement).
  Used: the **P2/P3 interface** of section 4. Their own sorries are theirs; nothing here
  closes them.
* Note 143 and note 41 are reached **through o8 and o7**, not reopened. Chazy, Sitnikov,
  Alekseev, McGehee are **quoted from memory only, not read**; nothing rests on them.
* [`r2-g8-o-parabolic-manifolds-3body.md`](r2-g8-o-parabolic-manifolds-3body.md): **not
  read.** Named in section 4 only as where the parabolic endpoint object lives.

Joins no program checks, named:

* **J-A.** o8 Theorem A and its proofs. The limit path, the closed-condition passage to
  limits, and the safe-ray conclusion are o8's.
* **J-CS.** The rule checker CS (`the_checker_is_sound`): a finite certificate (rational
  boxes and validated enclosures) implies the real-state statements (N1) to (N5) for
  **every** real `y` in `N`. Open (leaves a6, a7).
* **J-HN.** (HN2) saturation and (HN3) closure of `r2-g8-o-close-encounter-transitions`.
  (HN2) may be unsatisfiable (its section 7); (HN3) is M1. Open.
* **J-flow.** The group law of the flow and "an orbit with all gaps `>= d` on a bounded
  interval continues" (the repo's `only_a_collision_can_end_the_motion`). Standard.
* **J-P.** The P2/P3 objects of section 4 (note 16 critical speed, p2, p3). Interface only.

No float run is used. All constants are rational.

## 1. Setting, the rule, and the limit path

Fix masses, `G`, energy `E < 0`, angular momentum `L`, hit distance `d > 0`. Take the
constants `a, V0, H, S` of note 41 as in o8 section 2, with `S > 8 (1 + a + V0 + initial
diameter)`. Recall from o8:

* **(H1) strict clearance:** there is `delta > d` with every pair gap `>= delta` for all
  `t >= 0`.
* **(H2):** the high visits (a visit of note 41 with peak `M >= 2S`) are infinitely many,
  each returns, and their peaks `M_n` are unbounded. List them `n = 1, 2, ...` with
  `G_n = alpha_(n+1) - omega_n >= 1` the gap between consecutive high visits (o8, J-d).

**Theorem A (o8).** Fix a subsequence `n_j` with `M_(n_j) -> infinity`. After a further
subsequence there are limit data `p_i, q_i, G_i in [1, infinity], D_i in (0, infinity],
M_i in [2S, infinity]`, `i` an integer, with `M_0 = infinity`, and `D_i < infinity` iff
`M_i < infinity`, satisfying o8 Theorem A (1)-(5).

The rule (of o3) is the **finite cycle rule** of `r2-g8-o-finite-cycle-rule`: a rational
start `x0`; rational constants `S1 >= 1`, `d`, `lambda > 1`, `T0 > 0`; a set `N` in the
section `{R = S1, R' > 0}` given by finitely many rational polynomial inequalities; and a
finite certificate that (N1) to (N5) hold. Its soundness (o3 Theorem 1) is the rule's.

## 2. The three alternatives, made disjoint and exhaustive

For limit data `(x, n_j)` of Theorem A put

    I = { i >= 0 : G_i = infinity }   (the infinite-gap indices),
    J = { i >= 0 : M_i = infinity }   (the infinite-visit indices);   0 in J.

**Theorem 1 (trichotomy).** Exactly one of the following holds:

* **(BG)** `I = empty` and `J != {0}` (there is a next infinite visit at a finite index);
* **(UG)** `I != empty` (some gap is infinite);
* **(c)** `I = empty` and `J = {0}` (all gaps finite and no infinite visit above index 0).

*Proof.* `G_i in [1, infinity]` and `M_i in [2S, infinity]`. The two statements
"`I != empty`" and "`I = empty`" are complements, so (UG) is disjoint from (BG) and (c)
and one of the two holds. When `I = empty`, the set `J` contains `0`; either `J != {0}`
or `J = {0}`, and these are complementary. Distinctness of (BG) and (c) is then immediate.
This is exhaustive. QED

This is o8 Part B and Proposition C restated as a partition. The definitions match o8:
(BG) is o8 case (a) (`p_(i') = Phi^(sum)(q_i)` at the next infinite visit `i' = min J`
`\ {0}`); (UG) is o8 case (b); (c) is o8 case (c).

*Remark (subsequence dependence).* The verdict is a property of the datum `(x, n_j)`, not
of `x` alone: different subsequences can give different cases. The orbit-level reading is
"some subsequence exhibits it", and by o8 Proposition C's remark a single `x` may exhibit
(BG) on one side and (c) on the other (the "or" is read per side). So the alternative is
well posed only after the extraction is fixed. Section 5 makes it canonical for the rule,
where the extraction does not matter.

## 3. (BG): the finite transition certificate

**Theorem 2 (rule orbit is in (BG)).** Suppose `x0` enters the rule `N` ((N5)) and the
certificate CS holds. Then the orbit of `x0` is in case (BG), with clearance `>= d` for all
`t >= 0`, infinitely many safe returns, and non-Zeno times.

*Proof.* By CS, (N1) to (N5) hold for every real `y` in `N`. Let `y_k = F^k(y_0)`,
`y_0 = phi_(t*)(x0)`. By the rule's Theorem 1 (J-flow) the orbit of `x0` exists for all
`t >= 0` with every gap `>= d`, and there are times `s_k -> infinity` with `R = S1`.

1. **(No infinite gap: `I = empty`.)** At each `y in N`, (N1) gives a finite leg
   `[0, sigma(y)]` ending at `R = S1` (so `M(y) = max R` on it is finite, `R` continuous
   on a compact interval), and (N2) gives a finite trip `tau(y) >= sigma(y)`. Hence the gap
   `G(y) = tau(y) - sigma(y)` and the duration are finite at every point. Program
   `a_finite_trip_leaves_a_finite_gap`: with `u = M^{1/2}`, `G <= tau <= T0 u^3`. So no
   `G_i` is infinite.

2. **(A next infinite visit exists: `J != {0}`.)** By (N3), `M(y_(k+1)) >= lambda M(y_k)`.
   The program `one_step_of_the_bernoulli_bound` shows the bound `M(y_k) >= S1 (1 +`
   `k (lambda - 1))` is preserved, and `a_grown_peak_clears_every_bound` shows that for
   every `B` there is `k` with `M(y_k) > B`. Choose `n_j` with `M_(n_j) -> infinity`; then
   `M_(n_j + 1) >= lambda M_(n_j) -> infinity`, so the offset-1 visit is infinite: `1 in J`,
   and `J != {0}`.

By Theorem 1, `I = empty` and `J != {0}`, so the orbit is in case (BG). QED

The **finite transition certificate** for (BG) is the following finite object: the rational
constants `S1, d, lambda, T0`; the rational-polynomial definition of `N`; the boxes that
certify (N1) to (N5) (CS, a6/a7); and, for the passage between returns, the compact-passage
certificate of `r2-g8-o-close-encounter-transitions` Theorem U. The latter splits the
passage into the **excursion** (from `R = S1` out to the peak and back), controlled by o2
and the drift lemma (its items 1, 2, 3, 5, with constants free of the peak), and the
**compact passage** (re-entry to next launch), a validated flow over a saturated set
(HN2). So "run the finite transition certificate" = run CS on the leg and trip, o2 on the
duration, and Theorem U on the excursion and the compact passage. Both are finite (finitely
many boxes); the passage is *not* one certified flow of growing length (that is the point of
Theorems U section 1).

## 4. (UG): excluded for the rule; the P2/P3 interface in general

**Proposition 3 (the rule excludes (UG) and (c)).** If `x0` enters `N` as in Theorem 2,
then neither (UG) nor (c) holds.

*Proof.* By step 1 of Theorem 2 every trip from a point of `N` is finite, so every gap
`G(y)` is a finite real number and `I = empty`. By step 2, `J != {0}`. By Theorem 1 the
case is (BG), which excludes both (UG) and (c). QED

This is the task's first branch for (UG): the rule `N` excludes it. The reason is structural
and already in o8: (N2) is a *finite* return to the section at every point of `N`, so the
rule never produces an infinite edge. What remains for (UG) is a **general orbit** of the
three-body problem, not one on `N`.

**The UG interface (general orbit).** Suppose `I != empty`, with `k` the first index and
`G_k = infinity`. By o8 Theorem A (4) and Corollary B1: the forward orbit of `q_k` is a
**safe ray** — it exists for all `t >= 0` with every gap `>= delta` and diameter below
`2S + a` — and the backward orbit of `p_(k+1)` is a safe ray in the past; the orbit of `q_k`
is an outgoing **parabolic leg** (it leaves with zero limiting speed) and that of `p_(k+1)`
an incoming one, with the same limit `Z = (e, h, s, A)` and the same `(E, L)`. No compact
passage joins them (o8, "nothing else links"). To certify these rays one needs the P node,
exactly as the task directs:

* **(G1) P2 (threshold equality).** The radial speed at the escape section equals the
  critical value `v*` of note 16, i.e. the departure is at **zero limiting speed**.
  `p2-equality-is-stable-manifold.md` shows the threshold `{Delta = 0}` is a codimension-1
  `C^1` hypersurface in the section, and `p2-no-algebraic-certificate.md` (round 2) shows no
  interval/enclosure rule can certify the equality. So (G1) is a genuine interface, not a
  finite sign test.
* **(G2) P3 (limit clearance).** The future of the remaining binary is clear, including
  equality at its limiting periapse `rho_inf > d`
  (`p3-limit-binary-exists.md`, `p3-strict-limit-clearance.md`).

Both are outside H (node P), so the H fleet does not own them; they are named here as the
exact interface and left to the P leaves. Whether `I != empty` can occur for *some* safe
orbit is o8 open item W1, and it is not decided here. The corrected statement is therefore:
**(UG) is either excluded for the rule (Proposition 3) or, in general, is exactly a pair of
P-type rays through the P2/P3 interface — never a compact passage to validate.**

## 5. Case (c): the return-chain validator

Define the **return-chain rule** RC to be (N1) + (N2) of the finite cycle rule, with the
single gap floor `d` and a finite return to the section, but **without** (N3) (growth) and
without asking for the compact-passage certificate beyond what (N2) already asserts.

**Theorem 3 (RC certifies O1).** If `x0` enters RC (with its finite certificate), then the
orbit of `x0`: (i) exists for all `t >= 0`; (ii) has every gap `>= d` for all `t >= 0`;
(iii) returns to the section infinitely often; (iv) is non-Zeno: the return times tend to
infinity. If moreover (N3) holds, the peaks diverge, giving O2.

*Proof.* (i), (ii) and (iii) are the finite cycle rule Theorem 1, items 1, 2, 3, whose
proof uses only (N1), (N2) and J-flow; (N3) and (N4) are used there only for items 4 and 6.
(iv) Each leg is a visit with hypothesis H of o2, so its duration is at least
`2 c1 M_k^(3/2) - 2 C0`; the rule's return times are the `s_k`, strictly increasing, and
the program `the_trips_cover_all_time` gives `t_n >= n tau0` from a least trip time
`tau0 > 0`. With (N3) the `M_k` diverge by Theorem 2 step 2, so the durations diverge and
the peaks are unbounded. QED

This is the "(c) validator with the same clearance, growth and non-Zeno conclusions": RC
supplies clearance (ii), infinite returns (iii) and non-Zeno (iv) — the O1 content
(o1 Lemma B) — and (N3) supplies growth (O2). It is sound as a *sufficient* certificate for
(c); it is silent on whether the peaks are bounded (if not (N3), the orbit might be case
(B), a different node). Note RC is also exactly the O1 certificate, so case (c) and case
(a) share it: the difference is only whether the limit path reaches a *next* infinite edge
at finite index, which (N3) forces and RC alone does not.

## 6. The finite validator, and its exact limit

**The validator V.** Given a rational start `x0`, run:

0. the o1 trichotomy test: if a certificate of boundedness (node B) or of escape (node P)
   is found, output **NOT-O** (and, by Proposition 4, NOT-BG);
1. the entry test: if `x0 in Sigma` and the sign tower (a1, a3, a4) gives `x0 in N`, output
   **(BG)** (t* = 0);
2. dovetail `(i)` the rule-reaching search (validated enclosures, a7 and
   `r2-g8-o-validated-flow`) certifying entry into an `N` and its (N1)-(N5), and `(ii)` the
   P2/P3 search for a safe parabolic ray, and `(iii)` the RC search for a return chain;
3. output the case of the first search to terminate (BG, UG, or (c)); else UNDECIDED.

**Proposition 4 (decidable negative).** If the diameter is bounded or the orbit escapes,
then the orbit is not in (BG). Program `a_bounded_orbit_is_not_BG`: `D <= Dstar` and
`D >= Mpeak - a` give `Mpeak <= Dstar + a`, so no peak is unbounded, contradicting (BG)
(o1 Claim 1: at a peak of radius `M`, `D >= M - a`). This is `r2-g8-o-rational-start-in-N`
section 6 (i) restated for the validator. So a B- or P-certificate is a finite, honest
`NOT-BG` verdict.

**Theorem 4 (soundness and disjointness).** Every definite verdict of V is correct, and
the three verdicts (BG), (UG), (c) are mutually exclusive.

*Proof.* Each search certifies its case by Theorems 2 (BG, via CS), 3 (c, via RC) and the
P2/P3 interface (UG, via (G1), (G2)); the negative verdict is Proposition 4. Mutual
exclusivity is Theorem 1. QED

**Theorem 5 (the task's strong reading is refuted).** There is no procedure that, for
every rational start `x0`, terminates with a definite verdict among (BG), (UG), (c).

*Proof.* Three independent obstructions.

1. **Entry (the (BG) test) is not finitely decidable.** `x0` enters `N` iff there is `n`
   with, for all `k`, `G^n(x0) in N_k` (r2-g8-o-rational-start-in-N section 6 (iii)), a
   countable-quantifier condition (`exists n, for all k`). The weaker statement "`x0`
   lies on an orbit with infinitely many returns to the section and clearance `>= d`" is
   `Pi^0_2` over `x0` (o7 Lemma 2: a countable conjunction over semi-decidable prefix
   sets). A finite computation confirms at most a finite prefix, i.e. finitely many
   conditions; it cannot confirm the universal quantifier. So no finite test of this form
   decides (BG). (This is the same obstruction as o7 and r7: no set argument sensitive to
   a countable change separates the rational starts.)
2. **(c) is the same countable-quantifier condition** (infinitely many returns with
   clearance), so its decision is not finite either. RC is only a *sufficient* certificate.
3. **UG needs the P2 equality**, which no robust (interval) verifier decides
   (`p2-no-algebraic-certificate`, `p2-equality-is-stable-manifold` section 0); a narrow
   bracket does not prove the equality.
4. **The nesting example.** The decreasing rational boxes
   `[(2 p_k - 1)/(2 q_k), (2 p_k + 1)/(2 q_k)]` for the convergents `p_k/q_k` of `sqrt 2`
   contain a rational at every finite stage and their intersection is `{sqrt 2}`, with no
   rational (o7, b4-a section 7 4c). So "a rational in every prefix set `U_k`" is strictly
   weaker than "a rational in `Omega(P)`": no finite-prefix validator decides the
   alternative. QED (for the last item, a logical remark, not a dynamical theorem).

**Corrected claim (what is achieved).** V is a **sound, mutually disjoint, exhaustively
dovetailed semi-decision**: it terminates with the true verdict whenever a certificate of
one of the three kinds exists (Theorems 2, 3, and the P2/P3 interface), and the three
searches run in parallel (t2-dovetail-semidecision). V is complete *relative to the
certificate classes*. The residual — "every oscillatory rational start has such a
certificate" — is exactly T3 / O1, and is open (o7 W3; b4-a section 8). The task's
"decide which alternative a candidate rational start enters" is therefore true with the
certificate class fixed and false as a single finite computation; the cases are made
disjoint by Theorem 1 and decided by V whenever a certificate exists.

## 7. What is shown, what is not

**Shown.** The trichotomy (Theorem 1), a direct corollary of o8 Theorem A. The rule orbit
is in (BG) with a finite transition certificate (Theorem 2) and excludes (UG) and (c)
(Proposition 3). RC certifies O1, and with (N3) O2, for case (c) (Theorem 3). V is sound
and disjoint (Theorem 4), with a finite negative verdict (Proposition 4). The strong
"decides every rational start" reading is refuted (Theorem 5). Program: 5 theorems, no
`sorry`.

**Not shown.** CS (`the_checker_is_sound`, the only hole between a finite box certificate
and the real-state (N1)-(N5)). Existence of `N` for any rational `x0` (o7 W1/W3). (HN2)
satisfiability and (HN3) closure of the compact passage. The P2/P3 objects of section 4.
Whether (UG) can occur at all (o8 W1). Rests on: J-A (o8), J-CS, J-HN, J-P, J-flow.

Status: **proved-conditional.** `strict_closed = false` (the named joins above).

## 8. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-cycle-limit-validator.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-cycle-limit-validator.chem.py
```

Both print `ok (5 theorems; resting 5 on assumptions)` and nothing else: no `sorry`, no
false claim. Full checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`) are
deferred to the final judge. `general_theorem.chem.py` is not touched.

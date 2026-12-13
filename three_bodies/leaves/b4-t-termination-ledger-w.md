# b4-t-termination-ledger-w: class W of the T1 soundness ledger (the exact infinite itinerary)

Group **t-termination**, strategy "T1 soundness ledger and clearance". Class **W** is the four
ledger rows **`O1.ITINERARY`, `O1.RETURNS`, `O2.PEAKS_UNBOUNDED`, `O3.TRANSITIONS`** of
[t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 6, and it is inventory residual
**t-termination-r8** (the `r1-r9` index line of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10).
It serves node **T1** of [LEAF_B.md](../../LEAF_B.md). Program:
[b4-t-termination-ledger-w.chem.py](b4-t-termination-ledger-w.chem.py) (`uv run chemlean`:
`not finished (18 theorems; resting 3 on sorry, 3 on assumptions)`; `--sorries` lists the three
named sorries; `ruff check` and `ruff format --check` clean; the three `@main` lines are the ones
in the program comment).

## Status

**reduced (scope-corrected). `strict_closed = false`. No node closes; no rational start is decided
either way.** This rewrite does **not** repeat the earlier reduction. The earlier leaf reduced class
W to the single statement `(S')` ("W-exist, for every rational O start, iff `(S')`"). That is
**wrong in its scope**: `(S')` is an existence statement, and the class-W words name **three**
different obligations, not one. The new content:

* **The three obligations, separated (section 1).** `LEAF_B.md` defines
  **T1** = "every accepted certificate implies its stated answer" (soundness) and
  **T3** = "at least one valid certificate exists for every input" (coverage,
  `CONTINUE.md` c4: "T3: a certificate for every input"). The class-W object is shared, but the
  **T1** obligation of class W is the **soundness** `W-sound`, and the **T3** obligation is the
  **coverage**.
* **W-sound is the T1 obligation, and it is supplied (section 2).** A valid rule gives all four
  rows, by the composition of [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) Theorem 1
  with [b4-o-oscillatory-cycle-rational-entry](b4-o-oscillatory-cycle-rational-entry.md) Theorem A;
  its two arithmetic steps are checked exactly. **No existence/coverage is needed for T1.** The
  residue of class W for T1 is the shared checker `CS`.
* **The earlier "iff" is refuted as stated (section 3).** What the earlier proof actually
  establishes is `(S') <=> {x : x has an accepted rule} != empty` (Theorem 3.1). The stated
  "for every rational O start" needs coverage, which is not `(S')`.
* **Coverage is not `(S')` (section 4).** With W-sound, coverage is exactly
  "the certified set equals the oscillatory set on `Q^n`", while `(S')` is only "the certified set
  is nonempty". A rule's reach is one forward orbit (section 5). So an accepted rule exists for
  **some** rational O start does not give one for **every** rational O start.
* **Coverage is T3-on-O, and it has a precise (conditional) obstruction (section 6).** Coverage
  is the completeness half of T3-on-O. Under reduced Herman on the level `W`, at a rational start
  with `V_x = W`, the semialgebraic rule set `N` has local dimension at most `dim W - 2`
  ([c4-t3-s3-l4](c4-t3-s3-l4-stable-proof-implies-not-herman.md) Theorem 4): the certificate cannot
  be a stable (open-in-`Sigma`) rule there. This is the fleet's own type-(iii) obstruction, applied
  to class W, whose acceptance set is exactly the semialgebraic set `N`.

The supporting facts of the earlier leaf (independence of the four rows, the finite-prefix
impossibility, the Cantor/coding obstruction, the level dichotomy) are kept (section 7); none is
weakened. The `S+`/clearance accounting is corrected (section 8).

## Sources, and whether they were read

"Read" means opened and read on this branch; "quoted" means only named.

| Source | Status |
| --- | --- |
| [`LEAF_B.md`](../../LEAF_B.md) (tree; rows O1-O3, T1, T3), [`CONTINUE.md`](../../CONTINUE.md) (the hard core c4), [`leaves/README.md`](README.md), [`ROUND2.md`](ROUND2.md) (node g8-o, node g9-t3, the ranked hard core) | **read** (the rows, tree and c4; the O-side and T3-side entries re-checked against the leaves). Nothing rests on a stale status word. |
| [`CORE-c4-t3.md`](CORE-c4-t3.md), all of it | **read in full** (the three strategies S1-S3, the coverage reduction Theorem A of `r2-g9-t3-coverage-reduction` in section 1, the semialgebraic-verifier obstruction in sections 2 and 4.1). |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md) (all, esp. sections 1, 5, 6) | **read in full** (the ledger dialectic: T1 = S+, the seven classes, class W as O1.ITINERARY/O1.RETURNS/O2.PEAKS_UNBOUNDED/O3.TRANSITIONS). |
| [b4-t-termination-ledger-l](b4-t-termination-ledger-l.md), [-rt](b4-t-termination-ledger-rt.md), [-z](b4-t-termination-ledger-z.md), [-e](b4-t-termination-ledger-e.md) | **read in full** (the sibling classes, for the shape of a class leaf). |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read in full** (the rule `(N1)`-`(N5)`, Theorem 1 items 1-6, Propositions 2-3, section 6). |
| [b4-o-oscillatory-cycle-rational-entry](b4-o-oscillatory-cycle-rational-entry.md) | **read in full** (Theorem A, Lemma L, corrections C1-C3, the open core `r44`). |
| [b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md) | **read in full** (Theorems 1-9: coverage `r59` + transitions `r60`, stated as `(S')`; the `Pi_2` entry; the semiconjugacy). |
| [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md) | **read in full** (Theorems A, B, C; the semialgebraic/Markov reformulation; the GMPS section). |
| [b4-o-oscillatory-a1-rational-start](b4-o-oscillatory-a1-rational-start.md) | **read in full** (`(S)`/`(S')`; Prop. 3.1, the semialgebraicity no-go; Prop. 5.1, the soft routes are blind). |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read in full** (Q-O, Q-Omega; Lemma 1 measure-blind; Lemma 2 `Pi_2`; Lemmas 3-4, Cor. 5). |
| [c4-t3-s3-l4-stable-proof-implies-not-herman](c4-t3-s3-l4-stable-proof-implies-not-herman.md) | **read in full** (Theorems 1-4; Corollary 3; the corrections `V_x = W` and the strictness convention; J-W, J-SA, J-flow). |
| [b4-t-termination-soundness-ledger](b4-t-termination-soundness-ledger.md), [-clearance](b4-t-termination-soundness-ledger-clearance.md) | header, status and the cited sections. |
| `chemlean/docs/specs/language.md` and `every-case.md` | **read** (for the checked programs). |
| Chazy, Alekseev, Sitnikov, Moser, McGehee, GMPS, Herman, Julliard-Tosel, Bochnak-Coste-Roy | **quoted, not read** (through the leaves above). Nothing here rests on their wording except through a leaf that read them, where marked. |

No outside paper is read in this leaf. No float run is used in any claim; every number in the
program is an exact `Fraction`, a finite boolean, or `repeats`.

## Joins made by reading, and sources (no program checks them)

* **J-ASSEMBLY.** [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) Theorem 1 (items 1-6)
  and [b4-o-oscillatory-cycle-rational-entry](b4-o-oscillatory-cycle-rational-entry.md) Theorem A:
  a rule with `(N1)`-`(N5)` gives O1-O3 for the orbit of `x0`. Read, not re-derived. Used in W-sound.
* **J-CS.** The checker soundness `CS` (a finite certificate implies `(N1)`-`(N5)` over the real set
  `N`) of `r2-g8-o-finite-cycle-rule` / [b4-o-oscillatory-a2-invariant-rule](b4-o-oscillatory-a2-invariant-rule.md)
  (over `a6`/`a7`, Q1-Q4). Read; open in its own leaves. It is the residue of class W for T1.
* **J-COV.** [CORE-c4-t3.md](CORE-c4-t3.md) section 1 (`r2-g9-t3-coverage-reduction` Theorem A):
  coverage is the same as a program that halts on every `x in X` and returns its kind, the same as
  B, P, O each `Delta_1` relative to `X`. So `coverage(V_SWINGING)` is the completeness half of
  T3-on-O. Read.
* **J-HERM.** [c4-t3-s3-l4](c4-t3-s3-l4-stable-proof-implies-not-herman.md) Theorem 4: under
  Herman on the joint level `W` (its `H_A`), a semialgebraic acceptance set with `S cap W <= A_O`
  at a start `x` with `V_x = W` has local dimension at most `dim W - 2`. Read; conditional there on
  the open Herman hypothesis, on `(Zmeas)` for kind O (its section 6), on `J-W`, `J-SA`, `J-flow`
  (quoted textbook), and on the (open) existence of a rational `x` with `V_x = W`.
* **J-PI2.** [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md)
  Lemma 2: membership in `Osc` is `Pi_2` over the start. Read.
* **J-CANTOR/J-SEMI.** [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md)
  J-semi (a semialgebraic set has finitely many components; Bochnak-Coste-Roy, quoted) and the
  GMPS/Moeckel sets are Cantor sets (`c2-m1-a3`, `c2-m1-a4`, statements read; GMPS proofs **not
  read**). Read, not re-proved.
* **J-SHIFT.** [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) section 2a: a one-sided
  conjugacy is impossible; the available relation is a non-injective semiconjugacy. Read.
* **J-NULL.** [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) Theorem 1: a growth rule
  set is null of flux measure and has no interior. Read, not re-proved.
* **J-FLOW/J-NOHIT.** The true orbit is the flow of the Newtonian ODE; `NOHIT(x, d)` is
  `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py` line 11). Used only in the words
  of the rows.

## 1. The lemma, and the three obligations it names

Fix rational masses `m_i > 0`, `G = 1`, a rational hit distance `d > 0`, and the outer section
`Sigma = {R = S1, R' > 0}` in the far Jacobi variable (`R` = distance of the third body to the
centre of the strictly nearest pair; `S1 >= 1` rational). An exact rational start is a tuple of
rationals (masses, positions, velocities, centre of mass at rest); `phi_t` is the three-body flow,
defined while every gap is positive.

**The class-W rule** (the certificate object, `r2-g8-o-finite-cycle-rule` section 2, in its
first-return form `(N2')`): a tuple `Rl = (x0, S1, d, lambda, T0, N)` where `x0` is an exact
rational state; `S1 >= 1`, `d > 0`, `lambda > 1`, `T0 >= 3/2` are rational; `N` is a set in `Sigma`
defined by **finitely many rational polynomial inequalities**; and finite rational certificates
that, with `F(y) = phi_{tau(y)}(y)` the first return to `N`:

* **(N1)** every `y in N` has a leg to `R = S1` with `C^2` turn radius `R` and peak `M(y)`;
* **(N2)** every `y in N` has `F(y) in N`, the flow of `y` existing on `[0, tau(y)]`, and **every
  pair distance `>= d` on `[0, tau(y)]`**;
* **(N3)** `M(F y) >= lambda M(y)` for every `y in N`;
* **(N4)** `tau(y) <= T0 M(y)^(3/2)` for every `y in N`;
* **(N5)** there is `t* >= 0` with `phi_{t*}(x0) in N` (and `t* = 0` when `x0 in N`).

`Accept(Rl)` is the checker (`CS`); a certificate is a finite rational object (program section 2).

**The class-W words carry three obligations.** `LEAF_B.md` separates them across two nodes:

1. **SOUNDNESS** (node **T1**): if `V_SWINGING` accepts `(x, w)` with a valid rule, then all four
   rows hold for the orbit of `x`. This is **W-sound**. It is a statement about every accepted
   pair, and it is what the T1 ledger needs.
2. **EXISTENCE** `(S')`: **some** rational `x0` carries an accepted rule (the certified set is
   nonempty).
3. **COVERAGE** (node **T3**): **every** rational O start carries an accepted rule (the certified
   set equals the oscillatory set). `LEAF_B.md` T3: "Prove that at least one valid certificate
   exists for every input."

The earlier leaf merged (2) and (3) and reduced both to `(S')`; the rest of this leaf separates
them and pins each.

## 2. W-sound: the T1 obligation, supplied

**Theorem (W-sound).** Let `x0` be an exact rational start with `phi_{t*}(x0) in N` for an accepted
rule `Rl`, and let `X` be the true orbit of `x0`. Then

1. `X` exists for all `t >= 0`, every pair distance is `>= d` for all `t >= 0`, and
   `X(t_k) = F^k(phi_{t*}(x0)) in N` for every `k`;
2. there are section return times `s_0 < s_1 < ...` with `R = S1` at each and `s_k -> infinity`;
3. the trip peaks obey `M_k >= S1 (1 + k (lambda - 1))` and `F^k` has `limsup` size infinity;
4. every compact transition of `X` keeps all gaps `>= d`, and the pair identity at each launch is
   decided by the route output.

*Proof.* Items 1-3 are Theorem 1 of [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md)
(items 1-6), read and applied to `x0`. Item 4 is that rule's item 2 and section 7 ((N2) is the
clearance on every trip, and only one leg needs a fixed strictly nearest pair; a change of the
nearest pair is carried by the Jacobi reparametrisation of the next leg, with the factor applied
once and not compounded — [b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md)
Theorems 6-7). This is J-ASSEMBLY. The two arithmetic steps of items 2-3 are checked in the
program:

* **peak growth** (`the_peaks_grow_at_least_linearly_with_the_trip_index`): `(N3)` gives one
  Bernoulli step `M_(k+1) >= S1 (1 + (k+1)(lambda-1))` from `M_k >= S1 (1 + k(lambda-1))`, so
  `M_k -> infinity`: the **O2** conclusion;
* **return times** (`the_return_times_add_up_to_infinity`, `the_return_times_pass_every_bound`):
  each trip lasts at least `s n - c` with `s > 0` (o2: at least `(3/2) M^(3/2) - 5 S1^(3/2)`), and
  by `repeats` the running launch time is `t_n >= (s/2)(n^2 - n) - c n -> infinity`: no Zeno orbit
  satisfies the rule, which is the **O1.RETURNS** content. ∎

**What this gives for T1.** `S(V_SWINGING)` is: an accepted `(x, w)` for the O verifier yields O1,
O2, O3 for the orbit of `x`. W-sound supplies exactly that, from the accepted rule alone. The
**only** non-open input is `CS` (J-CS): the residual obligation of class W for T1 is the shared
checker, **not** `(S')` and **not** coverage. In the ledger's own words (`t1-hypothesis-ledger`
section 5), the four class-W rows are discharged by the accepted rule; the rule's existence for the
*particular* accepted `x` is what the verifier's acceptance already provides.

**What W-sound is *not*.** (i) It is not the existence/coverage half. (ii) It does not show that the
promise reading `S(V)` alone suffices for D: the refutation of `t1-hypothesis-ledger` Lemma 4 (the
`V_BAD` verifier) stands, and D needs the total reading `S+ = S and C`; the clearance
`C(V_SWINGING)` is a clause of W (section 8).

## 3. The earlier reduction, and its scope error

The earlier leaf proved (in its section 4) a biconditional whose two halves are these:

* (⇒) an accepted class-W certificate **is** a rule with `(N1)`-`(N5)` and the entry clause
  `(N5)`; reading its fields gives `(S')`. So `[there is an accepted certificate] => (S')`.
* (⇐) given `(S')`, `Accept(Rl)` holds on the tuple of `(S')`, and W-sound gives the four rows for
  the orbit of the `(S')`-witness `x0`. So `(S') => [the x0 of (S') has an accepted certificate]`.

**Theorem 3.1 (the honest equivalence; what was actually shown).**

> `(S')` **iff** `{x in Q^n : x has an accepted class-W rule}` is nonempty.

*Proof.* The two halvings above. ∎ (Hand; the ⇒ is definitional unpacking, the ⇐ is J-ASSEMBLY.)

**Correction.** The earlier leaf stated this as "for **every** exact rational start `x0` ... of kind
O, an accepted certificate exists **iff** `(S')`". Under either reading this fails:

* read per-`x0` ("for each fixed O start `x0`: cert-for-`x0` iff `(S')`"), the **(⇐)** is wrong:
  `(S')` gives a certificate for the `(S')`-witness only, not for an arbitrary O start;
* read as "[for every O start, cert] iff `(S')`", the **(⇐)** is wrong for the same reason.

The stated "for every" is the **coverage** obligation (node T3), which the proof does not reach.
So the earlier "W-exist ⇔ `(S')`" reduced, at best, the **existence** half; it did not touch the
coverage half. The same quantifier slip is in
[b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md)
Theorem 8 ("`r59` (O coverage) `<=>` `(S')`"), whose right side is also existential; this leaf
corrects the reading there without editing it.

## 4. Coverage is not `(S')`: the quantifier gap

Let `P(x)` = "`x` has an accepted class-W rule", and let `Osc(x)` be membership in the O branch.
By W-sound (section 2), `P(x) => Osc(x)`: every rule-holder is kind O. So:

* **`(S')`** is `exists x in Q^n : P(x)` — the certified set is **nonempty**.
* **coverage** is `forall x in Q^n : (Osc(x) => P(x))` — equivalently, with `P => Osc`,
  **the certified set equals the oscillatory set** on `Q^n`: `{x : P(x)} = {x : Osc(x)}`.

**Proposition 4.1.** Coverage is strictly stronger than `(S')` whenever `Q^n cap Osc` is nonempty
and some rational O start lacks a rule.

*Proof.* `(S')` is a single existential; coverage is a `Pi` over all rational starts. Coverage
gives `(S')` as soon as some rational start is oscillatory (that start has a rule). But `(S')`,
which comes from **one** witness, gives nothing at the other rational O starts: the program's model
`certified_O` + `uncertified_O` has `(S')` true and coverage false. ∎

The program checks the whole small quantifier calculus in exact booleans
(`the_existential_reading_is_not_the_coverage_reading`,
`coverage_is_the_certified_set_equalling_the_oscillatory_set`,
`coverage_with_an_oscillatory_start_gives_the_existential_reading_and_vacuity_does_not`): coverage
is the certified-set-equals-oscillatory-set statement, `(S')` its nonemptiness, and the two are
**incomparable in general** — coverage holds vacuously when no rational start is oscillatory (then
`(S')` is false), and `(S')` holds without coverage when a certified start and an uncertified
oscillatory start coexist. They agree exactly when a rule-bearing start exists **and** no
oscillatory start lacks one.

**Why the same reading recurs.** The class-W lemma's phrase "**a** finite rule, checked on the
rational `x`" names one rule for one rational `x`; `(S')` is that phrase made existential. The
word "**every** rational O start" (this is the coverage node T3) is a second, different
obligation, and no part of the rule's definition makes a rule for one rational start serve another
(section 5).

## 5. A rule's reach is one forward orbit

**Proposition 5.1.** If `F(N) subset N` (the closure clause `(N2)`) and `y in N`, then
`F^k(y) in N` for every `k`.

*Proof.* Induction on `k`: `F^0(y) = y in N`, and `F^{k+1}(y) = F(F^k(y)) in F(N) subset N`. ∎
(Program: `an_accepted_rule_is_shared_by_the_whole_forward_orbit`, checked on exact finite
`F`-invariant sets, including that a non-invariant set is not a rule set at all.)

So a rule certifies the forward orbit of its holder in `Sigma` (the section points `F^k(x0)`), and
**nothing off it**: acceptance is per-orbit. This is the structural reason `(S')` at one point says
nothing at another, and why coverage is a genuine statement about orbits, one rule at a time. It is
also the reason a single semialgebraic `N` cannot cover "all O starts" unless every O orbit's
section points already lie in `N` (which is the coverage statement itself).

## 6. Coverage is T3-on-O, and its precise (conditional) obstruction

**Theorem 6.1 (coverage characterised).** `coverage(V_SWINGING)` (every rational O start has an
accepted rule) is the completeness half of T3-on-O: equivalently the O verifier is total on
`X cap Q^n` for kind O; equivalently, with the soundness (section 2), `O` is `Delta_1` relative to
`X` (`r2-g9-t3-coverage-reduction` Theorem A, J-COV). `(S')` is only its nonemptiness.

This is the honest class-W coverage obligation, and `CORE-c4-t3.md` section 4.2 records it open:
"No rational start outside the Kepler, homographic and Sitnikov-type strata has a certificate for
B, P or O." So class W's coverage half is **not** a corollary of `(S')` and is **not** a separate
new statement: it is exactly the named open problem T3-on-O completeness.

**Theorem 6.2 (conditional obstruction, J-HERM).** Let `x` be a rational O start that is a smooth
point of `W = {E = e, L = l}` with `V_x = W` (a Zariski-dense orbit in its level), and let the O
answer set `A_O` have empty interior in `W` (its `H_A`: for kind O this follows from reduced Herman
on `W` together with `(Zmeas) mu(P_d) = 0`; [c4-t3-s3-l4](c4-t3-s3-l4-stable-proof-implies-not-herman.md)
section 6). If a class-W certificate accepts `x` through the clean entry `x in N` (`t* = 0`), then
its acceptance set is the semialgebraic set `N`, with `N cap W <= A_O` (soundness, section 2); so
by that leaf's Theorem 4 the local dimension of `N` at `x` is at most `dim W - 2`. Since
`N subset Sigma = {R = S1, R' > 0}` has `dim Sigma = dim W - 1`, this says:

> the rule set `N` has **no relative-interior piece** at `x` — it is not an open (in `Sigma`) set
> with `x` in its interior.

*Proof.* J-HERM applied to `S = N`: `N` is semialgebraic, `x in N`, `N cap W <= A_O`, and `x` is
smooth with `V_x = W`. The dimension count is `dim Sigma = dim W - 1` and the conclusion
`dim_x N <= dim W - 2 < dim W - 1`. ∎ (Conditional; the joins J-HERM, J-COV, and the open Herman
hypothesis are named.)

**What Theorem 6.2 rules out, and what it does not.** It rules out a *stable* class-W certificate
at such an `x`: a certificate whose rule set is an open (in `Sigma`) semialgebraic set around `x`
(for example one whose clauses are all strict rational inequalities with `x` interior, the
strictness convention of that leaf). So a coverage scheme that accepts every Zariski-dense rational
start cannot be by finitely many open rule sets — the accepted rule must have **empty relative
interior** at `x` (a codimension-`>= 2` piece in `W`, or an equality / non-binding non-strict
condition). It does **not** rule out: a codimension-2 rule (which is allowed), a non-semialgebraic
rule set (the `t* > 0` entry via a flow image is not semialgebraic, and Theorem 4 does not reach it
— that leaf's "not covered"), or a rule genuinely at the parabolic boundary. Caveats, all from that
leaf: the hypothesis is Herman on the **joint** level `W`, not on the quoted energy level; `(Zmeas)`
for kind O is open; whether a rational `x` with `V_x = W` exists is open (its L-Z). So Theorem 6.2
is a **conditional precise obstruction** of the fleet's type (iii), not a refutation.

## 7. The kept exact facts

The four rows are **independent** (program
`o1_does_not_give_o2_a_bounded_orbit_returns_infinitely_often`,
`o1_and_o2_together_do_not_give_o3_giving_up_clearance_on_one_trip`): a bounded orbit returns at
every trip and fails O2 (so the rule needs `(N3)`, not only `(N2)`); an unbounded orbit with one gap
below `d` satisfies O1 and O2 and fails O3 (so the clearance clause `(N2)` is separate). **No finite
prefix** of trips is sound and complete for O2
(`no_finite_prefix_of_trips_decides_o2`; o1 Lemma B(d)): two exact peak sequences agree on the
first five trips (`1, 2, 4, 8, 16`) and differ after, so the certificate must be a universal
invariant. The **coding** is a non-injective semiconjugacy
(`the_symbolic_coding_is_not_injective`; J-SHIFT), the published sets are Cantor sets not
semialgebraic (`a_set_with_one_component_per_symbol_sequence_is_not_semialgebraic`; J-CANTOR,
J-SEMI), and a rational start need not sit at a rational level
(`a_rational_position_start_need_not_have_a_rational_level`). None of these decides a rational
start; each fixes the shape of the certificate and removes a route. They support both the soundness
half (the certificate must be one universal invariant) and the coverage half (the published
symbolic sets give no membership test).

## 8. The S+ / clearance accounting for `V_SWINGING`

`S+(V_SWINGING) = S(V_SWINGING) and C(V_SWINGING)`:

* **`S(V_SWINGING)`** (soundness): supplied by W-sound (section 2), residue `CS`.
* **`C(V_SWINGING)`** (clearance): `V_SWINGING(x, w) = accept(O)` implies `x in D0 = {E < 0, NOHIT,
  no positive-speed escape}`. For the O verifier the clearance is exactly the floor clause of
  `(N2)` — "every pair distance `>= d` on `[0, tau(y)]`, for all time" — which is
  **`O3.TRANSITIONS`**, one of the four class-W rows. So `C(V_SWINGING)` lies **inside** class W:
  the O verifier has no separate class-`C` row, unlike `V_STAY`/`V_PARTING` whose clearance is the
  separate class `C` (ledger section 6). This is why W carries its own clearance and no other.

So the **T1** obligation of class W is `S(V_SWINGING)` (W-sound) up to `CS`, with `C(V_SWINGING)`
being its own `O3` row. The **T3** obligation of class W is the coverage of section 6, strictly
stronger than `(S')`. The earlier leaf's framing ("`S(V_SWINGING)` is the four W rows up to
`(S')`") is corrected: `S(V_SWINGING)` needs no `(S')`; `(S')` and coverage are the T3 side.

## 9. The H interface (empty)

Class W does not touch the subtree H (the polar band, nodes H1-H7 and H771-H774). The O route here
is a thin invariant set at the parabolic boundary, disjoint from the high-angular-momentum
polar-band family of H ([b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md)
section 7: "No dependency of this lemma on `H` is claimed"). The only shared object is the binding
`beta = 1/M - h^2/(2M^2)` and the peak conversion `3/4 <= beta M <= 1` (o6), which is
H-independent. So there is **no** class-W dependency to hand to the H fleet; the interface is empty.
This leaf does not prove, assume, edit or rest on any `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file.

## 10. Refuted and corrected readings

1. **"W-exist for every rational O start iff `(S')`."** Refuted in scope (section 3): the proof
   yields `(S') <=> exists a certified start` (Theorem 3.1); the "for every" is coverage, which is
   not `(S')` (section 4).
2. **"`coverage` for class W is `(S')`."** False (section 4): coverage is the set-equality, `(S')`
   is nonemptiness, and they are incomparable in general.
3. **"A finite list of trips checked on `x` forces infinitely many returns."** False (section 7): a
   finite list is bounded and cannot prove O2; the rule must be a universal invariant.
4. **"A symbolic-dynamics invariant set supplies the checked rule."** Not available (section 7):
   the published sets are Cantor sets (not semialgebraic), and the coding is a non-injective
   semiconjugacy. This is the task's own point ("no rational start is known to lie on any
   symbolic-dynamics invariant set"), made exact.
5. **"A shift conjugacy certifies the itinerary."** False: a one-sided conjugacy is impossible (the
   return map is injective, the shift is not); the relation is a semiconjugacy that loses the symbol
   (J-SHIFT).
6. **"`S(V_SWINGING)` alone suffices for D."** False: the promise reading `S(V)` is too weak
   (`V_BAD`); D needs the total reading `S+` (section 8).

None of these closes the parent; they fix the certificate's shape and pin the coverage obligation.

## 11. What is shown, and what is not

Shown (hand, joins named; the arithmetic and the finite models checked exactly in the program):

* the class-W attribution, the finiteness of the certificate, and the independence of the four rows
  (sections 1, 7);
* **W-sound** (section 2): the four rows from an accepted rule, by J-ASSEMBLY, with the Bernoulli
  peak bound and the Zeno-free return times checked. It is the **T1** obligation of class W, and it
  needs no existence/coverage;
* **Theorem 3.1** (the honest equivalence) and the **scope correction** of the earlier "for every"
  (section 3);
* **Proposition 4.1**: coverage is not `(S')` (section 4), checked in exact booleans;
* **Proposition 5.1**: a rule's reach is one forward orbit (section 5);
* **Theorem 6.1**: coverage is T3-on-O completeness (J-COV), and **Theorem 6.2**: the conditional
  semialgebraic-verifier obstruction (J-HERM), with its exact scope;
* the kept facts of section 7, the `S+`/clearance accounting (section 8), and the empty H interface
  (section 9).

Not shown, and named as the open core:

* **`(S')`**: some rational `x0` at the entry of an accepted rule. Open, repo-wide (`r44`/`r1` of
  `b4-o-oscillatory-a1-rational-start`; `o7`). Not refuted: measure, dimension and category are
  blind to a countable set of rationals, and the rule set is null (J-NULL).
* **Coverage** (= T3-on-O completeness): every rational O start has a rule. Open repo-wide
  (`CORE-c4-t3.md` section 4.2; `CONTINUE.md` c4). Strictly stronger than `(S')` (section 4). The
  conditional obstruction (Theorem 6.2) constrains a coverage scheme but does not refute one.
* The checker **`CS`** (a finite certificate implies `(N1)`-`(N5)` over the real set `N`), the
  shared residue of class W for T1.
* The semialgebraic Markov partition `(COV)` = the phase-local `(HN2)` plus `(HN3)`
  (`b4-o-oscillatory-cycle-invariance` Theorems B, C).

No node O1, O2, O3, T1 or T3 is closed; the general theorem's single `sorry` `what_is_left_is_open`
is untouched. `status`: **reduced (scope-corrected)**. `strict_closed`: **false** — read-only joins
(J-ASSEMBLY, J-CS, J-COV, J-HERM, J-PI2, J-CANTOR/J-SEMI, J-SHIFT, J-NULL, J-FLOW/J-NOHIT) remain,
`(S')` and the coverage are open, and `CS` is open.

## 12. Checks run, and the exact results

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-t-termination-ledger-w.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-ledger-w.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-ledger-w.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-ledger-w.chem.py
```

Results, exactly:

* `uv run chemlean`: prints the three `@main` lines (`class W: rows O1.ITINERARY, O1.RETURNS,
  O2.PEAKS_UNBOUNDED, O3.TRANSITIONS`; `ledger: 40 rows, 15 promise-open; W owns 4; finite-prefix
  cannot decide O2: True`; `scope: (S') is not coverage; a rule reaches one forward orbit;
  status=reduced (corrected)`), then `not finished (18 theorems; resting 3 on sorry, 3 on
  assumptions)`, exit 0, no false theorem, no error.
* `uv run chemlean --sorries`: lists exactly three, `an_accepted_rule_exists_for_the_prescribed_rational_start`
  (the existential `(S')`), `every_rational_oscillatory_start_has_an_accepted_rule` (the coverage,
  T3-on-O), and `class_w_status_is_scope_corrected_not_closed` (the honest status). They are **three
  named steps, not one**: the scope correction is that `(S')` and coverage are distinct.
* `uv run ruff check`: `All checks passed!`; `uv run ruff format --check`: `1 file already
  formatted`.

No float run was made. `--sorries` on `general_theorem.chem.py`, `ruff` on the whole tree, and
`pytest` are **not** run here: no chemlean file and no old leaf was edited, and the full suite
belongs to the final judge.

## 13. Verdict

**reduced (scope-corrected).** Class W's words name three obligations. The **T1** obligation is the
**soundness** W-sound (section 2), supplied by the composition of `r2-g8-o-finite-cycle-rule`
Theorem 1 with `b4-o-oscillatory-cycle-rational-entry` Theorem A, with residue the shared checker
`CS`; it needs no existence. The **existence** `(S')` and the **coverage** (T3-on-O) are two
distinct open statements (Theorem 3.1, Proposition 4.1, Theorem 6.1); the earlier leaf's "W-exist
for every rational O start iff `(S')`" is refuted in scope, its proof carrying the rule only to the
`(S')`-witness. Coverage has a conditional precise obstruction (Theorem 6.2): under Herman on `W`,
a class-W certificate at a Zariski-dense rational O start cannot be a stable (open-in-`Sigma`) rule.
No node closes, no rational start is decided, and no claim is weakened: the class-W obligation as
the ledger words it is the soundness (T1) together with the coverage (T3), and this leaf states each
at its true strength. This supersedes the class-W status recorded in
[b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md)
Theorem 8 and in the earlier version of this leaf; it edits no old leaf.

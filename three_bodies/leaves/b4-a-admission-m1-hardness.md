# b4-a-admission-m1-hardness: the impossibility for fixed-pair M1 admission, repinned

Node A (admission) of [LEAF_B.md](../../LEAF_B.md), the M1 core (c2), inventory residual
**a-admission-r20** (Sigma_2 hardness). Program of the same stem. This leaf **supersedes** the
earlier version of the same two files (it edits nothing else). It attacks the same lemma and does
not re-issue the earlier conditional hardness proof; it separates the two decision problems that
the earlier leaf ran together and shows which of them needs the new hypothesis J5.

**Status: proved-conditional.** The lemma's headline result — no algorithm decides fixed-pair M1
admission on the GMPS set `X` — is **proved** without the new hypothesis J5, from the *stated*
GMPS theorems J1 to J3 together with the a1 turn sandwich Mar (their proofs unread; joins below).
This is the sharpening: the
earlier leaf let the J5 hypothesis carry the impossibility; J5 is only needed for the *finer*
Sigma_2-completeness classification of an effective coding. The finer statement is **reduced** to
J5, and J5 is not supplied by the published proof (its first missing datum is the constant
`C(i, j)` of GMPS Prop 4.2). The rational starts and the equal inner mass case `m0 = m1` stay open,
and that is stated, not hidden. No float decides anything.

## 0. What is claimed, in one paragraph

On `X`, the admission predicate `Admit` (same nearest pair, NOHIT(d), one common margin,
equivalently `sup_n R_n < infinity`) is the set of points whose forward symbols are bounded. Two
distinct decision problems are built on it. **(P-name)** "read a name of `x in X`; decide
`Admit(x)`". **(P-index)** "read the index `e` of a computable start `x_e = h(w^e, 0)`; decide
`Admit(x_e)`". For **(P-name)** there is **no** decider, and no semi-decider in either direction,
unconditionally modulo the GMPS statements J1 to J3 and Mar: `Admit` is a meagre countable union of closed
nowhere dense sets, neither open nor closed, so it is not even semi-decidable from a name. For
**(P-index)** the set `{e : Admit(x_e)}` is Sigma_2-complete, hence in neither Sigma_1 nor Pi_1;
this finer classification rests on the new hypothesis J5 (the forward conjugacy `h` is computable),
which GMPS state existence for but do not make effective. So the *(P-name)* impossibility holds for
every computable point of `X` and does not need J5. That is strictly weaker than the residual's
*(P-index)* Sigma_2-completeness; J5 is needed for the latter, and only to say *how high* in the
arithmetical hierarchy the index problem sits. Rational starts and `m0 = m1` are not covered.

## 1. Sources, and what was read

| Source | Status |
| --- | --- |
| GMPS: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1 | **statement read** (Thm 1.4, abstract, §1.1 of v1; and, in the sibling leaf below, §1, §4.1-4.3, §5.1-5.2, §7.1, §9.1-9.2, §11, §12.1). The proofs of §5, §7, §9 to §12 were **not read here**. Thm 1.4 is the load-bearing J1. |
| `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts` (c3) | **read in full** (md and program). The reduction, the guess counter and the two corrections are c3's. Used here only in §3; not re-derived. |
| `b4-a-admission-effective-gmps-rational-membership` (r16/r20 leaf) | **read.** Its naming of the first non-effective constant `C(i, j)` of GMPS Prop 4.2 is reused in §4. |
| `r2-g9-t3-rational-points-on-thin-sets` (S1, S3) | **read** (md, in full). Its Theorem C is used in §5.3. |
| `CORE-c2-m1.md`, `CORE-c1-drift.md` | **read.** `B_strict` is the c1-core name (CORE-c1 §2, §4.1). |
| Soare, *Recursively Enumerable Sets and Degrees*, ch. IV | **not opened.** Named for J7 only. |
| Computable analysis (a name-halting set is open) | **not opened.** Named for TC1 in §2; the fact is classical. |

A float run is a guess and not a proof. The program is exact rational and integer arithmetic; no
float literal appears.

### Joins made by reading (no program checks them)

* **J1 (GMPS Thm 1.4).** For `m0 != m1`, `L0 in [1/2, 2]`, `Theta >= Theta*(L0)`: `P^M` has an
  invariant set `X`, homeomorphic to `N^Z x T`, and `P^M` on `X` is conjugate to
  `(w, th) -> (sigma w, th + f(w))`, `f` continuous. Statement read; proof not read. The alphabet
  `N` is infinite (the symbols are excursion counts), so `N^Z` is a Cantor-type space and `X` is
  not compact. This infinite alphabet is what makes §2 work.
* **J2 (uniform control on X).** On every orbit of `X`, for all `t >= 0`: the pair `{0,1}` is the
  nearest pair, all gaps are `>= d0 > 0`, `E < 0`. Not read. Used only to drop the pair and NOHIT
  clauses of `Admit` on `X`.
* **J3 (symbol size).** The turn radius `R_n` obeys `Psi(w_n) <= R_n <= Phi(max(w_{n-1}, w_n,
  w_{n+1}))`, `Psi(k) -> infinity`, `Phi` finite and nondecreasing. Not read.
* **J5 (computable forward conjugacy) — a new hypothesis, not in GMPS.** The map `(w, th) -> h(w, th)`
  is computable on computable arguments, uniformly, in the weak box form: computable nested rational
  boxes `B_u` indexed by finite words `u`, `diam B_u <= g(|u|, max symbol in u)`, `g(n, n+1) -> 0`.
  The strong form `diam B_u <= C 2^-|u|` with `C` symbol-free is **false** (a large symbol is a long
  excursion near infinity; the McGehee direction contracts polynomially, not geometrically — sibling
  leaf §3). Even the weak form is a hypothesis: GMPS state existence only. **I do not claim J5 is
  true.** Used only in §3.
* **J6 (radius computable on X).** `R_n(x)` is computable from a name of `x` and from `n` on `X`, so
  `R_n(x) <= K` is Pi_1 in the name. Used only for the Sigma_2 upper bound in §3.
* **J7 (textbook recursion theory).** A Sigma_2 predicate is `exists forall` of a decidable matrix;
  Sigma_2 is closed under bounded quantifiers; the hierarchy is strict. Soare ch. IV; not opened.
* **TC1 (textbook computable analysis).** In a computable metric space, the set of names on which a
  Turing program halts is effectively open; so a set that is semi-decidable from a name is open, and
  a decidable set is clopen. Not opened; classical.
* **Mar (no compactness for the margin).** At a far turn `c B <= u R <= C B` with `c = 275/686 > 0`
  (c2-m1-a1). Bounded radius `R <= K` gives `u >= c B / K > 0` directly, so the J4 join of the
  earlier leaf (margin on symbol compacts) is **not needed**.

## 2. Admit = bounded symbols, and the impossibility without J5

Write `x = h(w, th)`, `w_n` the symbol at forward step `n`, `R_n` the turn radius.

**Admit(x).** The pair `{0,1}` is nearest at every time, NOHIT(d) holds for some `d > 0`,
`sup_n R_n(x) < infinity`, and there is one `e > 0` with `u_n >= e` at every turn.

**Claim 2.1 (the names are one predicate on X).** For `x in X`:

    Admit(x)  iff  B_strict(x)  iff  sup_n w_n < infinity.

*Proof.* By J2 the pair clause and NOHIT(d0) hold on all of `X`, and `E < 0`. So `Admit` reduces to
the radius bound and the common margin, and `B_strict` (bounded diameter plus a gap floor, CORE-c1
§2) reduces to the diameter bound and the floor, which is the same NOHIT(d0).

*Margin iff radius bound.* At a far turn, Mar: `(275/686) B <= u_n R_n <= (345/343) B`. If `R_n <= K`
for all `n` then `u_n K >= u_n R_n >= c B`, so `u_n >= c B / K > 0`, a common margin. If `sup R_n =
infinity`, take `N` with `N e > (345/343) B`; at a turn with `R_n >= N`, `u_n <= (345/343) B / R_n <
e`. So no common margin exists. These are the checked theorems `a_radius_bound_gives_a_common_margin`
and `unbounded_radii_leave_no_common_margin`. The first uses **no** compactness input.

*Caveat on the early turns.* Mar is proved at far turns `n >= n0` (c2-m1-a1). So the direction
`bounded symbols => Admit` also presumes `u_n > 0` at the finitely many turns before `n0`, which is
the caveat a1 states and the common-margin hypothesis of `Admit` already carries; this is the
join-level convention of the reviewed sibling a4. The topological conclusion of Theorem 2.2 uses
only the inclusion `Admit ⊆ union_K C_K`, which needs just the far-turn half of Mar, so it is
unaffected.

*Radius bound iff bounded symbols.* If `sup_n w_n <= k` then by J3 and `Phi` nondecreasing, `R_n <=
Phi(k)` for all `n` (checked: `a_small_symbol_gives_a_small_radius`). Conversely, if `sup R_n =
infinity` then for every `N` some `n` has `R_n >= N`; since `Psi(w_n) <= R_n` and `Psi -> infinity`,
the symbols are unbounded (checked: `a_large_symbol_gives_a_large_radius`). ∎

So on `X`, `Admit` is the set of points whose forward symbols are bounded, which depends only on the
one-sided forward itinerary; the past symbols fix the point but not `Admit`. This is the checked
theorem `the_symbol_chain_is_the_admit_identity`.

**Theorem 2.2 (the impossibility, proved from J1, J2, J3 and Mar).** Inside `X`, put `C_K = {x : w_n(x) <= K
for all n >= 0}`. Then `Admit = union_K C_K`, each `C_K` is closed and nowhere dense, so `Admit` is
meagre; `Admit` and its complement are both dense in `X`; `Admit` is neither open nor closed in `X`.
Consequently:

* **(no decider)** No Turing program that reads a name of a point `x in X` decides `Admit(x)`.
* **(no semi-decider)** No such program halts exactly on the `Admit` points, and none halts exactly on
  its complement.

*Proof.* `C_K` is closed: its complement is the union over `n` of the open cylinder `{w_n > K}`, and
symbols are continuous on the product space (J1). `C_K` is nowhere dense: any basic open set fixes
finitely many symbols, and extending the freed forward symbols by `K+1` gives a point of that
neighbourhood with a symbol above `K` (checked: `each_bounded_symbol_set_is_nowhere_dense`). The
union `union_K C_K` is meagre, and every basic open set holds a bounded point (extend by `1`s) and an
unbounded point (extend by `K+1, K+2, ...`), so both the union and its complement are dense (checked:
`every_cylinder_meets_a_bounded_point_and_an_unbounded_point`). Hence `int(Admit) != Admit` (a
bounded point is a limit of unbounded ones), so `Admit` is not open, and its complement is not open
either (an unbounded point is a limit of bounded ones), so `Admit` is not closed (checked:
`admit_is_neither_open_nor_closed`). By TC1, a set semi-decidable from a name is open; a set decided
from a name is clopen. `Admit` is open in neither direction, so it is neither decidable nor
semi-decidable. ∎

Theorem 2.2 is the lemma's impossibility. It uses J1, J2, J3, the a1 sandwich Mar and TC1; **it does
not use J5**. This
corrects the earlier leaf, whose §3 (iii) routed the "no algorithm decides" conclusion through J5.

## 3. The finer classification on an effective coding, and why it is conditional (J5)

The residual a-admission-r20 asks, more finely, for Sigma_2 hardness. That is the **(P-index)**
problem. Restated from c3 (not re-derived here): take a Sigma_2 set `A = {e : exists a forall b
P(e,a,b)}`, the guess counter `a_s(e)` (least `a <= s` passing all `b <= s`, sentinel `s+1`), and the
symbol sequence `w^e_n = 1 + c(e, n)`, `c` the number of changes of `a_s`. By c3 Lemma 3.1, `w^e` is
bounded iff `e in A`, and `w^e_n -> infinity` iff `e not in A`, with `w^e_n <= n + 1`. Set `x_e =
h(w^e, 0)`. Then

    e in A  iff  Admit(x_e),

a many-one reduction. With J5, `x_e` is computable uniformly in `e`, so `{e : Admit(x_e)}` is
Sigma_2-hard; with J6 it is Sigma_2; hence Sigma_2-complete on the promise set `{x_e}`, and by
strictness of the arithmetical hierarchy (J7) in neither Sigma_1 nor Pi_1.

This is c3's result. It is the *only* part of the leaf that needs J5, and it is the part that turns
"no decider" into "sits exactly at Sigma_2 in the index problem". The program runs the guess counter
in two integer models (they are evidence for c3's hand proof, not the proof):
`counter(has_witness, 1, 60) = 3` (stops) and `counter(has_none, 0, 60) = 59` (grows), checked by
`the_counter_moves_by_at_most_one_per_stage`, `the_counter_symbol_is_at_least_the_count`,
`the_counter_symbol_is_bounded_by_the_final_count`.

## 4. The obstruction, precisely: J5, and the first missing datum

Way 3 is conditional, and this is the obstruction, stated exactly.

**J5 is what the index problem needs, and nothing weaker does.** Without an *effective* forward map
`h`, the starts `x_e` are not computable from `e`, so the reduction `e -> x_e` is not a computable
many-one reduction and no hardness follows. The Hilbert-style possibility "code the guesses into the
symbols and let the dynamics do the rest free of charge" fails at exactly one point: turning a
computable symbol word into a computable *point* of `X`.

**J5 is not available from the published proof.** The GMPS proof of Thm 1.4 builds `X` and `h`
through a chain of "large enough" thresholds whose remainder bounds carry unnamed constants: the
first are `C(i, j)` of Prop 4.2 (`|d^i d^j R0| <= C(i, j) Theta^-2`, "a constant independent of
Theta" with no value), named as the first non-effective constant in
`b4-a-admission-effective-gmps-rational-membership` §2. Every later threshold must dominate one of
these, so an explicit `h` cannot be quoted without them. The proof is constructive in form, so an
effective `h` exists *in principle*; it is not extracted. The program records this as the named
sorry `effective_gmps_theta_star`.

So the honest standing is: the **impossibility** (§2) is settled modulo the GMPS statements; the
**Sigma_2-completeness refinement** (§3) is *reduced* to J5, which is an effective-GMPS statement the
literature does not supply. No exact-arithmetic membership test on computable starts can exist (§2),
and the finer "exactly Sigma_2" claim is conditional on J5.

## 5. What is NOT covered (three delimiters)

**5.1 Rational starts are not covered.** The reduction's points `x_e = h(w^e, 0)` carry non-periodic
symbol sequences and are computable points of `X`, but nothing shows any `x_e` is rational; on the
contrary nothing here decides their rationality: they are points of a Cantor-type set, and the argument
that would settle it is not given. `Admit` on the rational subclass `X ∩ Q^6` is
a *different* decision problem, on a set the reduction never hits. And the topological theorem (2.2)
is a statement about decision *from a name*: it needs only that a name approximates `x`. A rational
input comes with a decidably exact name, to which the cylinder argument does not apply. So Theorem
2.2 is **not** an impossibility proof for an exact rational decision procedure. This is the logical
point the residual a-admission-r20 must not be misread as; it is the named sorry
`sigma2_hardness_does_not_reach_rational_starts`.

**5.2 Equal inner masses `m0 = m1` are not covered.** J1 needs `m0 != m1`. At `m0 = m1` the GMPS
isolating block degenerates: `N3 = 0`, the two elliptic centres collapse to a ring of zero rotation,
and no isolating block exists to the printed order (checked in the sibling leaf: `n3_is_zero_at_
equal_masses`). So there is no `X` to run either decision problem on. Named sorry
`equal_inner_masses_are_outside_the_reduction`.

**5.3 Even granting J5, hardness does not obstruct a rational decider.** Hardness at `{x_e}` says the
*index* problem is Sigma_2-complete on that countable promise set. It does not preclude a decider on
exact rational starts, because the two decision problems read different data (index versus exact
point) and meet on no start. Concretely, `r2-g9-t3-rational-points-on-thin-sets` Theorem C exhibits a
closed, null, nowhere dense invariant set `S` carrying a Zariski-dense set of rational points that no
box-and-variety certificate accepts: a null Cantor-type set can be hard for the geometric question
and still carry rational points. So Sigma_2-hardness on computable starts and a working rational
decider are jointly consistent; the rational question is the separate S1/S3 of that leaf. Named
sorry `hardness_is_compatible_with_a_rational_decider`.

**5.4 The finer claim is on the promise set.** "Sigma_2-complete" in §3 is about `{x_e : e in N}`.
Dropping the promise, the set of names of computable points is itself Pi_2, so completeness for that
larger set is not claimed (c3 correction 2). The impossibility (2.2) is unaffected by this reading.

## 6. Consequence for node A

The node A question ("decide membership with its actual hypotheses") has a definite negative answer
of the strongest usable kind: on `X`, no procedure reading a name decides fixed-pair M1 admission,
and no semi-decision exists in either direction (§2, no J5). Closing node A positively therefore
cannot mean "find a decidable admission test from a name" — that is impossible. It must mean either
a **rational-start test** (the S1/S3 question of §5.1) or a **non-open, exact, per-start
certificate** (CORE-c2 §4), exactly as the sibling leaves conclude. The finer Sigma_2-completeness
statement of the residual is a bookkeeping refinement of this, not a further obstruction.

## 7. Why this is proved-conditional, and what is new here

The impossibility (2.2) is proved from the GMPS *statements* J1 to J3, the a1 sandwich Mar and the
textbook TC1. Those
statements' proofs were not read, so they are named sorries and the status is proved-conditional,
like every leaf of this node. What is new relative to c3 and the earlier version of these two files:

* the impossibility is **separated from J5**: the "no algorithm reading a name decides admission"
  conclusion is Theorem 2.2, unconditional modulo J1-J3 and Mar, not c3 §3 (iii);
* **J4 is dropped** (the margin follows from a1 directly, Mar);
* the residual's finer clause is **pinned to J5** and J5's first missing datum is **named**
  (`C(i, j)` of GMPS Prop 4.2);
* the **third delimiter** (§5.3, `r2-g9-t3` Theorem C) is added.

The recursion theory is c3's and is cited, not re-derived. No theorem is weakened: the impossibility
covers every point of `X`, hence every computable start, for an algorithm that reads a name, as
before, and now without J5.

## 8. Open steps (each a named sorry in the program)

| Sorry | Content | Needs |
| --- | --- | --- |
| `gmps_theorem_1_4_skew_shift` | J1: `X ~ N^Z x T`, `P^M` conjugate to the shift; `m0 != m1` | GMPS §6.2, 12.2-12.4 |
| `gmps_uniform_control` | J2: pair nearest, gaps `>= d0`, `E < 0` on all of `X` | GMPS §5.2, 11, 9.2 |
| `gmps_symbol_size` | J3: `Psi(w_n) <= R_n <= Phi(...)`, `Psi -> infinity` | GMPS §11 |
| `computable_conjugacy` | J5: `h` computable; weak box form `g(|u|, max symbol)` | effective GMPS §12.2-12.4 |
| `effective_gmps_theta_star` | J5's first missing datum: `C(i, j)` of GMPS Prop 4.2 | GMPS §5, 7, 10-12 |
| `radius_computable_on_X` | J6: `R_n(x)` computable from a name of `x` | `r2-g9-t3-flow-computable` |
| `arithmetic_hierarchy_facts` | J7: Sigma_2 closure; hierarchy strict | Soare ch. IV, not opened |
| `sigma2_hardness_does_not_reach_rational_starts` | §5.1: the reduction's points are not rational | logical point (c3) |
| `equal_inner_masses_are_outside_the_reduction` | §5.2: J1 needs `m0 != m1` | GMPS; sibling leaf |
| `hardness_is_compatible_with_a_rational_decider` | §5.3: hardness + rational decider are consistent | `r2-g9-t3` Thm C |

## 9. Joins made only by reading (collected)

* J1, J2, J3: GMPS statements, proofs unread.
* J5: a hypothesis, not a theorem; used only for the finer classification (3).
* J6: inherits `r2-g9-t3-flow-computable` (itself proved-conditional).
* J7: Soare ch. IV, not opened; closure and strictness only.
* TC1: a name-halting set is open (computable analysis, not opened); this is what turns "not open"
  into "not semi-decidable".
* Mar: the margin sandwich of a1 at far turns `n >= n0` (proved-conditional there).
* `Admit = B_strict` on `X`: identification with the c1-core predicate (CORE-c1 §2) is by reading.
* §5.3 uses `r2-g9-t3-rational-points-on-thin-sets` Theorem C as stated there (that leaf's model is
  an abstract flow; it is a consistency remark, nothing rests on it for the verdict).

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-m1-hardness.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-m1-hardness.chem.py
```

Both print, after the exact start line:

```
M1 admission: bounded-symbol set is meagre, neither open nor closed (unconditional, J1+J3);
effective Sigma_2-hardness pinned to J5, which GMPS do not supply; rational starts and
m0 = m1 not covered. Counter witness case stops at 3; no-witness case reaches s - 1 at s = 60 (59).
```

and the second line of the run is `not finished (3 assertions, 22 theorems; resting 11 on sorry, 8 on
assumptions)`. `--sorries` lists the ten sorries of §8 (J1, J2, J3, J5, the effective-GMPS
obstruction, J6, J7, and the three delimiters). `ruff check` and `ruff format --check` pass. No
theorem is false. `general_theorem.chem.py` was not run and not modified.

# b4-f-foundations-tarski-seidenberg

Group **f-foundations**, inventory residual **f-foundations-r6** (a6 / Tarski-Seidenberg).
This leaf attacks the general theorem itself. It proves the membership reduction (Lemma M),
then proves that reduction is **tight**: the lemma's decision problem is *exactly* the
decidability of the existential theory of the reals, so no strictly weaker statement can
replace it (Theorem E, section 4). It localises the elementary part (one quantified real
variable, Lemma U, section 5) and records the one cited theorem. Program:
[b4-f-foundations-tarski-seidenberg.chem.py](b4-f-foundations-tarski-seidenberg.chem.py).

**Status: proved-conditional, `strict_closed = false`.** Sections 3, 4 and 5 are proved in
full, modulo the elementary root-counting theorem named where used. One deep cited theorem
is a named `sorry`: **Theorem EX** (existential real decision). Section 4 shows the citation
is *optimal* — it cannot be replaced by anything weaker, because the lemma already decides
every existential real sentence. No node is closed.

## 0. What changed from the prior sitting

The prior version reduced membership to the cited decision theorem and stopped. That
direction is correct but one-way. The new content here is:

- **Theorem E (section 4): the converse reduction.** The lemma's decision problem *is* the
  decision problem of the existential theory of the reals (mutual reducibility). So the
  residual is irreducible: it is not an artefact of choosing a bad route.
- **Lemma U (section 5): the one-variable case is elementary.** With a single quantified real
  variable the problem is decidable by Sturm's theorem alone. So the deep content of the
  lemma is located precisely at the *many-variable projection step*, not at "real algebra" in
  general.
- **Section 6: the alternative route, and why it is not cheaper.** A Positivstellensatz
  dovetail is a genuinely different decision procedure, but it replaces one cited theorem by
  two, one of CAD depth. The citation is not route-dependent.
- **Repair: the strict-atom step is not a join.** [W8]'s weak form covers `≠` atoms, so a
  strict atom `p > 0` is the pair `p ≥ 0`, `p ≠ 0` and the dovetail uses the general certificate
  form. The former J5 is withdrawn. The finite-shadow program check is labelled a construction
  check, not evidence beyond the hand proof of section 4.

The prior "proved-conditional" verdict is confirmed and now justified: a strict closure would
require a chemlean proof rule for real quantifier elimination, not a cheaper argument.

## 1. Sources and read status

Read in full on 2026-12-13 (WebFetch, article text):

| Source | What was read |
| --- | --- |
| [W1] Wikipedia, "Tarski-Seidenberg theorem", en.wikipedia.org/wiki/Tarski–Seidenberg_theorem | Projection form: for semialgebraic `S ⊂ R^(n+1)`, the projection dropping one variable is semialgebraic. Language with `=,<,≤,+,-,×,/`; QE possible; theory complete. Proof by recurrence on the number of variables; one-variable base case is a finite union of points and open intervals, tested on finitely many sample points. CAD gives double-exponential time. |
| [W2] Wikipedia, "Real closed field", en.wikipedia.org/wiki/Real_closed_field | Language `L_rcf` (`+`,`*`,`0`,`1`,`≤`). QE: an algorithm produces an equivalent quantifier-free formula in the same free variables. `T_rcf` is complete and decidable. Collins CAD bound `d^(2^O(n))`, `n` total variables, `d` product of degrees. Davenport-Heintz: some formulas need degree and length `2^(2^Ω(n))`; QE is intrinsically double exponential. "`x` is an integer" is not expressible in `L_rcf`. |
| [W3] Wikipedia, "Cylindrical algebraic decomposition" | Cells are sign-invariant (`+`,`-`,`0`); cylindricity; effective QE; Collins' algorithm is double exponential in `n`, and every general CAD algorithm is. |
| [W4] Wikipedia, "Existential theory of the reals" | It is the set of true sentences `∃X_1...∃X_n F(X_1,...,X_n)`, `F` quantifier-free; deciding it is testing nonemptiness of a semialgebraic set. Algorithmically solvable (Tarski); NP-hard; in PSPACE (Canny); Grigoriev-Vorobjov `L(md)^(n^2)`; Renegar `L log L log log L (md)^O(n)`. |
| [W5] Wikipedia, "Sturm's theorem" | Sturm sequence `P_0=P`, `P_1=P'`, `P_{i+1}=-rem(P_{i-1},P_i)`; sign variations `V(ξ)`; for square-free `P` and `a<b`, the number of distinct real roots in `(a,b]` is `V(a)-V(b)`; unbounded-interval signs. |
| [W6] Wikipedia, "Hilbert's tenth problem" | Every recursively enumerable set is Diophantine, and Diophantine sets are exactly the r.e. sets; Hilbert's tenth problem is undecidable. |
| [W7] nLab, "Tarski-Seidenberg theorem" | Projection of semialgebraic is semialgebraic; `∃_{x} P` can be replaced by a quantifier-free formula; all models of the theory of real-closed fields are elementarily equivalent. |
| [W8] Wikipedia, "Krivine-Stengle Positivstellensatz" | The set `{x : ∀f∈F f(x)≥0, ∀g∈G g(x)=0, ∀h∈H h(x)≠0}` is empty iff `∃ f∈C, g∈I, n∈N : f+g+(∏H)^{2n}=0`, where `C` is the cone generated by `F` (the subsemiring generated by `F` and squares) and `I` the ideal generated by `G`. With no disequalities this is `-1 ∈ C+I`. |

Re-read on 2026-12-13 (this repair): [W8] states the *weak* Positivstellensatz, which carries a
third finite set `H` of disequalities `h(x) ≠ 0` and certifies emptiness by
`f + g + (∏H)^{2n} = 0`. Section 6 uses exactly this form for strict atoms.

Attempted and **not read**: Tarski, *A Decision Method for Elementary Algebra and Geometry*,
RAND R-109 (1951) — a scanned image with no text layer. Collins (1975), Davenport-Heintz
(1988), Basu-Pollack-Roy (2006), Bochnak-Coste-Roy. These are the primary sources named by
[W1]-[W4]; they were **not opened**, and nothing beyond the statements of the read pages rests
on them. Richardson (1968), Macintyre-Wilkie (1996): quoted, not read, used only as warnings.

No float is used in this leaf. Every number in the program is exact.

## 2. The lemma, precisely

Fix `n, m ≥ 0`. Let `x = (x_1,...,x_n)` be free and `c = (c_1,...,c_m)` quantified.

**Polynomial formula over Q.** A formula `φ(x, c)` built from finitely many atoms `p(x,c)=0`
and `p(x,c)>0`, `p ∈ Q[x,c]`, by `and`, `or`, `not` (`≤,≥,<,≠` are abbreviations). No division
symbol; `1/r` is cleared by a new variable `r>0, r*r=(sum of squares)`. This is the
quantifier-free fragment of `L_rcf` over `Q`.

**Parametric semialgebraic family.** `Ω = { x ∈ R^n : ∃ c ∈ R^m, φ(x, c) }`.

**Exact algebraic point.** Each coordinate is given by one of: **E1** a rational `r_i`;
**E2** `e_i(sqrt(s_1),...,sqrt(s_k))` with positive rationals `s_j` and `e_i ∈ Q[u]`; **E3** the
unique real root of a nonzero `q_i ∈ Q[t]` in a rational isolating interval `(a_i,b_i)`. A
float, a decimal truncation, or a bare enclosure is **not** an exact point.

**Lemma M (membership).** For a polynomial formula `φ` over `Q` and an exact algebraic point
`x*`, the question `x* ∈ Ω` is decidable by a terminating algorithm. (Proved in section 3.)

## 3. Lemma M: membership reduces to one existential sentence

For each coordinate build a quantifier-free `θ_i(y_i; u)` over `Q` whose real solution set is
exactly the presentation data of `x_i*`:

- **E1.** `θ_i := (y_i = r_i)`.
- **E2.** `θ_i := (∧_j u_j*u_j = s_j ∧ u_j > 0) ∧ (y_i = e_i(u))`. For `s_j>0` the equation
  `u_j*u_j = s_j` has exactly two real roots, one positive; `u_j>0` forces `u_j = sqrt(s_j)`
  (**Lemma P**: if `u,v>0` and `u*u=v*v=s` then `(u-v)(u+v)=0` and `u+v>0`, so `u=v`).
- **E3.** `θ_i := (q_i(y_i) = 0) ∧ (a_i < y_i < b_i)`; by the isolating promise the only real
  solution is `x_i*`.

Let `u` be all radical variables and `Θ(y,u) := ∧_i θ_i`. Form the sentence

```
Ψ := ∃ y_1..y_n ∃ u ∃ c_1..c_m [ Θ(y,u) ∧ φ(y,c) ].
```

Every variable is existentially quantified and the matrix is a quantifier-free Boolean
combination of polynomial (in)equalities with rational coefficients. So `Ψ` is an existential
sentence over `Q`.

**(⇒)** If `x* ∈ Ω`, pick `c` with `φ(x*,c)` and `y = x*` (and `u_j = sqrt(s_j)`); then `Θ` and
`φ` hold, so `Ψ` is true. **(⇐)** If `Ψ` is true, the only real solution of `Θ` is `y = x*`, so
`φ(x*,c)` holds and `x* ∈ Ω`. Hence `x* ∈ Ω ⟺ Ψ`. By the decision theorem for existential
sentences over `Q` (Theorem EX, below), `x* ∈ Ω` is decidable. ∎

**The cited theorem.** [W4] states directly that the existential theory of the reals is
algorithmically solvable, NP-hard and in PSPACE; Canny gave polynomial space, Renegar and
Grigoriev-Vorobjov the singly-exponential-in-`n` bounds quoted in section 1. The exact form:

**Theorem EX (existential real decision).** Let `Ψ = ∃ y_1..y_N F(y)` with `F` a quantifier-free
Boolean combination of polynomial (in)equalities with coefficients in `Q`. Then the truth of
`Ψ` in `R` is decidable.

Theorem EX is the only deep theorem Lemma M needs; it is the sharpening over a6, which invoked
full quantifier elimination. The stronger theorem, which *produces* a quantifier-free formula and
carries the complexity quoted below (Lemma M does not use it), is:

**Theorem TS (Tarski-Seidenberg, effective).** For every `L_rcf`-formula `ψ(x)` over `Q` there is
a computable quantifier-free `ψ_qf(x)` over `Q` with `ψ(x) ⟺ ψ_qf(x)` for all `x ∈ R^n`.

Complexity, as read: Tarski's original procedure is nonelementary [W2]; Collins CAD is
`d^(2^O(n))` [W2], [W3]; Davenport-Heintz show time and space are intrinsically double
exponential [W2]; the purely existential fragment is NP-hard and in PSPACE [W4]. A *point*
query needs only Theorem EX (PSPACE), not the doubly exponential CAD.

## 4. Theorem E: the reduction is tight

The prior leaf gave only the forward reduction (membership ≤ ∃R). The converse holds too, so
the two decision problems coincide. Write **M** for the lemma's decision problem: input a
polynomial formula `φ` over `Q` and an exact algebraic point `x*` (any `n,m ≥ 0`), output
whether `x* ∈ Ω`. Write **∃R(Q)** for the decision problem of existential sentences over `R`
with rational coefficients.

**Theorem E.** M is decidable if and only if ∃R(Q) is decidable. Moreover the E1 case of M
alone (rational points, `n = 1`) already decides all of ∃R(Q).

*Proof.* (M ≤ ∃R.) Given `(φ, x*)`, section 3 builds an existential sentence `Ψ` over `Q` with
`x* ∈ Ω ⟺ Ψ`. So an ∃R oracle decides M.

(∃R ≤ M.) Let `S = ∃ c_1..c_m F(c)` be an arbitrary existential sentence over `Q`. Take `n = 1`
and

```
φ_S(x, c) := F(c) ∧ (x = 0).
```

This is a polynomial formula over `Q`: `F` uses atoms `p(c)=0, p(c)>0` with `p ∈ Q[c] ⊂ Q[x,c]`,
and `x = 0` is the atom `p(x,c) = 0` with `p = x`. Its family is
`Ω_S = { x ∈ R : ∃ c, F(c) ∧ x = 0 }`, which is `{0}` when `S` is true and `∅` when `S` is
false. The point `x* = 0` is E1. Hence `0 ∈ Ω_S ⟺ S`, so a membership oracle for the E1 case
of M decides `S`. (Equivalently, take `n = 0`: the lemma with no free variable and the empty
exact point asks literally `∃ c F(c)`.) ∎

**Consequence — the precise obstruction.** M and ∃R(Q) are the same decision problem. Therefore:

1. Any proof of the lemma's general decidability *is* a decision procedure for the existential
   theory of the reals. The named `sorry` (Theorem EX) cannot be removed by any argument that
   is strictly weaker, and no chemlean-level `sorry`-free proof exists without a new proof rule.
2. No restriction to "the families that actually arise" helps: the reduction uses only the E1
   point `0` and the degenerate one-variable family `{0}` (or `n = 0`). Special structure of a
   three-body certificate family is not available to a proof of the general statement.
3. The prior reduction was **optimal**, not lazy: the citation of Theorem EX is exactly the
   content of the residual, and a strict closure requires a chemlean rule for ∃R (with its part
   in `certificates.py`, its tests, and an ADR), not a leaf argument.

Since ∃R is decidable ([W1],[W4], Theorem EX) the lemma is true and its algorithm exists. The
obstruction is to *closing the leaf strictly*, not to the truth of the lemma.

## 5. Lemma U: the one-variable case is elementary

Theorem E locates the deep content at the passage from one quantified variable to many. The
base case is elementary and provable here.

**Lemma U (one quantified real variable).** Let `φ(c)` be a quantifier-free Boolean combination
of atoms `p_k(c) = 0` and `p_k(c) > 0`, with `p_k ∈ Q[c]` (a single variable `c`). Then
`∃ c ∈ R φ(c)` is decidable, using only Sturm's theorem [W5] for root counting and sign
determination of univariate rational polynomials.

*Proof.* Drop zero polynomials (`0=0` is true, `0>0` false). Let `P = ∏_k p_k` and let
`r_1 < ... < r_d` be its distinct real roots (finite, `d ≤ deg P`). On each open interval
`(-∞,r_1), (r_1,r_2), ..., (r_d,+∞)` no `p_k` vanishes, so every `p_k` has constant sign there,
so `φ` has constant truth value on each interval. Hence `∃ c φ(c)` iff `φ` holds at some root
`r_i` or at one sample point `s` in each interval. Now:

- The roots `r_i` and the rational sign structure of `P` are computed by the Sturm sequence of
  `P` ([W5]): `V(a) − V(b)` counts distinct roots in `(a,b]`, and bisection with exact rational
  endpoint signs isolates each root in a rational interval of any width.
- At a root `r_i`: `p_k(r_i)=0` is decided by whether `gcd(p_k, P)` has a root in the isolating
  interval (a Sturm count); `p_k(r_i)>0` is the sign of `p_k` at that isolated root, again a
  Sturm count of the number of roots of `p_k` to the left/right.
- Each bounded interval `(r_i, r_{i+1})` contains rationals; one is found by bisection, using
  Sturm to keep a subinterval containing `r_i` and `r_{i+1}`. The unbounded intervals use
  `r_1 − 1` and `r_d + 1`.
- At a rational sample point, `φ` is evaluated by exact rational arithmetic.

Finitely many exact tests, each decidable. ∎

**What this fixes.** After substituting the exact point `x*`, the membership question has
`m_eff = (quantified c) + (radical variables)` real unknowns. Lemma U decides the case
`m_eff = 1` (one margin, one radius, one free parameter) with no citation beyond Sturm. The
many-variable projection step of Theorem EX is the irreducible remainder; by Theorem E it
cannot be avoided for the general lemma. Lemma U is exactly Tarski's one-variable base case
[W1]; the proof shows the base case needs no CAD.

## 6. The alternative route, and why it is not cheaper

A different decision procedure replaces quantifier elimination by real-algebra certificates.

**Dovetail D.** After substituting `x*` (and keeping the presentation variables of E2/E3 as
extra quantified variables), decide `∃ c ∈ R^m φ(c)` with `φ` over `Q`. At stage `s`:
(a) form the `s`-th finitely presented algebraic point `c_s` (rationals, then roots with
isolating boxes of integer polynomials of bounded height, in shortlex) and test `φ(c_s)` by the
exact sign kernel; if it holds, output YES. (b) put `φ` in disjunctive normal form over atoms
`p ≥ 0`, `p = 0`, `p ≠ 0` (negations are eliminated by `¬(p ≥ 0) ≡ −p > 0`,
`¬(p = 0) ≡ p ≠ 0`, `¬(p ≠ 0) ≡ p = 0`, then strict atoms are rewritten as below); the system
is empty iff every disjunct is. Rewrite each strict atom `p > 0` as the pair `p ≥ 0`, `p ≠ 0`
(same real solution set), then form the `s`-th candidate weak Positivstellensatz identity
`f + g + (∏_h h)^{2n} = 0` for a disjunct, with `f` in the cone generated by its `≥ 0` atoms,
`g` in the ideal generated by its `= 0` atoms, `h` ranging over its `≠ 0` atoms, `n ≥ 0`, and
rational coefficients enumerated by height; check it exactly; if it holds, output NO.

**Termination.** If `∃ c φ(c)` holds, `Ω` is nonempty semialgebraic and therefore contains a
computable algebraic point (a cell sample point of a CAD, [W3]); that point is reached by (a).
If `¬∃ c φ(c)`, the system is empty, so by Stengle's Positivstellensatz [W8] the certificate of
(b) exists and is reached. So `D` is a decision procedure.

**Honest verdict.** `D` is a genuinely different reduction of M, but it is **not** weaker: it
replaces one cited theorem (Theorem EX) by two — Stengle's Positivstellensatz [W8] and the
existence of computable algebraic points in nonempty semialgebraic sets [W3] — and the second
is of CAD depth. It also makes the two halves visible: the YES half is a semi-decision with a
finite witness (matching T2), and only the NO half needs the real-algebra theorem (matching
T3's coverage difficulty: no finite witness for "no solution"). So the residual is not an
artefact of route choice; every route to M cites real algebra at least this deep.

*Strict atoms.* [W8], as read, is the weak Positivstellensatz: it covers systems of `≥`, `=`
and `≠` atoms and certifies emptiness by `f + g + (∏H)^{2n} = 0` (section 1, [W8] row). Since
`p > 0` is exactly the pair `p ≥ 0`, `p ≠ 0`, the strict-inequality step is covered by the same
cited theorem and is not a join; no slack variable is needed. What remains is that the dovetail
is described, not run in the program, and its termination still cites [W8] and [W3], both named
`sorry`s.

## 7. What is outside the method

**Integer quantifiers.** An unbounded quantifier over `N` leaves the language: by [W6] the
integer-only fragment with polynomial equations is Hilbert's tenth problem, which is
undecidable, and [W2] records that "`x` is an integer" is not expressible in `L_rcf`. A
*bounded* quantifier `∃ n ≤ N` is a finite disjunction, so it is a polynomial formula and is
covered. The three-body "there is a trip index `n`" is unbounded and is outside.

**The flow map.** `L_rcf` has no symbol for the three-body solution map. This is not only
syntactic: the time-parametrized flow is not semialgebraic in general. For the equal-mass
equilateral Lagrange solution the projection of the flow graph onto `(t, x_1, x_2)` meets the
plane `x_2 = 0` in an infinite discrete set `{t_k}`, `t_k = (kπ − φ_2)/ω`, which no finite
union of points and intervals can be; a projection of a semialgebraic set would be semialgebraic
([W7]), a contradiction. The existence of the solution (with `ω^2 = 3Gm/a^3`) is a hand
trigonometry check. So an atom that quantifies over time and uses `x(t)` is outside Theorem EX.
The orbit *set* may be semialgebraic; the time *parametrization* is not.

**Transcendental and inexact data.** `π`, `e`, `exp`, `sin`, `cos` are not coefficients of
`L_rcf` formulas. A float or an enclosure around a turn state is not an exact point (E1-E3); the
lemma does not apply unless an exact presentation is supplied, or a separation certificate shows
every point of the enclosure gives the same answer.

**Existence is not membership.** Theorem EX decides membership in a family that is already
exhibited; it does not produce the family and does not prove an invariant set exists. That is
node A, H4 and M1, not this leaf.

## 8. What this gives the parent

- **F1 (exact energy sign).** The initial data of `general_theorem.chem.py` are rational (E1),
  and the energy is a rational combination of square roots of positive rationals (E2). For a
  *given* exact start the energy `E` is a fixed algebraic number, so `E<0, E=0, E>0` is a
  quantifier-free sign question: equality by clearing squares and grouping square-free parts
  (a1's independence), strict sign by rational interval arithmetic. There is no real quantifier
  to eliminate, so **neither Lemma U nor the general lemma is needed for F1**.
- **A (admission).** If a family is exhibited as a polynomial formula over `Q` (a6's J4),
  membership of an exact start is decidable by Lemma M. The leaf does not exhibit the family.
- **T3.** A semialgebraic verifier gives a polynomial family; membership at an exact start is
  decidable. Completeness and coverage are not supplied (CORE-c4-t3).
- **The turn state.** After finite integration the state is generally not rational; Lemma M
  applies only with an exact presentation (E2 or E3). A float enclosure is evidence, not proof.

## 9. The program and its exact results

`b4-f-foundations-tarski-seidenberg.chem.py` checks, in exact arithmetic:

- the two worked projection families (`∃ c1,c2≥0, c1+c2=x ⟺ x≥0`; `∃ c≥1, c³≤x ⟺ x≥1`) with
  exact witnesses, rejection scans, the factorisation `c³−1 = (c−1)(c²+c+1)` and its negative
  discriminant;
- the E2 encoding of `sqrt(2)` by `u²=2, u>0` (exact algebraic `√2` via `turn`), the exact
  algebraic `√3` in the cubic family, and the E3 remainder sign: with `q = t²−2`, `g = t²−3`,
  `g = q − 1`, so `g(√2) = −1 < 0`, and `q − g = 1` gives `gcd(q,g) = 1`;
- **Theorem E on instances**: `S_1 = ∃c (c²=2 ∧ c>0)` is decided TRUE with the exact witness
  `c = √2`; `S_2 = ∃c (c²=2 ∧ c²=3)` is decided FALSE because `(c²−2)−(c²−3) = 1` leaves no
  common root; `S_3 = ∃c (c²+1=0)` is FALSE since `c²+1 > 0` (discriminant `−4`); the
  encoding `φ_S(x,c) = F(c) ∧ x=0` is checked on these instances to preserve the answer; the
  finite shadow over a rational model only re-evaluates the construction (`0 ∈ Ω_F` is
  definitionally `∃c F(c)`, and `1 ∉ Ω_F`), so it is a construction check, not evidence beyond
  the hand proof of section 4;
- **Lemma U on instances**: the sample-point rule for `c²−3c+2 = 0 ∧ c>0` (roots `1,2`, TRUE),
  for `c²−3c+2 = 0 ∧ c<0` (FALSE), and the interval witness for `c²<2`;
- the Lagrange balance `ω² = 3Gm/a³` and the integer-quantifier finite-disjunction fact;
- seven named `sorry`s: Theorem EX, Theorem TS, the Collins upper bound, the Davenport-Heintz
  lower bound, Sturm root counting [W5], Stengle's Positivstellensatz [W8], and algebraic-point
  density [W3].

Exact results (this worktree, 2026-12-13):

```
uv run chemlean three_bodies/leaves/b4-f-foundations-tarski-seidenberg.chem.py
  -> b4-f-foundations-tarski-seidenberg: finite exact checks pass
  -> ...: not finished (29 theorems; resting 8 on sorry)

uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-tarski-seidenberg.chem.py
  -> 304: theorem 'existential_theory_of_reals_is_decidable'
  -> 314: theorem 'tarski_seidenberg_effective'
  -> 323: theorem 'collins_cad_upper_bound'
  -> 330: theorem 'davenport_heintz_lower_bound'
  -> 337: theorem 'sturm_root_counting'
  -> 349: theorem 'stengle_positivstellensatz'
  -> 359: theorem 'algebraic_point_density'

uv run ruff check  ... .chem.py   -> All checks passed!
uv run ruff format --check ... .chem.py -> 1 file already formatted
```

The eight are the seven named `sorry`s of section 10 plus `the_leaf_assembles`, which uses them.
No other step is open. The hand proofs are sections 2-7. The program does not implement QE.

## 10. Status, joins and what is not closed

**Proved in full.** Lemma P (positive square root uniqueness); Lemma M (membership reduction);
**Theorem E (tightness)**; **Lemma U (one-variable elimination)**; the two worked projection
equivalences `∃ c1,c2≥0, c1+c2=x ⟺ x≥0` and `∃ c≥1, c³≤x ⟺ x≥1` (hand proof: the displayed
exact witnesses give `⇐`; nonnegativity and `c≥1 ⇒ c³≥1` give `⇒`; the program's grid witness
and rejection scans are evidence);
the E1/E2/E3 encodings; Lemma I (integer quantifiers are outside, from [W6]); Proposition F
(the time-parametrized flow is not semialgebraic, from [W7]); the Lagrange balance arithmetic.

**Named `sorry`s (the only unproved steps).**

1. `existential_theory_of_reals_is_decidable` (Theorem EX; [W1],[W4]).
2. `tarski_seidenberg_effective` (Theorem TS; [W1],[W2],[W3],[W7]).
3. `collins_cad_upper_bound` ([W2],[W3]).
4. `davenport_heintz_lower_bound` ([W2]).
5. `sturm_root_counting` ([W5]) — used by Lemma U.
6. `stengle_positivstellensatz` ([W8]) — the alternative route.
7. `algebraic_point_density` ([W3]) — the alternative route.

**Joins made by reading (no program checks them).**

- **J1.** The statements of [W1]-[W8] are as the read pages state them; the primary papers were
  not opened and nothing beyond those statements rests on them.
- **J2.** The exact algebraic presentation (E1-E3) is an input promise; the program checks
  examples, not the promise.
- **J3.** The link from a three-body certificate family to a polynomial formula over `Q` is a6's
  J4; this leaf does not prove it.
- **J4.** The equal-mass equilateral Lagrange solution and its `ω^2` balance are a hand check.

**Not proved here.** The deep cited theorems (EX, TS, Sturm, Stengle, density); the `Q`-output
clause of Theorem TS; the existence of a suitable certificate family; and any all-time or
integer-index decision.

**Strict closure: false.** The cited theorem is a `sorry`/read-only join, J1-J4 are read joins,
and the leaf does not close f-foundations-r6 strictly. Theorem E shows it cannot be closed
strictly without a chemlean proof rule for the existential theory of the reals: the residual is
that theorem, exactly.

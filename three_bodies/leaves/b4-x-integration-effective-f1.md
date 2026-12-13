# b4-x-integration-effective-f1: an effective, exact, terminating decision for F1/A

Serves node A and F1 of [LEAF_B.md](../../LEAF_B.md). Inventory residuals
**x-integration-r18** (a1), **r19** (a2-a4), **r20** (a5), **r21** (a6),
**r22** (a7). Kind: textbook / integration. Strategy sentence: make membership,
verification and coverage genuinely exact and effective -- discharge the textbook
and effective `sorry`s, and turn F1/A membership into a finite exact test.

Program: [b4-x-integration-effective-f1.chem.py](b4-x-integration-effective-f1.chem.py)
(19 theorems; `--sorries` lists 5). Run results are in section 12.

**Status: proved-conditional. `strict_closed = false`.** Every hand proof below is
complete as written. The leaf rests on five named `sorry`s (section 11) and the read
joins J1-J4. It supersedes both round-1
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md) and
[b4-x-integration-exact-algebra](b4-x-integration-exact-algebra.md) over the whole
range r18-r22. Nothing here is subtree H; where a claim would need H, only the
interface is stated.

## 0. What is new over the round-1 leaves

Read for this leaf: `a1`-`a7` (`.md` and `.chem.py`, full);
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md) round 1 (`.md`,
`.chem.py`, full); [b4-x-integration-exact-algebra](b4-x-integration-exact-algebra.md)
(`.md`, `.chem.py`, full);
[r2-g10-textbook-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md);
[r2-g10-textbook-sign-tower-induction](r2-g10-textbook-sign-tower-induction.md);
[r2-g10-textbook-tarski-seidenberg-fragment](r2-g10-textbook-tarski-seidenberg-fragment.md);
`CORE-c3-p2.md` (sections S2, S3, refutation item 14); `LEAF_B.md`; `CONTINUE.md`;
`B-NONH-AUDIT.md` (sections 1-2, 11); `ROUND2.md` (g10-textbook). Old status headers
were checked against the program bodies, not trusted.

| Item | Round 1 | What this leaf adds |
| --- | --- | --- |
| F1 decision route | the **a1-free tower route** decides the *energy* sign (E) | the **whole inner-pair A-certificate** -- E_in, the margin u, e, a, periapse, apoapse -- is built in one tower and every comparison is decided; a1-free and a6-free (section 2) |
| Certificate cross-check | E against the flat-sum bracket oracle | the certificate's Kepler identities and its floor decisions against an independent, tower-free oracle (a5 section 6); on the sample and on hundreds of random bound starts (section 7) |
| Completeness | random samples | the energy decision is checked on an **exhaustive finite grid** (section 4) |
| a1 kernel | character matrices, `m <= 3` | the **isolate-and-square reductions** for t <= 2 and t <= 3, as polynomial identities; the character matrices at sizes 2, 4, 8 (section 3) |
| a6 role | a6 bundled into the "F1/A procedure" | **F1 needs no quantifier elimination at all**: its decision is a finite sign computation (section 8) |

The round-1 claim "F1's sign/zero decisions do not inherit a1's conditionality" is
confirmed and strengthened: F1's decision needs *no* independence lemma. What a1 buys
is only the flat-sum/d-form **representation** and the **halt** of the bracket loop on
non-zero values; the tower route supplies both directly.

## 1. Joins made by reading, and sources

- **J1 (a1's induction).** Distinct squarefree radicals are Q-independent, for every
  n: hand proof `a1-sqrt-independence.md` sections 3-5, restated line by line in
  `r2-g10-textbook-sqrt-independence-induction.md` (read, no error found). No program
  checks it. Needed **only** by the flat-sum/d-form route; the tower route needs it not.
- **J2 (a4's induction frame).** The bare natural-number induction over tower levels.
  The table and the value rules are machine-checked (`r2-g10-textbook-sign-tower-induction.md`;
  a4's own bodies). The frame is needed only for depth > 4; F1's depth is <= 4
  (section 6), where the frame is a finite chain of the machine-checked per-level steps.
- **J3 (Kepler facts).** `eps = |u|^2/2 - K/r`, apsides as roots of
  `2 eps rho^2 + 2K rho - h^2`. Textbook; the tests are checked, the facts are not
  re-derived.
- **J4 (quoted theorems).** a6's general Tarski-Seidenberg and a7's validated-enclosure
  statement are quoted (sections 8, 9); nothing rests on their wording.

Sources, with read status: `a1`-`a7`, both round-1 leaves, the r2-g10 textbook leaves
above, `CORE-c3-p2.md`, `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md`, `ROUND2.md`:
**read**. Besicovitch 1940, Mordell 1953, Tarski 1951, Collins 1975, Basu-Pollack-Roy,
Bochnak-Coste-Roy, Lohner / Makino-Berz / Tucker, GMPS: **quoted by name only, NOT
read**. Nothing here rests on them. No float or `Decimal` run is used as proof.

## 2. The F1/A decision procedure, and the a1-free route

At an exact rational start (rational masses, `G`, positions, velocities, no two bodies
coincident), F1 must decide the sign and the zero of each scalar the certificate family
reads: `T`, `U = G sum m_i m_j / r_ij`, `E = T - U`, the inner pair energy `E_in`, the
margin `u = E_in - E`, the angular momenta `L`, `L_in`, the eccentricity `e` and the
apsides, and every equality or inequality between these and with a rational threshold.
A decides membership of the start in a semialgebraic family `Omega`, and propagates it
to the section.

**The a1-free tower route.** Every such scalar is a real number built from rationals by
`+ - * /` and `sqrt` of nonnegative elements: the only irrational inputs are
`1/r_ij = sqrt(1/q_ij)` with `q_ij = |x_i - x_j|^2` rational, and `e = sqrt(e^2)` with
`e^2` in `Q(1/r_12)`. Build the tower

    Q  <  Q(sqrt z_1)  <  Q(sqrt z_1, sqrt z_2)  <  ...

with positive radicands `z_i` (`z_i = 1/q_ij`, then `z_4 = e^2`). An element of level `i`
is a pair `(x, y)` with value `x + y s_i`, `s_i = sqrt z_i`; the a4 rule decides its
sign:

| sg x | sg y | sg(x + y s_i) |
| --- | --- | --- |
| any | 0 | sg x |
| 0 | any | sg y |
| + | + | + |
| - | - | - |
| + | - | sg(x^2 - y^2 z_i) |
| - | + | -sg(x^2 - y^2 z_i) |

**Lemma T (the route).** For every tower with radicands `z_i > 0`, and every element, the
rule terminates and returns the true sign of the real value, including 0.

*Proof (by hand, a4 section 4, restated).* Induction on the level. Level 0 is rational,
sign read exactly. At level `i > 0`, `u = x_val + y_val s_i` with `s_i > 0`: the first
four rows are immediate (`y s_i` has the sign of `y`; two terms of one sign, or one
zero). Row `(+,-)`: `x_val > 0 > y_val`, so `u > 0` iff `x_val > |y_val| s_i` iff
`x_val^2 > y_val^2 z_i` (both sides positive), i.e. `N_val > 0`; likewise `= 0` and
`< 0`, so the sign is `sg N_val`. Row `(-,+)` is the mirror. `N` is computed one level
down by the pair operations, whose values are right by the induction. Termination drops
the level by one each call. QED

**This proof uses no independence theorem.** The pair `(x, y)` is a valid *value*
representation whether or not `s_i` is in the lower field; the rule only tests real
signs. So F1's sign and zero decisions are exact and **do not rest on a1**. Only the
*uniqueness* of a flat-sum representation, and the halt of the flat-sum bracket loop,
use a1. The machine checks confirm the route: the tower energy equals an independent
bracket oracle on 400 random starts and on an exhaustive finite grid; it is unchanged
under all six orderings of the radicands; it returns the correct sign of the exact zero
`sqrt 2 + sqrt 8 - 3 sqrt 2 = 0`.

## 3. a1 (r18): the bounded independence, and its kernel

**Theorem a1.** Let `s_1, ..., s_n` be pairwise distinct squarefree positive integers.
Then `sqrt(s_1), ..., sqrt(s_n)` are Q-linearly independent.

*Proof (hand, J1).* `a1-sqrt-independence.md` splits it into (a) the one-step lemma (for
a subfield `K` of `R` and `d in K` with `d` not a square in `K`, `x + y sqrt d = 0`
forces `x = y = 0`); (b) the induction `N(n)` (`sqrt s` is not in `Q(sqrt r_1, ...,
sqrt r_n)` when `s r_I` is a non-square for every subset `I`); (c) the assembly (the
`sqrt d` over squarefree divisors `d` of the primes are a basis). `r2-g10-...-sqrt-
independence-induction.md` re-checks the induction line by line; no error found. QED

**What F1 needs: `n <= 3`.** The energy `E = T - G sum m_i m_j / r_ij` is a rational plus
three terms, so after merging by square class it is `c_0 + sum_{i<=t} c_i sqrt(s_i)` with
`t <= 3` distinct squarefree `s_i`. So the flat-sum route uses only the `n <= 3`
instance. The **machine-checked kernel** of that instance:

- the multiquadratic sign characters `chi_d(g) = (-1)^{popcount(d & g)}` have
  `H_m H_m^T = 2^m I` for `m = 1, 2, 3` -- the Hadamard matrices of sizes 2, 4, 8, i.e.
  every rank F1's three pairs can produce (`character_matrices_are_orthogonal_for_the_f1_rank`);
- the isolate-and-square step of the zero test for `t <= 2` and `t <= 3` is proved as a
  polynomial identity over real unknowns
  (`the_isolate_and_square_identity_for_two_radicals`, `..._three_radicals`).

**Precisely bounded sorry.** `f1_independence_for_at_most_three_radicals` stands for the
field-tower / automorphism step (join J1). chemlean has no field, no field degree and no
tower law, so it cannot even *state* "not in the field generated by"; the kernel is
checked. The tower route (section 2) needs no a1 at all, so this sorry is off F1's
critical path.

## 4. a2 (r19a): the sound radical stop test

**Rule.** For `V = sum_i a_i sqrt(x_i)`, `a_i in Q`, `x_i in Q_{>0}`, merge by squarefree
part, giving `V = sum_s c_s sqrt(s)`. Let `D = sum_s |c_s|` and, for `b = 0, 1, ...`,
`S_b = sum_s c_s isqrt(floor(s 4^b))`. If `|S_b| > D`, return `sign(S_b)`.

**Soundness (machine-checked, no a1).** For each `s`, `0 <= 2^b sqrt(s) - s_b < 1` with
`s_b = isqrt(floor(s 4^b))`. So `|2^b V - S_b| <= D`; if `|S_b| > D` then `2^b V` has the
sign of `S_b`, and `2^b > 0`, so `sign(V) = sign(S_b)`. Sound for any list. The program
uses this sound rule as its independent oracle (`bracket_sign`) throughout.

**Termination needs a1 -- or the tower route.** Without independence, a value `V = 0` with
nonzero merged coefficients would keep the loop running for ever. Given a1, `V != 0`, so
`b* = O(log2(D/|V|))` and the loop halts. The exact-algebra leaf's section 2 gives the
worst-case bound `b* = O(2^k B)` (polynomial in the input bit size for fixed rank;
`O(B)` for F1's `k <= 3`). Nothing is weakened: the bad case is exactly the one a1
forbids, and the tower route avoids it.

## 5. a3 (r19b): the multiquadratic span, and one correction

Let `q_ij = |x_i - x_j|^2`, `r_ij = sqrt(q_ij)`, `K = Q(r_12, r_13, r_23)`. Let `D` be the
subgroup of `Q*/Q*^2` generated by the classes `[q_12], [q_13], [q_23]`, written as
squarefree integers. The product rule `sqrt d sqrt e = g sqrt(d e/g^2)`, `g = gcd(d,e)`,
lands in the span of `{sqrt f : f in D}` and equals the group product, so `K` is that
span; `[K:Q] = 2^k` with `k <= 3` (given a1). The eight monomials
`1, r_12, r_13, r_23, r_12 r_13, r_12 r_23, r_13 r_23, r_12 r_13 r_23`:

**Correction recorded.** "The eight monomials are a Q-basis" is **false** for rank
`k < 3`; they always **span** `K`, and are a basis iff `k = 3`. Example `q_12 = 2`,
`q_13 = 8`: `r_12 r_13 = 4` is rational, so `1` and `r_12 r_13` are proportional. The
statement is corrected, not weakened: the *d-form* (the coefficient map over `D`) stays
unique and decides zero and sign at every rank. a3's uniqueness step uses a1 (J1); the
span step does not.

## 6. a4 (r19c): the tower, its depth, and its bit-size bound

**Lemma T** is section 2; its table and value rules are machine-checked on a4's *own*
method bodies (`r2-g10-textbook-sign-tower-induction.md`; used by `use("a4-sign-tower")`
here, so the checked bodies are a4's).

**Depth bound.** The F1 energy sign uses three rational radicands `z_i = 1/q_ij`, depth
`<= 3`. The full A certificate adds one level for `e = sqrt(e^2)` over `Q(1/r_12)`,
giving **depth `<= 4`** (a4 section 5 records the same count).

**Bit-size bound.** An element of level `i` is a pair of level-`(i-1)` elements; a `mul`
at level `i` squares its inputs and multiplies by `z_i`, so a rational coordinate after
`n` levels has size obeying `size_n = 2 size_{n-1} + (B+1)`, `size_0 = B`, whence

    size_n = 2^n (2B + 1) - (B + 1) = O(2^n B).

For the F1+A certificate `n <= 4`, so `size_4 < 2^5 (B+1) = O(B)`: the intermediate exact
rationals stay polynomial in the input bit size. The recurrence and its closed form are
machine-checked (`the_tower_bit_size_recurrence_has_its_closed_form`). This closes a4's
"the bit size is not bounded here".

**The frame sorry, bounded.** The a4 induction frame (J2) is the meta-statement "these
steps for every `i` give the claim for every `i`". For a *fixed* depth it is the finite
chain of the machine-checked per-level steps, with no meta-induction. F1 depth `<= 4`, so
`tower_induction_beyond_the_f1_depth` names only the statement for depth > 4.

## 7. a5 (r20): the Kepler state table, the eps >= 0 branch, and `v*`

The complete start table for S, R, M, P is
[b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md) section 4, not
restated. This leaf completes the **eps >= 0** branch (a5 section 6a) and cross-checks
the whole inner certificate.

`eps = |u|^2/2 - K/r`, `r = sqrt(s)` with `s = r^2 in Q`, `K > 0`, `uu = |u|^2 >= 0`.
The **eps test** has no squaring and no radical:

    eps >= 0  iff  uu r >= 2K  iff  uu^2 s >= 4 K^2   (both sides >= 0).

The floor test `periapse >= d` (`q(rho) = 2 eps rho^2 + 2K rho - h^2`, `h^2 = |q x u|^2 in Q`):

- `eps < 0` (bound): `d <= a` and `q(d) <= 0`, `a = -K/(2 eps)` the vertex; equivalently
  `2 eps d + K >= 0` and the sign of `q(d)`. The program's `peri_floor_oracle`.
- `eps = 0`: `q` is linear, `periapse = h^2/(2K) in Q`, so `2 K d <= h^2`.
- `eps > 0` (unbound): `q` convex, `q(0) = -h^2 <= 0`, so `periapse >= d` iff `q(d) <= 0`.

Every branch is a rational comparison or a depth-1 radical sign; none is dropped. The
machine checks: the eps test agrees with the tower sign of the same eps over 400 inputs
with all three branches reached; the `eps = 0` and `eps > 0` floor branches are decided;
and the tower's periapse floor decision equals the *tower-free* a5 oracle on hundreds of
random bound starts (`the_inner_certificate_matches_the_a5_floor_oracle`). The tower
certificate also satisfies the exact Kepler identities `(peri)(apo) = a^2 (1 - e^2)`,
`peri + apo = 2a` as sign-0 tests (`the_inner_certificate_kepler_identities_hold`).

**The critical speed `v*` (r20, the residual).** `v*` is the critical outward speed of
note 16 / H16. The table gives `Rdot` exactly; H16 gives `v*` as a **computable real**
with sound rational brackets, but equality `Rdot = v*(d)` is the parabolic escape set
`Z_Q`, which is `Sigma^0_2` and not `Sigma^0_1`, so no finite interval test decides it
(CORE-c3-p2 section S2, lemma l1: `Z` is decidable iff a computable separation `phi > 0`
exists; CORE-c3-p2 refutation item 14: no finite order of the ladder shows `v*`
non-algebraic). The sorry `v_star_equality_is_not_a_finite_test` names exactly this. `v*`
is an interface computed from the flow, not a start scalar (correcting a5's category
error).

## 8. a6 (r21): quantifier elimination, off F1's critical path

**Tarski-Seidenberg, with effectiveness (quoted, J4).** For a polynomial formula
`phi(x, c)` over `Q`, there is an algorithm returning a quantifier-free `psi(x)` with
`x in Omega := {x : exists c, phi(x,c)}` iff `psi(x)`. The **one-quantifier kernel**
(`m = 1`) is proved in
[b4-a-admission-effective-semialgebraic-qe](b4-a-admission-effective-semialgebraic-qe.md):
eliminate `c_m` by the projection `P(phi) = {lc, disc, res}`; on each cell the root
configuration is constant. The **general case** (Collins CAD with the improved BPR
projection) is quoted with bounds: the output degree obeys `d_{j+1} <= 2 d_j^2`, giving
`d_m <= 2^{2^m - 1} d_0^{2^m}`, machine-checked as a recurrence; the cell count is doubly
exponential in the number of variables. No coefficient leaves `Q`.

**F1 needs no QE.** The F1/A decision of section 2 is a finite sequence of exact sign
comparisons; it contains no quantifier, so `effective_cad_qe_general` is not on F1's
path. a6 is needed only for node A's *family membership* (M1/H4 invariant sets), where
the output `psi` is evaluated at an exact point by sections 2-3. The general case stays a
named sorry.

## 9. a7 (r22): section membership propagation

Reading (a) of the original task is false (a7 section 2). The exact parts:

- **Theorem 1 (integral saturation, exact).** Let `I_1, ..., I_k` be exact integrals of
  the flow, polynomial in the state (`E`, the vector `L`, the centre-of-mass data). Put
  `Omega* = {c : for every y in Sigma with I(y) = c, y in Omega}`. `Omega*` is
  semialgebraic by a6. Then for every rational `x0` with finite `tau(x0)`,
  `I(x0) in Omega*` implies `Phi(x0) in Omega`. *Proof.* `I` is constant along the flow,
  so `I(Phi(x0)) = I(x0) = c`, and every section point with integral value `c` lies in
  `Omega`. The test `I(x0) in Omega*` is exact: `I(x0)` is rational and `Omega*` is given
  by a6. QED This is the (a)-statement in its only exact form.
- **Theorem 2 (enclosure, conditional).** Under the a7 hypotheses (H1)-(H3), the
  dovetailed validated-Taylor procedure `P(x0)` halts and is correct when `Phi(x0)` is in
  the interior of `Omega` or of its complement. Conditional on validated integration (J4).

**Residue (the sorry `boundary_equality_for_transcendental_images`).** The starts
undecided are exactly those with `Phi(x0)` on the boundary of `Omega`: (U1) an integral
boundary is decided exactly by Theorem 1; (U2) a non-integral boundary is the open join
H-bd (a transcendental image with an equality no algebraic method of a1-a4 decides);
(U3) infinite or tangential crossing is S2/M0, not A. So a7 reduces to the exact
saturation Theorem 1 plus the open boundary join.

**Interface with A.** `admit(x0)` = the conjunctions of the exact sign/equality tests of
sections 2-7; membership in `Omega` is a6; propagation is `Omega*` (a6 again) or the
enclosure procedure. The whole is a finite exact test at `x0`; the only non-finite parts
are a6's general QE and the H-bd boundary.

## 10. Residual IDs covered

| ID | Obligation | Where | Status |
| --- | --- | --- | --- |
| r18 | a1 independence | section 3 | kernel checked (characters, reductions); bounded sorry; off F1's path |
| r19 | a2-a4 | sections 4-6 | a2 sound (checked) / halt (a1 or tower); a3 span (checked) + corrected basis; a4 tower + bit size (checked), frame sorry depth > 4 |
| r20 | a5 table + `v*` | section 7 | full inner certificate decided and cross-checked; eps >= 0 complete; `v*` computable real, equality sorry |
| r21 | a6 QE | section 8 | `m=1` proved; general quoted (+ checked degree recurrence); off F1's path; sorry |
| r22 | a7 propagation | section 9 | Theorem 1 exact; boundary join sorry |

## 11. Named `sorry`s, and the joins

**Sorries (5).** `f1_independence_for_at_most_three_radicals` (r18);
`tower_induction_beyond_the_f1_depth` (r19); `v_star_equality_is_not_a_finite_test` (r20);
`effective_cad_qe_general` (r21); `boundary_equality_for_transcendental_images` (r22).
Each is a **precisely bounded** smaller statement, not the parent: the last three are
quoted-theorem or open-dynamical joins, and the first two are complete hand proofs
chemlean cannot express (no field, no induction over a data structure). Neither the
general theorem nor any theorem was weakened, and no case was dropped.

**Joins by reading.** J1-J4 (section 1). Section 2's route is machine-checked except the
induction frame (J2), which F1 does not need. Nothing rests on an unread source.

## 12. Checks (exact; no float, no Decimal)

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-effective-f1.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-effective-f1.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-effective-f1.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-effective-f1.chem.py
```

Results:

```
full certificate decided: True (tower)
energy tower vs oracle: -1 -1
not finished (19 theorems; resting 5 on sorry, 2 on assumptions)
```

`--sorries` lists exactly the five above. `ruff check` (All checks passed) and
`ruff format --check` (already formatted) pass. The program `use`s `a4-sign-tower`, so the
checked Tower/Num bodies are a4's own.

**Shown, machine:** the tower energy vs the independent bracket oracle (400 random
starts) and on an exhaustive finite grid; order-independence under all six radicand
orderings; the exact-zero collapse and the dependent-radical sign; the full inner
certificate's Kepler identities; the tower periapse floor decision vs the tower-free a5
oracle; the pair-gap floor test at t=0 is rational; the eps test vs the tower with all
three branches; the eps = 0 and eps > 0 floor branches; the character matrices at sizes
2, 4, 8; the isolate-and-square reductions for t <= 2 and t <= 3; the tower bit-size
recurrence and closed form.
**Shown, hand:** Lemma T (section 2), a1 (section 3), the a2 soundness/halt (section 4),
the a3 span/basis correction (section 5), the a4 depth/bit size (section 6), the a5
table and branches (section 7), the a6 `m=1` reduction (section 8), a7 Theorems 1-2
(section 9). **Not done:** assembly into `general_theorem.chem.py`; the general QE beyond
the quoted theorem; `v*` equality; the H-bd boundary; the a1 field step and the a4 frame
beyond depth 4; no node or parent is closed.

# b4-a-admission-radical-tower-complete

Node A of [`LEAF_B.md`](../../LEAF_B.md). Carries inventory residuals
**a-admission-r1, r2, r3, r4** of [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 2:
a1 sqrt-independence, a2 sign test, a3 multiquadratic span/basis, a4 tower
induction. Program:
[`b4-a-admission-radical-tower-complete.chem.py`](b4-a-admission-radical-tower-complete.chem.py).

**Status: proved-conditional, `strict_closed = false`. Zero `sorry`.** The
*decision* — an exact, terminating zero-and-sign test for an element of
`K = Q(r12, r13, r23)` given as a d-form — is proved with **no `sorry` of its
own**. It is carried by the quadratic tower and never uses radical independence.
The only open steps are **hand joins J1-J3** below: the general spanning
for an arbitrary start, the four-step composition of the machine-checked
one-step rule, and the host semantics of `Fraction`/`isqrt`.

This supersedes the two earlier leaves
[`b4-a-admission-radical-independence-sign`](b4-a-admission-radical-independence-sign.md)
and [`b4-a-admission-multiquadratic-tower`](b4-a-admission-multiquadratic-tower.md)
and the earlier draft of this stem. It edits neither of the other two.

## What changed from the previous version of this leaf

The previous version was `proved-conditional` with **2 `sorry`s**
(`radical_independence`, and the d-form basis/zero test conditional on it) and 4
hand joins. Both `sorry`s are now **removed, not weakened**, for a reason that is
itself the resolution of r1 and r3:

- The decision reads the *sign of the real value* by exact tower arithmetic. It
  never extracts coefficients from a value, so it never needs the statement
  "distinct squarefree radicals are `Q`-independent" (INDEP).
- INDEP is moreover **not statable in its natural form** in chemlean (Section 8,
  "Obstruction", with the reproduced errors). The probes show the natural
  formulation is rejected; they do not show that no reformulation exists (a
  specific instance can be restated algebraically). Either way the decision never
  uses INDEP, so the previous `sorry` is not a step the decision needs.
- The canonical-d-form *uniqueness* (the old second `sorry`) is likewise not
  needed: a non-canonical input is still decided correctly
  (`the_decision_accepts_any_squarefree_keyed_d_form`). r3's "zero test" is now
  the decision's own exact zero detection, which needs no coefficient uniqueness
  (it rests on J1/J2 like the rest of the decision).

New machine-checked content: the input-class lift made total by a class-reduction
`canonical` (r2, `the_decision_accepts_any_squarefree_keyed_d_form`); the
spanning display verified by integer arithmetic so the decision does not rely on
`isqrt` returning the exact floor (`subset_representatives_are_exact`); the
one-step true-sign claim now stated and `show`n at **every** level `1..4`
(previously levels `2..4` only compared the dispatch); and a level-0 base check.

## Joins made by reading, and sources

- **J1 (general spanning).** For a key `d` of a d-form, `subset_for` finds a
  subset `S` of the class generators and an integer `m` with
  `prod_{g in S} g = d m^2`, so `prod_{S} sqrt(g) = m sqrt(d)` as real numbers
  (using `sqrt(a b) = sqrt a sqrt b` for `a, b > 0`). The display of `D` as the
  squarefree subset products is checked on the fixed class lists
  (`subset_representatives_are_exact`); the claim for every rational start is read
  from the construction of `class_group` in the program.
- **J2 (the four-step composition).** The one-step dispatch and the arithmetic
  value rules are machine-checked at **every** level `1..4` on the real bodies of
  a4's `Tower` (`the_one_step_sign_rule_holds_at_every_level_up_to_four`,
  `the_arithmetic_value_rules_hold_at_every_level_up_to_four`), and level `0` is
  exact (Section 5, `the_level_zero_sign_is_a_spot_check`). chemlean has no rule
  to iterate over the tower's level structure, so the finite chain
  `P(0) => P(1) => P(2) => P(3) => P(4)` is a hand application of the checked,
  level-uniform step. This is the one real open step of the decision.
- **J3 (host semantics).** `Fraction` comparison at level 0 is exact, and
  `math.isqrt(n) = floor(sqrt n)` for `n >= 0`. Read from the Python docs and the
  standard library — the language itself. The decision does not need `isqrt`'s
  floor value to be exact: the returned `m` is verified by `m*m*d == prod`.

| Source | Read status |
| --- | --- |
| `a1-sqrt-independence.md` | read in full (Sections 3-5 = INDEP) |
| `a2-radical-sign-sound.md` | read in full |
| `a3-multiquad-reduction.md` | read in full |
| `a4-sign-tower.md` and its `.chem.py` | read in full |
| `r2-g10-textbook-sqrt-independence-induction.md` | read (its induction of a1) |
| `r2-g10-textbook-sign-tower-induction.md` | read (the per-level dispatch) |
| `LEAF_B.md`, `B-NONH-AUDIT.md` section 2, `CONTINUE.md` | read |
| notes 79/117 | **not read**; nothing rests on them |
| Besicovitch (1940), Mordell (1953) | **quoted, not read**; nothing rests on them |

No float literal appears in the program; every number is an exact integer or
`Fraction`. No float run is used as proof.

## 0. The claim, and what each residual asked for

Let `q_ij = |x_i - x_j|^2` be positive rationals and `r_ij = sqrt(q_ij)`. Then
`K = Q(r12, r13, r23)` has degree `2^k` with `k <= 3` (a1/a3's hand proof; the
decision does not use the degree). The lemma asks for one
terminating exact zero-and-sign decision for elements of `K`, plus four repairs:

| Residual | Asks for | Where resolved |
| --- | --- | --- |
| r1 | sqrt-independence as a *procedure*, not one whole-theorem `sorry` | Sections 2, 8 |
| r2 | a2's coefficient/input class lifted from `Fraction` to a3's field | Section 3 |
| r3 | a3's basis corrected: d-form over `D`; uniqueness + zero test | Sections 1, 4 |
| r4 | a4's tower induction (sign rule for `x + y sqrt z`) at every level `<= 4` | Section 5 |

The decision is Section 6. The tower route is unconditional **of INDEP**, but,
like the whole decision, it rests on the hand joins J1-J3.

## 1. The field `K`, the corrected basis, and the tower

### 1.1 Square classes and the corrected d-form (r3)

For a positive rational `q = u/v`, write `uv = s k^2` with `s` squarefree (the
product of the primes of odd exponent). Then `q = s (k/v)^2`, and `s` is unique.
Write `q_ij = s_ij m_ij^2`, so `K = Q(sqrt(s12), sqrt(s13), sqrt(s23))`.

Let `D` be the subgroup of `Q*/Q*^2` generated by the three classes, represented
by distinct squarefree positive integers; `|D| = 2^k`, `k <= 3`. The product rule is

    sqrt(d) sqrt(e) = g sqrt((d/g)(e/g)),   g = gcd(d, e),   (d/g)(e/g) squarefree.

The *d-form* of `z` is the family `(c_d)_{d in D}` with `z = sum c_d sqrt(d)`.

**Correction (the task's "eight monomials are a basis").** The eight monomials of
`r12, r13, r23` always **span** `K`, but are a **basis only at rank `k = 3`**. At
`k = 2` they are dependent: with classes `2, 3, 6`, `r12 r13 = sqrt 6 = r23`. So
"basis of eight monomials" is false below rank 3. The spanning object the algorithm
uses is the d-form over `D`. The program checks the dependency
(`every_d_form_element_lies_in_the_span_of_the_three_classes`) and `|D| in {1,2,4,8}`
(`the_class_group_has_order_two_to_the_rank`).

**Spanning (J1).** The `Q`-span of `{sqrt(d) : d in D}` contains `1`, is closed
under the product rule, is a finite-dimensional subring of `R`, hence a domain,
hence a field, and contains the three generators; so it equals `K`. This uses no
independence.

### 1.2 The quadratic tower

A tower is `K_0 = Q ⊂ K_1 ⊂ ... ⊂ K_n`, `K_i = K_{i-1}(sqrt(z_i))`, `z_i > 0`
real. An element of `K_i` is a pair `(x, y)` with value `x + y s_i`,
`s_i = sqrt(z_i)`. The pair is not unique when `z_i` is a square in `K_{i-1}`;
every rule is proved for the **real value**. With `s^2 = z`:

- `(a,b)(c,d) = (ac + bd z, ad + bc)`, `N(x,y) = x^2 - y^2 z` (a4's identities);
- sign rule for `u = x + y s`, `s > 0`: `sg u = sg x` if `y = 0`; `sg y` if `x = 0`;
  `sg x` if `sg x = sg y`; `sg x * sg N` if `sg x = -sg y`.

`K` sits in a tower of depth `<= 3` (one level per class `sqrt(s_ij)`); adding the
eccentricity `e = sqrt(e^2)` gives depth `<= 4`.

## 2. r1: sqrt-independence as a procedure

**The finite procedure (machine-checked).** For a finite list of squarefree
generators `gens`, `independence_certificate(gens)` is True iff the `2^n` subset
products have **pairwise distinct squarefree parts**. It is computed exactly and
terminates. Standard `F2`-linear algebra: the subset classes are distinct iff
`gens` are linearly independent in `Q*/Q*^2`. The program checks this
classification on independent and dependent lists
(`the_independence_certificate_classifies_independent_and_dependent_sets`).

**Why the decision does not need the field theorem.** The decision of Section 6
evaluates a d-form in the tower. Evaluating `sum c_d sqrt(d)` needs only the
**spanning** fact (Section 1.1), not the uniqueness that INDEP gives. So the
*procedure* is checked, and the *field theorem* is not used. It is not merely
unused, however: in its natural form it is not statable as a chemlean proposition
(Section 8). Thus r1 is answered twice over — the decision is a terminating
procedure that decides every membership/sign question node A asks, and the field
theorem it replaces has no machine-checkable statement in this language.

## 3. r2: the input class lifted from `Fraction` to a3's field

a2's `radical_sign` required each radicand `x_i` to be a `Fraction`; a3 produces
elements of `K` as d-forms keyed by squarefree integers with rational
coefficients. The lift is now **total**:

- **Input class.** `canonical(v)` moves each key `d` to its squarefree part `s`,
  with `sqrt(d) = m sqrt(s)`, `m = sqrt(d/s)`, adding `c*m` at key `s`. Any d-form
  keyed by positive integers becomes a d-form over `D`. `field_sign(gens, v)`
  signs a d-form over the classes of `gens`; the program feeds a3's actual energy
  output (`a3.energy`, a d-form with `Fraction` coefficients) into the decision
  (`the_decision_accepts_a3s_d_form_and_signs_it_exactly`) and shows the decision on
  `canonical` of several radicand-keyed forms, including
  `sqrt18 + sqrt8 - 5 sqrt2 = 0`
  (`the_decision_accepts_any_squarefree_keyed_d_form`).
- **Soundness and agreement.** The lifted a2 bracket is sound unconditionally
  (a2 Section 4 uses neither a1 nor independence: `2^b V - S_b` is a sum of
  brackets in `[0,1)`); the program checks on 300 random d-forms that it
  agrees with the tower decision (unconditional of INDEP) wherever it fires
  (`the_lifted_a2_bracket_agrees_with_the_tower_decision`; evidence, not proof).

So r2 — "a2 accepts only `Fraction`" — is fixed: the decision consumes a3's class
directly (`Fraction` coefficients over integer keys, not `Fraction` radicands).

## 4. r3: spanning and the zero test (no INDEP)

Given only **spanning** (Section 1.1), the `2^k` numbers `{sqrt(d) : d in D}` are
a spanning set of `K`, and the decision evaluates any d-form in them. The zero
test node A needs is

    z = 0  iff  field_sign(gens, d-form of z) == 0,

which the decision supplies by exact tower arithmetic, with no coefficient-matching
(correctness by J1 and J2, as for the whole decision). The two directions are:

- `z = 0` (empty or cancelling d-form) ⇒ `field_sign` returns `0`
  (`the_tower_decision_sees_exact_class_equalities_as_zero`: `sqrt8 - 2 sqrt2`,
  `sqrt12 - 2 sqrt3`, `(sqrt2+sqrt3)^2 - 5 - 2 sqrt6` are all seen as `0`);
- a value that is nonzero ⇒ `field_sign` returns `+-1` by the induction of
  Section 5, without any test of the coefficients.

The canonical-d-form **uniqueness** ("`z = 0` iff every `c_d = 0`") is the
statement INDEP gives. It is **not needed**: the decision reads the value, so a
non-canonical input is decided correctly (Section 3), and the zero test above
does not reference coefficients. This is why the old second `sorry` is removed.

## 5. r4: the one-step sign rule at every level `<= 4`

**One-step lemma (table).** Let `z > 0`, `s > 0`, `s^2 = z`, `u = x + y s`,
`N = x^2 - y^2 z`. Then `sg u` is given by the table of Section 1.2.

*Proof.* If `y = 0`, `u = x`; if `x = 0`, `u = y s` with `s > 0`. If `x, y` have the
same sign, so does `u`. If `x > 0 > y`: `u > 0 iff x > -y s = |y| s iff x^2 > y^2 z`
(both sides positive, square) `iff N > 0`, and likewise `u = 0 iff N = 0`; so
`sg u = sg N`. The row `x < 0 < y` is the negation: `sg u = -sg N`. QED

**Machine-checked at every level.** The program runs the **real body** of
`Tower.sign` at each level `l in {1,2,3,4}` with the signs of `x, y` (and, when the
body asks, of `N`) supplied as the induction hypothesis at level `l-1`
(`given(given facts)`), and for **every** sign pair `(sx, sy)` — with the sign
`sn` of `N` as well when the body consults the norm (the loop skips `sn` where
the body never consults it, since the output then does not depend on it) — it
`show`s that the output is `sg(x + y s)`
(`the_one_step_sign_rule_holds_at_every_level_up_to_four`). The value rules
(`add, neg, mul, norm`) are likewise `show`n at every level `1..4` to compute the
right real values (`the_arithmetic_value_rules_hold_at_every_level_up_to_four`), so
the `N` the body signs is `x^2 - y^2 z`. Level 0 is exact
(`the_level_zero_sign_is_a_spot_check`).

**The bounded induction (J2).** Let `P(l)`: at level `l`, `sign` returns the true
sign of every element.

- `P(0)`: the sign of a rational is `(a>0)-(a<0)`, exact.
- `P(l-1) => P(l)`: `sign(l,(x,y))` calls `sign(l-1,x)`, `sign(l-1,y)` and
  possibly `sign(l-1,N)`; by `P(l-1)` these are the true signs of `x, y, N`, and
  `N` has value `x^2 - y^2 z` by the checked value rules; the checked table gives
  `sg(x + y s_l)`. Termination: each call drops the level; level 0 makes no call.

For depth `<= 4` this is the **finite chain** `P(0) => P(1) => P(2) => P(3) => P(4)`,
four applications of the machine-checked, level-uniform implication. The chain
itself is hand-written (J2); the one-step content of each application is
machine-checked. So r4 is resolved for `depth <= 4` and no unbounded `n`-schema is
needed.

## 6. The decision: correctness and termination (r1-r4 assembled)

**Definition.** Let `gens` be the squarefree classes of `q_12, q_13, q_23` (at
most three; at most four with the eccentricity). For a d-form `v = {d: c_d}` with
`d in D` and `c_d in Q`,

    field_sign(gens, v) = sign( dform_to_tower(gens, v) ),   field_zero = (sign == 0),

where `dform_to_tower` builds one tower level `sqrt(g)` per class `g in gens` and
evaluates `sum c_d sqrt(d)` using `sqrt(d) = (prod_{g in S} sqrt(g)) / m`.

**Theorem (decision, hand proof).** For every rational start's d-form `v`,
`field_sign(gens, v)` terminates and returns the true sign in `{-1, 0, +1}` of the
real number `sum c_d sqrt(d)`, and it returns `0` exactly when that number is `0`.

*Proof.* Termination: the tower has `|gens| <= 4` levels and every operation is an
exact rational computation; `subset_for` runs over `2^{|gens|}` subsets.
Correctness: by the spanning fact (Section 1.1) the tower value equals
`sum c_d sqrt(d)`; by the bounded induction of Section 5 its sign is the true sign
at depth `<= 4`; the zero case is the row `sg u = 0` of the table. No step uses
INDEP. QED

**Totality and agreement (checked on samples).** The decision returns
`-1, 0, +1` on a 200-case sample of d-forms in the rank-3 field
(`the_decision_returns_a_sign_for_every_d_form_in_K` is a sample, not a proof of
totality; the general totality for every d-form is the hand proof of Section 6)
and agrees with an independent 200-bit rational enclosure wherever that separates,
over 400 random d-forms (`the_tower_decision_agrees_with_an_independent_enclosure`;
evidence only, not proof).

## 7. Kepler landing and the node-A interface

The inner-pair certificate lands at depth 2; the combined section certificate
(three distances plus the eccentricity) lands at depth 4; both are decided exactly
(`the_inner_pair_certificate_lands_at_depth_two`,
`the_combined_certificate_lands_at_depth_four`). The interface is `field_sign`,
`field_zero`, `canonical`, and the lifted `dform_sign_bracket`; no other primitive
is needed.

## 8. Obstruction: INDEP is not statable in its natural form (r1, r3 negative half)

The field theorem "distinct squarefree radicals are `Q`-linearly independent" is
not statable in its **natural** form in chemlean as a proposition with a
machine-checkable statement, so it can be neither proved nor stated as a theorem
in that form. Two reproduced errors establish this for the natural formulation.

(A `sorry` can still carry the general claim as prose: `a1-sqrt-independence.chem.py`
does exactly that with `sqrt_independence`. But a `sorry` is a named gap, not a
proof, and this leaf does not depend on it.)

1. An `unknown` cannot be given irrational constraints. This program is rejected:

       from chemlean import *
       a, b, r = unknown("a"), unknown("b"), unknown("r")
       @theorem
       def probe():
           with given(r * r == 2, r > 0, a * r + b == 0):
               return show(a == 0 and b == 0)

   with `error: no case was found in which '- 2 + r^2 == 0' and 'r > 0' and
   'a r + b == 0'. If there is one, name it with example=..., with a number for
   each unknown`. The prover demands a rational witness; `r^2 = 2` has none.

2. A symbolic `Q`-linear combination cannot be formed. chemlean has the exact
   `sqrt 2` as an `Algebraic` (`turn(1/8)+turn(-1/8)` squares to `2`, `show`n), but
   `a * root_2` is rejected: `error: cannot multiply an unknown by
   Algebraic(8, (0, 1, 0, -1), 1): it is not an exact number`.

What the probes show is scope-limited: they reject the natural formulations above.
They do **not** show that no reformulation exists. A *specific* instance can be
restated algebraically — for example "`sqrt 3` is not in `Q(sqrt 2)`" becomes
"`2pq = 0` and `p^2 + 2q^2 = 3` have no rational solution" — a statement about
rationals `p, q`. What has no chemlean form as a proposition is the
single general statement over all fields of the kind the old `sorry` named. Since
the decision uses only the finite class table and its exact value test, the
missing general statement does not affect it.

The finite half — the class-table certificate, and the decision's exact value
test — is machine-checked (Sections 2, 3). The field-theoretic half is not used by
the decision. So r1 is answered by the procedure plus this obstruction, not by a
hand `sorry`.

## 9. What is shown, the joins, the corrections

**Shown by hand:** Sections 1-6. **Corrected as posed:** the eight monomials are a
spanning set, a basis only at rank 3 (Section 1.1).

**Machine-checked (exact, all in the program):** the independence certificate and
its classification on the listed class sets; the class-group orders, squarefreeness,
and the product rule on `D` for the listed gens; the eight-monomial dependency; the
exact subset display `prod = d m^2` on the listed class lists; the d-form evaluation
in the tower, including the input-class reduction `canonical` on the listed cases;
the exact-zero cases; the one-step true-sign
table at every level `1..4` for every sign pair, and the norm sign where the body
consults it; the arithmetic value rules at every level `1..4`; the level-0 base
check; the Kepler depth-2 and depth-4 landings; a3's d-form being signed.

**Checked on samples (evidence, not proof):** a 200-case sample that the decision
returns a sign (`the_decision_returns_a_sign_for_every_d_form_in_K`; general
totality is the hand proof of Section 6); the tower/enclosure agreement over
400 random d-forms where the enclosure separates; and the lifted a2 bracket's
agreement with the tower decision over 300 random d-forms
(`the_lifted_a2_bracket_agrees_with_the_tower_decision`).

**`sorry`s: none.** `uv run chemlean --sorries` reports no sorry item.

**Joins made by reading:** J1 (general spanning), J2 (the four-step composition),
J3 (host semantics). Listed at the top of the program and in the table above.
`--evidence` marks `the_one_step_sign_rule_holds_at_every_level_up_to_four` and
`the_arithmetic_value_rules_hold_at_every_level_up_to_four` as resting on
**assumptions** — these are exactly the `given` hypotheses of the induction step
at each level (`s > 0`, `s^2 = z`, the true signs of `x, y, N`), which is the
structure of an induction, not an extra premise.

**Not shown / open:** J1's general-input form, J2's composition, and J3's host
semantics. J1 and J2 are language limitations (chemlean has no quantifier over the
data of a start, and no induction over a data structure like a tower), not missing
mathematics; the per-case content is machine-checked. J3 is trust in exact
`Fraction` comparison and in `isqrt` only through the verified `m*m*d == prod`.
The general correctness of `Tower.sign` for `every` tower is a4's own hand join;
this leaf uses it only at depth `<= 4`, with the one-step content checked.

## 10. Checks (exact)

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-a-admission-radical-tower-complete.chem.py
# prints:
#     certificate [2,3,5]: True ; [2,3,6]: False
#     |D| for [2,3,5]: 8
#     tower sign of 1 + sqrt2 - sqrt3: 1
#     tower zero of sqrt8 - 2 sqrt2: True
#     sqrt18 + sqrt8 - 5 sqrt2 seen as zero: True
#     depth-2 Kepler decided: True ; depth-4 decided: True
#     not finished reported: false (no sorry)
# -> ok (15 theorems; resting 2 on assumptions); exit 0
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-radical-tower-complete.chem.py
# -> ok (15 theorems; resting 2 on assumptions); NO sorry listed
uv run ruff check  ...chem.py       -> All checks passed!
uv run ruff format --check ...chem.py -> 1 file already formatted
```

Only the two owned files were written; no old leaf, chemlean, main checkout or
other worktree was modified; no commit was made. The full-theorem check
`--sorries three_bodies/general_theorem.chem.py` was not run: nothing there changed.

**Residuals, final.** r1: the decision is a terminating exact procedure and the
general field statement is not statable in its natural form (Section 8) and is not
used — answered for the decision. r2: input class
lifted and made total — resolved. r3: basis corrected to the d-form over `D`;
zero test = the decision's exact zero detection, no INDEP — resolved for the
decision. r4: the one-step rule proved by machine at every level `<= 4`; the
composition is the single hand join J2. Independent review by a second agent is
still owed before any node closes.

# h4-k7-clock-no-integral-rule: three independent boundaries, and the self-verification barrier

Serves core `k7-clock`. Kind: impossibility, about the tool, not about three bodies.

Status: **proved-conditional (metatheorem).** The clock layer's analytic steps are outside chemlean
for **three independent reasons**, and the reason the earlier attempt named — a missing rule for the
integral — is only the first. Two of the three boundaries are **machine-witnessed** by the companion
program (no `sorry`); the third is machine-witnessed in its vocabulary and its atom reader. What is
left unshown is one finite read of the language's surface. **Not strictly closed, and provably so:**
this leaf asserts a property of the running tool, and §7 proves that no leaf asserting a property of
its own tool can be strictly closed. That is a precise obstruction, not a gap in the argument.

**What this pass changes against the earlier attempt at this file.** The earlier attempt established
one boundary (the term/rule grammar has no integral) and a meta-obstruction ("no formula can mention
the grammar"). This pass does four things it did not:

* it exhibits a **second, independent boundary** — the language has no exact trigonometric function
  of a variable — and *proves it insufficient* to name one remedy: an integral rule alone would not
  reach the clock layer, because the clock's statements need `cos u` and `sin u` of a variable (§3,
  §6), a refusal on a code path (`functions.py:32 _plain`) the integral rule does not touch;
* it **machine-witnesses** the three boundaries' *independence*: the turn-integrals statement is
  refused by two different checks, neither implying the other (§6);
* it **separates the three missing rules** into B-I, B-T and B-U (§2–§4) and says, boundary by
  boundary, which clock fact each one blocks — the earlier attempt's remedy list is correct but was
  a wish list, not a proof that each item is needed;
* it **proves** the meta-obstruction as a *self-verification barrier* and **refutes the reflection
  escape** (§7), which the earlier attempt did not consider; its reason ("no formula can mention the
  grammar") is true but is only the B-U part of the sharper statement.

The companion program [h4-k7-clock-no-integral-rule.chem.py](h4-k7-clock-no-integral-rule.chem.py)
has no `sorry`: `uv run chemlean` says "ok (20 theorems)".

## 1. What the lemma says, and which part is corrected

The task's lemma has two directions:

* **Necessity (true).** Without a chemlean rule for the integral, the named `sorry`s of the clock
  layer are unavoidable.
* **The named remedy (incomplete).** The lemma says they are unavoidable "without a chemlean pull
  request adding **an integration rule**".

The first direction is true and is sharpened below to a three-boundary statement. The second is the
part that is not exact: **an integration rule would not suffice.** The clock layer's statements
contain `sin u` and `cos u` for a *variable* `u` (the turn-integrals integrand, the Duhamel kernel,
the lifted angle), and chemlean refuses a wave of a variable on a code path independent of the
integral (`functions.py:32 _plain` calls `as_quantity`, which gives `None` for an `unknown`). So the
unavoidable condition is a pull request adding **three** things, listed in §6. This leaf does not
refute the lemma's implication; it proves the lemma is *too weak*, and supplies the completion. The
status word for the leaf is therefore *proved-conditional*, and the correction is carried to the
parent in §6.

## 2. Boundary B-I: no integral, and no derivative of a function

The language of chemlean at commit `4146822e2549f0246450a944471415f184ac6971` is: atoms of exactly
three kinds (`unknown`, `root`, `inverse`); formulas the polynomials in finitely many atoms;
claims comparisons `>`, `>=`, `==`, `!=` of a polynomial to zero; twelve steps
(`certificates.py:514` `_STEPS`); nine rules (the dispatch of `certificates.py:704` `_check`).

**Lemma B-I.** No atom, formula, claim, step or rule introduces `int_a^b f` or `d/dt` of an
arbitrary function. The only derivative is `certificates.py:196 _change`, the chain rule along
declared rates for a *polynomial*: `r' = p'/(2r)` for a root, `i' = -i^2 D'` for an inverse, rates
otherwise given, never derived from a function's definition.

*Proof.* `certificates.py:134 _read_atoms` accepts only `name`, `root`, `inverse` and refuses any
other kind ("nothing is known of atoms of the kind …", line 146). The twelve steps and nine rules are
finite closed lists (steps not in `_STEPS` are "unknown", line 269; rules not among the nine are
"there is no rule", line 717); none names an integral or a non-polynomial derivative; `_change`
maps polynomials to polynomials. ∎

**Machine witnesses** (program, no `sorry`):

```
the_vocabulary_has_no_integral_and_no_generic_derivative
the_rule_sets_are_exactly_the_documented_ones
the_rules_are_exactly_the_documented_nine
the_atom_kinds_are_exactly_three
the_only_derivative_is_the_chain_rule_for_a_formula
there_is_no_integral_and_no_derivative_name_to_call
```

The postulate-reduction: B-I is not exact — the
language *does* differentiate declared motions (a `moving`/rate device), so the honest statement is
"no *rule* derives the derivative of an arbitrary function, and no term former denotes one", which is
what the lemma needs.

## 3. Boundary B-T: no exact trigonometric function of a variable

This is the boundary the earlier attempt did not treat. Its content is a property of the prover's
*numeric* fragment, not of the term grammar.

**Lemma B-T.** (i) `sin` and `cos` of an `unknown` are refused before they are built. (ii) `sin`,
`cos`, `exp`, `log`, `sqrt` of a *number*, and `pi`, are inexact: each carries an error ball, so any
comparison involving one is an *error* unless the bounds settle it; in particular the comparison
`cos(1)^2 + sin(1)^2 == 1` is an error, so is `sqrt(2)^2 == 2`, and even `sin(1) == sin(1)` is an
error.
(iii) The only exact circular values are `turn(share)` at a rational *share* of a whole turn, and a
turn refuses a share it cannot hold exactly; the share parameter is a *count of steps*, not an angle.
(iv) A general angle is reached only by `phase(angle)`, which is inexact.

*Proof.* (i) `sin`/`cos` read their argument through `functions.py:32 _plain` → `as_quantity`, which
returns `None` for an `unknown` (`prover.py:196 Unknown.as_quantity`), and `_plain` raises "cannot
take sin of u: it is not an exact number or quantity". (ii) the same file's header: waves are computed
to 48 digits with a guaranteed error bound, so `sin(1)` is a ball, not a number; `language.md`
("Error bounds") says a comparison of inexact numbers that overlap is an error, never a guess. (iii)
`turn(share)` is an exact `Algebraic` (no ball); `language.md` ("Exact amplitudes" and "Limits") says
a turn cannot hold more than 256 fractions around the circle, and the program's check shows
`turn(1/1009)` refused with a message pointing at `phase`. (iv) `phase(angle)` "has a bound because pi
does". ∎

**Why this is a boundary and not a detail.** Statement (i) of the turn-integrals leaf is
`int_0^{2 pi}(1 + a cos u + b sin u) du = 2 pi`: it needs `cos u` and `sin u` for a variable, and the
*value* `2 pi`, which is not an exact chemlean number (`pi_is_inexact_and_is_not_an_exact_fraction`).
The lifted angle (S7) is `X = e cos theta`, `Z = e sin theta` for a real `theta`: an existence claim
with no integral in it, needing `cos`/`sin` of a variable. So B-T blocks clock facts that B-I does
not, and by (i) it blocks them *at the statement*, before any proof begins.

**Machine witnesses** (program, no `sorry`):

```
a_wave_refuses_an_unknown
a_wave_of_a_number_is_inexact
pythagoras_with_waves_is_an_error_not_a_theorem
even_a_wave_equals_itself_is_an_error
a_root_of_a_number_is_inexact_even_when_squared
pi_is_inexact_and_is_not_an_exact_fraction
the_only_exact_circular_values_are_turns_at_a_rational_share
an_exact_turn_refuses_a_share_it_cannot_hold
phase_of_an_angle_is_inexact
the_trigonometric_names_are_present
```

**Not claimed.** B-T does not say chemlean computes waves wrongly; it computes them with a proven
error bound. It says the *exact* fragment of the language does not contain a wave of a variable, which
is exactly what an analytic identity about a wave of a variable needs.

## 4. Boundary B-U: no solution type, no uniform quantification

**Lemma B-U.** Every chemlean theorem is a closed comparison (a polynomial-with-sqrt inequality) in
finitely many unknowns, each one real number; there is no function, set, solution or proof type, and
no quantifier over them. `use` imports a program's definitions, not a hypothesis-provenance relation;
`reaches` certifies a single finite box-to-goal instance, with rational tube data
(`certificates.md`, "Rules" and the `reaches` paragraph), not a uniform statement over all solutions.

*Proof.* An atom is an `unknown` (one real number, `Unknown.as_quantity` returns `None`) or a
`root`/`inverse` of a polynomial in earlier atoms — never a function (`certificates.py:134`). No name
in `chemlean.__all__` is a function type, a set, a quantifier or a proof predicate (machine check
`the_vocabulary_has_no_function_set_or_proof_name`). The `reaches` data are finitely many rational
places, errors and tube terms, so a `reaches` theorem is a finite reachability fact. ∎

**Why it is a separate boundary.** The clock lemma's *hypotheses* — "a classical collision-free `C^2`
solution of `q'' = -q/|q|^3 + T` on the window", "for every safe prefix" — are statements about
functions and are uniform over the solution. They are not formulas of the language, so the layer has
no hypothesis list to start from; B-U blocks the layer's *inputs*, whereas B-I and B-T block its
*steps*. Machine check: `an_unknown_is_one_number_not_a_function`,
`a_formula_and_an_inexact_quantity_are_different_kinds`.

## 5. The eight clock statements, by the boundary that blocks them

Each statement below is from a clock leaf (statement text read from
[r3-k7-clock-duhamel](r3-k7-clock-duhamel.md), [integrated-twice](r3-k7-clock-integrated-twice.md),
[turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md),
and the assembly [r3-k7-clock-continuation](r3-k7-clock-continuation.md) section 3).

| # | statement | B-I? | B-T? | where it stands as a `sorry` |
|---|---|---|---|---|
| S1 | `tau(t) = int_0^t ds/r(s)`, `T* = tau(7)` | **yes** | no | `calculus_joins` (regularised-ode) |
| S2 | `t(tau)` inverse, `dt/dtau = r` (FTC + IFT) | **yes** | no | `calculus_joins` |
| S3 | Duhamel: `delta(tau) = int_0^tau f(z) sin(tau - z) dz` | **yes** | **yes** | `sine_of_a_difference_splits`, `sorry_leaf_duhamel` |
| S4 | integrated twice: `int_0^T delta = int_0^T f(z)(1 - cos(T - z)) dz` | **yes** | **yes** | `sorry_fubini_triangle`, `sorry_kernel_integral_over_a_turn` |
| S5 | turn integrals (i)–(iv), `int_0^{2 pi}(1 + a cos + b sin) = 2 pi`, `int abs(sin) = 4` | **yes** | **yes** | four `sorry_integral_*` |
| S6 | kernel bound `abs(int_0^tau f(z) sin(tau - z) dz) <= M int_0^tau abs(sin)` | **yes** | **yes** | `sorry_assembly_duhamel_kernel_bound` |
| S7 | lifted angle: a real `theta` with `X = e cos theta`, `Z = e sin theta` | no | **yes** | `sorry_assembly_polar_angle` |
| S8 | Binet: `r = 1/u(theta)`, derivatives in `theta` | **yes** | no | not used by these leaves |

Two rows are the independent witnesses: **S1 is blocked by B-I alone** (an integral, no wave of a
variable), and **S7 is blocked by B-T alone** (a wave of a variable, no integral). So neither boundary
implies the other. S3–S6 are blocked by both. Every row is also blocked by **B-U** in the sense that
its *hypotheses* (the solution, the prefix) are not formulas; B-U is what stops the layer from being a
theorem at all rather than a step.

The floors and arithmetic of the layer are *not* blocked: `39.089664 < 39.2`, `4·39.2 < 157`,
`2·(31416/10000)·(1+39.2/1000) < 6.53`, `157·16 = 2512`, `8·2512·16 = 321536` are exact comparisons
and are machine-checked by the sibling leaves. The boundary is exactly at the analytic content.

## 6. Independence, and the corrected remedy

**Independence (machine-witnessed).** `the_turn_integrals_statement_is_refused_twice_independently`
builds the two halves of statement (i) and shows each is refused by a *different* check: `cos(u)` for
an `unknown` `u` raises "not an exact number or quantity" (B-T), while an atom of kind `integral`
raises "nothing is known of atoms of the kind integral" (B-I). Neither check is on the other's code
path — B-T's refusal is raised in `functions.py` (`_plain`/`as_quantity`), B-I's in `certificates.py`
(`_read_atoms`) — so an integral rule, which lives in `certificates.py`, leaves `functions.py`
untouched and the wave refusal standing. Both refusals, and the fact that they are raised in two
different files of the running module, are machine-witnessed by the same theorem (it reads the
origin of each error from its traceback; the mutation control in §8 makes it false). Hence the
remedy must name at least B-I and B-T; the earlier attempt's remedy list did, but as a wish list,
not as a proved necessity.

**Same statement, same shape, at the hypothesis level.** `an_unknown_is_one_number_not_a_function`
shows `Unknown.as_quantity(unknown) is None`: the reason the clock's *hypotheses* are not formulas
(B-U) is a third, again different, mechanism.

**Corrected remedy (the completion of the lemma).** The clock's named `sorry`s are unavoidable
without a chemlean pull request adding *all three*:

1. **B-I.** A term former for `int_a^b f`, the FTC and the integral's order/linearity/substitution
   laws, the product and chain rules for general functions, and `d/dt` semantics;
2. **B-T.** An exact treatment of `sin`, `cos` and `pi` as functions of a real variable with the
   identities `cos^2 + sin^2 = 1`, the addition formulas and the period — i.e. a rule that makes a
   wave of a variable a term, not an error-bounded quantity;
3. **B-U.** A function/solution type with quantification over solutions, so that the clock's
   hypotheses and its uniform conclusion are formulas at all.

The three together are *conjecturally* sufficient; this leaf proves only that each is **necessary**.
Carried to the parent ([CORE-H-k7-clock](CORE-H-k7-clock.md) blocker 1, and the strategy text
"a chemlean pull request adding an integration rule"): the blocker is not one rule but three, and a
pull request naming only the integral would not close the layer. No bound, constant or case of any
clock leaf changes; only the *description of the obstruction* is corrected.

## 7. The self-verification barrier: strict closure is impossible, proved

Strict closure of this leaf needs "every step shown, no join made only by reading". The claim is about
the running tool; its proof must establish the *identification*

> **R0.** the modules the program inspects (`_STEPS`, `_MOTIONS`, `_read_atoms`, `_check`, `_change`,
> `functions.py`) are the language and the checker that actually decide this program's runs, at the
> pinned commit.

R0 is a join by reading, and it cannot be removed, for two reasons, not one.

**Reason 1 (the language cannot name its own proofs).** No formula of the language asserts "this
program derives X": there is no syntax, rule, derivation or proof predicate, and no name in
`chemlean.__all__` is one (machine check `the_vocabulary_has_no_function_set_or_proof_name`). So no
program can carry a step that *is* the statement "the language is exactly this". This is the true core
of the earlier attempt's meta-obstruction; it is the B-U boundary applied to the tool itself.

**Reason 2 (a self-verification barrier, not a grammar gap).** Even granting a proof predicate, the
load-bearing content of R0 is *extensional*: it says the object the program reasons about and the
object executing it agree. A finite certificate is checked by *some* checker, and "that checker is the
one that ran" is again an identification made outside the certificate. This is the standard shape of
every claim a program makes about itself: a checker is never the sole authority on which checker it
is. So `strict_closed = false` is final for this leaf, whatever the language gains.

**The reflection escape, refuted.** The strongest objection is a Gödel-style route: Gödel-number the
prover's sentences, prove inside the language "sentence σ is not derivable", and read off the
impossibility. It fails. (a) The language cannot quantify over derivations — no proof predicate
(Reason 1) — so "σ is not derivable" is not a formula; a *numeric* code for σ may be an `unknown`, but
"n codes a theorem" is not expressible. (b) Even if it were, the coding "n ↦ sentence" and the
identification "this binary is that prover" are external reads, the same R0. Reflection moves the read
and does not remove it.

**Consequence.** Every leaf of this repo whose claim is a property of chemlean — this one,
[calculus-base](h4-k7-clock-calculus-base.md),
[calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md),
[section3-section5-separation](h4-k7-clock-section3-section5-separation.md) — has a provably
unattainable `strict_closed`. That is not a defect of those leaves; it is a property of
statements about a tool. Their honest maximum is what they state: the mathematical content proved by
hand, the tool content machine-witnessed, and R0 named.

## 8. What the programs report

```
uv run chemlean three_bodies/leaves/h4-k7-clock-no-integral-rule.chem.py
    -> three_bodies/leaves/h4-k7-clock-no-integral-rule.chem.py: ok (20 theorems)   [exit 0]
uv run chemlean --sorries  three_bodies/leaves/h4-k7-clock-no-integral-rule.chem.py
    -> the same line; no `sorry` is listed   [exit 0]
uv run chemlean --evidence ...   -> every theorem "rests on nothing but its own numbers"
uv run ruff check / ruff format --check on the program -> clean
```

**Non-vacuity (six mutations across five theorems, refused).** On copies under `/tmp/h4mut2/`,
outside the repo, each mutated theorem named below comes out **false**:

* replacing the wave `cos(u)` by `sqrt(u)` (which is *not* refused) in the independence witness —
  so the wave refusal is real, not that everything is refused;
* replacing the share `1/1009` by `1/4` (which a turn can hold);
* changing the exact turn identity `turn(1/6).im^2 = 3/4` to `= 1/4`;
* adding the present name `unknown` to the forbidden type list;
* adding a tenth name `fubini` to `DOCUMENTED_RULES` — the dispatch of the running `_check` then
  has nine keys, not ten, so `the_rules_are_exactly_the_documented_nine` is false;
* expecting the wave refusal to come from `certificates.py` — its traceback says `functions.py`, so
  `the_turn_integrals_statement_is_refused_twice_independently` is false.

```
the_turn_integrals_statement_is_refused_twice_independently
an_exact_turn_refuses_a_share_it_cannot_hold
the_only_exact_circular_values_are_turns_at_a_rational_share
the_vocabulary_has_no_function_set_or_proof_name
the_rules_are_exactly_the_documented_nine
```

**Certificate round-trip.** `uv run chemlean --proofs /tmp/h4proofs.json <program>` prints "ok (3
theorems about every case, checked again)". The file has `format 1`, 3 theorems, 6 statements, and
every atom is of a kind in `{name, root, inverse}` — the three kinds and no other.

**Siblings re-run here** (read for the table of §5, not re-audited):
`r3-k7-clock-continuation` "not finished (21 theorems; resting 10 on sorry, 12 on assumptions)";
`r3-k7-clock-duhamel` "7; 1 on sorry, 4 on assumptions"; `r3-k7-clock-integrated-twice` "5; 2 on
sorry, 3 on assumptions"; `r3-k7-clock-turn-integrals` "8; 4 on sorry, 1 on assumptions";
`r3-k7-clock-regularised-ode` "6; 2 on sorry, 4 on assumptions". `--sorries` lists
`sorry_leaf_*` (4) and `sorry_assembly_*` (4) on the continuation, `sine_of_a_difference_splits`,
`sorry_fubini_triangle`, `sorry_kernel_integral_over_a_turn`, the four `sorry_integral_*`, and the
four `calculus_joins` — every one in S1–S7 of §5.
`r3-k7-clock-anchor-hit-test` was **not re-run** (its program exceeds the time limit here); its one
`sorry` `sibling_hit_test_star_in_axis_units` is `(3*)`, read.

## 9. Joins made by reading, and sources

* **R0 (the one load-bearing read, §7).** The language and checker are those of the pinned chemlean;
  the running module is the one consulted. Irreducible.
* **R1 (semantics).** Each formula denotes a real number or a motion; the program's checks are
  Python-level facts about the objects.
* **R2 (the closed trig surface).** `{sin, cos, pi, phase, turn}` is the language's whole
  trigonometric surface. The program checks all five are reachable; that no sixth wave exists is read
  from `docs/specs/language.md` ("Vocabulary"). This is why §3 is not merely an existence claim.
* **R3 (the table of §5).** Each statement was matched to its `sorry` by reading the leaf markdown;
  the leaves were run, not re-audited.
* **Revision.** Pinned to chemlean `4146822`; any change to the term, rule, trig or type surface
  makes this leaf stale.

Sources, with read/quoted status.

* **Read in full:** chemlean `docs/specs/language.md`; `docs/specs/certificates.md`;
  `src/chemlean/certificates.py` (`_read_atoms`, `_change`, `_STEPS`, `_MOTIONS`, `_check`);
  `src/chemlean/functions.py` (header, `_plain`, `sin`, `cos`, `sqrt`); `src/chemlean/prover.py`
  (`Unknown`, `as_quantity`, `change`); `src/lib/foundations/calculus.chem.py` (header — `derivative`
  and `integral` act on an explicit `Series`, so they are a quadrature with a remainder, not a rule);
  `src/chemlean/__init__.py` (`__all__`).
* **Read:** `LEAF_B.md` sections H, H6, H7; `H-README.md`, `H-ROUND2.md`, `H-ROUND3.md` k7;
  `CORE-H-k7-clock`; note [89](../notes/89-b-binary-clock.md) sections 1–5; the leaves of §5 and the
  siblings of §8 (statements and `--sorries`), including [calculus-base](h4-k7-clock-calculus-base.md),
  [calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md),
  [section3-section5-separation](h4-k7-clock-section3-section5-separation.md).
* **Read but not re-audited:** the hand proofs inside those leaves. Nothing here certifies them.
* **Not read:** Hartman; Stiefel-Scheifele; any outside paper. Nothing rests on one. No float is used;
  every number in the program is an exact rational or a proven error bound quoted from the tool.

## 10. What is settled, and what is not

**Settled.** At the pinned revision the clock layer's analytic steps are outside the language for
three independent reasons: **B-I** (no integral or general derivative; Lemma B-I, machine-witnessed),
**B-T** (no exact wave of a variable; Lemma B-T, machine-witnessed), and **B-U** (no solution type or
uniform quantifier; Lemma B-U, machine-witnessed in vocabulary and atom reader). The boundaries are
independent (S1 blocked by B-I alone, S7 by B-T alone; the turn-integrals statement refused twice).
Strict closure is provably unattainable for this leaf (§7). The named remedy of the lemma is
insufficient; the corrected necessary condition is the three-part pull request of §6.

**Not settled here.**

* The hand proofs of the clock leaves and of the analysis base are not re-audited; this leaf shows
  only *why the machine cannot carry them*, not that the hand proofs are right.
* *Sufficiency* of the three-part pull request is conjectural; only necessity is proved.
* The exact scope split of note 89 (2)/section 3/section 5 is
  [section3-section5-separation](h4-k7-clock-section3-section5-separation.md)'s; the apoapsis
  counterexample and the h14/h311 window clause are
  [counterexample-propagation](h4-k7-clock-counterexample-propagation.md)'s. Nothing here uses or
  discharges them.
* **Strict closure.** Impossible (§7), final, not provisional.

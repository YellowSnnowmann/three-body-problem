# h5-mech-k3-k7-i13: change of variables and periodicity (left open, certificate named)

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K7 direct clock. Serves core
**k7-clock**, ledger row **K7-I13** of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), and the old
gap `sorry_change_of_variables_angle_time` at
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 301.

Companion program: [h5-mech-k3-k7-i13.chem.py](h5-mech-k3-k7-i13.chem.py). It checks 11
theorems with no `sorry`; `chemlean --sorries` lists nothing.

**Status: stuck. The obligation is left open.** `strict_closed = false`. chemlean cannot state
this obligation: there is no definite-integral term former, no function type for the angle clock
or its inverse or a periodic majorant, no substitution step, and no rule comparing an arc
integral with a full-period one. This leaf does not prove the obligation and does not weaken it.
It states the exact mathematics, shows with exact machine checks that no existing construct
reaches the statement, and names the precise missing certificate. No axiom is added and no
claim is bent.

## 1. The obligation, exactly

Let `theta` be a strictly increasing angle clock on `[0, 7]`, `t_m <= 7`, and let `U >= 0` be a
`2 pi`-periodic function of the angle alone. Put `W = image([0, t_m])`, of angle length at most
`2 pi`. The task's obligation is

    int_0^{t_m} dt = int_{theta(0)}^{theta(t_m)} (dt/dtheta) dtheta <= int_0^{2 pi} U(theta) dtheta.

**The exact reading (join J1).** The task's display carries no pointwise bound on `dt/dtheta` on
its face. It is not a consequence of periodicity alone: it is **implied by** the pointwise
majorant `dt/dtheta <= U(theta)` on `W`, together with `U >= 0` and the arc length being at most
`2 pi`. Without some such majorant the inequality is false (take
`dt/dtheta = int_0^{2 pi} U + 1` on a short arc). The pointwise majorant is **sufficient, not
necessary**: a spike of `dt/dtheta` above `U` on a set of small measure, paid for by slack
elsewhere, still meets the integral bound. So the leaf claims the implication, never an
equivalence.

The ledger row K7-I13 states the obligation with this majorant built in: "a nonnegative
`2 pi`-periodic majorant over an arc of length `< 2 pi` is at most its integral over
`[0, 2 pi]`". That is exactly (P) below, with `U` denoting the majorant itself. The source's
literal constants differ: [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) §6.2 equation
(13) gives a **scaled** majorant,

    dt/dtheta <= U(theta) / 0.962832,   U(theta) = 1 - e0 cos theta + GMAX |cos theta|,

and equation (14) therefore concludes `<= int_0^{2 pi} U(theta) / 0.962832 dtheta`, not
`<= int_0^{2 pi} U`. Since `0.962832 < 1`, the scaled right side is larger than `int U`, so the
source's unscaled `U` alone does not give the task's literal `<= int_0^{2 pi} U`. The task's `U`
is the ledger's abstract majorant, and the source's instance is the same argument applied to
`U / 0.962832`. Both readings are recorded; neither is silently substituted for the other.

So the obligation is the pair, and this leaf states both and assumes neither:

* **(CV) Change of variables.** `theta` is `C^1` and strictly increasing on `[0, t]` with
  `theta' > 0`, its inverse `s = theta^{-1}` is `C^1` with `s'(theta) = 1 / theta'(s(theta))`,
  and the elapsed-time integrand is `phi = 1`. Then

      int_0^t ds = int_{theta(0)}^{theta(t)} (ds/dtheta) dtheta.

* **(P) Periodicity of the majorant.** `U >= 0` is `2 pi`-periodic, `dt/dtheta <= U` on `W` (this
  `U` is the majorant; the source's scaled instance is `U / 0.962832`), and the arc `W` has
  length `0 <= L <= 2 pi` starting at `theta(0)`. Then

      int_W (dt/dtheta) dtheta <= int_W U dtheta <= int_0^{2 pi} U(theta) dtheta.

The two together give the task's display. **Nothing is weakened:** both the equality and the
pointwise majorant are kept, and the source's `U` is recorded with its `0.962832` scaling, not
quietly identified with the task's abstract majorant.

**Reading of the symbols (join J2).** On the left of (CV), `s` is the dummy of a time integral
and `phi = 1` is constant. On the right, `s = s(theta)` is the inverse of the clock, and
`ds/dtheta` its derivative. A `C^1` strictly increasing `theta` can have `theta' = 0` at points,
where the inverse is not differentiable; the source's clock satisfies `theta' >= 0.478 > 0`
(K7-D09), so the inverse rate exists by the inverse function theorem (K7-A14). The literal
hypothesis "strictly increasing" is kept as stated; `theta' > 0` is the reading of the source
under which the displayed factor is the inverse rate.

**Dependencies.** The ledger row K7-I13 lists `A05, A06, A10, A15`; the forwarded task lists
`A05, A06, A15`. The honest list for the two parts is:

* (CV): A05 (FTC-1), A06 (FTC-2), A10 (chain rule), A14 (inverse function, `theta' > 0`).
* (P): A05, A06 (finite additivity), A15 (`2 pi`-periodicity of the majorant), and **I05**
  (integral monotonicity: `U >= 0` gives `int U >= 0`), itself a BLOCKER row.

A14 and I05 are not in the ledger's K7-I13 cell; they are named here so the dependency set is not
understated. Every one of these rows is open.

## 2. The mathematics (settled; this is the analytic base, not the missing step)

Both statements are standard consequences of the definite-integral calculus. Their truth is not in
question; only their expression in chemlean is.

**Proof of (CV).** Put `s = theta^{-1}`, so `s(theta(0)) = 0` and `s(theta(t)) = t`. The classical
substitution theorem for a `C^1` change of variable gives

    int_0^t phi(s(u)) du = int_{theta(0)}^{theta(t)} phi(s(eta)) s'(eta) d eta,

with `s'(eta) = 1 / theta'(s(eta))` (A14) and endpoints ordered because `theta` increases, so no
orientation sign appears. With `phi = 1` this is exactly (CV). Equivalently, define
`F(eta) = int_{theta(0)}^{eta} (ds/dz)(z) dz`; by FTC-1 (A05) `F' = ds/deta`, and by FTC-2 (A06)
`F(theta(t)) - F(theta(0)) = int_0^t ds - 0`. The hypotheses are the classical theorem's:
continuous integrand (`phi = 1`), `C^1` change of variable with positive rate.

**Proof of (P).** Fix `a = theta(0)` and `0 <= L <= 2 pi`. By `2 pi`-periodicity the full-period
integral does not depend on where the period starts:

    int_a^{a+2 pi} U = int_0^{2 pi} U =: K.                                    (shift)

By finite additivity (A06),

    int_a^{a+2 pi} U = int_a^{a+L} U + int_{a+L}^{a+2 pi} U.

The second term is an integral of `U >= 0`, hence `>= 0` by integral monotonicity (I05). So

    int_a^{a+L} U <= int_a^{a+2 pi} U = K.

The pointwise majorant gives `int_W (dt/dtheta) <= int_a^{a+L} U`. For `L = 2 pi` the remainder
term is the empty integral `0` and the bound is an equality; for `L = 0` it is trivial. No case is
dropped: `L` runs over the whole closed interval `[0, 2 pi]`, and `U >= 0` is used only where
needed (the remainder). No bound is widened.

## 3. What the prover's language can hold

The prover is a checker for exact polynomial and square-root comparisons in finitely many real
unknowns, at the checkout pinned by `pyproject.toml` and actually imported by `uv run`
(`/home/ubuntu/work/chemlean`, commit `4146822`, identical to
`worktrees/chemlean/src/chemlean`). Its whole surface is:

* **Atoms** (`certificates.py:134 _read_atoms`): `unknown` (one real, optionally bounded), `root`
  of a polynomial, `inverse` of a polynomial. Any other kind is refused with
  `nothing is known of atoms of the kind <kind>`.
* **Formulas:** polynomials in finitely many atoms. There is no function, set, interval or proof
  type. `Unknown.as_quantity` returns `None`: an unknown is one number.
* **Claims:** `>`, `>=`, `==`, `!=` of a formula to zero.
* **Steps** (`certificates.py` `_STEPS`): exactly `given, moving, above, exists, sum, absurd,
  equal, nonzero, factors, square, use, kept`.
* **Motions** (`certificates.py` `_MOTIONS`): exactly `lasts, happens, settles, joined, reaches`.
* **Derivative** (`certificates.py:196 _change`, `prover.py change`): the chain rule along
  **declared** rates. For a root `r` of `p`, `r' = p'/(2r)`; for an inverse `i = 1/D`,
  `i' = -i^2 D'`; otherwise the rate is supplied by hand. It never differentiates an arbitrary
  function, never inverts a derivative, and refuses without a rate list.

There is no term former taking an integrand and endpoints to a number. No name `integral`,
`substitute`, `periodic` or `monotone` is in `chemlean.__all__`; calling one is a `NameError`. An
integral, function, periodic or monotone atom is refused by the atom reader. A conclusion about a
changed variable or an arc integral has no step and no rule that derives it.

## 4. Why each existing construct fails to reach the obligation

* **`exact`, `assert`, `@theorem`, `unknown` + `given` + `show`.** These check exact arithmetic
  and polynomial identities. They can hold each side of (CV) or (P) as an independent unknown,
  but the relation is then a hypothesis. Section 6 witnesses both vacuity encodings.
* **`change(formula, rates)`.** This is a **forward** derivative with rates supplied by hand.
  `change(x**2, [(x, v)]) == 2 x v` is a real, exact check, and it refuses without a rate list. It
  cannot invert `theta` to get `s`, cannot form `ds/dtheta` from `theta`, and cannot produce
  `int (ds/dtheta) dtheta`. So it reaches neither (CV) nor the shift identity behind (P).
* **`lasts`, `gronwall`, `happens`, `settles`, `joined`, `reaches`.** These propagate a declared
  rate and bound inequalities. `gronwall` is the integral form of the mean-value inequality
  *assuming* a rate bound; it does not construct an integral, substitute a variable, or compare an
  arc with a period.
* **`sin`, `cos`, `pi`, `phase`, `turn`.** `sin(unknown)` and `cos(unknown)` are refused
  (`ChemError`); `sin(pi)` is an inexact `Quantity`, and `turn` is exact only at a rational share
  of a whole turn. So even the concrete periodic majorant `1 - e0 cos theta + GMAX |cos theta|` is
  not an exact function of a symbolic angle, and its turn integral cannot be formed.
* **`@law`.** A law maps a concrete Python case to a bool; it is not a mathematical function that
  can be quantified over, differentiated or integrated, so it cannot carry `theta`, `s` or `U`.
* **`sorry`.** This marks a step still missing. It is not a proof and adds no power; this leaf
  therefore records the obligation in prose and in the program's witnesses rather than hiding it
  behind `sorry`.
* **Treating each side as an `unknown` and giving the relation.** The one route left in the exact
  fragment. It proves nothing, because the obligation becomes the `given`. Section 6 shows both
  halves; the two theorems rest on their hypotheses by construction.

No construct reaches the statement. The gap is a tool boundary, not a missing case of the
mathematics.

## 5. The precise missing certificate

What a chemlean pull request would have to add for K7-I13 to be derivable. Items 1-2 are the same
boundary as A05/A06/A10/A14/A15; items 3-5 are specific to this row. Under this repo's rules they
belong in `certificates.py` with tests and an ADR, as a pull request, never as a laxer checker.

1. **A definite-integral term former.** For a scalar integrand `g` and endpoints `a <= b`, a term
   `int_a^b g`, with orientation `int_b^a g = -int_a^b g`, usable in formulas and theorem
   conclusions. The language has no such object.
2. **The `C^1` function / derivative type.** A name binding an exhibited function on an interval
   and its derivative, with the hypotheses `C^1`, strict increase, and (for the inverse form)
   `theta' > 0`. It must carry the inverse `s = theta^{-1}` and the inverse rate
   `ds/dtheta = 1/theta'(s(theta))` (A14), and admit the chain rule (A10). No function type
   exists today; this is boundary **B-U** of
   [h4-k7-clock-no-integral-rule.md](h4-k7-clock-no-integral-rule.md).
3. **The substitution rule (change of variables).** From `theta` `C^1`, strictly increasing,
   `theta' > 0` on `[0, t]`, `s = theta^{-1}` `C^1` with `ds/dtheta = 1/theta'(s(theta))`, and
   continuous `phi`, conclude

       int_0^t phi(s) ds = int_{theta(0)}^{theta(t)} phi(s(theta)) (ds/dtheta) dtheta,

   with endpoints ordered by monotonicity and orientation respected. This is the rule the forward
   `change` cannot supply.
4. **A periodic-integrand rule.** A predicate `periodic(U, 2 pi)` together with `U >= 0`, giving a
   shift identity `int_a^{a+2 pi} U = int_0^{2 pi} U` and, with finite additivity (A06) and
   integral monotonicity (I05), the arc bound `int_a^{a+L} U <= int_0^{2 pi} U` for
   `0 <= L <= 2 pi`. A minimal form supplies the shift identity as a rule and leaves the split and
   the nonnegativity step to A06 and I05, which must therefore also be present.
5. **The interval / arc type.** A name for an interval of the angle variable and its length `L`,
   so that "an arc of length at most `2 pi`" is a term rather than prose.

A rule that merely let a `given` discharge (CV) or (P) would be adding an axiom and is not
acceptable. Items 1-2 are shared with the other integral rows; items 3-5 are exactly the
"substitution plus periodicity" gap the ledger names for K7-I13.

## 6. What the program checks (machine witnesses)

Every theorem is exact; no float is used. The companion program proves:

| theorem | exact statement |
|---|---|
| `the_vocabulary_has_no_integral_substitution_or_periodic_name` | no integral, substitution, periodic, monotone or increasing name in `chemlean.__all__` |
| `an_integral_term_is_a_name_error_not_a_formula` | `integral(x, 0, 1)` raises `NameError` |
| `the_atom_reader_refuses_integral_function_periodic_and_monotone_atoms` | the atom reader refuses kinds `integral, function, periodic, increasing, monotone, interval`, each with the exact message |
| `the_step_and_motion_sets_are_closed_and_contain_no_substitution_or_periodicity` | the 12 steps and 5 motions equal the documented sets and contain no `integr/ftc/substitut/period/monoton/increas/change` |
| `change_is_the_forward_chain_rule_and_needs_declared_rates` | `change(x**2,[(x,v)]) == 2 x v`, `change(x,[(x,v)]) == v`, result is an `Unknown`, `change(x)` raises `TypeError` |
| `a_clock_its_inverse_and_its_rate_are_not_values_of_the_language` | an unknown is one number; `Unknown.as_quantity` is `None` |
| `no_function_or_proof_type_is_named` | no `Function/Map/forall/proof` name in the surface |
| `a_wave_of_a_symbolic_angle_is_refused` | `sin(unknown)` and `cos(unknown)` raise `ChemError`; `sin(pi)` is a bounded `Quantity`, not exact |
| `assuming_the_change_of_variables_identity_is_vacuous` | giving `I_time == I_angle` and showing it back proves only the hypothesis (rests on assumptions) |
| `assuming_the_periodic_arc_bound_is_vacuous` | giving `I_arc <= I_full` and showing it back proves only the hypothesis (rests on assumptions) |
| `the_two_relations_are_not_identities_of_independent_reals` | `1 != 0` and `not (1 <= 0)`: neither relation is algebra, so the analytic content is exactly what is missing |

The two `assuming_..._is_vacuous` theorems rest on their hypotheses, by construction; the program
reports "11 theorems; resting 2 on assumptions". They are labelled vacuous and are not offered as
a proof of K7-I13. `--sorries` lists nothing, because no `sorry` is used.

## 7. Joins made by reading, which no program here checks

* **J1 (the obligation text).** That the displayed `<=` is read as carrying a pointwise majorant
  `dt/dtheta <= U` on `W`, with `W = image[0, t_m]` of length at most `2 pi`, is a reading of the
  task and of ledger row K7-I13, not of the source's literal constants: source equation (13)
  gives `dt/dtheta <= U/0.962832` and equation (14) integrates `U/0.962832`, not `U`. The task's
  `U` is the ledger's abstract majorant, and the source's instance is that argument applied to
  `U/0.962832`. The program does not restate the analysis as formulas, because it cannot.
* **J2 (the inverse reading of (CV)).** That `s` on the right of (CV) is the inverse of `theta`,
  with `ds/dtheta = 1/theta'(s(theta))`, and that the angle clock has `theta' > 0`, is read from
  K7-A14 and K7-D09. The program checks only that no inverse-function type exists.
* **J3 (the tool surface).** The term and rule grammars are those of the running `chemlean`
  checkout at commit `4146822`. The program checks identity with the running module, not with its
  documentation.
* **J4 (semantics).** Each `unknown` denotes one real number; a formula denotes the polynomial in
  those numbers; a claim is a comparison to zero.
* **J5 (dependencies taken as ledger rows).** A05, A06, A10, A14, A15 and I05 are taken as the
  stated open rows; this leaf re-derives none of them. A14 and I05 are added to the ledger's
  K7-I13 list in section 1 so the dependency set is not understated.

## 8. Sources and their status

* **Read in full:** `chemlean/docs/specs/language.md`; `src/chemlean/certificates.py`
  (`_read_atoms`, `_change`, `_STEPS`, `_MOTIONS`, `_check`); `src/chemlean/prover.py`
  (`change`, `Unknown.as_quantity`); `src/chemlean/__init__.py` (`__all__`).
* **Read:** [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) around line 301 and
  its docstring; [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) §6.2 and §11 (equations
  (12)-(15) read with their `0.962832` scaling kept);
  [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) rows A05, A06, A10, A14, A15, I05, I13;
  [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md) row I13;
  [h4-k7-clock-no-integral-rule.md](h4-k7-clock-no-integral-rule.md) boundary B-U.
* **Not read:** any outside textbook or paper. Nothing rests on one. No float is used as proof.

## 9. Checks run

```text
cd -- worktrees/h-polar-leaves
uv run chemlean three_bodies/leaves/h5-mech-k3-k7-i13.chem.py
    -> h5-mech-k3-k7-i13: change of variables and periodicity are outside the prover (left open)
    -> three_bodies/leaves/h5-mech-k3-k7-i13.chem.py: ok (11 theorems; resting 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k3-k7-i13.chem.py
    -> the same line; no `sorry` is listed
uv run ruff check three_bodies/leaves/h5-mech-k3-k7-i13.chem.py            -> pass
uv run ruff format --check three_bodies/leaves/h5-mech-k3-k7-i13.chem.py   -> pass
```

The two assumption-resting theorems are the section-6 vacuity witnesses; their `given` is the
obligation, stated openly. Every other theorem rests on nothing but its own numbers.

## 10. What is open, and what would close it

* **Open:** K7-I13 itself. The obligation is not proved here, because it cannot be stated in
  chemlean. This is not a missing mathematical step; section 2 proves both parts by hand from the
  standard calculus.
* **Blocked by:** the definite-integral certificate (A05/A06), the `C^1` function/derivative type
  (A10/A14/A15), the substitution rule, and the periodic-arc rule with integral monotonicity
  (I05), all named in section 5.
* **What closes it:** a chemlean PR adding items 1-5 of section 5, with tests and an ADR, per the
  repo's rule for a new proof rule. Then (CV) and (P) can be stated and checked: (CV) by
  substitution along the `C^1` inverse, (P) by the shift identity plus additivity and
  nonnegativity.

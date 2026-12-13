# h5-mech-k7-i13: change of variables and periodicity (left open, certificate named)

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K7 direct clock. Serves core
**k7-clock**, ledger row **K7-I13** of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), and the old
gap `sorry_change_of_variables_angle_time` at
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 301.

Companion program: [h5-mech-k7-i13.chem.py](h5-mech-k7-i13.chem.py). It checks 12 theorems
with no `sorry`; `chemlean --sorries` lists nothing.

**Status: stuck. The obligation is left open.** `strict_closed = false`. chemlean cannot state
this obligation: there is no definite-integral term former, no function type for the clock, its
inverse or a periodic integrand, no substitution step, and no rule comparing an arc integral
with a full-period one. This leaf does not prove the obligation and does not weaken it. It
states the exact mathematics, shows with exact checks that no existing construct reaches the
statement, and names the precise missing certificate. No axiom is added and no claim is bent.

## 1. The obligation, exactly

Let `phi`, `s`, `k` be real functions.

* **(CV) change of variables.** Let `theta` be `C^1` and strictly increasing on `[0, t]`, and let
  `s` be continuous. Then

      int_0^t phi(s) ds = int_{theta(0)}^{theta(t)} phi(s) * (ds/dtheta) dtheta.

* **(P) periodicity.** Let `k >= 0` be `2 pi`-periodic. Then the integral of `k` over an arc of
  length at most `2 pi` is at most `int_0^{2 pi} k`:

      for every a and every 0 <= L <= 2 pi,   int_a^{a+L} k <= int_0^{2 pi} k.

This is exactly the pair recorded in ledger row K7-I13 and produced by the old `sorry`. The
source's application is the elapsed-time case of (CV) with `phi` identically `1`,

    t = int_0^t ds = int_{theta(0)}^{theta(t)} (ds/dtheta) dtheta,

and (P) with `k` the non-negative `2 pi`-periodic majorant
`U(theta) = 1 - e0 cos theta + GMAX |cos theta|`, over the arc `W = image[0, t_m]` of angle
length at most `2 pi`. Nothing in this leaf weakens either statement to that application.

**Reading of the symbols (join J4).** On the left of (CV), `s` is the dummy of a time integral
and `phi` a continuous function of time. On the right, `s = s(theta)` is the inverse of the
clock `theta`, and `ds/dtheta` is the derivative of that inverse. For that derivative to exist
as a genuine `C^1` inverse rate, the clock needs `theta' > 0`, not merely strict increase; a
`C^1` strictly increasing `theta` can have `theta' = 0` at points and then its inverse is not
differentiable there. The angle clock of the source satisfies `theta' >= 0.478 > 0` (K7-D09), so
its inverse is `C^1` with the inverse rate `ds/dtheta = 1 / theta'(s(theta))` by the inverse
function theorem (K7-A14). The literal hypothesis "strictly increasing" is kept as stated; the
extra `theta' > 0` is the part of the source reading under which the displayed factor is the
inverse rate. This is recorded as a join, not assumed silently and not used to weaken (CV).

**Dependencies.** The ledger row K7-I13 lists `A05, A06, A10, A15`; the forwarded task lists
`A05, A06, A15`. The honest list for the two parts is:

* (CV): A05 (FTC-1), A06 (FTC-2), A10 (chain rule), A14 (inverse function, `theta' > 0`).
* (P): A05, A06 (additivity), A15 (`2 pi`-periodicity of the majorant), and **I05**
  (integral monotonicity: `k >= 0` gives `int k >= 0`), which is itself a BLOCKER row.

A14 and I05 are part of the calculus base and are not in the ledger's K7-I13 cell; they are
named here so the dependency set is not understated. Every one of these rows is open.

## 2. The mathematics (settled; the analytic base, not a missing step)

Both statements are standard consequences of the definite-integral calculus. Their truth is not
in question; only their expression in chemlean is.

**Proof of (CV).** Put `theta` increasing and `s = theta^{-1}`, so `s(theta(0)) = 0` and
`s(theta(t)) = t`. Let `F(eta) = int_{theta(0)}^{eta} phi(s(z)) (ds/dz)(z) dz` on
`[theta(0), theta(t)]`. By FTC-1 (A05), `F` is `C^1` with `F'(eta) = phi(s(eta)) (ds/deta)`.
By FTC-2 (A06) on `[theta(0), theta(t)]`,

    int_{theta(0)}^{theta(t)} phi(s(eta)) (ds/deta) d eta = F(theta(t)) - F(theta(0))
      = int_{theta(0)}^{theta(t)} ... - 0,

which restates the right side; and the substitution `eta = theta(u)` with `theta'(u) > 0`
(A14, A10) rewrites it as `int_0^t phi(s) ds`. Equivalently, apply the classical substitution
theorem to the `C^1` inverse `s`: `int_0^t phi(s) ds = int_{theta(0)}^{theta(t)}
phi(s(eta)) s'(eta) d eta`, using `s' = 1/theta'(s)`. The hypotheses of the classical theorem —
continuous integrand, `C^1` change of variable — are exactly `phi` continuous and `s` `C^1`.
Endpoints are ordered because `theta` is increasing, so no orientation sign appears.

**Proof of (P).** Fix `a` and `0 <= L <= 2 pi`. By `2 pi`-periodicity the full-period integral
does not depend on where the period starts:

    int_a^{a+2 pi} k = int_0^{2 pi} k =: K.                                   (shift)

By finite additivity (A06),

    int_a^{a+2 pi} k = int_a^{a+L} k + int_{a+L}^{a+2 pi} k.

The second term is an integral of `k >= 0`, hence `>= 0` by integral monotonicity (I05). So

    int_a^{a+L} k <= int_a^{a+2 pi} k = K.

For `L = 2 pi` the second term is the empty integral `0` and the bound is an equality; for
`L = 0` it is trivial. The shift identity (shift) is itself an instance of substitution (CV)
with `theta(x) = x + a`, or a standard shift invariance of the periodic integral; either way it
needs the same missing substitution certificate.

No case is dropped: `L` ranges over the whole closed interval `[0, 2 pi]`, and `k >= 0` is used
only where it is needed (the second term). No bound is widened.

## 3. What the prover's language can hold

The prover is a checker for exact polynomial and square-root comparisons in finitely many real
unknowns, at the checkout pinned by `pyproject.toml` (`/home/ubuntu/work/chemlean`, commit
`4146822`). Its surface, as section 6 checks it item by item, is:

* **Atoms** (`certificates.py:134 _read_atoms`): `unknown` (one real, optionally bounded),
  `root` of a polynomial, `inverse` of a polynomial. Any other kind is refused:
  `nothing is known of atoms of the kind <kind>`.
* **Formulas:** polynomials in finitely many atoms. There is no function, set, interval or
  proof type. `Unknown.as_quantity` returns `None`: an unknown is one number.
* **Claims:** `>`, `>=`, `==`, `!=` of a formula to zero.
* **Steps** (`certificates.py:514 _STEPS`): exactly `given, moving, above, exists, sum, absurd,
  equal, nonzero, factors, square, use, kept`.
* **Motions** (`certificates.py:44 _MOTIONS`): exactly `lasts, happens, settles, joined,
  reaches`.
* **Rules** (`certificates.py:704 _check`): `numbers, cases, each_n, lasts, happens, settles,
  repeats, joined, reaches`.
* **Derivative** (`certificates.py:196 _change`, `prover.py:1891 change`): the chain rule along
  **declared** rates. For a root `r` of `p`, `r' = p'/(2r)`; for an inverse `i = 1/D`,
  `i' = -i^2 D'`; otherwise the rate supplied by hand. It never differentiates an arbitrary
  function, never inverts a derivative, and refuses without a rate list.
* **Discovery searches** (`discovery.py: kept`, `rising`, `reasons`): the only names that speak
  of a quantity that is conserved, only rises, or explains why something lasts. Each takes a list
  of declared rate pairs `[(x, v), ...]`, searches sums of products of the unknowns whose rate is
  zero or of known sign, and returns `Unknown` formulas or `Claim`s that must still be shown.
  They take rates, not functions; `rising` refuses anything but a rate list, asking to "say how
  each unknown changes as pairs". They cannot hold a `C^1` clock, its inverse, or an integrand,
  so they cannot state (CV) or (P).

There is no term former that takes an integrand and endpoints and yields a number. No name
`integral`, `substitute`, `periodic` or `monotone` is in `chemlean.__all__`; calling one is a
`NameError`. The one monotone-sounding family, `kept`/`rising`/`reasons`, is the rate search
above and cannot hold a function. An integral, function, periodic or monotone atom is refused by
the atom reader. A conclusion about a changed variable or an arc integral has no step and no rule
that derives it.

## 4. Why each existing construct fails to reach the obligation

* **`exact`, `assert`, `@theorem`, `unknown` + `given` + `show`.** These check exact arithmetic
  and polynomial identities. They can hold each side of (CV) or (P) as an independent unknown,
  but the relation is then a hypothesis. Section 6 witnesses both vacuity encodings.
* **`change(formula, rates)`.** This is a **forward** derivative with rates supplied by hand.
  `change(x**2, [(x, v)]) == 2 x v` is a real, exact check, and it refuses without a rate list.
  It cannot invert `theta` to get `s`, cannot form `ds/dtheta` from `theta`, and cannot produce
  `int_{theta(0)}^{theta(t)} phi (ds/dtheta) dtheta`. So it reaches neither (CV) nor the shift
  identity behind (P).
* **`lasts`, `gronwall`, `happens`, `settles`, `joined`, `reaches`.** These propagate a declared
  rate and bound inequalities. `gronwall` is the integral form of the mean-value inequality
  *assuming* a rate bound; it does not construct an integral, substitute a variable, or compare
  an arc with a period.
* **`kept`, `rising`, `reasons`.** These search a declared polynomial rate system for conserved
  and non-decreasing formulas. They take rate pairs, not functions; `rising` refuses anything but
  a rate list with "say how each unknown changes as pairs", and every result is an `Unknown` or a
  `Claim` that must still be shown. They cannot carry a `C^1` clock or form an arc integral.
* **`sin`, `cos`, `pi`, `phase`, `turn`.** `sin(unknown)` and `cos(unknown)` are refused
  (`ChemError`); `sin(pi)` is an inexact `Quantity`, and `turn` is exact only at a rational
  share of a whole turn. So even a concrete periodic integrand such as
  `1 - e0 cos theta + GMAX |cos theta|` is not an exact function of a symbolic angle, and its
  turn integral `int_0^{2 pi} k` cannot be formed.
* **`@law`.** A law maps a concrete Python case to a bool; it is not a mathematical function
  that can be quantified over, differentiated or integrated, so it cannot carry `theta`, `s` or
  `k`.
* **`sorry`.** This marks a step still missing. It is not a proof and does not add power; this
  leaf therefore records the obligation in prose and in the program's witnesses rather than
  hiding it behind `sorry`.
* **Treating each side as an `unknown` and giving the relation.** The one route left in the
  exact fragment. It proves nothing, because the obligation becomes the `given`. Section 6
  shows both halves; the two theorems rest on their hypotheses by construction.

No construct reaches the statement. The gap is a tool boundary, not a missing case of the
mathematics.

## 5. The precise missing certificate

What a chemlean pull request would have to add for K7-I13 to be derivable. Items 1–2 are the
same boundary as A05/A06/A10/A14/A15; items 3–4 are the two rules specific to this row. Under
this repo's rules they belong in `certificates.py` with tests and an ADR, as a pull request,
never as a laxer checker.

1. **A definite-integral term former.** For a scalar (and componentwise vector) integrand `g`
   and endpoints `a <= b`, a term `int_a^b g`, with orientation `int_b^a g = -int_a^b g`, usable
   in formulas and theorem conclusions. The language has no such object.
2. **The `C^1` function/derivative type.** A name binding an exhibited function on an interval
   and its derivative, with the hypotheses `C^1`, strict increase, and (for the inverse form)
   `theta' > 0`. It must carry the inverse `s = theta^{-1}` and the inverse rate
   `ds/dtheta = 1/theta'(s(theta))` (A14), and admit the chain rule (A10). No function type
   exists today; this is boundary **B-U** of
   [h4-k7-clock-no-integral-rule.md](h4-k7-clock-no-integral-rule.md).
3. **The substitution rule (change of variables).** From `theta` `C^1`, strictly increasing,
   `theta' > 0` on `[0, t]`, `s = theta^{-1}` `C^1` with `ds/dtheta = 1/theta'(s(theta))`, and
   continuous `phi`, conclude

       int_0^t phi(s) ds
         = int_{theta(0)}^{theta(t)} phi(s(theta)) * (ds/dtheta) dtheta,

   with endpoints ordered by monotonicity and orientation respected. This is the new rule that
   the forward `change` cannot supply.
4. **A periodic-integrand rule.** A predicate `periodic(k, 2 pi)` together with `k >= 0`, giving
   a shift identity `int_a^{a+2 pi} k = int_0^{2 pi} k` and, with finite additivity (A06) and
   integral monotonicity (I05), the arc bound

       for 0 <= L <= 2 pi,   int_a^{a+L} k <= int_0^{2 pi} k.

   A minimal form supplies the shift identity as a rule and leaves the split and the
   nonnegativity step to A06 and I05, which must therefore also be present.
5. **The interval/arc type.** A name for an interval of the angle variable and its length `L`,
   so that "an arc of length at most `2 pi`" is a term rather than prose.

A rule that merely let a `given` discharge (CV) or (P) would be adding an axiom and is not
acceptable. Items 1–2 are shared with the other integral rows; items 3–4 are exactly the
"substitution plus periodicity" gap the ledger names for K7-I13.

## 6. What the program checks (machine witnesses)

Every theorem is exact; no float is used. The companion program proves:

| theorem | exact statement |
|---|---|
| `the_vocabulary_has_no_integral_substitution_or_periodic_name` | no integral, substitution, periodic, monotone or "increasing" name in `chemlean.__all__` |
| `an_integral_term_is_a_name_error_not_a_formula` | `integral(x, 0, 1)` raises `NameError` |
| `the_atom_reader_refuses_integral_function_periodic_and_monotone_atoms` | the atom reader refuses kinds `integral, function, periodic, increasing, monotone, interval`, each with the exact message |
| `the_step_and_motion_sets_are_closed_and_contain_no_substitution_or_periodicity` | the 12 steps and 5 motions equal the documented sets and contain no `integr/ftc/substitut/period/monoton/increas/change` |
| `change_is_the_forward_chain_rule_and_needs_declared_rates` | `change(x**2,[(x,v)]) == 2 x v`, `change(x,[(x,v)]) == v`, result is an `Unknown`, and `change(x)` raises `TypeError` |
| `a_C1_function_its_inverse_and_its_derivative_are_not_values_of_the_language` | an unknown is one number; `Unknown.as_quantity` is `None` |
| `no_function_or_proof_type_is_named` | no `Function/Map/forall/proof` name in the surface |
| `the_monotone_search_helpers_are_rate_searches_not_function_constructs` | `kept`, `rising`, `reasons` exist, take rate pairs and return `Unknown`/`Claim`; `rising(None)` asks for pairs and `reasons` without claims is a `ChemError` |
| `a_wave_of_a_symbolic_angle_is_refused` | `sin(unknown)` and `cos(unknown)` raise `ChemError`; `sin(pi)` is a bounded `Quantity`, not exact |
| `assuming_the_change_of_variables_identity_is_vacuous` | giving `I_time == I_angle` and showing it back proves only the hypothesis (rests on assumptions) |
| `assuming_the_periodic_arc_bound_is_vacuous` | giving `I_arc <= I_full` and showing it back proves only the hypothesis (rests on assumptions) |
| `the_two_relations_are_not_identities_of_independent_reals` | `1 != 0` and `not (1 <= 0)`: neither relation is algebra, so the analytic content is exactly what is missing |

The two `assuming_..._is_vacuous` theorems rest on their hypotheses, by construction; the
program reports "12 theorems; resting 2 on assumptions". They are labelled vacuous and are not
offered as a proof of K7-I13. `--sorries` lists nothing, because no `sorry` is used.

## 7. Joins made by reading, which no program here checks

* **J1 (the tool surface).** The term and rule grammars are those of the running `chemlean`
  checkout at commit `4146822`, reached through `pyproject.toml` as `/home/ubuntu/work/chemlean`.
  The program checks identity with the running module, not with its documentation.
* **J2 (semantics).** Each `unknown` denotes one real number; a formula denotes the polynomial
  in those numbers; a claim is a comparison to zero.
* **J3 (the obligation text).** (CV) and (P), the `C^1`/strictly-increasing hypotheses and the
  `2 pi`-periodicity are read from the task, ledger row K7-I13, and
  [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) §11. The program does not restate them
  as formulas, because it cannot.
* **J4 (the inverse reading of (CV)).** That `s` on the right of (CV) is the inverse of
  `theta`, with `ds/dtheta = 1/theta'(s(theta))`, and that the angle clock has `theta' > 0`, is
  read from the source (K7-A14, K7-D09). The program checks only that no inverse-function type
  exists.
* **J5 (the periodic reading of (P)).** That "an arc of length at most `2 pi`" is an interval of
  the angle variable, and that the majorant `U` is a `2 pi`-periodic function of the angle
  alone, is read from note 89 and [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md).
* **J6 (dependencies taken as ledger rows).** A05, A06, A10, A14, A15 and I05 are taken as the
  stated open rows; this leaf re-derives none of them. A14 and I05 are added to the ledger's
  K7-I13 list in section 1 so the dependency set is not understated.

## 8. Sources and their status

* **Read in full:** `chemlean/docs/specs/language.md`; `src/chemlean/certificates.py`
  (`_read_atoms`, `_change`, `_STEPS`, `_MOTIONS`, `_check`); `src/chemlean/prover.py`
  (`change`, `Unknown.as_quantity`); `src/chemlean/__init__.py` (`__all__`).
* **Read:** `src/chemlean/discovery.py` (`kept`, `rising`, `reasons` and their helper search);
  [h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) around line 301 and
  its docstring; [h4-k7-clock-lifted-hit.md](h4-k7-clock-lifted-hit.md) §9–§11;
  [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) rows A05, A06, A10, A14, A15, I05, I13;
  [MECHANICAL-PROGRESS.md](MECHANICAL-PROGRESS.md) row I13;
  [h5-mech-k7-a06.md](h5-mech-k7-a06.md) and [h5-mech-k7-a06.chem.py](h5-mech-k7-a06.chem.py)
  (the same missing definite-integral certificate). `h4-k7-clock-no-integral-rule.md` boundary
  B-U, for the function-type boundary.
* **Not read:** any outside textbook or paper. Nothing rests on one. No float is used as proof.

## 9. Checks run

```text
cd worktrees/h-polar-leaves
uv run chemlean three_bodies/leaves/h5-mech-k7-i13.chem.py
    -> h5-mech-k7-i13: change of variables and periodicity are outside the prover (left open)
    -> three_bodies/leaves/h5-mech-k7-i13.chem.py: ok (12 theorems; resting 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i13.chem.py
    -> the same line; no `sorry` is listed
uv run ruff check three_bodies/leaves/h5-mech-k7-i13.chem.py            -> pass
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i13.chem.py   -> pass
```

The two assumption-resting theorems are the section-6 vacuity witnesses; their `given` is the
obligation, stated openly. Every other theorem rests on nothing but its own numbers.

## 10. What is open, and what would close it

* **Open:** K7-I13 itself. The obligation is not proved here, because it cannot be stated in
  chemlean. This is not a missing mathematical step; section 2 proves both parts by hand from
  the standard calculus.
* **Blocked by:** the definite-integral certificate (A05/A06), the `C^1` function/derivative
  type (A10/A14/A15), the substitution rule, and the periodic-arc rule with integral
  monotonicity (I05), all named in section 5.
* **What closes it:** a chemlean PR adding items 1–5 of section 5, with tests and an ADR, per
  the repo's rule for a new proof rule. Then (CV) and (P) can be stated and checked: (CV) by
  substitution along the `C^1` inverse, (P) by the shift identity plus additivity and
  nonnegativity.

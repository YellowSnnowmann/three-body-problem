# m1-extract-what-is-left-is-open: a mechanical micro-ledger for the sole `sorry`

Scope: the child `what_is_left_is_open` under parent `D`, the sole direct `sorry` in
`three_bodies/general_theorem.chem.py` (definition at line 322, `sorry` at line 328). This is a
read-only extraction. It writes no proof program and edits no existing file. It splits the exact
remaining claim into one-step obligations, returns only the ones that are self-contained elementary
implications current chemlean can check, and records every excluded piece with its reason.

## The exact remaining claim

The `sorry` at `three_bodies/general_theorem.chem.py:328` reads:

> open: a finite calculation that tells, for every exact start with energy of 0 or below,
> whether the three stay within some size, or one leaves with no speed to spare, or one
> swings out for ever

Unpacked, this is the existence claim: there is a finite calculation `C` such that for every exact
rational start `s` (rational masses, places, velocities, gravity and hit distance `d`) with
`E(s) <= 0`, `C(s)` halts and returns exactly one correct answer among

- **STAY**: the three stay within some size (a diameter bound for all time);
- **P**: one leaves with no speed to spare (its speed tends to 0);
- **O**: one swings out for ever (unbounded, with returns).

## Sources read, and what is joined by reading

Read: `three_bodies/general_theorem.chem.py` (the target and its docstrings),
`LEAF_B.md` (tree `D`), `three_bodies/leaves/m1-micro-inventory.md` (child inventory),
`CONTINUE.md` (standing and strict rule), the formats of
`three_bodies/leaves/K7-MICRO-LEDGER.md` and `three_bodies/leaves/K3-K4-MICRO-LEDGER.md`, and
chemlean `docs/specs/every-case.md` and `docs/specs/cases.md` (what `show`, `given`, `exact`,
`max` and case-taking check).

**Joined by reading:** that the sorry's three phrases are the three verdicts named in the
docstring of `what_goes_on_for_ever_is_one_of_three_kinds` (STAY, speed tending to 0, oscillatory),
and that the residual branch is the one under "no hit, and no one leaves with speed to spare".
No program checks that join. No paper was read: Chazy, Marchal-Saari and Sitnikov are only named in
docstrings, and nothing below rests on them.

## Case decomposition (every case of the claim)

The claim has five parts; the ledger covers each:

1. **Domain arithmetic.** "exact start" means exact rational data; the domain test is `E <= 0`.
   Rows WLO-01 to WLO-07 cover the elementary rational-arithmetic and energy-sign algebra.
2. **The E < 0 case.** Rows WLO-07 splits it from E = 0; the three-way classification itself is
   dropped (D3).
3. **The E = 0 case.** WLO-03 to WLO-06 give the elementary kinetic/potential algebra; the
   classification and unbounded growth are dropped (D4).
4. **The three verdicts and their pointwise arithmetic.** WLO-08 and WLO-09 reduce STAY and a
   divergent gap to finite scalar comparisons at one time. The temporal definitions and mutual
   exclusivity are dropped (D12, D14).
5. **The finite calculation itself.** Termination, soundness, coverage and Boolean composition are
   dropped (D8 to D11), because they are the open core or structural.

Boundary: the claim explicitly excludes `E > 0`; that branch belongs to `F2` and is not an
obligation here.

## Eligible obligations

Each row is one self-contained elementary implication with exact scalar hypotheses and one proof
step. None decides a fate. None is a closure of `what_is_left_is_open` or of `D`.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| WLO-01 | `a, b, c, d` exact rationals, `b != 0`, `d != 0` | `a/b = c/d` iff `a*d = b*c` | clear denominators: multiply the equality by the nonzero product `b*d` |
| WLO-02 | `a, b, c, d` exact rationals, `b > 0`, `d > 0` | `a/b <= c/d` iff `a*d <= b*c` | multiply the inequality by the positive product `b*d`, which preserves order |
| WLO-03 | `G > 0`; `m1, m2, m3 > 0`; `r12, r13, r23 > 0`; `U = G*(m1*m2/r12 + m1*m3/r13 + m2*m3/r23)` | `U > 0` | each quotient is a positive numerator over a positive denominator; a sum of three positive numbers is positive |
| WLO-04 | `E = T - U`; `E <= 0` | `T <= U` | add `U` to both sides of `T - U <= 0` |
| WLO-05 | `E = T - U`; `E = 0` | `T = U` | substitute `E = 0` in `E = T - U`, then add `U` to both sides |
| WLO-06 | `T = U`; `U > 0` | `T > 0` | substitute `T = U` into `U > 0` |
| WLO-07 | `E <= 0`; `E != 0` | `E < 0` | order totality: from `-E >= 0` and `-E != 0`, `-E > 0`, hence `E < 0` |
| WLO-08 | `D` exact; `r12, r13, r23` the three pairwise distances; `diam = max(r12, max(r13, r23))` | `diam <= D` iff `r12 <= D` and `r13 <= D` and `r23 <= D` | a maximum of a finite set is at most `D` iff every member is at most `D` |
| WLO-09 | `D` exact; `r12, r13, r23` the three pairwise distances; `diam = max(r12, max(r13, r23))`; some gap `r_ij > D` | `diam > D` | a maximum is at least each member, so `diam >= r_ij > D` |

Chemlean route, per row (constructs only, no new rule):

- WLO-01, WLO-02: `show` with `given(b != 0, d != 0)` / `given(b > 0, d > 0)`; the search clears
  denominators and multiplies givens of known sign.
- WLO-03: `show`; "bigger term by term" for quotients and the sign rules for products and sums.
- WLO-04, WLO-05, WLO-06, WLO-07: `show`; substitution of givens and the documented sign and
  order rules.
- WLO-08, WLO-09: `show`; `max` takes cases, and the order rules compare the branches.

These routes are judged feasible from the construct specs. They were not run here, because this
extraction writes no program.

## Dropped pieces (ineligible)

Each entry names the excluded part of the claim and why it is not eligible.

- **D1. General energy-sign decision.** `E = T - G*(m1*m2/r12 + ...)` lies in
  `Q(sqrt(s12), sqrt(s13), sqrt(s23))`, a rational combination of three square roots. Deciding its
  sign needs linear independence of distinct square-free radicals / a multiquadratic sign tower
  (leaves `a1` to `a4`), which are non-strict. **Ineligible: unproved read-only join.**
- **D2. Strict sign trichotomy inside the procedure.** Separating `E < 0`, `E = 0`, `E > 0` for
  general rational starts depends on D1. **Ineligible: unproved read-only join.**
- **D3. Negative-energy three-way classification.** `what_goes_on_for_ever_is_one_of_three_kinds`
  at `E < 0` rests on a theorem of Chazy, cited but not read. **Ineligible: cited mathematical
  source and external analysis.**
- **D4. Zero-energy classification.** At `E = 0` the unbounded size and "all three part" come from
  `fact_what_is_left.what_is_left_at_zero_energy` (via `fact_zero_push`, `fact_zero_all_part`,
  `fact_zero_one_leaves`); it uses limits and joins by reading. **Ineligible: external analysis and
  unproved read-only join.**
- **D5. Deciding STAY for the infinite future.** An all-time diameter bound is the open node `B`
  (`S`, `M`, `H`). **Ineligible: external analysis; open.**
- **D6. Deciding P.** Certifying that a limiting speed equals 0 is the open equality at the escape
  threshold (`P2`); the strict speed test in `for_ever_parting` cannot certify all limiting speeds
  zero. **Ineligible: external analysis; no exact certificate.**
- **D7. Deciding O.** Infinitely many validated returns with divergent peaks and validated close
  encounters (`O1` to `O3`). **Ineligible: external analysis; open.**
- **D8. Termination of the finite calculation on every exact input.** This is the open core; no
  known algorithm or bound. **Ineligible: external analysis; open.**
- **D9. Soundness of an accepted verdict.** Each certificate implies its stated answer (`T1`),
  which needs the future-dynamics theorems and their hand joins. **Ineligible: unproved read-only
  joins.**
- **D10. Coverage of every rational input.** `T3`: an exceptional set of zero measure can contain
  every rational point; effective thresholds are missing. **Ineligible: external analysis.**
- **D11. Boolean composition of halting predicates into one finite decision tree.** chemlean has no
  procedure or algorithm type; this is structural input, not a provable mathematical step.
  **Ineligible: structural; no construct.**
- **D12. Mutual exclusivity of the three verdicts as temporal statements.** STAY is for all times
  a diameter bound; P and O are existential and limiting; P versus O needs "returns infinitely
  often". Only the pointwise order shadow is elementary (WLO-08, WLO-09). **Ineligible:
  quantification over all times and limits; chemlean has no function or motion type.**
- **D13. The exact domain restriction.** The sorry quantifies over "every exact start with energy
  of 0 or below", but STAY, P and O cover only the residual branch (no hit, no positive-speed
  escape); hits and positive-speed escapes are handled by `F1` and `F2`. As worded, a colliding or
  positive-speed-escape start at `E <= 0` has no stated verdict. **Ineligible: definitional and
  structural gap; the domain must be stated, it is not an elementary implication.**
- **D14. The definitions of the three verdicts as predicates on a motion.** Bounded diameter,
  speed tending to 0, and infinitely many returns with divergent peaks are structural inputs.
  **Ineligible: structural; chemlean has no motion or limit predicate.**
- **D15. Numerical or float evidence.** Sample integration and iterated runs are not proofs; a
  float run is a guess and not a proof, and no finite run reaches an unbounded future.
  **Ineligible: numerical evidence.**
- **D16. The `E > 0` branch.** Explicitly outside "energy of 0 or below"; it is `F2`. **Excluded
  by the claim, not an obligation.**

## What this does not claim

The eligible rows are the exact rational-arithmetic and pointwise order substrate of the claim.
They do not decide any fate, do not supply a finite calculation, and do not close
`what_is_left_is_open`, `D`, or any tree node. There is no self-declared strict closure. The
temporal classification, its decidability, and its termination remain open exactly as the `sorry`
says.

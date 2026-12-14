# h5-hyperbolic-max-step strict-assembly.review: independent review

Reviewer pass, 2026-12-14, of
[h5-hyperbolic-max-step-strict-assembly.md](h5-hyperbolic-max-step-strict-assembly.md)
for parent **H5**, child **h5-hyperbolic-max-step**, in `worktrees/h-polar-leaves`.

Read fresh: the child [h5-hyperbolic-max-step.md](h5-hyperbolic-max-step.md) and
[h5-hyperbolic-max-step.chem.py](h5-hyperbolic-max-step.chem.py); the assembly report; the
extraction [m1-extract-h5-hyperbolic-max-step.md](m1-extract-h5-hyperbolic-max-step.md);
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) and [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md);
the nine cited micro-leaves (`m2-g0333`, `g1701`, `g1702`, `g1725`, `g1826`, `g1947`, `g2082`,
`g3295`, `g3296`: each `.md`, `.chem.py` and `.review.md`); and the chemlean specs at
`../chemlean/docs/specs/` (`language.md`, `every-case.md`, `each-n.md`), `src/chemlean/prover.py`
and `src/chemlean/functions.py`.

**Verdict: the assembly's conclusion is confirmed.** `strict_closed=false`, and the
classification **`missing-chemlean-feature`** is right. No consumer program can be written now.
Two supporting statements in the assembly overstate or misname what is missing; neither changes
the verdict. Details in sections 4 and 5.

## 1. Fresh checks (all from the worktree)

| command | result |
|---|---|
| `uv run chemlean` on each of the nine micro-leaves | all `ok`; theorem counts exactly as the assembly reports: g0333 7, g1701 3, g1702 3, g1725 2, g1826 3, g1947 2, g2082 1, g3295 7, g3296 5 |
| `uv run chemlean three_bodies/leaves/h5-hyperbolic-max-step.chem.py` | `not finished (11 theorems; resting 4 on sorry, 7 on assumptions)` |
| `uv run chemlean --sorries` on the same child | lists the four exactly: `induction_closed_forward_for_unstable_type` (line 94), `ln_one_plus_x_at_least_half_x` (100), `exact_return_map_has_the_row_form` (106), `traverse_stays_in_the_neighbourhood` (112) |
| `uv run chemlean --sorries three_bodies/general_theorem.chem.py` | `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`; the one `sorry` is `what_is_left_is_open` at line 328. Unchanged, as the assembly says |
| `ls three_bodies/leaves/*strict-assembly.chem.py` | no match. The only added assembly file is the 162-line `.md`; nothing new for Ruff/format |
| `uv run ruff check` / `ruff format --check` on the unchanged child | 10 pre-existing errors (7 `E501`, 2 `SIM300`, 1 `RUF059`) and 1 file would be reformatted. Pre-existing baseline, not created by this assembly; the assembly wrote no program, so its "no new Ruff target" statement is correct |
| probe `/tmp/h5review/probe_minmax2.chem.py`: `min(j, n-j) >= 0` under `j>=0, n>=j`, and `M <= max(mu, r0)` | `ok (2 theorems; resting 2 on assumptions)` — `min`/`max` of unknowns are expressible |
| probe `c ** (-(n - j)) <= 1` | `error: the power of an unknown has to be a whole number` |
| probe `(1 + a) ** (-2) <= 1` | `ok` — a negative literal exponent is accepted |
| probe `log(1 + x) >= x / 2` | `error: cannot take log of 1 + x: it is not an exact number or quantity` |

## 2. The child statement, and the mathematics

The assembly's section 1 reproduces child section 1 faithfully: constants
`0 < g <= G <= 1/8`, `0 < th <= 1/8`, `0 < mu < r0`, `0 <= eps <= th*g*mu`; hypothesis `(F)`
row form with rates `a in [g,G]` and `|d| <= th*a*M_j + eps`; `(N)` `M_j <= r0`; `L` and the
five claims.

I re-derived the proof of child section 2 step by step: (0) both row types, (0') the `7/5`
comparability with `eps < M_{j+1}/64`, (1) forward, (2) backward including the
`(1-a)(1+a/2) <= 1-(12/5)th*a` factor with `(12/5)th <= 0.3 <= 1/2`, (3) the contradiction, (4)
the one-line induction, and (5) the envelope and tube. Every inequality holds; the endpoint
ranges (`j=n` forward, `j=0` backward, empty tube range when `n<2L`) are vacuous; a both-type
"valley" node is handled and forces `n<2L`. **The discrete Lemma has no false or missing case.**
This is why the child is not `math-open`: the gaps are expressibility and read-only input, not
mathematics. The assembly's own table (section 4) maps all five claims, the `L` bound, and the
three joins, so whole-statement coverage is complete as a mapping. What it does not do — and
must not — is claim the mapping is a machine composition.

## 3. Do the nine strict micro-leaves compose?

Each of the nine has an independent reviewer pass with `strict_closed=true` in its
`.review.md`, all nine are fresh `ok`, and the frozen registry has **exactly nine** rows whose
branch names `h5-hyperbolic-max-step` (grep count 9), with the exact conclusions the assembly
lists. No other strict row names this child, and no other registry row supplies its envelope
conversions. So the scalar cores of claims 0, 0', 1, 2, 3 and the node-count/min algebra are
strict. They still do not compose, for the assembly's reasons:

- **Sequence packaging.** A micro-leaf takes one row's value `v`, one source maximum `M`, and an
  error `dd`. Nothing picks the maximising row at node `j` and instantiates `(F)` there. The
  child's `M_j` is `max_i |y_{j,i}|`, over an arbitrary finite set of rows; chemlean has binary
  `min`/`max` of unknowns but no maximum over a finite family of rows.
- **Type propagation.** Child Step 4 is the named `sorry`
  `induction_closed_forward_for_unstable_type` (program line 94). `repeats` carries one running
  scalar invariant with a fixed substitution; it cannot carry "the maximum is attained in some
  unstable row" across a node whose maximiser may switch rows. `for_each_n` is an
  Archimedes/margin rule, not induction, and refuses claims about varying numbers.
- **Symbolic exponent.** The conclusion of claim 4 literally contains
  `c^(-min(j, n-j))`; the fresh probe confirms `Unknown.__pow__` refuses it. `min` itself works;
  the negative symbolic exponent is the blocker.

## 4. Findings

1. **Confirmed verdict.** `strict_closed=false`; classification `missing-chemlean-feature`. The
   four named `sorry`, the seven assumption-only theorems, the missing sequence/type/row
   structure, and the read joins J1, J2, J3 all block closure. The repository's own gap map
   independently supports the label: line 238 tags the child `EL OD SJ` (exp-log, ode-flow,
   source-join), and it appears only in the "+reading" lists (lines 69, 105), never in a
   "blocked by `math-open`" list. The assembly's no-consumer refusal is right: a program here
   would pass J1/J2 as `given` or restate a sequence-level claim as an assumption, which is
   disguised composition; a claims-1-and-2-only program would be a new micro-leaf.
2. **Coverage overstatement (non-fatal, should be corrected).** Section 2 says the nine leaves
   "discharge rows HMS-01 to HMS-14". They do not. The mapping is HMS-01 (g3295), HMS-02
   (g3296), HMS-03 (g1725), HMS-04 (g1701), HMS-05 (g1702), HMS-06 (g0333), HMS-07 (g1947),
   HMS-12 (g1826), HMS-13 (g2082). **HMS-08, HMS-09, HMS-10, HMS-11 and HMS-14** — the
   envelope conversions `M_j <= r0 c^(-(n-j))`, `M_j <= r0 c^(-j)`, the `min`/`max` assembly,
   `r0 c^(-L) <= mu`, and `r0 c^(-min) <= mu` — have no strict leaf. They are also unwritable in
   the current language for the symbolic-exponent reason. The colon after that sentence already
   enumerates the true nine, so the literal range is the error. Section 7's "remove the scalar
   arithmetic of the discrete Lemma" inherits the same overstatement: part of the envelope
   arithmetic is neither strict nor expressible. This strengthens, not weakens, the verdict.
3. **"No logarithm in chemlean" is inaccurate (non-fatal, should be corrected).** `log` and
   `exp` exist (`language.md` line 198; `functions.py` `log`/`exp`), and the fresh probe shows
   they work on exact numbers and quantities. What is missing is `exp`/`log` **of an unknown**:
   `every-case.md` line 70 says so, and the probe errors with "it is not an exact number or
   quantity". The correct feature request is symbolic exp-log reasoning on unknowns, not "a
   logarithm". Similarly, section 3(c)'s "the two-sided `min(j,n-j)` ... cannot be written" is
   wrong about `min`: `min(j,n-j) >= 0` and `M <= max(mu, r0)` check fresh; the only blocker in
   claim 4 is the negative symbolic exponent applied to it.
4. **Claim 5's "needs J3" is imprecise (minor).** `r0 <= c^L mu` follows from the definition
   `L = ceil(ln(r0/mu)/ln(1+kappa))`, not from `ln(1+x) >= x/2`; J3 is needed only for the
   displayed `L <= 4 ln(r0/mu)/gamma + 1`. The exp-log gap still blocks the child because `L`
   cannot be defined without a symbolic log, so the conclusion stands.
5. **The residual source joins are honestly recorded.** J1 (row form `(F)` with note 184
   section 3 constants), J2 (the traverse stays in `M <= r0`), and the section-3 dictionary are
   unproved read-only input; J3 is calculus. The assembly says note 184 was not read here and
   rests nothing on it. That is the correct boundary, and it is a source-join residual, not
   `math-open` under the gap map's own definition.

## 5. Reservations kept open

- Four `sorry`: chain induction, `ln(1+x) >= x/2`, J1, J2 (confirmed by `--sorries`).
- Missing language: symbolic integer exponent; exp/log of an unknown; a finite family of rows
  with a per-row instantiation of `(F)` and a case split over maximisers.
- Strict leaves insufficient: the nine cover nine of the fourteen extraction rows; the five
  envelope-conversion rows have no leaf and cannot currently be stated.
- Read-only input: J1, J2, the note-184 section-3 dictionary and constants, and J3.
- No assembly program exists, so there is no machine composition and nothing new under
  Ruff/format. The pre-existing child Ruff/format findings are baseline, not this assembly's.

## 6. Boundary

Only this review file was written. No proof, statement, report, ledger or program was edited;
no agent or workflow was launched; nothing was committed. The assembly's refusal to write a
consumer `.chem.py` is consistent with the project rule that a proof must not pass a claim in as
a hypothesis.

## Verdict line

- Parent: **H5**
- Child: `h5-hyperbolic-max-step`
- `strict_closed`: **false**
- Classification: **`missing-chemlean-feature`** (confirmed; source-join residuals J1/J2 and the
  note-184 dictionary recorded, J3 recorded as calculus plus missing symbolic log)
- Assembly program: none written; nothing to run under Ruff/format

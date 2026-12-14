# Draft chemlean pull requests

These are prepared bodies only. **No chemlean pull request has been opened.** Both local branches
are clean and contain their current `origin/main` as an ancestor. Their histories are preserved;
do not squash the checkpoint commits. No three-body leaf depends on either branch before merge.

## A06: definite integrals from an antiderivative

Branch: `a06-definite-integral` in `/home/ubuntu/work/chemlean/worktrees/a06-definite-integral`.
ADR: `0033-definite-integrals-and-ftc.md`.

Proposed title: **Add definite integrals from an exhibited antiderivative**

```markdown
## Summary

- Add `integral(F, rates, by=x, start=a, end=b)` and its exact certificate representation.
- Evaluate only the derivative of the exhibited antiderivative, using `F(end) - F(start)`.
- Restrict the antiderivative and endpoints to polynomial data fixed apart from the integration
  parameter; reject arbitrary auxiliary endpoint values.
- Document the rule and its boundaries in the language/certificate specs and ADR 0033.

## Why

The three-body K7 micro-parents K7-I01a, K7-I06a, K7-I07a, K7-I08a, and K7-I11a need exact
full-turn integrals. This supplies the FTC2 half of that obligation. A15 is still needed for the
symbolic sine/cosine composition, so this PR alone does not close those parents.

## Soundness

An earlier interface accepted arbitrary endpoint data for a changing auxiliary name. That could
force a false integral value. The final interface removes those data and computes the value only
from the antiderivative at the parameter's endpoints. Independent soundness review and a separate
adversarial review found no remaining break in this interface.

## Tests

- `uv run pytest -q -n 4 --dist loadgroup` — 2521 passed.
- `uv run ruff check .` — passed.
- `uv run ruff format --check .` — passed.
- `uv run mypy` — passed.
```

## A15: exact sine and cosine at a symbolic angle

Branch: `a15-symbolic-trig` in `/home/ubuntu/work/chemlean/worktrees/a15-symbolic-trig`.
ADR: `0034-exact-waves-at-a-symbolic-angle.md`.

**Preparation hold:** the independent re-review at `b3f3040d` found no false acceptance and cleared
the rate repair, but the separate adversarial review found a linked proof-run placement mismatch.
Waves occurring only in link `given`/`throughout`/`start` proofs are missed by the prover and rejected
by its own certificate. A structural traversal repair is required before this body can be submitted.

Proposed title: **Add exact waves at a symbolic angle**

```markdown
## Summary

- Add exact symbolic sine, cosine, pi, integer and whole-turn atoms, with exact addition and
  whole-turn identities.
- Propagate wave rates and circle/addition identities through prover, witness and certificate code.
- Require identity placement for waves and every atom composing their angles; reject forged
  certificates that move an angle while leaving its sine or cosine fixed.
- Align joined, repeat and event placement conservatively: when the checker cannot recompute a
  changed wave angle, the prover refuses it rather than emitting an uncheckable certificate.
- Document the rule, checked identities and intentional refusal boundary in ADR 0034.

## Why

This supplies the symbolic trigonometry needed by K7-I01a, K7-I06a, K7-I07a, K7-I08a, and
K7-I11a. It does **not** close their integrals. A06 currently rejects an antiderivative containing
changing wave names, and this PR deliberately adds no integral-composition rule. After A06 and A15
merge, a further sound composition certificate is required before those programs can be rerun and
independently reviewed.

## Soundness

Independent reviews found and reproduced inconsistent angle/wave certificate placements. The final
checker requires identity for the full angle structure, including nested roots, inverses, waves and
whole turns. The prover now uses the same conservative placement boundary in joined, repeat and
event statements, including linked shown claims and repeat starts. The supplied forged certificates
are rejected. A separate adversarial review at `2cfb6c7a` found no false acceptance.

Changing an angle by a whole turn is mathematically valid but intentionally refused when the
checker cannot certify the recomputation. This is a completeness limitation, not a soundness axiom.

## Tests

- `uv run pytest -q tests/test_waves.py` — 42 passed.
- Related wave/join/prover/event/certificate/search/branch tests — 397 passed.
- Limits/each_n/orbits tests — 125 passed.
- `uv run pytest -q -n 4 --dist loadgroup` — 2540 passed.
- `uv run ruff check .` — passed.
- `uv run ruff format --check .` — 480 files already formatted.
- `uv run mypy` — passed.
```

## Wave-aware FTC composition

Branch: `a06-a15-wave-integrals` in
`/home/ubuntu/work/chemlean/worktrees/a06-a15-wave-integrals`. ADR:
`0035-wave-aware-ftc-composition.md`. This branch includes the complete A06/A15
histories; do not squash them. It has no three-body leaf dependency.

Proposed title: **Evaluate wave antiderivatives in definite integrals**

```markdown
## Summary

- Extend the existing FTC2 certificate with a separate path for polynomials in `t`, `sin(t)`, and
  `cos(t)`, with fixed coefficients and exactly `t' = 1`.
- Recompute endpoint waves semantically at zero, a fixed ordinary angle, or a direct whole turn.
- Require genuine matching symbolic endpoint wave atoms before the integral; accept no auxiliary
  endpoint values or serialized integral value.
- Preserve A06 polynomial behavior and A15 placement restrictions; add no generic substitution.

## Why

A06 alone rejects changing wave names, while A15 alone has no integral composition. This supplies
the missing exact step needed to test K7-I01a, K7-I06a, K7-I07a, K7-I08a, and K7-I11a. Draft
integration does not by itself close those leaves or any parent; canonical proofs must wait for the
merged rules and independent review.

## Soundness

The checker computes both derivative and endpoint value. Symbolic waves must have exactly the
substituted kind and angle; whole-turn values are recomputed exactly. Independent review returned
SOUND / contract CLEAN, and a separate adversarial breaker found no break at `8d2094be`.

## Tests

- `uv run pytest -q tests/test_wave_integrals.py` — 44 passed.
- Full suite before the final A15 structural merge — 2608 passed.
- After that merge: 95 wave and wave-integral tests passed; ruff, format, and mypy passed.
- Final combined full-suite result is recorded in the handoff when its fresh run completes.
```

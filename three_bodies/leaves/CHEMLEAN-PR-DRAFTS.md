# Draft chemlean pull requests

A06 is **merged** as [litmas#119](https://github.com/tinyhumansai/litmas/pull/119).
[litmas#121](https://github.com/tinyhumansai/litmas/pull/121) merged wave-integral composition into
`a15-symbolic-trig`, and [litmas#120](https://github.com/tinyhumansai/litmas/pull/120) merged that
branch into `main` on 2026-12-14. Another session opened these PRs after direct user authorization;
do not open duplicates. Histories are preserved; never squash.

**K7 remains gated on [litmas#122](https://github.com/tinyhumansai/litmas/pull/122).** That open PR
fixes two main-branch soundness holes: integral atoms keyed by integrand alone, and integral endpoints
not held under waves. No canonical K7 proof may rest on integral+wave rules until #122 merges.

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

**Review complete for `7285e980`:** the structural proof-graph traversal and final nested-root
hardening passed a narrow independent **SOUND** audit. PR #120 later advanced to include composition
and is now merged. The separate #122 soundness gate above still applies to K7.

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
event statements, including linked shown claims and repeat starts. Raw monomial keys also traverse
nested roots and inverses. The supplied forged certificates are rejected. A separate adversarial
review found no false acceptance, and the final nested-root hardening audit returned SOUND.

Changing an angle by a whole turn is mathematically valid but intentionally refused when the
checker cannot certify the recomputation. This is a completeness limitation, not a soundness axiom.

## Tests

- `uv run pytest -q tests/test_waves.py` — 52 passed.
- Focused wave/join/prover/event/certificate/limits/orbits tests — 419 passed.
- `uv run pytest -q -n 4 --dist loadgroup` — 2550 passed.
- `uv run ruff check .` — passed.
- `uv run ruff format --check .` — 480 files already formatted.
- `uv run mypy` — passed.
```

## Wave-aware FTC composition

Branch: `a06-a15-wave-integrals` in
`/home/ubuntu/work/chemlean/worktrees/a06-a15-wave-integrals`. ADR:
`0035-wave-aware-ftc-composition.md`. This branch includes the complete A06/A15
histories; do not squash them. PR #121 is merged into `a15-symbolic-trig`, not into `main`. It has
no three-body leaf dependency.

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
- Final A15 hardening is merged; focused waves/integrals/certificates tests — 206 passed.
- `uv run pytest -q -n 4 --dist loadgroup` — 2618 passed in 528.34 seconds.
- Ruff, format, and source mypy passed. All five K7 scratch integrations and their `--sorries`
  checks passed again on this final branch; they remain outside the canonical proof tree.
```

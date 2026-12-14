# Draft wave-integral composition rule

Date: 2026-12-14. Status: implemented draft; no proof or parent closure. An independent Sonnet
design pass read the local A06/A15 implementation and certificate code named below. It did not read
an outside paper. No float computation is used. At `8d2094be` the implementation passed 2608 tests
and 44 wave-integral tests. Independent review returned **SOUND / contract CLEAN**, and a separate
adversarial breaker found **no break**. The branch now also merges A15's structural repair; 95
focused tests plus ruff/format/mypy pass, with a fresh full suite running.

## Gap

A06 admits polynomial antiderivatives but rejects changing wave names. A15 knows exact symbolic
sine/cosine semantics but has no integral composition. Thus those branches alone do not close
K7-I01a, K7-I06a, K7-I07a, K7-I08a, or K7-I11a.

Worktree: `/home/ubuntu/work/chemlean/worktrees/a06-a15-wave-integrals`. It starts at current
`origin/main` and merges both complete histories without squashing. It is not a dependency of any
leaf. No PR is approved or opened. Merge commit `931b2e54` passed 2562 tests plus ruff/format;
an added regression keeps mixed wave-integral declarations refused before the new rule exists. The
A15 rate-placement repair still has to be merged before composition implementation.

## Conservative rule

Keep the existing interface and atom:

```python
integral(F, [(t, 1)], by=t, start=a, end=b)
```

Add a separate wave-aware path to the existing integral checker. For this path require:

- the complete rate map is exactly `t' = 1`;
- every varying atom in `F` is `t`, `sin(t)`, or `cos(t)`, with angle exactly `t`;
- all other atoms are fixed ordinary unknown coefficients;
- endpoints are only `0`, one fixed ordinary unknown angle, or `whole_turn(k)` for a whole `k`;
- no root, inverse, nested integral, nested wave, scaled angle, shifted angle, or independent wave
  rate occurs.

Polynomials in `t`, `sin(t)`, and `cos(t)` are allowed. This covers the K7 linear, quadratic, cubic,
and `sin(t) cos(t)` antiderivatives without adding generic substitution. A mathematically valid form
outside this fragment is refused, not asserted.

## Checker semantics

The checker still computes `change(F, rates)` and checks that it is the integrand. It computes the
value itself as `F(end)-F(start)`. Substitution replaces the parameter and every wave together:
`sin(t)` becomes `sin(end)`, never an independent value and never `sin` of the old angle.

At zero and whole turns, an angle-level version of A15's exact-wave evaluator returns the exact sine
and cosine values. At a symbolic ordinary angle, the required `sin(end)` or `cos(end)` atom must
already occur before the integral atom with exactly that kind and angle. Otherwise the certificate
is rejected. The witness must write those genuine atoms before the integral atom.

The certificate retains only the parameter in `at_from` and `at_to`. There is no serialized integral
value and no auxiliary endpoint value to trust. The prover may use its existing structural wave
rebuilder, but each accepted example must also pass the independent certificate checker.

This is local endpoint evaluation for FTC. It does not relax A15's identity-only placement in
`joined`, `repeats`, or events.

## Required regressions

Positive checker and prover cases:

1. `sin(t)` and `cos(t)` at symbolic and whole-turn endpoints.
2. `t + a sin(t) - b cos(t)` over a whole turn, with derivative `1 + a cos(t) + b sin(t)`.
3. `t/2 + sin(t) cos(t)/2` over a whole turn and over a symbolic-to-whole-turn window.
4. K7-I08a's cubic antiderivative, including `sin(t)^3`.
5. Existing polynomial integrals unchanged; symbolic endpoint wave atoms serialized before the
   integral atom.

Forged cases that must fail:

- auxiliary sine/cosine endpoint entries, or a retained value after changing the endpoint;
- a sine at the old angle, sine-for-cosine swap, or missing endpoint wave atom;
- `sin(v)`, `sin(2t)`, `sin(t+a)`, or `sin(sin(t))` in place of `sin(t)`;
- fractional or non-whole turn counts;
- missing or doubled parameter rate, independent wave rates, or another changing name;
- a wrong integrand, missing wave partner, root/inverse/nested integral, or hidden wave endpoint.

## Merge obligations

Preserve A15 trig metadata with A06 integral metadata. Evaluate integral values recursively,
including waves. Traverse both wave angles and integral values when collecting names. Do not equate
`whole_turn(k)` with a separately opaque `pi` atom without a further checked normalization rule.

## Source code read by the design agent

- A06 `src/chemlean/certificates.py`: `_read_integral`, `_change`, `Run._integral`.
- A06 `src/chemlean/prover.py`: `integral`, `_Integral`; A06/A15 `witness.py` integral tables.
- A15 `certificates.py`: `_exact_wave`, `_settle_waves`, `_wave_partner`, `_change`.
- A15 `prover.py`: `_replaced`, `_one_put_in`.
- ADRs 0033 and 0034.

A further independent soundness review and adversarial breaker are required after implementation.

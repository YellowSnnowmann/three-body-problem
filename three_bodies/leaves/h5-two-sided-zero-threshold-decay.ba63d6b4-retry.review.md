# Independent review: h5 J4 retry at chemlean ba63d6b4

Date: 2026-12-14.

**candidate: true**

**Status: partial.** The five new explicit obligations are CANDIDATE STRICT only. They are not
promoted strict now and remain pending the chemlean follow-up PR. J4 in general is open, and the
child is not closed.

## Scope and claim audit

The diff appends five theorems and leaves the original six unchanged. Each new theorem has only the
plain unknown name `a` and the hypothesis `a > 0`; `kappa` is the local expression `a/(1+a)`, not an
extra unknown or assumption. There are no added `example` restrictions, `sorry`s, or hidden given
facts.

The checked claims are exactly:

- `log(1+a) <= a`;
- `log(1/(1+a)) <= -a/(1+a)`;
- `(1+a)^(-1) <= exp(-kappa)`;
- `(1+a)^(-2) <= exp(-2*kappa)`;
- `(1+a)^(-3) <= exp(-3*kappa)`,

with `kappa = a/(1+a)`. The last three are exactly J4 at `m = 1, 2, 3`, with no widened bound or
dropped case within those explicit instances. The reciprocal-log theorem is only the displayed
one-sided bound; it is not represented as the missing identity or as the general lower bound on
`log(1+a)`. The `using` entries are checked hints, not assumptions.

No hand or reading join occurs inside any of these five obligations. J1, J2, J5, J6, the general
J4, and J3's explicit (D1)/(G1) antecedents remain outside them and open as recorded. J3 remains a
hand proof, not chemlean-strict. The status text is scoped to the explicit instances and two
one-sided log bounds; it does not claim J4, Part A, or the child closed.

## Fresh checks at ba63d6b4

The editable checkout had advanced to `50ac9f02` when this review started. To avoid reviewing the
wrong revision, I ran the required checks with `PYTHONPATH` pointing to an isolated `git archive`
snapshot of exactly `ba63d6b4`; an import probe resolved to that snapshot's
`src/chemlean/__init__.py`. No checkout or proof file was changed.

From `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```sh
PYTHONPATH=/tmp/chemlean-ba63d6b4-review/src uv run chemlean \
  three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py: ok (11 theorems; resting 11 on assumptions)
# exit 0

PYTHONPATH=/tmp/chemlean-ba63d6b4-review/src uv run chemlean --sorries \
  three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py: ok (11 theorems; resting 11 on assumptions)
# exit 0; nothing listed

PYTHONPATH=/tmp/chemlean-ba63d6b4-review/src uv run chemlean \
  --proofs /tmp/h5-two-sided-zero-threshold-decay-ba63-review-proofs.json \
  three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py: ok (11 theorems; resting 11 on assumptions)
# /tmp/h5-two-sided-zero-threshold-decay-ba63-review-proofs.json: ok (11 theorems about every case, checked again)
# exit 0
```

The emitted format-1 certificate has 11 theorem entries and 14 statements. I inspected the actual
entries for the five new theorems. Their only ordinary unknown atom is `{"name": "a"}`. The two log
proofs establish the required positive arguments with `exists` and then use `log_bound`; the
reciprocal case also proves its inverse positive. The one-step exponential proof uses `exp_bound`
and polynomial arithmetic. The two- and three-step proofs additionally use checked `exp_add`
identities, positivity, and arithmetic. Their `always` formulas are the displayed conclusions. The
second checker accepted every case.

Fresh lint checks also reproduced the author's result:

```sh
uv run ruff check three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# Found 5 errors: E501 at line 24 and four SIM300 findings at lines 27 and 35.
# exit 1; all are in the original six theorems, none in the additions.

uv run ruff format --check three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py
# 1 file already formatted
# exit 0
```

## Remaining blockers

- **General exponent and envelope:** a symbolic `(1+a)^(-m)` is still refused with `the power of
  an unknown has to be a whole number`. The general pointwise envelope over `min(j,n-j)` therefore
  remains unwritten, and `repeats`/`for_each_n` do not carry `exp` or `log` atoms.
- **Analytic join:** `log(1+a) >= a/(1+a)` still needs the reciprocal-log identity
  `log(1/(1+a)) = -log(1+a)` or an exponential-product route. At this revision an `exp` argument is
  opaque to ordinary equality rewriting: with `q+r == 0`, `exp(q+r) == 1` is not found and the
  product search times out. There is no log-product/log-reciprocal certificate step.
- **Other dependencies:** J1, J2, J5, J6, and J3's (D1)/(G1) antecedents remain open; J3 remains
  non-strict as a hand proof.

These limitations block general J4, not the validity of the five narrowly scoped candidate
certificates. No proof, count, source note, or other review target was edited; this review file is
the only file written in the repository.

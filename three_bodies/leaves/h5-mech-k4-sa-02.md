# h5-mech-k4-sa-02: the weight recursion gives weight at least 6k

Status: **proved.** Strictly closed for the obligation as stated. No `sorry`, no float, no new
rule, no claim weakened. The proof rests only on the two hypotheses of the obligation itself,
written as `given` and `each`, and proves the implication for every `k`.

Program: [h5-mech-k4-sa-02.chem.py](h5-mech-k4-sa-02.chem.py).
`uv run chemlean` says "ok (3 theorems; resting 2 on assumptions)". The assumptions are the two
hypotheses (H1) and (H2) below, not unproved steps. `uv run chemlean --sorries` says the same
and lists no `sorry`. `uv run ruff check` and `uv run ruff format --check` both pass.

## 1. The obligation

Let `w_k` be the least weight of a term of degree `k` in the perturbation `Psi`, the degree being
the power of `Psi` and the weight the power of `p`. The source gives two weight rules, and they
are the hypotheses of this obligation:

    (H1)  w_1 >= 6,          every degree-1 term has weight at least 6;
    (H2)  w_{k+1} >= w_k + 6,  each operation that raises the degree by one adds at least 6
                               to the weight.

Prove, for every `k >= 1`,

    w_k >= 6 k.

This is the hand sentence of [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md)
section 3: "Each of `Psi` (weight at least 6), `ad_{rho B}` (adds 3) and a bracket (adds
weights; the outer bracket adds a further `p/rho`) can only raise the weight. A generator of
degree `j` is a combination of degree `j` terms of weight at least `6j`. By induction a term
of degree `k` has weight at least `6k`." The source's toy program checks the order counts at
`k = 2` and `k = 3` only. The old gap, recorded in that section and in
[h4-k4-cnew-hamiltonian-fast-rows](h4-k4-cnew-hamiltonian-fast-rows.md) section 6, is the
general bookkeeping: the words "by induction" were not carried out for every `k`.

## 2. Sources, and what was read

- [r2-g5-second-order-averaging](r2-g5-second-order-averaging.md), section 3 ("Weights") and
  section 7 item 5. **Read.** The two rules (H1) and (H2) are read from the sentence quoted in
  section 1; the induction they feed is this leaf's content.
- [h4-k4-cnew-hamiltonian-fast-rows](h4-k4-cnew-hamiltonian-fast-rows.md), section 6. **Read.**
  The `W^(n-1)` weight per multipole order `n`; the same `w >= 6k` counting at the level of
  terms. Nothing beyond the weight convention is used.
- chemlean `docs/specs/language.md`, `docs/specs/every-case.md` ("Any number of steps"), and
  ADR 19 ("Prove any number of steps"). **Read.** `repeats` is proof by induction over the
  number of steps; `keeps` is checked at the start and at one step.
- No outside paper. No float run. No number here is a guess.

## 3. The proof

The proof is an induction on `k`, in the two lines the source intended.

**Base, `k = 1`.** (H1) says `w_1 >= 6`, and `6 * 1 = 6`, so `w_1 >= 6 * 1`.

**Step.** Assume `w_k >= 6 k`. By (H2), `w_{k+1} >= w_k + 6`. Substituting the assumption,

    w_{k+1} >= 6 k + 6 = 6 (k + 1).

So the claim holds at `k + 1`.

**Conclusion.** `w_1 >= 6 * 1`, and each step carries the claim forward, so `w_k >= 6 k` for
every `k >= 1`. This is induction over the natural numbers of degrees, not a check of finitely
many cases.

The bound is **attained**, so the statement is not a loose allowance. If `w_1 = 6` and every
step adds exactly `6`, then `w_k = 6 k` exactly. That is the sharp case; (H2) with strict
inequality or (H1) with `w_1 > 6` only makes the weights larger.

No divisibility, no positivity of `p`, and no other property of weights is used. (H1) and (H2)
are the whole hypothesis.

## 4. The program, theorem by theorem

`repeats(steps, start, keeps, new, each)` takes the state before a step, applies `steps`, and
shows each claim of `keeps` at `start` and again after one step from an arbitrary state that
satisfies `keeps`. `new` names numbers that are different at each step and `each` says what is
true of them at every step; it is the induction hypothesis at the step, assumed, as `repeats`
requires. The three theorems:

1. `the_minimal_chain_attains_six_times_the_degree`: `start=[(w, 6), (k, 1)]`,
   `steps=[(w, w + 6), (k, k + 1)]`, `keeps=[w == 6 k]`. The start has `6 = 6 * 1`; a step
   from `w = 6 k` gives `w + 6 = 6 k + 6 = 6 (k + 1)`. So after any number of steps the
   weight is exactly six times the degree. This shows the bound `6k` is reached, not merely
   allowed.
2. `the_weight_is_at_least_six_times_the_degree`: the obligation. `given(w1 >= 6)` is (H1);
   `start=[(w, w1), (k, 1)]`; `steps=[(w, w + d), (k, k + 1)]` with `new=[d]` and
   `each=[d >= 6]` is (H2), with `d` the weight added by the step; `keeps=[w >= 6 k]`. The
   start needs `w1 >= 6 * 1`, which is (H1). A step from `w >= 6 k` and `d >= 6` gives
   `w + d >= 6 k + 6 = 6 (k + 1)`. The search proves this by adding the two nonnegative
   differences `w - 6k` and `d - 6`; the result is exact.
3. `the_degree_one_bound_is_the_base_case`: under `k = 1`, `w >= 6 k` is exactly `w >= 6`,
   which is (H1). This names the base case of the induction as a separate exact inequality.

The program is not vacuous. A copy with `each=[d >= 5]` instead of `d >= 6` is refused by
`chemlean`: "'w - 6 k >= 0' is not kept by every step". A copy with `keeps=[w >= 7 k]` is
refused: "'w - 7 k >= 0' is not so at the start". So the checker rejects both a weaker step
hypothesis and a stronger conclusion. These were scratch checks in `/tmp`; they are not part
of the leaf and nothing in the leaf depends on them.

## 5. Joins made by reading

One join, and it is the hypothesis of the obligation, not a step inside its proof.

- **J-step.** The source's per-operation weight rules give (H1) and (H2): `Psi` has weight at
  least 6; a bracket of a degree-`j` term with a degree-1 term has degree `j + 1` and weight at
  least `w_j + 6`; and `ad_{rho B}` adds 3 to the weight without raising the degree, so it
  keeps `w >= 6 * degree`. Read from r2-g5 section 3 and fast-rows section 6. This leaf proves
  the induction that these rules feed. It does not re-derive the rules from the Hamiltonian,
  and it does not need to: they are the stated hypothesis of the obligation.

Nothing else is taken on trust. In particular the arithmetic of the two programs is exact and
the induction covers every `k`, so there is no residual case.

## 6. What this closes, and what it does not

**Closed.** The general bookkeeping step: from `w_1 >= 6` and `w_{k+1} >= w_k + 6`, the weight
of a degree-`k` term is at least `6k`, for every `k >= 1`. The source's check at `k = 2, 3` is
a special case; this leaf replaces the hand "by induction" with a machine-checked induction over
the number of steps.

**Not claimed.** This leaf does not prove the source's weight rules from the Poisson structure
(that is J-step, read), and it says nothing about the analytic estimates in which the `6k`
bound is used. It also does not reprove the toy scheme checks of r2-g5 section 8, which stay as
they are. Those are other obligations; none of them is hidden here as a `sorry`.

## 7. Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k4-sa-02.chem.py
# ok (3 theorems; resting 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-sa-02.chem.py
# ok (3 theorems; resting 2 on assumptions), no sorry listed
uv run ruff check three_bodies/leaves/h5-mech-k4-sa-02.chem.py
# All checks passed!
uv run ruff format --check three_bodies/leaves/h5-mech-k4-sa-02.chem.py
# 1 file already formatted
```

The full-repo `ruff` and `pytest` runs belong to the final judge; this leaf edits no shared
file. A copy of the program with `d >= 5` and one with `7k` were used only to confirm the
checker refuses a false version; both are scratch files and are not kept.

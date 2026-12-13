# h5-mech-k4-sa-01: near-identity first-order cancellation `f - (f - A f) = A f`

Program: [h5-mech-k4-sa-01.chem.py](h5-mech-k4-sa-01.chem.py).

Source obligation: row **SA-01** of the S-avg split, the mechanical first-order step of
[h4-k4-cnew-row12-hamiltonian-derivation.md](h4-k4-cnew-row12-hamiltonian-derivation.md) section 7.
That section proves the first-order averaging lemma by hand and names it `S-avg`; this leaf takes
the one algebraic piece of it and checks it exactly in chemlean. The averaging estimate itself is
**not** in this leaf. It stays with S-avg and its split SA-03/SA-04.

## The claim

Let

    x' = eps * f,        phi' = omega + eps * g,        omega > 0,
    F_phi := dF/dphi = (f - A f) / omega,
    y := x - eps * F.

Then the O(eps) coefficient of `dy/dt` is

    f - (f - A f)  =  A f,

equivalently

    eps * f - eps * (f - A f)  =  eps * (A f).

Both sides are exact expressions in the symbols `eps, f, A f, omega, F_phi, F_x, g`. No bound is
put on `eps`, on the size of `f`, or on `A f`; the identity is a polynomial identity and holds for
every value of each symbol, with `omega > 0` only because the definition of `F_phi` divides by it.

## The complete proof

Write `F_x` for `dF/dx`. Along the flow the ordinary chain rule (join J1) gives

    dF/dt = F_x * x' + F_phi * phi'
          = F_x * (eps * f) + F_phi * (omega + eps * g).

Since `y = x - eps * F`, the rate of `y` is

    dy/dt = x' - eps * dF/dt
          = eps * f - eps * (F_x * (eps * f) + F_phi * (omega + eps * g))
          = eps * f - eps^2 * F_x * f - eps * F_phi * omega - eps^2 * F_phi * g.

By the definition of `F_phi`, `F_phi * omega = f - A f`. Substitute:

    dy/dt = eps * f - eps * (f - A f) - eps^2 * (F_x * f + F_phi * g)
          = eps * (f - (f - A f)) - eps^2 * (F_x * f + F_phi * g)
          = eps * (A f) - eps^2 * (F_x * f + F_phi * g).

So the coefficient of `eps` is `A f`, and every other term carries `eps^2`. At `eps = 0` the whole
of `dy/dt` is `0`, so there is no constant term. That is the claim. The proof uses no case split
and no approximation; `f`, `A f`, `F_x`, `F_phi`, `g` are arbitrary symbols.

The two algebraic ingredients are:

1. the omega cancellation `F_phi * omega = f - A f`, from `F_phi = (f - A f)/omega` and
   `omega > 0`;
2. the cancellation `eps * f - eps * (f - A f) = eps * A f`, which is `eps` times
   `f - f + A f`.

## What the program checks, exactly

Eight `@theorem`s, all on exact symbols, no float anywhere.

1. `the_omega_factor_cancels`. Inside `given(F_phi == (f - A f)/omega)` it shows
   `F_phi * omega == f - A f`. This is the first ingredient, using `omega > 0` so the division is
   defined.
2. `the_first_order_cancellation_is_A_f`. Shows `eps*f - eps*(f - A f) == eps*A f` with no
   hypotheses at all. This is the second ingredient, the identity the task names.
3. `the_first_order_coefficient_is_A_f`. Inside the same `given`, shows
   `eps*f - eps*(F_phi*omega) == eps*A f`: ingredient 1 fed into ingredient 2, so the coefficient is
   read off the actual `F_phi`.
4. `the_equivalently_rearranged_identity`. Shows `eps*f - eps*A f == eps*(f - A f)`, the same
   statement in the "equivalently" form.
5. `the_rate_splits_into_a_first_order_and_a_second_order_part`. With
   `dydt = eps*f - eps*(F_x*(eps*f) + F_phi*(omega + eps*g))`, shows
   `dydt == (eps*f - eps*(F_phi*omega)) + eps**2 * (-(F_x*f) - F_phi*g)`. This is the grouping: the
   first bracket is the whole O(eps) part and nothing else has a factor `eps`.
6. `the_rate_is_eps_A_f_plus_an_eps_squared_remainder`. Shows
   `dydt == eps*A f - eps**2*(F_x*f + F_phi*g)`. This is the final line of the proof above.
7. `the_remainder_vanishes_at_eps_zero`. Inside the same `given` plus `eps == 0`, shows
   `dydt == 0`: there is no constant term.
8. `the_chain_rule_for_a_linear_model_of_F`. Shows that chemlean's own `change` returns
   `F_x*(eps*f) + F_phi*(omega + eps*g)` for the polynomial model `F_x*x + F_phi*phi` under the
   rates `(x, eps*f)` and `(phi, omega + eps*g)`. This is only a model check of the machinery; it is
   not used as evidence for the general `F`, whose chain rule is join J1.

Output:

    h5-mech-k4-sa-01: first-order cancellation dy/dt = eps*(A f) + O(eps^2) checked exactly
    three_bodies/leaves/h5-mech-k4-sa-01.chem.py: ok (8 theorems; resting 5 on assumptions)

The 5 are the theorems that use `given` (the definition of `F_phi` and `omega > 0`, and `eps == 0`
in one of them). They are hypotheses, not sorries. `uv run chemlean --sorries` lists nothing, and
`--no-sorry` exits 0. `--proofs` writes the certificates, and
`python -m chemlean.certificates` re-checks them: "8 theorems about every case, checked again".

## Joins by reading or by hand (no program checks them)

- **J1. Regularity and the chain rule.** `f` and `g` are smooth and `omega > 0`. `F` is the
  definite integral `(1/omega) int_0^phi (f - A f) dphi'`, hence C^1 in `(x, phi)`; along the flow
  `dF/dt = F_x * x' + F_phi * phi'`. This is the ordinary chain rule for a C^1 function, not a
  polynomial identity, so chemlean cannot state it. The program checks the exact algebra that this
  chain rule feeds (theorems 5 to 7). Theorem 8 shows `change` reproduces the same expression for a
  polynomial model, but the general step stays read.
- **J2. The average and the period.** `A f` is the phi-average `(1/2 pi) int_0^{2 pi} f dphi'`, so
  it does not depend on phi, and `int_0^{2 pi}(f - A f) = 0`, so `F` is `2 pi`-periodic. Neither
  property enters the coefficient cancellation; both are used by the averaging estimate, which is
  SA-03/SA-04.
- **J3. The expansion in eps.** Theorems 5 to 7 group the exact expression of J1 into powers of
  `eps`. Reading that grouping as "the O(eps) coefficient" is the standard meaning of an expansion
  for a symbol `eps`; the program checks the grouping, not the asymptotic reading.

## What this leaf does and does not close

- **Checked here, exactly:** the coefficient identity `eps*f - eps*(f - A f) = eps*(A f)`, the omega
  cancellation that puts `f - A f` there, and the exact split of `dy/dt` into `eps*(A f)` and an
  `eps^2` remainder. There is no `sorry` and no reduction in the program.
- **Not strictly closed.** Strict closure forbids a hand join that is only read, and this leaf has
  two:
  - **J1.** The obligation's phrase "the O(eps) coefficient of `dy/dt`" needs the chain rule
    `dF/dt = F_x*x' + F_phi*phi'` and `F` C^1 for a general `F`. chemlean cannot state the chain
    rule for a non-polynomial `F`; theorem 8 only models it on `F_x*x + F_phi*phi`. The algebra the
    chain rule feeds is machine-checked, but the derivative step itself is read.
  - **J3.** Reading the exact polynomial grouping `dy/dt = eps*(A f) - eps^2*(...)` as the
    coefficient of `eps` is the standard power-series reading; the program checks the exact
    identity, not that reading.

  So this leaf is **proved up to read join J1** (equivalently `proved-conditional`), and it does not
  claim `strict_closed = true`. Closing it strictly would need a general derivative/chain rule as a
  checked chemlean proof rule with its own tests and ADR — a chemlean change, not part of this
  leaf.
- **Not in this leaf:** the averaging estimate that turns the one-period cancellation into the
  secular equation (`S-avg`), and its sub-steps SA-03/SA-04. This leaf supplies only the mechanical
  first-order coefficient; the parent's `S-avg` still rests on the averaging theorem, which
  chemlean cannot state.
- The parent is a hand proof; this leaf does not replace it. It machine-checks one exact line of it.

## Sources, and what was read

Read **in this worktree**: [h4-k4-cnew-row12-hamiltonian-derivation.md](h4-k4-cnew-row12-hamiltonian-derivation.md)
section 7 (the `S-avg` hand proof) and the program header; [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md)
only to follow the `h5-mech-*` naming convention. The language spec
`chemlean/docs/specs/language.md` and `certificates.md` were read for the `show`, `given`, `change`,
`sorry`, and certificate rules. The chain rule and the definition of the average are textbook. No
paper was read or quoted; nothing here rests on one.

## Checks run

```sh
uv run chemlean three_bodies/leaves/h5-mech-k4-sa-01.chem.py          # ok (8 theorems)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k4-sa-01.chem.py # lists nothing
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k4-sa-01.chem.py # exit 0
uv run chemlean --proofs /tmp/h5.json three_bodies/leaves/h5-mech-k4-sa-01.chem.py
uv run python -m chemlean.certificates /tmp/h5.json                   # ok (8 theorems)
uv run ruff check three_bodies/leaves/h5-mech-k4-sa-01.chem.py        # passed
uv run ruff format --check three_bodies/leaves/h5-mech-k4-sa-01.chem.py # already formatted
```

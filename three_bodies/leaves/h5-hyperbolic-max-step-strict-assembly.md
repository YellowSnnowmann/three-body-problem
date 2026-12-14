# h5-hyperbolic-max-step strict assembly: why the child cannot be closed

Child `h5-hyperbolic-max-step` of parent H5. This note is the strict-assembly assessment for that
canonical child. It records the exact statement, the strict micro-leaves that feed it, and why no
consumer program can be written. It edits no proof and adds no micro-leaf.

**Classification: `missing-chemlean-feature`.**

The discrete Lemma is proved by hand in full. The nine strict micro-leaves below check every
scalar inequality in it. What is missing is machine structure: a logarithm, an ODE-flow /
derivative-bound feature for the exact return map, a symbolic integer exponent, and a finite
set of rows with a case split. The two named read joins J1 and J2 also rest on note 184, which is
read and not derived here. A consumer program would either pass J1/J2 in as givens or restate a
sequence-level claim as an assumption. That is disguised composition, not composition, so no
`h5-hyperbolic-max-step-strict-assembly.chem.py` is written.

## 1. The exact child statement

From [`h5-hyperbolic-max-step.md`](h5-hyperbolic-max-step.md) sections 1 and 5. Work in `R^m` with
the weighted maximum norm `M(y) = max_i |y_i|`. The data is a finite sequence `y_0,...,y_n`
(`n >= 1`) and constants

```
0 < gamma <= Gamma <= 1/8,   0 < theta <= 1/8,
0 < mu < r0,                 0 <= eps <= theta gamma mu.
```

Hypothesis `(F)` (row form): for `0 <= j < n` and every row `i` there are rates
`a_{j,i} in [gamma, Gamma]` and errors `d_{j,i}` with

```
y_{j+1,i} = (1 + s_i a_{j,i}) y_{j,i} + d_{j,i},  s_i = +1 on U, -1 on S,
|d_{j,i}| <= theta a_{j,i} M_j + eps.
```

Hypothesis `(N)` (neighbourhood): `M_j <= r0` for every `j`. Put `kappa = gamma/2` and
`L = ceil( ln(r0/mu) / ln(1+kappa) ) <= 4 ln(r0/mu)/gamma + 1`. The Lemma has five claims:

1. **Forward.** If `j < n`, `M_j > mu`, and the maximum at `j` is in an unstable row, then
   `M_{j+1} >= (1+kappa) M_j`.
2. **Backward.** If `j >= 1`, `M_j > mu`, and the maximum at `j` is in a stable row, then
   `M_{j-1} >= (1+kappa) M_j`.
3. **No reversal.** In case 1 the maximum at `j+1` is again in an unstable row; in case 2 the
   maximum at `j-1` is again in a stable row.
4. **Envelope.** For every `j`, `M_j <= max( mu, r0 (1+kappa)^(-min(j,n-j)) )`.
5. **Tube.** `M_j <= mu` for every `j` with `L <= j <= n-L`.

The child's status line already marks it **proved, conditional on the two joins J1 and J2**, and
the program rests four theorems on `sorry`: the chain induction, the logarithm bound, J1 and J2.

## 2. The strict micro-leaves that feed it

All nine are in [`M2-STRICT-REGISTRY.md`](M2-STRICT-REGISTRY.md) with a latest independent
`strict_closed=true` verdict. I ran each fresh with `uv run chemlean`; all nine report `ok`.

| Micro-leaf | Registry conclusion | Feeds |
|---|---|---|
| [`g0333`](m2-g0333.md) | `x >= c*c*x` and `c*c*x > x` cannot both hold, for `c>1, x>0, y>0, x>=c*y, y>=c*x` | claim 3 (arithmetic contradiction) |
| [`g1701`](m2-g1701.md) | `v >= (1+k)*M`, `k=g/2`, unstable row | claim 1 (one unstable row) |
| [`g1702`](m2-g1702.md) | `v >= (1+k)*M`, `k=g/2`, stable row at the previous node | claim 2 (one stable row) |
| [`g1725`](m2-g1725.md) | `Mp <= 7*Mn/5` | claim 0' (consecutive maxima comparable) |
| [`g1826`](m2-g1826.md) | `min(j,n-j) >= L` | claim 5 (node count) |
| [`g1947`](m2-g1947.md) | `M_n >= c^(n-j)*M_j` along a finite list | claims 4 and 5 (geometric chain) |
| [`g2082`](m2-g2082.md) | `M_j <= mu` from `M_j <= max(mu,A)`, `A <= mu` | claim 4 (small-node branch) |
| [`g3295`](m2-g3295.md) | `v >= (1-2*G)*M - eps`, stable row | claim 0 (one stable row) |
| [`g3296`](m2-g3296.md) | `v >= (1-2*G)*M - eps`, unstable row | claim 0 (one unstable row) |

These are exactly the registry rows whose branch names `h5-hyperbolic-max-step`. They discharge
rows HMS-01 to HMS-14 of
[`m1-extract-h5-hyperbolic-max-step.md`](m1-extract-h5-hyperbolic-max-step.md): the two a-priori
row floors, the `7/5` comparability, the forward and backward growth, the contradiction, the
scalar geometric chain, and the min/`mu` algebra. No other strict leaf touches this child.

## 3. Why the nine do not compose into the child

Each micro-leaf is a scalar implication over a handful of real unknowns. Its antecedents name one
row's value `v`, one source maximum `M`, and the error bound `dd`. The child's claims are over a
finite sequence of nodes, a set of rows, and a type (`U` or `S`) that changes from node to node.
Three different things are missing.

**(a) The sequence-level packaging.** Nothing feeds a micro-leaf the fact that node `j`'s row has
the form `(F)` and that its maximum is attained in a particular row. To use `g1701` for claim 1
you must first pick the maximising row and instantiate `(F)` at it. That read of `(F)` into the
scalar antecedents is the sequence-level step, and no strict leaf supplies it. Doing it in a
consumer program would mean writing `(F)` at every node as a `given` — that is the hypothesis
`(F)` passed in, which is legitimate for the discrete Lemma, but the packaging of a variable
number of nodes and rows is itself not a scalar statement.

**(b) The type propagation (Step 4).** Claims 4 and 5 need: if `j` is big of type `U`, every
later node up to `n` is big of type `U`; likewise backward for `S`. This is the hand induction
that the program names `induction_closed_forward_for_unstable_type`, still a `sorry`
(HMS-D06 in the extraction). `g1947` supplies the scalar chain `M_n >= c^(n-j) M_j` **given** the
per-step recurrence `M_{i+1} >= c M_i`, but nothing proves the recurrence holds at every node.
The recurrence is fed by `g1701` plus the no-reversal claim 3, which in turn needs a finite split
over the rows attaining the maximum at `j+1`. That split is a statement about a finite set of
rows, not a scalar real inequality.

**(c) The variable exponent.** Claim 4 writes `c^(-min(j,n-j))` with a symbolic integer exponent.
chemlean's `Unknown.__pow__` refuses any power that is not a literal Python `int`
(`src/chemlean/prover.py`: "the power of an unknown has to be a whole number"), as `g1947`'s own
docstring notes. The forward and backward chains can each be encoded as a running product with
`repeats`, but the two-sided `min(j,n-j)` and the negative exponent cannot be written. So even a
partial consumer for claim 4 cannot state its conclusion.

Because (b) and (c) block claims 3 to 5, and (a) blocks the adult statement of claims 1 and 2, no
consumer program can cover the whole child. A program covering only claims 1 and 2 would be
another micro-leaf, which this task forbids.

## 4. Remaining clause-by-clause

| Clause | Micro-leaves | What still blocks it |
|---|---|---|
| Claim 0, `M_{j+1} >= (1-2G) M_j - eps` | `g3295`, `g3296` | Sequence packaging: pick the maximising row and instantiate `(F)`. `(F)` itself is J1. |
| Claim 0', `M_j <= (7/5) M_{j+1}` | `g1725` | Same packaging; needs `M_{j+1} > mu` to bound `eps`. Scalar part is strict. |
| Claim 1, forward growth | `g1701` | Packaging; type `U` of the maximising row. `(F)` is J1. |
| Claim 2, backward growth | `g1725` then `g1702` | Packaging; the stable sign of the previous node's row. `(F)` is J1. |
| Claim 3, no reversal | `g0333` (contradiction only) | Finite split over the rows attaining the maximum at `j+1` (or `j-1`); type propagation. No strict leaf covers the row split; needs finite sets. |
| Claim 4, envelope | `g1947`, `g2082` | Type propagation (b); symbolic exponent `c^(-min(j,n-j))` (c). |
| Claim 5, tube | `g1826`, `g2082`, `g1947` | Needs claim 4 first; then `r0 c^(-L) <= mu`, which needs J3. |
| `L <= 4 ln(r0/mu)/gamma + 1` | none | J3, real logarithm; also `L = ceil(...)` and `r0 <= c^L mu`. |
| J1, exact return map has row form `(F)` | none | Unproved dynamical input: derivative bounds of the exact return map, diagonalisation and weights (note 184 section 3), change of basis. Read, not derived. |
| J2, every node has `M_j <= r0` | none | Unproved dynamical input (H3, note 184 section 2). Read, not derived. |
| J3, `ln(1+x) >= x/2` on `(0,1]` | none | No logarithm in chemlean; external calculus. |

## 5. Chemlean features that are needed

1. **exp-log.** A real logarithm and the inequality `ln(1+x) >= x/2` on `(0,1]`, so J3 and
   `L <= 4 ln(r0/mu)/gamma + 1` can be machine steps.
2. **ode-flow / derivative bounds.** A way to state and certify J1 and J2: that the exact return
   map of the three-body problem has the row form `(F)` with the constants of note 184 section 3,
   and that a traverse stays in `M <= r0`. The library has `lasts`/`event`/`gronwall`/`reaches`
   for flows, but no facility for derivative bounds of an exact return map. This feature alone
   would not settle J1/J2 without re-deriving note 184.
3. **Symbolic integer exponents (or a two-sided running product).** So `c^(-min(j,n-j))` in claim 4
   can be written, instead of only literal-integer powers.
4. **Finite sets of rows and a case split.** So claim 3's "some unstable row attains the maximum,
   else every maximiser is stable" and the type propagation of Step 4 can be checked. `repeats`
   handles repeated steps but not a finite set of rows with per-row instantiation of `(F)`.

## 6. Sources, and what was done with them

* [`h5-hyperbolic-max-step.md`](h5-hyperbolic-max-step.md) and its program. **Read in full.** It
  states the Lemma, its proof, the joins J1/J2/J3, and the four `sorry`.
* [`m1-extract-h5-hyperbolic-max-step.md`](m1-extract-h5-hyperbolic-max-step.md). **Read in full.**
  Rows HMS-01 to HMS-14 and the drops HMS-D01 to HMS-D17 are the map from the Lemma to the scalar
  micro-leaves.
* [`M2-STRICT-REGISTRY.md`](M2-STRICT-REGISTRY.md), [`M2-PARENT-INVENTORY.md`](M2-PARENT-INVENTORY.md),
  [`CHEMLEAN-GAP-MAP.md`](CHEMLEAN-GAP-MAP.md). **Read.** The registry has the nine rows; the gap
  map tags this child `EL OD SJ` (exp-log, ode-flow, source-join) and not `math-open`.
* Note 184 sections 3 and 5, note 185. **Not read here.** J1, J2 and the dictionary in section 3 of
  the leaf rest on note 184. Nothing in this note claims them.
* The chemlean language spec, `docs/specs/every-case.md` and `docs/specs/each-n.md`, and
  `src/chemlean/prover.py` `Unknown.__pow__`. **Read**, for the exponent limit and what
  `repeats`/`for_each_n` can and cannot state.

## 7. Boundary

This is a strict-assembly assessment, not a proof of the child and not a new micro-leaf. It closes
nothing. The child stays **non-strict**. The nine strict micro-leaves remove the scalar arithmetic
of the discrete Lemma; they do not supply the sequence packaging, the type propagation, the
symbolic exponent, the logarithm, or the two read joins. `--sorries` on
`three_bodies/general_theorem.chem.py` is unchanged.

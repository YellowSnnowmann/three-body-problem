# b4-m1-margin-negative-01-rational-gmps: does X hold an exact rational start?

Node M1 outside H. Inventory residual **m1-margin-r42** ("rational GMPS membership"),
group m1-margin of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6 (r40-r49). Serves hard
cores c1 ([CORE-c1-drift.md](CORE-c1-drift.md)) and c2 ([CORE-c2-m1.md](CORE-c2-m1.md)).
Program: [the checks](b4-m1-margin-negative-01-rational-gmps.chem.py) (6 assertions,
15 theorems; `--sorries` lists 8).

**Status: reduced.** Two things are settled exactly: the **165 spatial starts** are
separated from `X`, `cl(X)` and `W^s(X)` unconditionally (by rank), and the regime
arithmetic that makes the **30 planar starts** undecided is proved and its non-effectivity
is named. The general question — is there an exact rational point of `X`, `cl(X)` or
`W^s(X)` — is **open in both directions** and is carried here as two named statements. No
rational start is admitted or excluded beyond the 165. This supersedes nothing; it uses
a5, c3, b4-a-admission, c1-c1, c1-c5 and r2-g9 and says so.

## Sources, with read/quoted status

| Source | Read status |
| --- | --- |
| GMPS: Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1 | **read in part** (via pdftotext): sections 1, 3.1, 3.2, 4.1, statements of Prop 4.2, Thm 4.3, Thm 4.5, Thm 4.7. Read here only as reported by a5, b4-a-admission, c1-c1, c1-c5, c3; the proofs of sections 5-13 were not read. |
| [c2-m1-a5-which-repo-starts-are-in-the-gmps-regime](c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md) | **read in full.** The conserved size `TE`, the regime test, the 195-start table, the ill-posed parts. |
| [c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts](c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md) | **read in full.** The coding `h`, the bounded-symbol criterion, the meagre/dense topological facts, J5, the "not rational" correction. |
| [b4-a-admission-effective-gmps-rational-membership](b4-a-admission-effective-gmps-rational-membership.md) | **read in full.** The first non-effective constant `C(i,j)`, the non-decidability of the regime test, the start facts 30/165 and 15, the promise-hardness delimiter. |
| [c1-c1-real-M1-orbits-without-u-margin](c1-c1-real-M1-orbits-without-u-margin.md) | **read in full.** The real orange orbit, the R-sandwich used in the dichotomy. |
| [c1-c5-local-herman-implies-no-open-B-certificate-on-M1](c1-c5-local-herman-implies-no-open-B-certificate-on-M1.md) | **read in full.** Open certificate = interior of B; `int B` misses `cl(W^s(X))`. |
| [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md) | **read in full.** Theorem B (null sets and open pieces), Theorem C (model with Zariski-dense rationals on a null invariant set), S1/S2/S3. |
| `b4-m1-margin-negative-05-real-nonsummability`, `b4-m1-margin-local-01-turn-calculus` | **read.** The real negative branch and the turn sandwich `(275/686) B <= u R <= (345/343) B`. |
| Soare, *Recursively Enumerable Sets and Degrees*; Pila-Wilkie; Hasse-Minkowski | **quoted, not read.** Named only; nothing rests on them. |

A float run is a guess, not a proof. No float decides anything here: the start facts are
exact rational arithmetic and the symbolic lemmas hold for every value of the unknowns.

## Joins made by reading (no program checks them)

* **J-top.** `h : N^Z x T -> X` is a homeomorphism of GMPS Thm 1.4 inside the section
  `Sigma`. Statement read; proof of sections 6.2, 12.2-12.4 not read (same as c3, b4-a).
* **J-planar.** The planar problem is flow-invariant and `X`, `cl(X)`, `W^s(X)` lie in it.
  The set-theoretic half is one line; the ODE half is the named sorry
  `planarity_is_flow_invariant`.
* **J-margin.** The turn sandwich (a1 / local-01). Proved-conditional there; its arithmetic
  half is re-checked here.
* **J-star.** Every GMPS threshold is existential; the first non-effective constant is
  `C(i,j)` of Prop 4.2 (b4-a-admission section 2). Read as reported.

## 1. The question, made precise

**Start space.** Masses `m_0, m_1, m_2 > 0`, `G = 1`, an exact rational start: rational
positions `q_i` and velocities `v_i` in `R^3`. The repository's 195 starts are such data
(`any_start_map.draw("litmas", n)`, `data/any_start_longer.csv`); all have `E < 0` (a5).
A start is **planar** if the six centred vectors `{q_0, q_1, q_2, v_0, v_1, v_2}` span at
most two dimensions after the centre of mass is removed, else **spatial**.

**GMPS objects.** For planar masses with `m_0 != m_1`, `L_0 in [1/2, 2]`, total angular
momentum `Theta >= Theta*(L_0)`, GMPS build the invariant set `X` of a Poincare map `P^M`,
conjugate to the two-sided shift on `N^Z` times a circle `T` (Thm 1.4). Write
`W^s(X) = union_{m>=0} P^{-m}(X^+)` for the stable set, with `X^+` the forward-invariant
window set (c1-c5). `cl(X)` is the closure in the start space.

**The lemma.**

> Decide whether `X`, `cl(X)` or `W^s(X)` contains an exact rational point of the start
> space; give a terminating exact verdict for each of the 195 starts; and either construct
> a rational point with an exact certificate (deciding whether its symbols are bounded) or
> prove rational exclusion by a dynamical-arithmetic argument.

Two warnings fixed up front, both proved below: membership **cannot** be inferred from a
computable approximation, from positive measure, from Baire category, or from a rational
start merely lying near `X`.

## 2. Per-start verdicts: 165 separated, 30 undecided, 0 admitted

**Theorem 2.1 (rank separation; unconditional).** `X union cl(X) union W^s(X)` is contained
in the planar subset. Hence every spatial start lies in none of the three, for every `Theta*`
and every `L_0`.

*Proof.* `X` is built for the planar problem (GMPS section 1). The planar subset is the
zero set of the `3 x 3` minors of the `6 x 3` matrix of centred data, a closed algebraic
variety, and it is flow-invariant: if all positions lie in a plane `P` and all velocities in
`P`, then every acceleration `sum_j G m_j (q_j - q_i)/|q_j - q_i|^3` lies in `P` (J-planar,
named `planarity_is_flow_invariant`), so the whole orbit stays in `P`. Thus `X` is planar,
`cl(X)` is planar (a closure of a set in a closed set stays in it), and `W^s(X)` is planar
(`P` is defined only on the planar section, so every `P^{-m}(X^+)` is planar). A spatial
start is not planar, so it lies in none of the three. []

The program computes the rank of the six vectors exactly over Q for all 195 starts:
`RANKS` has values 2 or 3 only; `PLANAR` has 30 entries, `SPATIAL` has 165. This is a
certified separation, independent of `Theta*`.

**Theorem 2.2 (zero angular momentum; unconditional).** A start with total angular momentum
`Theta = 0` lies on no `X`, for every `Theta* > 0` (GMPS builds `X` at `Theta >= Theta* >
0`). The program computes `Theta^2 = |sum_i m_i q_i x v_i|^2` exactly; no start of the 195
has `Theta = 0` (checked: `ZERO_ANGULAR_MOMENTUM == []`). So this route separates nothing
here, but it is the one non-planar unconditional exclusion available.

**Theorem 2.3 (the 30 planar starts are undecided from published GMPS).** No terminating
exact test built only from the published GMPS statements decides membership of a planar start
in `X`, `cl(X)` or `W^s(X)`.

*Proof.* A planar start of conserved size `TE` (a5: `TE^2 = 2 |E| Theta^2/(mu^3 M^2)`) lies
on an `X` only if `exists L_0 in [1/2, 2]: L_0 TE >= Theta*(L_0)`. The largest left side
over `L_0 in [1/2, 2]` is `2 TE` (program: `the_largest_gmps_size_over_L0_is_twice_TE`). The
test is monotone in `Theta*` (program: `gmps_regime_test_is_monotone_in_theta_star`): a start
is excluded only when `Theta*(L_0)` exceeds its own size. No numeric `Theta*` is printed;
every threshold on the chain is a "large enough" that must dominate the unnamed constant
family `C(i,j)` of Prop 4.2 (b4-a-admission section 2), so `Theta*(L_0)` is an unknown
function. Separately, the symbol sequence of a rational start is not shown computable: the
forward map `h` is not shown computable (J5, a new hypothesis, c3 and b4-a-admission section
3), so "is `x in X`" cannot be read off a start either. Hence no published-GMPS test
terminates with a verdict on any planar start. []

**Corollary 2.4 (the positive class is empty).** No repository start is *proved* to lie in
`X`, in `W^s(X)`, or outside `cl(X)` with a non-open certificate. So the admitted class is
empty: 165 separated, 30 undecided, 0 admitted. Any statement that a start is "in the GMPS
regime" must be read as "passes some necessary tests", not as membership.

**The 30 planar starts.** They are exactly `[n : RANKS[n] == 2]`, printed by the program.
Their exact angular momenta `Theta^2` are computed and all are positive; their energies are
`< 0` (a5); their GMPS sizes `TE` are the a5 table's. Their verdict is: **undecided**, and
the reason is precise — the non-effective `Theta*` of Theorem 2.3, i.e. residual
`m1-margin-r42`.

## 3. The general rational question: the reduction

Write `Q^18` for the rational starts (masses as parameters; a start is rational if its
positions and velocities are).

**Theorem 3.1 (dichotomy, proved).** For `x in X`, these are equivalent: (i) the forward
symbol sequence of `x` is bounded; (ii) `x` is M1 with a common positive margin. If instead
the symbols are unbounded, no common margin exists.

*Proof.* (ii) `<=` (i): bounded symbols give bounded radii `R_n <= Phi(k) =: Rmax` (J-sym,
named), and the turn sandwich `c B <= u_n R_n <= C B` with `c = 275/686`, `C = 345/343`
(J-margin) gives `u_n >= c B/Rmax > 0` (program:
`bounded_turn_radii_give_a_common_margin`). (ii) `=>` (i): if the radii are unbounded, then
for every `m > 0` a turn has `R_n > C B/m`, so `u_n < m` (program:
`unbounded_turn_radii_defeat_every_margin`); no common margin. This is Claim 2.1 of c3. []

So the rational-membership question for `X` splits, per point, into the M1 branch (bounded
symbols, a margin) and the c1 negative branch (unbounded symbols). Both are realizable over
R (c1-c1; c3 section 5); neither is decided over Q.

**Theorem 3.2 (reduction, proved).** The general question is equivalent to the conjunction
of two statements:

* **(R-exists).** `X ∩ Q^18` is empty or not. *(Open.)*
* **(R-symbols).** For `x in X ∩ Q^18`, its forward symbol sequence is bounded or not.
  *(Open.)*

The remaining work is exactly (R-exists) and, if non-empty, (R-symbols); by Theorem 3.1 the
second decides which branch (M1 or the c1 negative) the rational point falls in. Neither is
decided by the repository. Both are named sorries in the program.

**What Theorem 3.2 needs.** A terminating verdict for a rational start needs (i) a finite
test for `x in X union W^s(X)` and (ii) the arithmetic of the coding map. (i) needs J5
(computable `h`) plus an effective `Theta*`; (ii) is (R-symbols). So (R-exists) and
(R-symbols) are not shortcuts around J5 — they are the same gap.

## 4. Why the natural inferences fail

These are the four forbidden inferences of the task, each refuted.

**4.1 Density of rational starts near X is not membership.** The planar subset has dense
rational starts (r2-g9 Proposition D.3, D.4 in the spatial case; the planar case is not
claimed there, but the repository's 30 planar starts are themselves rational and near the
regime). This says nothing about `X ∩ Q^18`: `X` is homeomorphic to `N^Z x T`, which is
totally disconnected in the `N^Z` factor and one-dimensional, so `X` has empty interior in
the section and is meagre (c3 section 5.2: `M` is meagre in `X`; `X` itself is meagre in the
section). A meagre set can miss every rational point of a dense-rational space, and can
contain many; density does not decide.

**4.2 Positive measure is not an argument.** `X` is a hyperbolic invariant set of a
horseshoe type, of Lebesgue measure zero (GMPS; the standard structure of `X`, read in c3
and a4). A null set can contain all rationals of a countable set and none of an open piece
(r2-g9 Theorem B). So measure decides nothing about rational membership.

**4.3 Approximation is not membership.** The computable starts of c3, `x_e = h(w^e, 0)`,
are limits of nested rational boxes, are in `X`, and are **not rational** (c3 correction 3:
non-periodic symbol sequence). A rational sequence converging to `x in X` gives rational
*approximants*, not a rational point of `X`. This is the exact gap between "computable" and
"rational" that c3 and b4-a-admission isolate.

**4.4 The natural rational periodic points are outside X.** The Lagrange equilateral
relative equilibrium is a periodic orbit of the planar problem; for rational masses and a
rational rotation rate it gives rational starts, with a (periodic, hence bounded) symbol
sequence. It is **not** in `X`: `X` is built for a nearly-parabolic outer body (its Kepler
energy near 0), while in the Lagrange configuration all three mutual distances are constant
and bounded, so the third body's Kepler energy is bounded away from 0 (J-star reading of
GMPS Thm 1.3/1.4). So the cheapest rational periodic candidate fails, and the rational
periodic route to (R-exists) does not go through the classical relative equilibria. (This is
a remark with its join named `planarity_is_flow_invariant`-style reading; nothing load-bearing
rests on it.)

## 5. Why no dynamical-arithmetic exclusion is available

The task suggests "prove rational exclusion by a dynamical-arithmetic argument." No such
argument is known here, and one cannot come from general principles:

* A hyperbolic Cantor set routinely **contains** rationals: `1/4` lies in the middle-thirds
  Cantor set (`1/4 = 0.020202...` in base 3). So "hyperbolic and Cantor-like" is no
  obstruction to a rational point.
* There is no height, congruence or p-adic invariant of the three-body flow known to the
  repo that a rational point of `X` would have to violate. The conserved quantities are the
  energy, the angular momentum vector and the centre of mass; a rational point has rational
  angular momentum and centre of mass, which is consistent with `X`.
* The only unconditional necessary conditions for `X` are planarity (Theorem 2.1) and
  `Theta >= Theta* > 0` (Theorem 2.2), and neither excludes a planar rational point with
  positive angular momentum.

So rational exclusion in this system is genuinely new arithmetic, not a corollary of the
structure, and the repository has none. This is the same wall as r2-g9 (S1, S3) and
c4-t3-s2-l7.

## 6. Sorries, by name

`--sorries` lists exactly these eight, all resting in the assembling theorem:

1. `gmps_theorem_1_4_statement` — GMPS Thm 1.4 (`X ~ N^Z x T`, `m_0 != m_1`); statement
   read, proof not read.
2. `gmps_no_effective_theta_star` — first non-effective constant `C(i,j)` of Prop 4.2.
3. `gmps_uniform_control_U` — join U; sections 5.2, 11 read, not assembled.
4. `gmps_symbol_size_LS` — join LS; no `r_-, r_+` printed.
5. `computable_conjugacy_J5` — new hypothesis; forward `h` not shown computable.
6. `planarity_is_flow_invariant` — the ODE half of Theorem 2.1 (hand step).
7. `rational_point_of_X_exists_or_not` — (R-exists); open both ways.
8. `rational_point_of_X_has_bounded_symbols` — (R-symbols); open.

The five arithmetic lemmas (the two dagger directions, the monotonicity, the `2 TE` bound,
the `TE^2` identity, the zero-angular-momentum exclusion) are checked for every case.

## 7. What this closes, and what still blocks the parent

**Closes.** The per-start half of `m1-margin-r42` for the 165 spatial starts: they are
outside `X`, `cl(X)` and `W^s(X)` unconditionally. The regime arithmetic that makes the 30
planar starts undecided (monotonicity, the `2 TE` bound) is proved.

**Blocks the parent.** The 30 planar starts are undecided, and the general rational question
is open. Closing `m1-margin-r42` needs, in order: (i) the effective `Theta*` (make `C(i,j)`
of Prop 4.2 explicit); (ii) `U` and `LS` from GMPS sections 5, 11, 9.2; (iii) J5; (iv) a
rational-start test, which (i)-(iii) enable; then (R-exists) and (R-symbols). Until then no
rational start is admitted to `X`, and the M1 margin for a rational start is not certifiable
from the GMPS route. `strict_closed = false`.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-01-rational-gmps.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-01-rational-gmps.chem.py
```

Both print, after the exact start line `195 starts: 30 planar (undecided), 165 spatial
(outside X, cl(X), W^s(X) by rank).`:

```
not finished (6 assertions, 15 theorems; resting 9 on sorry, 7 on assumptions)
```

`--sorries` lists the eight steps of section 6. No theorem is false. No float literal
appears. Nothing here modifies `general_theorem.chem.py` or chemlean.

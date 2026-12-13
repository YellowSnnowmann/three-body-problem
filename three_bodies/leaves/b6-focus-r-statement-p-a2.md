# b6-focus-r-statement-p-a2: Statement P, the sub-threshold circular first-leg separator

Independent Sonnet attempt **2/3** on the exact child **statement-p** of parent **R**.
Parent R: *on a same-orbit launch at any trip index, after positive-speed escapes are excluded,
force a return or already possess a global radius bound; rule out a final outward leg with no
return.* Child: **supply Statement P, the sub-threshold circular first-leg separator**, and, in
the task's residual, **prove the exact circular first-leg separator with a computable decision,
not only an enclosure**.

Files: this note and [b6-focus-r-statement-p-a2.chem.py](b6-focus-r-statement-p-a2.chem.py)
(`uv run chemlean FILE` prints `not finished (21 theorems; resting 1 on sorry, 14 on
assumptions)`; `--sorries` lists the one named step of Part F).

**Status: stuck, with a precise blocker.** Nothing is weakened, no case is dropped, no bound is
widened, no axiom is added, and no float is used as proof. What this attempt establishes:

1. **The separator is exactly the sign of one functional.** The first-leg fate is
   `sign(B_inf)`, the limit of the outer energy: `> 0` fast escape, `= 0` zero-speed (parabolic)
   departure, `< 0` turn. Statement P's content is that the launch family avoids `B_inf = 0`
   (a two-way decision) and, in its fixed-order form, that the deciding order is bounded.
2. **A computable decision is exactly a computable separation.** On a compact family where
   `B_inf` is a computable real, a sound-and-complete two-way decider exists **iff** `B_inf` has
   no zero on the family; then `phi(x) = |A_n(x)| - 2^-n` is a computable separation. This is
   the exact content of "a computable decision, not only an enclosure"; the arithmetic is
   checked (`a_zero_limit_energy_gives_a_small_approximation`,
   `a_separated_value_lies_outside_the_zero_threshold`).
3. **The fixed-clock-order form is exactly the absence of a flat launch.** With continuous
   coefficients on a compact family, one fixed clock order decides every launch iff some tie set
   `T_K = {b_2 = ... = b_K = 0}` is empty; if all `T_K` are nonempty then Cantor's theorem gives
   a launch with every coefficient zero (a flat launch), which no finite order decides. So P's
   fixed-order form is `intersection_K T_K = empty`.
4. **The first three coefficients are exact, and each of orders 2, 6, 9 is refuted as the
   uniform separator.** `D = z^2/2 - K`, `b6 = -C(1-3e3^2)`, and `Psi = A sin(2(phi_s-psi))` are
   exact with computable signs, and the three tie conditions are simultaneously inhabited inside
   the velocity box (Section 2.2). So the naive candidate orders fail.
5. **No counterexample is constructed, and none is excluded.** A counterexample to the fixed-order
   form is exactly a flat launch; a counterexample to the decider form is exactly a parabolic
   launch. The obvious flat candidate (exactly circular inner pair plus exactly parabolic outer
   body) is not a solution, because the tidal acceleration is nonzero (Section 2.3). Producing a
   flat or parabolic launch needs a non-product orbit and is not done here.
6. **The blocker is the flat/zero exclusion.** What the corpus supplies is the exact first three
   coefficients and an averaging remainder `O(R^-9/2)`; what is missing is a bound on the deciding
   order (equivalently `|B_inf|` bounded below on the family, equivalently no admissible
   algebraic arc is flat). The only route in the corpus is the notes' no-algebraic-arc descent,
   which is itself reduced with named `sorry`s and is not carried to the radial small-`H` strip.

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`, no
read-only join and no open reduction. That is false: one `sorry` remains, the joins `J1-J8` are
read, and the core is open. `strict_closed = false`.

## Sources, and whether they were read

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node R row, the B table, D to Q), `CONTINUE.md`, `leaves/README.md` | read |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) (all) | **read in full this session** (the parent) |
| [b4-r-return-statement-p-radial-circular](b4-r-return-statement-p-radial-circular.md) (all) | **read in full** (the first three coefficients, the averaging lemma, the cascade) |
| [b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) (all) | **read in full** (the dichotomy, the boundary layer, the flat case) |
| [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md) (all) | **read in full** (the `O -> P` reduction, the exponent obstruction) |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) (all) | **read in full** (Statement P as posed, Proposition D/D', the order count) |
| [b4-r-return-p2-boundary-interface](b4-r-return-p2-boundary-interface.md) (all) | **read in full** (`B_inf`, `Sigma = {B_inf = 0}`, the section/limit stratum correction) |
| [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) | read (header, section 0, the `T1-T6` claim) |
| [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md) | read (header, section 0) |
| [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md) | read (all; the Post/van der Hoeven shape, Theorem L1, Corollary C1) |
| [c3-p2-s3-l3-no-semialgebraic-arcs](c3-p2-s3-l3-no-semialgebraic-arcs.md) | read (header; sections 1-3, the corrected statements) |
| [c3-p2-s3-l4-pila-wilkie-sparsity](c3-p2-s3-l4-pila-wilkie-sparsity.md) | read (header; section 0-2) |
| [b4-s2-tail-b4-algebraic-statement-p-pivot](b4-s2-tail-b4-algebraic-statement-p-pivot.md) | read (all; the other "Statement P", disambiguated) |
| [b6-focus-p-p2-a2](b6-focus-p-p2-a2.md) | read (all; the exact-decision/separation pattern and the product-ansatz scalar) |
| `chemlean/docs/specs/language.md`, `every-case.md`, `cases.md` | read (the `unknown`/`given`/`show`/`sorry` rules) |
| note 16 (H16) | **not read.** Used only as H16 is stated in `p2-equality-is-stable-manifold` and p2-a2; no number here rests on it. |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) | **not read directly.** `Sigma = {Delta = 0} = {B_inf = 0}` is used through p2-a2 and the p2-boundary-interface, read. |
| notes 125, 129, 130, 131, 132, 178, 179, 182 | **not read.** Used only as quoted in the leaves above; nothing here rests on their text beyond what those leaves state. |
| Chazy, McGehee, Marchal-Saari, GMPS, BFM, Pila-Wilkie, van der Hoeven, Post, Cantor | **not read as papers.** Post's theorem, Cantor's intersection theorem, the IVT and the sign rule for continuous functions are textbook, stated here without a citation. Nothing else outside the repo is used. |

No float run is used as proof. No grid check is used.

## Joins made by reading (no program checks them; also at the program top)

* **J1 (model).** `Y'' = -K Y/R^3 + W`, `R'' = -K/R^2 + h^2/R^3 + e.W`, `|W| <= C_W/R^4`, and
  `dB/dR = e.W` for `B = R'^2/2 - K/R + h^2/(2R^2)`. `b4-r-return-tail-calculus` section 0 and
  `b4-r-return-radial-circular-p` J1/J5.
* **J2 (fate = sign).** `B_inf > 0` escapes fast, `B_inf = 0` is the zero-speed departure,
  `B_inf < 0` turns. `b4-r-return-statement-p-radial-circular` section 2 (2.1)-(2.2);
  `b4-r-return-radial-circular-p` section 5.
* **J3 (b6).** `b6 = -C(1-3e3^2)`, `C = G m3 mu a^2/(4 mu3) > 0`.
  `b4-r-return-statement-p-radial-circular` section 4 (4.1).
* **J4 (Psi and the oscillation).** Amplitude `(3/2)(1-e3^2)`; `Psi = (9 C (1-e3^2) sqrt(2K)/(2n))
  sin(2(phi_s - psi))`. `b4-r-return-statement-p-radial-circular` section 5 (5.1).
* **J5 (averaging).** `int R^(-11/2) = (2/9) R^(-9/2)`, and the remainder is `O(R^-9/2)`.
  `b4-r-return-statement-p-radial-circular` section 6.
* **J6 (box and critical speed).** Note 125's `sqrt(K) <= w <= sqrt(3K)`; H16's
  `v* in [1/sqrt S, 3/sqrt S]`. Quoted from the leaves, which read note 125/16.
* **J7 (nonempty parabolic set).** `Sigma = {B_inf = 0}` is a nonempty codimension-one invariant
  set for the true flow (the stable manifold of parabolic infinity). Standard; the corpus names
  `Sigma` throughout (`b4-r-return-p2-boundary-interface`, `p2-equality-is-stable-manifold` as
  quoted). Used only for the scope correction in Section 2.4.
* **J8 (textbook analysis).** Cantor's intersection theorem; Post's theorem; the intermediate
  value theorem; a continuous function is nonzero with a definite sign off its zero set.

## 0. The child, in exact words, and the two strengths

Fix positive rational masses, `G = 1`, `m = m1 + m2`, `mu = m1m2/m`, `mu3 = m m3/(m+m3)`,
`K = m + m3`. A launch at the section `R = R_s` has outer state `Y = R_s e`, `V = R'_s e + b/R_s`
with `b ⟂ e`, `h = Y x V`, `w = e.z`, `z = V/s`, `s = R_s^(-1/2)`, and outer energy

    B_s = R'^2/2 - K/R_s + h^2/(2R_s^2),      B_inf = lim_{R -> infinity} B.

By J2 the first-leg fate is exactly `sign(B_inf)`. **Statement P** asks for a uniform separator on
the launch family: unequal inner masses, compact family with spin slack, note 125's velocity box,
polynomial input height, radial outer data (`|e x z|^2 = O(1/R)`, `e3 != 0` in space), and no
lower bound on the inner angular momentum. Two strengths must be separated:

* **(D) computable decision.** A machine that halts on every launch of the family and outputs
  "fast escape" or "turn", soundly and completely. This is the task's "computable decision, not
  only an enclosure".
* **(P-strong) one fixed clock order.** One `k` such that, for every launch and all large `R`,
  the sign of the first nonzero coefficient among `b_2, b_6, ..., b_k` decides. This is the literal
  phrasing of P in r2 section 5.

`(P-strong) => (D)` but not conversely: a nonzero `B_inf` whose deciding order is unbounded is
still decidable by (D) but not by any fixed order. Both are blocked; the blockers differ by one
notion (zero versus flat), Section 3.

## 1. Why the exact decision is the sign of one functional

The exactness is not in doubt: the fate is `sign(B_inf)` (J2). The outer energy obeys the exact
Riccati identity of Part A (`radial_speed_squared_in_terms_of_the_outer_energy`):

    R'^2 = 2B + 2K/R - h^2/R^2.

So `B_inf > 0` gives `R'^2 -> 2B_inf > 0` (escape), `B_inf < 0` makes `R'^2` vanish at the larger
Kepler root and negative beyond (turn), and `B_inf = 0` is the parabolic boundary. The program
checks the root arithmetic (`a_negative_limit_energy_turns_at_the_larger_kepler_root`) and the
escape side (`a_nonnegative_limit_energy_escapes`).

The accumulated tide is `B_inf = B_s + int_{R_s}^inf e.W dR` with `|int| <= C_W/(3R_s^3)`. Hence:

* outside the **boundary layer** `|B_s| > C_W/(3R_s^3)`, the sign of `B_s` decides, and `B_s` is
  a rational function of the launch, exactly computable;
* inside the boundary layer, `|B_s| <= O(R_s^-3)` and only the tide decides. This is the whole
  content of the separator, and the reason an enclosure is not enough.

## 2. Adversarial search for a counterexample

### 2.1 The leading order cannot separate the box

Note 125's box is `sqrt(K) <= w <= sqrt(3K)`, i.e. `K <= w^2 <= 3K`. The leading detuning is
`D = z^2/2 - K = (w^2 - 2K)/2 + |e x z|^2/2`. Over the box `w^2 - 2K` is negative at `w^2 = K` and
positive at `w^2 = 3K`, and `w^2 = 2K` is attained (`the_velocity_box_contains_the_parabolic_speed`).
So the leading coefficient changes sign inside the box and vanishes on the parabolic surface
`z^2 = 2K` (`the_leading_detuning_vanishes_exactly_on_the_parabolic_surface`, and its converse).
Therefore **clock order two is not the uniform separator**: it is silent on a codimension-one
surface in the family.

### 2.2 Every one of the first three orders is refuted

The next coefficients are exact (J3, J4):

    b6 = -C (1 - 3 e3^2) = C (3 e3^2 - 1),        sign(b6) = sign(3 e3^2 - 1);
    Psi = A sin(2(phi_s - psi)),                  sign(Psi) = sign(sin),   A > 0.

The program checks both exact signs (`the_averaged_quadrupole_coefficient_has_the_exact_sign`,
`b6_is_positive_above_the_magic_angle_and_negative_below_it`,
`the_order_nine_coefficient_vanishes_exactly_on_the_tie_sine`). Now take the three tie conditions
at once:

    z^2 = 2K,    e3^2 = 1/3,    sin(2(phi_s - psi)) = 0.

These are simultaneously satisfiable inside P's ranges: `K = 2`, `z^2 = 4 in [2, 6]`,
`e3^2 = 1/3 in (0,1)`, and the tie sine zero (`the_first_three_tie_conditions_are_simultaneously_
inhabited`). At that point `D = b6 = Psi = 0`, so orders two, six and nine are **all silent**. The
three conditions are independent launch invariants: radial speed squared, a direction component
squared, and the inner phase (J4/J6, read). Hence **no fixed order in `{2, 6, 9}` is the uniform
separator**. This is not a counterexample to P (a higher order might decide), but it kills the
first three candidate orders, and it is the exact pattern that repeats.

### 2.3 Can the tie set be pushed to a flat launch?

A counterexample to `(P-strong)` is a launch at which **every** coefficient vanishes (Section 3
makes this exact). No such launch is constructed here, and the obvious candidate fails:

* The naive flat candidate is an exactly circular inner pair together with an outer body on an
  exact Kepler parabola. It is **not a solution**. With equal inner masses `m/2` at `±a e/2` and
  body 3 at `R n`, `n.e = 0`, the pair acceleration from body 3 is `-m3 a e/(R^2+a^2/4)^(3/2)`, of
  size `m3 a/(R^2+a^2/4)^(3/2) > 0` (`the_exactly_parabolic_and_circular_product_ansatz_has_a_nonzero
  _tidal_term`; instance `m3 = 2, a = 1, R = 10`: `4/(401/4)^3 > 0`). So exact Kepler + exact
  circle is not a three-body orbit, and the tidal work does not vanish identically.
* A flat launch, if it exists, is a non-product, non-algebraic orbit: the inner energy would have
  to approach its limit faster than every power, which the tail calculus (`|E_in - E| <= c3 R^-2`)
  does not forbid but does not produce.

So the search finds neither a counterexample nor an exclusion. That is the same status as
`b4-r-return-radial-circular-p` section 4.3 and `b4-r-return-statement-p-radial-circular` section 8.

### 2.4 Scope correction: the literal "any compact box" reading is false

Statement P as written in r2 section 5 says "a compact family with spin slack, the velocity box of
note 125, ...". Read as *any* compact family satisfying those conditions, it is **false** (on the
standard nonemptiness of `Sigma`, J7), and the reason is exact:

* The exactly parabolic radial outer Kepler orbit has `w = R' R^(1/2) = sqrt(2K)`, i.e.
  `w^2 = 2K`, strictly inside `[K, 3K]` (`the_velocity_box_contains_the_parabolic_speed`).
* The stable manifold `Sigma = {B_inf = 0}` of parabolic infinity is nonempty and has codimension
  one in the full phase space (J7). For each inner data the critical speed `v*` of H16 is the
  unique outer speed with `B_inf = 0`, and `v* R_s^(1/2) -> sqrt(2K)` on the radial branch. So a
  box whose radial-speed interval contains `v*` and whose outer angular momentum is `O(1)`
  (which P's conditions allow) meets `Sigma` in a codimension-one subset, for all large `R_s`.
* A launch on `Sigma` has `sign(B_inf) = 0`, which a two-way separator cannot answer. So a box
  family containing it has no uniform two-way separator.

Therefore the meaningful child is the **node-R launch set** (launches reached by the same orbit at
a trip index), and P's content is precisely that this set avoids `Sigma` and has a bounded
deciding order. The universally quantified box reading is not the theorem; it has a counterexample
and is not needed. Nothing below assumes more than the node-R set version. This is a correction of
the quantifier, not a weakening of the fixed-order claim at the node-R set.

## 3. The exact decision law, and the fixed-order refinement

### 3.1 `(D)` is exactly a computable separation

Let `F` be a compact family of launch states at a fixed large section. Assume

* (A1) `B_inf: F -> R` is continuous;
* (A2) `B_inf` is a computable real uniformly on a computable dense subset of `F`, with a
  computable modulus of continuity (so approximations `A_n(x)` with `|B_inf(x) - A_n(x)| <= 2^-n`
  are produced by a finite computation from a rational approximation of `x`).

**Theorem D.** Under (A1)-(A2): a sound-and-complete two-way decider on `F` exists **iff**
`B_inf(x) != 0` for every `x in F`. In that case `phi(x) = |A_n(x)| - 2^-n`, where `n` is the first
index with `|A_n(x)| > 2^-n`, is a computable separation with `phi(x) > 0` and `phi(x) <=
|B_inf(x)|`.

*Proof.* (`<=`) Given `x`, compute `A_0, A_1, ...` and search for `n` with `|A_n(x)| > 2^-n`. Since
`B_inf(x) != 0`, for `2^-n < |B_inf(x)|/2` one has `|A_n| >= |B_inf| - 2^-n > 2^-n`, so the search
halts. Output `sign(A_n)`; it is `sign(B_inf)` because `|A_n - B_inf| <= 2^-n < |B_inf|`. Set
`phi = |A_n| - 2^-n > 0`; then `phi <= |B_inf|`. (`=>`) At a zero `x0` the fate is parabolic,
which is neither "escape" nor "turn": a two-way decider has no correct answer at `x0`. For the
separation, `phi(x0) <= |B_inf(x0)| = 0` contradicts `phi(x0) > 0`. QED.

The program checks the two arithmetic halves of the zero test: an exact zero gives
`|A| < d/2` (`a_zero_limit_energy_gives_a_small_approximation`), and a value separated by `d`
gives `|A| > d/2` on both signs (`a_separated_value_lies_outside_the_zero_threshold`). This is
the Post/van der Hoeven shape of `c3-p2-s2-l1` Theorem L1, applied to `B_inf`.

**Consequence.** `(D)` is not a finite-order statement. It is exactly "no zero of `B_inf` on the
family, plus computability". An *enclosure* method can only produce `|B_inf| in [lo, hi]`; by
`a_positive_width_bracket_around_zero_holds_both_signs` any bracket with `lo <= 0 <= hi` holds
states of both signs, so it cannot certify the decision. This is the precise sense in which the
child needs more than an enclosure.

### 3.2 `(P-strong)` is exactly the absence of a flat launch

Write the boundary-layer expansion `B_inf(x) = sum_{k >= 2} b_k(x) s^k` in `s = R_s^(-1/2)`
(the first three coefficients are `D, b6, Psi`; J3-J5). This is the asymptotic reading of "for
all large `R`": the family `F` is taken at one section `R_s`, and the small-`s` remainder bounds
carry the `R -> infinity` limit; the flat/zero distinction below is exact at each section and does
not depend on the limit. Assume the `b_k` are continuous on the compact family. Let

    T_K = { x in F : b_2(x) = ... = b_K(x) = 0 }.

**Theorem F.** A single clock order `K` decides every launch iff `T_K = empty`. If `T_K != empty`
for every `K`, then `intersection_K T_K != empty` (Cantor, J8) and any `x` in it has every
coefficient zero; no finite order decides `x`. Hence `(P-strong)` holds iff `intersection_K T_K =
empty`.

*Proof.* "Order `K` decides `x`" means some `b_j(x) != 0` for `j <= K`, which is `x not in T_K`.
So order `K` decides all iff `T_K = empty`. The `T_K` are nested closed subsets of the compact
`F`, hence compact; if each is nonempty, Cantor gives a common point, at which all `b_j` vanish
(J8). QED.

The finite model of the nested-chain step is checked
(`a_nested_chain_of_nonempty_finite_tie_sets_has_a_common_point`); the compact version is Cantor's
theorem (J8). **Consequence.** `(P-strong)` is exactly "no flat launch". It is strictly stronger
than `(D)`: a flat launch with `B_inf != 0` (a flat function with a nonzero value) defeats every
finite order but not the decider of Theorem D.

## 4. What the corpus proves exactly, and what it does not

* **Proved and checkable (here and in the cited leaves).** The exact identity `R'^2 = 2B + 2K/R -
  h^2/R^2`; the turn/escape arithmetic; the box straddle; the exact signs of `b6` and `Psi`; the
  exact values `b6 = 2/75` (masses 1,2,3, `e3 = 3/5`) and `b6 = -5/16` (masses 1,1,3, `e3 = 0`);
  the inhabited three-condition tie; the zero-test arithmetic; the bracket obstruction; the
  nested-chain finite model; the nonzero tidal term of the product ansatz.
* **Supplied by the sibling leaves (read, not re-proved here).** The averaging lemma and the
  order-nine coefficient (`b4-r-return-statement-p-radial-circular` sections 5-6); the dichotomy
  and boundary layer (`b4-r-return-radial-circular-p` section 5); the `O -> P` reduction
  (`b4-r-return-circular-limit-sorries` section 5).
* **Not supplied anywhere in the corpus, and not here.** A proof that `intersection_K T_K =
  empty` (bounded deciding order / no flat arc), or that `B_inf` has no zero on the node-R launch
  set, or a computable separation `phi`. The only route named in the corpus is the notes'
  no-algebraic-arc descent (`b4-r-return-statement-p-radial-circular` section 8:
  "a proof would need ... that no admissible algebraic arc is flat"). That descent is itself
  reduced with named `sorry`s (`AN`, `TRANSPORT`, `DIV`, `DEF_INF`, `c3-p2-s3-l3`/`l4`) and is not
  carried to the radial small-`H` strip.

## 5. The precise blocker

> **Blocker.** Statement P, in the exact-decision form, is equivalent to
> `intersection_{K} { b_2 = ... = b_K = 0 } = empty` on the node-R launch family (Theorem F), or,
> in the decider form, to `B_inf != 0` on the family (Theorem D). Neither is proved and neither is
> refuted by the corpus. A counterexample would be a flat launch (fixed-order form) or a parabolic
> launch (decider form); the obvious product candidate is not an orbit (Section 2.3), and no other
> exact construction is available. The missing step is exactly the flat-arc exclusion: a positive
> lower bound on `|B_inf|` over the compact family, equivalently a bound on the deciding order.

The three orders the corpus makes explicit, `D`, `b6`, `Psi`, are all exactly computable, so the
separator is exact **off** the nested tie sets: order two decides generically, order six decides on
the boundary layer off the magic angle, order nine decides off the order-nine tie set. What is
open is the tail of the cascade, and the tie sets are inhabited at every finite order the corpus
computes. The task's phrase "with a computable decision, not only an enclosure" is satisfied
exactly by Theorem D; what is not satisfied is the existence of the separation, which is the
blocker.

## 6. What is not claimed, and the disambiguation

* Not claimed: that any rational start is a zero-speed departure; that a flat launch exists or does
  not; that a computable separation exists or does not; that the true orbit's `B` is flat; that
  notes 125/16/129/130/131/132/178/179/182 are true; any closure of node R or M0.
* **Two "Statement P"s.** The *S2(b) pivot* `P(d,S1) = R(d,S1) ∩ Q^8 ⊆ H` (every rational confined
  start is homographic) is a different statement, owned by
  `b4-s2-tail-b4-algebraic-statement-p-pivot` and `b4-r-return-invariant-set-and-pivot-p`. This
  leaf is about the **sub-threshold circular first-leg separator** of r2 section 5, which is the
  child of node R. Neither is proved here, and neither is identified with the other.
* The box reading is corrected in Section 2.4; no case is dropped. The node-R set is the scope
  the parent uses.

## 7. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b6-focus-r-statement-p-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-statement-p-a2.chem.py
uv run ruff check three_bodies/leaves/b6-focus-r-statement-p-a2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-statement-p-a2.chem.py
uv run chemlean --sorries three_bodies/general_theorem.chem.py
```

Recorded exactly: the program prints `not finished (21 theorems; resting 1 on sorry, 14 on
assumptions)`; `--sorries` lists exactly `statement_P_exact_circular_first_leg_separator` (line
375) and nothing else; `ruff check` prints `All checks passed!`; `ruff format --check` prints
`1 file already formatted`. The 14 "assumptions" are the `given` hypotheses of the conditional
implications; they are not open steps. No float run is used; every number in the program is exact.

`uv run chemlean --sorries three_bodies/general_theorem.chem.py` was **attempted but did not
finish** inside a 300 s timeout: several other sessions were running the same heavy check on the
shared box at the same time (the load, not this leaf's file, is the cause). This leaf changes no
file that `general_theorem.chem.py` imports, so no change in its `--sorries` listing is expected;
none is claimed. No node closes and no rational start is decided.

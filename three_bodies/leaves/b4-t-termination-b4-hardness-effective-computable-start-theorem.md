# b4-t-termination-b4-hardness-effective-computable-start-theorem

Node T3, group `t-termination`, residual id **t-termination-r61**. The effective form of
[c2-m1-c3](c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md). On the
Guardia-Martin-Paradela-Seara (GMPS) set `X`, the fixed-pair property `M` is `Sigma_2`-hard on
computable starts, and `Sigma_2`-complete on the promise set, PROVIDED the GMPS construction is
effective (EFF) and turn radii are computable (RCOMP). Program:
[b4-t-termination-b4-hardness-effective-computable-start-theorem.chem.py](b4-t-termination-b4-hardness-effective-computable-start-theorem.chem.py).

## Status

**proved-conditional / reduced.** The recursion theory (the guess counter, its sequence facts, the
reduction, the turn induction) is shown in full by hand (section 3) and machine-checked (Parts A to E
of the program). The dynamics rests on GMPS plus **one new hypothesis, EFF** (section 2), which is
sharper than the source's J5. Nothing here proves EFF; the program's `--sorries` lists seven, all
naming a source or an open step. No rational start is moved (section 6).

Two corrections to the source's J5 (section 2.2): the nested boxes must pin the skew angle `th`, not
only the word `w`; and the diagonal contraction `g(n, n+1) -> 0` is an extra effective estimate that
S1 does not supply (the conjugacy gives a rate only at a fixed symbol bound).

Joins made by reading, and sources (section "Joins" below): GMPS v1 **statement read, proofs NOT
read**; `U`, `LS`, margin-on-compacts **NOT read**; Soare **not opened**. Nothing rests on an unread
source except where a named `sorry` says so.

## Joins made by reading, and sources

No program checks these.

- **S1 (GMPS Theorem 1.4).** Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. For `m0 != m1`:
  a section `Pi`, an `M in N`, and an invariant set `X` of `P^M`, homeomorphic to `N^Z x T`, with
  `P^M` on `X` conjugate to `(w, th) -> (sigma w, th + f(w))`, `f` continuous. **Statement read**
  (fetched text of v1, abstract and section 1.1). **Proof not read.** `T` is a skew circle.
- **S2 (U, uniform control).** On all of `X`, for all `t >= 0`: the pair `{0,1}` is nearest, all gaps
  `>= d0 > 0`, `E < 0`. **Not read.** (Same join as c2-m1-a2's `U` and c5-s2tail-A1's J-G.)
- **S3 (LS, symbol size).** The turn radius `R_n` of the `n`-th excursion obeys
  `Psi(w_n) <= R_n <= Phi(max(w_{n-1}, w_n, w_{n+1}))`, with `Psi(k) -> infinity`, `Phi` finite and
  nondecreasing. **Not read.**
- **S4 (margin on compacts).** If every symbol is `<= K`, the orbit stays in a compact subset of `X`
  on which the margin `u` is continuous and `${}> 0`, so some `e_K > 0` is a common margin.
  **Not read.**
- **S5 (EFF).** Section 2. New; not in GMPS. The one place infinite data enters.
- **S6 (RCOMP).** `R_n(x)` is computable from a name of `x in X` and `n`, uniformly, so `R_n <= K`
  is `Pi_1`. Extends `r2-g9-t3-flow-computable` (which computes `size`, not turn radii); the extra
  step is locating the `n`-th turn. **Not proved here.**
- **S7 (guess-sequence lemma).** Section 3.1. Recursion theory; hand proof here. Soare, *Recursively
  Enumerable Sets and Degrees*, ch. IV, is named for the arithmetic-hierarchy facts and **was not
  opened**; the reduction is proved here, so nothing rests on the book beyond the names.

Repo reads: `LEAF_B.md` (T, T3); `three_bodies/leaves/CORE-c4-t3.md`; `CORE-c2-m1.md`;
`c2-m1-c3` (source), `c2-m1-a2`, `c2-m1-a3`, `r2-g9-t3-hardness-or-collapse`,
`t3-necessary-semidecidability`, `r2-g9-t3-flow-computable`. No float run is used.

## 1. The regime, the property, and Claim 2.1

Fix rational masses `m0 != m1, m2 > 0` in the GMPS regime. Write `x = h(w, th)` for a point of `X`
and `w_n` for the symbol at forward step `n`.

**M(x)** (fixed-pair M1 with a common margin): the same pair is nearest at every time, `NOHIT(d)`
holds for some `d > 0`, and `sup_n R_n(x) < infinity` with one common margin `e > 0`.

**Claim 2.1.** For `x in X`: `M(x)` iff `sup_n w_n < infinity`.

*Proof.* By S2, "same pair" and `NOHIT(d0)` hold on all of `X`, so `M` reduces to the radius and the
margin. (<=) If `w_n <= k` for all `n`, then by S3 and `Phi` nondecreasing `R_n <= Phi(k) =: K`, and
by S4 there is a common margin `e_k > 0`: `M`. (=>) If `sup w_n = infinity`, then for each `N` some
`n` has `Psi(w_n) >= N` (S3, `Psi -> infinity`), so `R_n >= N`. At a turn `R_n u_n <= B` (the repo
sandwich, [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md)); with `N e > B` this gives `u_n < e`
(program `unbounded_radii_leave_no_common_margin`). So no `e > 0` is a common margin, and
`sup R_n = infinity`: not `M`. The chain `R <= Phi <= K` is `a_small_symbol_gives_a_small_radius`;
the chain `R >= Psi >= N` is `a_large_symbol_gives_a_large_radius`. ∎

The forward orbit sees only `w_n, n >= 0` (the skew angle does not enter S3 or S4). The past symbols
fix the point but not the forward behaviour of `M`; the reduction sets them to `1`.

## 2. The effective conjugacy EFF

### 2.1 The statement

A finite **window** is a word `u` read on `[-m, n]` for integers `m, n >= 0`. Its **max symbol** is
`M(u) = max_k |u_k|` and its **length** is `|u| = m + n + 1`. Let `cyl(u, J) = {w : w|_[-m,n] = u}
x J` for a rational interval `J` of skew angles.

**EFF.** There is a computable family of rational boxes `B_{u,J}` such that

- (matching) `h(cyl(u, J)) = B_{u,J} cap X`;
- (rate) `diam B_{u,J} <= g(|u|, M(u)) + L |J|`, where `g : N x N -> [0, inf)` is computable,
  nonincreasing in its first argument, `g(n, M)` finite for all `n, M`, and `g(n, n+1) -> 0` as
  `n -> inf`; and `L > 0` is a Lipschitz constant for the `th`-dependence.

The program holds EFF as the named `sorry` `effective_nested_box_conjugacy`.

### 2.2 Two corrections to the source's J5

**(a) The `th` factor must be pinned.** The source's J5 asks for boxes `B_u` "cut out by `w` and
`th`" but bounds `diam B_u <= C 2^-|u|` with no `th` term. That is too strong to be about `w` alone:
`h({w} x T)` is a whole circle fibre of `X` (S1, the `T` factor), of positive diameter, so no number
of fixed symbols shrinks `B_u` below the fibre diameter. The box must be cut by `(u, J)` and the
bound must carry the `L |J|` term. This is a reading correction, not a change of what the reduction
needs: the reduction uses `th = 0`, and `J` shrinks computably.

**(b) The diagonal rate is not a consequence of S1.** EFF is strictly stronger than the conjugacy of
S1. For a *fixed* symbol bound `M`, the subshift `{0, ..., M}^Z` is compact, so its cylinders shrink
uniformly, and `g(n, M) -> 0` follows from S1 alone (compactness, continuity, injectivity). The
reduction instead needs the diagonal `g(n, n+1) -> 0`, over words whose max symbol grows with the
length (the counter's symbols do grow: `w^e_n = 1 + c(e,n) <= n + 1`). The `n+1`-bounded words are
not contained in any one fixed `M`-subshift, so no compactness argument applies, and S1 gives only a
pointwise modulus, not the diagonal one. The diagonal rate is exactly the effective content of the
GMPS hyperbolic estimate (cone field / uniform expansion on the section), which the paper states only
existentially. So EFF is the right hypothesis, and it is genuinely new.

### 2.3 EFF makes the computable starts

**Lemma 2.2.** Under EFF, the map `e -> x_e = h(w^e, 0)` is computable into `X`, uniformly in `e`,
for every computable symbol sequence `w^e` with `w^e_n <= n + 1`.

*Proof.* Given `k`, search for a window length `n` with `g(n, n+1) + L |J| < 2^-k`, where `J` is a
rational interval around `0` of width `|J|` small. The window `u = w^e|_[-m,n]` is computable from
`w^e` (the past is `1`). By EFF (matching), `h(w^e, 0) in h(cyl(u, J)) = B_{u,J} cap X`; by the rate,
`diam B_{u,J} < 2^-k`. Output the centre of `B_{u,J}`, computable by EFF. The search halts because
`g(n, n+1) -> 0` and `|J|` can be made small. Uniform in `e` because `w^e` is computable uniformly
and EFF's `g` is one computable function. ∎

This is the step the source's J5 was for. It is the only use of EFF below.

## 3. The guess counter

### 3.1 Lemma (guess counter)

Let `A` be `Sigma_2`: `e in A` iff `exists a forall b P(e, a, b)` with `P` decidable (S7; Soare).
For `s >= 0` let

    a_s(e) = the least a <= s with P(e, a, b) for every b <= s,   else the sentinel  s + 1,

and let `c(e, s)` be the number of `t in 1..s` with `a_t(e) != a_{t-1}(e)`. Then

(a) `c(e, s)` is computable from `(e, s)`, nondecreasing in `s`, and `c(e, s+1) - c(e, s)` is `0` or
    `1`;
(b) if `e in A` then `c(e, .)` is bounded;
(c) if `e not in A` then `c(e, s) -> infinity`.

*Proof.* (a) `a_s` is a finite search: at most `(s+1)^2` evaluations of `P`. The count adds `0` or `1`
per stage by definition. (b) Let `a*` be the least witness: `P(e, a*, b)` for all `b`, and for each
`a < a*` some `b_a` with `P(e, a, b_a)` false. Let `s0 = max(a*, max_{a < a*} b_a)`. For `s >= s0`,
`a* <= s` passes every `b <= s`, and every `a < a*` fails at `b_a <= s`, so `a_s = a*`. Hence `a_s`
changes only at stages `t <= s0`, and `c(e, s) <= s0`. (c) Suppose `e not in A` and `c` bounded. A
nondecreasing integer sequence with steps at most `1` that is bounded is constant from some stage, so
`a_s = a'` for all `s >= s1`. The sentinel `s + 1` takes each value at most once, so `a'` is not the
sentinel for any `s >= max(s1, a')`; then `a' <= s` passes every `b <= s`, and `s` is arbitrary, so
`P(e, a', b)` for all `b` and `e in A`, contradiction. So `c` is unbounded, and nondecreasing, hence
`c -> infinity`. ∎

The sequence-level facts of (a) and the "bounded iff stops" content are machine-checked: the program
proves `the_counter_steps_by_zero_or_one` (a count gaining `d in {0,1}` is `<=` the stage),
`once_the_count_stops_it_stays_bounded`, and reproduces the models exactly (`counter = 0` bounded,
`counter = s` unbounded). The quantifier over `P` is `S7` (`guess_sequence_lemma`); chemlean cannot
state it, so it stays a named `sorry` with the hand proof above. This is the whole recursion-theoretic
content; the program's Part C is the audit of it.

### 3.2 The symbol sequence

`w^e_n = 1 + c(e, n)` for `n >= 0`, and `w^e_n = 1` for `n < 0`. It is computable, positive, and
nondecreasing for `n >= 0`, unbounded iff `e not in A`. Checked:
`the_counter_symbol_is_at_least_the_count`, `the_counter_symbol_is_bounded_by_the_final_count`; and
`w^e_n <= n + 1` because `c(e, n) <= n` (one change per stage).

## 4. Turn radii, the upper bound, hardness and completeness

### 4.1 Turn radii (RCOMP)

`R_n(x)` is computable from a name of `x in X` and `n` (S6), extending
[r2-g9-t3-flow-computable](r2-g9-t3-flow-computable.md). That leaf computes `size(x,t)`, the largest
pair distance, from a name of `x` and a rational `t`; the extra step is that a *turn* is a place where
`R' = 0, R'' < 0` for the far body beyond `S1`, and the `n`-th such place is located by a search that
halts on `X`. So `R_n <= K` is `Pi_1` in the name, uniformly.

### 4.2 Upper bound

**Theorem 4.1.** `M` is `Sigma_2` relative to `X`.

*Proof.* `M(x)` iff `exists K forall n (R_n(x) <= K)` (Claim 2.1 with the sandwich: `sup R_n < inf`
iff a common margin exists, and the two are the same statement). By RCOMP, `R_n(x) <= K` is `Pi_1` in
a name of `x`, so `M` is `exists K` over `Pi_1`: `Sigma_2`. ∎ (Needs RCOMP. Hardness does not.)

### 4.3 Hardness

**Theorem 4.2.** Under S1 to S5, for every `Sigma_2` set `A` there is a total computable `g` and,
uniformly in `e`, computable starts `x_e = h(w^e, 0) in X` with

    e in A   iff   M(x_e).

*Proof.* Take `A in Sigma_2` and `P` as in 3.1. By Lemma 2.2 (EFF), `x_e` is computable uniformly in
`e`, and `x_e in X` by S1. If `e in A`, the symbols are bounded (3.1b, 3.2), so `M(x_e)` by Claim
2.1(<=). If `e not in A`, `w^e_n -> infinity` (3.1c, 3.2), so `sup w_n = infinity` and `not M(x_e)`
by Claim 2.1(=>). ∎

Taking `A` undecidable (e.g. `A = {e : W_e finite}`, `Sigma_2`-complete), a decision procedure for
`M` on computable inputs would decide `A`; so `M` is `Sigma_2`-hard on computable starts and no
algorithm decides it. The finite model `the_reduction_model_is_correct` and
`a_decision_method_for_M_would_decide_A` check the reduction logic with `A = {even e}`.

### 4.4 Completeness on the promise set

The reads of the reduction are the names `x_e` produced by `g`; call that set the promise. It is
decidable by construction (the name is produced with `e`). On it, `M` is `Sigma_2` (Theorem 4.1) and
`Sigma_2`-hard (Theorem 4.2), hence `Sigma_2`-complete. Completeness needs RCOMP; hardness does not.

## 5. What remains infinite-data, and the rational-start interface

EFF (S5) is the **only** place infinite data enters: the conjugacy `h` is a function on `N^Z x T`, and
the reduction reads a name of `h(w^e, 0)`. Once EFF holds, the reduction is finite (the counter is
computable, the boxes are computable). The lemma's own request — "replace its infinite oracle tape by
finite rational program data" — is exactly the step from EFF to a *rational* start, and it is blocked:

1. **No rational point of `X` is known.** `X` is a Cantor-type set (S1, S4); whether it, or its
   stable set, contains a rational start is open. This is series C3 = `H0(M_c)` of
   [CORE-c4-t3.md](CORE-c4-t3.md) and [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md).
2. **A rational start is finite data, and the reduction's witness bit is not in finite data.** If a
   rational point existed and had eventually periodic symbols, `M` would hold (a periodic symbol
   sequence is bounded); if it had unbounded symbols, `M` fails, and reading that off finite data
   would put a universal machine inside the flow. That is UM of
   [r2-g9-t3-hardness-or-collapse](r2-g9-t3-hardness-or-collapse.md), which no read source supplies.
3. **The computable-start hardness does not transfer.** The source's Consequence A ([c2-m1-c3]
   section 5.2) shows `M` is discontinuous everywhere on `X`, so no procedure reading finitely many
   digits decides `M` at a point of `X`; and the argument uses finitely many digits, so it does not
   apply to a rational input given by exact data. The rational-start analogue is the open leaf above.

So this lemma turns a conditional program-input theorem into a **sound foundation**: given EFF and
RCOMP the hardness and completeness are rigorous, and EFF is the single named gap. It does **not**
reach rational starts, and it does not by itself refute or prove T3.

## 6. Corrections, and what this does to node T3

1. **J5 -> EFF.** The boxes pin `(u, J)`, not `u`; and the diagonal rate is not implied by the
   conjugacy. This is the honest form of the source's J5.
2. **Completeness is promise-relative.** The source already says this; here it is Theorem 4.1+4.2 and
   needs RCOMP, while hardness does not.
3. **No rational start moved.** The `x_e` are computable, in `X`, and not rational (their symbols are
   computable but not eventually periodic in general). This is the same open question as the source's
   section 6, and as CORE-c4-t3's `H0(M_c)`.

Node T3 stays **open**. This leaf supplies the effective reduction (conditional on EFF) as the sound
basis for any later hardness claim, and names EFF as the exact interface to the GMPS proof.

## 7. Checks

Run in `worktrees/leaf-b-leaves`:

    uv run chemlean three_bodies/leaves/b4-t-termination-b4-hardness-effective-computable-start-theorem.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-t-termination-b4-hardness-effective-computable-start-theorem.chem.py

Both exit `0`. The first reports `not finished (7 assertions, 21 theorems; resting 8 on sorry, 11 on
assumptions)`. `--sorries` lists exactly seven, each naming a source or an open step, all waiting on
the assembly theorem `fixed_pair_m1_is_sigma2_hard_on_computable_starts`:

- S1 `gmps_theorem_1_4_skew_shift` (statement read only),
- S2 `gmps_uniform_control` (not read),
- S3 `gmps_symbol_size` (not read),
- S4 `margin_on_symbol_compacts` (not read),
- S5 `effective_nested_box_conjugacy` (new; EFF; not in GMPS),
- S6 `turn_radii_computable` (extends flow-computable),
- S7 `guess_sequence_lemma` (hand proof, section 3.1).

No float is used. `ruff` and `pytest` and `--sorries` on `general_theorem.chem.py` are the final
judge's; this leaf adds one program and edits nothing else.

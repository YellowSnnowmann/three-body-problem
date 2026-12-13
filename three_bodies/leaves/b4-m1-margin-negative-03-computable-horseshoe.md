# b4-m1-margin-negative-03: effective boxes for the GMPS horseshoe, turn location, and the fixed-start boundary

Node M1 outside H, residual **m1-margin-r17** (J5 computability, from `B-NONH-AUDIT.md` section 6,
rows r10-r17). Serves hard cores c1 (`CORE-c1-drift.md`) and c2 (`CORE-c2-m1.md`). Builds on, and
sharpens, `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts`.

Program: [the checks](b4-m1-margin-negative-03-computable-horseshoe.chem.py)
(`--sorries` lists 8; 26 theorems; exact arithmetic over unknowns, no float).

**Status: proved-conditional.** The effectivisation of the forward conjugacy from a weak effective-box
hypothesis (Lemma A, section 3) and the reduction of turn location to a flow plus a non-degeneracy
join (Lemma B, section 4) are shown by hand; the arithmetic is checked. Hardness and the promise upper
bound (section 5) are conditional on J1-J4, EFF and J6. Two claims are **decided negatively**: a single
fixed start is trivially decidable, so M is not Sigma_2-hard there (section 6); and the unconditional
topological statement survives with no computability (section 2). If EFF or J6 fails, the first
noncomputable constant is named and Sigma_2-completeness is withdrawn (section 7).

This file attacks the task's lemma, not an easier neighbour. The new content over `c2-m1-c3` is: (i)
`c2-m1-c3` **posits** J5; this file proves that the **weak** form of J5 (a two-argument diameter, not
symbol-uniform contraction) follows from an effective-box hypothesis, and that the weak form is exactly
what the counter arithmetic needs; (ii) J6 is reduced to two named joins and shown to be the sole place
the upper bound uses computability; (iii) the "one fixed rational family" question is decided; (iv) the
first noncomputable constant is identified.

## Sources, with read/quoted status

| Source | Status |
| --- | --- |
| `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.md` and its `.chem.py` | read in full. Its J1-J7, its Claim 2.1, its guess counter (section 3), its Sigma_2 shape (section 5). |
| `r2-g9-t3-flow-computable.md` (Theorems S, A, 2'; its J1-J9) | read in full. The flow-computable result, itself proved-conditional on six textbook sorries. |
| `c2-m1-a4-no-open-certificate-near-the-horseshoe.md` | read in full. Its J-top, J-sym, J-G, J-S, and the homeomorphism onto the subspace. |
| `b4-m1-margin-local-01-turn-calculus.md` | read in full. The turn formula, the sandwich, `flow_is_c1_in_its_start`. |
| `CORE-c2-m1.md`, `B-NONH-AUDIT.md` section 6, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | read. |
| GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara), Thm 1.4 and the symbol paragraph | **quoted, not read by me.** Taken as read from `c2-m1-a4` sections 2 and "Sources", which read the v1 text. Nothing rests on the wording beyond J1 and J3 below. |
| Soare, *Recursively Enumerable Sets and Degrees*, ch. IV | named only. **Not opened.** The three hierarchy facts used (a Sigma_2 predicate is exists-forall of a decidable matrix; bounded quantifiers keep the class) are standard and are re-stated, not leaned on. |

Joins made by reading, which no program checks (each is a named `sorry` in the program):

* **J1.** GMPS Thm 1.4: `X ~ N^Z x T` and `P^M` on `X` is conjugate to `(w, th) -> (sigma w, th + f(w))`.
* **J2.** Uniform control on `X`: pair `{0,1}` nearest, gaps `>= d0 > 0`, `E < 0`, all `t >= 0`.
* **J3.** Symbol size: `Psi(w_n) <= R_n <= Phi(max symbols near n)`, `Psi -> infinity`, `Phi` finite nondecreasing.
* **J4.** Margin on symbol compacts: bounded symbols give a compact orbit closure with a common margin `e_K > 0`.
* **EFF.** The effective-box hypothesis of section 3 (weak two-argument diameter `g`).
* **flow.** `r2-g9-t3-flow-computable`: the flow of `P^M` is computable on `X`, uniformly.
* **J6.** The turns of `X` are uniformly non-degenerate, so the turn-time map is computable (section 4).
* **open-r.** The rational-points question `r2-g9-t3-rational-points-on-thin-sets` (section 6).

A float run is a guess and not a proof. No float is used; the program is exact rational arithmetic.

## 1. Setting

Fixed rational masses `m0 != m1`, `m2 > 0`. Write `x = h(w, th)`, `w_n` the forward symbol at step
`n`. `M(x)`: the same pair is nearest at every turn, `NOHIT(d)` for some `d > 0`, `sup_n R_n(x) < infinity`,
with one common margin `e > 0` for all trips. By `c2-m1-c3` Claim 2.1 (using J2-J4):

    M(x)   iff   sup_n w_n < infinity.                                              (2.1)

The **counter** (from `c2-m1-c3` section 3): for a Sigma_2 set `A` with decidable matrix `P`,
`a_s(e)` is the least `a <= s` with `P(e,a,b)` for all `b <= s` (else `s+1`), `c(e,s)` counts the
changes of `a` up to `s`, and `w^e_n = 1 + c(e,n)` for `n >= 0`, `= 1` for `n < 0`. It is computable
uniformly in `e`, nondecreasing in `n`, bounded iff `e in A`, and `-> infinity` iff `e not in A`. The
step fact used below:

**Fact 1.1.** `c(e,n)` is nondecreasing with steps in `{0,1}` and `c(e,n) <= n`, so `w^e_n <= n + 1`
and the largest of the first `n` symbols `w^e_0, ..., w^e_{n-1}` is at most `n`.
Program: `the_counter_symbol_is_at_most_one_more_than_its_index`,
`the_largest_of_the_first_n_symbols_is_at_most_n`, and the model check
`the_model_symbol_stays_below_the_index`.

The last clause is the crux of the whole effectivisation: on a counter start the symbol is bounded by
its own index, so a diameter bound that shrinks only **along the diagonal** `g(n, n+1) -> 0` is
enough. No symbol-uniform contraction is needed.

## 2. Part A: the unconditional topological core

This part uses no computability, no EFF, no J6. It is the statement that survives if the effectivisation
fails.

**Theorem A.** Under J1-J4, `h` carries `M` to `{w : sup_n w_n < infinity} x T`. In `X ~ N^Z x T`:

1. `M` is **meagre**: `M = union_{K >= 0} C_K`, `C_K = {w : w_n <= K for all n >= 0}`, a countable
   union of closed sets each with empty interior.
2. `M` is **dense**; its complement is a **dense G_delta**. So `M` is codense.

*Proof.* By (2.1) `M` corresponds to bounded forward symbols. (1) `C_K` is closed (a countable
intersection of closed coordinate conditions). It has empty interior: a nonempty basic open set of
`N^Z` fixes finitely many coordinates, leaving a coordinate `n` free; set `w_n = K+1` to leave `C_K`.
So `C_K` is nowhere dense, and `M` is a countable union of nowhere dense sets. (2) A basic open set
contains a bounded-forward point (set the free forward coordinates to `1`) and an unbounded-forward
point (set a free forward coordinate large); the two are dense. The complement of `M` is
`intersection_K (N^Z \ C_K)`, a countable intersection of open dense sets, hence dense `G_delta`. ∎
Program: `the_topological_form_of_m1_needs_no_computability` (combines J1-J4).

**Consequence A.** For any finite-precision test, every cylinder of `N^Z x T` holds points of `M` and
points of its complement. On **computable** inputs the failure is not an accident of the reduction: `M`
is discontinuous everywhere on `X`, and no open set in the section meets `X` in a subset of `M`. This
matches `c2-m1-a4` from the certificate side. It needs only J1-J4.

**Correction to `c2-m1-c3` section 5.2.** That file says the topological form "uses only J1 and J3".
The set identity (2.1) needs J2 and J4 as well (J4 for the margin on a bounded-symbol compact, J2 for
the fixed pair and gap floor). The topological conclusion uses J1-J4; it does not use J5 or J6, which
is the point there and is unchanged.

## 3. Part B: the effective-box hypothesis, and EFF implies J5

`c2-m1-c3` **posits** J5 (a computable forward conjugacy) as a new hypothesis and warns that a
symbol-uniform contraction `diam B_u <= C 2^{-|u|}` is strong. Here is the precise weak form, and the
proof that it is enough.

**Definition (box family).** A **box family** for `h` is a computable map `u |-> B_u` from finite words
over `N` to rational boxes (products of rational intervals) in the phase space such that

* (nested) `B_u subset B_v` whenever `u` extends `v`;
* (codes) fixing the past symbols to `1`, `h(w, 0) in B_{u_n}` for every `w` and every `n`, where
  `u_n = (w_0, ..., w_{n-1})`;
* (limit) the closures shrink to the point: `intersection_n cl(B_{u_n}) = {h(w,0)}`.

**Definition (EFF).** There is a **computable** `g : N x N -> Q_{>0}`, nonincreasing in the first
argument, nondecreasing in the second, such that the diagonal threshold `T_g(k) = min{n : g(n, n+1) <= 2^{-k}}`
is computable and `T_g(k) -> infinity`, and a box family with

    diam B_u  <=  g(|u|, max symbol in u)   for every nonempty u.                    (EFF)

The **strong** form is `diam B_u <= C 2^{-|u|}` (a one-argument bound, uniform in the symbols); it
would give EFF with `g(n,m) = C 2^{-n}`. EFF is strictly weaker as a hypothesis: a `g` can satisfy the
diagonal limit while failing at a fixed symbol, and the program exhibits one
(`the_model_strong_form_fails_at_a_fixed_symbol`: `g(n,1) = 2^{-n} + 1/2` does not tend to `0`). So
requiring the strong form would be requiring more than the proof uses.

**Lemma A (EFF implies J5, weak form).** Under EFF the map `e |-> x_e = h(w^e, 0)` is computable
uniformly in `e`. That is, J5 holds in the form the recursion argument needs.

*Proof.* Fix `e` and a precision `q = 2^{-k}`. Compute `n_k = T_g(k) + 1`. Compute the word
`u = (w^e_0, ..., w^e_{n_k-1})`; the counter `c` is computable uniformly in `e`, so this is a finite
computation. By Fact 1.1, `max u <= n_k`. By EFF and the monotonicities of `g`,
`diam B_u <= g(n_k, max u) <= g(n_k, n_k + 1) <= g(T_g(k), T_g(k)+1) <= 2^{-k}` (using
`n_k >= T_g(k)`, `g` nonincreasing in the first argument, nondecreasing in the second). Output any
rational point `r` of `B_u`, which is computable from the box data and `u`. By (codes) `x_e in B_u`,
so `|r - x_e| <= diam B_u <= q`. The construction reads `e` only through the computable counter, so it
is uniform in `e`. ∎
Program: `effective_boxes_give_a_computable_forward_conjugacy` (parts 1-2 plus EFF).

**Remark.** The proof uses exactly one property of the counter beyond computability: `max u <= |u|`,
i.e. the symbols grow by at most one per step. If a start had symbols growing by two per step one would
need `g(n, 2n) -> 0`; the counter's unit steps are what make the diagonal `g(n, n+1)` sufficient. This
is the precise sense in which the task's "tending to zero along the counter sequences" is the right
hypothesis.

## 4. Part C: J6, computable location of turns

J5 gives the forward map; it does **not** give J6. `R_n(x)` for an arbitrary `x in X` must be read from
the actual orbit, not from symbols (reading symbols from `x` is the computable inverse, which
`c2-m1-c3` Correction 1 says is not assumed and is stronger). So J6 needs a flow-based turn location.

**Lemma B (J6 from flow plus non-degeneracy).** Assume (flow) the flow of `P^M` is computable on `X`
(`r2-g9-t3-flow-computable`), and (nondegen-J6) the n-th turn time `t_n(x)` is computable from `(x,n)`
uniformly, equivalently the apocentres `R' = 0` of the far body are simple with a computable isolation
modulus on `X`. Then `R_n(x)` is computable from `(x, n)` uniformly.

*Proof.* On `X`, `R` is the far-body distance; it is `C^1` in `t` with `|R'|` bounded by the speed
bound `V_0` of the flow on the relevant compact time interval (from `flow`, and the energy bound), so
`R` is Lipschitz with computable constant `L = V_0`: `|R(t) - R(t')| <= L |t - t'|`
(`a_lipschitz_radius_and_a_close_time_give_a_close_radius`). Given `(x, n)` and precision `q`:
compute `t'` rational with `|t' - t_n(x)| <= q/L` (from (nondegen-J6)), then compute `R(t', x)`
(from (flow)) and output it. Then `|R(t', x) - R_n(x)| = |R(t', x) - R(t_n(x), x)| <= L |t' - t_n(x)| <= q`.
∎

**Why (nondegen-J6) is a join, and where uniformity bites.** The turn times are the zeros of `R'`,
which is computable. A simple zero of a computable function is computable once an interval containing
exactly that zero is in hand. On a compact set the isolation modulus (a lower bound on `|R''|` at the
turn, which separates the zeros) is computable; on `X`, which is **not compact** (symbols range over
all of `N`), a bound on `|R''|` uniform over all symbol classes is what (nondegen-J6) asserts. The
program's `a_second_derivative_floor_separates_two_turns` is the arithmetic such a floor gives (a run
with `|R''| >= c > 0` cannot carry two distinct turns); the uniform floor itself is the join
`turns_are_uniformly_non_degenerate_on_X`.

**Corollary C.** J6 holds iff (flow) and (nondegen-J6) hold. (⇒ is immediate; ⇐ is Lemma B.)

**Where each hypothesis is used.** J5 (from EFF) is used **only** for hardness (Lemma A supplies the
computable starts). J6 is used **only** for the upper bound (section 5.1). Neither is used for the
topological core (section 2).

## 5. Part D: Sigma_2-hardness and the promise-class upper bound

**5.1 Upper bound.** `M(x)` iff `exists K ( forall n : R_n(x) <= K ) and the J2-J4 margin conditions`.
For `x on X` with J6, `R_n(x) <= K` is a `Pi_1` predicate in a name of `x`: by Lemma B,
`R_n(x) <= K` iff `forall k` the `k`-approximation is at most `K + 2^{-k}`. A `Sigma_2` predicate is
exists-then-forall (J7, standard), so `M` is `Sigma_2` on `X`. Program: `m1_is_sigma2_on_the_promise_class`.

**5.2 Hardness.** Let `A` be `Sigma_2` with decidable matrix `P`, counter as in section 1, and
`x_e = h(w^e, 0)`, computable uniformly in `e` by Lemma A. By (2.1) and Fact 1.1:

* `e in A`: the symbols are bounded, so `M(x_e)`.
* `e not in A`: `w^e_n -> infinity`, so `sup w_n = infinity` and not `M(x_e)`.

So `e in A iff M(x_e)`. The reduction is computable and total. Hence `M`, as a promise problem on the
class `{x_e : e in N}`, is `Sigma_2`-**hard**; with 5.1 it is `Sigma_2`-**complete** on that promise
class. Program: `fixed_pair_m1_is_sigma2_hard_on_computable_starts`.

**Correction to the statement as given.** "Sigma_2-complete" is a promise statement: the starts `x_e`
are computable by construction, so the reduction lands in a set of names that is decidable by
construction. Membership in `Sigma_2` for all computable names is **not** claimed (the names of
computable points form a `Pi_2` set), only on the promise class. This is `c2-m1-c3` Correction 2,
restated. The improvement here is that the hardness rests on **EFF** (the weak effective boxes), not on
the posited strong J5.

## 6. Part E: the fixed rational family. Decision

The task asks to decide, separately, whether hardness holds at one fixed nontrivial rational input
family. Two cases.

**6.1 A single fixed start is decidable, hence not hard.** For one fixed start `x0`, the predicate
`x |-> M(x)` restricted to `{x0}` is the constant `M(x0)`: a total computable function (it returns a
fixed bit). So `M` is decidable at `x0` in the only sense that matters, and cannot be `Sigma_2`-hard
there (hardness needs an effective reduction from a `Sigma_2`-complete set, i.e. infinitely many
independent instances). Program: `a_single_fixed_start_has_a_decidable_fate`.

**6.2 A fixed rational family: `Sigma_2` at most; hardness is the rational-points question.** Let `F`
be a fixed computable family of **rational** starts. By 5.1, on `X cap F` the predicate `M` is
`Sigma_2`; off `X` no upper bound is established here (J6 is proved only on `X`). For
`Sigma_2`-hardness one needs a computable surjection `e |-> x'_e in F` with `M(x'_e) iff e in A` for a
`Sigma_2`-complete `A`. The natural reduction is the counter one of 5.2, which needs `x'_e = h(w^e, 0)`
**rational**. By `c2-m1-c3` Correction 3 the `x_e` are points of a Cantor-type set with a computable
non-periodic symbol sequence; they are not rational, and no rational start is shown to lie in `X` or in
`W^s(X)`. So:

* If no rational start lies in the GMPS regime `X union W^s(X)`, then every `x'_e` is outside the
  regime, the counter reduction does not exist, and no reduction is available: **`M` is not shown to be
  `Sigma_2`-hard on the rational starts**, and the hardness is a statement about the computable
  **transcendental (Cantor) starts** alone.
* If some rational start lies in the regime with an unbounded itinerary, the question of how rich the
  rational itineraries are remains.

Either way this is exactly the open question
[r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md) (its S1, S3). Program:
`rational_starts_of_the_gmps_regime`. **Decision:** hardness does **not** hold at a single fixed start
(6.1); at a fixed rational family it is **not established** and is equivalent to effective rational
membership in the GMPS regime (6.2); it is not a consequence of EFF and J6.

This is consistent with `c2-m1-c3` Correction 3 and with `c2-m1-a5` ("every GMPS threshold is
existential; the regime test decides no exact start"): the hardness is not a rational statement.

## 7. Part F: if EFF or J6 fails, the first noncomputable constant

If the effective boxes (EFF) or J6 fail, only Part A survives, and one should say where the
noncomputability first enters.

**If EFF fails.** The boxes `B_u` are the honest, topological ones from GMPS's construction: the
isolating block and the **invariant cone field** of `P^M` on the (non-uniformly-hyperbolic-seeming,
symbol-unbounded) set `X`. The diameter bound `diam B_u <= g(|u|, max symbol)` is governed by the
**uniform expansion rate** of the return map along the unstable cone, equivalently the **opening angle**
of the cone field. GMPS obtain that angle by a continuity/compactness argument ("there is `eps_0 > 0`
such that for `|eps| < eps_0` the cone field is invariant"), which produces existence with no effective
modulus. So the **first noncomputable constant is the GMPS cone-field threshold** `eps_0` (equivalently
`lambda_min`, the uniform expansion on the cone): it is defined as a supremum over a family for which no
minimising sequence is shown computable. Name: `gmps_cone_field_threshold`.

**If J6 fails.** The first noncomputable constant is the **uniform turn non-degeneracy constant**
`c = inf_X |R''(t_n)|` at apocentres: an infimum over the non-compact `X`, with no effective modulus
over symbol classes. Name: `turn_nondegeneracy_constant`.

**Withdrawal.** If either fails, `Sigma_2`-**completeness is withdrawn**; with it go 5.1 and 5.2. What
remains, unconditionally (J1-J4 only), is Part A: on `X`, `M` is meagre, dense and codense, and
discontinuous everywhere; no finite reading of a start decides it; every open set meeting `X` contains
starts of `M` and of its complement. This is the "proved meagre/dense topological statement" the task
names.

## 8. What is shown, and what is not

**Shown by hand, arithmetic in the program:** Fact 1.1 (the counter stays below its index); Lemma A
(EFF implies the weak J5); Lemma B and Corollary C (J6 from flow plus non-degeneracy); the reduction
5.2; the topological core A; the single-start decision 6.1; the fixed-family reduction 6.2.

**Named sorries (from the program, 8):** J1 `gmps_theorem_1_4_skew_shift`; J2 `gmps_uniform_control`;
J3 `gmps_symbol_size`; J4 `margin_on_symbol_compacts`; EFF `effective_gmps_boxes`; `flow_computable_on_X`;
J6 `turns_are_uniformly_non_degenerate_on_X`; `rational_starts_of_the_gmps_regime`.

**Not shown, open elsewhere:**

* EFF itself: an effective rerun of the GMPS construction (the cone-field constant `eps_0`). This is the
  real gap; everything computational rests on it. Marked, not proved.
* J6 uniformity over symbol classes (the non-compactness of `X`). On each compact symbol class it holds;
  uniformly over `X` it is the join.
* Any rational start in the regime (section 6.2); the equal-inner-mass case `m0 = m1`, which GMPS
  excludes (J1 needs `m0 != m1`).
* The topological core uses J2-J4, which are read joins, not proofs.

**No step is proved by float.** The program is exact rational arithmetic. The counter models are finite
runs and are evidence for the hand proof, not the proof.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-03-computable-horseshoe.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-03-computable-horseshoe.chem.py
```

Both report: `not finished (26 theorems; resting 13 on sorry, 11 on assumptions)`. `--sorries` lists the
8 named sorries of section 8. Nothing here modifies `general_theorem.chem.py`, another leaf, or
chemlean. No float literal appears.

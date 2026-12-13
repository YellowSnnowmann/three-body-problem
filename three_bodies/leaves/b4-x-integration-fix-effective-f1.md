# b4-x-integration-fix-effective-f1: an exact decision procedure for node F1/A

Group **x-integration**, coverage-completion pass. This leaf turns node **F1/A** ("exact sign
and finite tracking" / "verify the initial state") into a genuinely exact decidable membership
test. It *fixes* the F1/A obligations left open in
[`b4-x-integration-exact-algebra`](b4-x-integration-exact-algebra.md) (residuals
**x-integration-r18** a1, **r19** a2-a4, **r20** a5, **r21** a6) and supplies the residual
**r22** (a7, section/membership propagation across one crossing). One file covers a1-a7.

Program: [`b4-x-integration-fix-effective-f1.chem.py`](b4-x-integration-fix-effective-f1.chem.py).
`uv run chemlean` prints `not finished (38 theorems; resting 8 on sorry, 13 on assumptions)`;
`--sorries` lists exactly the seven named steps of §9, each waiting for `f1_effective_decision_assembly`.
`--proofs` writes them and the second, independent checker
(`python -m chemlean.certificates`) reads them back: `ok (12 theorems about every case, checked again)`.

**Status: proved-conditional for r18-r21; reduced for r22; `strict_closed = false`.** This is
the round-2 fix pass over the round-1 leaf of the same name. Two things are *new*, and one is a
**refutation**:

1. **a4 — the whole sign rule is now a machine-checked theorem about arbitrary reals** (all six
   rows, the equality cases, and both opposite-sign mirrors), not a sample of rational cases as
   in round 1. The a4 `sorry` therefore now stands only for the *recursion frame* — strictly
   less than "the table".
2. **a4 — round 1's bit-size bound is refuted and replaced.** Round 1 claimed the multiply
   obeys `beta_{i+1} <= 2 beta_i + 1`; a single level-1 coordinate `b d z_1` already has ~3B
   bits, so the recurrence is false (a concrete counterexample is machine-checked). The
   corrected recurrences are `3 beta + 1` (a general tower) and `2 beta + C` (F1/A's shallow
   radicands); both closed forms are machine-checked.

Everything else is the interface, sharpened. No theorem is weakened, no bound widened, no case
dropped, and no refutation is used as closure of the parent.

## 0. Sources, read status, and prior art reconciled

| Source | Status |
| --- | --- |
| `a1`-`a7` (md and `.chem.py`), `b4-x-integration-exact-algebra`, `b4-x-integration-effective-f1`, `b4-x-integration-fix-effective-f1` round 1 (md and `.chem.py`), `b4-x-integration-validated-flow` | **read in full** |
| `r2-g10-textbook-sqrt-independence-induction`, `r2-g10-textbook-sign-tower-induction`, `r2-g10-textbook-tarski-seidenberg-fragment` | **read in full** |
| `b4-a-admission-kepler-total-table`, `b4-a-admission-effective-semialgebraic-qe`, `b4-a-admission-global-p2-separation` | **read in full** |
| `LEAF_B.md` (nodes D, F, F1, A, R, M, P), `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` | **read** |
| Tarski (1951); Collins (1975); Basu-Pollack-Roy; Bochnak-Coste-Roy | **quoted, NOT read.** Named `sorry` where load-bearing. |
| Lohner; Makino-Berz; Tucker (validated Taylor models); H16 / note 16 | **quoted, NOT read.** Named `sorry` where load-bearing. |

A stale-header check was honoured: round 1's "table machine-checked" was checked against the
program body and found to be a 500-case rational sample, not a theorem about reals; that is
repaired below. `CONTINUE.md`'s "no node closed" is still true. The correction carried from
a3: the eight monomials are a *span*, a basis only at rank 3; from a4: the radicand hypothesis
is `z_n > 0`, not `z_n >= 0`.

## 1. a1 (r18): distinct squarefree radicals are Q-linearly independent

**Theorem CH.** Let `s_1, ..., s_n` be pairwise distinct squarefree positive integers. Then
`sqrt(s_1), ..., sqrt(s_n)` are Q-linearly independent.

*Proof (characters).* Let `p_1, ..., p_m` be the primes dividing `s_1 ... s_n`; put
`Lambda = Q(sqrt p_1, ..., sqrt p_m)` and `G = (Z/2)^m`. For `g in G` the map `sigma_g` fixing
Q and sending `sqrt(p_i) -> (-1)^{g_i} sqrt(p_i)` is a Q-automorphism of `Lambda` (composed
over `i`; each `X^2 - p_i` is separable). For squarefree `d | p_1...p_m`, `sigma_g(sqrt d) =
chi_d(g) sqrt d`, `chi_d(g) = (-1)^{popcount(d & g)}`.

**Lemma O.** `sum_{g in G} chi_d(g) chi_e(g) = 2^m [d = e]`. *Proof.* `chi_d chi_e = chi_{d xor e}`;
if `d = e` the sum is `2^m`, else it factors as `prod_{i in d xor e}(1 + (-1)) = 0`. QED

Apply `A_e = 2^{-m} sum_g chi_e(g) sigma_g` to `sum_d c_d sqrt d = 0`. By Lemma O, `A_e(sqrt d) =
[d = e] sqrt d`, so `c_e sqrt e = 0`, hence `c_e = 0`. Each `s_i` is a squarefree divisor with
primes among the `p_j`, so `{sqrt(s_i)}` is a subset of the independent set `{sqrt d}`. QED

**The one non-circular input, honestly.** `sigma_g` is a field map only if each `sqrt p_i` is
genuinely new over the previous field. That non-membership is the elementary induction `N(n)`
of [a1](a1-sqrt-independence.md) §3 / [r2-g10-...-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md)
§3: at step `n-1 -> n`, `sqrt(r_n) not in F' = Q(sqrt r_1, ..., sqrt r_{n-1})` because `r_n r_I`
is not a rational square for any subset `I`, making `1, t` an `F'`-basis and the flip an
automorphism. The character proof and the induction prove the same statement; the character
form packages the induction as the invertibility of the Hadamard matrix (Lemma O). No step is
dropped.

**What is machine-checked.** The finite identities the proof turns on: `H_m H_m^T = 2^m I`
(`character_matrices_are_orthogonal_up_to_2_to_the_m`, `m <= 4`), `det H_m = +- 2^{m 2^{m-1}} != 0`
(`character_matrix_is_invertible`), and the isolate-and-square identity
`(c1 s1 + c2 s2)(c1 s1 - c2 s2) = c1^2 z1 - c2^2 z2` for `s_i^2 = z_i`
(`isolate_and_square_identity_for_two_radicals`, over real unknowns). These are checked by the
prover and re-checked by the independent certificate program.

**The precise obstruction (why the `sorry` cannot be removed here).** chemlean's universal
claims (`unknown`/`given`/`show`/`cases`) quantify over a *fixed finite* set of real unknowns;
its inductions (`repeats`) and its limit rule (`for_each_n`) run over *numbers* (`x' = f(x)`,
`2^n`), not over a growing family of coefficients nor over a tower of fields. Independence for
arbitrary `n` quantifies over `n` coefficients `c_s` and needs "`sqrt s` is not in the field
generated by the lower roots". Neither is expressible, so the step is the named `sorry`
`multiquadratic_independence_general`. Making it machine-checkable needs a new chemlean rule (a
finitely generated field atom with a degree, plus induction over the generating set) with its
`certificates.py` part, tests and an ADR, as a separate PR; per the project rules this leaf does
not add such a rule and does not make the checker laxer. **No source is load-bearing**:
Besicovitch and Mordell are quoted by name only.

**Note (from the round-2 sibling).** The *representation* and *halt* of the flat-sum route use
CH; the a4 tower route of §8 decides signs and zeros without it. So this `sorry` is off F1/A's
critical path (see §8).

## 2. a2 (r19a): the sound radical stop test, with the bound (BB)

`radical_sign` merges `a_i sqrt(x_i)` by squarefree part (§4) into `V = sum_s c_s sqrt s`, then
for `b = 0, 1, 2, ...` computes `S_b = sum_s c_s isqrt(floor(s 4^b))`, stopping at the first `b`
with `|S_b| > D`, `D = sum_s |c_s|`.

**Soundness (no hypothesis).** `n = floor(s 4^b)`, `t = isqrt(n)`: `s^2 <= n < (t+1)^2` gives
`0 <= 2^b sqrt s - t < 1`, hence `|2^b V - S_b| <= D`. If `|S_b| > D` then `2^b V` has the sign
of `S_b`, and `2^b > 0`. Sound for any list; it uses no independence.

**Termination and the bound (BB).** After the merge the classes are pairwise not in rational
square ratio, so by CH they are Q-independent and `V != 0`. Let `q` be the lcm of the
denominators, `alpha = q V` an algebraic integer of `Lambda = Q(sqrt s_1, ..., sqrt s_t)`,
`[Lambda:Q] = 2^k`. Its norm `N(alpha)` is a nonzero rational integer, so `|N(alpha)| >= 1`;
each conjugate is at most `t M sqrt(s_max)` in modulus, `M = max |q c_s|`. So
`|V| >= 1/(q (t M sqrt(s_max))^{2^k - 1})`, and the loop fires for

    b* <= 1 + log2(2D) + log2 H + (2^k - 1)(log2 t + log2 M + (1/2) log2 s_max),   (BB)

`H = max(height(c_s), q, s_max)`. With input bit-size `B`, `b* = O(2^r B)`, polynomial in the
input bit size for a fixed number of terms; for F1 `t <= 4`, `k <= 3`, so `b* = O(B)`. This is
what a2 left open ("the loop may need many doublings; nothing claims a bound"). (BB) is
**conditional on CH** (independence); with the merge incomplete the loop could run for ever on a
value that is really 0, which CH rules out. The merge is sound with no hypothesis. Machine
checks: `sign_halts_with_a_bound_on_cases`, `sign_bound_bb_holds_on_f1_inputs`,
`radical_sign_is_self_consistent_on_exact_radicals`, `merge_and_zero_test_cases`.

## 3. a3 (r19b): the multiquadratic reduction; span, and a basis iff rank 3

With `q_ij = |x_i - x_j|^2 in Q_{>0}`, `q_ij = s_ij m_ij^2`, `r_ij = m_ij sqrt(s_ij)`,
`K = Q(r_12, r_13, r_23)`. Let `D` be the subgroup of `Q*/Q*^2` generated by the classes
`[q_ij]`, `|D| = 2^k`, `k <= 3`. **Product rule:** `sqrt d sqrt e = g sqrt(d' e')`, `g = gcd(d,e)`,
and `d'e'` is the group product, so the Q-span of `{sqrt d : d in D}` is a finite-dimensional
domain inside R containing the generators, hence the field `K`; by CH the `sqrt d` are a basis,
`[K:Q] = 2^k`. The eight monomials
`1, r_12, r_13, r_23, r_12 r_13, r_12 r_23, r_13 r_23, r_12 r_13 r_23` span (product rule) and are
a basis **iff** the `2^k` classes are distinct, i.e. `k = 3`; for `k < 3` two coincide. The
**d-form** (coefficient map over `D`) is unique by CH, and `z = 0` iff all its coefficients
vanish. This is the a3 correction: "the eight monomials are a Q-basis" is false for `k < 3`.
Machine checks: `rank_three_monomials_are_the_squarefree_divisors` (classes
`1,2,3,5,6,10,15,30`), `rank_two_monomials_collapse`.

## 4. a4 (r19c): the sign rule, and the corrected bit-size bound

A **tower**: `K_0 = Q`, `K_i` consists of pairs `(x, y)`, `x, y in K_{i-1}`, with value
`x + y s_i`, `s_i = sqrt(z_i)`, `z_i in K_{i-1}`, `z_i > 0`. Operations: componentwise `+`,
`(a,b)(c,d) = (ac + bd z_i, ad + bc)`, norm `N(x,y) = x^2 - y^2 z_i`.

### 4.1 The table is machine-checked for arbitrary reals (new)

**Lemma T (table).** With `z > 0`, `s = sqrt z`, `u = x + y s`, `N = x^2 - y^2 z`, all real, the
six rows below give `sg u`.

| `sg x` | `sg y` | `sg(x + y s)` | checked by |
| --- | --- | --- | --- |
| any | 0 | `sg x` | `row_y_zero` |
| 0 | any | `sg y` | `row_x_zero` |
| `+` | `+` | `+` | `row_pp` |
| `-` | `-` | `-` | `row_mm` |
| `+` | `-` | `sg N` | `row_pm_gt`, `row_pm_eq`, `row_pm_lt` |
| `-` | `+` | `-sg N` | `row_mp_gt`, `row_mp_eq`, `row_mp_lt` |

*Proof (hand).* `i = 0`: rationals, sign read exactly. `i > 0`: `s > 0`, so `y s` has the sign
of `y`; the first four rows are immediate. Row `(+,-)`: `x > 0 > y`, so `x + y s > 0 iff x > |y| s
iff x^2 > y^2 z iff N > 0` (both sides positive); likewise `= 0` and `< 0`; row `(-,+)` is
symmetric. QED

The novelty over rounds 1 and 2 of this leaf: these are **theorems about arbitrary reals**,
proved by chemlean's prover treating `s = sqrt(z)` as a root atom with `s^2 = z`, and
re-checked by the independent certificate program. Round 1 checked the table only on 500
draws of rational `x, y, z`. The level-2 composition is also shown
(`tower_sign_table_composes_to_depth_two`): with `X = a + b r`, `Y = c + d r` and the sub-signs
`X > 0`, `Y > 0` supplied by the SAME table one level down, `X + Y s > 0` follows (via
`row_pp.where([(x, X), (y, Y)])`). This is exactly the per-level step the frame assembles.

**Correction (carried).** The hypothesis is `z_n > 0`, not `z_n >= 0`: with `z = 0` the root is
0 and row "`x = 0`, `y > 0`" returns `+` on the value 0. The procedure tests the sign of `z`
and refuses a negative radicand, so `z = 0` is handled by the radical rule (returns the
constant), not assumed away.

### 4.2 The bit-size bound: round 1's recurrence is refuted (new)

Round 1 wrote "the multiply rule squares entries, so `beta_{i+1} <= 2 beta_i + 1`" and
`beta_n <= 2^n (B + 1)`, and "checked" it with a loop that recomputes the closed form of the
same assumed recurrence (`tower_bit_size_bound_doubles_per_level`) — a self-consistency check
of the algebra of `beta -> 2 beta + 1`, not a statement about tower arithmetic. The recurrence
is **false**, because the multiply rule is not a square: the first coordinate of `(a,b)(c,d)` is
`ac + b d z_i`, **a triple product**.

*Counterexample (machine-checked, `rejection_of_round_one_two_pow_bound`).* Take the level-1
radicand `z_1 = 2^k` and `a = b = c = d = 2^k`. The product coordinate is `ac + b d z_1 =
2^{2k} + 2^{3k}`, of bit length `3k + 1` (`k >= 1`). The input bit size is `B = k + 1`, so the
coordinate has more than `2B + 1 = 2k + 3` bits as soon as `k >= 3`. So `beta_1 > 2 beta_0 + 1`:
round 1's `2^n (B + 1)` is violated already at `n = 1` (`16 < 19` for `k = 6`).

*The corrected recurrences (machine-checked closed forms,
`corrected_bit_size_recurrences_have_their_closed_forms`).*

- **General tower** (`z_i` a full level-`(i-1)` element, size `<= beta_{i-1}`):
  `beta_{i+1} = 3 beta_i + 1`, so `beta_n = 3^n B + (3^n - 1)/2 = O(3^n B)`.
- **F1/A** (radicands of size `C = O(B)`: the three rational `1/q_ij` and the depth-1 `e^2`):
  `beta_{i+1} = 2 beta_i + C`, so `beta_n = 2^n (B + C) - C`. For depth `<= 4` (a4 §5; §7),
  `beta_4 = 16 (B + C) - C <= 31 B < 2^5 B` (`f1_depth_four_bit_size_is_linear_in_the_input`).

So for F1/A the intermediates stay linear in the input bit size, but with the correct constant
`2^{n+1}` rather than round 1's `2^n`; a general tower is `3^n`. The round-2 sibling's
`size_n = 2 size_{n-1} + (B+1)` is defensible for F1's *shallow* radicands; round 1's `2 beta + 1`
claimed the same for *arbitrary* towers and is wrong.

### 4.3 The frame

**Lemma T (tower).** `sign(i, .)` terminates and returns the true sign of the real value,
including 0, for every `i` and every pair.

*Proof by induction on `i` (hand).* `i = 0`: rational sign. `i > 0`: the calls at level `i-1` are
correct by the hypothesis and terminate (the level drops each call); `N` is computed one level
down by the pair value-rules; the table of §4.1 turns the three signs into `sg u`. QED

The **table is machine-checked** (§4.1) and the per-level value rules are checked in
[r2-g10-...-sign-tower-induction](r2-g10-textbook-sign-tower-induction.md) (which runs the real
method bodies over all 27 sign triples). What is *not* machine-checkable is the outer frame
itself — "these steps for every `i` give the claim for every `i`". chemlean has no induction
over a data structure, and `repeats`/`for_each_n` run over numbers, not over pairs nested `n`
deep. So the frame is the named `sorry` `tower_frame_induction`, standing now for strictly less
than round 1's `tower_induction_general` (which included the table). For F1/A this matters
little: depth `<= 4`, an explicit finite composition of the machine-checked per-level step.

## 5. a5 (r20): the Kepler state table, eps >= 0, and v*

The complete start table for the certificate families **S, R, M, P** is
[b4-a-admission-kepler-total-table](b4-a-admission-kepler-total-table.md) §4: every scalar is an
element of `Q`, of a depth-1 field `Q(r)` or `Q(|Y|)` (a2), or of a depth-2 tower (a4), with an
explicit routine. The **completeness of the reader set** (no family omitted, no scalar read by
none) is the hand join **J4** of that leaf, read off the `LEAF_B.md` node statements and the
repo row of `what_could_be_kept_map.py`; a program cannot read a prose node statement. It enters
here as the named `sorry` `kepler_reader_set_is_complete`.

**eps >= 0 is decided** with no squaring and no radical. Per unit reduced mass
`eps = |u|^2/2 - K/r`, `r = |q|`, `s = r^2 in Q`, `K = G Mp > 0`:

    eps >= 0  iff  |u|^2 r >= 2K  iff  (|u|^2)^2 s >= 4 K^2   (both sides >= 0; r > 0),

a rational comparison. Machine checks: `eps_sign_no_squaring_matches_radical_sign` (agreement
with `radical_sign` on 400 cases), `eps_zero_and_branches_are_exact`. This closes a5's review gap
6a. The periapse floor branches (`eps < 0`: `d <= a` and `q(d) <= 0`; `eps = 0`: `2Kd <= h^2`;
`eps > 0`: `q(d) <= 0`) are hand statements in a5 §6/§6a; each is a rational or depth-1 sign.

**v\* is a computable real, not a table entry.** On the section `R = S`, H16 gives a critical
outward speed `v*(d)`; `Rdot < v*` turns, `Rdot > v*` escapes fast, both open conditions. A
nested rational bracket `[lo_n, hi_n]` containing `v*` (testing the midpoint with the two open
searches, width `-> 0`) gives `v*` a computable modulus, and the comparisons `Rdot > hi_n`,
`Rdot < lo_n` are sound. Equality `Rdot = v*` is **not** a finite test: it is membership in the
parabolic escape set `Z_Q`, classified `Sigma^0_2` and not `Sigma^0_1`
([b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md)), so it goes to
the P2 decider. Named sorries: `kepler_reader_set_is_complete` (J4) and
`v_star_is_a_computable_real` (H16, quoted).

## 6. a6 (r21): effective parametric-family quantifier elimination, with a bound

`Omega = { x : exists c, phi(x, c) }`, `phi` a polynomial formula over `Q`. **One quantifier
(proved, Lemma K of the QE leaf).** For the atoms `A_i(x, c)`, `c` a single variable, the
projection `P(phi) = { lc_c A_i, disc_c A_i, res_c(A_i, A_j) } subset Q[x]` cuts `R^n` into
cells on which the rooted configuration of the real roots of the `A_i(x, .)` is constant; on
each cell `exists c, phi` has a constant truth value, so it is equivalent to a quantifier-free
`Psi(x)` over `Q` with a checkable certificate. This is proved in full in
[b4-a-admission-effective-semialgebraic-qe](b4-a-admission-effective-semialgebraic-qe.md) §3 and
is not re-proved here.

**General algorithm (named `sorry` `effective_cad_qe_general`).** Iterate the one-quantifier
step over the variables one block at a time (Collins CAD with the BPR projection). Quoted, not
read: Collins 1975; Basu-Pollack-Roy ch. 5, 11; Bochnak-Coste-Roy.

**Output-degree bound (derivable, machine-checked recurrence).** One elimination step forms
resultants and discriminants of degree-`d` polynomials in `c_m`: a resultant has degree `<= d^2`
in the remaining variables, a discriminant degree `< 2 d^2`, so `d_{j+1} <= 2 d_j^2` and
`d_m <= 2^{2^m - 1} d_0^{2^m}`, checked by `projection_degree_recurrence_doubles_the_exponent`.
**No coefficient leaves `Q` at any level**; the algebraic numbers of §1-§3 are used only to
evaluate `Psi` at a point. The one-quantifier case (`m = 1`), which node A's turn/link
memberships use, has one projection step and output degree `<= 2 d_0^2`. Machine checks:
`one_quantifier_projection_identities`. **F1 needs no QE** (its decision is a finite sign
computation, §8), so this `sorry` is off F1/A's critical path.

## 7. a7 (r22): section/membership propagation across one crossing

A section `Sigma = { g = 0, dg/dt > 0 }`, `g` polynomial over `Q` (the first outward crossing of
the far-Jacobi sphere, squared to remove the root); `Phi(x0)` is the crossing point of the exact
flow from a rational start `x0`; `Omega` is semialgebraic over `Q`. **Reading (a) is false as
stated** ([a7](a7-section-propagation.md) §2): the pullback `Phi^{-1}(Omega)` is not in general
semialgebraic, because the crossing map is a non-integrable flow map. Two exact mechanisms
replace it.

**Theorem 1 (integral saturation; proved, machine-checked).** Let `I_1, ..., I_k` be exact
polynomial integrals of the flow (for three bodies: `E`, the vector `L`, the centre-of-mass
data). Define `Omega* = { c in R^k : for every y in Sigma with I(y) = c, y in Omega }`, which is
semialgebraic by a6 (a "for all y" formula over `Q`). Then for every rational `x0` with finite
crossing time: `I(x0) in Omega*` implies `Phi(x0) in Omega`. *Proof.* `I` is constant along the
flow, so `I(Phi(x0)) = I(x0) = c`; by the definition of `Omega*`, every section point with
integral value `c` lies in `Omega`. QED The test is exact: `I(x0)` is rational and `Omega*` is
given by a6. Machine check: `integral_saturation_is_a_sound_sufficient_test` models the logic on
a finite section and shows the **direct** (non-saturated) test is unsound (at `x0 = 3`, `I(x0)`
is in the direct value-set yet `Phi(3) not in Omega`).

**Theorem 2 (enclosure; conditional on the quoted validated flow).** For `N = 1, 2, ...` run a
validated Taylor integration to a certified time bracket containing a transversal outward
crossing, producing a rational box `B_N` in `Sigma` containing `Phi(x0)`; ask a6 whether `B_N`
lies in the interior of `Omega` (all strict atoms strict on the closed box) or of its
complement. If `Phi(x0)` is in the interior of `Omega`, the routine halts with the right answer;
the box widths tend to 0 on the finite horizon, so some `B_N` lies in the open set. Machine
checks: `box_interior_containment_is_exact` (1D convex atoms; the exact test the routine
applies), `nested_boxes_dovetail_to_an_interior_image`.

**Left undecided.** (U1) Boundaries given by exact integrals: decided exactly at the start by
Theorem 1, since `I(Phi(x0)) = I(x0)` is rational. (U2) Boundaries not given by integrals: the
image is a transcendental point with an equality no algebraic method of a1-a4 decides; this is
the named `sorry` `boundary_equality_for_transcendental_images` (**H-bd**, open: it is not known
whether a rational `x0` can have such an image). (U3) infinite or tangential crossing: this is
S2 and M0, not A, handled by a separate dovetailed search. The enclosure step enters as the
named `sorry` `validated_enclosure_converges` (J4, quoted).

## 8. The F1/A decision procedure, end to end

| Test | Engine | Status |
| --- | --- | --- |
| T-E, T-Ein | d-form (a3) + `radical_sign` (a2); or the a4 tower route | exact, conditional on CH / on `tower_frame_induction` |
| T-eps | no-squaring rational test (a5) | exact |
| T-floor | rational compare `r_ab^2 >= d^2` (a5) | exact |
| T-peri | branch reduction of a5 §6/§6a | exact (a2/a4) |
| T-tower | the a4 table at any level (machine-checked) | exact, conditional on `tower_frame_induction` |
| T-family | a6 QE (Lemma K proved; multi-block quoted) | exact / quoted |
| T-cross | a7 Theorem 1 (exact) and Theorem 2 (conditional) | exact / conditional / open boundary |
| T-v\* | computable-real brackets; equality -> P2 decider | exact comparisons; equality open |

Every row is a finite exact computation, or names exactly which step is not. No row is an
interval routine standing in for an equality, and none is dropped. The sign and zero of every
scalar the certificate reads are decided by the a4 route **without** CH; the flat-sum/`d-form`
route needs CH but no a6.

## 9. Named sorries, joins, checks, and what is not shown

**Named `sorry`s (the seven of `--sorries`).**

| Step | Stands for | Kind |
| --- | --- | --- |
| `multiquadratic_independence_general` | Theorem CH for every `n` (§1); `m <= 4` characters + isolate-and-square machine-checked | hand proof chemlean cannot state |
| `tower_frame_induction` | the recursion frame of Lemma T (§4.3); the table itself machine-checked | induction over a data structure |
| `kepler_reader_set_is_complete` | the a5 reader-set completeness J4 (§5) | read join |
| `v_star_is_a_computable_real` | H16 brackets and computability (§5) | quoted, under review |
| `effective_cad_qe_general` | multi-block effective QE (§6) | quoted (Collins/BPR) |
| `validated_enclosure_converges` | enclosure width -> 0 on the finite horizon (§7) | quoted (Lohner/Makino-Berz/Tucker) |
| `boundary_equality_for_transcendental_images` | the non-integral boundary equality H-bd (§7) | **open** |

**Joins made by reading (no program checks them).** J1 character orthogonality for every `m`
(checked `m <= 4`); J2 the rational-arithmetic layer (Fraction, `isqrt`); J3 the Kepler facts
(`eps` formula, radial equation) — textbook, the no-squaring test is checked, the facts are not
re-derived; J4 the QE and validated-flow sources quoted, not read; J-read the reader-set
assignment of §5 (the named `kepler_reader_set_is_complete`).

**Shown by hand, in full.** §1 Theorem CH and Lemma O; §2 soundness, termination and (BB); §3
the reduction and the rank-3 correction; §4.1 the table, §4.3 the frame; §5 the eps >= 0 branch;
§6 the output-degree recurrence; §7 Theorems 1 and 2. **Shown, machine:** 38 theorems, all
`True`, every number an exact fraction or integer; 12 of them are universal claims re-checked by
the independent certificate program. No float appears and no float run is used as proof.

**Refuted.** Round 1's a4 recurrence `beta_{i+1} <= 2 beta_i + 1` (§4.2), with an explicit
level-1 counterexample. Its "check" was a recomputation of its own closed form.

**Checks run** (in `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`):

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-fix-effective-f1.chem.py
# -> F1/A effective decision: a1-a6 kernel + a7 section propagation
#    not finished (38 theorems; resting 8 on sorry, 13 on assumptions)
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-effective-f1.chem.py
# -> the same, listing exactly the seven named steps above, each
#    waiting for theorem 'f1_effective_decision_assembly'
uv run chemlean --proofs /tmp/leaf-proofs.json ...   # 12 universal theorems, checked again
uv run ruff check ...      # All checks passed!
uv run ruff format --check ...   # 1 file already formatted
```

**Not shown.** The general QE beyond the quoted theorem; the value of `v*`; H16 and its two
outcomes; the a5 reader-set completeness (J4 is read, not proved); whether a rational start can
have a non-integral boundary image (H-bd); the a4 frame beyond the machine-checked per-level
step; any assembly into `general_theorem.chem.py` (the parent `what_is_left_is_open` is
untouched). Full `pytest` and `--sorries` on `general_theorem.chem.py` were not run: no file
there was changed, and the full suite belongs to the final judge.

**Strict closure: false.** The seven `sorry`s, the read joins J1-J4, and the open H-bd say so.
This leaf proves the r18-r21 kernel (conditional on the two field-theoretic hand proofs and the
quoted inputs), with the a4 table now machine-checked and the a4 bit-size bound corrected, and
reduces r22 to Theorem 1 (proved), Theorem 2 (quoted flow), and the open boundary case. It
closes no node and no parent, and it weakens nothing.

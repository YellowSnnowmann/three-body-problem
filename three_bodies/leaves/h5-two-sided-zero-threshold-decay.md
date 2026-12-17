# H5. Zero-threshold two-sided decay and the O(p^4) shadow error

Leaf of [LEAF_B.md](../../LEAF_B.md), branch H5, serving
[note 184, section 5](../notes/184-b-polar-band.md).
Companion program: [h5-two-sided-zero-threshold-decay.totum.py](h5-two-sided-zero-threshold-decay.totum.py).

## Sources and joins that no program checks

The remaining read joins and the explicit fixed-band antecedents (D1)/(G1) of J3 are not proved
here. J3 itself is a separately proved strict dependency. Since 2026-12-17 the glue over the nodes
(J5's which-half and J6) and J3's antecedents are the program's one named `sorry`,
`the_glue_over_every_index_and_the_fixed_band_antecedents` (section 8).

1. **J1.** The rows of note 184 s.5 give, for the weighted vector
   w_j, the unstable and stable maximum inequalities with
   growth factor 1+a, a = kappa1 p^5, and with **zero** threshold
   (the O(p^9)|w| row error is absorbed into a). Taken here as
   hypotheses (H1), (H2) below.
2. **J2.** The base map differs from the graph map at node j by at
   most bD |w_j|, with bD = c p^9. Taken as (H3).
3. **J3. Proved and independently reviewed by hand, not totum-strict.**
   [h5-extended-cylinder-lipschitz](h5-extended-cylinder-lipschitz.md) proves that the graph map
   and its inverse are `(1+bL)`-Lipschitz in the comparison coordinates on the whole extended
   cylinder, with explicit `bL = 2 C_F(2+C_sigma)p^9` and the exact smallness margin `bL < a`.
   Its fixed-band return-map and `C^5` graph bounds are explicit antecedents of that micro-lemma.
4. **J4.** (1+a)^(-m) <= exp(-kappa m) with kappa = a/(1+a). This is
   ln(1+x) >= x/(1+x). **Shown** for every real exponent t >= 0, so for every whole m, at
   totum 0.6.0 (2026-12-17, section 8); no longer a join.
5. **J5.** The index bookkeeping of section 4 (the middle node, odd
   length). The inequalities at a node are **shown** for unknowns j, n (section 8). That a
   node j >= m = floor(n/2) has 2j >= n - 1 is read, in the named sorry.
6. **J6.** In the program, "induction on the node index" with the
   one-step facts as the step. The inductions are checked
   as `repeats`; the glue between them and the nodes is the named sorry (section 8).

Sources. Note 184 section 5 and the section-3 fixed-band return-map, smoothing and graph inputs:
**read**. `b_polar_shadow.totum.py`: **read**, not run here; its
`every_length_of_the_normalized_comparison_has_the_same_bound` and
`row_error_after_normalization_has_the_shadow_factor` are the same arithmetic as section 3 below.
The [extended-cylinder micro-lemma](h5-extended-cylinder-lipschitz.md), its source audit, and its
independent reviews were **read**. The discrete exponential dichotomy is not cited. No external
paper is used.

## 1. Statement

Let a > 0, bL >= 0, bD >= 0, and let n >= 1. Let U_j, S_j >= 0
(j = 0..n) be the sup norms of the unstable and stable blocks of w_j,
and M_j = max(U_j, S_j) = |w_j|.

- (H1) For 0 <= j < n: if U_j >= S_j then U_(j+1) >= (1+a) U_j.
- (H2) For 0 < j <= n: if S_j >= U_j then S_(j-1) >= (1+a) S_j.

**Part A (envelope).** With C = max(M_0, M_n), for every j in 0..n

    M_j <= C (1+a)^(-min(j, n-j)) <= C exp(-kappa min(j, n-j)),   kappa = a/(1+a).

For a <= 1 this gives kappa >= a/2, so kappa2 = kappa1/2 in the
note's notation.

**Part B (accumulated error).** Let x_0..x_n be the base orbit, G
the graph map, m = floor(n/2), and y the exact graph orbit with y_m = x_m,
run forwards and backwards. Let d_j = |x_j - y_j|. Assume

- (H3) |x_(j+1) - G(x_j)| <= bD M_j for m <= j < n, and
  |x_(j-1) - G^(-1)(x_j)| <= bD M_j for 0 < j <= m;
- (H4) G and G^(-1) are (1+bL)-Lipschitz, and **bL < a**.

Then for every n and every j, with g = a - bL > 0,

    d_j <= bD C (1+a) / g.

With a = kappa1 p^5, bL = bD = c p^9 and 2 c p^4 <= kappa1, a <= 1:

    d_j <= 4 (c / kappa1) p^4 C.

**Part C (normalised recurrence).** If e' <= q e + b/(1+a) with
q = (1+bL)/(1+a) < 1 and e starts at 0, then
(1-q) e <= b/(1+a) for every number of steps; so e <= b/g. The
note's weaker form e' <= q e + b keeps (1-q) e <= b.

Status: **proved, conditional on J1, J2, the glue of J5 and J6, and J3's explicit (D1)/(G1)
antecedents.** J4 and the steps at each node are shown in the program (section 8); the glue and
J3's antecedents are its named `sorry`. Every step of A, B, C is shown below. J3 is now an
independently reviewed hand proof, but its fixed-band return-map estimate and `C^5`
invariant-graph bound remain unshown source inputs here.

## 2. Proof of Part A

M_j = 0 is trivial. Let M_j > 0.

*Step 1. An unstable maximum stays unstable.* Suppose U_j >= S_j and
U_j > 0, with j < n. By (H1) U_(j+1) >= (1+a) U_j > U_j. Suppose S were
the maximum at j+1, so S_(j+1) >= U_(j+1), and apply (H2) at j+1:
S_j >= (1+a) S_(j+1). Then
S_(j+1) <= S_j/(1+a) <= U_j/(1+a) < U_j < U_(j+1) <= S_(j+1),
a contradiction. Hence U_(j+1) > S_(j+1): the node j+1 is again
unstable with M_(j+1) = U_(j+1) >= (1+a) M_j > 0. This is
`unstable_maximum_stays_unstable_on_the_next_node` (it shows
S_(j+1) < U_(j+1) from the (H2) inequality).

*Step 2. The mirror.* If S_j >= U_j, S_j > 0, then S_(j-1) >= (1+a) S_j
and node j-1 is stable again. Checked as
`stable_maximum_stays_stable_on_the_previous_node`.

*Step 3. Chain.* If node j is unstable with M_j > 0, induction on i
with Step 1 gives M_(i+1) >= (1+a) M_i for all i = j..n-1, so
M_n >= (1+a)^(n-j) M_j. The induction that turns the one-step growth
into a power is `a_growing_chain_bounds_the_start_by_the_end_for_every_length`:
from M_n = c0 and (1+a) M_(next) <= M at every step, M <= G where
G (1+a) = previous G, for any number of steps. So
M_j <= M_n (1+a)^(-(n-j)).

If node j is stable, the same on the left gives
M_j <= M_0 (1+a)^(-j).

Each node with M_j > 0 is one or the other (the maximum is attained in
U or in S). Both bounds are at most C (1+a)^(-min(j,n-j)), since
n-j >= min(j,n-j) and j >= min(j,n-j). Part A follows, and the
exponential form is J4. The constant is C = max(M_0, M_n),
nothing more: a **sharp** form is M_j <= M_n (1+a)^(-(n-j)) at an unstable
node. Note that the two endpoints are where the envelope is largest
and the middle is where it is smallest. The proof never uses n
being less than any power of 1/p. QED.

Remark. The threshold form of the note has the same proof for
M_j above p^M; below it nothing is claimed.

## 3. Proof of Part C (the normalised recurrence)

This is the real-sequence core. Let Z_j >= 0 be the largest base
defect allowed at node j and suppose Z_(j+1) = (1+a) Z_j. Let
d_(j+1) <= (1+bL) d_j + eps_j with 0 <= eps_j <= Z_j, d starting at
0. Claim: g d_j <= Z_j for all j, with g = a - bL.

Induction. At the start g d = 0 <= Z. Step:

    g d' <= (1+bL)(g d) + g eps <= (1+bL) Z + g Z = (1+bL+g) Z = (1+a) Z = Z'.

The first inequality is g times the recurrence. The second uses
the induction hypothesis (times 1+bL > 0) and eps <= Z (times g > 0).
Checked as `accumulated_error_stays_below_a_fixed_multiple_of_the_envelope`
for every number of steps and a different eps at each step.
Normalised form: put e = d/Z. Then e' = d'/Z' <= (q e Z + eps)/((1+a) Z)
<= q e + b'/(1+a), where b' = eps/Z <= 1 is the defect in units of the
envelope (the note's b once the factor bD C is taken out). The invariant
(1-q) e <= b'/(1+a) <= b' is the same induction, and is what
`b_polar_shadow.totum.py` checks in its weaker form.

## 4. Proof of Part B

*Forward half.* Nodes j = m..n-1 propagate x_j to x_(j+1). Put
s = n-1-j >= 0. By Part A, eps_j := bD M_j <= bD C (1+a)^(-min(j,n-j)).
Claim min(j, n-j) >= s. If j >= n-j, min = n-j = s+1. Otherwise
j < n/2 and j >= m = floor(n/2), so n is odd, j = (n-1)/2, and
min = j = (n-1)/2 = s. (This is the extra step for odd n.)
So eps_j <= Z_j := bD C (1+a)^(-(n-1-j)), and Z_(j+1) = (1+a) Z_j.
Since y_(j+1) = G(y_j), (H4) and (H3) give
d_(j+1) <= |G(x_j) - G(y_j)| + |x_(j+1) - G(x_j)| <= (1+bL) d_j + eps_j,
and d_m = 0. Section 3 gives g d_j <= Z_j for m <= j <= n. Z_j <= Z_n
= bD C (1+a) because the exponent n-1-j runs up to -1. So
d_j <= bD C (1+a)/g.

*Backward half.* Nodes j = m..1 propagate x_j to x_(j-1). Here
min(j, n-j) = j since j <= m <= n/2. Put Z_j = bD C (1+a)^(-j);
Z_(j-1) = (1+a) Z_j. Section 3 gives g d_j <= Z_j <= bD C, so
d_j <= bD C / g.

Taking the larger bound proves the first display of Part B.

*Constants.* `explicit_constants_give_p_to_the_four` shows
a = kappa1 p^5, bL = bD = c p^9, 2 c p^4 <= kappa1, a <= 1 give
bL <= a/2 and kappa1 bD (1+a) <= 4 c p^4 (a - bL), that is
bD (1+a)/g <= 4 (c/kappa1) p^4. So d_j <= O(p^4) C, for every n.
Since C = max(M_0, M_n) is the endpoint size, which the earlier
argument of section 5 puts in the p^M tube, the accumulated error is
in fact O(p^(M+4)) when C <= p^M. If instead w is normalised so C = 1,
it is O(p^4) as the note states. QED.

## 5. What is wrong or fragile in the note's statement

1. **bL < a is essential.** The note says the Lipschitz bound is
   1 + O(p^9) and the growth is 1 + kappa p^5. The sum
   sum_l exp(-kappa2 p^5 l)(1+O(p^9))^(l+1) converges only if
   (1+bL) exp(-kappa2 p^5) < 1, that is p^4 small. The program shows
   (`sharpness_needs_the_lipschitz_excess_below_the_growth_rate`) that for
   bL = a the recurrence, if it is met with equality at every step, lets the
   normalised error grow by 1/(1+a) per step, so this proof method gives
   no length-free bound. It does not show that the true error grows.
2. **The base-map Lipschitz estimate on the extended cylinder. Proved.** J3 concerns the graph
   map in the base coordinates, with `w` the transverse defect, not the full hyperbolic return map.
   The strict [extended-cylinder micro-lemma](h5-extended-cylinder-lipschitz.md) differentiates
   the smoothing extension, proves the global inverse by Banach contraction, and gives explicit
   constants and the `bL < a` margin. The earlier ill-posed warning and the missing smoothing
   derivative are both resolved. Its fixed-band return-map and graph bounds remain explicit inputs.
3. **The constant C.** The note writes |w_j| <= C exp(...) without saying
   C. It is the larger endpoint value, not a universal constant.
4. **Odd length** costs the shift s versus s+1 of section 4 and no more.
5. The envelope is largest at the endpoints. "Decay" means decay
   toward the middle. The accumulated error is nevertheless dominated by
   nodes near the endpoints, which have small propagation steps.
6. The normalised inequality quoted in the note,
   e' <= (1+b) e/(1+a) + b, is true and (1-q) e <= b is kept, but the
   sharper b/(1+a) per step gives e <= b/g.

## 6. Unshown steps

`uv run totum --sorries` lists one since 2026-12-17:
`the_glue_over_every_index_and_the_fixed_band_antecedents` (the glue of J5 and J6 over the nodes,
and J3's (D1)/(G1) antecedents). The other unshown inputs are J1 and J2, which no program
checks. J3 is proved by hand and independently reviewed in the hand-proof micro-lemma, which is
not counted strict. Floats were not used.

## 7. J4 retry with the exp/log feature

Superseded by section 8: both blockers below are gone at totum 0.6.0.

`totum` at `ba63d6b4` has `exp` and `log` of an unknown (ADR 36, `docs/specs/exp-log.md`).
Five `@theorem`s were added to the companion program. They are checked by `totum` and by
`totum --proofs` (11 theorems, 11 resting on assumptions):

| theorem | claim |
| --- | --- |
| `the_log_is_at_most_the_excess` | `log(1+a) <= a` for `a > 0` |
| `the_log_of_the_reciprocal_is_at_most_the_negative_excess` | `log(1/(1+a)) <= -a/(1+a)` |
| `one_step_of_the_geometric_decay_beats_the_exponential` | `(1+a)^(-1) <= exp(-kappa)`, `kappa = a/(1+a)` |
| `two_steps_of_the_geometric_decay_beats_the_exponential` | `(1+a)^(-2) <= exp(-2 kappa)` |
| `three_steps_of_the_geometric_decay_beats_the_exponential` | `(1+a)^(-3) <= exp(-3 kappa)` |

The one-step theorem is J4 at `m = 1`; the two- and three-step theorems are J4 at `m = 2, 3`,
squared and multiplied from the one-step bound. For a whole literal `m` the displayed
`(1+a)^(-m)` is a power of an unknown with a whole-number exponent and is allowed, so these
instances are genuine instances of J4, not a different claim.

**J4 is still open in general.** Two blockers remain, and neither is a proof gap that can be
closed here.

1. **Symbolic exponent.** `(1+a)^(-m)` with `m` an `integer` or `unknown` is refused with
   "the power of an unknown has to be a whole number". So the family over all `m`, and with it
   the envelope of Part A over `min(j, n-j)`, still cannot be written. This is the feature gap
   already recorded by the strict assembly, and `for_each_n` and `repeats` refuse an `exp` or
   `log` atom, so the family cannot be carried by either.
2. **Reciprocal-log step (non-polynomial analytic blocker).** The log line `log(1+a) >= a/(1+a)`
   is the `m`-free core of J4. `the_log_of_the_reciprocal_is_at_most_the_negative_excess` gives
   the bound `log(1/(1+a)) <= -a/(1+a)`. Turning it into the lower bound on `log(1+a)` needs
   `log(1/(1+a)) = -log(1+a)`. The feature has no log-product or log-reciprocal law, and it
   does not rewrite the argument of an `exp` atom from a given equality: with `q + r == 0`
   given, `exp(q + r) == 1` is not found, and `exp(q) * exp(r) == 1` times out. So the product
   `e^(a/(1+a)) * e^(-a/(1+a)) = 1` cannot be closed at a zero sum, and the exponential route to
   `log(1+a) >= a/(1+a)` is not machine-checked either. This is the analytic join the note calls
   "integrate `1/t` from `1` to `1+x`"; it is not in the pointwise `exp`/`log` fact set.

**Status of this retry.** J4's explicit one-, two- and three-step inequalities and its two
one-sided log bounds are CANDIDATE STRICT, pending the totum follow-up that lets an `exp`
argument be rewritten and adds a log-product or log-reciprocal step. J4 itself is not closed.
J1, J2, J3, J5, J6 and J3's (D1)/(G1) antecedents stay open as recorded above, so the child
stays non-strict and no part of this section claims the child closed.

## 8. The envelope with powers of an unknown (2026-12-17)

totum 0.6.0 writes `(1+a)**(-t)` for an unknown `t` as `exp(-t log(1+a))` (ADR 61), so the
blockers of section 7 are gone. The program now shows, with `j`, `n` unknowns and
`0 <= j <= n`, so that every whole node is a case:

| theorem | what it shows |
| --- | --- |
| `the_log_of_one_plus_a_is_at_least_kappa` | `log(1+a) >= a/(1+a)`, from the rate of `log(1+u) - u/(1+u)` (`increases`) |
| `the_geometric_decay_beats_the_exponential_for_every_power` | J4 for every `t >= 0`; `kappa >= a/2` for `a <= 1` |
| `the_closed_form_of_the_chain_meets_its_start_and_its_step` | `c0 (1+a)^(-k)` has the start and step of the chain induction |
| `the_envelope_at_every_node_that_meets_its_chain` | Part A at a node: zero, unstable or stable gives `M_j <= C (1+a)^(-mu) <= C exp(-kappa mu)`, `mu = min(j, n-j)` (`least`), every `C >= M_0, M_n` |
| `the_shadow_error_at_every_node_from_the_envelope` | Part B at a node: each half (`2j >= n-1` or `2j <= n`), `eps_j <= Z_j`, the step of `Z`, and `d_j <= bD C (1+a)/g` or `bD C/g` |
| `the_pointwise_envelope_over_every_index` | all of these, the one-step facts and both inductions, and the named `sorry` |

What stays open is one named `sorry`, `the_glue_over_every_index_and_the_fixed_band_antecedents`.
The language has no family `M_0..M_n` of any length, and `repeats` takes no power of an unknown.
So the inductions speak of states, and not of nodes. Read, not shown: that each node with
`M_j > 0` is unstable or stable; that from an unstable node every later node is unstable and
grows (Step 1 by induction on the index), so the chain induction reaches node `n` after `n - j`
steps with `G = M_n (1+a)^(-(n-j))`, and the mirror; which half a node is in, and that the Part B
and C inductions are at node `m + k` or `m - k` after `k` steps. J3's (D1)/(G1) antecedents are in
the same `sorry`. The leaf `leaf_h5_two_sided_zero_threshold_decay_envelope` of `node_h` calls
`the_pointwise_envelope_over_every_index`. totum 0.6.0 and main accept the program (18 theorems,
2 resting on the `sorry`), and `--proofs` checks the 16 others again. The check takes about 16 s,
up from 1.5 s.

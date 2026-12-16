# h4-k6-herman-moser-complete-proof: the finite-smoothness exact twist theorem, stated, with the reductions audited

Round 4 leaf, serves `k6-herman`, kind textbook. Program:
[h4-k6-herman-moser-complete-proof.totum.py](h4-k6-herman-moser-complete-proof.totum.py).

**Verdict: proved-conditional, strict closure = no.** The lemma is reduced *completely* to one published
theorem — the finite-smoothness invariant-curve theorem for exact area-preserving twist maps
(Rüssmann 1970, `C^{4+β}`; Rüssmann–Herman 1983, `C^{3+β}`). The statement of that theorem was **read**;
its proof was **not** rederived, so it stands as one named `sorry`. Every step from that theorem to the
lemma is shown below. This is an *independent engine*: it eliminates Herman's translated-graph/Schauder
machinery, the `lambda` parameter and the numeric table in one step, as the task asks. It does not close
k6; it replaces one read `sorry` (Herman IV.5.4 / VII.11.3) by another read `sorry` (Moser–Rüssmann).

What is honest here and what is not:

* Shown: the map of the lemma *is* an exact area-preserving twist map (section 4); a `C^5` perturbation is
  `C^{4+β}` and `C^{3+β}` with a bound (section 5); "constant type" is the Diophantine condition, and the
  smallness constant is extracted (section 6); exactness gives a generating function (section 7); the
  conclusion is the essential invariant `C^2` graph (section 3).
* **Not** shown: the analytic core of the theorem — the Newton/quadratic scheme and the small-divisor
  estimates — is not rederived (section 8). One cannot honestly call that a proof in one session: Rüssmann
  1970 is ~40 pages and its `C^{3+β}` sequel is longer, and neither was read.

## 1. Sources, and whether they were read

"Read" means I opened the text and followed the statement. It never means I read or checked a proof.

| Source | Status | What I read / where it stands |
|---|---|---|
| Liu & Wang, *Moser's twist theorem revisited*, arXiv:2502.10969v3 (2025–2026) | **read** (abstract + HTML body to char 100000) | Theorem 1 and its hypotheses; the attribution that the finite-smoothness result (`C^{3+ε}`) was obtained by Herman and Rüssmann independently in 1983; the proof skeleton (Katznelson–Ornstein criterion, distortion, difference quotients). |
| Rüssmann, *Kleine Nenner I*, Nachr. Akad. Wiss. Göttingen Math.-Phys. Kl. II (1970), 67–105 | **not read** | Title, venue and the fact that it gives `C^{4+β}` are quoted through Liu–Wang's reference list and a search summary. Proof not opened. |
| Rüssmann (1983), Lecture Notes in Math. 1007; Herman (1983), Astérisque 103–104 | **not read** | `C^{3+β}`, quoted through Liu–Wang. Proofs not opened. |
| Moser, *On invariant curves of area-preserving mappings of an annulus*, Nachr. Akad. Wiss. Göttingen (1962) | **not read** | `C^{333}` regularity, quoted through Liu–Wang and the search summary. Proof not opened. |
| Katznelson–Ornstein; Mather | **not read** | Seen only named in Liu–Wang. Nothing rests on them. |
| Herman, Astérisque 144 (1986) VII.11.3; Astérisque 103–104 IV.5.4 | **read as a statement** in the sibling leaves [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) and [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md), which I read in full. Proofs **not read**. | The shape of the map and the two thresholds. |

Nothing in this leaf rests on a paper I only saw quoted, except the *existence and attribution* of the
Moser–Rüssmann theorem, which is a read statement of Liu–Wang and is flagged as a `sorry`.

## 2. The lemma, exactly as asked

> Let `alpha` be of constant type with Markoff constant `gamma` (section 6). Let `A = T × [a,b]` be a compact
> annulus and let
>
>     F(lambda, I) = (lambda + alpha + Omega(I) + P(lambda, I),  I + Q(lambda, I))
>
> be an exact symplectic embedding of `A` onto its image, with twist `Omega' >= tau_0 > 0` bounded below and
> `|Omega'| <= M`. Then there is `eps_0 = eps_0(gamma, tau_0, M, a, b, k) > 0` such that
> `||P||_{C^k} + ||Q||_{C^k} <= eps_0` implies `F` has an essential invariant circle that is the graph of a
> `C^2` function with rotation number `alpha`.

The task sets `k = 5` ("usable in `C^5`"), and says: if Moser's printed regularity exceeds `C^5`, prove
Rüssmann's finite-Hölder version instead. Sections 3–7 reduce this to Theorem M of section 3, which is
`C^{4+β}` (Rüssmann 1970) and `C^{3+β}` (Rüssmann–Herman 1983); both are weaker hypotheses than `C^5`
(section 5).

## 3. The theorem used, stated exactly

**Theorem M (Moser–Rüssmann, finite smoothness).** Let `A = T × [a,b]`. Let `alpha` be Diophantine of type
`(gamma, tau)`: `|q alpha - p| >= gamma / q^{tau - 1}` for all integers `p, q >= 1` (for constant type one may
take `tau - 1 = 1`, section 6). Let `F : A -> T × R` be an exact symplectic diffeomorphism onto its image,
of twist form with
`tau_0 <= dX/dy <= M0` (equivalently a generating function with `tau_0 <= -S_{xX} <= M0`, section 7), and
write the displacement of `F` from the integrable `(x + alpha + y, y)` in `C^{r}`-norm `delta`.

Then there is `eps_0 = eps_0(gamma, tau, tau_0, M0, a, b, r) > 0`, monotone increasing in `gamma`, such that
`delta <= eps_0` implies `F` has an essential invariant circle `C`, the graph of a function of class
`C^{r-1+beta}` (or `C^{r-1}` when only `C^{r}` is assumed and the scheme is run at integer order), with
rotation number `alpha`.

Concretely the two printed cases used are:

* **Rüssmann 1970:** `r = 4`, `beta` in `(0,1)`, i.e. `delta` measured in `C^{4+β}` gives a `C^{3+β}` graph.
* **Rüssmann–Herman 1983:** `r = 3`, `beta` in `(0,1)`, i.e. `delta` in `C^{3+β}` gives a `C^{2+β}` graph
  (this is the near-optimal `C^{3+ε}` result; Liu–Wang reprove it by a different route).

`eps_0` is *not* given numerically by any of these authors in the form we need. Only its existence and its
dependence on `(gamma, tau, tau_0, M0, a, b, r)` matter (section 6, and the sibling qualitative-suffices
leaf, section 2).

## 4. Reduction A: the map of the lemma is an instance of Theorem M

Write `x = lambda`, `y = I`, `X = lambda + alpha + Omega(I) + P`, `Y = I + Q`. Four things must be checked.

**(i) Twist.** The unperturbed map is `F_0(x,y) = (x + alpha + Omega(y), y)`, so `dX/dy = Omega'(y) >= tau_0`.
For `F` the twist derivative is `Omega'(y) + P_y`. If `||P||_{C^r} <= eps_0` then `|P_y| <= eps_0`, so
`dX/dy >= tau_0 - eps_0 >= tau_0/2 > 0` once `eps_0 <= tau_0/2`. (Program: `twist_survives_a_small_P`.)

**(ii) Form.** Setting `P = 0` in the first slot is *not* required by Theorem M: the theorem is stated for a
general displacement `(P, Q)`. When `P = 0` exactly, as in the reduced return `F_p(theta, r) = (theta + gamma0
+ r, r + phi_p)` of [h43-herman-normal-form](h43-herman-normal-form.md), the check is immediate: `Omega(I) =
I`, `tau_0 = M = 1`.

**(iii) Exactness.** `F` is assumed exact symplectic: `F^* (d lambda ∧ dI) = d lambda ∧ dI` and the
primitive `Y dX - y dx` is exact (section 7). This is the hypothesis the task grants and Theorem M needs.

**(iv) The displacement is small.** `delta = ||P||_{C^r} + ||Q||_{C^r}`; the task grants `||P||_{C^r} +
||Q||_{C^r} <= eps_0`. So `delta <= eps_0`.

Hence `F` meets the hypotheses of Theorem M with `(tau_0, M0)` inherited from `Omega` and the small
`P`-correction, `gamma, tau` from `alpha`, and `r` from the smoothness class (section 5). Its conclusion —
an essential invariant `C^2` graph of rotation number `alpha` — is the conclusion of the lemma. **Reduction A
is complete.**

## 5. Reduction B: `C^5` is inside every needed class, with a bound

Theorem M asks for `delta` small in `C^{r+β}`. The task gives `C^5`. Three embeddings, all elementary.

**(B1) `||g||_{C^4} <= ||g||_{C^5}`.** The `C^m` norm here is the recursive one (`C^0` sup plus the sum of
the `C^{m-1}` norms of the first derivatives, matching r3-k6-herman-c4-estimates-explicit J1). Every term of
`||g||_{C^4}` is a term of `||g||_{C^5}`, and all are non-negative. (Program: `c5_norm_dominates_c4_norm`.)

**(B2) `C^4 ⊂ C^{3+β}`, `β` arbitrary in `(0,1), with constant 1.** If `g` is `C^4` then `D^3 g` is Lipschitz
with constant `L := sup |D^4 g| <= ||g||_{C^4}`, so for any two points at distance `d`,
`|D^3 g(x) - D^3 g(y)| <= L d`. If `d <= 1` then `d <= d^β`, so `<= L d^β`. If `d > 1` then
`<= 2 sup|D^3 g| <= 2 ||g||_{C^4} d^β`. Thus the `β`-Hölder seminorm of `D^3 g` is at most
`2 ||g||_{C^4}`. (Program: `third_derivative_holder_seminorm_bounded_by_c4_norm`.) The only real-exponent
fact is `d <= d^β` for `0 < d <= 1`, `0 < β <= 1`, supplied as the `given` of that theorem, exactly as in
the sibling qualitative-suffices leaf.

**(B3) `C^5 ⊂ C^{4+β}`, `β` arbitrary in `(0,1)`, with constant 1.** Same argument one order up: `D^4 g` is
Lipschitz with constant `sup |D^5 g| <= ||g||_{C^5}`, so the `β`-Hölder seminorm of `D^4 g` is at most
`2 ||g||_{C^5}`. (Program: `fourth_derivative_holder_seminorm_bounded_by_c5_norm`.)

Consequence: a `C^5` perturbation with `||·||_{C^5} <= eps` is `C^{4+β}` and `C^{3+β}` with `C^{4+β}`-norm and
`C^{3+β}`-norm both `<= 3 eps` (the sup part is `<= eps`, the top Hölder part `<= 2 eps`). So Theorem M's
Rüssmann-1970 branch (`r = 4`) applies to our `F` once `3 eps <= eps_0`, and its conclusion (a `C^{3+β}`
graph, in particular a `C^2` graph) is what the lemma wants. We do **not** need the sharp `C^{3+ε}` branch;
the task's `C^5` hypothesis has slack of more than one derivative. **Reduction B is complete.**

## 6. Reduction C: constant type is the Diophantine condition, and the constant is extracted

**(C1) Dictionary.** `alpha` of constant type with partial quotients bounded by `A` means: there is `gamma =
gamma(A) > 0` with `|alpha - p/q| >= gamma / q^2`, equivalently `|q alpha - p| >= gamma / q`, for all
integers `p` and all `q >= 1`. This is the standard equivalence (Legendre): bounded partial quotients
`hArr` bounded below by `gamma/q^2`. It is the `tau = 2` (equivalently `tau - 1 = 1`) case of Theorem M's
condition — the *best* Diophantine exponent, which is why the smoothness requirement is the sharpest. This
dictionary is a read statement of Liu–Wang (their set `C`, constant type, "all coefficients `a_i` bounded by
`A_alpha`") and of the sibling qualitative-suffices leaf, section 2 (Herman's Markoff constant
`gamma = inf_q q^2 |alpha - p/q|`). It is a named `join` here, not re-proved. (Program: the arithmetic of the
golden subdivisions, `golden_markoff_constant_is_positive`, plus the `sorry`
`constant_type_implies_a_diophantine_bound`.)

**(C2) The golden number's constant, exactly.** For `alpha = gamma0 = (sqrt 5 - 1)/2` the Markoff constant is
`gamma = g0 = (3 - sqrt 5)/2`, attained at `q = p = 1`. Two proofs already exist in the tree
(r3-k6-herman-qualitative-suffices section 2 and r3-k6-herman-constants-rewrite section 2(c)); I do not
repeat them. `g0 > 1/4` and `g0 > 0`. (Program: `golden_markoff_constant_is_positive`,
`golden_markoff_constant_exceeds_a_quarter`.)

**(C3) The smallness constant.** `eps_0 = eps_0(gamma, tau, tau_0, M0, a, b, r)` is positive for every
positive value of its arguments and monotone increasing in `gamma`. For our instance `gamma = g0 > 0`,
`tau_0 = M = 1` (or `tau_0` from the induced form), `a, b = -1, 1`, `r = 4`. Hence `eps_0 > 0`, and the
lemma's threshold is `p <= p_0` with `3 K p_0 <= eps_0` from the `C^5`-smallness `||phi_p||_{C^5} <= K p`
(the sibling qualitative-suffices leaf's Lemma Q, which I read). (Program:
`the_moser_threshold_is_positive_for_our_data`, `a_c5_threshold_in_p`.)

**(C4) What is *not* claimed.** That `eps_0` has any particular numeric value. Liu–Wang note the smallness
"depends on `alpha`" and give `~ q_n^{-(4+ε)}` in their induced setting; none of the authors print the
constant in Theorem M's form. Only `eps_0 > 0` is used. **Reduction C is complete up to the dictionary join
(C1).**

## 7. Reduction D: exactness gives a generating function

This is the step that lets Theorem M be stated either for the map or for a generating function; Liu–Wang use
the generating-function form, so I record the equivalence.

**Convention.** For a generating function `S(x, X)`, the map is defined by
`y = S_x(x, X)`, `Y = -S_X(x, X)`. Then `dS = S_x dx + S_X dX = y dx - Y dX`, i.e.
`Y dX - y dx = -dS`, which is exact. Conversely an exact symplectic map that is a twist (`dX/dy ≠ 0`,
i.e. `S_{xX} ≠ 0`) admits such an `S` locally by the implicit function theorem and globally on `A` because
the primitive is closed. The integrable case is `S_0(x, X) = -(X - x - alpha)^2 / 2`: then
`y = S_x = X - x - alpha` so `X = x + alpha + y`, and `Y = -S_X = X - x - alpha = y`. The twist derivative
is `dX/dy = 1 / S_{xX} = 1`, and `S_{xX} = 1`. A perturbation `S = S_0 - V` with `V` small gives
`X = x + alpha + y + V_x(x, X)` and `Y = y + V_X(x, X)`; the displacement `(P, Q)` of section 4 is
`(V_x, V_X)` evaluated on the graph. (Program: `the_pure_twist_map_has_generating_function`,
`the_perturbed_map_from_a_generating_function`, `twist_is_the_reciprocal_of_the_mixed_derivative`.)

The identities `y = S_x`, `Y = -S_X` and `dX/dy = 1/S_{xX}` are checked in the program for explicit
polynomials; the passage "exact twist map `hArr` a single-valued `S` on the annulus" is the named `join`
`exactness_gives_a_generating_function` (implicit function theorem plus closedness of the primitive; plain
calculus, not looked up). **Reduction D is complete up to that join.**

## 8. The one hard step, which is not rederived

Everything above is bookkeeping. The content of Theorem M is the analytic scheme:

1. **Newton/quadratic step.** Remove the `x`-independent part of the displacement by an explicit shear,
   producing a new exact twist map whose displacement is `O(delta^2)` in the `C^{r-2}` norm. One derivative
   is lost to the shear and one to the estimate.
2. **Small-divisor estimate.** The shear is built from the Fourier series `sum_k hat f_k e^{i k x} /
   (1 - e^{i k alpha})`; the factors `1 - e^{i k alpha}` are bounded below by `gamma / |k|^{tau-1}` for
   `alpha` Diophantine of type `(gamma, tau)`. Summability over `k` is what needs the derivatives: with
   `|1 - e^{i k alpha}|^{-1} ~ |k|^{tau-1}`, the series converges only if the displacement has more than
   `tau - 1 + 2` derivatives, and `C^{3+β}` is the threshold for `tau = 2`.
3. **Convergence.** Iterating (1)–(2) with `delta_{n+1} <= C delta_n^2` gives `delta_n -> 0` and a limit
   graph; the loss of two derivatives per step is recovered by an interpolation (smoothing) argument—the
   step that forces `β > 0` (Hölder) rather than integer `C^k`.
4. **Essentiality.** The limit circle is the graph of a function homotopic to `{y = const}`; invariance is
   the fixed-point equation from (3).

I did **not** carry out steps 1–4. Doing so is a genuine research-writeup task: Rüssmann 1970 is roughly
forty pages, and the `C^{3+β}` refinement is longer, and I read neither. So Theorem M is the `sorry`
`moser_ruessmann_finite_smoothness_twist_theorem`, with its statement as in section 3, marked **read** (from
Liu–Wang) and its proof **not read**. The task explicitly says "do not assume an unread statement" — hence it
is a `sorry`, not a `given`.

## 9. What this gives the application, and what it does not

**Gives.** The invariant-circle route to `k6-herman` no longer needs Herman's translated-graph/Schauder proof
(cf. [r3-k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md), which rests on Herman IV.5.4
as a read statement). It can rest instead on Theorem M, a *different* read statement, together with the
proved reductions A–D. This removes Herman's `lambda`-parameter, the uniqueness question, the Schauder set and
the numeric table in one step, as the task asked. It is still **not independent of the literature**: Theorem M
is Rüssmann/Herman/Moser, not a rederivation.

**Does not give.** (a) The analytic core (section 8). (b) Any numeric `eps_0`. (c) The passage from the
physical three-body return map to the hypothesis of the lemma — the chart, exactness and `C^5`-smallness of
`phi_p` live in [r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) and
[h43-herman-normal-form](h43-herman-normal-form.md), and are separate joins; this leaf does not touch them.
(d) The essentiality of the circle on the *physical* band (the transport), which is
[r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md).

**Comparison of engines.** Herman's route and Theorem M both terminate in a read `sorry`. Herman's has an
extra step (translated `hArr` invariant via the intersection property) and a numeric gap (`29/80` vs `5/16`).
Theorem M needs no intersection property for existence, no `lambda`, and no table. But Theorem M's proof is
itself unread, so choosing it trades one read gap for another; it does not reduce the count of read gaps to
zero.

## 10. Joins, sorries, and open items

**Named `sorry` (read, not derived):**

1. `moser_ruessmann_finite_smoothness_twist_theorem` — Theorem M of section 3. Statement read from Liu–Wang
   arXiv:2502.10969v3 (and attributed there to Rüssmann 1970 / Rüssmann–Herman 1983 / Moser 1962). Proof not
   read.

**Joins made by reading (named, no program check):**

1. `constant_type_implies_a_diophantine_bound` — the dictionary (C1): bounded partial quotients `hArr`
   `|q alpha - p| >= gamma/q`. Read from Liu–Wang and the sibling qualitative-suffices leaf.
2. `exactness_gives_a_generating_function` — section 7: an exact twist map on the annulus is defined by a
   single-valued `S`. Implicit function theorem plus closedness of `Y dX - y dx`; plain calculus, from memory,
   not looked up.
3. `d_le_d_to_the_beta` — `d <= d^β` for `0 < d <= 1`, `0 < β <= 1`; supplied as a `given` inside the
   totum proofs of B2/B3 (the prover wants rational cases), as in the sibling leaf.

**Shown in the program (exact arithmetic / one-line implications):** A(i), A(iv), B1, B2, B3, C2, C3, and
the scalar identities of section 7. These are not sorries.

**Open items this leaf leaves open, ranked:**

1. The analytic core (section 8). The only way to close it is to read and re-derive a complete proof; I did
   not.
2. `eps_0` numeric value (not needed downstream; only positivity is used).
3. Whether the induced physical form is exactly symplectic on the working band at the precision the lemma
   assumes — an interface question owned by the chart/transport leaves, not by this one.

No file other than this `.md` and its `.totum.py` was edited. No round-1/2/3 leaf was touched. No commit was
made. `general_theorem.totum.py` was not run (no file it reads changed).

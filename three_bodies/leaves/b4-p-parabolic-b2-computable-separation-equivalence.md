# b4-p-parabolic-b2. Equality is decidable iff a computable separation exists

Group p-parabolic (node P2, core c3-p2, strategy B). Kind: **reduction / computability**,
with a new **proved obstruction**. Residuals addressed: `p-parabolic-r20` (the H16 graph and
the computability clause), `p-parabolic-r21` (`Pi^0_1` equality), `p-parabolic-r57` (`Delta`
computable), `p-parabolic-r58` (the Post step made exact) and `p-parabolic-r59` (the global
join J6) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8.

Status: **proved-conditional**, plus one **proved** negative theorem (Theorem O, on the textbook
recursion theorem J-e). The equivalence, Post's
step and the arithmetic-hierarchy levels are now full proofs, not `sorry`s; the **only** named
inputs are the three dynamical interfaces at the end (S1 the open searches, S2 the crossing
states, S3 the Lipschitz modulus), each a citation of a hand proof under review. Section 7 adds
a **proved** obstruction (Theorem O): an instance of the reduction's abstract format (a decidable
parameter domain, two open computable searches with an interior `v*`) whose zero set is
undecidable and has no separation, so the equivalence is *tight* and cannot decide `Z_sec`.
`strict_closed` is **false**: the base is a hand proof and the joins are read-only. No rational
start is shown to escape parabolically, and none is excluded.

Program: [the exact checks](b4-p-parabolic-b2-computable-separation-equivalence.chem.py)
(29 theorems, exactly 3 named `sorry`s; `--sorries` lists those three and no error).

This leaf supersedes the *assembly* and the *sorry bookkeeping* of the previous version of this
file and of [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md). It edits neither
that leaf nor its siblings. What is genuinely new against the previous version: the dovetail of
Step A is **proved** (no longer a `sorry`); Post's theorem and the hierarchy levels are
**proved**; and Section 7's obstruction is new. The global form is the sibling
[b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md); the "no robust
verifier" and honest-`D'` parts are [b4-p-parabolic-b4](b4-p-parabolic-b4-honest-d-prime-and-dichotomy.md)
and [b4-p-parabolic-b3](b4-p-parabolic-b3-robustness-barrier.md); the exact-arithmetic exclusion
is [b4-p-parabolic-b5](b4-p-parabolic-b5-exact-arithmetic-exclusion.md); the relativization
barrier is [b4-p-parabolic-b10](b4-p-parabolic-b10-relativization-and-witness-dimension.md).
Those are named, not repeated, here.

## 0. Joins by reading, and sources

Read in full: [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md)
(leaf and program); [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) (the
previous sibling); [CORE-c3-p2.md](CORE-c3-p2.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md)
section 8; [LEAF_B.md](../../LEAF_B.md) rows P1 to P3; `ROUND2.md` section g5-p2;
[the language spec](../../../chemlean/docs/specs/language.md).

Read in part: [b4-p-parabolic-b3](b4-p-parabolic-b3-robustness-barrier.md) (sections 0 to 2, 6);
[b4-p-parabolic-b4](b4-p-parabolic-b4-honest-d-prime-and-dichotomy.md) (sections 0, 2, 3, 7);
[b4-p-parabolic-b5](b4-p-parabolic-b5-exact-arithmetic-exclusion.md) (sections 0 to 3);
[b4-p-parabolic-b10](b4-p-parabolic-b10-relativization-and-witness-dimension.md) (sections 0,
2, 3); [b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md) (sections
0 to 3, 5, 7); [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md)
(N1, N4); [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md) (header);
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) (section 6.2, the second
Lipschitz route to H16(f), used only in section 8's "J6 is not a new hypothesis");
[CONTINUE.md](../../CONTINUE.md).

Note 16 (hypothesis H16): **not read.** Used only as the round-2 leaves state it; a hand proof
whose header asks for review. Everything below is conditional on it.

Outside sources: **none read.** van der Hoeven's zero-test shape is quoted through c3-p2-s2-l1;
Post's theorem, the arithmetic hierarchy, Kleene's recursion theorem and computable reals are
textbook and are **not** read in a source. Nothing here rests on an unread outside source.

**Hand joins no program checks:**

- **(J-a)** Post's theorem: a set and its complement both c.e. on a decidable domain is
  decidable (Section 5 gives the dovetail proof; the program checks its finite model).
- **(J-b)** the dovetail of Section 2 over rational pairs `(p, q)` running `TURN_s(d, p)` and
  `FAST_s(d, q)` in parallel finds a halting pair (proved in Section 2; the program checks the
  bracket arithmetic).
- **(J-c)** the interface S1 (Section 1), inherited from the open-searches leaf.
- **(J-d)** a function computable at the rational points of `K` with a computable modulus of
  continuity extends to a computable function on the computable points of `K` (Section 8). This
  also uses the reading join that rational points are dense in `K` and a computable real point
  of `K` is a limit of rational points of `K` at a computable rate, as
  [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) section 0 states; it is
  quoted there rather than proved here.
- **(J-e)** Kleene's recursion theorem, used only in Theorem O's diagonal (Section 7).
- **(J-f)** J6 (S3) is H16(e), H16(f) with the constant made explicit (Section 8).
- **(J-g)** Turing's theorem that the halting set `K` is `Sigma^0_1`-complete, hence `N \ K` is
  not c.e. Textbook; not read in a source. Used only in Theorem O(b).
- **(J-h)** the identification of the parabolic-escape set with the unresolved-crossing set,
  `Z = P` (written (J-Z) in Section 6). Quoted through
  [b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md) section 2
  (its JA, from Proposition E), which this leaf read in part; Proposition E itself was not read.
  Used only for the forward inclusion of `W` into the `Sigma^0_2` set; the upper bound can
  instead be read as a bound on that set as defined.

**The three named `sorry`s** (the only unproved inputs): **S1** the open-searches interface
(Section 1, r57, r20); **S2** uniform computability of the `k`-th crossing state (Section 8,
r59); **S3** the Lipschitz modulus J6 (Section 8, r59). No float run is used. Every number in
the program is an exact `Fraction`.

## 1. Setting and the exact statements

Fix `S >= S0` rational and the compact family `K` of note 16 (H16(a)). A **rational section
state** is `x = (d, v)` with `d` in `K` having rational coordinates and `v` rational in
`(0, vmax]`, `vmax = 3/sqrt(S)`. Put

    D_sec = { x : d in K rational, v rational, 0 < v <= vmax },
    Delta(x) = v - v*(d; S),      Z_sec = { x in D_sec : Delta(x) = 0 }.

`v = 0` is excluded: the open-searches leaf (its section 1a) shows neither certificate exists
there. **Decidable** means a Turing machine that halts on every `x` in `D_sec` and answers
correctly. A **separation function** is a computable `phi : D_sec -> Q_{>0}` with

    Delta(x) != 0   implies   |Delta(x)| >= phi(x).

`phi` is pointwise; it may tend to `0` along a sequence. Its values on `Z_sec` are unconstrained.

**(S1) The open-searches interface** (the named `sorry`; = H16(a+), H16(c), J1, J3, J5 of
r2-g5-p2). For every rational `d` in `K`, the two validated-enclosure searches `TURN_s(d, .)`
and `FAST_s(d, .)` are Turing machines such that

    { v in (0, vmax] : TURN_s(d, v) halts } = (0, v*(d)),
    { v in (0, vmax] : FAST_s(d, v) halts } = (v*(d), vmax],

for a single real `v*(d)`, with `T = (0, v*(d))` nonempty and `vmax` in `F`. The two sets are
open and partition `(0, vmax]` except the point `v*(d)`. S1 is *the whole* dynamical input; the
rest of this leaf is computable analysis.

**Theorem L1 (the lemma, corrected).** Assume S1. Then

    Z_sec is decidable   <=>   there is a computable separation function phi.

A **promise form** holds too: for any set `P` of states (not assumed decidable), there is a
machine that halts on `P` and decides `Z_sec` on `P`, iff there is a machine that halts on `P`
and returns a valid `phi` on `P`; the proof is word for word the same with "halts on every
input" read as "halts on `P`".

## 2. Step A: the computable cut. v* and Delta are computable (r57, r20)

The previous version of this leaf held the dovetail as a `sorry`. It is a theorem; the `sorry`
is only S1. State it abstractly.

**Lemma A (computable cut).** Suppose a rational parameter `d` carries two computable procedures
`TURN, FAST` on `(0, vmax]` with the halting sets of S1 for a single real `v*(d)`, `v*(d)` in
`(0, vmax)`. Then `v*(d)` is a computable real: a single machine on input `(d, n)` outputs a
rational `A` with `|A - v*(d)| <= 2^-n`. Moreover `Delta = v - v*(d)` is a uniformly computable
real on `D_sec`.

*Proof.* Fix `d, n`. Enumerate the rational pairs `(p, q)` with `0 < p < q <= vmax` and
`q - p <= 2^-(n+1)`, by code length. For each pair run `TURN(d, p)` and `FAST(d, q)` in
parallel; halt at the first pair for which both halt, and output `A = (p + q)/2`.
**A pair exists and is reached.** `T = (0, v*)` and `F = (v*, vmax]` are open and `v*` lies
between them, so by density of `Q` there are rationals `p < v* < q` with `q - p <= 2^-(n+1)`
(such rationals exist in every neighbourhood of `v*`). On such a pair `TURN(d, p)` and
`FAST(d, q)` both halt, so the enumeration reaches it. **The output is correct.** A pair on which
both halt satisfies `p < v* < q`: `TURN(d, p)` halting means `p` in `T = (0, v*)`, so `p < v*`;
`FAST(d, q)` halting means `q` in `F = (v*, vmax]`, so `v* < q`. Then
`|v* - A| <= (q - p)/2 <= 2^-(n+2) <= 2^-n` (the program's
`the_midpoint_of_a_half_width_bracket_has_the_wanted_error` and
`a_bracket_strictly_containing_vstar_approximates_it`). The machine takes `d` as a rational
input, so the computation is uniform in `d`. For `x = (d, v)` in `D_sec`, `v` is rational, so
`A_n(x) := v - A` satisfies `|Delta(x) - A_n(x)| <= 2^-n`, uniformly in `x`. QED

**Why this is not vacuous.** Without the *magnitude*, the searches give only that `Delta != 0`
is `Sigma^0_1` (a finite witness of a turn or a fast escape). `phi` measures a magnitude, so
the search alone is not enough; Lemma A is the passage from the sign test to a magnitude. And
Lemma A does **not** decide `Sigma`: `A_n` never settles `Delta = 0` (Section 7 makes this
precise).

**r20.** The graph statement `Sigma = {v = v*(d; S)}` and the continuity/one-speed input are
H16 itself (a hand proof under review). The *computability* clause of r20 is Lemma A, i.e. S1
alone. So r20 is resolved modulo H16: the only remaining input is H16's graph and single-speed
content, stated as S1 and not proved.

## 3. Step B: separation => decidable (direction <=)

Let `phi` be computable, positive, valid. Given `x in D_sec`:

1. Compute `phi(x)` in `Q_{>0}`. Pick `n` with `2^-n <= phi(x)/3` (an exact rational test).
2. Compute `A = A_n(x)` from Lemma A, so `|Delta - A| <= phi/3`.
3. Answer "`x in Z_sec`" iff `|A| < phi(x)/2`.

Correctness (program `the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third`,
`the_threshold_half_phi_separates_zero_from_minus_phi_when_error_is_a_third`,
`a_zero_delta_gives_a_small_approximation`):

- If `Delta = 0` then `|A| <= phi/3 < phi/2`. The answer is "yes". Correct.
- If `Delta >= phi` then `A >= 2 phi/3 > phi/2`; if `Delta <= -phi` then `A <= -2 phi/3 < -phi/2`.
  Either way `|A| > phi/2`. The answer is "no". Correct.

The machine halts on every `x`, because `phi` and `A_n` are computable. This is the van der
Hoeven shape: a computable lower bound on a nonzero value gives a zero test. Nothing here needs
`Sigma^0_1`.

## 4. Step C: decidable => separation (direction =>)

Let a machine `M` decide `Z_sec`. Define `phi(x)`:

- if `M(x)` says "in `Z_sec`": `phi(x) = 1` (vacuous: the premise `Delta != 0` is false);
- if `M(x)` says "not in `Z_sec`": search `n = 0, 1, 2, ...` for the first `n` with
  `|A_n(x)| > 2^-n`, and set `phi(x) = |A_n(x)| - 2^-n`.

The search halts: `Delta != 0`, so for large `n`, `|A_n| >= |Delta| - 2^-n > 2^-n` once
`2^-n < |Delta|/2`. Then `phi(x) > 0` is rational and `phi(x) <= |Delta(x)|` by the program's
`the_separation_value_taken_from_a_search_is_positive_and_below_delta` and its negative mirror
`the_separation_value_from_a_negative_search_is_positive_and_below_minus_delta` (with
`e = 2^-n`: `Delta >= A - e = phi` in the positive branch, `-Delta >= -A - e = phi` in the
negative branch). So `phi` is computable, positive, valid. QED

`M` is used only to choose the branch. Both directions use only Lemma A. Both constructions are
**effective**: from a code for `phi`, Steps B's machine is explicit; from a code for `M`,
Steps C's `phi` is explicit. So the two problems are computably inter-reducible, not merely
classically equivalent. This is the content the previous version only sketched.

## 5. Corollary C1, and Post proved (r58)

A **certificate scheme** for `Z_sec` is a computable relation `Cert(x, c)`, `c` a finite object,
that is *sound* (`Cert(x, c)` implies `x in Z_sec`) and *complete* (every `x in Z_sec` has some
`c`).

**Corollary C1.** A certificate scheme for `Z_sec` exists iff `Z_sec` is decidable iff a
computable separation function exists.

*Proof.* (scheme => decidable) `Z_sec` is c.e.: on input `x`, search `c` and halt iff `Cert(x, c)`.
Its complement in `D_sec` is c.e.: the finite nonzero witness of Lemma A (program
`a_positive_approximation_beyond_its_error_proves_delta_nonzero` and its negative mirror). Both
c.e. on the decidable domain `D_sec`, so decidable by Post, proved next. (decidable => scheme)
Take `c = empty`, `Cert(x, c)` iff the decision machine says yes. (decidable <=> separation) is
Theorem L1. QED

**Lemma P (Post, proved here, not a `sorry`).** Let `D` be decidable and `A`, `D \ A` both c.e.
Then `A` is decidable.

*Proof.* Fix effective enumerations `e_0, e_1, e_2, ...` of `A` and `g_0, g_1, g_2, ...` of
`D \ A`. On input `x`, first test `x in D` (decidable); if not, halt "no". Otherwise dovetail
the two enumerations, comparing each produced element with `x`; halt "yes" when `x` appears in
the first, "no" when in the second. Some element of one enumeration equals `x`, because `D` is
the disjoint union of `A` and `D \ A` and `x in D`; so the dovetail halts, and it halts on the
correct side. QED (program: the finite model `the_post_dovetail_decides_each_state`, over every
partition of a 9-point domain.)

**The Post step, made exact.** `D_sec` is a decidable subset of `Q^n`: `K` is the compact family
of note 16, and as the round-2 leaves state its definition it is given by rational inequalities
on the inner state (energy bounded away from zero, angular momentum bounded away from zero, and
the size and spin bounds of note 16 section 1). So rational membership in `K` is decided by exact
rational arithmetic, and `v` in `(0, vmax]` is the rational test `v > 0` and `v^2 S <= 9`, since
`vmax = 3/sqrt(S)`. This uses only the description of `K` the round-2 leaves give; if note 16's
`K` carried an unstated non-decidable side condition, that condition would have to be added to
the claim that `D_sec` is decidable. Encode `D_sec` by `N`. Then:

- `E := {x : Delta(x) != 0}` is c.e. (the finite nonzero witness), so `Z_sec` is co-c.e.;
- `Z_sec` is c.e. iff a certificate scheme exists (its enumeration);
- by Lemma P, `Z_sec` is decidable iff `Z_sec` is c.e. (the co-c.e. half is automatic);
- hence scheme <=> decidable <=> separation, all three exact.

So **any complete finite structural certificate for equality is a computable separation function
in disguise.** McGehee coordinates, a parametrization method or analytic continuation can enter
only as a way to build such a `Cert`, or to build `phi` directly. If they produce only enclosures
of the state, N1 of [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) says no rule
that reads a finite enclosure concludes `Delta = 0`; the enclosure must come with a `phi`, a
quantitative gap proved from outside the enclosure.

## 6. The logical levels: equality is Pi^0_1, W is Sigma^0_2 (r21)

For a computable real `y` given by a computable sequence `y_n` with `|y - y_n| <= 2^-n`
(program: `a_zero_value_forces_a_small_approximation`,
`small_approximations_for_every_step_force_zero_upper`,
`small_approximations_for_every_step_force_zero_lower`):

    y = 0  <=>  forall n (|y_n| <= 2^-n),        y != 0  <=>  exists n (|y_n| > 2^-n).

(`=>`: `y = 0` gives `|y_n| <= 2^-n`. `<=`: `|y| <= 2 * 2^-n` for every `n`, so `y = 0`. For
`!=`: if `y != 0` pick `n` with `2^-n < |y|/2`; then `|y_n| >= |y| - 2^-n > 2^-n`. Conversely
`|y_n| > 2^-n` and `y = 0` give `|y_n| <= 2^-n`, a contradiction: program
`a_value_strictly_above_twice_the_error_forces_a_positive_approximation` and its negative
mirror.) So `y = 0` is `Pi^0_1` and `y != 0` is `Sigma^0_1`. With Lemma A, for a **rational**
section state `x` in `D_sec`, the sequence `A_n(x)` is computable uniformly in `x`, so
`Delta(x) = 0` is `Pi^0_1` and `Delta(x) != 0` is `Sigma^0_1`. For a computable real `d` that is
not rational, the same conclusion needs `Delta` computed at a computable real point, i.e. the
extension (J-d), which uses `S3` and the density join of Section 0; so r21 is stated on `D_sec`
(rational states, where `Z_sec` is defined) and the non-rational computable point is conditional
on `S3`. This is r21 (the `Pi^0_1` half); it is a proof, not a `sorry`.

For `W`, the set of rational starts with a parabolic final escape: by (J-Z) a start of `P` has a
last outward crossing on `Sigma` (`Z = P`), so `x0 in W` has some crossing `k` with
`Delta_k(x0) = 0`. For fixed `k`, `Delta_k(x0) = 0` is `Pi^0_1` in `(x0, k)`: it says the
crossing state `x_k` is unresolved forever, i.e. `forall t` (unresolved on `[0, t]`), which is
`Pi^0_1` by its definition (equivalently, once `Delta_k` is a computable real by S2 and S3,
Section 6 gives the same level). The clause "the `k`-th outward crossing exists and lies in `K`"
is decided by a finite computation on the noncollision stretch: `Sigma^0_1` as a finite witness,
or `Pi^0_1` if `K` is closed. Either way the conjunction is no worse than `Sigma^0_2`, and
`exists k` of a `Sigma^0_2` set is `Sigma^0_2`. Hence

    x0 in W  <=  exists k [ crossing k exists in K  and  Delta_k(x0) = 0 ],

so **membership in `W` is `Sigma^0_2`** (an upper bound). The reverse implication uses (J-Z) and
is not needed for the upper bound; with it, `W` equals that `Sigma^0_2` set.

**Honest limit.** This gives the *upper* bound `Sigma^0_2` only. It does **not** prove that `W`
(or `Z_Q`) is not `Sigma^0_1`. The sibling
[b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md) section 5 asserts
"not `Sigma^0_1`"; its argument ("the naive search semi-decides neither side") shows only that
the *naive* search is `Sigma^0_2`, not that no `Sigma^0_1` predicate defines the set. A
strictness claim needs a reduction from a `Sigma^0_1`-hard set, which is not done there or here.
So r21 is resolved as the upper bound and the `Pi^0_1` equality; the strictness is left open and
flagged.

## 7. Theorem O: the sharpness obstruction (new)

Section 2 leaves the decidability of `Z_sec` open, resting on the existence of a separation. The
following shows this is not an accident of the proof: the hypotheses that L1's proof actually
consumes — a decidable parameter domain, two open computable searches with a single interior
`v*`, and `Delta` computable — do **not** imply decidability. The instance's parameter domain is
the halting index `n`, a decidable discrete set, not the compact family `K` of S1; so this is a
statement about the reduction's hypotheses as used, not an instance that exhibits a point of `K`.
The scope note after the proof says exactly what is and is not covered.

**Theorem O.** There are a decidable domain `D_O`, a function `v*(.)`, and `Delta(n, v) =
v - v*(n)` on `D_O = { (n, v) : n in N, v rational, 0 < v <= 1 }`, such that

  (a) `v*` is a computable real, uniformly in `n`, taking every value strictly inside
      `(0, 1) = (0, vmax)`; so `Delta` is a uniformly computable real on `D_O`, `{Delta != 0}` is
      c.e., and the two sign sets `{v < v*(n)}`, `{v > v*(n)}` are open, partition
      `(0, 1]` minus `v*(n)`, and are each c.e. (an approximation together with its error
      witnesses the strict inequality), so they are the exact halting sets of two computable
      searches — the search interface S1 asks, with the decidable domain `D_O` in place of `K`;
  (b) `Z_O := {Delta = 0}` is co-c.e. but **not** c.e.; hence `Z_O` is **not** decidable;
  (c) there is **no** computable separation `phi` with `Delta != 0 => |Delta| >= phi`.

*Proof.* Let `K` be the halting set and `m(n)` the step at which program `n` halts. Define
`v*(n) = 1/2 + 2^-(m(n)+1)` for `n in K`, and `v*(n) = 1/2` for `n not in K`. Then
`1/2 <= v*(n) <= 3/4 < 1` (for `m(n) >= 1`, `2^-(m(n)+1) <= 1/4`: program
`the_model_value_stays_inside_the_band`), so `v*(n)` lies strictly inside `(0, 1) = (0, vmax)`,
and `v*(n) = 1/2` iff `n not in K`. Interior `v*` makes `{v < v*}` and `{v > v*}` open and their
union `(0, 1]` minus `v*`, with the detection line `v = 1/2` interior.

(a) On input `(n, k)`, run program `n` for `k` steps; if it halts at step `m <= k`, output
`1/2 + 2^-(m+1)`; else output `1/2`. If `n` halts at `m > k` the error is `2^-(m+1) < 2^-k`;
otherwise the output is exact. So `v*` is computable to `2^-k`, uniformly in `n`, and `Delta`
follows. Write `A_k(n)` for the output, so `|v*(n) - A_k(n)| <= 2^-k`. Then `{v < v*(n)}` is
c.e.: on `(n, v)` search `k` with `v + 2^-k < A_k(n)`; such a `k` exists iff `v < v*(n)`, since
`A_k(n) - 2^-k <= v*(n) <= A_k(n) + 2^-k`. Likewise `{v > v*(n)}` is c.e., searching
`A_k(n) + 2^-k < v`. So both are the halting sets of explicit machines, which is the search
interface S1 asks, read with `D_O` in place of `K`.

(b) If `Z_O` were c.e., then its intersection with the decidable line `v = 1/2`, namely
`{ n : (n, 1/2) in Z_O } = { n : v*(n) = 1/2 } = N \ K` (program
`the_graph_point_off_the_special_set_is_a_rational_point`), would be c.e. But `N \ K` is not
c.e. ((J-g): the halting set is `Sigma^0_1`-complete). So `Z_O` is not c.e.; it is co-c.e. because
`{Delta != 0}` is c.e.

(c) Suppose a computable `phi` is a separation. For `n in K` and `v = 1/2` we have
`|Delta(n, 1/2)| = v*(n) - 1/2 = 2^-(m(n)+1)`, so `phi(n, 1/2) <= 2^-(m(n)+1)`. By the recursion
theorem (J-e) build a program `R` that computes `r := phi(R, 1/2)` (in `s >= 1` steps) and then
runs for at least `T :=` the least integer with `2^-T < r` more steps before halting. Then
`R in K` and `m(R) >= s + T`, so
`r = phi(R, 1/2) <= 2^-(m(R)+1) <= 2^-(s+T+1) <= 2^-(T+2) < 2^-T < r`, a
contradiction (program `the_diagonal_beats_the_separation_value`). So no such `phi` exists. QED

(c) is consistent with Theorem L1: in this instance *both* `Z_O` is undecidable *and* no
separation exists, so L1 holds (both sides false). Theorem O therefore does **not** refute L1;
it shows L1 is **tight** — the computability of `Delta` plus the two open searches is not by
itself enough, and the instance realises that interface exactly, so no strengthening of the
proof along this axis escapes it.

**Consequences.**

1. Lemma L1's hypotheses cannot be upgraded to a decision. The passage from `Sigma^0_1` sign to
   decidability needs an *extra* quantitative fact about `v*` (a separation), not more searches.
   This matches the sibling [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md),
   "regularity and bracketing cannot decide it", and CORE-c3-p2 section 6.
2. The existence half (`Z_Q`, r37) is not, in general, a computability question: `Delta` is
   computable in Theorem O and the zero set is still hard. For the three-body `Delta` the
   question is the arithmetic of the single function `v*` (CORE-c3-p2 section 4), not a search.
3. **Scope.** Theorem O's `v*` is not continuous in a real parameter; the three-body `v*` is
   (H16(e)) and real-analytic (s3-l1), and its parameter is the halting index `n`, not the
   compact family `K`. Theorem O does **not** prove the three-body `Z_sec` is
   undecidable, and it does **not** prove it is decidable. It closes the route "computability of
   `Delta` decides `Z_sec`". Whether continuity and algebraicity force decidability is the
   transcendence question of CORE-c3-p2 and stays open.

## 8. The global version and J6 (r59)

**Setting.** For a rational start `x0` whose first `k` outward crossings of `R = S` exist, let
`x_k(x0) = (d_k, v_k)` and `Delta_k(x0) = v_k - v*(d_k)`. Put

    D_glob = { (x0, k) : x_1, ..., x_k exist and lie in K, with v_j in (0, vmax] }   (a promise),
    Z_glob = { (x0, k) in D_glob : Delta_k(x0) = 0 }.

**Theorem L1-glob.** Assume S1, the join **S3** (J6: `|v*(d) - v*(d')| <= L |d - d'|` on `K`
with a computable `L`), and **S2** (a7 computes `x_k(x0)` to any precision on `D_glob`). Then,
on the promise `D_glob`,

    Z_glob is decidable  <=>  there is a computable phi(x0, k) > 0 on D_glob
                              with Delta_k(x0) != 0 implying |Delta_k(x0)| >= phi(x0, k).

*Proof.* Steps B and C apply verbatim with `Delta_k`, `D_glob` in place of `Delta`, `D_sec`,
once `Delta_k` is a computable real on `D_glob`:

- `x_k` is a computable point of `K`, uniformly in `(x0, k)`, by S2.
- `v*` is computable at rational `d` (Lemma A) and has the computable modulus `e -> e/L` (S3;
  program `the_lipschitz_modulus_maps_the_error_e_to_the_error_e`,
  `a_lipschitz_bound_and_a_close_pair_give_a_close_value`). **Join (J-d):** a function computable
  at the rational points of `K` with a computable modulus `omega` extends to a computable
  function on the computable points of `K`. Given a computable real `d` in `K` and rational
  points `d_n` in `K` with `|d - d_n| <= 2^-n` (the density join of Section 0) and a target
  `e`, pick `n'` with `2^-n' <= omega(e/2)`, so `|d - d_{n'}| <= e/2` gives
  `|v*(d) - v*(d_{n'})| <= e/2`, then output a rational within `e/2` of `v*(d_{n'})`; the total
  error is at most `e`. So `v*(d_k)` is a computable real and `Delta_k = v_k - v*(d_k)` is a
  computable real, uniformly on `D_glob`. These are the sorries S2 and S3. QED

**J6 is not a new hypothesis.** S3 is H16(f) with its constant made explicit: p2-equality
section 6.2 recovers `|dv*/dd| <= C S^(1/2)` with `C` explicit, so `e -> e/L` is a computable
modulus. So the global version needs **S2 and S3**.

**Correction to the lemma's wording.** The lemma says "the global version needs the join J6".
S3 (J6) alone is **not** sufficient: it gives `v*` at computable `d_k`, but one still needs
`d_k` itself, i.e. S2 (the uniform computability of the `k`-th crossing state). Without S2,
`x_k` is only a limit of validated enclosures and `Delta_k` is not known to be a computable
real. So the global version needs **S2 and S3**, the same pair the sibling
[b4-a-admission-global-p2-separation](b4-a-admission-global-p2-separation.md) section 3 uses.

## 9. Sorries, joins, and the exact program output

    uv run chemlean three_bodies/leaves/b4-p-parabolic-b2-computable-separation-equivalence.chem.py
    -> not finished (29 theorems; resting 5 on sorry, 22 on assumptions)          exit 0

    uv run chemlean --sorries ...  -> lists exactly three, and no error (exit 0):

- `the_open_searches_halt_exactly_off_sigma` (S1: H16(a+), H16(c), J1, J3, J5; r57, r20);
- `the_crossing_states_are_uniformly_computable` (S2: a7/J3; r59);
- `v_star_is_lipschitz_in_d_with_a_computable_constant` (S3: J6 = H16(e), H16(f); r59).

The 22 "on assumptions" theorems are the `given` hypotheses of the exact-arithmetic and
hierarchy theorems; each is shown for all reals under its hypotheses. The remaining theorems are
exact rational identities, finite-enumeration model checks, or the assembly. `ruff check` and
`ruff format --check` pass on the program. Not run here, as the workflow's check list specifies:
pytest and the general theorem's `--sorries`. This leaf changes no program of the repository; the
general theorem still has the single `sorry` `what_is_left_is_open`.

**Joins collected.** (J-a) Post (Lemma P); (J-b) the dovetail (Lemma A); (J-c) S1; (J-d) the
extension by a computable modulus, with the density of rational points of `K`; (J-e) Kleene's
recursion theorem; (J-f) J6 from H16(e), H16(f); (J-g) Turing's halting incompleteness; (J-h)
(J-Z) `Z = P`. (J-b) and (J-a) are proved above; the rest are named inputs, textbook, or read.
None is checked by the program except the bracket arithmetic of (J-b) and the finite model of
(J-a).

## 10. Verdict, and the residuals

| Claim | Status |
| --- | --- |
| `Delta` computable on `D_sec` (r57) | proved-conditional (S1), **dovetail now proved** |
| `Z_sec` decidable iff separation exists (L1) | proved, on Lemma A (i.e. on S1) |
| Certificate scheme iff decidable iff separation (r58) | proved (Post proved here) |
| equality is `Pi^0_1` on rational section states (r21) | proved (recursion theory), on Lemma A; non-rational computable states conditional on `S3` via (J-d) |
| `W` is `Sigma^0_2` (r21) | proved as an **upper bound** (the forward inclusion uses the read join (J-h)); strictness **not** shown |
| global version (r59) | proved-conditional (S2 **and** S3; J-d proved, with the density join) |
| Theorem O (the equivalence is tight) | **proved** (Section 7), on the textbook J-e and J-g |
| H16 graph and single-speed content (r20) | **H16 itself** (S1), a hand proof under review |
| a rational start in `Z_sec`, or none | **open**; untouched here |
| Strict closure | **false**: H16 unreviewed, joins read-only, S2/S3 open |

What is left, most useful first:

1. **S1 (H16)**, the single load-bearing dynamical input: the open searches and the graph
   `Sigma`. Everything above is conditional on it.
2. **S2 and S3**, needed only for the global version.
3. **Strictness of the `Sigma^0_2` level** for `W`/`Z_Q`: a reduction, not the naive-search
   argument.
4. **The existence half** (`Z_Q`): a rational start in `Z_sec`, or a proof that `Z_sec` is
   empty. By Theorem L1, Theorem O and the sibling `b4-p-parabolic-b4` (Theorem R, Proposition
   E), this needs an exact closed condition or a non-robust verifier, not a better search.

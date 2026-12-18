# h5. The hyperbolic maximum step

Lemma `h5-hyperbolic-max-step`. It serves H5 of the [proof tree](../../LEAF_B.md)
and is the first paragraph of section 5 of [note 184](../notes/184-b-polar-band.md).
Checks: [h5-hyperbolic-max-step.totum.py](h5-hyperbolic-max-step.totum.py).

**Status: proved, conditional on two joins (J1, J2).** The discrete lemma
(section 2) is shown in full by hand. The totum file checks every
inequality in it and lists the unshown steps as named `sorry`. What is not
shown is the dynamics: that the exact return map has the row form of
hypothesis (F), and that a traverse stays in the neighbourhood.

## Joins by reading, and sources

Sources, with what I did with each:

* [Note 184](../notes/184-b-polar-band.md) sections 3 and 5. **Read in full.**
  Section 3 gives the form y+ = D(T) y + r(x,y), one fast and one slow pair
  of eigenvalues, and the weights. Section 5 gives the argument.
* [Note 183](../notes/183-b-polar-torque.md). **Read in full** in the later source audit:
  it defines `Delta = 2 pi a0 p^3` and `Lambda = (15-35 nu+w^2)/32`.
  See [h5-note184-source-audit](h5-note184-source-audit.md).
* [Note 185](../notes/185-b-shrinking-band.md) sections 4 and 5. **Read for
  the scales only** (the p^5 gap, the loss of powers). Nothing here uses its
  results.
* The scalar skeleton in `b_polar_shadow.totum.py` was **listed, not run**.
  I wrote the checks fresh. A neighbouring leaf, `h44-tube-entry-growth`,
  checks a similar one-step claim. I did not rely on it.
* Hyperbolic shadowing (Katok-Hasselblatt, Palis-Takens). **Not read.**
  Nothing below uses it. The lemma is a self-contained argument on a
  finite sequence.

Joins that no program checks:

* **J1.** The exact return map, in weighted coordinates centred on z_*(t),
  has the row form (F) of section 1 with constants (gamma, Gamma, theta,
  eps) as in section 3. This is the derivative bounds of the return map,
  the diagonalisation and weights of note 184 section 3, and the change of
  basis from t to t+. No machine check. Since 2026-12-18 it is also the
  J2 of [h44-tube-entry-growth](h44-tube-entry-growth.md), the same
  reading of note 184 section 3 in the form y+ = D(T) y + r(x,y), which
  calls this sorry; its text names both forms.
* **J2.** Every node of the traverse lies in the tube M <= r0 (H3, note 184
  section 2). The lemma is false without it, since growth is only
  controlled while the form (F) holds.
* **J3.** ln(1+x) >= x/2 on (0,1]. Calculus. Now shown in the totum file from the rate
  (`increases` on `ln(1+u) - u/2` from 0 to x, totum 0.4.0); no longer a `sorry`.

## 1. Statement

Work in R^m with the weighted maximum norm. The weights are already in the
coordinates, so the rows are y_1,...,y_m and M(y) = max_i |y_i|. Rows are
split into unstable U and stable S. In the application m = 4, two rows each,
and y is the normal displacement from z_*(t_j).

**Data.** A sequence y_0,...,y_n (n >= 1) in R^m, with M_j = M(y_j).
Constants

    0 < gamma <= Gamma <= 1/8,   0 < theta <= 1/8,
    0 < mu < r0,                 0 <= eps <= theta gamma mu.

**(F) Row form.** For 0 <= j < n and every row i there are rates
a_{j,i} in [gamma, Gamma] and errors d_{j,i} with

    y_{j+1,i} = (1 + s_i a_{j,i}) y_{j,i} + d_{j,i},
    s_i = +1 on U, -1 on S,
    |d_{j,i}| <= theta a_{j,i} M_j + eps.

**(N) Neighbourhood.** M_j <= r0 for every j.

Each error is a small fraction of its own row's rate. This is the note's
"errors below a fixed fraction of the diagonal gaps". Here the rate is
a = (step size of the row) x (gap of the row), in the units of note 184:
about p^3 on the fast rows and p^5 on the slow rows, so gamma = c p^5.

**Lemma.** Under (F) and (N), put kappa = gamma/2 and

    L = ceil( ln(r0/mu) / ln(1+kappa) )  <=  4 ln(r0/mu)/gamma + 1.

Then

1. (Forward) If j < n and M_j > mu and the maximum is attained in an
   unstable row, then M_{j+1} >= (1+kappa) M_j.
2. (Backward) If j >= 1 and M_j > mu and the maximum is attained in a
   stable row, then M_{j-1} >= (1+kappa) M_j.
3. (No reversal) In case 1, the maximum at j+1 is also attained in an
   unstable row. In case 2, the maximum at j-1 is attained in a stable row.
4. (Envelope) For every j,

       M_j <= max( mu, r0 (1+kappa)^(-min(j, n-j)) ).

5. (Tube) M_j <= mu for every j with L <= j <= n-L.

With gamma = c p^5, r0/mu a fixed power of 1/p: L = O(p^-5 log(1/p)). This
is the claim of note 184 section 5, first paragraph, with explicit constants.

## 2. Proof

Fix j and write a = a_{j,i}. Note eps <= theta gamma mu, so whenever the
source node has M_j > mu we have eps < theta gamma M_j <= theta a M_j.

**Step 0. Consecutive maxima are comparable.** Let i* hold the maximum at j.
If i* is stable, row i* gives

    |y_{j+1,i*}| >= (1-a) M_j - theta a M_j - eps >= (1-2 Gamma) M_j - eps.

If it is unstable the factor is (1+a) - theta a >= 1 >= 1-2 Gamma. So for
every j < n

    M_{j+1} >= (1 - 2 Gamma) M_j - eps.                              (0)

This is the note's "difference between consecutive vectors is O(p^3) times
their maximum plus the exact error". With Gamma <= 1/8, 1-2 Gamma >= 3/4.
If also M_{j+1} > mu then eps < M_{j+1}/64, so

    M_j <= (4/3)(1 + 1/64) M_{j+1} < (7/5) M_{j+1}.                  (0')

(Checked: `comparability_of_consecutive_maxima`.)

**Step 1. Forward claim.** Let i in U hold the maximum at j, M_j > mu. Then

    |y_{j+1,i}| >= (1+a) M_j - theta a M_j - eps
                >= (1 + a - 2 theta a) M_j >= (1 + (1-2 theta) gamma) M_j
                >= (1 + 3 gamma/4) M_j >= (1+kappa) M_j.

Since M_{j+1} >= |y_{j+1,i}|, claim 1 holds. (Checked:
`forward_growth_of_an_unstable_row`.)

**Step 2. Backward claim.** Let i in S hold the maximum at k = j, k >= 1,
M_k > mu. Row i of (F) at the previous node reads, with a = a_{k-1,i},

    y_{k,i} = (1-a) y_{k-1,i} + d,    |d| <= theta a M_{k-1} + eps.

This is the "inverse increment with the current vector in the linear part":
we solve for y_{k-1,i} and the only place M_{k-1} enters is the error, where
(0') replaces it by (7/5) M_k. Then |d| <= (7/5) theta a M_k + theta a M_k
= (12/5) theta a M_k, and

    (1-a) |y_{k-1,i}| >= M_k - |d| >= (1 - (12/5) theta a) M_k.

Because (1-a)(1+a/2) = 1 - a/2 - a^2/2 <= 1 - a/2 <= 1 - (12/5) theta a
(as theta <= 1/8 gives (12/5) theta <= 0.3 <= 1/2), we get

    |y_{k-1,i}| >= (1 + a/2) M_k >= (1+kappa) M_k.

(Checked: `backward_growth_of_a_stable_row`.) The error at the previous
node is measured against M_{k-1}, which is not yet known to be small. That is
the point of Step 0: it is not needed to be small, only comparable.

**Step 3. No reversal.** Let c = 1+kappa > 1. Take case 1 at j, so
M_{j+1} >= c M_j > M_j > mu. If the maximum at j+1 were attained *only* in
stable rows, claim 2 at j+1 would give M_j >= c M_{j+1} >= c^2 M_j,
impossible for M_j > 0. So some unstable row attains it. Case 2 is the
mirror image. (Checked: `two_one_step_claims_cannot_reverse`.)

**Step 4. Chains.** Call a node *big* if M_j > mu. Every big node has its
maximum in some row, so is of type U or of type S (or both). Let j be big of
type U. By Step 3, j+1 is big of type U, and so on up to n. By induction
M_n >= c^(n-j) M_j. Likewise if j is big of type S, then all of 0,...,j are
big of type S and M_0 >= c^j M_j. (This induction was the named `sorry`
`induction_closed_forward_for_unstable_type`. Since 2026-12-17 it is shown with
`repeats`, see section 5; it is a one-line induction on
the length of the chain.)

**Step 5. Envelope and tube.** If j is big of type U, then by (N)
r0 >= M_n >= c^(n-j) M_j > c^(n-j) mu, so M_j <= r0 c^-(n-j) and also
n-j < ln(r0/mu)/ln c <= L. If j is big of type S, M_j <= r0 c^-j and j < L.
If j is not big, M_j <= mu. This gives claims 4 and 5. For the bound on L use
ln(1+x) >= x/2 on (0,1] with x = kappa = gamma/2: ln c >= gamma/4, so
L <= 4 ln(r0/mu)/gamma + 1. (J3.) QED.

Note that a node can be of both types (a valley of M). Then Step 4 puts
both chains through it, so n < 2L and the segment is short. Nothing is lost.

## 3. What (F) asks of the exact map (the join J1)

This is the hand join. The dictionary to note 184 section 3:

* y_j: normal displacement of the exact return orbit from z_*(t_j), in the
  eigenbasis there, with the large fixed weight on the fast coordinates.
  Rows: note 184 gives two expanding and two contracting directions in all,
  a fast pair (1 +- Delta sqrt 6) and a slow pair
  (1 +- Delta p^2 sqrt(Lambda) e(t)), with Delta = 2 pi a0 p^3 (note 183).
  The fixed factor is absorbed into the rates below. So U and S each
  hold one fast and one slow row.
* a_{j,i}: Delta (sqrt 6 + o(1)) on fast rows, Delta p^2 (sqrt(Lambda) e(t)
  + o(1)) on slow rows. Hence gamma = c_d p^5 with c_d depending on d
  through e(t) on the band, and Gamma = O(p^3) <= 1/8 for p small.
* d_{j,i}: three parts. (i) The coupling blocks. In the rows divided by
  their step size they are made smaller than theta times the gap by the
  weight (note 184: lower left block bounded, large weight on the fast
  coordinates; upper right block zero to leading order). (ii) The
  nonlinear remainder r(x,y) - r(x,0). It is quadratic in y, so its size
  relative to M is about C M. It needs C r0 <= theta gamma. **If r0 must
  shrink like p^5 to achieve this, nothing changes except the constant in
  r0/mu = p^-K**, since L depends on r0 only through ln r0. (iii) The change
  of basis from t_j to t_{j+1}, of size |t_{j+1}-t_j| M, tiny.
* eps: r(x,0) of size O_d(p^N) for any chosen N, plus the t-drift of
  z_* along the exact orbit. Take N > M_tube + 5 + log margin so that
  eps <= theta gamma mu with mu = p^(M_tube). The notes say "take the
  remainder small compared with p^(M+5)". This is the same condition.

Two points where a reader should check the note rather than trust the
lemma. First, the hypothesis is *relative to the row's own rate*. A row
error of size theta gamma M on the **fast** row (rate p^3) would be
harmless, but on a **slow** row it is the full budget; the fast-to-slow
coupling must be below theta p^5 M after weighting, and note 184 only says
the block is "bounded" in the divided rows and "can be made small". That
is a statement about the divided rows and is the right size, but it is
read, not checked. Second, the lemma needs (F) at *every* node of the
traverse, including nodes far from z_* in the stretch of M up to r0; it
does not use any smallness of M beyond (N).

## 4. What is and is not claimed

* The discrete Lemma is **proved** for any sequence with (F) and (N), any m,
  any split into U and S. The proof uses no property of the three-body map.
* The statement of note 184 is **correct as a discrete statement**, with the
  one reading above: "grows on the previous step" means going backward from
  the stable maximum at j, M_{j-1} >= (1+kappa) M_j. The backward
  assertion is **not** that the stable component is larger at j-1 than at
  j in the same row only, but that the *vector's* maximum is. It is true
  because row i alone gives it (Step 2).
* "Growth cannot reverse at the next node" is Step 3. It uses only that
  both one-step claims have factor c > 1.
* The backward step is where the note's error-absorption is non-trivial:
  the error is measured at the *previous* node. Step 0 handles it.
  The constant 7/5 is not special.
* Not claimed: that (F) holds. Not claimed: the second half of note 184
  section 5 (zero threshold, base error O(p^4)). That is a different leaf
  (`h5-two-sided-zero-threshold-decay`) and uses the Lemma with mu = 0 and
  eps = 0, which is **outside** this lemma's hypotheses (mu > 0 is used to
  absorb eps). With eps = 0 the same proof works for every mu > 0 and one
  lets mu tend to 0, since (F) with eps = 0 does not involve mu.

## 5. Checks

`uv run totum three_bodies/leaves/h5-hyperbolic-max-step.totum.py`
reports 16 theorems, 13 on assumptions and 2 on `sorry` (totum 0.6.0 and
main, 2026-12-17). They check: Step 0 (both row types), Step 1, (0'), Step 2,
Step 3, the node count algebra, ln(1+x) >= x/2 (J3, from the rate), and
since 2026-12-17 the chain induction of Step 4. The 2 `sorry` are the joins
J1 and J2. No float was used. The whole file is inequalities in exact
fractions.

Step 4 in the program. U and S are the largest unstable and the largest
stable row at a node, so the maximum sits in an unstable row when U >= S.
Forward (`a_big_unstable_node_starts_a_chain_up_to_n`): from a big node with
U >= S, each step takes (F) for the row that holds U and for the stable row
that holds the next S, and keeps U >= S, U > mu and U >= G, with G times
c = 1 + gamma/2 per node. Backward (`a_big_stable_node_starts_a_chain_down_to_0`):
from a big node with S >= U, each step takes (F) from the node before, with
its maximum Mn (Step 0: 3 Mn <= 4 (S + eps)), and keeps S >= U, S > mu,
S >= G. Two of its step facts, Un <= S and Sn >= (1 + gamma/2) S, are shown
from (F) by two one-step theorems. G after k nodes is M_j c^k (start and step
checked with a power of k). Read, not checked: the state after k steps is node
j + k (or j - k); (F) gives the step facts for the rows named; the two
one-step theorems apply at each step (their givens are what the step and the
induction hold).

## 6. Retry at totum ba63d6b4 (exp/log and encloses)

The log step was retried against the exp/log feature merged at totum
`ba63d6b4`. It stays a `sorry`. The feature gives `log P <= P - 1` and
monotonicity between two log atoms, but no lower bound on a log: no
`log P >= 1 - 1/P`, no `log(1/P) = -log P`, and no comparison with
`log 1 = 0`. Every route to `ln(1+x) >= x/2` needs one of them, so the
one-sided facts cannot reach it. `encloses` can certify the number
`log 2 >= 1/2` for one exact start and time, but not the claim for every
`x` in `(0,1]`, and it is not used in place of the claim. The exact
step-size bound reduces to `ln(1+gamma/2) >= gamma/4` and
`ln(r0/mu) >= 0`; its algebra is checkable, but both log facts are the
missing ones. J1 and J2 remain open, as before. See
[h5-hyperbolic-max-step.ba63d6b4-retry](h5-hyperbolic-max-step.ba63d6b4-retry.md)
for the probes, outputs and the named follow-up: a sound companion lower
bound `log P >= 1 - 1/P` belongs in totum as its own PR, with tests and
an ADR, and was not added here.

## 7. Closed at totum 0.4.0 (2026-12-16)

Section 6 is superseded. totum 0.4.0 has `increases` with `log` (ADR 58), the
mean value step that section 6 lacked. The file now shows `ln(1+x) >= x/2` for
every `x` in `(0,1]` from the rate of `ln(1+u) - u/2`, which is 0 at `u = 0` and
has the rate `1/(1+u) - 1/2 >= 0` on `[0, 1]`. totum 0.4.0 and main both accept
it, and `--proofs` checks it again from the written file. No checker was changed.

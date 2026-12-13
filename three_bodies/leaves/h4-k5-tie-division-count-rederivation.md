# h4-k5-tie-division-count-rederivation: the row count c = e - m on Sigma

Lemma `h4-k5-tie-division-count-rederivation` (kind: computation; tractability 2/5). It supplies
`S_count`, the join on which H-ROUND3 says the note-187 tie sign rests (k5, obligation (1)). It
serves the repair of [note 187](../notes/187-b-apsidal-reflection.md) sections 3-4 (H772, H773),
through node H7 (K5 tie sign) of [LEAF_B.md](../../LEAF_B.md). Program:
[the chemlean file](h4-k5-tie-division-count-rederivation.chem.py). Fourth attempt; it replaces the
third.

**Status: proved-conditional.** `strict_closed = false`. Result: for every listed note-187 row the
division count `e` and the real-time derivative count `m` are equal, so the common parity class is

    c = e - m = 0 (mod 2),

conditional on the read **NF** (the normal-form recursion) and, for the note-130 and note-181 rows,
on their source bracket counts (section 10.4). The parity `c = 0` is the claim; it is not a whole
derivation from the series alone, and the sections below say exactly which inputs are reads. Every
listed row that is nonzero doubles on `Sigma` in the real-time convention (section 7) -- the pair
factor `1 + q (-1)^(e+m)` is `2` -- conditional further on **M** and, for the radial row, on the
cross-leaf scalar question recorded in section 10.1. The cancel branch is not realised.

## What this attempt adds over the third

The third attempt proved `e = m = J` from a read it called **NF** ("the residue has the normal-form
shape") and reported the outcome as a named obstruction, asserting that the requested route
("re-derive the count from the Fourier/Hansen series, not reading the sums off") is *impossible in
principle*. This attempt makes three changes of framing, one of them a correction of the third
attempt's overstatement. It does **not** claim to have removed the read NF.

1. **Names the invariant `T`.** Given NF, the exact net count is the bookkeeping identity
   `e - m = T`, where `T` is the number of brackets in the residue's derivation that are **not**
   `f B` brackets (the "tide brackets": a bracket `{Z0, chi}` whose `Z0`-factor is a static tide,
   hence a multiplication, not a derivative). Section 4, machine-checked. This is a tautology of the
   recursion model -- `e` is the bracket count and `m` the `f B` count by construction -- not an
   independent derivation. Its content is the *interpretation* that a tide bracket is a
   multiplication, which is part of NF. Flipping the type of one bracket flips `e - m` by one, so
   `c = T mod 2` exactly, again given NF.
2. **Gets `T = 0` from the ORDER COUNT, without reading the `(e, m)` displays.** A machine-checked
   enumeration of note 129's two order inequalities shows that every row surviving at order `<= N`
   with no remaining tide (`b = 0`) and no inter-tide outer bracket (`d = 0`) has `T = 0`, and that
   the `b = 0`, `d = 0` rows are exactly note 129 section 4's table. So the count is **not read off
   the `(e, m)` display**: given the recursion, it follows from the order content through the order
   count, and the third attempt's "impossible in principle" was too strong **for this step**. The
   order count itself rests on reads -- the order rules and frequency bound **OR**, the three loss
   rules, and the bridge "a tide bracket exists only when `b > 0` or `d > 0`" (section 5) -- and it
   does not supply the recursion. What the series alone, without NF, cannot give is `e` and `m`;
   the order count gives `T`, which equals `e - m` only after NF. The honest summary is that the
   order count replaces the *display* read of `(e, m)` for note 129's rows by a read of the order
   rules, not that it removes the read.
3. **Derives the tie sign in one convention from the displayed formula** (section 6): on `Sigma`
   `N2 = 0` makes `e.g_sigma = N1/2` the same for both signs, so the `p`-th-power scalar does not
   enter the ratio; the sigma-dependence is only the division factor and the derivative/mirror, of
   ratio `(-1)^(e+m) = +1`.

The reads that remain are **NF**, the recursion's division bookkeeping (notes 126 section 1 and
129 sections 2-4), and the source bracket counts of the rows that are not note 129's: note 130
section 1 (`b = 0`) and note 181 sections 2 and 4 (the intrinsic `-A/(sigma i)` pair and the
basic-bracket count), together with the per-row pairs `(p0, s)` of `LISTED_ROWS` (section 10.5).
NF's "every bracket is fB" half is *checked* by the order count for note 129's rows rather than
read from the display (the order count itself consumes OR, the loss rules and the bridge); the
note-130/181 counts are read from their own tables. **M** (mirror/reality on Sigma) is used only
for the sign, and the doubling statement is conditional on it. No H node closes.

## 1. Statement

Fix unequal rational inner masses (`alpha != gamma`, `alpha + gamma = 1`), a positive third mass,
and the tilted transverse launch hypotheses of note 129 (1). Let `p` be a sufficiently large
selected prime of the reduction of note 124 section 4, and `j >= 0`. On `Sigma = Sigma_l u Sigma_n`
(the sigma-symmetric set of the Sigma leaf) call a **row** a signed term of the frequency-`sigma p`
part of `p^j J`, written at the constant launch point as

    kappa_sigma (sigma i)^(-e) D^m Phi_sigma(0),

where `e` is the number of divisions by the inner frequency `sigma p`, `m` is the number of
real-time derivatives `B0 = D` acting on the row function, and `kappa_sigma` is the row scalar.
The functions `Phi_sigma` are `R^2/G_sigma^3`, `R/G_sigma`, `1/R`, `C_sigma/R^3 + D Y3^2/R^5`,
`R^(2a-2)/G_sigma^a`, `R^(2a-1)/G_sigma^a`, `Q_sigma`.

**Lemma (S_count, parity form).** For every row of the lists of notes 129 (3), (4), 130 sections
1-2, 181 section 2 and 127 (1), the division count and the derivative count are equal:

    e = m,   hence   c = e - m = 0 (mod 2).

By the parity law (section 7), and conditional on **M**, each row's two signed terms therefore
**add** on `Sigma`; for the radial row this is subject to the scalar question of section 10.1,
where a companion leaf leaves open whether that row may be called "added".

## 2. Sources, with read status

| Source | Status |
| --- | --- |
| Note 74 sections 1 to 5 | **read** (order rules, frequency bound, Legendre generating function) |
| Note 122 section 2 | **read** (construction of `J`, `delta`, the Kepler operator) |
| Note 124 section 4 | **read** (prime reduction, selected primes) |
| Note 126 sections 1 and 2 | **read** (recurrence, `B0`, "with k brackets there are k divisions in total") |
| Note 127 sections 1 to 5 | **read in full** (formula (1); section 2: "Each bracket acts by `-A B0` and is paired with a division by `sigma i p`") |
| Note 129 sections 1 to 7 | **read in full** ((2), (3), (4); the one-bracket-per-division count of section 4) |
| Note 130 sections 1 and 2 | **read** (the row table, `A_a`, `B_a`, "retaining one extra derivative in the first row") |
| Note 181 sections 2, 4 and 5 | **read** (the three functions and "one extra derivative and its factor `-A/(sigma i)`", section 2; the bracket count of section 4: "with `j+1` divisions only basic brackets fit", the basic bracket being the outer `Z2`, `-A B0`) |
| Note 187 sections 2 to 4 | **read** (the apsidal family, `w = 0`, the pole comparison) |
| Sigma leaf `r2-g6b-sigma-symmetric-set-classification` | **read** (Theorem 1: `Phi_-(T) = Phi_+(-T)` on `Sigma`) |
| Leaves `r3-k5-tie-{cancel-branch-next-order, single-convention-derivation, reality-parity-principle, radial-scalar-frobenius-join, exact-finite-model-check}` | **read** |
| Murray and Dermott ch. 2 (Hansen expansion) | textbook; **used in place** for note 127's eccentric expansion, which the listed rows do **not** need |
| Notes 125, 128, 185, 186 | **not read here**; quoted through 129, 181, 187 (marked where load-bearing) |
| Silverman (1988), Wieferich infinitude | **quoted only**; nothing rests on either |

## 3. The Fourier/Hansen series names the functions and the order content

**The inner orbit is a two-mode Fourier series.** At the circular reference of note 129 the inner
relative position is `q = sum_sigma g_sigma e^(i sigma theta)`, `g_sigma = (1,-sigma i,0)/2`,
`theta` the inner mean longitude, `theta' = 1`. So the inner Kepler motion contributes only the
frequencies `sigma = +-1` at degree 1. The tide of multipole `l` is
`U = -c sum_l M_l R^(-l-1) P_l(Y.q/R)` (note 74 section 5).

**Frequency-`sigma p` part is one monomial (proved).** Put `G_sigma = Y.g_sigma`. Since
`Y.q = G_+ e^(i theta) + G_- e^(-i theta)`, the polynomial `P_p(Y.q/R)` has monomials
`x^n = ((G_+ e^(i theta) + G_- e^(-i theta))/R)^n`. The frequency of a term with `k` factors
`G_+` and `n-k` factors `G_-` is `2k - n`. This equals `+-p` only when `n = p` and `k in {0, p}`.
Hence the frequency-`sigma p` part of `P_p` is exactly `lambda_p (G_sigma/R)^p`, with
`lambda_p = binom(2p,p)/2^p`, and no lower monomial. The program checks it exactly for `p < 60`
and both signs; `lambda_p = 1 mod p` (Vandermonde + Fermat).

**What the series gives and does not give.** It names the row functions and fixes the multipole
content (`L`) of each row. It does **not by itself** give `e, m`, and the order rules **OR** that
turn `L` into the order count are a separate read (note 74 sections 1-3, note 129 section 2). The
third attempt concluded from this that the count is "impossible in principle" to obtain from the
series. That is too strong as a blanket statement: given the recursion, the order count (with OR)
gives `T = e - m` (section 5). Without the recursion it gives neither `e` nor `m`; so the honest
position is that the residual read is NF, not that the series is useless. The general eccentric
Hansen expansion is needed only for note 127's equal-mass eccentric rows, which are not the listed
rows of note 187; it is a named textbook use.

## 4. The bookkeeping invariant: `e - m = T`

**NF (read).** The exact Lie normalisation below the cutoff `7p/6` gives `H_i + Z0 + H1`, with every
coefficient through order `N = 2p+6+3j` integral at `p` except for divisions by frequencies `+-p`,
and

    chi = delta^-1 [ (1 - M) H1 + {Z0, chi} ],      f J = Z0 + M H1 - {Z0, chi}.

Here `M` is the mean in `theta`, `{f B, F} = -+ f B0 F` with `B0 = D` the real-time derivative
along the outer flow, and `delta = i sigma p` on the frequency-`sigma p` mode (note 126 section 1,
note 129 sections 2 and 4). Two facts the count uses, **stated in the sources** (this is one read):

* **one bracket per division.** note 126 section 1: "with `k` brackets there are `k` divisions in
  total, counting the initial one but none after the last bracket." note 127 section 2: "Each
  bracket acts by `-A B0` and is paired with a division by `sigma i p`." note 129 section 4: "every
  contribution with exceptional divisions starts with frequency `sigma p` in `H1` and passes
  through one bracket with `Z0` per division, including the last bracket."
* **each f B bracket is a derivative.** note 129 section 4: "All `f B` brackets follow exceptional
  divisions ... Each acts by `-B0` ... and each division is by `sigma i p` at the circle."

**The count (a bookkeeping identity of the model, given NF; machine-checked).** Expand
`chi = chi_0 + chi_1 + ...` by the number of brackets. The initial division acts on `H1` with no
derivative; each bracket step is `delta^-1 {Z0, .}` (one division plus one bracket); the final
bracket `-{Z0, chi}/f` carries one more bracket and no division. Writing `T` for the number of
brackets whose `Z0`-factor is a static tide (not `f B`, hence a multiplication, not a derivative),
and `J` for the total bracket count,

    e = J,   m = J - T,   hence   e - m = T,   exactly.

This is *definitional in the model*: `e` counts brackets and `m` counts `f B` brackets, so `e - m`
is the number of tide brackets by construction. The program checks only that this bookkeeping is
consistent; the mathematical content -- that residue brackets, divisions and derivatives are in
this correspondence at all -- is NF itself, and it is read.

The program builds the residue by this recursion with a chosen sequence of bracket types and checks
`e - m == T` over every sequence of length 1..4 (30 sequences) for two primes, both `sigma`, both
sign conventions (`net_count_is_the_tide_bracket_count`), and checks that flipping one bracket type
flips `e - m` by exactly one. When every bracket is `f B` it recovers `e = m = J`
(`recurrence_pairs_every_division_with_one_flow_derivative`). So `c = T mod 2`: **the parity class is
the tide-bracket count.** The third attempt's "`e = m`" is the case `T = 0`.

**Why the residue alone cannot give the count (recorded, not the obstruction).** A residue `p^j J`
is a *function* of the launch state; a function does not remember its derivation. The program's
toy `F = 1 + tau + tau^2 = D^0 F = D^1 Phi` (with `Phi = tau + tau^2/2 + tau^3/3`) carries two
derivative counts. So `c` cannot be read off the final residue; it is fixed by the recursion. This
is a limit on *reading*, not on the *derivation*: section 5 supplies `T = 0` for note 129's rows
from their order content, given NF. It does not supply NF, so the count is not yet free of that
read.

## 5. The order count gives `T = 0` for note 129's rows, without reading their `(e, m)`

Note 129's section 2 bounds every possible contribution by two inequalities: the survival condition
`J0 + b >= j + loss` and the order bound `2L + 2r + 6b + 3J0 + d + 5a <= 2p + 6 + 3j`, where `r` is
the number of tides in the initial component, `b` the number of remaining tides, `a` the Taylor
degree, `k <= b+a` the jet degree, `L` the multipole sum, `J0` the number of `f B` brackets, `d` the
outer brackets between two tide-bearing terms, and `loss in {0,1}`. Subtracting
`3(J0 + b - j - loss) >= 0` gives note 129's (2),

    2r + b + 3a + 2(L - p + b + a) + 3 loss + d <= 6.

**A tide bracket exists only when `b > 0` or `d > 0`** (a remaining tide `b` is used "singly as a
mean term of `Z0` in one of the brackets following a division", note 129 section 3; `d` counts
inter-tide outer brackets). So the note-129 rows have `T = 0` exactly when `b = d = 0`.

**The enumeration (machine-checked).** The program lists every integer row `(r, b, a, k, L-p, J0-j,
d, loss)` with `order <= N` under the stated hypotheses (including the three loss rules of note 129
section 3) and finds, for `p in {101,103,107}` and `j = 3..8`, that the rows with `b = 0` and
`d = 0` are **exactly** note 129 section 4's table:

    r   b   a   k   L     J0    d   loss   order
    1   0   0   0   p     j+1   0    1     N-1     (the radial main row, note 129 (3))
    1   0   0   0   p+2   j     0    0     N       (note 129 (4))
    3   0   0   0   p     j     0    0     N       (note 129 (4))

and that every other surviving row has `b >= 1` (note 129 section 3's cases). So every note-129
listed row has `b = d = 0`, hence `T = 0`, hence `e = m`, hence `c = 0`. This uses the order
content through the order count; **the `(e, m)` displays are not read for the count**
(`the_notes_order_count_leaves_no_tide_bracket`). The order count's own inputs are reads, however,
and they are named next -- so this replaces one read (the display) by others; it does not remove
the read.

**The order count's inputs are reads.** Three inputs are taken from note 129 and are not
consequences of the Fourier/Hansen series checked in section 3:

* **OR**: the order rules and the rotation-frequency bound of note 74 sections 1-3 and note 129
  section 2 (a degree-`l` tide has order `2l+2`; the outer/inner/`f B`/Taylor bracket costs
  `1,0,3,5`; frequencies obey `|h| <= (angular degree) + k`). These fix the two inequalities the
  enumeration runs on.
* **The loss rules**: `loss = 1` for `r = 1, L <= p` and for `r = 2, L = p, k = 0`, else `0`
  (note 129 section 3). Without them the `b = 0, d = 0` set is larger.
* **The bridge**: "a tide bracket exists only when `b > 0` or `d > 0`". This is asserted in
  section 5 above from note 129 section 3 (a remaining tide is used as a mean term of `Z0`), not
  proved by any program here. It is the step that turns "no remaining tide and no inter-tide outer
  bracket" into `T = 0`.

Given these reads and NF, the note-129 count follows. The enumeration itself (the arithmetic that
the surviving `b = 0, d = 0` rows are exactly note 129's table) is machine-checked; the three
inputs it consumes are reads.

**The enumeration is complete, not a sample.** Every term of (2) is a non-negative integer (the
parenthesis `L-p+b+a >= 0` by note 129), so (2) bounds `r <= 3`, `b <= 6`, `a <= 2`, `d <= 6`,
`0 <= L-p+b+a <= 3` and `k <= b+a`; the order bound and survival bound fix a bounded interval for
`J0-j`. Once written in the offsets `L-p` and `J0-j`, none of these ranges depends on `p` or `j`.
The program repeats the search at `p in {101,103,107}`, `j = 3..8`, but the boundedness is the hand
argument that makes it exhaustive for every `p, j`. This is what licenses the word "proved" below
for the enumeration, given its three read inputs.

**The note 130 and note 181 rows, by their own bracket counts (read).** The note 130 rows at
`a > 0` have `b = 0` in its own complete list (section 1: `b = 0`, `J0 = j+1` with `loss = 1`, or
`J0 = j` with `loss = 0`), so they have no tide bracket either. The note 181 transition rows are
not rows of note 129's inequality (its `b` there is the arc exponent). Their count is note 181
section 4: at the minimum degree "with `j+1` divisions only basic brackets fit", the basic bracket
being the outer `Z2`, `-A B0`; the one intrinsic extra `B0` of rows two and three is paired in
section 2 with its factor `-A/(sigma i)`, i.e. one more division. That is a **read of note 181**,
recorded here so it is not mistaken for a consequence of the note-129 enumeration. Both are `f B`
brackets, each with its division, so `T = 0` and `e = m` for these rows too. Hence every listed
row of the lemma has `c = 0`; only the note-129 rows get it from the order count alone.

**The `b >= 1` rows.** They are killed by the mean-quadrupole ideal of note 129 section 3 (a
remaining tide must be the mean quadrupole, which preserves the ideal of functions vanishing at
zero eccentricity). That is a **read join ID** (note 129 section 3, last paragraph). It is *not*
needed for the note-129/130 listed rows, which all have `b = 0`; it is needed only to rule out a
competing row of the radial derivation and is the concern of the companion leaf
`r3-k5-tie-radial-scalar-frobenius-join`.

## 6. The tie sign in one convention

**The scalar is sigma-free on Sigma (proved).** On `Sigma`, `N2 = 0` (Sigma leaf Theorem 1), so
`e.g_sigma = (N1 - sigma i N2)/2 = N1/2` is the **same** for `sigma = +-1`; the `p`-th-power scalar
`(e.g_sigma)^p` therefore does not enter the ratio `kappa_-/kappa_+`
(`sigma_scalar_is_independent_of_sigma_on_the_symmetric_set`, checked as an identity in `(N1,N2)`
over the Gaussian rationals; off `Sigma` the two differ by `-i N2 != 0`).

**The ratio (proved).** In note 129's own real-time convention every signed term is
`kappa_sigma Phi_sigma(T)` with `Phi_sigma(T) = D^m[f_sigma(Y(T))]`, `D = d/dT` the real-time
derivative, and the scalar `kappa_sigma` holds the division factor and the Fourier coefficient.
Writing the division bookkeeping once, each division by `sigma i p` contributes `-1/(sigma i)` and
`-1/(sigma i) = sigma i`, so the factor for `e` divisions is `(i)^e` for `sigma = +1` and
`(-i)^e` for `sigma = -1`, ratio `(-1)^e`. On a mirror-even row (section 7) the function satisfies
`Phi_-(T) = Phi_+(-T)`, so `D^m Phi_-(0) = (-1)^m D^m Phi_+(0)`, ratio `(-1)^m`. The ratio is
therefore `(-1)^(e+m)`, and with `e = m` (section 5) it is `+1`: the two signed terms **add**. This
is the whole tie sign in one convention; the double reading of the earlier round ("two independent
sigmas") is one sign seen from two sides (division sign times chain-rule sign `= 1`, the leaf
`r3-k5-tie-single-convention-derivation`).

**The bare-primitive obstruction (recorded).** The first-principles "integral of a force"
`integral(E F) = E sum_m (-1)^m (i w)^(-m-1) F^(m)` has `m+1` divisions and `m` derivatives -- the
odd count `T = 1`. The program checks the telescoping identity exactly
(`a_bare_primitive_would_have_one_more_division_than_derivative`). If that were the residue's count,
`c = 1` and every listed row would cancel (the cancel branch, section 8). The normal form does
**not** have it: the first division acts on `H1` with no derivative and the final bracket supplies
one derivative with no division, so the two unbalanced steps give `T = 0` (join NF).

## 7. The doubling criterion, the mirror parity, and the tie on Sigma

**M (read, proved in the Sigma leaf).** Split a row into a **base function** `Phi_sigma` and the
extrinsic derivatives `D^m`. On `Sigma`, for a **G-row** whose base function carries `G_sigma`
(rows 1, 2, `A_a`, `B_a`, and the `C_sigma/R^3` part of the order-six row), `Phi_-(T) = Phi_+(-T)`
(Sigma leaf Theorem 1); for a sigma-free even part (the radial row, and the `D Y3^2/R^5` part),
`Phi_- = Phi_+` with `Phi_+` even. Then a G-row gives `D^m Phi_-(0) = (-1)^m D^m Phi_+(0)`, while an
even part has `D^m Phi_+(0) = 0` for odd `m`, so only even `m` count and the ratio `(-1)^e` equals
`(-1)^(e+m)`. The pair sum of either part is

    (1 + q (-1)^(e+m)) kappa_+ (i)^e D^m Phi_+(0),

with `q = kappa_-/kappa_+ = 1` on `Sigma` (real scalars). With `e = m` the factor is `1 + q = 2`, so
every listed row that is nonzero doubles (`pair_factor_is_one_plus_q_times_minus_one_to_the_e_plus_m`,
`even_net_count_doubles_and_odd_net_count_cancels`) -- conditional on M, and for the radial row on
the scalar caveat of section 10.1, where a companion leaf does not yet call that row "added".

**The mirror parity is part of the criterion (scope).** The factor `(-1)^(e+m)` is for a
**mirror-even** base function; for a **mirror-odd** one, `Phi_-(T) = -Phi_+(-T)`, the companion
factor is `1 + q (-1)^(e+m+1)`. So "`c = e - m`" is the doubling criterion only for mirror-even
rows, and a mirror-odd row can have `e - m` odd yet still double. The note-187 rows are all
mirror-even under the split above; the note-126 (3) vector row `g_sigma.V` is mirror-odd, its
`(e, m)` parities differ (the display `(sigma i)^(1-j)` against `B0^j` gives `e - m` odd, while the
reality leaf `r3-k5-tie-reality-parity-principle` section 5 reads `e + m` even), and it doubles by
the companion factor regardless (`a_vector_row_with_odd_mirror_is_outside_the_common_class`). It is
**not** a listed row of this leaf; the differing readings of its `(e, m)` are a residual, not used
here.

**Independent confirmation.** The reality-parity leaf
([r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md)) settles the same sign
**without any count**: the clock `J` is `T`-even and `O(3)`-invariant, so `J_{-p} = J_p o T`; at a
symmetric launch `T x0 = g x0` and reality make the pair `2 J_p`. Its Corollary D recovers the
per-row ratio `r = kappa_-/kappa_+ = (-1)^(e+m)`, which with the counts of this leaf is `r = +1`. So
the two routes agree, and the count is the bookkeeping that makes the per-row form of the
reality-parity statement hold. That leaf rests on its own reads T, K, Id (and W), so it does not
remove this leaf's NF; it does mean `S_count` is not the only route to the sign -- it is the route
note 187's per-row pole comparison needs.

## 8. Degenerate launches, `N1 = 0`, and Wieferich primes

1. **The degenerate launches are the apsidal corners `n l = 0`, and `Sigma` is such a corner.**
   `Sigma_l` has `l = 0` and `Sigma_n` has `n = 0`, so on `Sigma` the note-187 lower bound
   `|n l| >= m_y` fails and `n l = 0`. But the count `e = m` is a **structural** identity of the row
   shape (sections 4 and 5): it does not depend on the launch, the eccentricity, the tilt or `n l`.
   So the degenerate launches are **not discarded**; the tie on them is decided by the same parity.
2. **The `N1 = 0` and Wieferich cases do not touch the count.** The radial scalar's
   `c_+ - c_- = -i c (M_p/p) e_1(t^p)`
   ([r3-k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md), (R)) is
   zero when `N1 = 0` (every prime) or at Wieferich primes (`p = 1093` for `alpha = 1/3`). These
   conditions make the radial **scalar** present or absent; they do not change `e, m`, which are
   fixed by the bracket count. The order-six contradiction survives `N1 = 0` with the fifth-order
   pole `n l N2/(4i)` ([r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md)).
   The `A_a` scalar being `== 0 mod p`
   ([r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md)) removes a row but not
   the class `c = 0` of those that remain.

## 9. Consequences for note 187, in both branches

1. **Verdict D on `Sigma` (the realised branch).** Every listed row doubles (conditional on M and,
   for the radial row, on section 10.1). The sigma identity of
   the Sigma leaf section 6 reads `al f3 + be f1 + ga f0 = const` with `(e1,e2,e3) = (2,2,2)`; by
   the pole comparison ([r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)
   part (i)) this forces `al = be = 0`, and by note 181 section 5 (`c1, c2` not both zero) it is
   impossible. So note 187 sections 3-4 runs on **one** quadratic `G = F` with its listed scalars;
   `Sigma` is not an exception. This leaf supplies `S_count` only; closing note 187 also needs the
   pole comparison, the radial-scalar shape, the `A_a` exclusion and N181.
2. **The cancel branch is not realised, and what it would be.** The premise `c = 1` for the listed
   rows is **false**. Were it true, every listed row would cancel, and the consequences of
   [r3-k5-tie-cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md) would hold: note 187
   sections 3-4 would have **no** argument on `Sigma` through difference 6, the order-six pole
   would be `16 i A n l` (not `8 A (n^2 - l^2)`), and since `n l = 0` on `Sigma` that pole would
   vanish, the first survivor being `B0` of a listed function at difference `>= 7`
   (`order_six_pole_doubling_gives_8A_n2_minus_l2_and_cancel_gives_16_i_A_nl`, checked exactly over
   the Gaussian rationals). **`c = 0` is shown, so note 187 has its argument on `Sigma`; the cancel
   branch is the correct consequence of a premise that is not met.**

## 10. Cross-leaf residuals (recorded, not settled here)

1. **The radial-row scalar phase.** The exact-model leaf
   ([r3-k5-tie-exact-finite-model-check](r3-k5-tie-exact-finite-model-check.md) section 5) reads the
   radial **signed-time** scalar difference as purely imaginary and flags the radial row as "cannot
   be called added" until the phase is rederived. In note 129's real-time convention the ratio is
   `+1` (section 6); the single-convention leaf shows the two conventions differ by no net sign.
   This is a cross-leaf tension on the **scalar**, not on the count.
2. **The `J`-offset in the displays.** The source displays use `j` with different offsets (note 129
   (3) `j+1`, (4) `j`; note 181 section 2 row 1 `j+1`). The offsets set `J = e = m` and are read;
   the parity does not see them (section 5 gives `T = 0` directly).
3. **ID, OR, AR, W0.** The `b >= 1` rows (section 5), the order rules and frequency bound used by
   the enumeration (note 74 sections 1-3, note 129 section 2), the algebraic descent arc (note 124
   section 4), and `w = 0` on the arc (note 187 section 2) are reads of the companion leaves. None
   is needed for the count of the listed rows, which have `b = 0`.
4. **The note-181 transition-row count.** Rows one and two of note 181 section 2 get `e = m` from
   note 181 section 4 (only basic outer `Z2` brackets at the minimum degree) together with section
   2's intrinsic pair ("one extra derivative and its factor `-A/(sigma i)`"). Both are **reads of
   note 181**, not consequences of the note-129 enumeration. They do not affect the parity: each is
   an `f B` bracket paired with one division, so `T = 0`. This is the one place where the count of
   a listed row rests on a read other than NF; it is the same class of read (the normal-form
   bookkeeping of a source display), and it is listed in the source table.
5. **The per-row pairs `(p0, s)`.** `LISTED_ROWS` hard-codes, per row, how many intrinsic divisions
   `p0` and intrinsic derivatives `s` the display carries: `(0,0)` for row 1, the radial row, the
   order-six row, `A_a` and the note-127 row; `(1,1)` for row 2 and `B_a` (note 181 section 2's
   "one extra derivative and its factor `-A/(sigma i)`"). The parity `c = p0 - s` is then
   arithmetic, but the pairs themselves are a **read of the displays** (note 129 (3),(4), note 130
   section 2, note 181 section 2). This is the same read NF makes at the row level; the order count
   does not supply it (it supplies `T = 0`, which is consistent with `p0 = s` but does not by
   itself distinguish `(1,1)` from `(0,1)`). For row 2, the row the task highlights, the parity is
   therefore read, not derived.

## 11. What is proved, and the precise obstruction

| Claim | Verdict |
| --- | --- |
| frequency-`sigma p` part of the degree-`p` tide is `lambda_p (G_sigma/R)^p` (circular) | **proved** (identity; checked `p < 60`) |
| `lambda_p = 1 mod p` | **proved** (Vandermonde + Fermat; checked) |
| the invariance `e - m = T` (tide-bracket count), and `c = T mod 2` | **proved as a bookkeeping identity of the model, given NF** (exact recursion model; all bracket sequences length 1-4); its content is NF's bracket-to-(division, derivative) interpretation |
| given NF, the `f B`-only recurrence gives `e = m = J` for every `H`, signs, `sigma`, `p` | **proved** (exact algebra, `j = 0..5`) |
| the order count leaves `b = d = 0` (hence `T = 0`) for note 129's rows at order `<= N` | **proved by exhaustive case check from (2)**, independent of `p, j`, reproducing note 129 section 4 -- **given the reads OR, the loss rules and the `b = d = 0 => T = 0` bridge** (section 5) |
| the note 130 rows (`b = 0`) and note 181 rows (basic brackets only) have `T = 0` | the `b = 0` is **read** from note 130 section 1; the basic-bracket count is **read** from note 181 section 4 |
| the presentation lemma `c = p0 - s`; `(p0,s) = (0,0)` or `(1,1)` for the listed rows | **algebra proved**; the pairs `(p0,s)` are **read** from the displays (note 129 (3),(4), note 130 section 2, note 181 section 2) |
| the scalar `(e.g_sigma)^p` is sigma-independent on `Sigma` (`N2 = 0`) | **proved** (identity in `(N1,N2)`) |
| the pair factor `1 + q (-1)^(e+m)`; `e = m` doubles, `e = m+1` cancels; mirror-odd companion | **proved** (sign algebra) |
| the order-six pole dichotomy `8A(n^2-l^2)` vs `16 i A n l = 0` on `Sigma` | **proved** (exact algebra) |
| the bare-primitive count `T = 1` is not the normal-form count | **proved** (telescoping identity, and the recursion's first/last steps) |
| the residue does not determine the count | **proved** (toy two-representation witness) |
| the normal-form recursion NF: the residue is built division-per-bracket | **read** (the one obstruction to strict closure) |
| the note-130 `b = 0` and note-181 basic-bracket counts (the non-note-129 rows) | **read** (their own tables; recorded in section 10.4) |
| the `b >= 1` rows vanish (ID) | **read** (not needed for the listed rows) |
| the mirror/reality on `Sigma` | **read** (Sigma leaf, note 187 section 2) |

**What is proved.** The parity `c = e - m = T = 0` for every listed row, *conditional on NF and the
source reads named above*: from NF, the recursion bookkeeping and the order count (with OR, the
loss rules and the bridge) for note 129's rows; from NF, the per-row `(p0,s)` pairs and the source
bracket counts (note 130 section 1, note 181 sections 2 and 4) for the note-130/181 rows. The
proved content is the arithmetic; the premises NF, OR, the loss rules and the row pairings are
reads. This makes the cancel branch of section 9.2 the consequence of a premise (`c = 1`, i.e.
`T = 1`) that is excluded on these premises, so note 187 has its argument on `Sigma` once NF is
discharged. The doubling headline additionally needs M (and, for the radial row, section 10.1).

**The precise obstruction to strict closure.** The one input the count cannot supply for itself is
the **recursion** -- that the residue is built by `chi = delta^-1[(1-M)H1 + {Z0,chi}]`,
`f J = Z0 + M H1 - {Z0,chi}`, so that each bracket sits inside one `delta^-1` and each `f B`
bracket is one `-B0`. This is the read **NF** (notes 74, 126 section 1, 129 sections 2-4). It is
the same obstruction as the third attempt's NF. What this attempt adds is that for note 129's rows
the "all brackets are `f B`" half is checked by the order count rather than read from the display
-- but the order count consumes its own reads (OR, the loss rules, the bridge), so this trades one
read for others rather than shrinking the read to nothing. The "count" half is merely the
bookkeeping identity `e - m = T`. The note-130 and note-181 rows still need their sources' bracket
counts and the per-row `(p0,s)` pairs as reads (sections 10.4, 10.5). Re-deriving NF from
Newton's equations would close this leaf's count; that is the CORE leaf's join **Id** with its
row-table companion, and it is a finite normal-form computation, not a new proof strategy.
Until then:

* **count `c = e - m = 0`:** conditional on **NF**, on OR and the loss rules and the
  `b = d = 0 => T = 0` bridge (section 5), on the per-row `(p0,s)` pairs (section 10.5), and on
  the note-130/181 bracket-count reads (section 10.4).
* **doubling `2`:** conditional on those and **M**, and for the radial row on section 10.1.

The count's one `sorry` is **NF**; **M** is a `sorry` for the doubling headline, not for the
count. No third `sorry` stands for the parity arithmetic itself; the remaining inputs are read
source tables and rules, named in the table above and in sections 5 and 10. No H node closes;
`strict_closed = false`.

## 12. Program and checks

```
uv run chemlean three_bodies/leaves/h4-k5-tie-division-count-rederivation.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-division-count-rederivation.chem.py
```

- `chemlean` reports: `not finished (19 theorems; resting 2 on sorry)`.
- `--sorries` lists exactly **NF** (`normal_form_pairing`) and **M** (`mirror_reality_on_sigma`).
  NF is the `sorry` the count rests on; M is the `sorry` for the doubling headline, not for the
  count. No third `sorry` stands for the parity arithmetic: the Fourier/Hansen identity, the
  bookkeeping identity `e - m = T`, the recurrence pairing, the order-count enumeration, the
  presentation algebra, the sigma-free scalar, the mirror-parity law, the order-six pole dichotomy,
  the bare-primitive obstruction and the representation-ambiguity witness are all proved by the
  prover. The order count's inputs (OR, the loss rules, the bridge) and the note-130/181 bracket
  counts and per-row `(p0,s)` pairs are reads, not steps of this program (sections 5 and 10).
- `ruff check` and `ruff format --check` pass on the program.

I did not run the full test suite, `ruff` on the whole repo, or `--sorries` on
`general_theorem.chem.py` (full-repo checks belong to the final judge). Only the two assigned files
were written; no round-1/2/3 leaf, chemlean, or other worktree was touched; nothing was committed.

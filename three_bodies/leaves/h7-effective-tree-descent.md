# H7 effective tree descent: the finite-tree implication

Serves H7 and audits section 4 of
[h7-effective-threshold-or-impossibility](h7-effective-threshold-or-impossibility.md).
Result: **a conditional hand proof of the finite-tree implication, not an
unconditional H7 proof.** The tree is exhaustive and computable if a specified
search for a node certificate halts at every irreducible node. No minimal
variety and no infinite bad sequence are used. The no-arc argument and the
local algebra that should prove that the search halts remain open here.

## Joins made by reading (no program checks these)

1. The polynomial identities defining the adjoined variety, boundedness of its
   real locus, linear growth of the degrees of the series coefficients, and the
   uniform height estimate are quoted from note 125 sections 1 and 5. The
   additional reciprocal coordinates in notes 126, 129, 130, 181 and 186 are
   quoted from the passages listed below. I did not recompute the physical
   series or its heights.
2. The existence of the local unit and the global pair `d_1,h` is quoted from
   note 125 sections 3 to 5. I read that argument, but did not independently
   verify every commutative-algebra or Puiseux-series step. It is not promoted
   to a proved theorem here.
3. The dimension and degree bounds for primary decomposition and hypersurface
   intersection are standard commutative algebra/Bezout statements. No
   external algebra source was opened in this audit, so they remain named
   dependencies rather than verified chemlean facts.
4. Primary decomposition, ideal membership, Hilbert-function computation and
   rational linear algebra are treated as exact algorithms over `Q`. This is an
   algorithmic dependency, not a claim that chemlean implements them.
5. This note does not assume that any quoted no-arc or Bezout claim has been
   proved in this repository.

## Sources actually read

* All of `h7-effective-threshold-or-impossibility.md` and its chemlean file.
* Note 125, all sections.
* Note 126, all sections.
* Note 129, sections 5 and 6.
* Note 130, sections 3, 4 and 5.
* Note 181, the opening and section 1, through the arc hypotheses at equation
  (1).
* Note 186, sections 1 to 4.
* Note 187, section 5.

No GMPS source is cited in the target leaf or in those notes, so no GMPS source
was used or opened. Note 124, note 122, the Stacks lemmas and a textbook Bezout
reference were not opened here. Statements taken from them through the notes
are labelled as quoted.

## 1. The exact missing implication

It is useful to separate two assertions which section 4 of the target leaf
runs together.

**Node Search (NS).** There is one algorithm which, given a prime ideal over
`Q` defining an irreducible node `A`, halts with either

* a positive computable lower bound for `s` on the real family on `A`, or
* a polynomial `P_A` nonzero modulo `I(A)`, a positive computable `s_A`, and an
  integer `K_A`, such that every point of the real family lying on `A`, bad
  through order `K_A`, and satisfying `0<s<s_A`, also satisfies `P_A(x)=0`.

**Finite Tree (FT).** From a finite rational presentation of the adjoined
variety `W`, NS computes a finite tree and numbers `K_0,s_0`. Every point of
the real family which is bad through order `K_0` and has `0<s<s_0` reaches a
leaf, and every leaf excludes such a point.

The new implication proved below is

    exact commutative algebra + uniform truncation/height bounds + NS  =>  FT.

The proposed no-arc theorem is needed to prove NS, not to prove the induction
from NS to FT. A computable threshold therefore requires both the local
existence argument and its conversion into a halting global certificate
search. Merely saying "search for `b`" does not by itself prove NS.

## 2. Fixed data and a precise bad-point hypothesis

Let `W` be a closed `Q`-subvariety of affine space with coordinate ring
`Q[W]`, and let `s` be one coordinate. Let `X` be the set of lifted real points
coming from the permitted inputs. Assume the following uniform data.

**(W1) Presentation and boundedness.** A finite rational generating set for
`I(W)` is computable. Every coordinate is bounded on `X` by a computable
constant, and `0<s<s_max` on `X`. Every fixed polynomial in the coordinates is
therefore bounded too. In particular, if `s` is a unit in `Q[A]` with an
explicit polynomial representative for `s^{-1}`, then `s` has a computable
positive lower bound on `X cap A`.

**(W2) Truncation.** The coefficients `J_j` are computable polynomials with
rational coefficients. For each requested order `K`, there are computable
constants `E_k` such that a point bad at order `K` obeys

    |F_<k(x)| <= E_k s(x)^k          (k <= K-3).                    (B)

This is the one-point Step 0 of the target leaf. It needs no sequence. The
shift by three can be replaced by any other fixed computable shift without
changing the argument.

**(W3) Height.** There are computable functions which, given a nonzero
rational polynomial `P` of degree `l`, produce `kappa_P>0` and a computable
positive threshold `sigma_P`, with one computable `C` fixed for the whole
family and independent of `P`, such that at every `x` in `X` with `s(x)<sigma_P`,

    P(x) != 0  =>  |P(x)| >= kappa_P s(x)^(C l).                  (H)

The number-field degree used here must be uniform over the whole input family.
This is quoted from the height joins, not re-proved.

The real points on the `Q`-irreducible components of `W` cover `X`, because
the components are defined by prime ideals over `Q` and their union is `W`.
This is the first place where exhaustive coverage is checked.

## 3. What the proposed node search must actually find

Suppose `A` is irreducible over `Q`, has dimension `d>=1`, and `s` is neither
zero nor a nonzero constant on `A`. Write `F=sum s^j J_j` formally.

If `s` is a unit in `Q[A]`, W1 supplies the first alternative of NS. Otherwise
note 125 proposes a finite list of minimal primes over `(s)` and an integer
`b>=0`, together with `d_1,h` in `Q[A]`, such that

    d_1 F_<(b+1) = s^b h     in Q[A],
    dim Q[A]/(s,h) <= d-2.                                      (N)

Here `h=0` and `b=0` are allowed when the list is empty. The local-unit
assertion is what guarantees a common `b`; no minimality of `A` among bad
sequence points occurs in this statement.

For `k>=1`, define `h_i=d_1 J_(b+i)`. At a point satisfying (B) through order
`b+k`, the exact identity

    d_1 F_<(b+k) = s^b (h + sum_(i=1)^(k-1) s^i h_i)

gives computable constants for

    h + sum_(i=1)^(k-1) s^i h_i = O(s^k).                         (E)

All the coefficients and polynomial degrees on the left are known. No
sequence point is needed for (E).

A proposed certificate search can now be made precise.

1. Enumerate tuples `(b,d_1,h)` of rational data. Test the displayed ideal
   identity and the dimension inequality (N) exactly. The quoted sections 3 to
   5 of note 125 are the proposed proof that this enumeration eventually finds
   a tuple.
2. For successive `l`, put `k=floor((C+1)l)+1`. Compute the fixed
   degree-nonincreasing reductions modulo `(s,h)` and iterate (E) exactly as in
   note 125 section 6. This gives a computable rational linear map from
   polynomials `P` of degree at most `l` to their remainders
   `R_0,...,R_(k-1)`, with

       P = sum_(j<k) s^j R_j + O_P(s^k)                           (D)

       at every point satisfying the required truncation estimates. The
       constant in `O_P` is computed from the input family bounds, the chosen
       certificate, and the linear coefficients of `P`.
3. Compute a rational kernel vector for the vanishing of all `R_j`, subject to
   `P` not lying in `I(A)`. The Hilbert-function comparison in note 125
   predicts that such a vector eventually occurs. An actual dimension
   computation at each `l` gives a stopping test; no asymptotic constant has
   to be known in advance. If the only solution is a nonzero constant modulo
   `I(A)`, retain it: it will give an empty intersection, which is a valid
   terminal contradiction.
4. Compute the multiplier `M_P` in `|P(x)|<=M_P s^k` from (D), and use (H).
   Since `k>Cl`, choose a positive rational `s_A` smaller than `sigma_P`, than
   any explicit threshold needed for (B), and than
   `(kappa_P/M_P)^(1/(k-Cl))` (with an arbitrary positive `s_A` if `M_P=0`).
   Then `0<s<s_A` makes the upper bound smaller than the nonzero lower bound,
   forcing `P(x)=0`. Take `K_A=b+k+3`.

This is an algorithm, but its termination is not proved merely by writing it
down. Step 1 needs the local-unit/no-arc theorem and the correctness of the
quoted global reduction. Step 2 needs the Hilbert-function comparison for
`d>=2`; in `d=1`, (N) makes `(s,h)` the unit ideal, the remainder space is zero,
and a nonzero constant `P` supplies the contradiction. These are exactly the
remaining parts of NS.

## 4. Finite-tree lemma and proof

**Lemma FT (hand proof).** Assume W1 to W3 and NS. Start with the finite list
of `Q`-irreducible components of `W`. At a nonterminal node `A`, run NS. If it
returns a lower bound for `s`, make `A` a leaf. Otherwise compute all
`Q`-irreducible components `B` of `A cap V(P_A)` and make them the children of
`A`. Recurse. Define `K(A)` and `s(A)` recursively as the maxima and minima at
`A` and its descendants. The resulting tree is finite, its data are computable,
and no `x` in `X` with `0<s(x)<s(W)` is bad through order `K(W)`.

**Proof.** At a nonterminal node, `P_A` is nonzero in the domain `Q[A]`. Krull's
principal ideal theorem therefore gives every child dimension at most
`dim(A)-1`. If `P_A` is a nonzero constant, there are no children and the node
is terminal. Bezout for an irreducible affine variety and a hypersurface gives

    sum_B deg(B) <= deg(A) deg(P_A).                              (Z)

The sum is over the finitely many `Q`-irreducible components. Thus each node
has finite width. Every strictly descending chain has length at most
`dim(W)+1`. Konig's lemma is not needed: each individual path terminates by
dimension, and every node has a finite computed list of children. Equivalently,
induction on `dim(A)` constructs the whole finite tree. Equation (Z) controls
the aggregate degree along every edge; no global bound on the degrees `P_A` is
needed for termination.

For exhaustiveness, induct on `dim(A)` with the following statement: every
`x` in `X cap A` with `0<s(x)<s(A)` and bad through order `K(A)` is already
excluded. If `A` is a leaf, NS or the zero-dimensional calculation below gives
the exclusion. Otherwise NS and the same bad-point hypothesis give `P_A(x)=0`.
Hence `x` lies on some child `B`. The order and smallness hypotheses at `A`
imply those at `B`, since `K(A)>=K(B)` and `s(A)<=s(B)`. The induction
hypothesis excludes `x`. Starting at the root components covers every point of
`X`, which proves the lemma. No infinite subsequence, Zariski closure of a bad
sequence, or minimal-dimensional variety is selected. QED.

The base cases are explicit.

* **Dimension zero.** A zero-dimensional `Q`-irreducible component is a finite
  Galois orbit of algebraic points, not necessarily one `Q`-rational point.
  Exact elimination computes the finitely many possible values of the
  coordinate `s`. Zero values cannot occur on `X`; take `s_A` below the least
  positive absolute value of the nonzero values. There are finitely many root
  components, so their minima are computable. This uses exact real-algebraic
  comparison, not uncontrolled floating point.
* **Constant `s`, positive dimension.** Constancy means `s-c in I(A)` for some
  algebraic constant `c`. Such a constant need not be rational: for example, a
  `Q`-irreducible variety may have coordinate field `Q(sqrt(2))`. Exact
  elimination computes `c` and its minimal polynomial. Zero `c` is excluded by
  W1, and nonzero `c` gives the threshold `|c|/2`.
* **Nonconstant `s` with `s=0` absent.** Then `s` is a unit in `Q[A]`. Compute
  a polynomial representative of `s^{-1}` by ideal division. It is bounded on
  `X cap A` by W1, giving a positive lower bound for `s`. This is a leaf; the
  remainder count is not "vacuous" and need not be run.
* **Nonconstant, nonunit `s`, dimension one.** After (N), `(s,h)` is the unit
  ideal. As noted above, `P=1` and (D) contradict smallness of `s` on a bad
  point. It is not necessary to apply Bezout to a one-dimensional nonzero
  hypersurface intersection.
* **Nonconstant, nonunit `s`, dimension at least two.** The Hilbert-function
  search supplies `P_A`; its nonzero image in `Q[A]` makes all children have
  lower dimension.

These cases exhaust every irreducible node. In particular, the `d=1` case does
not rely on the false general assertion that a nonzero constant cannot occur;
here that constant is precisely the desired contradiction.

## 5. Degree and height control

Let `delta(A)=deg(A)` and `l_A=deg(P_A)`. Along an edge `A -> B`, (Z) controls
all children together by `delta(A)l_A`. Along a path, the aggregate degree is
therefore at most the product of the root degree and the degrees `l_A` already
computed on that path. This is a computable but not an a priori bound. The
height of each `P_A` is computed from its rational kernel vector after clearing
denominators. Its Liouville constants and threshold are then computable by W3.

Likewise, the search for `b` has no known a priori stopping time. That does not
obstruct computability if the existence theorem is valid: a total search with
an unknown halting time still returns a finite integer. What would obstruct
computability is an irreducible node at which the promised unit or linear
count fails. The finite-tree argument cannot detect or repair that failure.

## 6. Two counterexamples to omitted hypotheses

These are not counterexamples to H7. They pin down why the stated hypotheses
cannot silently be dropped from FT.

**Without the unit/no-arc input.** Take `W` to be the affine line with
coordinate `s`, take every other coordinate bounded, and put `F=0`
identically. Every truncation vanishes, so every real rational `s>0` is bad at
every order. There is no `b>=0` with `s^b` in the ideal generated by `F`, and
no finite positive `s_0` excludes the bad points. A dimension induction alone
cannot manufacture NS.

**Without bounded reciprocal coordinates.** Take the irreducible plane curve
`su=1`. Then `s` is a unit and `s=0` is absent, but the real branch has points
with arbitrarily small positive `s` as `u` grows. The rule "a unit `s` gives a
positive lower bound" is false without W1. The adjoined varieties quoted from
the notes are asserted to avoid precisely this problem by boundedness of all
lifted coordinates.

## 7. Exact remaining dependencies and blockers

1. **No-arc to local unit, for every node.** For the physical series this uses
   the reciprocal nonvanishing identities of notes 126 and 186. For the clock
   series it also needs the encoded order conditions from notes 181 and 186:
   the integral coordinates `H_c/x_c` and `x_c^2/H_c`, together with the
   normalized eccentricity identity, must yield exactly the positive finite
   orders assumed on the arc. The no-arc calculations themselves remain hand
   proposals. Note 181 section 1 and note 186 section 4 were read here only to
   identify these hypotheses, not to validate their prime-field computations.
2. **Local to global certificate.** The completion, specialization and common
   `b` argument of note 125 sections 3 to 5 must be checked on an arbitrary
   irreducible `A`, including the case of several minimal primes over `(s)`.
   This is the mathematical totality proof for Step 1 of NS. I did not close
   it.
3. **Hilbert/Bezout facts.** The sharp comparison that makes Step 2 halt for
   every `d>=2`, the component dimension drop, and (Z) over `Q` must be
   supplied. These are standard but are not proved by this note or by the
   existing chemlean program.
4. **Uniform real-family estimates.** W1 to W3 require explicit boundedness of
   all adjoined reciprocals, a uniform number-field degree, computable height
   constants, and the explicit `E_k` in (B). For H7 these also depend on the
   unresolved dynamical constants D1 to D3 in the parent leaf. Subpower bounds
   phrased with an unspecified exponent are not by themselves an instance of
   W3 with computed constants.
5. **Series variants.** Each series and fractional-root variant needs its own
   `W,F` and its own NS verification. A tree proved for one formal series does
   not close the other.

The exact bottleneck left after this audit is therefore **NS at an arbitrary
node**, not exhaustion of the tree. Once NS is available, the hand induction
above gives the computable finite bound without choosing a minimal variety
from an infinite bad sequence.

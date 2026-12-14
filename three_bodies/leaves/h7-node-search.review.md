# Independent review: H7 node search

Verdict: **`strict_closed = false`. B2-G is mathematically sound as a conditional hand proof,
but it is not strict, not chemlean-checked, and does not close B2, NS, or H7.** I found no false
algebraic implication in the local-to-global argument. The needed correction is its status and a
few statements of scope, not a counterexample to the proof.

## Strictness

The file has no chemlean proof of the exact implication and explicitly lists several joins made by
reading. In particular, the structural properties of `R_p` and its completion, exact commutative
algebra algorithms, and dimension formulas are not program-checked. A hand proof cannot have
`strict_closed = true` under the current rule. The defensible status is **reviewed-not-strict**.
B2-L also remains open, so this review gives no basis for closing H7.

## Algebraic audit

1. **Local certificate equivalence: correct, conditional on the quoted local structure.** If
   `s^b in FB`, then `s^b in (F_<(b+1),s^(b+1))B`. Since `O=R_p` is Noetherian local and `s` lies
   in its maximal ideal, its `s`-adic completion `B` is faithfully flat and extended ideals
   contract. Contraction to `O` is therefore valid.

   Clearing denominators gives an identity in `O` of the displayed form with `a notin p`, and a
   further multiplier outside `p` moves it to `R`. The resulting `h_p` is outside `p`. The proof
   that `d_p != 0` is valid: otherwise `s^b h_p=0` in the domain `R`, contradicting `s != 0` and
   `h_p != 0`. There is no hidden division by `d_p` in `R` or `O`.

   For the reverse direction, `h_p notin p` makes `h_p` a unit already in `O`, hence in `B[1/s]`.
   Unithood of the nonzero `d_p` after completion and inversion of `s` uses the nonzero-constant-
   term argument for its minimal polynomial over `k(s)`. This argument, including injectivity of
   the relevant map, is quoted from note 125 rather than independently proved in the leaf. It is a
   sound step under that expressly stated structural premise, but remains an unverified read join
   for strict purposes.

   Finally, writing `F_<(b+1)=s^b u_0` and `F-F_<(b+1)=s^(b+1)G` gives
   `F=s^b u_0(1+sG_1)` with `G_1=u_0^(-1)G in B[1/s]`. Since `sG_1 in B`, the geometric series for
   `(1+sG_1)^(-1)` converges `s`-adically in `B`. This establishes `s^b in FB`, hence `b_p <= b`.
   The phrase “after increasing `b` if necessary” should not obscure the fixed-`b` equivalence:
   for each fixed `b`, `b_p <= b` if and only if `C(p,b)` exists; increasing `b` is only how one
   obtains a common exponent from possibly different local orders.

2. **Prime avoidance and nonzero global denominator: correct.** For fixed `p_j`, membership of
   `h(lambda)` in `p_j` is a linear condition. It defines a proper subspace because the coefficient
   vector supported only at `j` fails it, since `h_j notin p_j`. A finite union of proper subspaces
   cannot cover `Q^n`. Thus one rational vector makes `h` avoid every minimal prime. The same
   domain argument as above proves `d_1 != 0`; no separate avoidance condition on the `d_i` is
   needed.

3. **Dimension drop: correct.** Every minimal prime `q` over `(s,h)` contains some
   `p in Min_R(s)`. For a finitely generated domain over `Q`, `dim R/p=d-1`. If
   `dim R/q >= d-1`, strict inclusion `p subsetneq q` is impossible by the finite-type dimension
   formula, so `p=q`; but `h in q` and `h notin p` contradict this. Hence every component of
   `R/(s,h)` has dimension at most `d-2`. This uses the standard dimension formula named in the
   reading joins, not a chemlean theorem.

4. **Empty `Min_R(s)`: correct.** In a nonzero domain, `Min_R(s)` is empty exactly when `(s)=R`.
   Then `(b,d_1,h)=(0,0,0)` satisfies (N1), and `R/(s,h)` is the zero ring. The separate `s=0`
   case is not silently absorbed into this argument.

5. **Converse: correct only in the restricted form actually stated.** A global pair with `d_1 != 0`
   and `h` avoiding every `p in Min_R(s)` restricts to `C(p,b)` at every prime. Raw (N1)-(N2)
   alone do not imply those certificates: prime avoidance and nonzero `d_1` are additional
   conclusions supplied by Lemma 2, not consequences of an arbitrary global pair. The text states
   this restricted converse correctly and should retain that qualification.

6. **Search claim: conditionally correct.** Once all local orders are finite, their finite maximum
   is a common `b`, so dovetailing over a common exponent and finite certificate data terminates.
   Exact ideal identity and prime-nonmembership tests over `Q`, followed by enumeration of rational
   coefficient vectors, give a conditional semidecision procedure with a proof of termination under
   B2-L. No bound or unconditional totality is established.

## Exact corrections to record

- Replace `strict_closed = true` with `strict_closed = false` (or `reviewed-not-strict`). Do not
  count B2-G as a strict closure in any index or blocker table.
- Describe the result as a **reviewed conditional hand proof of B2-G under the note-125 local
  structural facts**, not as a chemlean-checked closure.
- Keep the fixed-`b` wording of Lemma 1 and the prime-avoidance qualification in the converse.
- Leave B2-L, B2 as a whole, NS, and H7 open. This review does not verify the no-arc argument,
  Noether normalization, the finite-module construction, or any real-family estimate.

Subject to those status corrections, the commutative algebra in B2-G is sound as a hand proof.

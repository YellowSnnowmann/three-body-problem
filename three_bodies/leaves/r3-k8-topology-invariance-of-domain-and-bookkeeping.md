# r3: invariance of domain and the pasting bookkeeping

Round 3 leaf, kind textbook. It serves J3 and step 7 of
[r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) (k8
topology). Program:
[r3-k8-topology-invariance-of-domain-and-bookkeeping.totum.py](r3-k8-topology-invariance-of-domain-and-bookkeeping.totum.py).

**Verdict: proved-conditional.** Parts (b), (c), (d) are proved in full by
hand below. Part (a) reduces to one quoted theorem, Brouwer invariance of
domain for open sets of `R^2`; the manifold case is derived from it here. That
one theorem is a named `sorry` in the program.

## Joins by reading, and sources

- **Hatcher, Algebraic Topology, Theorem 2B.3** (invariance of domain: `U` open
  in `R^n`, `f : U -> R^n` continuous and injective, then `f(U)` is open).
  From memory, **NOT READ**. The number 2B.3 is my recollection and is
  unchecked. The only input beyond elementary topology, and it is deep.
- **Munkres, Topology, Theorem 18.3** (pasting lemma). From memory, **not
  read**. Nothing rests on it: the lemma is proved below in (c).
- Everything else is a hand proof in this file. No float run. No other file
  was read as a source; the r2 leaf is read in full and its steps 3, 4, 7 are
  the ones used.
- Hand joins that no program checks: all of (b), (c), (d) (the program checks
  only the inequalities in (d)); the derivation of the manifold case in (a);
  the facts "compact subset of `A` has `j` bounded", "closed subset of a
  compact set is compact", "continuous image of compact is compact". These
  three are standard and not read.
- Connectedness of `R` is **not** shown here. It is the hypothesis of (b),
  and the r2 leaf shows it from Jordan and Schoenflies (its step 4, quoted).

## Setting

As in r2: `S = C u {inf}`, `A = R x S^1 = C \ {0}` by `z = exp(j + 2 pi i lambda)`,
`j(z) = ln|z|`. `B = [a,b] x S^1`, `int B = (a,b) x S^1`. `F : B -> A`
continuous and injective. `C_a = F({a} x S^1)`, `C_b = F({b} x S^1)`.
`D_a, D_b` the open discs of r2 step 1, closures `\bar D_a`, `\bar D_b` closed
in `S`, disjoint, `C_a in \bar D_a`, `C_b in \bar D_b`.
`R = S \ (\bar D_a u \bar D_b)`, open in `S`, and `R in A`.
`P_+ = U_b^+ u C_b = \bar D_b \ {inf}`, `P_- = U_a^- u C_a = \bar D_a \ {0}`.
`F~ : A -> A` the glued map of r2 step 7.

## (a) Invariance of domain for the map `F`

**Quoted theorem (IoD).** `U` open in `R^2`, `f : U -> R^2` continuous and
injective. Then `f(U)` is open in `R^2`. (Hatcher 2B.3 for `n = 2`; not read.)

**Claim (a).** `F(int B)` is open in `A`; more generally `F(W)` is open in `A`
for every open `W in int B`.

Proof. `A` is open in `C = R^2` (it is `C \ {0}`), so "open in `A`" and "open
in `R^2`" agree for subsets of `A`. Let `W in int B` be open and `p in W`.
The map `q : R x R -> R x S^1`, `q(j, t) = (j, t mod 1)`, is a covering and a
local homeomorphism. Choose `t0` with `q(p~) = p` for `p~ = (j_p, t0)` and an
open `N in R^2` containing `p~`, so small that `q|N` is injective, `q(N)` is
open, and `q(N) in W`. Such `N` exists: `W` is open and `q` is open and
continuous at `p~`; take a small open square around `p~` of width less than 1
in the `t` direction and height inside `(a,b)`, and then shrink it into
`q^{-1}(W)`. Set `g = e o F o q|N : N -> C`, where `e(j, t) = exp(j + 2 pi i t)`
is the coordinate map `A -> C \ {0} in C`. Then `g` is continuous, and
injective because `q|N`, `F` and `e` are. By IoD `g(N)` is open in `R^2`.
Since `e` is a homeomorphism from `A` to `C \ {0}` and `g(N) in C \ {0}`, the set
`F(q(N)) = e^{-1}(g(N))` is open in `A`. It holds `F(p)` and lies in `F(W)`.
So every point of `F(W)` has an open neighbourhood in `F(W)`: `F(W)` is open. QED.

Remarks.
1. Only continuity and injectivity of `F` on `int B` is used; behaviour on the
   edge circles plays no part.
2. The target `A` being an open subset of the plane is what lets the plain
   `R^2` version of IoD do the work; no manifold version of IoD is needed. For
   a general surface target one would first compose with a chart, as above, and
   the same proof runs.
3. IoD is false in the form "surface into a plane" with different dimensions;
   here both are dimension 2, as needed.

## (b) Open and closed in `R` gives all of `R`

Hypotheses of (b), as used in r2 step 4: `R` is connected, and `F(int B)` is a
nonempty subset of `R`. (That `F(int B) in R` is r2 step 3. It is a
hypothesis here, not re-proved.)

**Claim (b).** `F(int B) = R`. More precisely: `F(int B)` is open in `R`
and closed in `R`, so `F(int B) = R` if `R` is connected.

Proof.
1. *Open.* By (a) `F(int B)` is open in `A`. It lies in `R`, so it is open in
   `R` (a set open in `A` and contained in a subspace is open in that subspace;
   indeed `F(int B) = F(int B) n R`).
2. *`F(int B) = F(B) n R`.* The inclusion `in` holds because `F(int B) in R`
   and `F(int B) in F(B)`. For `in` the other way, let `x = F(y) in R` with
   `y in B`. If `y` were on an edge, then `x in C_a u C_b in \bar D_a u \bar D_b`,
   which is disjoint from `R`, contradicting `x in R`. So `y in int B`.
3. *Closed.* `B` is compact and `F` continuous, so `F(B)` is compact, hence
   closed in the Hausdorff space `S`. So `F(B) n R` is closed in `R`, and
   by step 2 so is `F(int B)`.
4. *Conclude.* `int B` is nonempty, so `F(int B)` is nonempty. In the connected
   space `R`, the only nonempty set that is both open and closed is `R`
   itself (else `R` splits into the disjoint nonempty open sets `F(int B)`
   and `R \ F(int B)`). QED.

Corollary used in r2: `F(B) = R u C_a u C_b`. Indeed `F(B) = F(int B) u C_a u C_b
= R u C_a u C_b`.

## (c) Pasting

**(c1) Pasting lemma, finite form.** `X = X_1 u ... u X_n` with each `X_i`
closed in `X`; `f_i : X_i -> Y` continuous, `f_i = f_k` on `X_i n X_k`. Then
`f : X -> Y`, `f|X_i = f_i`, is well defined and continuous.

Proof. Well defined by the agreement. Let `K in Y` be closed. Then
`f^{-1}(K) = u_i f_i^{-1}(K)`. Each `f_i^{-1}(K)` is closed in `X_i`, and `X_i`
is closed in `X`, so it is closed in `X`. A finite union of closed sets is
closed. So `f^{-1}(K)` is closed. QED. (Finiteness is used; for an infinite
family it fails, e.g. `R = u_{x} {x}`.)

**(c2) Homeomorphism from pieces.** Let `f : X -> Y` be a continuous bijection,
`X = X_1 u ... u X_n` with `X_i` closed in `X`. Put `Y_i = f(X_i)`; suppose
each `Y_i` is closed in `Y` and `f|X_i : X_i -> Y_i` is a homeomorphism. Then
`f` is a homeomorphism.

Proof. `f` is onto, so `Y = u Y_i`. Let `h = f^{-1} : Y -> X`, which is a
well-defined function because `f` is a bijection. On `Y_i`, `h|Y_i =
(f|X_i)^{-1}` followed by the inclusion `X_i in X`; this is continuous. The
`Y_i` are finitely many closed sets covering `Y`, and the restrictions are
restrictions of the one function `h`, so they agree on overlaps. By (c1),
`h` is continuous. QED. (Bijectivity is used to have `h` at all; without it
a continuous map that is a homeomorphism onto the image on each closed piece
need not be injective, e.g. folding.)

**(c3) When the glued map is a bijection.** In the setting of (c1), suppose
each `f_i` is injective, `u f_i(X_i) = Y`, and for `i != k`
`f_i(X_i) n f_k(X_k) = f(X_i n X_k)`. Then `f` is a bijection.
Proof. Onto by the cover. If `f(x) = f(x')` with `x in X_i`, `x' in X_k`: for
`i = k` injectivity of `f_i` gives `x = x'`. For `i != k` the common value lies
in `f(X_i n X_k)`, so equals `f(w)` with `w in X_i n X_k`; then `f_i(x) = f_i(w)`
gives `x = w`, and `f_k(x') = f_k(w)` gives `x' = w`. So `x = x'`. QED.

**Application to r2 step 7.** `X = A`, `X_1 = {j <= a}`, `X_2 = B`,
`X_3 = {j >= b}` are closed in `A`, cover it, `X_1 n X_2 = {j = a}`, `X_2 n X_3 =
{j = b}`, `X_1 n X_3 = empty` since `a < b`. `f_1 = H_a`, `f_2 = F`, `f_3 = H_b`
agree on `{j = a}` and `{j = b}` (r2 steps 5, 6). So `F~` is continuous (c1).
Image pieces: `P_-`, `F(B) = R u C_a u C_b`, `P_+`. They cover `A` by r2 step 2.
Their pairwise intersections: `P_- n F(B) = C_a` (since `P_- in \bar D_a`, and
`F(B) n \bar D_a = C_a` as `R` misses `\bar D_a` and `C_b in \bar D_b` misses it),
likewise `F(B) n P_+ = C_b`, and `P_- n P_+ = empty` (disjoint discs). These
equal `F~(X_i n X_k)`, so (c3) gives bijectivity. `P_-`, `P_+` are closed in `A`
(closed discs minus a point of `S`, intersected with the open set `A`).
`F(B)` is compact, so closed. `F~|X_1 = H_a` is a homeomorphism onto `P_-`,
`F~|X_3 = H_b` onto `P_+` (r2 steps 5, 6); `F~|X_2 = F : B -> F(B)` is a
continuous bijection from a compact space to a Hausdorff one, hence a
homeomorphism. By (c2), `F~` is a homeomorphism.

## (d) End preservation

**Claim (d).** `F~` is a homeomorphism of `A` with `F~({j >= b}) = P_+`,
`F~({j <= a}) = P_-`, `P_+ in \bar D_b`, `P_- in \bar D_a`, and `\bar D_a`,
`\bar D_b` closed in `S`, disjoint, `0 in int \bar D_a`, `inf in int \bar D_b`.
Then
1. for all `J` there is `J'` such that for all `x in A`: `j(x) > J'` implies
   `j(F~ x) > J`;
2. for all `J` there is `J'` such that for all `x in A`: `j(x) < -J'` implies
   `j(F~ x) < -J`.

Proof of 1. Fix `J in R`.

*Step 1: `P_+` sits above some level.* `\bar D_a` is a neighbourhood of `0` in `S`
(it holds `0` in its interior). The sets `{0 < |z| < eps}` form a base at `0`
in `S`, so there is `eps > 0` with `{0 < |z| < eps} in \bar D_a`. Put
`J0 = ln eps`. So `{j < J0} in \bar D_a`. Since `P_+ in \bar D_b` and
`\bar D_b n \bar D_a = empty`, we get `P_+ n {j < J0} = empty`, i.e.
`P_+ in {j >= J0}`.

*Step 2: `K` is compact.* Let `K = P_+ n {j <= J}`. It is closed in `A`
(`P_+` is closed in `A`, `{j <= J}` is closed in `A`). It lies in
`Q = {J0 <= j <= J}`, which is `[J0, J] x S^1`, compact (empty if `J < J0`,
in which case `K` is empty). A closed subset of `A` inside a compact
`Q in A` is closed in `Q` (as `K = K n Q`), hence compact.

*Step 3: the preimage is bounded in `j`.* `F~^{-1}` is continuous, so
`F~^{-1}(K)` is compact. The function `j : A -> R` is continuous, so it is
bounded above on the compact set `F~^{-1}(K)`: there is `s` with `j(x) <= s`
for all `x in F~^{-1}(K)` (take `s = b` if the set is empty). Put
`J' = max(b, s)`.

*Step 4: the claim.* Let `x in A` with `j(x) > J'`. Then `j(x) > b`, so
`x in {j >= b}`, so `F~ x in F~({j >= b}) = P_+`. Suppose `j(F~ x) <= J`. Then
`F~ x in P_+ n {j <= J} = K`, so `x in F~^{-1}(K)`, so `j(x) <= s <= J'`,
contradicting `j(x) > J'`. Hence `j(F~ x) > J`. QED.

The two inequality steps (`J' >= b`, `J' >= s`, `j(x) > J'` gives `j(x) > b`
and `> s`; and the contrapositive) are checked in the program.

Proof of 2. Same with `-j`: `\bar D_b` holds `{j > J1}` for some `J1`
(neighbourhood of `inf`), `P_- in \bar D_a` misses it, so `P_- in {j <= J1}`;
`K' = P_- n {j >= -J}` is closed and inside `[-J, J1] x S^1`, compact;
`F~^{-1}(K')` is compact, so `j >= -s'` there for some `s'`; put
`J' = max(-a, s')`. If `j(x) < -J'` then `j(x) < a`, so `F~ x in P_-`; and
`j(F~ x) >= -J` would put `F~ x` in `K'`, giving `j(x) >= -s' >= -J'`, a
contradiction. QED.

Remarks.
- Only the homeomorphism property of `F~`, the identity `F~({j >= b}) = P_+`
  and the separation of `P_+` from a punctured neighbourhood of `0` are used.
  This is where "ends" are controlled, and compactness of `[J0, J] x S^1` is
  what makes `J'` finite.
- The statement in r2 (3) says "after replacing `J` suitably" for the low end.
  The quantifiers above make this exact: for the low end, the claim is as in 2,
  with `-J'` and `-J`. No replacement of `J` is needed.
- `F~` is also *proper*: preimages of sets with `j` bounded are bounded. Not
  used.

## What is and is not shown

Shown by hand: (b), (c1), (c2), (c3), the application to r2 step 7, and (d) in
both directions; the passage from IoD in `R^2` to the injective map `F` on
`int B`. Not shown: IoD itself (quoted, not read), connectedness of `R`
(hypothesis of (b), a sorry of the r2 leaf), and the facts from r2 steps 1 to 6
that supply `P_+`, `P_-`, `F~|X_1 = H_a` being a homeomorphism.
No statement is false or ill-posed. One wording point in r2: "pasting lemma"
for the inverse needs bijectivity of `F~` first (c3) and the closed images
(c2); the r2 text has both.

## Checks

`uv run totum three_bodies/leaves/r3-k8-topology-invariance-of-domain-and-bookkeeping.totum.py`
checks three inequality theorems and ends "not finished" with two `sorry`:
invariance of domain, and connectedness of `R` (hypothesis, not this leaf's
claim). The program is arithmetic only; the topology rests on the hand proofs
above. `--sorries` on `general_theorem.totum.py` was not run; no other file
was edited.

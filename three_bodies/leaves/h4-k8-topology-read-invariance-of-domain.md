# h4-k8-topology-read-invariance-of-domain: the open-and-closed step, source-read

Leaf of K8 (topology), under the source-complete annulus strategy. It closes the
one step that the round 3 leaf
[r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
left on a theorem quoted from memory: **Brouwer invariance of domain**. Program:
[h4-k8-topology-read-invariance-of-domain.totum.py](h4-k8-topology-read-invariance-of-domain.totum.py).
Parent: step 4 of
[r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) (its J3).

**Verdict: proved-conditional.** Everything in this leaf is shown by hand except
one theorem, stated and read below: Brouwer invariance of domain (Hatcher
Theorem 2B.3). It was **read in full** here, not recalled, so the "from memory"
wording of r2 and r3 is retired. Its own proof is not self-contained: it reduces
to Hatcher Proposition 2B.1, a subspace of `S^n` homeomorphic to `S^{n-1}`
separates `S^n` into two components, proved by singular homology and
Mayer-Vietoris. Neither Proposition 2B.1 nor the homology it uses is reproduced,
so the single remaining input is exactly that: no `C^1` regularity, no
Schoenflies, no winding number is used. The annulus open-and-closed step (parts
(a) to (c) below) is complete.

## Sources, and what was read

| Source | Status |
|---|---|
| Hatcher, *Algebraic Topology*, **Theorem 2B.3** (invariance of domain) and its proof | **read in full** (`pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`, section 2.B; the proof text is quoted in part (a)) |
| Hatcher, **Proposition 2B.1** (embedded `S^{n-1}` in `S^n` separates it) and its proof | **read in full**; statement and proof reproduced in part (a). Rests on singular homology and Mayer-Vietoris, **not read to the bottom here** |
| Hatcher, Mayer-Vietoris sequence (section 2.2) | statement read; its derivation from the pair long exact sequence **not** reproduced |
| [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) | read in full; steps 1 to 4 and its J1 to J3 supply the setting |
| [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md) | read in full; this leaf strengthens its (a) and re-derives its (b) |
| Jordan curve theorem, Schoenflies theorem (r2 J1, J2) | **not read.** They supply `D_a`, `D_b`, `C_a`, `C_b` and "`R` is connected"; here they are **hypotheses**, not claims |
| Munkres, pasting lemma | **not needed** in this leaf (r3 (c) proves it by hand) |
| Weng, *Invariance of domain and the Jordan curve theorem in R^2* (Chicago REU 2009) | **read**: an independent second source for the `n = 2` case. It proves IoD from the Jordan Separation Theorem via `pi_1(S^1) = Z`. Cited as corroboration, nothing rests on it |

A paper only seen quoted is marked so. Here Hatcher 2B.3 and 2B.1 were read; the
`n = 2` corroboration (Weng) was read; the Jordan and Schoenflies theorems the r2
leaf names were **not** read and are taken as hypotheses.

## Setting

As in r2: `S = C u {inf} = S^2`, `A = R x S^1 = C \ {0}` by
`z = exp(j + 2 pi i lambda)`, `j(z) = ln|z|`. `B = [a,b] x S^1`,
`int B = (a,b) x S^1`, `a < b`. `F : B -> A` **continuous and injective**.
`C_a = F({a} x S^1)`, `C_b = F({b} x S^1)`. `\bar D_a`, `\bar D_b` are disjoint
closed discs in `S` with `C_a in \bar D_a`, `C_b in \bar D_b` and `0`, `inf` in
their interiors (r2 steps 1, 2). `R = S \ (\bar D_a u \bar D_b)`, open in `S` and
`R in A`.

**Hypotheses for this leaf**, all from r2: `F` continuous and injective on `B`;
`R` is connected; `F(int B) in R` (r2 step 3); the separation data above.
**No** `C^1` regularity, immersion, or submersivity of `F` is assumed.

The lemma proves:

- (a) *surface form of IoD.* For every `W` open in `int B`, `F(W)` is open in `A`.
- (b) `F(int B)` is open in `R`.
- (c) `F(int B) = F(B) n R`, and this is closed in `R`; hence `F(int B) = R` and
  `F(B) = R u C_a u C_b`.

## (a) Invariance of domain: statement, exact hypotheses, proof (read)

**Theorem (Hatcher 2B.3, read).** *If `U` is an open set in `R^n` and
`h : U -> R^n` is an embedding, or more generally just a continuous injection,
then the image `h(U)` is an open set in `R^n`.*

Hypotheses, exactly: `U` open in `R^n` (**same** `n` in domain and target, finite
`n`); `h` continuous; `h` injective. Nothing else — no differentiability, no
properness, no closedness of `U`. Equivalently: a continuous injection
`U -> R^n` is an open map onto its image, hence a homeomorphism onto `h(U)`.
(It is false with `m > n` targets: `(-1.1, 1) -> R^2`, `x -> (x^2-1, x^3-x)`, is
injective continuous with non-open image.)

**Proof (Hatcher's, read).** View `S^n` as the one-point compactification of
`R^n`; `R^n` is open in `S^n`, so "`h(U)` open in `R^n`" and "`h(U)` open in
`S^n`" agree for `h(U) in R^n`, and it suffices to prove the `S^n` statement.
Fix `x in U`. Since `U` is open, `x` is the centre of a disk `D^n in U`. The
hypothesis implies `h|D^n` and `h|∂D^n` are embeddings (a continuous injection
out of a compact space is a homeomorphism onto its image). By **Proposition 2B.1**
(below), applied to the embedded `(n-1)`-sphere `h(∂D^n)`, the space
`S^n \ h(∂D^n)` has exactly **two** path-components. These two path-components
are

    h(D^n \ ∂D^n)    and    S^n \ h(D^n).

They are disjoint, and each is path-connected: the first because it is
homeomorphic to `D^n \ ∂D^n`, the second by Proposition 2B.1(a). They cover
`S^n \ h(∂D^n)`, since `h(D^n) \ h(∂D^n) = h(D^n \ ∂D^n)`. A space with
finitely many components has open components, and `S^n \ h(∂D^n)` is open in
`S^n`, so its path-components are its components and are open; hence
`h(D^n \ ∂D^n)` is open in `S^n \ h(∂D^n)`, therefore open in `S^n`. As `x in U`
was arbitrary, `h(U)` is a union of such open sets. QED.

**Proposition 2B.1 (read).** *(a) For an embedding `h : D^k -> S^n`,
`H~_i(S^n \ h(D^k)) = 0` for all `i`. (b) For an embedding `h : S^k -> S^n` with
`k < n`, `H~_i(S^n \ h(S^k))` is `Z` for `i = n-k-1` and `0` otherwise.* The case
`n = 2`, `k = 1` of (b) is the Jordan curve theorem: a subspace of `S^2`
homeomorphic to `S^1` separates it into two components, each with the homology of
a point. **(a)** is proved by induction on `k`, replacing `D^k` by the cube
`I^k` and running the Mayer-Vietoris sequence on the cover by
`A = S^n \ h(I^{k-1} x [0,1/2])`, `B = S^n \ h(I^{k-1} x [1/2,1])`, with a
nested-interval compactness contradiction. **(b)** is induction on `k`, writing
`S^k = D^k_+ u D^k_-` and applying Mayer-Vietoris to the complements, which have
trivial reduced homology by (a), giving
`H~_i(S^n \ h(S^k)) = H~_{i+1}(S^n \ h(S^{k-1}))`.

**What part (a) rests on.** Singular homology with its long exact sequence, and
the Mayer-Vietoris sequence. Both are standard and were read as statements; their
construction is not reproduced. This is the single named `sorry` of the lemma
(`brouwer_invariance_of_domain` in the program). It is the *only* unshown step in
the whole leaf.

## (b) The surface form, through local charts

**Claim (b).** Let `M`, `N` be two-dimensional topological manifolds, `f : M -> N`
continuous and injective. Then `f` is an open map: `f(W)` is open in `N` for
every open `W in M`. In particular, for `M = int B`, `N = A`, `f = F|int B`,
every open `W in int B` has `F(W)` open in `A`.

Proof (from (a), by charts). Let `W in M` be open and `p in W`. Put `x = f(p)`.
Choose a chart `phi : V -> R^2` of `M` with `p in V` and `V in W` (shrink `V` to a
coordinate ball inside `W`, so `phi(V)` is an **open** subset of `R^2`). Choose a
chart `psi : X -> R^2` of `N` with `x in X`. Shrink `V` once more so that
`f(V) in X`, which is possible because `f` is continuous at `p` and `X` is a
neighbourhood of `f(p)`. Define

    g = psi o f o phi^{-1} :  phi(V) -> R^2.

This is well defined on the open set `phi(V) in R^2`: for `u in phi(V)`, `phi^{-1}(u)
in V`, then `f(phi^{-1}(u)) in f(V) in X`, where `psi` is defined. The map `g` is
continuous (composition of continuous maps) and injective (composition of the
bijection `phi^{-1}`, the injection `f`, and the injection `psi`). By (a) applied
to the open subset `phi(V)` of `R^2`, `g(phi(V)) = psi(f(V))` is open in `R^2`.
Hence `f(V) = psi^{-1}(g(phi(V)))` is open in `N`. As `p in V in W`, `f(V)` is an
open neighbourhood of `x` inside `f(W)`. So `f(W)` is open. QED.

Remarks.
- Only `F|int B` is used: `int B = (a,b) x S^1` is a manifold **without
  boundary**, so charts exist at every point. The behaviour on the edge circles
  `{a,b} x S^1` plays no part, which is why continuity and injectivity of `F`
  alone suffice — no regularity of `F` on `∂B` is needed.
- `A = C \ {0}` is open in `C = R^2`, so "open in `A`" and "open in `R^2`" agree
  for subsets of `A`; the plain plane version of (a) therefore already applies
  after identifying a chart of `A` with the plane. The chart argument above is
  what transfers the plane statement to the surface `N`.

## (c) The annulus open-and-closed step

Everything here is elementary; the only input is part (b).

**(c1) `F(int B)` is open in `A`.** Take `W = int B`, open in `int B`, in (b).

**(c2) `F(int B)` is open in `R`.** `F(int B)` is open in `A` by (c1) and lies
in `R` by hypothesis. A set open in `A` that is contained in `R` is open in the
subspace `R`: if `F(int B) = A n O` with `O` open in `S`, then
`F(int B) = R n O` because `R in A`. So it is open in `R`.

**(c3) `F(int B) = F(B) n R`.** The inclusion `in` is immediate: `F(int B) in
F(B)` and `F(int B) in R`. For `in` the other way, let `y in B` with `x = F(y) in
R`. If `y in ∂B = {a,b} x S^1` then `x in C_a u C_b in \bar D_a u \bar D_b`,
which is disjoint from `R` — contradiction. So `y in int B`, i.e. `x in F(int B)`.

**(c4) `F(int B)` is closed in `R`.** `B` is compact (`[a,b]` compact, `S^1`
compact) and `F` is continuous, so `F(B)` is compact, hence closed in the
Hausdorff space `S` (compact subsets of Hausdorff spaces are closed). Therefore
`F(B) n R` is closed in `R`, and by (c3) so is `F(int B)`.

**(c5) `F(int B) = R`.** `a < b`, so `int B != empty` and `F(int B) != empty` (an
injective `F` sends the nonempty `int B` to a nonempty set). By (c2) and (c4),
`F(int B)` is a nonempty subset of the connected space `R` that is both open and
closed. In a connected space the only open-and-closed subsets are `empty` and the
whole space (otherwise `R` would split into the two disjoint nonempty open sets
`F(int B)` and `R \ F(int B)`). Hence `F(int B) = R`.

**(c6) `F(B) = R u C_a u C_b`.** `B = int B u ∂B` as a disjoint union, and
`F(∂B) = F({a} x S^1) u F({b} x S^1) = C_a u C_b`. So
`F(B) = F(int B) u C_a u C_b = R u C_a u C_b` by (c5). This is r2's (1).

**No missing case.** The four possibilities for a point of `B` — interior, edge
`{a} x S^1`, edge `{b} x S^1`, and their overlap (empty since `a != b`) — are
exhausted in (c3) and (c6); the empty overlap is why "the two edge circles" is
two curves and not one. The dichotomy in (c5) covers both `F(int B)` empty and
nonempty, and only the nonempty branch occurs.

## What is and is not shown

- **Shown by hand, in full:** the surface form (b) from (a); the whole
  open-and-closed step (c1) to (c6). Neither uses `C^1` regularity, Schoenflies,
  winding number, or the edge behaviour of `F`.
- **The one input:** invariance of domain, (a). Its exact statement is
  Hatcher 2B.3, read here; its proof reduces to Proposition 2B.1, also read,
  which rests on singular homology and Mayer-Vietoris, not reproduced. So the
  lemma is **proved-conditional**, and the condition is that one theorem — a
  theorem, not a conjecture: it is true, and standard.
- **Taken as hypotheses, not shown here, and *not* part of this lemma's claim:**
  `R` is connected, and the existence of the discs `\bar D_a`, `\bar D_b` and
  curves `C_a`, `C_b` with the stated separation (r2 steps 1, 2, from Jordan and
  Schoenflies, which were not read). In the program these are the second named
  `sorry` (`the_region_between_the_discs_is_connected`) and are flagged as
  hypotheses.

## What this changes for r2 and r3

- r3 (a) proved the surface form from IoD "quoted from memory, not read". This
  leaf **reads** 2B.3 and its dependency 2B.1, so the "from memory" caveat in r2
  J3 and r3 is retired; in its place stands a precisely named theorem (2B.3) with
  a precisely named sub-dependency (2B.1).
- r2 J3 lists IoD among four quoted theorems. After this leaf, one of the four
  (IoD) is read-and-stated; the other three (Jordan, Schoenflies, winding number)
  remain unread, but the open-and-closed step (r2 step 4, first sentence) uses
  **only** IoD, and is now complete modulo 2B.1.
- This leaf is honest about its floor: it does not make the annulus extension
  unconditional. It makes the invariance-of-domain input a read theorem with its
  own dependency exposed, exactly as the strict closure rule requires. The r3
  audit leaf argues the whole annulus route is off the critical path; that is a
  statement about the route, not about this lemma, which stands on its own.

## Checks

`uv run totum three_bodies/leaves/h4-k8-topology-read-invariance-of-domain.totum.py`
reports:

    not finished (5 theorems; resting 2 on sorry, 3 on assumptions)

with the two `sorry` (invariance of domain, and connectedness of `R` as a
hypothesis) and the three checked order theorems (`the_two_edges_are_distinct`,
`the_open_strip_meets_its_midpoint`, `a_midpoint_is_strictly_inside_both_ends`).
`--sorries` was run and lists exactly those two gaps; the topology itself is the
hand proof above, not the program. `--sorries` on `general_theorem.totum.py`, the
test suite, and ruff were **not** run in this pass, and belong to the final judge.
No float run is used. No file outside this leaf's two files was written.

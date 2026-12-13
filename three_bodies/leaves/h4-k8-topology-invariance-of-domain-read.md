# h4-k8-topology-invariance-of-domain-read: the open-and-closed step, reduced to one separation input

Leaf of K8 (topology) under Strategy B. It closes step (a) of
[r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) (its J3): that the
image of the open band is open. Program:
[h4-k8-topology-invariance-of-domain-read.chem.py](h4-k8-topology-invariance-of-domain-read.chem.py).
Parent: step 4 of r2. Supersedes part (a) of
[r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
and the Schoenflies route of the previous pass of this leaf.

**Verdict: reduced.** The topological content is **invariance of domain in the plane**
(Theorem 1 below), and it is now derived from exactly **one** classical input:

- **(WS)**, the disc form of the local-degree theorem: for every continuous injective
  `f : D -> R^2`, the winding number of the boundary loop `f|S^1` about `f(0)` is
  non-zero,

together with the winding facts (Lemma A of the sibling leaf, which are *proved* in the
repo from the read covering-space lifting theorems). **No Schoenflies theorem, no
singular homology, no Mayer-Vietoris sequence and no Hatcher Proposition 2B.1 is used.**

**What changed, and why it is not the same reduction.** The previous pass proved
invariance of domain from **Jordan-Schoenflies** (Thomassen Theorem 3.1) plus the winding
facts: it used Schoenflies to make the boundary map the identity, then ran a disc-map
winding argument. The pass before that used Hatcher 2B.3, resting on singular homology and
Mayer-Vietoris read only as statements. Here the Schoenflies extension is removed
completely. Invariance of domain is obtained *directly* from the disc-map winding argument
with the boundary map left as it is, and the only topological input is the single
non-vanishing statement (WS). Schoenflies is *sufficient* for (WS) (Section "Availability
of (WS)") but is not needed, and (WS) is strictly weaker: it asserts the non-vanishing of
one degree, not the extension of a boundary homeomorphism to all of `R^2`.

**Precise obstruction (Section "Why the input cannot be weakened further").** The input
cannot be dropped or weakened to the winding facts alone, or to the plain Jordan curve
theorem "the complement of a simple closed curve has two components": the disc-map
argument reaches its conclusion precisely through `n != 0`, and the plain two-components
statement supplies only *closedness* of the disc image in its side, not openness (the
failed clopen argument is recorded in full). (WS) is the exact point at which injectivity
enters as a genuine topological hypothesis.

The leaf remains conditional on (WS) — a classical separation theorem, not a conjecture —
and on the inherited hypotheses (H1) to (H3). No second agent has re-checked this file.
Strict closure is not claimed.

**Second repair round.** The listed issues were re-checked against the exact claim; no step
of the reduction was found wrong, and three defects of exposition were repaired without
changing the claim. (i) Stage 1 Step 1 now justifies "`a` is a limit point of the
complement" directly from "`a` is not an interior point". The earlier phrase "the interior
of a closed set has the same closure" is false in general (the singleton `{p}` has empty
interior but closure `{p}`) and was not needed. (ii) The text no longer says Stage 1 uses
(W0): Stage 1 uses only (WS) and (W1), and (W0) enters only in Lemma CV. (iii) The step
"`p in Delta`" in "Availability of (WS)" now rests on a compactness argument (`Phi(D)` is
compact, so `Phi(Delta)` is the bounded component of `R^2 \ J`); the earlier appeal to a
"boundary-fixed disc-map computation of the sibling leaves" named no checked step and was
removed. The read inputs (WS) and the winding facts, and the hypotheses (H2) and (H3),
remain exactly as before; the leaf therefore stays reduced and is not strictly closed.

## Sources, and their read status

- **Read, proof reproduced in the repo (join).** Thomassen, *The Jordan-Schoenflies theorem
  and the classification of surfaces*, Amer. Math. Monthly 99 (1992), **Theorem 3.1**
  (plane Schoenflies). Statement and proof read in the sibling leaf
  [h4-k8-topology-read-thomassen-schoenflies](h4-k8-topology-read-thomassen-schoenflies.md).
  **Not used in the proof of part (a) at all**; it is named only in "Availability of
  (WS)", where it is shown to imply (WS). **Not re-read in this pass.**
- **Proved in the repo, from a read source (join).** The winding facts, Lemma A of
  [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md):
  (W1) degree is homotopy invariant, and (W0) a loop that extends over the disc has degree
  `0`. Proved there from Hatcher Propositions 1.30 and 1.34 (covering homotopy and unique
  lifting, read there). **Not re-read here.** (W1) is used in Stage 1; (W0) is used only in
  Lemma CV.
- **Classical input, cited (join by reading).** **(WS)** below, the disc form of the
  local-degree theorem. Implied by Thomassen Theorem 3.1 (read in the sibling leaf) and by
  Hatcher Theorem 2B.3 (read in
  [h4-k8-topology-read-invariance-of-domain](h4-k8-topology-read-invariance-of-domain.md)).
  It is the single `sorry` of the program. **Not re-read in this pass**; its proof is a
  classical local-degree computation that no program here reproduces.
- **Hypotheses, not read here and not reproved.** (H1), (H2), (H3) below, taken from
  [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md). (H2) and (H3) are
  named `sorry` in the program.
- **Not used at all in this leaf.** Singular homology, the Mayer-Vietoris sequence,
  Hatcher 2B.1 and 2B.3, Borsuk's lemma, the No-Retraction theorem, the smooth-Jordan
  route, Epstein 1966, the annulus theorem, the Alexander trick, the Schoenflies theorem
  itself. The winding fact (W2) ("the unit circle winds once about its interior") is *not*
  needed by the new proof; it appears only in "Availability of (WS)".
- No float run is used. No number here is a numerical experiment; every one is a step of a
  written proof.

Sources are named and their status stated: Thomassen 3.1 and the winding facts were read
in the sibling leaves named above (not by me in this pass); (WS) is a cited classical input
with two read proofs (Schoenflies, Hatcher 2B.3) that imply it. Nothing rests on a paper
seen only quoted.

## Setting

Identify `A = R x S^1` with `C \ {0}` by `(j, lambda) -> exp(j + 2 pi i lambda)`, and put
`S = C u {inf} = S^2`. Take `a < b`, `B = [a,b] x S^1`, `int B = (a,b) x S^1`, and let
`F : B -> A` be continuous and injective. Write `C_a = F({a} x S^1)`,
`C_b = F({b} x S^1)`.

Inherited from r2 as hypotheses, not shown here:

- **(H1)** disjoint closed discs `bar D_a`, `bar D_b` in `S` with `C_a in bar D_a`,
  `C_b in bar D_b`, `0 in int bar D_a`, `inf in int bar D_b`.
- **(H2)** `R = S \ (bar D_a u bar D_b)` lies in `A` and is **connected**.
- **(H3)** `F(int B)` is contained in `R`.

No `C^1` regularity, immersion, submersivity or properness of `F` is assumed. Only
continuity and injectivity of `F` enter part (a); (H2) and (H3) enter parts (b) to (d).

## The lemma

Under the setting and (H1) to (H3):

- **(a)** for every open `W` in `int B`, the image `F(W)` is open in `A`;
- **(b)** `F(int B)` is open in `R`;
- **(c)** `F(int B) = F(B) n R`, and this set is closed in `R`;
- **(d)** `F(int B) = R`, and `F(B) = R u C_a u C_b`.

This is exactly step 4 of r2. Nothing else is claimed.

## The single input, and the winding notation

Write `D = bar Delta = {|z| <= 1}` for the closed unit disc, `Delta = int D = {|z| < 1}`,
and `S^1 = partial D`. For a loop `gamma : S^1 -> C` and a point `w` not on it, write
`n(gamma, w)` for its winding number (the degree of the loop
`t -> (gamma(t) - w)/|gamma(t) - w| : S^1 -> S^1`); this is the notation of the sibling
winding leaf, Lemma A. Write `deg` for the degree of a loop `S^1 -> S^1`.

**(WS) — the single classical input.** *For every continuous injective `f : D -> R^2`,
`n(f|S^1, f(0)) != 0`.*

`f|S^1` is continuous and injective, from the compact `S^1` into `R^2`, so `f|S^1(S^1)` is
a simple closed curve and `f|S^1 : S^1 -> f(S^1)` is a homeomorphism; `f(0)` does not lie
on it (injectivity, `0 not in S^1`), so the winding number is defined. (WS) is the disc
form of "the local degree of an embedded disc is non-zero"; the sharper statement "it is
`+/-1`" is also classical and is implied by Schoenflies (Section "Availability of (WS)").

**Lemma A (winding facts; proved in the sibling leaf).** Let `gamma : S^1 -> C` be a loop.

- **(W1)** If `s -> gamma_s`, `s in [t_0, t_1]`, is a continuous family of loops and `w`
  lies on none of them, then `n(gamma_s, w)` is independent of `s`.
- **(W0)** If `gamma` extends to a continuous `G : D -> C \ {w}` with `G|S^1 = gamma`
  (equivalently `gamma` is null-homotopic in `C \ {w}`), then `n(gamma, w) = 0`.
- (The sibling leaf also proves: (a) `n(gamma, .)` is locally constant on `C \ gamma`, (b)
  `n(gamma, w) = 0` for `|w| > max|gamma|`, (c) `n(gamma, 0) = (b(1) - b(0))/(2 pi)` for
  `gamma = exp(a + i b)`, and (W2) `n(sigma, w) = 1` for `|w| < 1` on the unit circle
  `sigma`. Only (W1) is used in Stage 1; (W0) enters only in Lemma CV.)

(W0) is the case `gamma_1 = gamma`, `gamma_0` constant of (W1): if `G` extends `gamma`,
then `s -> G(s .)` is a homotopy from the constant `G(0)` to `gamma`, so `n(gamma, w) =
n(constant, w) = 0`. Conversely, a null-homotopy of `gamma` over the disc gives such a `G`
(send `(s, theta)` to the homotopy at time `s`). Both directions are the standard
covering-space statement; the sibling leaf has both.

## Part (a): every open piece has open image

Part (a) is pure point-set topology in dimension 2. Stage 1 proves invariance of domain
for the plane from (WS) and Lemma A; Stage 2 carries it to `F` on `int B` through the
covering chart.

### Stage 1: invariance of domain in the plane

**Theorem 1.** *Let `U` be open in `R^2` and `f : U -> R^2` continuous and injective. Then
`f(U)` is open in `R^2`.*

The proof has one reduction and one argument.

#### Reduction to the unit disc

Let `x in U`. Since `U` is open there is `r > 0` with the closed disc `x + r D` contained
in `U`. Put `g(y) = f(x + r y)` for `y in D`. Then `g` is continuous and injective, and
`f(x + r Delta) = g(Delta)`. If the disc statement

> **(ID)** for every continuous injective `g : D -> R^2`, `g(0)` is an interior point of
> `g(D)` (equivalently `g(Delta)` is open),

holds, then `f(x)` is an interior point of `g(Delta) = f(x + r Delta) in f(U)`, so `f(U)`
is a union of open sets and is open. It therefore suffices to prove (ID) from (WS) and
Lemma A.

#### The disc argument

Let `g : D -> R^2` be continuous and injective. Write `a = g(0)` and suppose for
contradiction that `a` is **not** an interior point of `g(D)`.

**Step 1 (a nearby hole).** `g(D)` is compact (`D` compact, `g` continuous), hence closed
in the Hausdorff `R^2`. As `a in g(D)` and `a not in int g(D)`, every neighbourhood of `a`
meets the complement of `g(D)` (that is what "not an interior point" means), so `a` is a
limit point of the complement. So there are points `y_k not in g(D)` with `y_k -> a`. Fix such a
point `y = y_k != a` with `|y - a| < rho`, where

    rho = dist(a, g(S^1)) > 0

(`g(S^1)` is compact and `a not in g(S^1)` because `0 not in S^1` and `g` is injective).
Note every point of `g(S^1)` is at distance `>= rho` from `a`.

**Step 2 (the two loops, and the homotopy that compares them).** Put
`psi : D -> S^1`, `psi(x) = (g(x) - y)/|g(x) - y|`. This is well defined, because
`y not in g(D)`, and continuous. Its boundary `psi_b = psi|S^1` is a loop `S^1 -> S^1`.

*Extends over the disc, so degree 0.* The map `Psi'(x, s) = psi(s x)` (`x in S^1`,
`s in [0,1]`) is a continuous homotopy of loops from the constant `psi(0)` (at `s = 0`) to
`psi_b` (at `s = 1`); the running map is continuous because `s x in D`. A constant loop has
degree `0`, so by (W1), `deg(psi_b) = 0`.

*Homotopic to the boundary of `g` seen from `a`.* Put `phi = (g - a)/|g - a|` restricted
to `S^1`, so `deg(phi) = n(g|S^1, a) = n(g|S^1, g(0))`. Define, for `x in S^1` and
`s in [0,1]`,

    Psi(x, s) = ( g(x) - q_s ) / | g(x) - q_s |,    q_s = a + (1 - s)(y - a).

This is continuous in `(x, s)`, and its denominator never vanishes: `|q_s - a| =
(1 - s)|y - a| <= |y - a| < rho <= |g(x) - a|` for every `x in S^1`, so
`|g(x) - q_s| >= |g(x) - a| - |q_s - a| >= rho - |y - a| > 0`. (The program checks
`(1 - s) d <= d` for `0 <= s <= 1`, `d >= 0`; `rho > d`; and `r - d > 0` from
`r >= rho > d`.) At `s = 0`, `Psi(x, 0) = (g(x) - y)/|g(x) - y| = psi_b(x)`; at `s = 1`,
`Psi(x, 1) = (g(x) - a)/|g(x) - a| = phi(x)`. So `psi_b` and `phi` are homotopic; by (W1),
`deg(phi) = deg(psi_b)`.

**Step 3 (the contradiction).** From Steps 1 and 2, `n(g|S^1, g(0)) = deg(phi) =
deg(psi_b) = 0`. But `g : D -> R^2` is continuous and injective, so by **(WS)**,
`n(g|S^1, g(0)) != 0`. Contradiction. Hence `a = g(0)` *is* an interior point of `g(D)`.

This proves (ID), and with the reduction, Theorem 1. Using only (WS) and (W1). ((W0) is
not used in Stage 1; it enters only in Lemma CV below.) No Schoenflies, no homology, no
Mayer-Vietoris, no properness, no `C^1` regularity. `QED`.

Notes on the argument. Nothing is assumed about `g` beyond continuity and injectivity: it
need not be onto, open, or proper. The only place injectivity is used in the *proof of the
contradiction* is (WS) itself (Step 3); continuity alone gives Steps 1-2. The compactness
of `D` and the Hausdorffness of `R^2` give Step 1. All homotopies in Step 2 are on the
compact parameter set `S^1 x [0,1]`, so no half-open subtlety arises.

### Stage 2: the image of an open piece of the band

**Claim (a).** For every open `W` in `int B`, `F(W)` is open in `A`.

Proof.

1. The map `q : R^2 -> A`, `q(j,t) = (j, t mod 1)`, is the universal covering of the
   cylinder; in the `C \ {0}` picture it is `q(j,t) = exp(j + 2 pi i t)`. It is continuous
   and open, and injective on any set whose `t`-coordinates span an interval of length less
   than `1`.
2. Fix `p in W` and `(j_p, t_p)` with `q(j_p, t_p) = p`. Since `q^{-1}(W)` is open and
   contains `(j_p, t_p)`, choose `eps > 0` and `0 < delta < 1/2` with
   `N = (j_p - eps, j_p + eps) x (t_p - delta, t_p + delta)` contained in `q^{-1}(W)`.
   Then `q|N` is injective and `q(N)` is an open subset of `A` containing `p`.
3. Define `g = F o (q|N) : N -> C = R^2`. It is continuous (`q|N` and `F` are) and
   injective (`q|N` and `F` are). Here `N` is open in `R^2`.
4. By Theorem 1 (with `n = 2`), `g(N)` is open in `R^2`. Since `g(N) in A = C \ {0}` and
   `A` is open in `R^2`, `g(N) = A n g(N)` is open in `A`. As `g(N) = F(q(N))` and
   `q(N) in W`, the point `F(p)` lies in `F(q(N))`, an open subset of `A` contained in
   `F(W)`.
5. Every point of `F(W)` arises this way, so `F(W)` is a union of open subsets of `A`,
   hence open in `A`. `QED`.

Remarks.

- Only `F|int B` is used. The interior is a surface without boundary, so every point has a
  coordinate neighbourhood; the covering chart `q` supplies it explicitly. The edge circles
  play no part in (a).
- The target `A` being an open subset of the plane is what lets the plain `R^2` form of
  Theorem 1 finish; no chart on the target is needed. This is the route named in the task
  ("a chart `q` and invariance of domain for `n = 2`").
- The statement is not re-imported as a black box: Stage 1 proves it, from (WS) and the
  winding facts.

## Availability of (WS): Schoenflies implies it, so the input is not new

(WS) is a genuine classical theorem with two independent proofs already read in the repo.
Here is the reduction from Schoenflies, with the one elementary fact it needs.

**Lemma CV (change of variables; from Lemma A and the covering facts).** Let
`Phi : R^2 -> R^2` be a homeomorphism, `alpha : S^1 -> R^2 \ {w}` a loop. Then
`n(Phi o alpha, Phi(w)) = (+/- 1) n(alpha, w)`; in particular `n(alpha, w) != 0` if and
only if `n(Phi o alpha, Phi(w)) != 0`.

*Proof.* The winding number is the identification of `pi_1(C \ {w})` with `Z`: for loops
into `C \ {w}` the class `[alpha]` is determined by `n(alpha, w)`, and `n` is additive over
concatenation and vanishes exactly on null-homotopic loops — all three facts are the
content of Lemma A together with (W0) (additivity follows from the lifting definition of
degree: a lift of a concatenation is the concatenation of the lifts, so the endpoint
shifts add). `Phi` restricts to a homeomorphism `C \ {w} -> C \ {Phi(w)}`, so it induces a
group isomorphism `pi_1(C \ {w}) -> pi_1(C \ {Phi(w)})`; both groups are `Z`, so this
isomorphism is multiplication by `+/- 1`. Reading `n` through the identification gives the
claim. (This is the elementary statement that a homeomorphism of the punctured plane
multiplies the winding number by `+/- 1`.) `QED`.

**Schoenflies implies (WS), and even the sharper `n = +/- 1`.** Let `f : D -> R^2` be
continuous and injective, `gamma = f|S^1`, `J = gamma(S^1)`. As noted, `gamma : S^1 -> J`
is a homeomorphism of simple closed curves. By Thomassen Theorem 3.1 (plane Schoenflies,
read in the sibling leaf) there is a homeomorphism `Phi` of `R^2` with `Phi|S^1 =
gamma = f|S^1`. Put `p = Phi^{-1}(f(0))`, so `Phi(p) = f(0)`. Apply Lemma CV with
`alpha = sigma` (the identity loop of `S^1`) and `w = p`:

    n(f|S^1, f(0)) = n(Phi|S^1, Phi(p)) = n(Phi o sigma, Phi(p)) = (+/- 1) n(sigma, p).

And `n(sigma, p) = 1` by (W2), the sibling leaf's fact that the unit circle winds once
about its interior. It remains to see `p in Delta`, i.e. `|p| < 1`. The map `Phi` carries
`S^1` onto `J`, so it maps `R^2 \ S^1` onto `R^2 \ J` and components to components. The
set `Phi(D)` is compact (`D` compact, `Phi` continuous), hence bounded, and `Phi(Delta)` is
connected and lies in `R^2 \ J`; a connected subset of `R^2 \ J` lies in one of its two
components, and boundedness excludes the unbounded one, so `Phi(Delta)` is the bounded
component of `R^2 \ J`. On the other side, `f(int D)` is connected and bounded and misses
`J = f(S^1)` (injectivity, `int D` disjoint from `S^1`), so `f(int D)` lies in the same
bounded component; as `f(0) in f(int D)` and `Phi(Delta)` is that component,
`p = Phi^{-1}(f(0)) in Delta`. Therefore `n(f|S^1, f(0)) =
+/- 1 != 0`: (WS) holds, with value `+/- 1`. (The same conclusion follows from Hatcher
Theorem 2B.3, whose proof identifies the two sides of `f(S^1)`.) `QED`.

So (WS) is available from what the repo already reads, and it is the **minimal** input of
this leaf's proof.

## Why the input cannot be weakened further

Two precise statements, both provable here, fix the exact strength of the input.

**(O1) (WS) is not a consequence of the winding facts alone.** Lemma A holds for **every**
continuous loop. Take the constant loop at `0` (or any loop whose image lies in a convex
set avoiding `{0}`, e.g. a "there and back" parametrisation of a segment): its winding
number about any point is `0`, and Lemma A's conclusions are satisfied — (a) `n` is
constant, (b) `n = 0` far out, (c) the lifted-argument formula holds. Lemma A therefore
cannot force `n != 0`; it holds for loops of degree `0`. (WS) quantifies over **injective**
`f` only, and its content is exactly that injectivity forces the boundary degree to be
non-zero. Injectivity is thus used as a genuine topological hypothesis, not merely to
make a loop well defined; it enters the proof of Step 3 and nowhere else.

**(O2) The plain Jordan curve theorem is not enough for this route.** One might hope to
replace (WS) by the weaker statement

> **(JCT-2)** the complement of a simple closed curve in `R^2` has exactly two components
> (one bounded),

which is what Thomassen Theorem 2.12 and Hatcher 2B.1(b) give, and which is read in the
repo. It is not enough, and the failure is instructive. Assume (JCT-2) and let
`g : D -> R^2` be continuous injective, `J = g(S^1)`, `R^2 \ J = A u B` with `A` bounded,
`B` unbounded, both open and connected. Then `g(Delta)` is connected and lies in `R^2 \ J`,
so `g(Delta) in A` or `g(Delta) in B`; and `g(Delta)` is **bounded** (`g(D)` compact) while
`B` is unbounded, so `g(Delta) in A`. The natural argument then tries to show
`g(Delta) = A`, which would give openness of `g(Delta)`. It gets only **half** of what it
needs:

- `g(Delta)` is **closed** in `A`. Indeed `cl(g(Delta)) in g(D)` (`g(D)` compact, closed),
  and `g(D) = g(Delta) u g(S^1) = g(Delta) u J`; since `A n J = empty`,
  `cl(g(Delta)) n A in g(Delta) n A`, so `g(Delta) n A = g(Delta)` is closed in `A`.
- `g(Delta)` is **not** thereby open in `A`. Writing `g(Delta) = g(D) \ J` and
  `R^2 \ g(Delta) = (R^2 \ g(D)) u J`, the complement of `g(Delta)` in `A` is
  `A n (R^2 \ g(D)) = A \ g(D)`, which is **open** in `A`; that is the *same* fact as the
  closedness above, not openness. Openness of `g(Delta)` in `A` needs "no point of `A` is
  missed", i.e. `g(Delta) = A`, and that is exactly the extra (WS)-type content.

Hence a connected component of `R^2 \ J` that is closed inside a connected region is not
thereby the whole region. This is where the argument genuinely needs an input stronger than
"two components". The missing step "`g(Delta) = A`" is (WS) in disguise: if `y in A \ g(Delta)`,
then `y not in g(D)` and the family `s -> g(s .)` of loops compares `n(g|S^1, y)` to the
degree `0` of a small loop, forcing `n(g|S^1, y) = 0`; and (WS) is precisely the assertion
that this cannot happen for `y = g(0) in g(Delta)`. So within this route the input is
exactly the disc local-degree statement (WS); it can be had from Schoenflies or from
Hatcher 2B.3, but not from the two-components statement alone. (Whether some *different*
route proves Theorem 1 from (JCT-2) plus the winding facts is not settled here; this is
recorded as an open possibility, not a claim.)

## Parts (b), (c), (d)

These are r2 step 4 and are unchanged; they now rest on the re-proved (a).

### (b) `F(int B)` is open in `R`

Take `W = int B` in (a): `F(int B)` is open in `A`. By (H3) it lies in `R`. A subset of `R`
open in `A` is open in `R`: if `F(int B) = A n O` with `O` open in `S`, then
`F(int B) = R n O` because it is contained in `R`.

### (c) `F(int B) = F(B) n R`, and it is closed in `R`

**(c1) Equality.** The inclusion `F(int B) in F(B) n R` is immediate from (H3). For the
other, let `x = F(y)` with `y in B` and `x in R`. If `y` were on an edge,
`y in {a} x S^1 u {b} x S^1`, then `x in C_a u C_b in bar D_a u bar D_b` by (H1), disjoint
from `R`; contradiction. So `y in int B`, hence `x in F(int B)`.

**(c2) Closedness.** `B = [a,b] x S^1` is compact, so `F(B)` is compact in `A`. The space
`A` is a subspace of the metric space `C`, hence Hausdorff; a compact subset of a Hausdorff
space is closed. So `F(B)` is closed in `A`, and `F(B) n R` is closed in the subspace `R`.
By (c1), `F(int B)` is closed in `R`.

### (d) `F(int B) = R`, and `F(B) = R u C_a u C_b`

Since `a < b`, the point `((a+b)/2, lambda)` lies in `int B` for every `lambda`, so
`int B` is nonempty; an injective map sends it to a nonempty set, so `F(int B)` is
nonempty.

By (b) and (c), `F(int B)` is a nonempty subset of the connected space `R` (H2) that is
both open and closed. If it were not all of `R`, then `R = F(int B) u (R \ F(int B))`
would express `R` as a disjoint union of two nonempty open sets, contradicting
connectedness. Hence `F(int B) = R`.

Since `B = int B u partial B`, `partial B = {a} x S^1 u {b} x S^1`, and `F` is injective,
`F(B) = F(int B) u F(partial B) = R u C_a u C_b`. The three pieces are pairwise disjoint:
`F(int B)` misses `C_a u C_b` because `F` is injective and `int B` misses the edges; `C_a`
misses `C_b` because `a != b` and `F` is injective; and `R` misses `C_a u C_b` by (H1).
This is r2's (1), the input to the radial-collar gluing of r2 steps 5 to 7.

## No missing case

- The three pieces of `B` are the interior, the lower edge and the upper edge; they cover
  `B`. The two edges are disjoint exactly because `a < b` (program:
  `the_two_edges_are_distinct`). The interior is nonempty exactly because `a < b` (program:
  `the_open_strip_meets_its_midpoint`); if `a = b`, `int B` is empty and (d) is false, so
  `a < b` is essential.
- In Theorem 1 the reduction covers every `x in U` (a disc about each point). The disc
  argument covers both branches: `g(0)` interior (the conclusion) or not interior (Step 1
  supplies the hole `y`, Steps 2-3 contradict (WS)). The size condition `|y - a| < rho` is
  met because the holes `y_k -> a`; `rho > 0` is Step 1's compactness fact.
- In Lemma CV both orientations are allowed (`+/- 1`); only non-vanishing is used.
- `F` is not assumed onto, open or proper. Onto-ness onto `R u C_a u C_b` is proved in (d);
  openness is proved in (a); properness is not used.

## What is and is not shown

- **Shown by hand:** Theorem 1 from (WS) and Lemma A, including the reduction to the disc,
  the two homotopies of Stage 1, and every inequality; Lemma CV; (a) including the chart
  reduction and the reassembly; (b), (c), (d); the no-missing-case check; the two
  obstruction statements (O1) and (O2).
- **The single input:** (WS), the disc local-degree statement. It is *available* from the
  read Thomassen Theorem 3.1 (plane Schoenflies) and from the read Hatcher Theorem 2B.3,
  as shown; but the proof of part (a) uses neither of those directly, only (WS).
- **Proved in the repo, used as read (join):** the winding facts (W1) and (W0), Lemma A of
  the sibling winding leaf, proved there from Hatcher 1.30 and 1.34. Not re-derived here.
- **Hypotheses not shown here and not this leaf's claim:** (H1) to (H3). So this leaf does
  not make r2 unconditional; it makes r2's step-4 openness a proved step on one classical
  input, weaker than the Schoenflies input of the previous pass.
- **Strict closure:** not claimed. One read input remains (WS), (H2) and (H3) remain
  hypotheses, and no second agent has checked this file in this pass.
- No float run is used; no result here is numerical.

## What this changes for r2 and r3

- Part (a) of r3 quoted invariance of domain "from memory, not read". The pass before used
  Hatcher 2B.3 read, resting on singular homology and Mayer-Vietoris read only as
  statements. The previous pass of this leaf replaced that with Schoenflies (Thomassen
  3.1) plus the winding facts. **This pass removes Schoenflies from the critical path**:
  invariance of domain in the plane is derived from the single separation statement (WS),
  which Schoenflies (and Hatcher 2B.3) imply but which is strictly weaker — only a
  non-vanishing of one degree, not the extension of a boundary homeomorphism.
- Step 4 of r2 uses an openness statement for `F(int B)`; this leaf supplies it. Step 4's
  other input, the connectedness of `R` (H2), is taken as a hypothesis here.
- This leaf does not establish the barrier, the collar, or end preservation; those are
  other leaves. It supplies exactly J3 of r2 step 4.
- For the round-3 obligation "prove or cite-read the essential Jordan, winding,
  Mayer-Vietoris and invariance-of-domain facts": the winding facts are proved in the
  repo; invariance of domain is now a proved step on the single read input (WS); and the
  Mayer-Vietoris dependency is gone from this leaf.

## Checks

`uv run chemlean three_bodies/leaves/h4-k8-topology-invariance-of-domain-read.chem.py`
reports:

    not finished (12 theorems; resting 4 on sorry, 8 on assumptions)

`uv run chemlean --sorries` on the same file lists exactly four gaps and nothing else:
`the_local_degree_of_an_embedded_disc_is_nonzero` (line 116, the input (WS)),
`the_winding_number_facts` (line 128, Lemma A, proved in the sibling leaf),
`the_region_between_the_discs_is_connected` (line 141, hypothesis (H2)),
`the_interior_lands_in_the_region` (line 151, hypothesis (H3)). Exit status 0 in both
cases.

The eight fully checked theorems are exact rational arithmetic: `a < b` makes the edges
distinct, the open strip meet its midpoint, an interior level lie on neither edge, and a
band level lie on an edge or strictly inside; a point with `0 <= s < 1` is off the unit
circle; and the three radius facts behind Stage 1, `rho > 0` from `0 <= d < rho`,
`(1 - s) d <= d` for `0 <= s <= 1`, and `r - d > 0` from `r >= rho > d`. The topology is
the hand proof above; the program is a ledger and proves none of it.

In the second repair round, `uv run chemlean`, `uv run chemlean --sorries`, `uv run ruff
check` and `uv run ruff format --check` were all run on this program: the chemlean header
and the four gaps are as quoted above (exit 0 both times), and ruff reports "All checks
passed!" and "1 file already formatted" (exit 0). Only this leaf's two files were edited or
inspected, and only the `.md` changed in this round. `--sorries` on `general_theorem.chem.py`
and the test suite were not run, since the workflow assigns full-repo checks to the final
judge. No float run. No commit was made.

# h4-k8-topology-winding-from-lifting: the three winding-number facts, from the circle covering

Leaf of [LEAF_B.md](../../LEAF_B.md) (branch H4, closing into K8), kind
textbook (tractability 3/5). Program:
[h4-k8-topology-winding-from-lifting.chem.py](h4-k8-topology-winding-from-lifting.chem.py).

It proves, for a loop `gamma` in `C* = C \ {0}` and a point `w` not on it, the
three facts that
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md)
(the leaf being upgraded) recorded as join J3 "**NOT read**":

- (a) `n(gamma, w)` is locally constant in `w`;
- (b) `n(gamma, w) = 0` for `|w| > max_t |gamma(t)|`;
- (c) if `gamma(t) = exp(a(t) + i b(t))` with `a, b` continuous, then
  `n(gamma, 0) = (b(1) - b(0)) / (2 pi)`.

It serves the same consumers: `h42` T (the region between two curves), `h43`
T(ii), G4-Stokes, and `r2-g3-annulus-embedding-extends` step 1 (its J1 and J4).
It gives separation only: no disc, collar, area, Schoenflies homeomorphism or
smooth Jordan curve.

**Verdict: proved. Strict closure: not established** (basis in the last
section). Every step below is shown as a lemma, from the foundation P0 to P4. The proof of
record is this file. Nothing rests on a paper: the lifting theorems are *proved*
for the concrete covering `q : R -> S^1`, not cited; Hatcher 1.30 and 1.34 were
read (this pass) only as a check. There is no named `sorry` in this markdown, no
join made only by reading, and no open reduction; the program now carries no
`sorry` at all. The only unproved inputs are the foundation P (the real line,
the usual complex exponential, and the standard trigonometry of the circle),
which is elementary analysis, not a theorem read from a paper.

**What this pass is, and what earlier passes did.** This is the third pass on
this lemma, by a different agent from the two before it.

- The *first* pass left a hole: its local-inverse step asserted
  `q(I_k) = S^1 \ {-z}` with no derivation, which is exactly the surjectivity of
  `q`, and it used the half-angle identity without listing it.
- The *second* pass (the previous version of this file) repaired both: it made
  the standard circle trigonometry an explicit foundation fact **P4**, proved
  surjectivity of `q` from it as Lemma E5, and derived the local inverse E4 from
  E5; it also replaced a whole-square covering-homotopy proof of homotopy
  invariance by the shorter pointwise-ratio argument (L3'). That pass did not
  claim strict closure, because it could not be the independent second reader of
  its own file.
- *This* pass is a different agent from the two before it, but a cross-read by
  another pass of the same workflow; it is not shown to be a genuine independent
  reader. It re-read the previous version's whole argument and **re-derived
  every step below from P0 to P4**, found no gap, and
  added an independent second route to the one non-elementary step (L3',
  section "Independent check"). It also removed the program's six `sorry`
  placeholders: chemlean cannot state the topology, and encoding it as `sorry`
  made the strict rule count six gaps. Following the sibling leaves
  [h4-k8-topology-graph-separation-elementary](h4-k8-topology-graph-separation-elementary.md)
  and [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md),
  the topology is now words in this file and not a program claim.

## Sources, read status, joins

- **Hatcher, *Algebraic Topology*, Section 1.3, Propositions 1.30 and 1.34 —
  READ, used only as a check.** The chapter-1 PDF
  (`pi.math.cornell.edu/~hatcher/AT/ATch1.pdf`) was fetched, its text extracted
  with `pdftotext`, and the propositions read at source: 1.30 (the covering
  homotopy property, whose `Y` a point case is path lifting, and whose `Y = I`
  case lifts homotopies) and 1.34 (unique lifting: two lifts of one map that
  agree at a point of a connected domain agree everywhere). **Used:** 1.30's
  path-lifting case and 1.34 agree with L1 and L2 below; both are *proved* here
  for this concrete covering, so they are checks, not premises. **Not used:**
  1.31 (injectivity of `p_*`), 1.33 (the lifting criterion), and the square case
  of 1.30 — except inside the independent-route cross-check of L3', where 1.30's
  square case is used and named as a read input of that cross-check alone.
  Nothing in the proof of record rests on the read text.
- **Leaves read for this leaf.**
  r3-k8-topology-essential-jordan-separates-cylinder (in full; its J3 is what is
  being proved);
  h4-k8-topology-read-jordan-winding-essential-separation (in full; its Lemma A
  is the same statement); H-ROUND3.md section k8; LEAF_B.md sections H/H6/H7;
  H-README.md; CORE-H-k8-topology.md; the headers of the sibling r3-k8 and
  h4-k8 leaves (including graph-separation-elementary and sphere-jordan-read,
  whose no-program-`sorry` convention is followed here).
- **Not read, not used.** Thomassen, *The Jordan-Schoenflies theorem and the
  classification of surfaces*; Schoenflies; invariance of domain; the sphere
  Jordan theorem; Mayer-Vietoris; singular homology. None is needed here: this
  leaf uses only the covering space of the circle.
- **Joins made only by reading: none.** The only unproved inputs are the
  foundation P below, the elementary analysis and trigonometry of `R`, `C` and
  the circle.
- A float run is a guess and not a proof; none is used.

## Foundation P (the base; elementary analysis and trigonometry, not a "read theorem")

- **P0.** `R` is a complete ordered field with its order topology; `C = R^2`
  with its product topology; `S^1 = {z in C : |z| = 1}` with the metric
  `|z - z'|`. `exp : C -> C` is the usual complex exponential; for real `a, b`,
  `exp(a + i b) = e^a (cos b + i sin b)` and `|exp(a + i b)| = e^a > 0`, where
  `e^a` is the real exponential. `q : R -> S^1` is `q(s) = exp(2 pi i s) =
  (cos 2 pi s, sin 2 pi s)`.
- **P1 (the exponential on the line).** For all real `s, t`: `q(s + t) =
  q(s) q(t)`, `q(0) = 1`, `|q(s)| = 1`.
- **P2 (the kernel).** `q(s) = 1` iff `s` is an integer; hence `q(s) = q(t)`
  iff `s - t` is an integer.
- **P3 (elementary topology of `R`).** `[0,1]` and `[0,1]^2` are compact and
  connected; a continuous image of a connected set is connected; a continuous
  map from a compact metric space into a metric space is uniformly continuous
  and attains its maximum and its minimum. `Z` is a discrete subset of `R`, so
  a continuous map from a connected set into `Z` is constant.
- **P4 (trigonometry of the circle).** `cos, sin : R -> R` are continuous with
  `cos^2 + sin^2 = 1`, `cos 0 = 1`, `sin 0 = 0`; `arctan : R -> (-pi/2, pi/2)`
  is continuous; and for every real `t`, with `theta = 2 arctan t in (-pi, pi)`,
  `cos theta = (1 - t^2)/(1 + t^2)` and `sin theta = 2 t/(1 + t^2)`.

P1 and P2 are the facts about `q` that are used; P4 is the standard
trigonometry of the circle. Everything else in this leaf is proved from P0 to
P4. P4 is the input the first pass used without stating it (in its E5); it is
listed here, and the surjectivity it yields is *proved* as E5 below rather than
assumed.

**Consequences of P, proved here.**

- **E2 (Lipschitz bound; a continuity remark, not needed below).** For all real
  `u, u'`, `|q(u) - q(u')| <= 2 pi |u - u'|`. *Proof.* `q(u) - q(u') = q(u')
  (q(u - u') - 1)` (P1), and `|q(u')| = 1`, so `|q(u) - q(u')| = |q(u - u') -
  1|`. With `v = u - u'` and `theta = 2 pi v`, `q(v) - 1 = (cos theta - 1,
  sin theta)`, so `|q(v) - 1|^2 = (cos theta - 1)^2 + sin^2 theta = 2 - 2 cos
  theta = 4 sin^2(theta/2)`, giving `|q(v) - 1| = 2|sin(pi v)| <= 2 pi |v|`. QED.
- **E3.** `q(1/2) = -1`. *Proof.* `q(1/2)^2 = q(1) = 1` (P1), so `q(1/2)` is a
  square root of `1` in `S^1`; by P2 it is `1` only if `1/2 in Z`, which it is
  not. Hence `q(1/2) = -1`. QED.
- **E5 (a continuous argument on the circle minus a point; surjectivity of q).**
  Define `arg : S^1 \ {-1} -> (-pi, pi)` by
  `arg(w) := 2 arctan( Im w / (1 + Re w) )`. Then (i) `arg` is continuous;
  (ii) `q( arg(w) / (2 pi) ) = w` for every `w in S^1 \ {-1}`; and (iii) `q :
  R -> S^1` is **surjective**.
  *Proof.* (i) On `S^1 \ {-1}`, `|w| = 1` and `w != -1` give `Re w > -1`, so
  `1 + Re w > 0`; hence `w -> Im w / (1 + Re w)` is continuous and `arg`, its
  composition with the continuous `2 arctan` (P4), is continuous.
  (ii) Write `w = (x, y)`, so `x^2 + y^2 = 1` and `x = Re w > -1`. Put
  `t := y / (1 + x) in R` and `theta := 2 arctan t in (-pi, pi)`. Then
  `1 + t^2 = ((1 + x)^2 + y^2)/(1 + x)^2 = (1 + 2x + x^2 + y^2)/(1 + x)^2 =
  (2 + 2x)/(1 + x)^2 = 2/(1 + x)`, so
  `cos theta = (1 - t^2)/(1 + t^2) = ((1 + x)^2 - y^2)/((1 + x)^2 + y^2) =
  (1 + 2x + x^2 - y^2)/(2(1 + x))`; using `y^2 = 1 - x^2` the numerator is
  `1 + 2x + x^2 - 1 + x^2 = 2x(1 + x)`, so `cos theta = x`; and
  `sin theta = 2t/(1 + t^2) = 2 y/(1 + x) · (1 + x)/2 = y` (P4). Hence
  `q(theta/(2 pi)) = (cos theta, sin theta) = (x, y) = w` (P0). And
  `arg(w) = 2 arctan(y/(1 + x)) = theta`. (iii) For `w in S^1`: if `w != -1`,
  (ii) gives `w = q(s)` with `s = arg(w)/(2 pi)`; if `w = -1`, then `w =
  q(1/2)` by E3. QED.

## Definitions

- **D1.** A **loop** in a space `X` is a continuous `f : [0,1] -> X` with
  `f(0) = f(1)`. We write `S^1` for `[0,1]/{0,1}` where convenient.
- **D2.** A **lift** of a map `f : Y -> S^1` is a continuous `f~ : Y -> R` with
  `q o f~ = f`.
- **D3.** For `z in S^1`, `q^{-1}(z) = {eta in R : q(eta) = z}` is a coset of
  `Z` (P2); by E5(iii) it is nonempty.

## Lemma E4 (local inverse of q)

Let `z = q(theta)`. Then `q^{-1}(S^1 \ {-z})` is the disjoint union of the open
intervals `I_k = (theta + k - 1/2, theta + k + 1/2)`, `k in Z`; for each `k`
the restriction `q|I_k : I_k -> S^1 \ {-z}` is a bijection, and its inverse
`rho_k` is continuous.

*Proof.* By P2, `q(v) = -z = q(theta + 1/2)` iff `v - theta - 1/2` is an
integer, a discrete set; so `q^{-1}(S^1 \ {-z})` is `R` minus the points
`theta + k + 1/2`, that is the disjoint union of the `I_k`.

*Injectivity on `I_k`.* If `u, u' in I_k` with `q(u) = q(u')`, then `u - u' in
Z` (P2) while `|u - u'| < 1` (the interval has length `1`), so `u = u'`.

*Image is `S^1 \ {-z}`.* `q(I_k) subset S^1 \ {-z}`, because `q(s) = -z` iff
`s in theta + 1/2 + Z` (P2), and no such point lies in the open interval `I_k`.
Conversely let `y in S^1 \ {-z}`. By E5(iii), `y = q(s)` for some `s in R`.
Then `s` is not in `theta + 1/2 + Z` (else `y = q(s) = -z`), so `s in I_k` for
some `k`, giving `y in q(I_k)`. Hence `q(I_k) = S^1 \ {-z}` and, with
injectivity, `q|I_k` is a bijection.

*The inverse, and its continuity.* For `y in S^1 \ {-z}`, `w := y / z` lies in
`S^1` and `w != -1` (as `y != -z`), so `arg(w) in (-pi, pi)` is defined by E5
and `arg(w)/(2 pi) in (-1/2, 1/2)`. Define

    rho_k(y) := theta + k + arg(y / z) / (2 pi) in I_k.

Then `q(rho_k(y)) = q(theta) q(k) q(arg(y/z)/(2 pi)) = z · 1 · (y/z) = y`, using
P1, `q(k) = 1` for `k in Z` (P2) and E5(ii); so `rho_k` is the inverse of
`q|I_k`. It is continuous because `y -> y/z` is continuous and `arg` is
continuous on `S^1 \ {-1}` (E5(i)), the composition `y -> arg(y/z)` having
values in `(-pi, pi)` and image in the open interval `(-1/2, 1/2)` after the
division. QED.

*Remark (a local expansion bound, recorded for the consumers; not needed
below).* For `u, u' in I_k` with `|u - u'| <= 1/2` one has
`|u - u'| <= (1/4) |q(u) - q(u')|`, since `|q(u) - q(u')| = 2|sin(pi (u - u'))|
>= 4|u - u'|` there (the function `x -> sin(pi x) - 2x` is concave on `[0, 1/2]`
with zeros at `0` and `1/2`, so `sin(pi x) >= 2x`, and `sin` is odd). The bound
is local: at `|v| = 3/4` the inequality `|sin(pi v)| >= 2|v|` fails, which is
why the inverse is proved continuous above by its explicit formula, not by a
global Lipschitz claim.

## Lemma L1 (path lifting for q)

Let `f : [0,1] -> S^1` be continuous and let `s0 in R` satisfy `q(s0) = f(0)`.
Then there is a continuous `f~ : [0,1] -> R` with `q o f~ = f` and
`f~(0) = s0`.

*Proof.* By E4, for each `z in S^1` and each `eta in q^{-1}(z)` there is a
continuous local inverse `sigma_z^eta : S^1 \ {-z} -> R` of `q`, defined on the
arc `S^1 \ {-z}` containing `z`, with `sigma_z^eta(z) = eta`: `eta` lies in
exactly one component `I_k` of `q^{-1}(S^1 \ {-z})` (where `q(theta) = z`), and
`sigma_z^eta` is `rho_k`. Since `f` is uniformly continuous (P3), choose
`delta > 0` such that `|t - t'| < delta` implies `|f(t) - f(t')| < 1`. Then
`f(t) != -f(t')` (a point is at distance `2` from its antipode). Choose `n`
with `1/n < delta` and put `t_k = k/n`, `k = 0, ..., n`.

Define `f~` inductively on `[t_{k-1}, t_k]`. Suppose `f~(t_{k-1}) = eta_{k-1}`
with `q(eta_{k-1}) = f(t_{k-1})`. For `t in [t_{k-1}, t_k]` we have
`|t - t_{k-1}| <= 1/n < delta`, so `f(t) in S^1 \ {-f(t_{k-1})}`; set

    f~(t) = sigma_{f(t_{k-1})}^{eta_{k-1}}( f(t) ).

This is continuous on `[t_{k-1}, t_k]`, satisfies `q o f~ = f` there, and at
`t_{k-1}` equals `eta_{k-1}`, so consecutive pieces agree at their shared
endpoint. The piecewise function on `[0,1]` is therefore continuous, and
`f~(0) = s0` by the choice `eta_0 = s0`. QED.

## Lemma L2 (unique lifting for q)

Let `Y` be connected and let `f~, g~ : Y -> R` be continuous with
`q o f~ = q o g~`. If `f~(y0) = g~(y0)` for one `y0 in Y`, then `f~ = g~`.

*Proof.* Put `h = f~ - g~`. For every `y`, `q(f~(y)) = q(g~(y))`, so `h(y) in
Z` (P2). Thus `h` is a continuous map from the connected `Y` into the discrete
`Z`, hence constant (P3). It is `0` at `y0`, so `h = 0`. QED.

*Remark.* This is Hatcher 1.34 for this covering; it is short here because the
total space is `R` and `q(x) = q(y)` iff `x - y` is an integer.

## Lemma L2b (a loop inside the right half-plane has degree zero)

Let `eta : [0,1] -> S^1` be continuous with `Re eta(t) > 0` for all `t`. Then
`eta` has a continuous lift, `t -> arg(eta(t)) / (2 pi)`; and if `eta` is a
loop then `deg(eta) = 0`.

*Proof.* `Re eta(t) > 0` gives `eta(t) != -1`, so `arg(eta(t))` is defined and
`q( arg(eta(t))/(2 pi) ) = eta(t)` by E5(ii). Hence `t -> arg(eta(t))/(2 pi)` is
a continuous lift. If `eta(0) = eta(1)`, its values at `0` and `1` agree, so its
endpoint difference — which is `deg(eta)` for **any** lift (see the Degree
definition) — is `0`. QED.

## Degree, and its multiplicativity

**Degree.** Let `f : [0,1] -> S^1` be a loop (D1). By L1 it has a lift `f~`
(start from any `s0 in q^{-1}(f(0))`, which is nonempty by E5(iii) and D3).
Since `f(1) = f(0)`, both `f~(0)` and `f~(1)` lie in `q^{-1}(f(0))`, so
`f~(1) - f~(0) in Z`. Define

    deg(f) := f~(1) - f~(0) in Z.

This is independent of the lift: if `f~` and `k~` both lift `f`, then `f~ - k~`
is a continuous map into `Z` on the connected `[0,1]`, hence the constant
`f~ - k~ = c in Z` (P3), and the two endpoint differences agree.

**Lemma L2c (multiplicativity).** For loops `alpha, eta : [0,1] -> S^1` define
the pointwise product `(alpha eta)(t) = alpha(t) eta(t)`. Then `alpha eta` is a
loop and `deg(alpha eta) = deg(alpha) + deg(eta)`.

*Proof.* `alpha eta` is a loop because `alpha(0) eta(0) = alpha(1) eta(1)`. If
`alpha~`, `eta~` are lifts, then `alpha~ + eta~` is continuous and
`q(alpha~ + eta~) = q(alpha~) q(eta~) = alpha eta` (P1), so it is a lift of
`alpha eta`. Hence `deg(alpha eta) = (alpha~ + eta~)(1) - (alpha~ + eta~)(0) =
[alpha~(1) - alpha~(0)] + [eta~(1) - eta~(0)] = deg(alpha) + deg(eta)`. QED.

## Lemma L3' (homotopy invariance of the degree, without the square)

Let `H : [0,1]^2 -> S^1` be continuous with `H(0, s) = H(1, s)` for every `s`.
Then `s -> deg(H(., s))` is constant on `[0,1]`.

*Proof.* For fixed `s` the map `t -> H(t, s)` is a loop, so `Phi(s) :=
deg(H(.,s))` is defined and integer-valued. It suffices to show `Phi` is
locally constant, since `[0,1]` is connected (P3).

Fix `s0 in [0,1]`. By P3, `H` is uniformly continuous on the compact square;
choose `delta > 0` such that `|s - s0| < delta` implies
`|H(t, s) - H(t, s0)| < 1` for **all** `t in [0,1]`. Fix such an `s`, and put

    alpha(t) := H(t, s0),   beta(t) := H(t, s),   eta(t) := beta(t) / alpha(t).

Here `alpha(t) in S^1`, so `alpha(t) != 0` and `eta` is continuous with
`|eta(t)| = |beta(t)| / |alpha(t)| = 1`, i.e. `eta : [0,1] -> S^1`. It is a loop:
`eta(0) = beta(0)/alpha(0) = H(0,s)/H(0,s0) = H(1,s)/H(1,s0) = eta(1)`, using
`H(0,.) = H(1,.)`. And for every `t`,

    |eta(t) - 1| = |beta(t) - alpha(t)| / |alpha(t)| = |H(t,s) - H(t,s0)| < 1,

so `eta(t)` lies in the open disc `D(1,1) = {|z - 1| < 1}`, and `Re eta(t) > 0`
on that disc (as `|eta(t)| = 1`: `Re eta(t) = 1 - |eta(t) - 1|^2/2 > 1 / 2`). By
Lemma L2b, `deg(eta) = 0`. By Lemma L2c, `deg(beta) = deg(alpha) + deg(eta) =
deg(alpha)`, that is `Phi(s) = Phi(s0)`.

So `Phi` is constant on `(s0 - delta, s0 + delta) n [0,1]`, hence locally
constant on `[0,1]`, hence constant on `[0,1]`. QED.

*Remark.* The first pass proved this by lifting the whole square through a
finite grid of local inverses (a covering-homotopy property). The ratio argument
above reaches the same conclusion from path lifting (L1), the discreteness of
`Z` (P3) and the half-plane branch (L2b) alone: `eta` never leaves the disc
`D(1,1)`, where the argument is single-valued, so any lift of `eta` returns to
its start.

## Lemma A (the three winding facts)

Let `gamma : [0,1] -> C*` be a loop and let `w in C` with `w != gamma(t)` for
all `t`. Put

    g_w(t) := (gamma(t) - w) / |gamma(t) - w| in S^1,
    n(gamma, w) := deg(g_w) in Z.

(The denominator is nonzero by hypothesis, so `g_w` is continuous; it is a loop
because `gamma(0) = gamma(1)`.)

Then:
(a) `n(gamma, .)` is locally constant on `C \ gamma([0,1])`; more strongly, it
is constant on every connected subset of `C \ gamma([0,1])`.
(b) if `|w| > R := max_t |gamma(t)|`, then `n(gamma, w) = 0`.
(c) if `gamma(t) = exp(a(t) + i b(t))` with `a, b : [0,1] -> R` continuous, then
`n(gamma, 0) = (b(1) - b(0)) / (2 pi)`.

*Proof of (a).* Fix `w` off `gamma`. The function `t -> |gamma(t) - w|` is
continuous and positive on the compact `[0,1]`, so `rho := min_t |gamma(t) - w|
> 0` (P3). Let `w' in C` with `|w' - w| < rho/2`. For every `t`,

    |gamma(t) - w'| >= |gamma(t) - w| - |w' - w| > rho - rho/2 = rho/2 > 0,

so `w'` is also off `gamma`. Put `w_s = (1-s) w + s w'` and

    H(t,s) := (gamma(t) - w_s) / |gamma(t) - w_s|.

The denominator is at least `rho/2 > 0`, so `H` is continuous; and
`H(0,s) = H(1,s)` for every `s` because `gamma(0) = gamma(1)`. By L3',
`deg(H(.,0)) = deg(H(.,1))`, that is, `n(gamma, w) = n(gamma, w')`. So
`n(gamma, .)` is constant on the open ball of radius `rho/2` about `w`, hence
locally constant. `C \ gamma([0,1])` is open (a continuous image of the compact
`[0,1]` is compact, hence closed); a locally constant function on a space is
constant on each connected subset, so `n(gamma, .)` is constant on every
connected subset of `C \ gamma([0,1])`.

*Proof of (b).* Let `|w| > R`. Then for all `t`,
`|gamma(t) - w| >= |w| - |gamma(t)| >= |w| - R > 0`, so `w` is off `gamma`. Put
`gamma_s(t) := (1-s) gamma(t)`, `s in [0,1]`. This is continuous in `(t,s)`, and
`|gamma_s(t)| = (1-s) |gamma(t)| <= R < |w|`, so `gamma_s(t) != w`. Hence

    G(t,s) := (gamma_s(t) - w) / |gamma_s(t) - w|

is a continuous loop homotopy: `G(0,s) = G(1,s)`. By L3',
`n(gamma, w) = deg(G(.,0)) = deg(G(.,1))`. But `G(.,1)` is the constant loop
`t -> -w/|w|`, whose lift is constant, so its degree is `0`. Therefore
`n(gamma, w) = 0`. (The program checks the order step `(1-s) r < W` used here,
and the outer-point step `W - r > 0`.)

*Proof of (c).* Write `gamma(t) = exp(a(t) + i b(t))`. Then `|gamma(t)| =
e^{a(t)} > 0` (P0), so

    g_0(t) = gamma(t) / |gamma(t)| = e^{i b(t)} = q( b(t) / (2 pi) ),

because `q(s) = exp(2 pi i s) = e^{i·2 pi s}` (P0). Thus the continuous map
`b~ := b / (2 pi) : [0,1] -> R` is a lift of the loop `g_0` (a loop since
`gamma(0) = gamma(1)`). By the definition of degree,

    n(gamma, 0) = deg(g_0) = b~(1) - b~(0) = (b(1) - b(0)) / (2 pi).

Also `0` is off `gamma`, because `|gamma(t)| = e^{a(t)} > 0`. QED.

*Remark.* The hypothesis `gamma(0) = gamma(1)` forces `b(1) - b(0)` to be an
integer multiple of `2 pi` (P2), consistent with `n(gamma,0) in Z`; part (c)
does not need that separately, since the degree is an integer by definition.

## Independent check

This pass re-derived each lemma above from P0 to P4 and found every step sound.
For the one step that is not elementary algebra — homotopy invariance, L3' — it
also supplies a **second, independent route**, so that a reader can cross-check
the ratio argument without reusing it.

*Route 2 to L3' (through the covering-homotopy property; read input 1.30).* Let
`H : [0,1]^2 -> S^1` be as in L3'. By L1, `t -> H(t, 0)` has a lift
`f~_0 : [0,1] -> R`. By the covering homotopy property (Hatcher 1.30, read; its
`Y = I` case), `H` lifts to a continuous `H~ : [0,1]^2 -> R` with
`q o H~ = H` and `H~(t, 0) = f~_0(t)`. For each `s`, `t -> H~(t,s)` is a lift
of the loop `t -> H(t,s)`, so `deg(H(.,s)) = H~(1,s) - H~(0,s)`. The map
`s -> H~(1,s) - H~(0,s)` is continuous, and `H(0,s) = H(1,s)` forces
`H~(1,s) - H~(0,s) in Z` (P2), a discrete set; so this integer-valued
continuous function of `s` is constant (P3). Hence `deg(H(.,s))` is constant.
QED (route 2).

Route 2 uses the read Hatcher 1.30 (its square case) and is offered only as a
cross-check; the proof of record is the self-contained ratio argument, which
uses neither 1.30 nor its square case.

*Cross-check of (b).* Independently, the two order steps of (b) are pure real
inequalities, checked by the program: `(1-s) r < W` from `0 <= s <= 1`,
`0 <= r <= R`, `R < W`; and `W - r > 0` from `r <= R < W`.

## What this gives, and what it does not

- It discharges join J3 of
  [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md)
  and Lemma A of
  [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)
  **as a proof**, not a citation.
- In the essential-Jordan argument, `n(gamma, 0) != 0` (from (c) with nonzero
  degree) and `n(gamma, w) = 0` far out (b), while (a) says the value cannot
  change within one component of the complement. That is exactly the separation
  of the two ends `{j > J1}` and `{j < J0}` used by `h42` T, `h43` T(ii),
  G4-Stokes and `r2-g3-annulus-embedding-extends` step 1.
- It gives **no** disc, collar, area, Schoenflies homeomorphism or smooth Jordan
  curve. It also does not prove that the `h42`/`h43` curve is an injective loop
  of nonzero `lambda`-degree; that is a hypothesis of those leaves, not of this
  one.
- The converse of (a) is not claimed.

## Sorries, joins and checks

- **The proof of record is this file.** Every mathematical step is shown above
  as E2, E3, E5, E4, L1, L2, L2b, L2c, L3' and Lemma A. There is no named
  `sorry` in this markdown and no open reduction. The foundation is P0 to P4.
- **Joins made only by reading: none.** Hatcher 1.30 (path-lifting case) and
  1.34 were read and agree with L1 and L2; 1.31, 1.33 and the square case of
  1.30 are not used except inside the route-2 cross-check of L3', which is not
  the proof of record.
- **Program.** chemlean cannot state continuity, a lift, a branch, a covering
  map, a degree or surjectivity, so the topological steps are words in this file
  and are **not** program claims. Following
  [h4-k8-topology-graph-separation-elementary](h4-k8-topology-graph-separation-elementary.md)
  and
  [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md),
  there is **no program `sorry`**: `grep -c "sorry("` on the program is `0`. It
  checks the real-order and integer arithmetic the proof uses: the
  shrinking-segment step of (b), the outer-point step of (b), the half-radius
  step of (a), the additive degree arithmetic of L2c, and the zero-ratio step of
  L3'.
- **Checks run** (this leaf's program only; full-repo checks belong to the final
  judge).
  `uv run chemlean three_bodies/leaves/h4-k8-topology-winding-from-lifting.chem.py`
  prints `winding facts: proved in the .md from the circle argument and
  lifting`, then `three_bodies/leaves/h4-k8-topology-winding-from-lifting.chem.py:
  ok (5 theorems; resting 4 on assumptions)`, exit 0.
  `uv run chemlean --sorries` on the same file prints the same two lines and
  exits 0, listing no `sorry`. `uv run ruff check` prints `All checks passed!`
  and `uv run ruff format --check` prints `1 file already formatted`.
  `general_theorem.chem.py` was not run: this leaf touches no file it uses.
- **Strict closure: not established**, on this basis. (i) Every step is shown
  from P0 to P4; there is no `sorry`, no join made only by reading, and no open
  reduction. (ii) The repo rule also asks for an independent reader of the
  argument. The second pass over this file could not supply one for itself, and
  *this* pass is a different agent that re-read that whole argument, re-derived
  every step from the foundation, found no gap and no missing case, and added an
  independent second route to the one non-elementary step (L3', route 2 above).
  But this is a cross-read of the earlier pass's proof by another pass of the
  same workflow: it is not shown to be a genuine independent agent, and it is
  not a *third*-party review. The sibling
  [h4-k8-topology-graph-separation-elementary](h4-k8-topology-graph-separation-elementary.md)
  reaches the same conclusion on exactly this ground: its header and section 9
  read "Strict closure: not established", precisely because a re-read by the
  author's own side is a second route, not a second agent. So the claim
  `strict_closed = yes` is withdrawn. The mathematics is complete, but strict
  closure is withheld pending a genuine third-party review, which can either
  confirm it or name a gap; if it names one, the proved verdict is withdrawn
  too. The enclosing node H (and H4) is **not** closed: it also needs the other
  H4 leaves, and H does not supply S, T2 or T3.

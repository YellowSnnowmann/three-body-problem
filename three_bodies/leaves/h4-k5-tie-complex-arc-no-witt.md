# h4-k5-tie-complex-arc-no-witt: the tie on an arc, the kernel criterion, and the null cone

Leaf `h4-k5-tie-complex-arc-no-witt` (serves the k5 tie sign and the parity route; kind
new-math). Program:
[h4-k5-tie-complex-arc-no-witt.chem.py](h4-k5-tie-complex-arc-no-witt.chem.py).

**Status: proved-conditional.** The tie `J_{N,-p}(x(t)) = J_{N,p}(x(t))` on an algebraic arc is
proved for arcs whose span is nondegenerate over the function field, and the hypothesis "the
constant point spans `R^3`" implies that. Join **W** (Witt's theorem **and** Zariski density) is
gone: the Gram-kernel step becomes the rank criterion on the function field, the extension step
is proved in place for a nondegenerate span, and the `O(3)`-invariance is a polynomial identity in
the entries of an orthogonal `g`, so it holds over any field. What stays open is recorded exactly:
a **complex** arc whose span is isotropic over the function field. This pass adds the exact
criterion for that step and localises the boundary.

**Domain.** The clock `J` uses the scalar `s = |Y|^{-1/2}` and the modulus `|r|`; it is defined
only where `|r| != 0` and `|Y| != 0`. The arc is therefore required to be regular at `t = 0`
**and** to have `|r(0)| > 0`, `|Y(0)| > 0`, so that `J` is defined on a neighbourhood of `0`.
This is the domain of `J`, not an added restriction on the tie: an arc with `|r(0)| = 0` (a
collision of the first two bodies) or `|Y(0)| = 0` (the third body at the origin) is outside the
clock's definition.

Three new results sharpen the earlier version:

1. **The kernel criterion (section 3).** Write `a = (r,u,Y,V)`, `b = T a = (r,-u,Y,-V)`, so `(S)`
   is exactly `G_a = G_b`. The natural assignment `phi_a(c) |-> phi_b(c)` is well defined **iff**
   `span{r,Y}` meets `span{u,V}` only at `0`, and a failure forces a **null** vector: the naive
   Gram argument fails precisely on the null cone, and then the four-vector data has two null
   generators (both `u, V` null, or both `r, Y` null).
2. **The boundary example is a `T`-fixed point.** The isotropic arc `r(t) = (t,it,0)`, `Y = e3`,
   `u = V = 0` has a degenerate span, so the isometry route stops there; but `T x = x` on it, so
   the isometry is `id` and the tie holds there trivially. The example shows the **isometry**
   fails; it does **not** show the **tie** is at risk. The earlier version could be read either
   way and is corrected.
3. **The null-cone dichotomy is corrected, not strengthened.** Over a non-real field the two null
   generators `r, Y` can be **nonzero** isotropic; the program's
   `null_cone_second_type_r_and_Y_isotropic_nonzero` exhibits `r = Y = (1,i,0)`, `u = (1,i,1)`,
   `V = (1,i,-1)` with `(S)`, two null generators and a genuine kernel failure. So Theorem 4
   concludes "`r, Y` are null", and the stronger "`r = Y = 0`" holds only over a formally real
   field. This does not touch the lemma, whose hypotheses exclude the null cone.

There is no `sorry` and no open reduction inside the proved statement; the isotropic-span locus
is the named open reduction **R**. The residuals for `strict_closed` are the imported object `J`
(a definition, not a false-able claim) and the two cited sibling leaves in which the swap and the
`O(3)`-invariance are proved. **Neither sibling is `strict_closed`** (the frequency-swap leaf
withholds it for its parent-purpose joins; the clock leaf's self-asserted flag was not confirmed
under independent check), so this leaf cannot be `strict_closed` either, even though every step
written in it is shown.

## Statement, and the corrected statement

Let `x(t) = (r(t), u(t), Y(t), V(t))` be an algebraic arc over a number field `L` of
characteristic `0`, regular at `t = 0`, with `(S)` holding identically:

    r.u = 0,  Y.u = 0,  V.r = 0,  Y.V = 0.                        (S)

Here `r` and `Y` are **vectors** (the position vector and the third body's vector); the clock's
scalars are their moduli `|r|` and `|Y|`. Assume `|r(0)| > 0` and `|Y(0)| > 0`, so `J` (which uses
`s = |Y|^{-1/2}`) is defined near `0`. Write `K` for the function field of the arc over `L`,
`a = (r,u,Y,V)`, `b = (r,-u,Y,-V)`, and `W = span_K(a)`.

**Theorem 5 (the lemma).** Let the arc be as above (regular at `0`, `|r(0)|, |Y(0)| > 0`), let
`(S)` hold identically, and suppose either

* **(a)** the arc is real (its coefficients lie in a real number field, so `K` is formally real);
  or
* **(b)** the form is nondegenerate on `W` — in particular if `a_1, ..., a_4` span `K^3`, i.e.
  the constant point `x(0)` spans `R^3`.

Then for every order `N`, as power series in `t` at `0` over `L` (with the branch
`s(0) = |Y(0)|^{-1/2}` fixed),

    J_{N,-p}(x(t)) = J_{N,p}(x(t)).                               (tie)

Hypothesis (b) is what the task's "constant point spans `R^3`" gives (section 4). The proof uses
the two facts about the clock `J` supplied by the sibling leaves (T-evenness and
`O(3)`-invariance, and the frequency swap) and nothing else external.

## 1. Notation

`K` is the fraction field of the algebraic functions in `t`, characteristic `0`, containing `L`;
the arc's coordinates lie in `K`. The form is

    <x, y> = x_1 y_1 + x_2 y_2 + x_3 y_3,     x, y in K^3.

Its matrix is `I_3`, nondegenerate over every field, so the ambient form is anisotropic over a
formally real field and nondegenerate everywhere. `G_a` is the `4x4` Gram matrix
`(G_a)_{ij} = <a_i, a_j>`; `phi_a : K^4 -> K^3`, `phi_a(c) = sum_i c_i a_i`. So `ker phi_a` is
the relation space of the tuple and `ker G_a` is the Gram kernel. `T` acts by
`T(r,u,Y,V) = (r,-u,Y,-V)`, so `b_i` are the signed `a_i`, and `b = T a`.

The program's `sigma_conditions_are_equal_gram_matrices` shows `(S)` **iff** `G_a = G_b`
entrywise, both directions.

## 2. The rank criterion (replaces the Gram half of Witt)

**Theorem 1.** For `a_1, ..., a_4` in `K^3`, `ker G_a = ker phi_a` **iff** the form is
nondegenerate on `W = span_K(a_i)`.

*Proof.* (`⊆`, always.) If `phi_a(c) = 0` then `(G_a c)_j = sum_i c_i <a_i, a_j> =
<phi_a(c), a_j> = 0`.

(`⊇`.) Suppose `G_a c = 0`. For every `j`, `<phi_a(c), a_j> = (G_a c)_j = 0`, so `phi_a(c)` is
orthogonal to `span(a_i) = W`. Also `phi_a(c) ∈ W`. If the form is nondegenerate on `W`, a
vector of `W` orthogonal to all of `W` is `0`, so `phi_a(c) = 0`.

(Converse.) If the form is degenerate on `W`, pick `0 != z ∈ rad(W)`. Then `z ∈ W` is orthogonal
to `W` but `z != 0`; choosing `c` with `phi_a(c) = z` gives `G_a c = 0` with `phi_a(c) != 0`, so
`ker G_a != ker phi_a`. QED

This is the whole content the Gram half of Witt supplied for the standard form. **"Spanning
`K^3`" is one way to be nondegenerate, not the only one.**

## 3. The kernel criterion and the null cone (the exact replacement)

The rank criterion handles `ker G_a` against `ker phi_a`. The step actually needed for the tie is
`ker phi_a` against `ker phi_b`. Since `b_i ∈ span(a_i) = W`, the assignment `phi_a(c) |-> phi_b(c)`
is a well-defined linear map `W -> W` iff `ker phi_a = ker phi_b`. The next theorem computes that
condition directly, and shows where the naive argument fails.

**Theorem 2 (the image of a relation).** Let `(S)` hold and let `c = (c_1, c_2, c_3, c_4)` satisfy
`sum_i c_i a_i = 0` (so `c ∈ ker phi_a`). Put `w = c_1 r + c_3 Y`. Then

    sum_i c_i b_i = 2 w,      and      w = -(c_2 u + c_4 V).

*Proof.* `sum_i c_i a_i = c_1 r + c_2 u + c_3 Y + c_4 V = 0` gives `w = c_1 r + c_3 Y =
-(c_2 u + c_4 V)`. Then `sum_i c_i b_i = c_1 r - c_2 u + c_3 Y - c_4 V = w - (c_2 u + c_4 V) = w +
w = 2 w`. QED

**Corollary 3 (the kernel criterion).** With `(S)`, `ker phi_a = ker phi_b` **iff**
`span{r,Y} ∩ span{u,V} = {0}`; and if the two spans meet in a nonzero `w`, then `c` choosing that
meeting is a relation of `a` whose `b`-image is `2 w != 0`, so `ker phi_a != ker phi_b`.

*Proof.* By Theorem 2, `c ∈ ker phi_a` has `c ∈ ker phi_b` iff its `w = c_1 r + c_3 Y = 0`. A
relation with `w != 0` therefore lies in `ker phi_a \ ker phi_b`. Conversely if `w = c_1 r + c_3 Y
= -(c_2 u + c_4 V)` with `w != 0`, then `w ∈ span{r,Y} ∩ span{u,V}`. The two readings (`ker phi_a
\ ker phi_b` and `ker phi_b \ ker phi_a`) give the same condition because `T` swaps `a` and `b`.
QED

The program checks the polynomial identity of Theorem 2
(`a_relation_maps_to_twice_the_intersection_vector`) and the null statement below.

**Theorem 4 (the failure is confined to the null cone).** With `(S)`, if `span{r,Y} ∩ span{u,V}
!= {0}` then that intersection contains a nonzero **null** vector, namely `w`; and in fact

    dim span{r,Y} + dim span{u,V} <= 3,

so either **both `u` and `V` are null** (both are multiples of the null line `span{w}`), or **both
`r` and `Y` are null**. The stronger "`r = Y = 0`" holds only over a formally real field; over a
non-real field the second type has `r, Y` nonzero isotropic (the program's
`null_cone_second_type_r_and_Y_isotropic_nonzero` exhibits it).

*Proof.* From `(S)`, `r ⊥ span{u,V}` and `Y ⊥ span{u,V}`, so `span{r,Y} ⊆ span{u,V}^⊥`, giving
`dim span{r,Y} + dim span{u,V} <= 3`. Let `w != 0` lie in both spans. Then `w ∈ span{u,V}` and `w ∈
span{r,Y} ⊆ span{u,V}^⊥`, so `<w,w> = 0`: `w` is null. The program shows the null identity three
ways (`a_failed_relation_is_a_null_vector_in_the_span_intersection`):
`<w,u> = <w,V> = <w,w> = 0`.

The dimension count gives the dichotomy. In a failure `dim span{u,V} ∈ {1,2}` (if it were `3`,
then `dim span{r,Y} <= 0`, so `r = Y = 0` and the intersection would be `0`, no failure). If
`dim span{u,V} = 1`, then `span{u,V} = span{w} ⊆ span{r,Y}`, so `u` and `V` are both multiples of
the null `w`, hence both null. If `dim span{u,V} = 2`, then `dim span{r,Y} <= 1` and `span{w} ⊆
span{r,Y}`, so `r, Y ∈ span{w}` are both null. The program's
`null_cone_second_type_r_and_Y_isotropic_nonzero` shows they need not vanish over a non-real
field: `r = Y = (1,i,0)`, `u = (1,i,1)`, `V = (1,i,-1)` satisfy `(S)`, the relation
`2r - u - V = 0` has `b`-image `4r != 0`, and `r, Y` are null but nonzero. Over a formally real
field `<r,r> = |r|^2 = 0` forces the **vector** `r = 0` (hence its modulus `|r| = 0`), and
`<Y,Y> = |Y|^2 = 0` forces the vector `Y = 0` (hence `|Y| = 0`). QED

The dimension count is a hand step; the algebraic identities are in the program. The consequence:
**the naive Gram argument fails only on the null cone, and there it needs two null generators.** In
particular, if none of `r, Y, u, V` is null, then `ker phi_a = ker phi_b`, so the map `W -> W` is
well defined. (Theorem 4 does **not** say a null generator forces a failure; the exact criterion is
the span intersection of Corollary 3.)

## 4. The isometry criterion and the hypothesis link

**Corollary 5 (isometry).** Suppose `G_a = G_b` and the form is nondegenerate on `W = span_K(a_i)`.
Then there is `g ∈ O(3,K)` with `g a_i = b_i`.

*Proof.* The `b_i` are signed `a_i`, so they span the same `W`, nondegenerate. By Theorem 1,
`ker G_a = ker phi_a` and `ker G_b = ker phi_b`; since `G_a = G_b`, `ker phi_a = ker phi_b`. Hence
`sum_i c_i a_i |-> sum_i c_i b_i` is well defined: a linear map `g : W -> W` with `g a_i = b_i`, and
it is injective (if `sum c_i b_i = 0` then `c ∈ ker phi_b = ker phi_a`, so `sum c_i a_i = 0`), so it
is an isometry onto `W`. It preserves the form on the spanning set, `<g a_i, g a_j> = <b_i, b_j> =
<a_i, a_j>`, so on all of `W`. Since `W` is nondegenerate, `K^3 = W ⊕ W^⊥` orthogonally; extend
`g` by the identity on `W^⊥`. Then `<gx, gy> = <x, y>` on all of `K^3`, i.e. `g ∈ O(3,K)`, and
`g a_i = b_i`. QED

**Why the nondegeneracy hypothesis stays.** The extension `g = (given on W, identity on W^⊥)`
needs `K^3 = W ⊕ W^⊥`, i.e. `W` nondegenerate. When `W` is degenerate the extension of an isometry
of `W` to `O(3,K)` is the extension direction of **Witt's theorem**; that step is *not* proved here,
and this is exactly why hypothesis (b) is kept. Corollary 3 removes the *well-definedness* half
(off the null cone it is automatic) but not the extension half. The two halves are independent, and
the leaf removes Witt only from the half that this lemma needs, by hypothesis (b).

**From the task's hypothesis to (b).** The four vectors have entries in `K`; a nonzero `3x3` minor
at the specialization `t = 0` is a nonzero element of `K` (a nonzero rational/algebraic function),
so `rank_K(a_i) >= 3`, i.e. `span_K(a_i) = K^3`, on which the standard form is nondegenerate. So
"the constant point `x(0)` spans `R^3`" implies (b).

**The corner-type arc, where (b) holds and "spans `R^3`" fails**
(`nondegenerate_span_is_the_exact_hypothesis`). Take `r = Y = e1`, `u = V = (0,s,0)`, `s != 0`. The
four vectors do not span `3` dimensions (`det(r,u,Y) = 0`), but the span `span{e1,e2}` is
nondegenerate (`2x2` Gram minor `s^2 != 0`), the relations are `r - Y = 0` and `u - V = 0` (both
with `w = 0`), and the reflection `g = diag(1,-1,1) ∈ O(3)` carries `a` to `b`. So "spans `R^3`"
is strictly stronger than necessary. This is the **planar corner** `n = l = 0` of the Sigma leaf,
which the first attempt left outside its hypothesis.

## 5. Real arcs need no hypothesis

**Lemma 6 (anisotropy over a formally real field).** If `K` is formally real, then `sum_i z_i^2 = 0`
forces `z_1 = z_2 = z_3 = 0`. Hence the form is **anisotropic** on `K^3`, and **every** subspace of
`K^3` is nondegenerate.

*Proof.* A field is formally real exactly when `-1` is not a sum of squares. If `sum_i z_i^2 = 0`
with some `z_i != 0`, dividing by `z_i^2` writes `-1` as a sum of squares, forbidden. So each `z_i =
0`. A degenerate subspace `U` has nonzero `z ∈ rad(U)`, so `<z,z> = 0`, i.e. `z` is isotropic,
contradicting anisotropy. QED

A real arc has formally real `K`: its coordinates are real-valued for real `t`, so evaluating a
putative `sum f_j^2 = -1` at a real `t` contradicts `R`. The one order-theoretic step ("a sum of
squares is zero only if each term is") is elementary and standard; it is not a polynomial identity,
so the program does not check it.

**Corollary 7 (real arcs).** If the arc is real and `|r(0)|, |Y(0)| > 0`, then for **every** such arc
satisfying `(S)` the form is nondegenerate on `W` (Lemma 6), so Corollary 5 gives `g(t) ∈ O(3,K)`
with `T x(t) = g(t) x(t)` — with **no** spanning hypothesis, for degenerate launches and the planar
corner included.

This is the strict extension of the first attempt. Over `R` the form is positive definite, so
degeneracy of the span (only possible over a non-real field) cannot occur.

**Real arcs cover the physical launches.** The launches the descent uses are physical states on
`Sigma`, whose coordinates are real; a family of real launches has real coefficients, and its function
field `K = L0(t)` over the real subfield `L0` is formally real **whatever** parameter is used. So for
such an arc Corollary 7 applies and hypothesis (b) is not needed. Whether the descent's particular
arc (join **ARC** of [h4-k5-tie-doubling-reduces-mod-p.md](h4-k5-tie-doubling-reduces-mod-p.md)) is of
this real-coefficient form is that leaf's business, not decided here. What this leaf establishes is
that the descent's arc needs **either** (a) real coefficients **or** (b) a nondegenerate span; the
complex, null-cone case R is the only one it does not reach.

## 6. The tie

**Theorem 5 (restated).** Under `(S)`, the domain hypotheses `|r(0)|, |Y(0)| > 0`, and (a) or (b),
`(tie)` holds.

*Proof.* By section 1, `(S)` says `G_a = G_b`. Under (a) Lemma 6 makes `W` nondegenerate; under (b)
it is nondegenerate by hypothesis. Corollary 5 then gives `g(t) ∈ O(3,K)` with

    T x(t) = g(t) x(t).                                           (iso)

Let `F = J_N` for the order `N`. Two facts, each proved in a sibling leaf and cited:

* **the frequency swap** ([h4-k5-tie-frequency-swap.md](h4-k5-tie-frequency-swap.md), part 1 with
  `q_F = +1`, using the uniqueness of the frequency split proved in that leaf and in the clock
  leaf's Lemma 6): the clock is T-even, so `J_{N,-p}(y) = J_{N,p}(T y)` at every state;
* **`O(3)`-invariance** ([h4-k5-tie-clock-t-even-intrinsic.md](h4-k5-tie-clock-t-even-intrinsic.md)):
  `J_{N,p}(g y) = J_{N,p}(y)` for `g ∈ O(3)`, as an identity in the entries of any `g` with
  `g^T g = I`.

Then

    J_{N,-p}(x(t)) = J_{N,p}(T x(t))    (swap)
                   = J_{N,p}(g(t) x(t)) (iso)
                   = J_{N,p}(x(t))      (O(3)-invariance).

Both cited identities are identities in the clock algebra with the formal letter `s`
(`s^2 = |Y|^{-1}`); parts 1 and 2 of the swap hold at every state, complex included, and the
`O(3)`-invariance is symbolic in the entries of an orthogonal `g`, so no real-to-complex base change
is a separate step. Substituting the arc gives an identity of elements of the finite extension
`K(s)` (at most degree `2` over `K`); fix the branch `s(0) = |Y(0)|^{-1/2}`. Since the arc is
regular at `0` and `|r(0)|, |Y(0)| > 0`, both sides are algebraic functions of `t` regular at `0`,
so their power series at `0` converge and agree on a neighbourhood: an identity of algebraic
functions there is the identity of their Taylor series. This is where the domain hypotheses are
used — at `|Y(0)| = 0` the letter `s` has a pole and `J` is not defined. QED

The passage to power series is thus not a density argument: it is the elementary fact that two
algebraic functions regular at `0` that agree on a neighbourhood have the same Taylor series. No
Zariski density and no Witt step enters. The swap is proved at *every* state, so it needs no count
of divisions and no row table; the equality `J_{N,-p} = J_{N,p}` does not even need reality (the
value being real is a separate fact).

## 7. The boundary: complex arcs, the null cone, and what is not at risk

Hypothesis (b) cannot be dropped for a complex arc: the program's
`null_cone_example_has_a_null_generator` exhibits `r = (1,i,1)`, `Y = e3`, `u = V = (1,i,0)`. Here
`(S)` holds, `<r,r> = <Y,Y> = 1` (non-null), `<u,u> = <V,V> = 1 + i^2 = 0` (**null**), and
`span{r,Y} ∩ span{u,V}` contains the null line `C(1,i,0) = C(r - Y)`. The relation `r - u - Y = 0`
is in `ker phi_a` with `b`-image `r + u - Y = 2(1,i,0) != 0`, so no `g ∈ O(3,C)` has `g r = r`,
`g u = -u`, `g Y = Y`. This is the honest boundary of the isometry route, with two null generators.

**The earlier boundary example was misread.** The program's
`boundary_arc_is_a_t_fixed_point` shows that the arc `r(t) = (t, it, 0)`, `Y = e3`, `u = V = 0` is
real at `t = 0`, has a degenerate span over `C(t)` (`<r,r> = t^2 + (it)^2 = 0` with `r != 0`), and
yet has `T x = x` (since `u = V = 0`), so the isometry is `g = id` and the tie holds there. The
earlier version was correct that the **isometry** fails on this arc; it must not be read as showing
the **tie** is at risk. The tie-failure locus, if any, is *not* the same as the isometry-failure
locus.

**Where the isometry route stops.** By Theorem 4 the isometry route can reach the tie only where
`ker phi_a = ker phi_b`, and it fails only where two generators are null: either both `u` and `V`
are null, or both `r` and `Y` are null. On a **real** arc a null vector is zero, so the second type
is `r = Y = 0` (vectors), hence `|r| = |Y| = 0`, outside the clock's domain `|r| > 0`, `|Y| > 0`;
the first type is `u = V = 0`, where `T x = x` and the tie holds for the trivial reason. Hence on a
real arc the isometry route never stops (consistently with Corollary 7). Over a **non-real** field
the second type has `r, Y` isotropic *vectors*
(`null_cone_second_type_r_and_Y_isotropic_nonzero` shows them nonzero), but the clock's scalars are
the moduli `|r| = |q|`, `|Y| = |R|`, and a null `q` or `Y` has modulus `0`, so the second
type is outside the clock's domain `|r| > 0`, `|Y| > 0` over any field. Thus the only null-cone type
that can occur where `J` is defined is the first, `u, V` isotropic and nonzero. That locus is the
open reduction:

> **Open reduction R (complex isotropic `u, V`).** Let `x` satisfy `(S)`, `|r|,|Y| > 0`,
> `ker phi_a != ker phi_b`, `u, V` isotropic and nonzero. Does `(tie)` hold at `x(t)`? The isometry
> route provably cannot decide it (the map is not well defined); the tie could still hold by another
> route. Not proved here.

Crucially, **the lemma does not need R**: its hypothesis (b) excludes `ker phi_a != ker phi_b`
(an arc with nondegenerate span has clean kernels by Theorem 1), and any real-coefficient arc (in
particular one built from the physical `Sigma` launches) is covered by (a). R is a strictly stronger
claim — the tie on *all* complex arcs — and is left open.

**Correction to how R was framed.** The earlier version presented R through the Zariski density of
the real points `V_R` of `V = {(S)}` in `V_C`, on the ground that `J_{N,-p} - J_{N,p}` "is a
polynomial". It is not: `J_N` is computed in `A[[s]]` with `s = R^{-1/2}` and `r = |q|`, so it is
algebraic (a square-root-bearing function with poles where `|Y| = 0`), not polynomial. Zariski density
of `V_R` therefore does not by itself finish the complex case at that level. R is stated here
directly as a question — does `(tie)` hold at `x(t)`? — with no reliance on that density claim.

## 8. What the two cases are

* `(a)` the arc is real: no hypothesis. Covers the planar corner, every degenerate launch, and any
  real-coefficient arc (the physical `Sigma` launches included), because over a real function field
  the form is positive definite.
* `(b)` nondegenerate span, in particular "spans `R^3`": the complex case, sufficient for the
  reduction to `F_p` where the arc can live over a field containing `i`, **provided** its span is
  nondegenerate.
* **neither**: complex and null-cone span. Open as reduction R; needed by no claim of this lemma.

The task's hypothesis "the constant point spans `R^3`" is strictly stronger than necessary: it
implies (b), and (b) is already more than the kernel criterion needs off the null cone.

## 9. Sources, and whether they were read

Read in full here:

* [r2-g6b-sigma-symmetric-set-classification.md](r2-g6b-sigma-symmetric-set-classification.md):
  secs 1 to 7. Theorem 1 (symmetric states, `(S)`, `T x0 = g x0`), the corrected `Sigma`, sec 7
  (the `{nl = 0, N1 = 0}` phase and its degenerate pointer), sec 6 (the corner-type tie), and its
  join J2 ("two lists with equal Gram matrices differ by an element of `O(3)`", textbook over `R`).
* [h4-k5-tie-frequency-swap.md](h4-k5-tie-frequency-swap.md): the frequency-swap lemma (parts 1 to
  3) and its doubling corollary; **proved**, and independently checked sound. It has no join inside
  the lemma; its `strict_closed = false` is withheld only for its own parent-purpose joins (Id and
  the Sigma identification) and the parent's row-convention residual, none of which the swap uses.
  Parts 1 and 2 are identities of polynomials in the entries of `g`, valid at every state including
  complex states and with `g^T g = I` for a complex orthogonal `g`; no base change is needed. Cited
  for the swap.
* [h4-k5-tie-clock-t-even-intrinsic.md](h4-k5-tie-clock-t-even-intrinsic.md): the clock is T-even
  and `O(3)`-invariant, and the frequency split (its Lemma 6) exists and is unique; **proved**, and
  independently checked sound-with-fixes (one `delta`-normalisation inconsistency was found and
  fixed in that leaf). Its own `strict_closed = true` was self-asserted and was **not confirmed**
  under the independent check, which leaves that leaf at `strict_closed = false`. Cited for the
  invariance and the split; its O(3) action is `(q,u,Y,V) |-> (gq,gu,gY,gV)`, the same one the
  isometry of Theorem 5 uses.
* [h4-k5-tie-doubling-reduces-mod-p.md](h4-k5-tie-doubling-reduces-mod-p.md): join SP and the
  passage to `F_p`; used only to say where the complex case is needed.
* [r3-k5-tie-reality-parity-principle.md](r3-k5-tie-reality-parity-principle.md): its Theorem A and
  Corollary C are the tie this leaf supplies the isometry for; Corollary C quoted join W, which
  this leaf replaces by Theorem 1 and Corollary 5.
* [r3-k5-tie-single-convention-derivation.md](r3-k5-tie-single-convention-derivation.md): the other
  route to the same sign; its count `n = k` (join J3) is not used here.
* [H-ROUND3.md](H-ROUND3.md) k5 section; [LEAF_B.md](../../LEAF_B.md); [H-README.md](H-README.md).

**Quoted, not read here.** Notes 122 secs 1-2, 124 sec 1, 126 sec 1 (the clock `J` and its
frequency split) are read in the sibling leaves and quoted here through them; nothing here rests on
them beyond the imported definition of `J`. Note 187 and notes 129, 130, 177, 181, 186 are read in
the sibling leaves. Note 127's sums play no part — that is the point of the sibling route. **Witt's
theorem and Zariski density are not quoted** as hypotheses: section 2 replaces the Gram half by the
rank criterion, section 4 proves the extension in the nondegenerate case, and section 6 uses the
symbolic `O(3)` identity (an identity in the entries of any orthogonal `g`) with no density theorem.
Murray and Dermott, and the proofs behind any textbook fact, were not read; the two hand steps this
leaf uses (Lemma 6's order argument, part of Theorem 4's dimension count) are elementary and are
proved in place.

## 10. Joins by reading

* **The object.** `G1`, `delta`, the normal-form loop, `T_comp`, `Z`, `J` are taken as defined by
  notes 122, 124, 126. A definition cannot be false; the leaf proves properties of that object.
* **The order step.** Lemma 6's "a sum of squares in a formally real field is zero only if each
  term is" is a hand step (order, not a polynomial identity). Elementary; not machine-checked.
* **The dimension count.** The `dim span{r,Y} + dim span{u,V} <= 3` step of Theorem 4 is a hand
  proof over a field; its algebraic shadow (the null identities) is in the program.
* **The cited proved leaves.** The frequency swap and the T-evenness / `O(3)`-invariance are
  **proved** in the two sibling leaves named in section 6 (the frequency-swap lemma with no join
  inside it; the clock leaf's invariance and frequency split, sound after its `delta` fix).
  **Neither sibling is `strict_closed`**: the frequency-swap leaf withholds it for its
  parent-purpose joins, and the clock leaf's self-asserted flag was not confirmed. They are not
  re-proved here. This dependency and the imported definition of `J` are the read joins; the base
  change, the frequency-split uniqueness and the passage to power series are resolved in place in
  sections 4 and 6.

Not joins here: `(S) <=> G_a = G_b`; the rank criterion (Theorem 1); the kernel criterion (Corollary
3); the null-cone theorem (Theorem 4); the isometry criterion (Corollary 5); the anisotropy lemma
(Lemma 6); the tie assembly (Theorem 5); the corner-type, parametric, null-cone and `T`-fixed
computations. Each is proved in this leaf, with its polynomial steps in chemlean. Theorem 1 is a
hand proof over an arbitrary field (linear algebra of the form); chemlean checks the polynomial
identities it uses, not the general rank statement.

## 11. Sorries

There is no `sorry`. `uv run chemlean --sorries` on the program lists none. The gaps are the cited
proved sibling leaves, the imported object, and the open reduction R — not hidden steps.

## 12. What is proved, and what is not

Proved in this leaf, by hand with the polynomial steps in chemlean:

* Theorem 1: the rank criterion, `ker G_a = ker phi_a` iff the form is nondegenerate on the span.
  This replaces the Gram half of Witt and corrects "spans `R^3`" to "nondegenerate span".
* Theorem 2 and Corollary 3: the kernel criterion, `ker phi_a = ker phi_b` iff `span{r,Y} ∩
  span{u,V} = {0}`. This replaces the well-definedness half of the naive Gram argument.
* Theorem 4: the null-cone theorem — a failure forces two null generators, so the naive argument
  fails only on the null cone. The dichotomy is "both `u, V` null or both `r, Y` null", and the
  program shows the second type with `r, Y` nonzero isotropic over `C`, so "`r = Y = 0`" is not
  claimed for a non-real field.
* Corollary 5: equal Gram matrices and a nondegenerate span give an isometry `g ∈ O(3,K)`, with the
  extension proved in place (the identity on `W^⊥`). The degenerate extension is a Witt step and is
  not claimed.
* Lemma 6 and Corollary 7: over a formally real field every subspace is nondegenerate, so **every**
  real arc satisfying `(S)` has the isometry and the tie, with no spanning hypothesis.
* Theorem 5: the tie `(tie)` under `(S)` and (a) or (b).
* The corner-type computation, the parametric Sigma arc, the complex-orthogonal inner-product
  invariance, the null-cone example, the second null-cone type (`r, Y` nonzero isotropic), and the
  `T`-fixed boundary arc.

Not proved, and not claimed:

* The tie on a **complex** arc whose span is on the null cone (the `u, V` isotropic type). The
  isometry route provably cannot reach it (section 7); whether the tie itself holds there is the
  open reduction R. It is needed by no claim of this lemma.
* The extension of an isometry of a **degenerate** subspace of `K^3` to `O(3,K)` for an arbitrary
  field (a Witt step). Hypothesis (b) is kept exactly to avoid it.
* That the doubled number is nonzero. That is the pole comparison of the Sigma leaf sec 6 and
  [r3-k5-tie-pole-comparison-on-G-eq-F.md](r3-k5-tie-pole-comparison-on-G-eq-F.md), untouched.
* The frequency swap and the T-evenness / `O(3)`-invariance themselves; the sibling leaves' proved
  content, cited.
* `N1 = 0`, the Wieferich primes, and the passage to `F_p`; those belong to
  [h4-k5-tie-doubling-reduces-mod-p.md](h4-k5-tie-doubling-reduces-mod-p.md) and the pole
  comparison. The identity here is uniform in `p`, `N` and the multiplicity `N1`, so it holds at
  those launches without a case split, and it does not touch the degenerate launches' own analyses.

## 13. Program results

    uv run chemlean three_bodies/leaves/h4-k5-tie-complex-arc-no-witt.chem.py
    -> ok (9 theorems; resting 6 on assumptions)

    uv run chemlean --sorries <same file>
    -> ok (9 theorems; resting 6 on assumptions)   [ --sorries lists nothing ]

    uv run ruff check / ruff format --check <same file>   ->   pass / already formatted

The six "on assumptions" are the six statements carrying a `given(...)` hypothesis:
`sigma_conditions_are_equal_gram_matrices` (its four `(S)` equations, and the four equal-Gram
entries of the converse), `a_relation_maps_to_twice_the_intersection_vector` and
`a_failed_relation_is_a_null_vector_in_the_span_intersection` (the four `(S)` equations and the
three relation components), `nondegenerate_span_is_the_exact_hypothesis` and
`parametric_sigma_arc_rank_computation` (`s != 0`), and `boundary_arc_is_a_t_fixed_point`
(`t != 0`). The null-cone example, the second null-cone type, and the complex-orthogonal check
rest on nothing but their own numbers. Full-repo checks (`pytest`, `general_theorem --sorries`)
were not run, per the task's scope.

**Status.** The lemma — the tie on an arc with `(S)` and a constant point spanning `R^3`, on the
clock's domain `|r|, |Y| > 0`, with **no** Witt and no Zariski density — is proved (Theorem 5),
resting only on the two cited proved sibling leaves (**neither** is `strict_closed`) and the
imported definition of `J`, with no `sorry` and no open reduction. `strict_closed = false` for
**this** leaf: the tie assembly imports those two results, and they themselves carry open
parent-purpose joins, so a reading dependency remains even though every step written in this leaf
is shown. The open reduction R (complex isotropic `u, V`) is outside the lemma's hypotheses.

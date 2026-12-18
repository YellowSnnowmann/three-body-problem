# h41. The graph transform with p-dependent constants

Lemma `h41-graph-transform-gap`. It serves H41 of the
[proof tree](../../LEAF_B.md) and fills the last paragraph of
[note 184](../notes/184-b-polar-band.md), section 3.
Checks: [h41-graph-transform-gap.totum.py](h41-graph-transform-gap.totum.py).

**Status: proved, conditional on the hypotheses (listed below) and on
the joins J1 to J4.** The Faa di Bruno bookkeeping is a hand proof in
this file. The totum file checks only the p-power arithmetic. One
part of the statement was ill-posed and is corrected in section 1.

## Sources and joins

* [Note 184](../notes/184-b-polar-band.md), section 3. **Read.** The
  hypotheses (A1) to (A6) below are copied from it. I did **not**
  recheck them. They come from notes 183 and 184 and are the inputs.
* Hirsch-Pugh-Shub and Fenichel (invariant manifolds, graph transform).
  **Not read. Not used.** The proof below is direct and uses no theorem
  from them. They are named only because this is their setting.
* Faa di Bruno's formula for the derivative of a composition. **Quoted
  as a standard fact.** Only its shape is used (sum over ways to split
  k derivatives among j inner factors, with non-negative integer
  counts that depend on k alone).
* Arzela-Ascoli. **Quoted as a standard fact.**

Joins that no program checks:

* **J1.** Lemma A and Lemma B (sections 3 and 4) are hand proofs. No
  program checks them. The totum file lists them as sorries.
* **J2.** Hypotheses (A1) to (A6) are the content of notes 183 and 184.
  They include the extension to the whole cylinder (A1).
* **J3.** A C^6-bounded sequence that converges in C^0 has a C^5 limit
  with the same bounds (Arzela-Ascoli), and a graph that solves the
  fixed point equations is invariant. Both are standard. Not run. Since
  2026-12-17 the second half (J5 of the totum file) is checked:
  `the_graph_equations_say_the_graph_is_invariant` does the algebra of
  each entry, read with G1 to G3 of the program docstring: the
  definition of n, the definition of invariance, and that f_h = id + G_h
  is a bijection of the cylinder, which is the contraction step
  `a_contraction_displacement_gives_an_invertible_map` of
  [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
  (its onto half, the Banach fixed point, is a sorry there), with
  Lip(G_h) <= 2 C p^9 < 1 from A2 and |Dh| <= 1.
* **J4.** The change from the weighted eigenbasis to original
  coordinates costs bounded factors, uniformly in d (the matrix P in
  section 6 and its t derivatives). Taken from note 184.
* **J5.** Elementary power facts such as p^N <= p^M p^6 for p < 1 and
  N >= M+6. That one is now shown in the totum file for every 0 < p < 1 and
  integers N >= M+6 (`monotone_powers_of_a_small_base`, totum 0.4.0).

A float run is not used anywhere. Nothing here is a number from a run.

## 1. The statement, made precise

Setting. Coordinates x = (lambda, T) on the cylinder
S^1 x R, with T = t / p^12, and y in R^4 with |y| <= 1. Write
y = (y_s, y_u), two stable and two unstable components. The map is

    x+ = F(x,y),    y+ = D(T) y + r(x,y).

Hypotheses. The constants C, kappa below do not depend on d or p.
Derivative orders are in all variables (x,y).

* **(A1)** The domain is the whole cylinder S^1 x R_T. This is the
  extension of note 184 (t replaced by a function equal to t on the
  band and constant outside a wider band). Also F(x,y) - (lambda
  shift) is finite, so sup |F(x,y) - (x,y)_x| < infinity. (Only
  finiteness is used. The lambda shift omega is of size p^-3 and that
  is fine.)
* **(A2)** F minus the identity in x has derivatives of orders 1 to 6
  of norm at most C p^9. (Order 7 is given in the note, only order 6
  is used.)
* **(A3)** D(T) is diagonal. Entries of D_s are at most 1 - kappa p^5.
  Entries of D_u are at least 1/(1 - kappa p^5). Derivatives of D
  of orders 1 to 6 are at most C p^12.
* **(A4)** r has C^7 norm at most C p^12 on |y| <= 1.
* **(A5)** r(x,0) has C^6 norm at most C p^N.
* **(A6)** p is at most a p0 that depends only on C, kappa and the
  orders. The numbers M >= 1 and N >= M+6 are fixed integers.

Norms. For a map g, ||g|| is the maximum over orders 0 to 6 of the
supremum of the order-k derivative (operator norm). Graph norm is the
maximum of the two components.

**Statement (corrected).** For p <= p0 the simultaneous iteration
h -> n(h), started at h = 0, stays in the C^6 ball of radius p^M. It
converges uniformly, geometrically, to a graph h_inf that is C^5, that
solves the invariance equation, and that satisfies

    ||h_inf||_{C^5} <= (2C/kappa) p^(N-5).

In original coordinates (lambda, t, z), the invariant surface is
within C p^(N-65) of z_*(t) in C^5. So **J can be any number up to
N-65** from this proof, and no more is claimed.

**What was ill-posed.** The task text says "for any fixed J, M and N".
Fixed N fixes the best J. The note's phrase is "choosing M and the
averaging order first". The averaging order is N. The right reading:
given J and M, take N >= max(M+7, J+65). The exponent 65 is
N-5 (fixed point size) minus 60 (five
t-derivatives, each costs p^-12). Nothing is lost by this reading
since N is free in the note. If one wants a fixed N and a larger J,
the claim is not proved and not claimed.

Second remark. The fast and slow rates differ by orders of p, but the
proof never uses that. It uses only the worst rate, 1 - kappa p^5,
against perturbations of size p^9 and p^12. The margin is p^5 against
p^9. That is why the p-dependent constants cause no trouble. (The
slow rate Delta p^2 e(t) is at least kappa p^5 only while e(t) stays
away from 0, that is, inside the band. This is inside hypothesis A3.)

## 2. The plan

1. Lemma A: composing with a map close to the identity costs a factor
   1 + C p^9 in the C^6 norm (section 3).
2. Lemma B: the inverse of f_h = F(., h(.)) is close to the identity
   in the same sense (section 4).
3. The map n sends the ball into itself with factor
   1 - kappa p^5 + C p^9 (section 5).
4. In the C^0 norm n is a contraction on the ball (section 5).
5. The limit is a graph, invariant, small, and C^5 (section 6).

## 3. Lemma A: the composition factor

**Lemma A.** Let phi: R^2 -> R^2 be C^6 with ||D phi - I|| <= e and
||D^m phi|| <= e for 2 <= m <= 6, where e <= 1/100. Let phi be
surjective. Then for every C^6 map g,

    ||g o phi|| <= (1 + 300 e) ||g||.

**Proof.** Order 0: sup |g o phi| = sup |g| because phi is onto.

Order k, 1 <= k <= 6. Faa di Bruno gives

    D^k (g o phi)(x) = sum over j = 1..k and over splittings
       m_1 + ... + m_j = k (m_i >= 1) of
       c(splitting) * D^j g (phi(x)) [D^m_1 phi, ..., D^m_j phi],

with counts c >= 0 depending on k only. The sum of all counts for one
k is the Bell number of k, at most 203 for k <= 6.

* The term j = k has every m_i = 1. Its size is at most
  (1+e)^k |D^k g| <= (1 + 7e) ||g|| by (1+e)^6 <= 1+7e for
  e <= 1/100. (Checked in totum, theorem
  `leading_factor_of_a_sixth_derivative`.) Its count is 1.
* A term with j < k has some m_i >= 2. That factor is at most e. The
  other j-1 factors are at most 1+e each, at most 1.07 in total
  for the product of up to five of them. So the term is at most
  1.07 e ||g|| times its count.
* Adding: at most (1 + 7e + 1.07*203 e)||g|| <= (1 + 300 e) ||g||.

Constants depend only on k <= 6. They do not depend on the dimension
beyond a fixed factor (dimension is 2 or 4 here), so they are
uniform in d and p. QED.

Note that no derivative of g of order above 6 appears, and none of
phi above 6. There is **no loss of derivatives**. That is why C^6
maps to C^6 here and the limit loses one derivative only because of
the passage to a limit (J3).

## 4. Lemma B: the inverse

Let G be C^6 with ||D^m G|| <= e for 1 <= m <= 6, with e <= 1/100,
and sup |G| < infinity. Put psi = id + G.

**Lemma B.** psi is a C^6 diffeomorphism of R^2 onto R^2. Its inverse
phi satisfies ||D phi - I|| <= 2e and ||D^m phi|| <= B_m e for
2 <= m <= 6, with B_m depending on m only. Also, for two such maps
psi_1, psi_2 with inverses phi_1, phi_2,

    |phi_1 - phi_2|_0 <= (1/(1-e)) |G_1 - G_2|_0.

**Proof.**

*Bijective.* For each w, the map x -> w - G(x) is a contraction with
constant e, since |DG| <= e. So x + G(x) = w has exactly one solution.
It is C^6 by the inverse function theorem. This is why A1 asks only
that G be finite. Periodicity in lambda is kept.

*First derivative.* D phi = (D psi o phi)^-1 = (I + DG o phi)^-1. The
Neumann series gives ||D phi - I|| <= e/(1-e) <= 2e.

*Higher derivatives, by induction on m.* Suppose the claim holds for
orders below m, with 2 <= m <= 6. Differentiate D phi = inv(I + DG o phi)
m-1 times. The map inv (matrix inverse) is smooth near I with all
derivatives up to order 5 bounded by absolute constants. By Faa di
Bruno applied to inv(.), the result is a sum of terms

    (D^i inv)[ D^{l_1}(DG o phi), ..., D^{l_i}(DG o phi) ],
    l_1 + ... + l_i = m-1, l_a >= 1.

Each D^l(DG o phi), with 1 <= l <= m-1, is again by Faa di Bruno a sum
of terms D^{q+1} G(phi) [D^{n_1} phi, ..., D^{n_q} phi] with
n_1 + ... + n_q = l <= m-1. The factor D^{q+1}G has norm at most e.
The factors D^{n} phi have norm bounded by the induction hypothesis
(order n <= m-1) and are at most 1+2e for n = 1. So each
D^l(DG o phi) is at most (constant) e. Each term in the sum for
D^m phi is then at most (constant) e^i, i >= 1, hence (constant) e since
e <= 1. So ||D^m phi|| <= B_m e. Order m of phi uses only order m of
G, so again there is no loss.

*Difference.* x = phi_1(x) + G_1(phi_1(x)) = phi_2(x) + G_2(phi_2(x)).
Subtract:
phi_1 - phi_2 = [G_2(phi_2) - G_2(phi_1)] + [G_2(phi_1) - G_1(phi_1)].
The first bracket is at most e |phi_1 - phi_2|. Move it left and
divide by 1 - e. QED.

**The graph map.** For h in the ball put f_h(x) = F(x, h(x)). Then
f_h = id + G_h, with G_h(x) = Phi(x, h(x)) where
Phi(x,y) = F(x,y) - x (first component only, the x part of the
identity). Compute D^m G_h by Faa di Bruno for the composition of Phi
with the map x -> (x, h(x)). Every term contains some D^j Phi with
j >= 1, which is at most C p^9 by A2. The other factors are
derivatives of x -> (x, h(x)): of order 1 they are at most
1 + ||h|| <= 2, of order 2 to 6 they are derivatives of h, at most
||h|| <= p^M <= 1. So

    ||D^m G_h|| <= C' p^9,   1 <= m <= 6.     (4.1)

with C' depending on C and the orders only. Also |G_h - G_h'|_0 is at
most sup|D_y F| |h - h'|_0 <= C p^9 |h - h'|_0.     (4.2)

Lemmas A and B apply to phi = f_h^-1 and to phi = f_h with
e = C'' p^9, for p small enough that e <= 1/100.

## 5. The iteration

Write n(h) = (n_s(h), n_u(h)) with

    n_s(h) = (D_s h_s + r_s(., h)) o f_h^-1,
    n_u(h) = D_u^-1 ( h_u o f_h - r_u(., h) ).

Let B_rho be the set of C^6 graphs with ||h|| <= rho, rho <= p^M <= 1.

### 5.1 The pieces

**(a) D times h.** Leibniz: D^k(D_s h_s) = D_s D^k h_s plus terms with
D^i D_s, i >= 1, which are at most C p^12 times D^{k-i} h_s. So
||D_s h_s|| <= (1 - kappa p^5 + C p^12) ||h_s||. Same for D_u^-1
since entries of D_u^-1 are at most 1 - kappa p^5, and its derivatives
are at most C p^12: indeed D(D_u^-1) = -D_u^-1 (D D_u) D_u^-1 and
higher derivatives are sums of products of these, using
|D_u^-1| <= 1.

**(b) r along the graph.** Write

    r(x,h(x)) = r(x,0) + R(x) h(x),    R(x) = integral_0^1 d_y r(x, s h(x)) ds.

The first term has C^6 norm at most C p^N by A5. For R: d_y r has C^6
norm at most C p^12 by A4 (this is why C^7 is asked for). The map
(x,s) -> (x, s h(x)) has all derivatives to order 6 bounded by 2 for
||h|| <= 1. By Faa di Bruno R has C^6 norm at most C'' p^12. By
Leibniz, ||R h|| <= C'' p^12 ||h||.

Together: ||r(.,h)|| <= C p^N + C'' p^12 ||h||.          (5.1)

**(c) Composition.** Lemma A with phi = f_h^-1 (stable) and with
phi = f_h (unstable), e = C'' p^9, gives the factor 1 + 300 e.

### 5.2 The ball is mapped into itself

Add (a), (b), (c). For ||h|| <= rho in the ball:

    ||n(h)|| <= (1 + C p^9) [ (1 - kappa p^5 + C p^12) rho + C p^N + C p^12 rho ]
              <= (1 - kappa p^5 + C p^9) rho + C p^N.      (5.2)

(Here (1+Cp^9)(1-kappa p^5) = 1 - kappa p^5 + Cp^9 at most, and the
rest is absorbed.) This is the estimate printed in the note.

Now take p so small that C p^4 <= kappa/2 (A6). Then
C p^9 <= kappa p^5/2 and the factor is at most
lambda = 1 - kappa p^5/2. (totum:
`shear_term_is_half_the_contraction_margin`.)

*The ball B_{p^M} is invariant.* We need lambda p^M + C p^N <= p^M.
Since N >= M+6 and p < 1, p^N <= p^M p^6. So the need is
C p^6 <= kappa p^5 / 2, that is C p <= kappa/2, which holds for p small.
(totum: `ball_maps_into_itself`.) This is where N > M+6 is used.
It is more than needed: N >= M+5 and a slightly smaller p would do.

*The small ball is invariant.* Put rho_* = 2 C p^(N-5)/kappa. Then
lambda rho_* + C p^N = rho_* - (kappa p^5/2) rho_* + C p^N = rho_*.
So B_{rho_*} is invariant too, if rho_* <= p^M, true since N-5 > M.
The start h = 0 lies in it. So every iterate lies in B_{rho_*}.

### 5.3 The C^0 contraction

Take h1, h2 in B_{p^M}. Let delta = |h1 - h2|_0. Put f_i = f_{h_i},
phi_i = f_i^-1. By (4.2) and Lemma B,

    |phi_1 - phi_2|_0 <= 2 C p^9 delta.

*Stable.* With g_i = D_s h_{i,s} + r_s(., h_i):

    n_s(h1) - n_s(h2) = (g1 - g2) o phi_1 + (g2 o phi_1 - g2 o phi_2).

First term: |g1 - g2|_0 <= (1 - kappa p^5) delta + C p^12 delta, using
the mean value bound |r(x,h1) - r(x,h2)| <= C p^12 delta. Second
term: at most |D g2|_0 |phi_1 - phi_2|_0 <= 2 p^M * 2C p^9 delta,
since ||g2|| <= 2 p^M by (5.2).

*Unstable.* With the same split,

    h1_u o f_1 - h2_u o f_2 = (h1_u - h2_u) o f_1 + (h2_u o f_1 - h2_u o f_2).

The second term is at most |D h2_u|_0 |G_1 - G_2|_0 <= p^M C p^9 delta.
Apply D_u^-1, entries at most 1 - kappa p^5, and subtract the r term
(at most C p^12 delta).

Sum of all pieces: both components shrink delta by at most
1 - kappa p^5 + 3 C p^9 (using p^M <= 1, p^12 <= p^9). For p with
3 C p^4 <= kappa/2 this is at most lambda = 1 - kappa p^5/2.
(totum: `one_step_difference_contracts`.)

So |n(h1) - n(h2)|_0 <= lambda |h1 - h2|_0 on B_{p^M}. The iterates
h_{j+1} = n(h_j) from h_0 = 0 satisfy |h_{j+1} - h_j|_0 <= lambda^j
|h_1|_0. They converge uniformly to some h_inf.

## 6. The limit, regularity and the original coordinates

**Regularity (J3).** Each h_j has C^6 norm at most rho_*. So orders
0 to 5 of h_j are uniformly bounded and order 5 is uniformly
Lipschitz (constant rho_*). By Arzela-Ascoli a subsequence, and so
the whole sequence since the C^0 limit is unique, converges in C^5.
The limit h_inf is C^5 with fifth derivative Lipschitz, and
||h_inf||_{C^5} <= rho_* = (2C/kappa) p^(N-5). The one lost derivative
is the price of the limit, and this is why the note asks only for C^5.

**It solves the equations.** The C^0 estimate of 5.3 used only
|D h| <= p^M and it holds for C^1 graphs of the ball. So n(h_j) ->
n(h_inf) uniformly and n(h_inf) = h_inf.

**The graph is invariant (J3).** For the stable part, h_s = n_s(h)
says h_s(f_h(x)) = D_s h_s(x) + r_s(x, h(x)). For the unstable part,
h_u = n_u(h) says D_u h_u(x) + r_u(x,h(x)) = h_u(f_h(x)). These
are the second components of the map applied to (x, h(x)), and the
first component is f_h(x). So the map sends the graph point
(x, h(x)) to (f_h(x), h(f_h(x))), on the graph.

**Original coordinates.** The point of the surface is
z = z_*(t) + P(t) p^12 h(lambda, t/p^12), where P(t) is the matrix of
the weighted eigenbasis. By note 184 it is smooth with bounded
inverse and bounded t-derivatives on the band (J4). Each
t-derivative of h(lambda, t/p^12) costs p^-12 and there are at most
five, so

    ||z - z_*||_{C^5(lambda,t)} <= C p^-60 * rho_*
                                = C p^(N-5-60) = C p^(N-65).

(totum: `distance_exponent_after_rescaling`, `fixed_point_is_small`
for the bound rho_*.) Therefore J = N - 65.

Correction by adversarial check: an earlier draft had a gain p^12
("unscaling y"). Neither the task nor note 184 says y is scaled by
p^12 (only T = t/p^12 is). So no gain is taken. If y is in fact
scaled, J = N-53 holds and N >= J+65 is only stronger than needed.

## 7. What each hypothesis is used for

| Hypothesis | Used in |
|---|---|
| A1 whole cylinder | f_h^-1 exists globally (Lemma B) |
| A2 order 1 to 6, p^9 | e in Lemmas A, B; the 1+Cp^9 factor |
| A3 entries, p^12 | leading factor 1-kappa p^5; Leibniz terms |
| A4 C^7 of r | C^6 norm of d_y r, hence of r(x,h) - r(x,0) |
| A5 r(x,0) | the size p^N and so rho_* |
| A6 p small | C p^4 <= kappa/2 and C p <= kappa/2 |

The orders 7 in the note are not needed. Order 7 of r gives order 6
of d_y r, which is what is used. Order 7 of F is not used.

## 8. What is not shown

* The hypotheses A1 to A5 themselves. They are the content of notes
  183 and 184 (J2). In particular the claim that r(x,0) is O(p^N) for
  any N rests on the averaging in note 183.
* Normal hyperbolicity in the usual sense (uniqueness of the invariant
  surface, its smoothness as a manifold, persistence). Only existence
  of a C^5 invariant graph with the stated size is claimed.
  Uniqueness is not claimed. H42 and H43 use only existence.
* C^6 or higher regularity of the limit. Not claimed.
* The numbers 300 and 203 in Lemma A are not optimal and are not
  used anywhere else.

## 9. Run

    uv run totum three_bodies/leaves/h41-graph-transform-gap.totum.py
    uv run totum --sorries three_bodies/leaves/h41-graph-transform-gap.totum.py

The first reports two theorems resting on sorries (the open joins, and J5's theorem
through h43's Banach step)
and the others resting on their stated assumptions. The second
listed six joins J1 to J6 in the totum file. Since 2026-12-17 it
lists five (J1 to J4 and J6) and the Banach fixed point step of h43,
which J5 now calls. They are the same
as the joins above, split more finely. The seventh, J7 (p^N <= p^M p^6
for 0 < p < 1 and integers N >= M+6), is shown there since 2026-12-16.

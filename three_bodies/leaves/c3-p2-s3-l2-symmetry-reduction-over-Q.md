# C3-P2-S3-L2. Symmetry reduction over Q, so that Pila-Wilkie sees something

Serves hard core "exact equality in P2", strategy S3 (definability and counting). Kind: reduction.
Status: **proved-conditional, for a corrected statement.** The lemma as posed is wrong in one
clause (the graph clause, section 4). The corrected statement is shown below, up to the named
sorry AN (analyticity of Sigma, the parent claim) and the hand joins listed. Not "proved".
Program: [the program](c3-p2-s3-l2-symmetry-reduction-over-Q.totum.py)
(planar case; 17 theorems, 12 checked, 5 named sorries).

## Joins by reading, and sources

- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) section 1 (H16 (a) to
  (f)), and [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md) section 1
  (rational starts, S rational or not): **read.** Sigma, the section and "K" are taken from there.
- [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md)
  section 0 (setting only): **read.**
- A file named S2-l2 does not exist in this checkout. "The rational symmetry group of S2-l2" is
  read here as: rotations, scaling, (translations and boosts, removed by Jacobi reduction).
  This is a join by reading.
- Pila and Wilkie, *The rational points of a definable set*, Duke 2006: **abstract and the
  statement of the counting theorem, seen in a web excerpt (also in Bhardwaj and van den Dries,
  *On the Pila-Wilkie theorem*, Thm 1.1).** Not read in full. The statement used is:
  X definable in an o-minimal structure, then N(X minus X^alg, T) <= c(X, eps) T^eps, where X^alg
  is the union of connected positive dimensional semialgebraic subsets of X.
- Baldoma, Fontich, Martin, *Invariant manifolds of parabolic fixed points (I)*, JDE 268 (2020):
  **abstract and Corollary 2.5 (4) seen in a web excerpt.** It says: if F is real analytic and
  A_p > b_p, the parametrization K is real analytic. I have not checked that hypothesis for the
  three-body parabolic infinity, and the abstract says the paper applies to the "elliptic spatial
  three body problem". **Nothing rests on it.** AN stays a sorry.
- Invariant theory of SO(2), SO(3) (Weyl's first fundamental theorem): **from memory, not looked up.**
  The planar proof below does not use it (it builds the invariants by hand). The spatial remark does.
- o-minimality facts (images of definable sets by definable maps are definable; a function analytic
  on a neighbourhood of a compact box is a restricted analytic function, so definable in R_an;
  image of a semialgebraic set by a polynomial map is semialgebraic; dimension of an image):
  **textbook, not looked up.**
- Hand joins no program checks: (J1) H16 and its uniqueness clauses (c), (e); (J2) AN;
  (J3) K is a semialgebraic compact set; (J4) scale covariance of v* (section 3);
  (J5) the height count of section 5; (J6) the mates count of section 6;
  (J7) the immersion statement of section 4; (J8) the spatial case of section 7.
- No float is used anywhere. The program checks identities on unknowns and one exact
  rational state (evidence for the exact identities, which are also proved on unknowns).

## 0. The statement as posed, and what is wrong with it

Posed: there is a polynomial or rational map pi over Q, invariant under the continuous part of G,
with: (1) pi sends the section family onto a semialgebraic B of dimension n - 1 - dim G;
(2) Sigma_red = pi(Sigma) is the graph of an analytic function on B; (3) rational states of
height h go to rational points of height <= c h^m; (4) Sigma_red intersected with a compact set
is definable in R_an.

Findings, each shown below:

- **(2) is false as worded.** Any pi over Q is also invariant under time reversal tau
  (V -> -V, u -> -u), which is not a symmetry of Sigma. On the base (data without v) the invariants
  cannot tell (u, b) from (-u, -b). So Sigma_red is a two-sheeted analytic hypersurface over B, not
  a graph. It is still an analytic hypersurface, which is all that Pila-Wilkie needs.
  Corrected form in section 4.
- **(1) needs a reading.** "Section family" must mean the base (d, S) of the graph, of dimension
  n - 1. Fixing S makes scaling no symmetry, so S has to be a coordinate. Then n = 8 (planar),
  base 7, dim G = 2, dim B = 5. With S fixed and only rotations, dim B would be 5 as well
  (6 - 1), but then the scaling arcs are not removed.
- **(3) holds, but the preimage is not one point.** A rational point of Sigma_red has
  infinitely many rational states over it (the rational mates, section 6). So the count of
  rational states is not bounded by the count of rational points of Sigma_red. What is bounded
  is the count of orbits (section 6). The lemma should say that.
- **Why the quotient is needed (confirmed).** Sigma is rotation invariant, and a rotation orbit
  is a circle (theorem `a_rotation_orbit_of_the_outer_vector_is_a_circle`). So every point of
  Sigma lies on a connected semialgebraic arc inside Sigma, and Sigma^alg = Sigma. Pila-Wilkie
  then counts nothing. Same for scaling arcs.
- Everything that is analytic (AN) is **not** shown. The lemma uses it only to say Sigma_red is
  definable (clause 4). Clauses (1) and (3) need no analyticity.

## 1. Setting

Planar, masses rational, G = 1. Jacobi coordinates (rational linear in positions and velocities,
since masses are rational): inner q, inner velocity u, outer Y, outer velocity V, each in R^2 = C.
Centre of mass at rest, so translations and boosts are already removed; a rational full state
maps to a rational reduced state by a rational linear map, with polynomial height change.
n = 8. Write

    N = |Y|^2 = S^2,   W = V conj(Y), with  Re W = Y.V = S v  and  Im W = Y x V = b (up to sign),
    T = u conj(Y),   p = q / Y = q conj(Y) / N.

(v is the radial speed, b the outer angular momentum, as in the P2 leaf.) The base is
d' = (q, u, e, b) with S, so (d, S) has 6 + 1 = 7 coordinates; the state adds v.
Rational start: N is rational, S may be irrational (r2-g5-p2-rational-points-on-sigma, section 1).
**The map below never uses S**, only N, so it works for every rational start, not only S rational.

G = rotations R(g), |g| = 1 (all four numbers times g), and scaling M(mu), mu > 0:
positions times mu^2, velocities times 1/mu (this is x -> lambda x, v -> lambda^(-1/2) v,
t -> lambda^(3/2) t, with lambda = mu^2; mu rather than lambda so that it acts algebraically).

Weights under M(mu): N: 4. W, T: 1. p: 0. Re W, Im W = b: 1. u, V: -1. q, Y: 2.

## 2. The map pi and its fibres (planar; proved by hand, program checks the identities)

Let R = (Re W, Im W, Re T, Im T) in R^4. Define pi(x) to be the list of:

    p (two real numbers),   and the 35 numbers  R_i R_j R_k R_l / N   (i <= j <= k <= l).

This is a polynomial or rational map over Q: polynomial in the state, divided by N.

**Invariance** (program: `rotation_fixes_dot_and_cross_of_two_vectors`,
`scaling_has_weights_four_and_one_and_the_fourth_power_has_weight_zero`).
Rotation fixes N, W, T, p (they are built from a vector and conj(Y)). Scaling sends N to mu^4 N,
R to mu R, p to p, so R^4/N is fixed. So pi is constant on G-orbits.

**Fibres.** Claim: pi(x) = pi(x') implies x' = g . M(mu) . tau^e . x for some rotation g, mu > 0,
e in {0, 1}, where tau is V -> -V, u -> -u. Proof, for Y, Y' != 0:
1. N, N' give mu = (N'/N)^(1/4); apply M(mu) to x. Now N = N'.
2. The 35 numbers say R^(tensor 4) = R'^(tensor 4) (after step 1, N = N'). For a real vector this
   gives R' = +R or -R (one variable: `the_real_fourth_root_of_unity_step_gives_plus_or_minus`;
   several: the numbers R_i^4 give |R_i'| = |R_i|, and R_i^3 R_j gives sign(R_i') sign(R_j')
   = sign(R_i) sign(R_j) whenever R_i R_j != 0; if some R_i = 0 the sign of that coordinate is
   free anyway and is absorbed in the global sign). So (W', T') = e (W, T) with e = +-1.
3. Choose the rotation g with Y' = g Y (possible since |Y'| = |Y|). From p: q' = p Y' = g q.
   From W' = V' conj(Y') = e V conj(Y): V' = e V conj(Y)/conj(Y') = e g V. Same for u.
   So x' = g tau^e x. QED.

**Weight zero forces evenness.** Positions weigh 2, velocities -1, so a weight-zero monomial has
velocity degree = 2 x position degree: even (`velocity_degree_of_a_weight_zero_monomial_is_twice_the_position_degree`).
Hence every invariant over Q is blind to tau. This is not an accident of the choice of pi: it is
the real component group of the torus (mu = -1 acts as tau). `flipping_all_velocities_flips_only_the_sign_of_the_radial_speed`.

**Image.** pi(region) is semialgebraic (polynomial image of a semialgebraic set). The generic
fibre is G x {1, tau}, of dimension 2, so dim pi(region) = 8 - 2 = 6, and the image of the base
has dimension 7 - 2 = 5 (`dimension_count_planar`). The action of G on {Y != 0} is free
(rotation of Y alone is free; scaling moves N).

## 3. Sigma in the quotient: equivariance and the sign of Y.V

Sigma = {Delta = 0} in region U = (K x [S0, S1]) x v>0. Two facts are used:

- **(J4) Equivariance.** Rotation maps the orbit of x to the orbit of g x, keeps R, keeps the
  condition "stays in R >= S" and the bracket 3/sqrt(S). Scaling M(mu) maps shots to shots
  (Newtonian scaling), S to mu^2 S, and the bracket 3 sqrt(K/S) to mu^(-1) times itself; the speed
  v* is the unique unresolved-forever speed in the bracket (H16 (c), (e)), so
  v*(g M(mu) d; mu^2 S) = mu^(-1) v*(d; S), whenever both data lie in K. K itself is not scale
  invariant (it fixes a unit through the energy bounds), so equivariance holds only where both
  points lie in the family. This is enough: I use it only for pairs of points both in the box.
  Hand join, needs review; it is a statement about H16's definition of v*, not new.
- **Sign.** On Sigma, v > 0 (H16 (e)), so Y.V = S v > 0. tau x has Y.V < 0. So if x, x' in Sigma
  and pi(x) = pi(x'), then x' = g M(mu) x (the tau branch is excluded). Therefore
  **pi is injective on Sigma/G** (`a_rational_state_has_rational_invariants_but_the_time_reversed_state_shares_them`
  shows the two time-reversed states do share their image, on one state).

## 4. The corrected statement (what Sigma_red is)

Fix a compact semialgebraic box C inside the open set on which AN is assumed. Put
Sigma_C = Sigma intersected with C, and Sigma_red,C = pi(Sigma_C).

**Theorem L2 (corrected, conditional on AN, J1, J3, J4).**
1. pi is a polynomial/rational map over Q, constant on G-orbits (and on tau-orbits).
2. pi(base of the section family) = B is a semialgebraic set of dimension n - 1 - dim G
   (n = 8, dim G = 2: dimension 5).
3. Sigma_red,C is a definable subset of R_an of dimension 5 = dim B. It is the image of the
   analytic hypersurface Sigma/G under the injective map pi. It is **not** the graph of a
   function over B. The projection Sigma_red -> B (forget the coordinate Re W^4/N = v^4 S^2) is
   generically two-to-one. Sigma_red is isomorphic to the analytic graph of v* over B~ = base/G (via
   pi, injective on Sigma/G), and B~ -> B is the quotient by the involution tau_b: (u, b) -> (-u, -b).
   (Correction of an earlier wording: Sigma_red is not a further quotient by tau_b, because v* is not
   tau_b invariant.) Over a point of B whose two preimages both lie in the family there are two
   distinct points of Sigma_red, whatever v* is there: the invariants odd in (T, b) and containing
   Re W (such as Re W^3 b / N) change sign under tau_b and keep the value of Re W. This needs the
   family to be stable under tau_b (u -> -u, b -> -b); the family's bounds are on |spin|, energy
   and r, so this is read, not checked (hand join J3). If it fails, the double cover holds only over
   the part of B where both preimages are in the family.
4. Rational states of height <= h go to rational points of Sigma_red of height <= c h^m, m <= 8(n + 1) = 72.

Why the graph clause fails, concretely (`the_base_without_v_cannot_tell_u_b_from_minus_u_minus_b`):
the base invariants are quartics in (Re T, Im T, b) over N plus p. They are even in (u, b). The
points (q, u, b, S) and (q, -u, -b, S) have the same image in B. They carry the same v only if
v* happens to agree, and nothing forces v*(q, u, b) = v*(q, -u, -b): that map is not a symmetry
of the equations (the symmetries are rotations, reflections, and time reversal, which flips v too).
So over such a beta there can be two different points of Sigma_red.

Is the corrected statement enough for the parent? Yes, for Pila-Wilkie: it needs definability and
dimension, not a graph. A graph is needed only to show "no semialgebraic arc in Sigma_red"
(strategy S3, lemma l3), and for that the right object is the analytic manifold Sigma/G itself
(or the graph over B~), which is an honest graph.

Proof of 3. By AN, Sigma_C is the graph of an analytic v* over an open set containing the
compact base C_b, so v*|C_b is a restricted analytic function, definable in R_an; Sigma_C is
definable. pi is polynomial, so its image is definable. Dimension: pi is injective modulo G on
Sigma, G has dimension 2, so dim Sigma_red,C = 7 - 2 = 5. (This uses J4: the fibre of pi on Sigma is Sigma meet a G-orbit, and it has dimension 2 only
because scaling arcs stay in Sigma, which is the equivariance J4. Without J4 the dimension is
between 5 and 6. Injectivity mod G itself does not use J4.) That Sigma_red is an immersed analytic
manifold (and not merely a definable set) needs d(pi) injective on T(Sigma/G): named sorry
`the_quotient_map_is_injective_on_sigma_mod_G_and_an_immersion_of_it` (J7). It is not needed for
definability.

## 5. Heights (hand join J5)

A planar rational state has 8 coordinates a_i / b_i, each of height <= h. Let D = product of the
b_i <= h^8. The integers r_i D are at most h^9. The numerator of R_i R_j R_k R_l / N is a degree 8
polynomial: after multiplying by D^8 it is an integer of size <= C h^72; N is a degree 2
polynomial: N D^2 is an integer <= C h^18; so the quotient has numerator <= C h^72 and
denominator <= C h^66. Same for p. So H(pi(x)) <= C h^72. The exponent m = 72 is crude; the proof only
needs that m depends on n and the degree, not on x. (An exact check on one state:
the 37 numbers have height about 1.4e9 for a state of height 12 whose coordinates have denominators 2, 7, 3, 5;
well inside 12^72, which says only that the bound is not violated.)

Rationality (`a_rational_state_has_rational_invariants_...`): Fractions in, Fractions out.

## 6. What the count gives: orbits, not states (hand join J6)

Pila-Wilkie applied to Sigma_red,C (definable, in R^37) gives, for every eps,

    #(Sigma_red,C minus its algebraic part)(Q, T) <= c(eps) T^eps.

Let x be a rational state in Sigma_C of height <= h. Then pi(x) is a rational point of
Sigma_red,C of height <= c h^72. So the number of **G-orbits** that meet Sigma_C in a rational state of height <= h
and whose image lies in the transcendental part is at most c(eps) h^(72 eps). That is the quantitative
arithmetic obstruction S3 wants, once the algebraic part is shown to be empty or small (lemma l3, not
done here).

It is not a count of states. Two rational states with the same image are in one G-orbit, and if one
is rational then so is the other iff the group element is rational. **Rational mates.** Let x, x' be rational states
in one orbit (x' = g M(mu) x). Then Y' = mu^2 g Y and V' = (g/mu) V, with Y, V, Y', V' rational
complex numbers and Y, V != 0 (V != 0 since Y.V > 0). So c1 = mu^2 g and c2 = g/mu are in Q(i).
Then mu^3 = c1/c2 is in Q(i) and real, so rational; mu^4 = |c1|^2 is rational; mu = mu^4/mu^3
is rational; g = c2 mu is in Q(i), |g| = 1. (`two_rational_states_in_one_orbit_differ_by_...`.)
So the rational mates of x are the images under Q_+ x U(1)(Q), an infinite set (U(1)(Q) is the set of
Pythagorean points on the circle, dense). With heights bounded by H the number of mates is at most
a power of H (the heights of mu and g are bounded by a power of H, the number of rationals of height
<= T is O(T^2), of unit-circle points O(T)). So the count of rational states in Sigma_C of height <= H is at most
C(eps) H^(k + 72 eps) for some explicit but unwritten k. I do **not** write k: the named sorry
`number_of_rational_mates_of_height_at_most_H_is_polynomial_in_H` stands for it. The existence
question (is there any rational state in Sigma?) needs only the orbit count: if Sigma has a
rational state, Sigma_red has a rational point of the form pi(rational state). That direction
is shown. The converse (a rational point of Sigma_red lifts to a rational state) is false in general:
the lift needs N^(1/4)-type roots; I make no claim.

## 7. What is not shown, and the smaller statements it reduces to

- **AN** (named sorry in the program): Sigma real analytic on an open set containing K x [S0, S1].
  The only outside lead: BFM Corollary 2.5 (4), whose hypothesis (A_p > b_p, and the
  McGehee form of the three-body parabolic infinity, a periodic orbit, not a point) is unchecked. Nothing here
  rests on it.
- **Equivariance J4 and K semialgebraic J3**: stated, from H16, hand.
- **Immersion J7**, **mates count J6**: named.
- **Spatial case (J8).** n = 12, G = SO(3) x R_+ (dim 4), base 11, B of dimension 7.
  By Weyl the SO(3) invariants of four vectors are the 10 dot products and 4 triple products.
  Weight zero: velocity degree = 2 x position degree again, so again blind to tau. The orbit separation
  proof of section 2 does not carry over word for word; the action is free only off collinear states
  (a closed set of lower dimension, which Sigma may or may not meet: not decided). Named sorry.
- **No hidden continuous symmetry assumed.** Reflections and the discrete symmetries of equal
  masses are finite groups; they cannot create arcs, so they need no quotient. If some further
  exact symmetry or integral of Sigma exists (for instance an extra algebraic family), it would
  create more arcs in Sigma_red. This is the content of the next lemma (no semialgebraic arc in
  Sigma_red), which is not proved here. The slice results of
  r2-g5-p2-no-extra-integral-for-structural-equality (every proper symmetry slice has Sigma
  empty at E < 0, planar) are consistent with it but were not re-read here beyond the ROUND2 line.

Sublemmas, strictly smaller and precise:

1. (done, planar) pi is a polynomial map over Q whose fibres on {Y != 0} are the sets
   G . {x, tau x}; image semialgebraic of dimension n - dim G.
2. (done, J4) On Sigma, tau is excluded by the sign of Y.V, so pi is injective on Sigma/G.
3. (done, by AN) Sigma_red,C is definable in R_an of dimension n - 1 - dim G, a double-sheeted
   hypersurface over B, not a graph over B.
4. (named) immersion; mates count; spatial case; AN.

Corrected lemma, in one line: **for planar rational starts, pi over Q (invariants of weight zero) has fibres the
G-orbits up to time reversal, images of rational states have height <= c h^72, and, if AN holds,
Sigma_red,C is a definable (R_an) hypersurface of dimension 5 that is a double cover, not a graph, over
the image B of the base.**

# G5-P2. No extra integral cuts out the threshold set for E < 0

Serves node P2 of `LEAF_B.md`, gap 5. Kind: impossibility.
Status: **reduced.** The statement as posed is partly false and partly ill-posed.
The false part is refuted and a corrected form is proved by hand (sections 2 to 4).
The remaining core is two named sorries, BP and NDL (section 6), plus one
spatial slice that is not covered (section 7).
Program: [the program](r2-g5-p2-no-extra-integral-for-structural-equality.chem.py)
(14 theorems. Four rest on a sorry: BP, NDL, NI-axial, and the one that uses BP and NDL.
The other ten rest on their stated assumptions only.)

## Joins by reading, and sources

- **Sources, not read:** Bruns 1887 (algebraic integrals), Painleve 1897, Poincare 1890.
  Named only to say where BP lives. Nothing rests on them except the sorry BP.
- **Read:** [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md)
  header and section 0 to 1; [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md)
  sections 0 to 3 (H16, Theorem A, Theorem B).
- **J1.** The list of fixed sets of symmetries of the planar problem (section 3). Hand.
- **J2.** "Hit" means two bodies come within d (the repo's convention). A collision is a hit,
  so a proof that a gap reaches 0 proves a hit. Hand.
- **J3.** Collinear slice: the order of the bodies is kept until a collision, and the
  escaping body is an end body (the middle one cannot leave alone). Hand.
- **J4.** From "F is a function of the classical integrals" to "Sigma is open in a level
  set" (section 6). Hand.
- **H16** is assumed wherever Sigma is called a hypersurface. It is note 16, a hand proof
  that needs review.
- No float run is used. The program checks the algebra of sections 2 to 4 (exact
  identities and inequalities for unknown positive masses). It does not check J1 to J4.

## 0. The statement, and what is wrong with it

Setting: planar problem, masses positive and rational, G = 1 or any G > 0, E < 0.
Sigma is the set of no-hit starts whose orbit ends with one body leaving, its speed
tending to zero, and the other two staying bound. By H16 and Theorem A of p2-equality it is
the hypersurface Delta = 0 of a section, the stable set of N.

The claim has four parts. Their fate:

1. "In every invariant slice I, Sigma meets I in the stable set of N meet I, of codimension
   one in I." **False for every proper planar slice.** There Sigma (no hit) is empty
   (sections 2 to 4). It is not codimension one, it is nothing.
2. "No polynomial first integral independent of E, L, P cuts it out on I." **Vacuous** on
   the proper planar slices (nothing to cut out). On the full planar space it is
   **reduced to BP and NDL** (section 6). On the spatial axial slice it is open (section 7).
3. "Only (iii)": the classification (i), (ii), (iii) is corrected in section 5.
4. "Any rational start on Sigma has a fate that no finite exact computation certifies."
   **Ill-posed as a universal.** Nobody can prove that no finite computation exists. The
   provable forms are in section 5. Also Sigma may contain no rational start at all (section 8).

## 1. Notation

Bodies 1, 2, 3 with masses m1, m2, m3. U is the positive potential, U = G sum m_i m_j / r_ij.
K >= 0 is the kinetic energy. E = K - U < 0, so **U >= |E| > 0 at every time before a hit.**
This one line drives everything below.

## 2. Theorem 1. The isosceles slice has a hit at every negative energy

Slice: m1 = m2 = m, reflection in a vertical axis combined with the swap of 1 and 2.
Fixed set: q1 = (x, y), q2 = (-x, y), q3 = (0, z), with matching velocities. Let
rho^2 = x^2 + (z - y)^2, and take x(0) > 0 (x(0) = 0 is a hit at the start).

**Theorem 1.** Every start of this slice with E < 0 has a hit before the explicit time
T < (v0 + sqrt(v0^2 + 2 c x0))/c, where x0 = x(0), v0 = x'(0),
c = G m/(4 X^2), X = G m (m/2 + 2 m3)/|E|.

*Proof.* (a) Acceleration of the half gap (program, first theorem). The x part of
a1 - a2 has two pieces. The pair gives -2 G m/(4 x^2) (the gap is 2x). Body 3 gives
-2 G m3 x/rho^3. Half of the sum is x'':

    x'' = -G m/(4 x^2) - G m3 x/rho^3 < 0   while x > 0.

There is no outward term at all. (b) Bound. rho >= x, so
U <= G m^2/(2x) + 2 G m m3/x = G m (m/2 + 2 m3)/x. With U >= |E| we get x <= X
(program, second theorem). (c) So x'' <= -c on every interval with x > 0 (program, third).
(d) If x > 0 on [0, T], then 0 < x(T) <= x0 + v0 T - c T^2/2, hence
(cT - v0)^2 < v0^2 + 2 c x0 (program, fourth). That bounds T. So x reaches 0 (or another
gap closes first) before that time. QED

Remarks. No limit and no asymptotics enter. The bound is an exact rational once the
square root is rounded up and |E| is bounded below by a rational. So a start in this slice
is **certified as a hit by a finite exact computation** (F2), and it is never in Sigma.

## 3. Which slices exist (J1)

Symmetry of the planar problem: g = (A, pi) with A in O(2), pi a permutation of
equal masses (or of the two equal masses). Fixed set: A q_pi(i) = q_i. Order of g must make
the fixed set nontrivial. By pi:

| pi | A | Fixed set I | Needs |
| --- | --- | --- | --- |
| identity | reflection | collinear | none |
| identity | rotation, not identity | q = 0 | trivial, none |
| (12) | reflection | isosceles, q3 on the axis | m1 = m2 |
| (12) | rotation by pi | q2 = -q1, q3 = 0 (the centre) | m1 = m2 |
| (123) | rotation by 2 pi/3 | equilateral, rotating and scaling | all masses equal |
| (123) | reflection or identity | q1 = q3 = q2: collisions | none |

(For (123) with a reflection, q1 = A q2 = A A q3 = q3, so two bodies coincide.) The cases that
are not trivial are rows 1, 3, 4, 5. I did not check this list against any source.

## 4. Theorem 2. In the other proper planar slices Sigma is empty

**Row 3 (isosceles).** Theorem 1.

**Row 4 (centre).** Body 3 sits at the origin. U = G m^2/(2|q|) + 2 G m m3/|q| (|q| = |q1|),
so U >= |E| gives |q| <= G m (m/2 + 2 m3)/|E|. All three bodies stay in a ball. Nobody leaves.

**Row 5 (equilateral) and any homographic motion.** The shape is fixed, so U = u0/rad with
u0 > 0. U >= |E| gives rad <= u0/|E| (program, the central-configuration theorem). All
distances are bounded. Nobody leaves. This also removes mechanism (ii) at E < 0: the
Lagrange and Euler homothetic orbits are bounded at negative energy (they are the
parabolic ones only at E = 0, which is F3).

**Row 1 (collinear).** Order q1 < q2 < q3 (J3), the far body 3 (the mirror image is the same).
Let r = q2 - q1 and s = q3 - q2, and let s tend to infinity (this is what "leaves" means).
Then

    r'' = -G (m1 + m2)/r^2 + G m3 (1/s^2 - 1/(s + r)^2).

(i) Confinement. For s >= 2 G m3 (m1 + m2)/|E| the terms of U that carry s are at most
|E|/2, so G m1 m2/r >= |E|/2, r <= rmax = 2 G m1 m2/|E| (program).
(ii) Tide. For s >= r, 1/s^2 - 1/(s+r)^2 <= 3 r/s^3 (program).
(iii) For s^3 >= 6 m3 rmax^3/(m1 + m2) and s >= rmax, 3 G m3 r/s^3 <= G (m1 + m2)/(2 r^2), so
r'' <= -G (m1 + m2)/(2 rmax^2) < 0 (program).
(iv) From the time T0 when s passes all these thresholds for good, r'' <= -c' on all later
times with r > 0. By the concavity bound of Theorem 1 (d), r reaches 0 in finite time.
That is a hit. So **no no-hit collinear orbit at E < 0 has one body leaving with the
other two bound**, and Sigma is empty on I. QED

**Theorem 2.** For every proper planar slice I (rows 1, 3, 4, 5) and E < 0, Sigma meet I
is empty. The set of starts on I is either hit (rows 1 and 3, by a certified bound for row 3)
or bounded (rows 4 and 5).

Consequence: mechanism (i), an algebraic integral on a symmetry slice that cuts out
the escape set, has **nothing to act on** in the planar problem. It is not that no
integral exists; the set it would cut is empty.

## 5. The classification (i), (ii), (iii), corrected

- **(i) Symmetry slice with an algebraic integral.** Empty in the planar problem
  (Theorem 2). Open in one spatial slice (section 7).
- **(ii) E = 0, homothetic structure.** Not available at E < 0: such orbits are bounded
  (section 4, row 5). F3 handles E = 0 only.
- **(iii) None.** Here is what is provable and what is not.
  - *Provable, conditional:* no integral of the polynomial type cuts out Sigma (section 6).
  - *Provable, from the sibling leaf:* no robust predicate (one that holds on an open set
    around each point it accepts) is sound for Sigma, by
    [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md).
    So a certificate for Delta = 0 cannot come from inequalities that survive a small change
    of the start. That is the real reason a bracket cannot prove equality.
  - *Not provable:* "no finite exact computation certifies Delta = 0 at a rational start".
    A computation could use any true theorem. To exclude all of them one would need a
    statement on the definability of Sigma. None is shown here.

So the claim to carry into D is: the exact tests of the repo are either robust (and then
cannot accept equality) or integral-type (and then, under BP and NDL, none exists).
Whether some other finite proof of equality exists at a given rational start is open.
This matches what D needs. The theorem for D must exclude Sigma, or handle it by T3.

## 6. The full planar space: reduction to BP and NDL

**BP (sorry, unread).** Every algebraic (in particular polynomial) first integral of the
planar three-body flow is an algebraic function of E, L, the linear momentum P and the
centre-of-mass integral G. Source: Bruns 1887, Painleve 1897, **not read**. I did not check
that the planar form is covered by their statements.

**NDL (sorry, hand join).** For H16-type starts, Sigma has empty interior in every level
set Lambda_w of the classical integrals w = (E, L, P, G). Reason expected: inside Lambda_w
one can raise the outer speed and lower the inner binding together, keeping w fixed, and
Delta changes sign because Delta is nearly 1 times the change of v (H16 (f) gives v* a
Lipschitz constant much below 1). Not shown, because the constants of note 16 (f) are not
explicit enough here.

**Proposition 3 (from BP and NDL; J4).** Let F be a polynomial first integral on the
planar space, F = c on Sigma, and Sigma a union of components of {F = c}. Then F is
constant. So no integral independent of E, L, P cuts out Sigma.

*Proof.* By BP, F = phi(w) with w = Phi(x) the classical map. If dphi is nonzero at a
value w0 = Phi(x0), x0 in Sigma, then {phi = c} has codimension one in value space and
Phi^-1({phi = c}) has dimension 11, the dimension of Sigma. Sigma is a hypersurface (H16),
inside it, so it contains an open subset of it, and hence an open subset of a level set
Lambda_w. That contradicts NDL. If dphi = 0 on the image of Sigma, F is locally constant
there. QED

(The case of an algebraic phi that is many-valued is the join J4.)

## 7. The spatial axial slice is not covered

Spatial problem, m1 = m2 = m: rotation by pi about the vertical axis combined with the
swap of 1 and 2. Fixed set: q1 = (x, y, z), q2 = (-x, -y, z), q3 on the axis. The pair
relative vector stays horizontal but may have angular momentum about the axis, so the pair
can be a bound ellipse and body 3 can leave along the axis. Sigma meets this slice in
general (no proof here; it is the Sitnikov-like family, not read). The slice is a
reduced system of two degrees of freedom. Whether it has an extra polynomial integral is
**open** (sorry NI-axial in the program). The task spoke of planar slices, so this is
outside the claim as stated, but not outside the problem D, which allows spatial starts if
the repository's D does. Check the repo's D for the planar restriction.

## 8. What this does to D

- Starts in a proper planar slice with E < 0 are decided: hit (certified bound, row 3) or
  no leaver (rows 4, 5), or collinear hit (row 1, the time depends on the tail and needs the
  actual time of leaving; no bound given here beyond "finite").
- On the open set of general starts, Sigma stays the branch with no certificate of the
  integral or robust kind. D must be phrased with Sigma excluded, or its null set handled by T3.
- Whether Sigma has any rational start is open. Delta = 0 asks v*(d) to be rational for
  rational data d; for a generic C^1 graph that fails at most points, but a null set can
  still hold some. No claim.

## 9. Sublemmas, and what is shown

| Id | Statement | Status |
| --- | --- | --- |
| S1 | Isosceles hit at every E < 0, explicit time | proved (program + hand), J2 |
| S2 | Centre slice and homographic orbits are bounded | proved (program + hand) |
| S3 | Collinear Sigma is empty | proved by hand, algebra in program, J3 |
| S4 | Symmetry list of the planar problem | hand, J1, unchecked |
| S5 | No polynomial integral cuts out Sigma (full planar) | reduced to BP, NDL, J4 |
| S6 | Axial spatial slice | open |
| S7 | No finite exact certificate at a rational start of Sigma | ill-posed as universal; not shown |

Check commands:
`uv run chemlean three_bodies/leaves/r2-g5-p2-no-extra-integral-for-structural-equality.chem.py` and
`uv run chemlean --sorries three_bodies/leaves/r2-g5-p2-no-extra-integral-for-structural-equality.chem.py`
(lists BP, NDL, NI-axial).

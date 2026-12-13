# r3-k8-topology-graph-separation: a graph over the circle separates the cylinder

Round 3 leaf of K8 (topology), kind textbook. Serves
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) step 4,
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5(ii), and [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md)
step 1. Program: [r3-k8-topology-graph-separation.chem.py](r3-k8-topology-graph-separation.chem.py)
(a skeleton: it checks the order arithmetic and names the topology as sorries).

**Verdict: proved by hand, with one correction to the wording of (c) and one
extra conclusion (d).** Every step is shown below from three textbook facts.
No Jordan or Schoenflies theorem is used. The program only checks the inequalities
and lists the topological steps as sorries, so the proof of record is this file.

## Sources and joins

- **Sources.** None quoted. This is elementary point set topology, written out here.
  I read the three citing leaves above only to see what they need. I did not read
  any paper for this leaf.
- **Textbook facts used** (standard; each can be proved in two lines from the
  definition, and nothing here rests on anything else):
  - **T1.** Sums, differences and composites of continuous maps are continuous.
  - **T2.** A continuous image of a connected set is connected. A product of
    connected spaces is connected. An interval of R and the circle S^1 are connected.
  - **T3.** If a connected set X lies in a space Y, and Y is the disjoint union of
    open sets V and W, then X lies in V or in W. Consequently, if Y is a disjoint
    union of two open connected nonempty sets, those two sets are exactly the
    connected components of Y. (A component is a maximal connected set. It lies in V
    or in W by the first claim, and V, W are connected, so it equals one of them.)
- **Joins by reading (no program checks them).**
  - T1 to T3 as above.
  - **H-N2.** For h43 only: that the chart diffeomorphism N2, as a map of the
    whole cylinder over (theta, r) onto the whole extended cylinder Z, is a
    homeomorphism that is end preserving in the sense of (c). It is **not shown
    here.** N2 is known on the working band only, and extending it to the whole
    cylinder is a join of h43 (item (i), "f preserves each end"). If instead the
    graph is a graph over lambda in the (lambda, T) chart, part (a) and (b) apply
    directly and this join is not needed.
  - **H-graph.** That the curve in question is the graph of a *continuous* function
    over the whole circle. For h43 it is: Herman's theorem gives psi in W^{3,2},
    hence continuous (h43 section 4).

## Setting

A = R x S^1, with S^1 = R/Z (or R/2pi Z; only compactness and connectedness are
used). Coordinates (j, lambda). Let c: S^1 -> R be continuous and

- C = {(j, lambda): j = c(lambda)},
- U+ = {j > c(lambda)}, U- = {j < c(lambda)}.

## (a) Psi is a homeomorphism and the sides are the two components

Define Psi(j, lambda) = (j - c(lambda), lambda) and Phi0(j, lambda) =
(j + c(lambda), lambda). Both are continuous by T1 (the coordinate maps are
continuous, c is continuous). They are inverse to each other:
Psi(Phi0(j, lambda)) = ((j + c) - c, lambda) = (j, lambda), and Phi0(Psi(j, lambda))
= (j, lambda) likewise. (Program: `the_shift_by_c_is_inverted_by_the_shift_back`.)
So Psi is a homeomorphism of A onto A.

Since j = c(lambda) iff j - c(lambda) = 0, and j > c iff j - c > 0, and
j < c iff j - c < 0 (program: `psi_sends_the_sides_to_the_half_lines`):

- Psi(C) = {0} x S^1,
- Psi(U+) = (0, inf) x S^1,
- Psi(U-) = (-inf, 0) x S^1.

The three sets {j = c}, {j > c}, {j < c} are pairwise disjoint and cover A, by
trichotomy of the order on R, applied at each lambda. So A = U+ u C u U-, a
disjoint union, and A minus C = U+ u U-.

**Open.** (0, inf) x S^1 is open in A, and U+ is its preimage under the continuous
map Psi. Same for U-.

**Connected.** (0, inf) x S^1 is connected by T2 (product of an interval and the
circle). U+ is its image under the continuous map Phi0 = Psi^{-1}, so it is
connected by T2. Same for U-. Both are nonempty (they contain (c(lambda) + 1, lambda)
and (c(lambda) - 1, lambda)).

**Exactly two components.** A minus C is the disjoint union of the open connected
nonempty sets U+ and U-. By T3 its components are exactly U+ and U-. So
A minus C has exactly two components. QED (a).

## (b) The two ends are in the two sides

S^1 is compact and c is continuous, so T0 = min c and T1 = max c exist. If
j > T1, then j > T1 >= c(lambda) for every lambda, so every point of
{j > T1} is in U+ (program:
`a_level_above_the_maximum_of_c_misses_the_graph`). In particular it misses C.
Likewise j < T0 <= c(lambda) puts {j < T0} inside U- (program:
`a_level_below_the_minimum_of_c_lies_in_the_lower_side`).

{j > T1} = (T1, inf) x S^1 is a product of connected sets, so it is connected (T2).
Same for {j < T0}. QED (b).

Consequence: U+ contains {j > J} for every J >= T1, and U- contains {j < -J}
for every J >= -T0. These are the high and the low end of A. They are in
different components. So "the component containing the high end" is U+ and
"the component containing the low end" is U-, with no appeal to Jordan.

## (c) The image of a graph under an end preserving homeomorphism

Let Phi be a homeomorphism of A with the property
(E): for every J there is J' with Phi({j > J'}) in {j > J} and
Phi({j < -J'}) in {j < -J}. Let C' = Phi(C).

**Components.** Phi is a bijection, so Phi(A minus C) = A minus Phi(C) = A minus C',
and Phi(U+), Phi(U-) are disjoint with union A minus C'. They are open (Phi is a
homeomorphism, so open maps) and connected (T2 with Phi continuous) and nonempty.
By T3, A minus C' has exactly two components, Phi(U+) and Phi(U-).

**Which one holds the high end.** C' is compact (continuous image of the compact C),
so it lies in a band {|j| <= M}. Take any J > M. The set {j > J} is connected (T2),
misses C', so by T3 it lies entirely in Phi(U+) or entirely in Phi(U-).

By (E) choose J' for this J, and enlarge it to J'' = max(J', T1) (program:
`one_threshold_serves_the_end_and_the_graph`). Then {j > J''} is a subset of
{j > J'}, so Phi({j > J''}) is a subset of {j > J}, and it is nonempty. By (b),
{j > J''} is a subset of U+ (as J'' >= T1), so Phi({j > J''}) is a nonempty subset of
Phi(U+). So {j > J} meets Phi(U+), and therefore {j > J} lies in Phi(U+).

The same argument at the low end, with J'' = max(J', -T0), shows {j < -J} lies in
Phi(U-). So Phi(U+) is the component containing the high end, Phi(U-) the one
containing the low end, and they are different.

**The set Phi({j > J'}).** For J' >= T1 (and (E) at some level), {j > J'} is a connected
subset of U+, so its image is a connected subset of Phi(U+). That is the last claim
of (c). QED (c).

**Correction to the statement.** As written, (c) says "Phi({j>J'}) lies in the
component containing the high end". This holds only for J' >= T1, since for small
J' the set {j>J'} meets C and its image meets C'. The text of (c) must read
"for J' >= max(T1, J'(J))". I state it in that form above. Nothing else was wrong.
The claim also needs the *two* ends to be nonempty in the sense of (E) at both
ends, which is how (E) is stated.

## (d) Corollary for invariant circles (what h43 (iii) and h5 step 4 use)

Suppose Phi also satisfies Phi(C) = C. Then C' = C and the two components of A
minus C are U+ and U-. By (c), Phi(U+) is a component of A minus C containing
{j > J} for some large J, and U+ contains {j > J} for J >= T1 by (b). Then Phi(U+)
and U+ are components that share a point, so they are equal (components are
equal or disjoint). So Phi(U+) = U+, and likewise Phi(U-) = U-. By induction
Phi^n(U+) = U+ for all n >= 0 (and for negative n, as Phi^{-1} also fixes C and
preserves the sets: Phi(U+) = U+ gives U+ = Phi^{-1}(U+)).

So a point in U- never reaches U+ under any iterate of Phi, which is the barrier
that h5 step 4 and h43 (iv) need, *for C a graph*. No Jordan theorem enters.

## What this does and does not settle

- **Closed for graphs.** The "Jordan on the cylinder" hand join for G3, and for
  h43 (ii) when C is a graph over the circle in the chart where Phi acts, is
  replaced by (a) to (d), proved above.
- **Not closed here.**
  - h43 (ii) in the form "C is the image of a graph under N2" needs H-N2: that
    N2 extends to an end preserving homeomorphism of the whole cylinder. This
    leaf shows the topology after that, not the extension.
  - Curves that are essential Jordan curves but not graphs (not met in h5 step 4
    or h43 section 5, but h42 (B) works with such curves). For those, a Jordan
    type theorem is still needed. This leaf says nothing about them.
  - The end condition (E) is needed for the *map*, not for the curve. A
    homeomorphism that swaps the ends has Phi(U+) the low component, and then
    (d) fails: it permutes the two components. This is the one case where the
    conclusion would be Phi(U+) = U-, and it is excluded by (E).

## Sorries

`uv run chemlean --sorries three_bodies/leaves/r3-k8-topology-graph-separation.chem.py`
lists four, all topology, each proved above from T1 to T3:

1. continuity of Psi and its inverse (T1),
2. connected and open pieces form the component list (T2, T3),
3. a homeomorphism carries components to components,
4. images of the high and low ends lie in the matching sides.

Nothing else is missing. T1 to T3 are textbook and are not proved in the file.

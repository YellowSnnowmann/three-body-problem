# o3: the Sitnikov prototype for node O1/O2/O3

Node O1, kind textbook. Status: gap (adversarial review: the setup, size law and
C1 to C4 check; the theorem T and its symbol convention are unverified memory).
This is a reference leaf.
The theorem itself is quoted from memory and is a named sorry. What I did
prove or check is the setup, the corrected statement, the exact size of the
excursions, and the list of what breaks in the full 3-body problem.
The `.totum.py` file next to this one checks only the exact bookkeeping.

## Joins made by reading, and sources

- J1. The shift theorem (Section 3) is quoted from memory. No program and no
  hand proof here shows it. It is the sorry `sitnikov_shift`.
- J2. The Melnikov simple-zero fact (Section 3, H3) is quoted. Sorry
  `melnikov_simple_zeros`.
- J3. McGehee's stable manifold theorem at parabolic infinity (H1) is quoted.
  Sorry `parabolic_infinity_manifolds`.
- J4. The dimension count in Section 5 and the normalisation in Section 2 are
  hand derivations. The program checks the arithmetic only.
- J5. Notes 41 and 143 are named by the task. I did not read them. The
  mapping to them in Section 6 is from the task text only.
- Literature, NOT read, cited from memory only: K. Sitnikov, Dokl. Akad. Nauk
  SSSR 133 (1960); V. M. Alekseev, "Quasirandom dynamical systems I-III",
  Math. USSR Sb. 5-7 (1968-69); J. Moser, Stable and Random Motions in
  Dynamical Systems (Princeton, 1973), Ch. 3; R. McGehee, "A stable manifold
  theorem for degenerate fixed points with applications to celestial
  mechanics", J. Diff. Eq. 14 (1973); J. Llibre and C. Simo, "Oscillatory
  solutions in the planar restricted three-body problem" / their Sitnikov
  paper (1980); J. Chazy, Ann. Sci. Ecole Norm. Sup. 39 (1922). Nothing here
  rests on any of them. Page, volume and exact title details may be wrong.
- A grep of the repo notes for Sitnikov and Alekseev was reported empty by the
  task. I did not repeat it.

## 1. What is wrong with the task statement

Three points. The corrected version is in Section 3.

1. "e in (0,1)". The theorem is for e small, 0 < e < e0, with e0 not made
   explicit in anything I can recall. For e near 0 the system is integrable
   and has no chaos. The proof needs e > 0 for the Melnikov function to be
   non-zero. For large e I know no theorem from memory. So the claim for all
   e in (0,1) is not a recalled result, and I do not assert it.
2. "hyperbolic fixed point at parabolic infinity". Infinity is not hyperbolic.
   After McGehee's change of variable the point at infinity becomes a fixed
   point (a periodic orbit, because r(t) is periodic in time) whose
   linearisation is degenerate: the eigenvalues are zero. It has stable and
   unstable manifolds, but by a degenerate-point theorem (McGehee 1973), not
   by the hyperbolic one. This is why the word "parabolic" is used.
3. "excursion heights 2^k-type growth". The symbols are integers n_i >= N, the
   number of primary periods in the i-th excursion. Heights are then about
   2 n_i^(2/3), a power law in n_i (Section 4). Any growth of n_i is allowed,
   so 2^k-type heights are one choice among many, not the typical or required
   one. "Successive half-periods" is also not what I recall: Moser's symbols
   count whole primary periods between zero crossings of z. I could not
   check this without reading.

## 2. The model

Two bodies of mass 1/2 move on a Kepler ellipse of eccentricity e about their
centre of mass. A massless body moves on the line through the centre of mass
and perpendicular to the plane of the ellipse. Its height is z. Let r(t) be the
distance of each primary from the centre. By symmetry the force on the axis
body is along the axis, and each primary pulls with (1/2) z/(z^2+r^2)^(3/2).
Two of them give

    z'' = - z / (z^2 + r(t)^2)^(3/2).

The coefficient is 1 because 1/2 + 1/2 = 1 (checked).

The task leaves r(t) open. To have the primary period 2 pi, take
r(t) = (1 - e cos E)/2 with E - e sin E = t. Reason: the relative orbit has
semi-major axis a = 2 * (1/2) = 1 and total mass 1, so n^2 a^3 = 1, n = 1
(checked, `primary_period_is_two_pi`). This is a derivation of mine. The
usual literature normalisation may differ by a constant factor, which changes
no statement below.

The equation is time-periodic, period 2 pi. State (z, z', t mod 2 pi) is 3
dimensional. The first-return section has dimension 2. The map P is the time
2 pi map on (z, z'). At e = 0, r is constant and the system is autonomous, with
energy h = z'^2/2 - 1/sqrt(z^2 + 1/4). The level h = 0 is the separatrix. Its
orbits have z'^2 = 2/sqrt(z^2+1/4), and tend to z = infinity with z' -> 0.

Far from the primaries the force is -1/z^2 plus small terms: this is radial
Kepler motion with total mass 1.

## 3. The theorem (corrected form), with its hypotheses

Theorem T (Sitnikov 1960 for the existence of oscillation; Alekseev 1968-69
and Moser 1973 for the shift). Quoted, not read. Sorry `sitnikov_shift`.

There is e0 > 0 such that for every 0 < e < e0 there are an integer N = N(e)
and a P-invariant set Lambda in the (z, z') section, with a homeomorphism from
Lambda onto the set of sequences (n_i), i in Z, n_i integer >= N, such that P
(more exactly the first-return map to the section z = 0 up to the time
shift) becomes the shift on sequences. Here n_i is the length of the i-th
excursion in primary periods: the time between successive zeros of z is
close to 2 pi n_i.

Consequences (these I derive from T and give a full argument):

- C1. Choose (n_i) with n_i unbounded as i -> +infinity. Then limsup |z| = infinity.
  Proof: the i-th excursion reaches height about 2 n_i^(2/3) (Section 4);
  that needs the estimate "close to" in T to be uniform, which T includes.
- C2. Every excursion ends at a zero of z, so z has infinitely many zeros in
  forward time and liminf |z| = 0 < infinity for every symbol sequence. (No
  bound on the n_i is needed; an earlier draft wrongly asked for one. A bound
  on n_i only gives bounded gaps between zeros.) With C1, such an orbit is
  oscillatory in the sense of Chazy: limsup |z| = infinity, liminf |z| < infinity.
- C3. Choose n_i -> infinity. Then z(t) -> infinity is not forced: every n_i
  excursion returns to z = 0. The orbit still has liminf |z| = 0. A parabolic
  escape would need an eventually final excursion with no return.
- C4. The set of symbols is uncountable, so are the oscillatory orbits.

Hypotheses used in the proof I recall (all quoted):

- H1. Parabolic infinity. In McGehee coordinates (x = 2/sqrt(z), roughly, and
  y = z'-type variable) the line x = 0 is invariant. For e >= 0 it carries a
  time-periodic fixed point p (a periodic orbit). It is degenerate. It has a
  stable manifold W^s and an unstable manifold W^u, both one dimensional in
  the section, by McGehee's theorem. Sorry `parabolic_infinity_manifolds`.
- H2. At e = 0 W^s and W^u coincide (the separatrix h = 0). For e > 0 they
  split.
- H3. Transversality. The Melnikov function M(t0), the integral of the
  perturbation along the unperturbed separatrix, has a simple zero for small
  e > 0. Then W^s and W^u meet transversally at a homoclinic point. Sorry
  `melnikov_simple_zeros`.
- H4. Shift construction. Transversal homoclinic points plus the degenerate
  estimates give a horseshoe-type set with infinitely many returns. Moser
  gets it by direct estimates of the return map on strips near infinity,
  and the symbol is the number of periods spent outside the strip.
  Without the unbounded symbol one would have only a finite shift on
  {N, ..., N+k}.

Honest status of T: nothing in H1 to H4 is proved here.

## 4. What I did show: the size of an excursion

Radial Kepler motion z'' = -1/z^2 (total mass 1) on an ellipse of semi-major
axis a runs 0 -> 2a -> 0 in time 2 pi a^(3/2). This is the standard Kepler
period, degenerate orbit, quoted from standard facts.

Set the duration equal to n primary periods 2 pi n. Then
a^(3/2) = n, a^3 = n^2, a = n^(2/3). The peak height is 2a, so

    (peak)^3 = 8 n^2.

Checked in the program for a = 4^j, n = 8^j, j < 40 (`excursion_height_cubed`).
It shows that the peak 2 * 4^j (a = 4^j) is reached with n = 8^j. A peak 2^k
needs a = 2^(k-1) and n = 2^(3(k-1)/2), an integer only for odd k, and the
law is only the leading term, so 2^k heights are approximate. The symbol is n
and the peak is 2 n^(2/3).

The escape orbit has z = c t^(2/3) with c^3 = 9/2 (checked,
`parabolic_coefficient`). So the time to reach height H and fall back is about
2 pi (H/2)^(3/2), the same law. This approximation is the leading term. The
error terms from r(t) and the e-perturbation are the content of T.

## 5. What fails or changes in the full 3-body problem

This list is from my own count and recall. Items 1 to 3 are the task's. Item 4
onward are additions.

1. The third body is not massless. For m3 > 0 the primaries feel it. The z
   motion is no longer a test particle in a prescribed field. The equal-mass
   symmetric ansatz (m1 = m2, third on the axis) is still invariant in the
   full problem as I recall it, but it has more variables: the primary
   separation and angle are dynamical. Not checked here.
2. The primary orbit is not prescribed. r(t) is no longer a given 2 pi
   periodic function. The system is autonomous, not time-periodic. There is
   no return map "after 2 pi". One needs a different section, and the return
   time is not constant. Periodicity used in H1 and H3 is lost.
3. The section has extra directions. Hand count (J4), checked as arithmetic:
   - Sitnikov section: 2 dimensions.
   - Spatial 3-body: 18 - 6 (centre of mass, both position and momentum
     give 12) = 12; reduce by rotation and angular momentum: 8; fix energy: 7;
     section: 6. Extra directions: 4.
   - Planar 3-body: 12 - 4 = 8; reduce by rotation and angular momentum
     to 6; energy 5; section 4. Extra directions: 2.
   So "4+" is right for the spatial problem and "2" for the planar problem.
   The repo is about the planar one, so the extra count is 2, not 4+.
   (Reduction by angular momentum assumes it is non-zero.)
4. Infinity is a different object. In the 3-body problem with a binary and a
   far third body the parabolic escape set is a manifold of larger dimension
   (the 3rd body, the binary phase, the binary shape, angular
   momentum). The point H1 becomes a normally degenerate invariant manifold,
   and its stable manifold is a higher-dimensional object. Known as the
   parabolic infinity of McGehee for general 3 bodies. Not worked out here.
5. Energy sign. In Sitnikov the primaries are on a fixed orbit and z has its
   own energy. With m3 > 0, energy moves between the binary and the third
   body, and the exchange at each close approach decides the next excursion.
   The "separatrix" h = 0 is for the third body alone and is not an invariant
   level of the full system.
6. Close encounters. Sitnikov has the axis body never at a primary for any
   0 <= e < 1, since its distance to each primary is at least r(t) >= (1-e)/2 > 0. In the full
   problem the third body can hit a primary, with a singularity needing
   regularisation. This is exactly node O3.
7. The conclusion changes too. Sitnikov gives all oscillatory itineraries on
   an uncountable invariant set. O1 asks for one prescribed rational start
   that has an itinerary with divergent peaks. Chaos on a set gives no
   rational point of the set. This is not repaired by anything above.

## 6. How this serves O1, O2, O3

From the task text only (Notes 41 and 143 not read, J5).

- (a) Parabolic infinity as an invariant object: H1. Needed in each node.
- (b) "Matching" of stable and unstable manifolds: H2 and H3. Note 41's
  "matched pair" presumably plays this role. The Sitnikov version proves
  transversality by Melnikov for small e. The 3-body version must re-derive
  it: it is the unproved piece.
- (c) Shift dynamics: H4. In Sitnikov it needs no arithmetic information
  about the start. A rational start is outside T.
- Pieces to re-derive for O3 (strict clearance): item 6 above, and the
  uniform error in "close to 2 pi n_i" with n_i -> infinity.

## 7. Status

- Proved by me: the setup (Section 2), the corrected statement (Sections 1
  and 3), consequences C1 to C4 given T, the excursion size law (Section 4),
  the dimension count (Section 5, hand).
- Not shown, named sorries in the program: T itself, via H1 (parabolic
  manifolds), H3 (Melnikov simple zeros), the shift construction H4.
- Result: gap on T's exact form (whole periods vs other symbol convention, e0,
  Melnikov vs direct estimates: Llibre-Simo use Melnikov, Moser direct
  estimates, none read). Conditional on T for the rest.
- Earlier label: proved-conditional. It rests on T, which is quoted from unread
  literature, and on H1, H3, H4 as written.

Smaller statements left:

1. McGehee: W^s and W^u of infinity exist for 0 <= e < e0 in the Sitnikov
   system (read McGehee 1973).
2. The Melnikov integral has a simple zero for 0 < e < e0 (read Llibre-Simo
   or Moser Ch. 3, or compute it).
3. The shift construction with unbounded symbols (Moser Ch. 3).
4. Same three for m3 > 0 and for the planar section with 2 extra directions.

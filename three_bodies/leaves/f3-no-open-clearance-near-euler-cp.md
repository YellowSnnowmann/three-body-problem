# f3-no-open-clearance-near-euler-cp: clearance is not open near an Euler CP

Node F3, kind new-math. Status: **reduced**. Not proved. The statement as given
is ill-posed in three places (Section 1). The Kepler step is proved and checked
(Section 2). The dynamical step is cut into two named open statements
(Section 4). The task says tractability is low. That is right.

## Joins made by reading, and sources

- J0 (2026-12-17). The reduction is now a join of named steps in the program (section 4):
  that the steps chain (U1, then U2, then the return of the pair, then Claim K, with the
  letters of one step those of the next), and Claim C, are read.
- J1. The pericentre equation 2 hn q^2 - 2 mu q + c^2 = 0 and "q is the smaller
  root" (Section 2). Standard Kepler. Read, not checked.
- J2. McGehee blow-up at infinity, the Euler equilibrium on it, its stable and
  unstable sets (Section 4). Quoted from memory, **NOT read**. Nothing is
  proved from it here. It is the content of the open statements.
- J3. Marchal and Saari 1976: at E = 0 with no hit, the shape of an
  all-part orbit tends to a central configuration. Quoted, NOT read here. The
  repository cites it in `general_theorem.totum.py`.
- J4. The spin estimate `never_this_near` in `for_ever_parting.totum.py` (the
  task cites p = c - G m3 A^2/(w L^2), and "hit excluded iff 2 q d^2 + 2 g d <
  p^2"). I did not re-read it for this leaf. I use only the plain Kepler
  bracket below, which does not need it.
- J5. Equal masses give a rational Euler CP: bodies at -1, 0, 1. The
  expanding homothetic orbit has rational data (checked in the sibling
  `f3-verdict-semantics-cp.totum.py`, where a(t) solves a'^2 = 5/(2a)). So
  the lemma is not empty at rational starts. For unequal masses the Euler
  ratio is a root of a quintic. I did not check when it is rational.
- Read as context: `LEAF_B.md`, `f3-verdict-semantics-cp.md` (first 150 lines).

## 1. What is wrong with the statement as given

**1a. "Hit r_ij = d" and "hit" are different things.** Two meanings.

- NEAR(d): some distance reaches d (is at most d) at a finite time.
- HIT: some distance reaches 0.

A certificate of clearance means "never NEAR(d)". The lemma is about NEAR(d).
A collision is a stronger event. In the **collinear** problem (L = 0 exactly)
a bound pair is a rectilinear Kepler pair, whose pericentre is 0. So there the
two meanings give the same claim for bound pairs, up to the tidal change. In the
**planar** problem with L > 0 small, NEAR(d) holds but HIT does not. So the
lemma must say NEAR(d), not HIT, once L is not zero.

**1b. "At most about c^2/(2 mu)" is not exact.** For a bound pair with
spin c, mu = G(m_i + m_j), eccentricity e, the pericentre is
q = c^2 / (mu (1 + e)). So

    c^2 / (2 mu) < q <= c^2 / mu.

The lower bound is strict for every bound pair. The upper bound is attained at
e = 0, and q tends to c^2/(2 mu) only as e tends to 1. A pair that leaves a
near-collinear state has e close to 1, but "close" needs a number. The corrected
smallness condition is c^2 / mu < d. It is sufficient for every bound pair. It
is proved in Section 2 and checked in the program.

**1c. "Every neighbourhood contains a state with a hit at some finite time"
is not about the CP state itself.** The expanding homothetic orbit has no hit
in the future. It is the clear orbit in the middle. The lemma says its
clearance is not stable. It does not say the CP orbit has a hit.

**1d. Which CP states.** "Completely parabolic with limit shape the Euler CP".
Two sub-cases.

1. L = 0 (collinear, or planar with zero spin). The state is on the collinear
   homothetic orbit, shifted along it by time. This is the case with a clear
   picture.
2. L small, nonzero. The CP states with L != 0 and Euler limit shape: whether
   they exist is not shown here. The task asks for "arbitrarily small" L. I
   treat L as a parameter of the neighbourhood, not as a property of x.

## 2. The Kepler step (proved, and checked in the program)

Fix a bound pair: spin c > 0, energy per reduced mass -hn < 0, mu > 0. At
pericentre q the radial speed is 0, so the energy gives

    -hn = c^2 / (2 q^2) - mu / q,   i.e.   c^2 = 2 mu q - 2 hn q^2.     (K)

(J1.) q is the smaller root of 2 hn x^2 - 2 mu x + c^2 = 0. The roots sum to
mu / hn, so 2 hn q <= mu.

**Claim K.** c^2 / (2 mu) < q <= c^2 / mu.

Proof. From (K), c^2 = q (2 mu - 2 hn q). Since hn q^2 > 0, c^2 < 2 mu q.
Since 2 hn q <= mu, the bracket is at least mu, so c^2 >= mu q. QED.

Both halves are theorems in the program (`pericentre_lower_bound_c2_over_two_mu`,
`pericentre_upper_bound_c2_over_mu`). The units are checked too, and an exact
rational example (`mu = 1`, `c = d = 1/10`) is there.

So: **if a bound pair has spin c with c^2 < mu d, its Kepler orbit comes within
d at every pericentre** (checked as `a_small_spin_puts_the_pericentre_within_d`). This is the one-sided clearance floor of the
repository turned around: `never_this_near` says a floor exists when spin is
large. Claim K says no floor exists when spin is small. The two meet at
c^2 ~ mu d.

Caution. The pair is not a Kepler pair. The third body pulls. Claim K applies
to the osculating pair at a moment. The step that the real pair really gets to
pericentre within d needs a bound on the tidal change of c and of the
energy over one period. That is part of the open statement U2 below. It is
small when the leaver is far and the pair is tight, and `s1-far-gaps-and-pair-identity`
and `m0-pair-floor-from-spin` hold the estimates. I did not read them for this
leaf.

## 3. What the consequence says and what it needs

**Claim C (consequence).** Let x be any E = 0 state. Suppose every
neighbourhood of x contains a state y whose orbit is NEAR(d). Then no open set
U that contains x certifies "never NEAR(d)" in the future, nor any property that
implies it. In particular no interval certificate with positive margin around a
rational x proves clearance.

Proof. A certificate of an open set U is a proof that every state of U has the
property. A y in U with NEAR(d) falsifies it. QED. (One line. Needs the lemma.)

The fix, restated. What survives is a verdict that uses an exact structure at
the one point: symmetry, or a homothetic orbit. The sibling
`f3-exact-homothetic-clearance` holds that route. For the Euler orbit it is a
closed form in a(t), and the future clearance of the orbit itself is true.

## 4. Where the real content is: two open statements

Write the state in the McGehee coordinates (rescaled shape and rescaled speed,
at the infinity manifold of the expanding E = 0 flow). The expanding homothetic
Euler orbit tends to an equilibrium e* on that manifold. A state near the CP
orbit is a point near the stable set of e* (J2, read from memory only).

**U1 (hyperbolicity).** Let W^s be the set of E = 0 states with L = 0 whose
shape tends to Euler. Then W^s has empty interior in {E = 0, L = 0}: the
equilibrium e* has a nonzero unstable direction in the expansion.

- It matters for the lemma: if U1 failed, an open set of orbits would tend to
  Euler, all with NOHIT and all clear for large time, and the lemma would be
  false at that CP state. So U1 is necessary, not an extra comfort.
- A true statement U1 is a statement about eigenvalues of one rational matrix at
  equal masses. In principle it is an exact computation (an exact characteristic
  polynomial and a sign test). I did not do it. The repository has the sign
  tower tools (`a4-sign-tower`) that can decide it, once the linearization is
  written. That is the one place a totum proof looks feasible. The
  linearization needs the full McGehee equations, which I did not derive.
- Collinear reading. The Euler point is a minimum of U on the collinear shape
  line, so the shape oscillates about it. Whether the radial damping in the
  expansion kills the oscillation or makes the point a saddle is exactly U1. I
  state it as open. I do not rely on a memory of the answer.

**U2 (departure with small spin).** Suppose y_n tends to x within {E = 0}
(L = 0 if desired) and y_n is not in W^s. Then for large n some forward
moment has: the pair (i, j) bound with h_pair < 0, the third body leaving
with positive speed, and spin c_n with c_n^2 < mu d - (tidal error), with the
pair returning to pericentre afterwards.

- Needs: continuity of the pair spin in the data along the finite time before
  the shape leaves a neighbourhood of Euler. For L = 0 collinear, c = 0
  exactly and the pair is a rectilinear Kepler pair. The tidal term then
  moves c off 0 only in the planar problem.
- Needs: that the orbit does not stay with all three distances growing but
  only slowly leaves Euler. By the F-b fact (E = 0, NOHIT, not ESC gives
  ALLPART) such orbits have shape tending to a CP by J3, so tend to Euler or
  to Lagrange. The Lagrange CP cannot be an endpoint near Euler data without
  crossing the shape sphere, which is a separate claim I did not prove.
  So U2 includes: nearby non-stable orbits do not tend to another CP.
- If the orbit instead hits earlier, the lemma holds already for that y.

**Theorem (conditional).** U1 and U2 imply the lemma, with NEAR(d) in place of
HIT: apply Claim K to the pair at the moment given by U2, once the real pair has
come back to its pericentre.

The two statements are the sorries
`euler_equilibrium_is_hyperbolic_in_the_shape_direction` and
`unstable_branch_leaves_a_bound_pair_with_small_spin`. Until 2026-12-17 the
reduction itself was the sorry `no_open_clearance_near_euler_cp`. Now that
theorem calls U1, U2, the two pericentre bounds and the checked step
`a_small_spin_puts_the_pericentre_within_d` (`c^2 < mu d` gives `q < d`), and one
narrower named sorry, `the_pair_returns_to_its_pericentre_after_the_departure`:
from the moment of U2, the real pair comes to its pericentre at a finite later
time (its Kepler orbit returns within one period, and the tide of the leaving
body changes `c^2` and `hn` over that time by less than the margin
`mu d - c^2`). The program's U2 does not state this return, so it is kept
apart. It is item 3 of section 6. The count of `sorry`s stays 3.

## 5. The Lagrange case

Not covered, as the task says. Section 2 shows why it differs: with spin
bounded below by c0 the pericentre is at least c0^2/(2 mu), which can be
above d. A one-sided clearance region can exist. By the sibling
`f3-no-rational-lagrange-cp`, a rational equilateral start never has E = 0,
so this does not occur at rational data anyway. I make no claim here about
irrational Lagrange CP states.

## 6. What stays open, as a list

1. U1, the eigenvalues at the Euler equilibrium (computable, not done).
2. U2, the departure of nearby orbits with small spin (hard, analysis).
3. The tidal change of c over a pair period, to move from the Kepler pair to the
   real pair (estimates exist in the repository, not joined here). This is the
   named sorry `the_pair_returns_to_its_pericentre_after_the_departure`.
4. L > 0 small: existence of CP states with L != 0 and Euler limit shape.
5. A float run is not used anywhere. No number here is a float.

## 7. The corrected statement

Let m_i, m_j, m_k > 0, G = 1, d > 0. Let x be a state on the expanding
homothetic orbit of a collinear central configuration (Euler), at E = 0 and
L = 0. Assume U1 and U2. Then every neighbourhood of x in {E = 0, L = 0}
contains a state whose orbit has a pair at distance at most d at a finite
time, and in the collinear problem, at distance 0. Hence no open-set
certificate at x proves "never within d". The Kepler part (Claim K, with
c^2 < mu d) is proved and checked. U1 and U2 are not.

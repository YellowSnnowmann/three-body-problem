# 11. Fixed points for Leaf B: a periodic orbit, and a twist round it

**The question.** Leaf B of [`the_end_state.chem.py`](../the_end_state.chem.py) asks, for one named
exact start, for a set J that holds it, that the motion carries into itself, and on which the three
stay near and no two hit. Can fixed-point theorems with interval bounds give such a J? The two
tools are the contraction mapping theorem (in Lean, `ContractingWith.fixedPoint`) and the
Krawczyk test, which is that theorem in Newton form, for periodic orbits of a return map; and then
a KAM twist argument near an orbit that is stable.

**Verdict.**

- **For a start with a symmetry that cuts the problem to two free numbers, the plan is sound and
  its first step is done here.** [`kam_b2_krawczyk.py`](../kam_b2_krawczyk.py) proves that the
  return map P of start B2's family has exactly one point of period 1 in a box of radius 1/100,
  that this point is elliptic, and that its turn is not a rational with denominator 1 to 4. It
  refuses a box with no fixed point and a wrong period (section 3).
- **For the starts of note 10 that no run saw end (376, 1505 and the rest), the plan stops.** They
  have no symmetry, so their reduced problem has 3 free numbers (note 9, section 1) and a torus
  fences nothing. A fixed point of the return map there is a closed motion, and the starts on
  closed motions are a thin set (note 12 finds three, as boxes and not as fractions). No
  fixed-point theorem makes a start that is *near* an orbit stay for ever. **Mine**, from note 9; nothing here contradicts it.
- **Not done: the twist, and the theorem.** Whether the turn changes with the size is measured
  (note 9, section 3) and is not bounded. The KAM theorem is cited in
  `for_ever_fence_kam.chem.py` as a `sorry`, and the step from a curve to J is in words.

Tags as in notes 7 to 9: **proved** (by a program here, up to what it says it rests on), **mine**
(my own step in words), **textbook**, **measured** (floats, proves nothing).

## 1. What has to be shown for one named start to stay

Let x0 be an exact start. Leaf B asks for J with x0 in J, J carried into itself by the motion, and
no hit and no escape on J. There are two ways, and only the second can give a start that was not
chosen to be on an orbit.

1. **x0 is on a closed motion.** J is the motion. It comes back to its own start, turned. This is a
   fixed point of a return map P (or of P^q): a zero of `P^q(z) - z`. It is shown by the Krawczyk
   test of section 2. It needs no twist, and it is a thin set: it asks that the zero be *this* exact
   start, and nothing makes a zero of a map rational unless there is a reason. For B2's middle
   there is one: y = 0 is kept by the motion.
2. **x0 is inside a wall.** In a family with 2 free numbers (the plane, with a mirror or the
   like), a closed curve that P takes to itself bounds a disc that P takes to itself, as P is a
   homeomorphism of the plane. Round an elliptic fixed point such curves exist by the Moser twist
   theorem when: (a) the fixed point is elliptic with a turn that is not a rational of
   denominator up to 4, (b) the turn changes with the size (the twist is not 0), (c) P is analytic
   with a bound on a disc, and (d) the constants of the proof of the theorem hold with the numbers
   of (a) to (c). The theorem then gives a positive-measure set of invariant curves, with J the
   inside of one of them. Then x0 must be inside one: a Diophantine inequality for the turn of
   *that* curve, which note 9 treats with a curve found by Newton's method, and for which
   `the_share_of_b2_is_far_from_fractions` has a proof for B2's `w = (5 + sqrt 5) / 10`.

With 3 free numbers, (2) fails at "bounds a disc": the complement of the tori is connected.

## 2. The Krawczyk test, and where the contraction theorem sits

For a box X with centre c, `g(z) = P^q(z) - z`, any matrix Y, and `N(z) = z - Y g(z)`:

    K(X) = c - Y g(c) + (I - Y Jg(X)) (X - c),   kappa = |I - Y Jg(X)| (max norm).

If `kappa < 1` and `K(X)` lies strictly inside X, then N maps X into itself and shrinks distances
by kappa (mean value theorem). Banach gives one fixed point of N in X, which is the one zero of g
there. Lean has this as `ContractingWith.fixedPoint` (with `ContractingWith.efixedPoint` on a
complete metric space). Y need not be the inverse of anything: a poor Y only makes the test refuse.
The same shape proves a torus: the a-posteriori theorem of Figueras, Haro, and Luque (note 9) is a
Newton iteration that contracts on a space of analytic functions. So the two uses have one proof
form, and a rule for it in chemlean would serve both.

**What the test needs from P:** an enclosure of P over a box and of DP over it, for all `q`
steps. [`kam_b2_taylor.py`](../kam_b2_taylor.py) gives both: one disc of start gives two Taylor
models (polynomial in the start, and a bound on the rest) for the return, and the rest is
differentiated by Cauchy.

## 3. What was built and what it proves

[`kam_b2_krawczyk.py`](../kam_b2_krawczyk.py), whole numbers and fractions; the floats of
`kam_b2_taylor` are guesses that it checks. One disc, centre (0, 0), radius 1/20, degree 8 in the
start, 160 bits, 24 terms in time; about 15 s. Its rest is 3.0e-6. The checks on it take under a
second (`uv run python three_bodies/kam_b2_krawczyk.py`, 15 s in all):

```text
one orbit of period 1 in the box of radius 1/100; kappa < 0.0081
trace in [0.521175, 0.521410]
det in [0.999856, 1.000144]
tr/2 is at least 0.2604 from the cosines of turns 0, 1/2, 1/3, 1/4
```

**Proved, up to what it rests on:** in the box of radius 1/100 round (0, 0), P has exactly one
fixed point; its period is 1; the eigenvalues of DP there are not real (`tr^2 < 4 det`), and `tr/2`
is far from 1, -1, -1/2, 0, so no turn 0, 1/2, 1/3, 1/4, 2/3, 3/4. The turn that the trace gives is
0.79 (the 0.7865 of note 9 was at radius 0.05, and it falls with size).

**It rests on** (1) the disc: the motion of `kam_b2_taylor` (series in time, Kantorovich for the
start, the check that the moment found is the *next* nearest), none of which this program checks
again; (2) Cauchy for the rest; (3) the arithmetic of the file, which is about 150 lines and does
not search. None of it goes through `certificates.py`: it is trusted Python, not a written proof.
`det` is enclosed, not shown to be 1 (that P keeps area is not proved here), so "elliptic" is
"complex eigenvalues, with `|lambda|^2` within 1.5e-4 of 1".

**How P is bounded** is the weak point to know: a box of start maps to a box that holds its image,
from the interval range of the polynomial plus the rest. A rotation turns a box, so for `q` returns
the boxes grow by up to about 1.4 for each return, and the disc has to hold them. Hence a small
box, and a small `q`.

**The attack** (`test_kam_b2_krawczyk.py`, 11 tests, 36 s):

| Claim | Answer |
| --- | --- |
| a fixed point in a box round (1/40, 0), (0, -1/30) | refused: N does not map the box into itself |
| in the box [0, 1/50] x [-1/100, 1/100], the fixed point on its edge | refused, same |
| in a box at the edge of the disc, and past it | refused: edge of the disc; not inside the disc |
| period 2, 3, 4 at the middle | P^q has one zero there (found), and it comes back after 1: refused |
| period 0 | refused |
| a model moved by 1/1000, box of 1/10^4 | refused |
| a rest of 1/50 | refused (the test cannot see the zero) |
| a turn of exactly 1/4 | refused: denominator 1 to 4 |
| real eigenvalues | refused: may be real |

Two first tests of mine were wrong and not the code: a box of radius 1/21 is *accepted* (the
fixed point is the only one, and the bounds are small enough), and a model moved by 1/1000 has its
fixed point near 0.0008, inside a box of 1/1000. Both were turned into the tests above.

## 4. What chemlean can check today, and what needs a new word

- **Today.** Exact arithmetic (`int`, `Fraction`, `Quantity` with a bound). `reaches` and the
  tree programs follow a start for a finite time with a proved error. The Taylor models are
  Python and sound by their own argument, not chemlean's checker. The Diophantine fact for B2's
  turn is a theorem there.
- **A rule for a fixed point.** The Krawczyk check, as `fixed_in(box, map)` with a written proof
  and a part in `certificates.py`, needs bounds on the map: a bound on a flow is Gronwall's
  inequality, which another session is adding (worktree `gronwall-bound` of chemlean). Without
  that, the map comes from the Taylor-model code, and the proof stays outside the checker.
- **A rule for the twist theorem.** An ADR in chemlean: the theorem stated as a rule whose checker
  recomputes the constants of its inequality. It does not exist.

## 5. What is left, in order

1. **The twist, bounded.** The Birkhoff normal form at the fixed point: the first coefficient from
   the Taylor model's terms of degree 3 and 4, with the rest bounded by Cauchy. It tells
   `d(turn)/d(size)` is not 0 at the middle. Needs a short derivation of the formula, checked.
2. **Move from the middle to the curve of note 9.** Its discs at radius 0.18 cover the region; the
   Krawczyk test there is on a circle of discs, for a period-q orbit at a rational turn
   (Poincare-Birkhoff gives them in pairs). No q > 1 orbit was *found* and proved here; the code
   for q > 1 was exercised only by refusals.
3. **The theorem.** Replace `the_kam_theorem_of_figueras_haro_luque` (a `sorry`) with a rule in
   chemlean, or use Moser's with the constants of a source that is read in full.
4. **The step from curve to J.** In words now (note 9).
5. **For the starts with no symmetry:** nothing on this road. Note 10 and note 12 stand: the
   open question there is Herman's, and a closed motion is all that a fixed point gives.

## 6. Overlap

This branch is `fixed-points`, from `origin/main`. It adds only `kam_b2_krawczyk.py`, its test,
this note, and one README row. It does not change `kam_b2_taylor.py` or `kam_b2_fence.py`. The
branch `research/leaf-b` may add another note with the number 11 and another README row; the file
names differ, so only the README table can conflict.

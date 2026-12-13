# P1: zero speed escape iff a crossing has gap zero

Status: **proved-conditional** for the corrected statement. The statement
as given is too strong in two places (part b). "Every" crossing is false or
unproved (section 4). And R -> infinity for the Jacobi distance R_p does not
give an admissible crossing (r_p <= a) by itself: the pair p may be the unbound
one. A hypothesis A (section 4) is added. Reviewed adversarially; fixes made.

## Joins by reading and sources

- Note 16, sections 1, 2, 4, 6: claimed read in full; a reviewer read sections 1, 2, 6 only.
  Note 16 itself says it is a hand proof that "needs review". Quoted and used.
- Note 15: read only through note 16. Its bounds `-2/R^2 <= R'' <= -1/(2R^2)`,
  `|Y x V| <= H`, `r <= a` are inputs here (join J1).
- LEAF_B.md rows P1, P2, P3: read.
- J1. Note 15 bounds hold along every exterior ascent whose inner state is in
  the compact family. No program checks them.
- J2. The compact family, H, a, W are independent of S for S >= S0 (note 16
  section 6, hand proof). So the constants B, J, C of section 3 do not depend on S.
- J3. Uniqueness of v* (note 16 section 4) is a hand proof.
- J4. Determinism: the orbit after a crossing is the shot of the same data.
- J6. Hypothesis A of section 4 (admissible last crossing for p). Added in review.
- J5. "Positive-speed escape" means R' has a limit c > 0.
- Chemlean file: `p1-zero-speed-iff-gap-zero.chem.py`. It checks four scalar
  steps only. One named sorry stands for J1 to J3.
- No float run is used.

## 1. Setting

Positive masses, G = 1, E < 0, NOHIT with floor d, no positive-speed escape (NOPOS).
S0 is the section of note 16 section 6, taken also with S0 >= 4a. Fix one pair
p, with R = R_p. A crossing is outward at R = S >= S0 with r <= a.
At such a crossing the data are y = (q,u), Y = S e, V = v e + b/S with
|b| <= H, and v = R'. The speed v lies in [0, 3/sqrt S]: if R'^2 > 4/S the
orbit escapes fast (section 2 of note 16), which NOPOS forbids; and R'^2 <= 4/S
gives R' <= 2/sqrt S. (Checked: `the_gap_is_never_negative_under_no_fast_escape`.)
So g = v* - R' >= 0. Here "g < 0 means fast escape" is the note's own reading.
Fast escape means a time with R'^2 > 4/R. Then R'^2 - 4/R only grows
(checked: `the_fast_test_only_grows`) so R'^2 >= delta/2 for large R: a positive
limit speed (checked: `a_fast_ascent_has_a_positive_limit_speed`). So NOPOS rules it out.

## 2. Uniformity in S

Section 2 needs 4H/sqrt S + a/S <= 1/512. Section 4 needs sqrt S >= 20000 C
with C = 64 J B^2. Both are monotone in S. By J2 the numbers H, a, B, J do not
depend on S. So both hold for every S >= S0 with S0 chosen once.
The deadline (1) holds for every S: its proof uses only
`w0 t <= z <= 2(S^(3/2)+3t)^(2/3)` and t >= S^(3/2)/3 (checked:
`the_deadline_cube_bound`). So **uniqueness of v* holds at every S >= S0, with
the same S0.** Answer to the question in the task: yes, it applies uniformly.

Section 6 supplies the compact inner family for every crossing of every S >= S0
on any orbit meeting the hypotheses. Its constants sigma, T, V do not use S.

The other two pairs do not give admissible crossings once R_p is large:
their inner distance is at least R_p - a >= 3a > a. So "all three choices"
adds nothing after the first zero-gap crossing.

## 3. Part (a): a crossing with g = 0

Let the crossing be at S1 >= S0, time t1. The data are in the family, with
v = R'(t1) = v*. By J4 the orbit after t1 is the shot with v = v*.
By definition of v* (note 16 sections 1, 4) this shot has R -> infinity and
R' -> 0, and it is never resolved: R' >= 0 and R'^2 <= 4/R for all t >= t1.
(Resolved means a turn or a fast escape, the two open outcomes.) Hence:

1. R -> infinity and R' -> 0. The limit speed is zero by section 2: R'^2 <= 4/R.
2. R' >= 0 throughout. Note 16 section 2 also gives R'^2 >= 1/R on it, so
   R' > 0. So R is strictly increasing and R(t) > S1 >= S0 for t > t1.
   So the orbit never crosses R = S0 inward after t1. If S1 = S0, the crossing
   itself is the last visit to S0.
3. Every later outward crossing of S' > S1 is on this same ascent. It is
   a crossing with data in the family (J2) and with R' = the shot's speed there.
   The tail of a critical shot is the critical shot of its own data: it is
   unresolved forever and tends to infinity with zero speed. By uniqueness at
   S' (section 2 above), v*(state at S') = R'. So g = 0 there too.
   There is exactly one crossing per S'.

This shows: a g = 0 crossing implies all later crossings have g = 0.
It uses no NOPOS. It only uses that v* exists and is unique.

## 4. Part (b), corrected

As stated: "if R -> infinity, every outward crossing of every S >= S0 has g = 0".
**This is not a consequence, and is probably false.** An orbit may cross S0
outward, turn (g > 0), re-enter, interact, and only later leave for good.
Nothing in the hypotheses excludes an early excursion. The early crossing
has g > 0 since the shot from it turns. I know of no example either way.

Hypothesis A (added in review). The last outward crossing t_c of R_p = S0, or
of some S1 >= S0 (then use S1 below in place of S0), is admissible: r_p <= a
and the inner state is in the compact family. R_p -> infinity does NOT imply
this. If the other pair is the bound one, r_p grows with R_p, no crossing of
R_p is admissible, and g is undefined. Note 15 persistence ("r < a while
R >= S") needs r <= a at the start. Reading only (note 15, first bullet of
its last section): if p is the pair that stays bound (r_p <= (A+B)/W for
large t, other distances growing), then r_p < a for all large t, so A holds
for large S1. That is not checked by any program (join J6).

Corrected (b'). Assume R -> infinity, NOPOS and A. Let tau = sup{t : R(t) <= S1},
finite. Then for each S >= S1 the orbit has exactly one outward crossing of S
after tau, and it has g = 0, and R' -> 0. (For S0 <= S < S1 nothing is claimed.)

Proof. Let t_c be the last outward crossing of S1 (R(t_c) = S1, and R > S1
afterwards; admissible by A). On [t_c, infinity) the orbit is one exterior ascent with inner
state in the family (J2 at S0). By J1, R'' < 0 there. So R is concave, and
R -> infinity. A concave function that is ever non-increasing is bounded above
on the later half-line, so R' > 0 for all t >= t_c. Then R' decreases to a limit
c >= 0. By NOPOS and J5, c = 0. So R' -> 0 and R'^2 <= 4/R eventually.
Fast escape is excluded for all t: R'^2 - 4/R is non-decreasing, and
if it were > 0 once it would stay >= delta > 0 and R'^2 would not tend to 0.
So the orbit is unresolved forever. It has R -> infinity and R' -> 0.
R is strictly increasing so each S >= S0 is crossed once. At that crossing
the data are in the family and the speed is in [0, 3/sqrt S] (section 1).
By uniqueness of v* (section 2), v* = R', so g = 0. QED.

Without NOPOS: R -> infinity gives g <= 0 at these crossings, with g = 0 iff
R' -> 0.

## 5. The equivalence to use

For orbits satisfying all hypotheses (E < 0, NOHIT, NOPOS, S0):

    R -> infinity   <=>   some crossing at S >= S0 has g = 0
                    <=>   every outward crossing after the last visit
                          to R <= S1 has g = 0 (for the pair p).

(<=) is (a) and needs no extra hypothesis. (=>) is (b') and needs A, that is
that p is the pair with an admissible last crossing (p bound at late times).
Without A the left side can hold while no crossing of R_p is admissible. The "some, equivalently every later" form is the
one that is true. "Every crossing" is not.

Consequences for P (LEAF_B.md):
- P2 needs one crossing with g = 0, at any S >= S0. The choice of the "last
  outward leg" is harmless, as every S >= S0 on the final ascent works.
- P3 needs the tail after it. By (a) the tail has R > S1 and R' -> 0 and is
  the single shot that P3 must check.
- The row "Some g = 0" of the note 16 section 6 table is this case, with
  escape at zero limiting speed. The proof of that table row is part (a).
- The rows "inf g > 0" and "all g > 0, inf g = 0" are about crossings
  before any g = 0; the table in note 16 is exhaustive since the three cases
  cover: some g = 0; none and inf 0; none and inf > 0.

## 6. What remains unshown

- J1 to J3 (the hand bounds of notes 15 and 16, and constants independent of S).
  They are one named sorry in the chemlean file.
- The corrected (b') is proved on top of them. The original (b) is dropped.
- Whether an orbit with an early turn and then a zero-speed escape exists.
  It does not matter for P.

# c5-s2tail-B1-gap-bound-from-energy

Status: **proved**, up to the hand joins J1 to J5 below. No `sorry`. The statement needed one repair: "R" must
be defined (J3). The program is `c5-s2tail-B1-gap-bound-from-energy.totum.py`. It runs clean, and
`--sorries` lists nothing.

## Joins made by reading, and sources

- **J1.** Energy is E = T - U with T >= 0 and U = sum over pairs of m_a m_b / r_ab. So U = T + W >= W.
  Textbook. Not looked up in a text. Derived here.
- **J2.** The mass centre c of {i,j} lies on the segment x_i x_j. So |x_i - c| and |x_j - c| are at
  most r_ij. Then the triangle inequality, |x_i - x_k| >= |x_k - c| - |x_i - c|. Hand join. The program
  takes both as `given` lines.
- **J3.** Definition of R, see "What is R". Not a computation.
- **J4.** No collision on the domain, so gmin > 0 and U is finite.
- **J5.** The step U <= mu_s / gmin is the first theorem of `m0-confinement-bound` (each gap is at least
  gmin). It is one line and is repeated here as a `given`.
- Sources: F2 of `m2-frozen-reduces-to-M1.md` (read; its section 3). No paper used. Nothing rests on
  a quoted-only source.

## Statement (corrected)

G = 1. Masses m_a > 0, mu_s = m1 m2 + m1 m3 + m2 m3. Energy E = -W < 0. Put b0 = mu_s / W.

1. **(Gap.)** At every time, gmin <= b0. Here gmin is the smallest of the three gaps.
2. **(Far body.)** Let {i,j} be a pair with r_ij = gmin, k the third body, c the mass centre of {i,j},
   and R = |x_k - c|. If R > S >= 3 b0, then r_ik > 2 b0 and r_jk > 2 b0, both above r_ij. So {i,j} is
   the *only* nearest pair, and k is the far body.
3. **(Size as largest gap.)** If "size" means the largest gap D instead, then D > S >= 3 b0 gives
   |x_k - c| > 2 b0 as well, for the far body k of the nearest pair.

## What is R (why the task text needed a repair)

The task says "at a turn with R > S, the closest pair P = {i,j} has r_ij <= b0, and k is the far body".
Read literally, R is the distance of the far body, but "the far body" is only named once the pair is
chosen. There are two sound readings, and both are proved.

- Reading A: first choose the nearest pair, then R = |x_k - c_ij|. Part 2.
- Reading B: R is the size, the largest gap D, which does not need a pair. Part 3.

A third reading, R = the distance of some body from the mass centre of all three, is not proved
here, but it is equivalent up to a factor. If k is at distance Rc from the total mass centre and
the pair is within b0, then |x_k - c_ij| is within a fixed multiple of Rc, with the multiple
depending on masses. I did not do this. It would matter only if `the_end_state` counts R in that
way. I did not re-read that proof, so this is open and flagged as a join. Use Reading A or B.

## Proof of Part 1

1. U = T + W >= W (J1, with T >= 0).
2. Each gap is at least gmin > 0 (J4, and the definition of gmin). So each term m_a m_b / r_ab is at
   most m_a m_b / gmin. Sum: U <= mu_s / gmin.
3. W <= U <= mu_s / gmin. Multiply by gmin / W > 0: gmin <= mu_s / W = b0. QED.

The program shows steps 1 to 3 as `the_smallest_gap_is_at_most_mu_over_W`, with step 2 the `given`.

The bound is the best of its kind from these two facts. Equality needs T = 0 and all three gaps equal
gmin. That is a still equilateral triangle for an instant. It cannot happen with R > 3 b0. A real
inequality is strict in Part 2, and I do not claim sharpness there.

## Proof of Part 2

Let r_ij = gmin <= b0 (Part 1). By J2 the distances |x_i - c| and |x_j - c| are at most r_ij <= b0.
By the triangle inequality,

r_ik >= R - |x_i - c| >= R - b0 > S - b0 >= 2 b0 >= 2 r_ij > r_ij.

Same for r_jk. Both are above 2 b0 and above r_ij. So {i,j} is the only pair at distance gmin. QED.
Shown as `beyond_three_b_the_closest_pair_is_ij_and_k_is_far`. Needed: S >= 3 b0 is stronger than
needed. R > 2 b0 is enough for the strict claim, which is what F2 uses. The factor 3 is kept for Part 3.

## Proof of Part 3

Let D = r_ik be the largest gap. The nearest pair is {i,j} with r_ij <= b0. So the largest gap is not r_ij,
since D > 3 b0 > b0. By renaming, D is r_ik or r_jk. Say r_ik. Then

D = r_ik <= |x_k - c| + |x_i - c| <= R + b0, so R >= D - b0 > S - b0 >= 2 b0 > r_ij.

Then r_jk >= R - |x_j - c| >= R - b0 > b0 >= r_ij, and r_ik >= D > r_ij, so {i,j} is still the only nearest pair (margin b0, not 2 b0, for r_jk). The program shows only R > 2 b0 and R > r_ij. Shown as `the_same_if_size_is_the_largest_gap`.
One ordering join: the nearest pair is a pair with the smallest gap, not necessarily one that fits the
naming "i,j" before D is seen. This is a relabelling, and it is a hand join.

## What this lemma does not give

- It does **not** give the margin u >= (2/21) c/R. That is the lower bound (L) of the trichotomy leaf.
  I did not read that leaf here, so the claim that (L) holds "for whichever pair is innermost with no
  gate" is **not examined**. This leaf supplies only the geometry that makes the innermost pair
  well-defined and the width b0 a priori. Whether (L) really uses only the width and R is a join for
  the next leaf, B2.
- It does not say the nearest pair is the same at two different turns. The strategy needs exactly that
  not to matter. It does not follow from here that the margin core is one dichotomy. That is the
  strategy's claim and is not proved here.
- It does not say far turns exist. If R <= S for all time, nothing is claimed.
- b0 = mu_s / W is a crude width. It is a priori but may be much larger than the gate width b of
  note 107, so any later estimate that uses b0 in place of b may lose a mass factor. I did not check
  that note.
- The gap bound also holds for the nearest pair in the compact phase. It says nothing about which
  pair is nearest there. That is the compact-pair-change item of m2-frozen-reduces-to-M1 and is
  unchanged.

## Float runs

None.

## Sub-statements left

None inside this lemma. The open items are the three non-claims above: (L) with width b0, the
Reading C of R, and the use of the width b0 in the later margin.

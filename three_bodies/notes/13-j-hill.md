# 13. Hill stability as a part of J: what it keeps, and what it cannot

**The question.** Hill stability (Marchal and Saari 1975; Marchal and Bozis 1982) is the one wall
that energy and spin give: it keeps one pair of the three bodies from the third for ever. Leaf B of
[`the_end_state.totum.py`](../the_end_state.totum.py) wants a set J that the motion carries from turn to
turn. How much of J can Hill be, for the 195 starts, and where does it stop?

Program: [`j_hill.totum.py`](../j_hill.totum.py). Table: [`data/j_hill/table.csv`](../data/j_hill/table.csv)
(made by [`j_hill_map.py`](../j_hill_map.py)). Tags as in notes 7 to 12: **proved** (by the program),
**by hand** (my step in words), **textbook**, **float** (printing only), **not read**.

**Verdict.**

- Hill keeps a pair for **8** of the 195: the 7 of "one energy" and start 1320. Both the exact
  Euler test and an explicit circle certificate agree on the 8. For the other **187** the integrals are too
  weak: for 181, K = -2 E c^2 is below f of the equilateral triangle, so they forbid no shape at all.
- It is an **outer wall**, not J. It bounds the pair above and names the one far body. It gives no
  lower bound on the pair and no margin of the pair's energy. Those are what C asks.
- **A refuted ingredient, with a named witness:** "Hill stability, strengthened, gives C". Start 314 has
  a kept pair, and a long run found a hit (the hit is of that pair, as no other can hit). The exact
  start of `what_staying_rests_on.a_start_that_hill_holds_can_still_lose_its_third` has a kept pair
  and the third passes every size.

## 1. The criterion, exactly

With G = g, M the mass, P = m1 m2 + m1 m3 + m2 m3, and f = U^2 I for a shape (U the stored energy,
I = sum m_i m_j d_ij^2 / M). Sundman's inequality gives f >= K = -2 E c^2 at every time. This is proved in
`tree_who_can_leave`. f is the same for all sizes, so it is a function of the shape, which is a point
on a sphere with three holes (the pair collisions).

- The least of f is the equilateral triangle, g^2 P^3 / M. The critical points of f are the central
  shapes: two triangles and three Euler shapes (**textbook**; the count 2 - 3 = -1 is Morse).
- At an Euler shape with body i between, f is a saddle. Along the line it is a minimum, found at a root
  of Euler's quintic. `euler_polynomial` builds the quintic exactly (its sign is the slope of f),
  `euler_bounds` checks one sign change of its coefficients (Descartes: exactly one root, **Moulton**,
  read in part in Moeckel's lectures, note 19) and halves a bracket with exact signs to 2^-60. f falls and I grows in t, so the two ends
  enclose f. The checked value for equal masses is 25/2, and the triangle's is 9.
- The set f >= K has three pieces, round the three collisions, when K is above all three Euler values.
  In general pair (i, j) is cut off from the others if K is above the values at i and j (**textbook**,
  Morse theory; **not read**; Marchal and Saari say it for the fixed masses).

The test of `tree_who_can_leave` is weaker. Its number is f on the line with equal spacing, which is
at least the Euler value: 307.53 for the Euler shape of masses 1, 2, 3 (body 0 between) against 309.33.
For equal masses they are the same, 12.5. Its rough test is 4 times f of the triangle, 36 for equal masses.
On the 195 the rough test holds for **0** and the sharp one for 7. The exact Euler test holds for 8.
The one more is 1320, in "one energy, of any pair".

## 2. A certificate that needs no topology

`hill_circle`. Let rho be the distance of the third body from the middle of the pair, and r the pair's width,
at ratio s = r / rho. Then I = mu r^2 + mu' rho^2 does not depend on the angle. The stored energy is
a sum of terms 1 / d, with d^2 linear in the cosine x of the angle, so it is convex in x. So on the
circle r = s rho, the largest f is at x = 1 or x = -1: the three on a line. Both are fractions
(`circle_number`). If K is above that number and the start has r < s rho (an exact comparison), then
**r < s rho at every time**, until the pair collides: the ratio is continuous, and at the first time it
reached s we would have f < K (**by hand**).

K above a fraction is an exact test of a sum of three square roots (`spin_number_sign`, by
`the_tree._spare`). No float chooses which s: the table tries every n/512, and tests the s with the
least circle number, which is the easiest. The results for the 8:

| start | pair | s | K / circle number | the start's ratio | the pair is never wider than |
| --- | --- | --- | --- | --- | --- |
| 314 | 0,2 | 165/256 | 1.190 | 0.186 | 1.021 |
| 341 | 0,2 | 87/128 | 1.125 | 0.300 | 1.313 |
| 376 | 0,1 | 175/256 | 1.210 | 0.062 | 0.289 |
| 1102 | 1,2 | 335/512 | 1.300 | 0.262 | 1.585 |
| 1320 | 0,2 | 425/512 | 1.177 | 0.265 | 1.405 |
| 1544 | 0,1 | 353/512 | 1.146 | 0.290 | 1.538 |
| 1947 | 0,2 | 345/512 | 1.160 | 0.188 | 0.825 |
| 1987 | 0,1 | 365/512 | 1.248 | 0.151 | 0.555 |

The ratios are floats made to print. The pair is (0,1) for three starts, (0,2) for four, (1,2) for one.
The masses were drawn at random and not sorted, so this says nothing about heavy or light pairs.

## 3. What a kept pair gives, and what is left of J

**Given, and proved** (`a_pair_within_s_of_the_far_body_is_at_most_Gamma_over_w`). With the pair
within s of the far body, the third is at least (1 - a s) rho from body i and (1 - b s) rho from j
(the triangle; a and b the shares of the pair). T >= 0 gives U >= w = -E. So

    w r <= Gamma = g (m_i m_j + s m_k m_i / (1 - a s) + s m_k m_j / (1 - b s)).

**The pair is never wider than Gamma / w, for ever.** That is the "upper bound on the pair's size".

**Only the third can be far**
(`a_pair_within_s_of_the_far_body_is_never_the_far_one_itself`). If 8 (1 - a s) > s and
8 (1 - b s) > s, neither body of the pair can be 8 times as far from the other two as they are
from each other. That holds on all 8. So "the far body is the same on every trip" is a theorem
there, and the reduction of `the_end_state` needs one pair's margin at the turns of one body.

**Not given:**

1. *A lower bound on the pair.* The collision of the pair is a point of the region. 314 has a kept pair
   and a hit.
2. *A margin e of the pair's energy at the turns.* The margin is E_pair - E >= e. Hill keeps the pair
   tight relative to the third, and a pair that is tight is deeply bound: it holds more of the energy,
   and the third has less to hold it with. **Hill and staying push on opposite sides of the pair's
   energy.** C needs the pair to be no deeper than -E + e, and Hill allows any depth.
3. *B.* The set J_H = {the shape has pair < s rho} is carried by the motion, for ever, and so B holds for it.
   But J_H contains states where the third leaves, so J has to be a proper subset of J_H. The
   remaining B is for a subset with the margin in it.
4. *Smallness.* The circle that holds is at s of 0.64 to 0.83. The nested pair in the theorems of
   Fejoz (note 9) needs a ratio of 0.06 or less. A wall at 0.6 does not give that road anything.

**What B reduces to for the 8.** With a kept pair p and far body k, STAY is: there is e > 0 with
E_pair(p) >= E + e at each turn of k beyond S1. This is the "one energy" claim, and it was for 7.
Now it holds for 8, with the far body fixed by a proved reduction and not by the closest pair of
the start. Nothing in it is new for B.

## 4. The 187 with no kept pair

K is a number of E c^2, and it is too small:

- For 181, K is below f of the triangle, so Hill forbids no shape at all.
- The 187 need K larger by a factor of 1.012 to 1918 (the median is 2.75): the Euler value of the two
  bodies of the best pair, over K. 13 are within 20%, 58 within a factor of 2.
- Four have **one** Euler value below K (101, 551, 1059, 1561). That does not cut a pair off: the
  three pieces are joined through the others. The weaker fact is that the Euler shape with that body between is
  forbidden for the shapes near it (a window of the line, with a ratio d_ij / d_ik that the numbers
  of the table give). I did not follow this to a use.
- 14 starts have K above the triangle: only for these is any shape forbidden. They are the 8, the 4
  above, and two more. For the 6 that are not kept the forbidden part is small: I did not map it.

**A pair that is Hill-stable for part of the energy** (the task's idea): no. K grows with -E and with
c^2. The kept sets of 187 would need a different E at the same c. That is a statement about other starts.

## 5. What a J could now include, and what is closed

- Include, as the outer wall: J subset of J_H, with s and the pair named. It is proved invariant and
  has an exact A (the start is inside). It fixes the far body and bounds the pair above.
- Do not expect from it: a bound of the pair from below, a margin, or smallness.
- A refuted candidate: "the Hill wall alone is J". Witness: 314 (hit) and the start of
  `a_start_that_hill_holds_can_still_lose_its_third` (the third leaves).

**Not done.** I did not follow 314's hit to see that it is the pair's. I did not re-run the exact
start of `what_staying_rests_on` (3 minutes). The Morse step for the Euler test is from memory and
not read. The 6 starts above the triangle that are not kept are not studied further.

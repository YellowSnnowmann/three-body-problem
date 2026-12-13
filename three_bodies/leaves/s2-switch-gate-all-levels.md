# S2 switch gate on all 195 levels

Lemma `s2-switch-gate-all-levels`, serving node S2 of `LEAF_B.md` (transfer case, M2).
Code: `s2-switch-gate-all-levels.chem.py` (run `uv run chemlean <file>`; one named sorry).

## Joins by reading and sources

- Joins by reading (no program checks them): the derivation of condition (1), of eta and of G0
  in sections 1 and 2 of note 107, and the claim that the printed energy bound is a valid
  bound for W. Also that `data/what_staying_needs.csv` lists the 195 residual starts and that
  `any_start_map.draw("litmas", n)` is the exact row of start n.
- `notes/107-b-handover-gate.md`: read in full.
- `three_bodies/b_handover_gate.py`: read (the whole `gate` function). `.chem.py` of the same
  name: read its four polynomial theorems. `tests/test_b_handover_gate.py`: first 60 lines read.
- `LEAF_B.md`: read the node table. No outside paper is used or quoted.
- The 195 starts are in `data/what_staying_needs.csv` (not `any_start_map.py`, which only
  draws starts). The task text said the full sweep might be missing. It was, and this is it.

## The statement, made precise

Fix a start (masses, positions, velocities), a middle body i, and h >= 1. Write
with A = m_j m_k, B = m_i (m_j + m_k), M the total mass, as in note 107:

    f(y) = (A/y + B)^2 (A y^2 + B h^2),     K = 2 W M L^2.

A **gate for (i, h)** is a rational t in (0,1) with f(t) < K, f(1+h) < K and eta(t) > 0,
where eta(t) = 1 - (A+B)^2 C(t)/K. This is exactly what `b_handover_gate.gate` returns.
Only then does note 107 give: in the band, E_jk < -eta W < 0.

The task asks for a grid of t. A grid cannot show that **no** t works. So the claim is
sharpened to a decision over all real t in (0,1), by this reduction.

## Reduction (hand step, plus polynomial identity checked by chemlean)

1. f(y) = g(y)/y^2 with g = (A+By)^2 (A y^2 + B h^2). The identity
   y g' - 2 g = 2AB(A+By)(y^3 - h^2) is checked in chemlean (also in note 107's chem file).
   So f' = (y g' - 2 g)/y^3 has the sign of y^3 - h^2. For 0 < y < 1 <= h that is negative.
   So **f is strictly decreasing on (0,1]** and f(y) -> infinity as y -> 0.
   (The step from the identity to the sign of f' is by hand. Hand join H1.)
2. The test at y = 1+h does not depend on t. If f(1+h) >= K, no t gives a gate.
3. Given f(1+h) < K: f(t) < K for some t in (0,1) iff f(1) < K (f decreasing, continuous).
   Then the set {t : f(t) < K} is an interval (t*, 1) with f(t*) = K.
4. C(z) = B h^2 + n(Mz - m_i z^2) has C' = n(M - 2 m_i z) >= 0 for z <= M/(2 m_i). With
   z = min(t, M/(2 m_i)) the value C is nondecreasing in t. So eta is nonincreasing in t.
   **The best t is the smallest allowed, t -> t***. The maximum is a supremum, not attained.
5. A gate exists iff eta(t*) > 0. Exact test: bracket t* by fractions lo < t* < hi with
   f(lo) > K and f(hi) < K, 50 bisections. Then eta(hi) > 0 proves a gate at t = hi, and
   eta(lo) <= 0 proves none. The code reports both. Neither "unresolved" nor
   "no-energy" occurs.

A no-gate verdict is relative to this rounded-down W: the true W is at least as large, so
the true K is at least as large. The nearest miss has margin 0.986, far above the rounding
width, but this is a check by size and not a proof. (Hand join H3.)

W is `-energy(rows).hi`, the same rounded-outward value that `gate` uses. K is exact given it.
All arithmetic is `Fraction`. No float enters any decision. Floats appear only to print.

## Result (exact, both h = 1 and h = 1.002 = 501/500)

Checked for all 195 starts, 3 middle bodies, 2 values of h (1170 cases).

(a) **Where the gate holds.** Exactly 12 levels have a gate for some middle body, and the
set is the same at h = 1 and h = 1.002. 26 (level, middle) pairs, again the same at both h.

| level | middle bodies with a gate |
| --- | --- |
| 101 | 1 |
| 314 | 0, 1, 2 |
| 341 | 0, 1, 2 |
| 376 | 0, 1, 2 |
| 551 | 2 |
| 1059 | 0 |
| 1102 | 0, 1, 2 |
| 1320 | 0 |
| 1544 | 0, 1, 2 |
| 1561 | 1 |
| 1947 | 0, 1, 2 |
| 1987 | 0, 1, 2 |

The four levels of note 107 (101, 551, 1059, 1561) are in the list, with the same middle
bodies. Eight new levels have a gate: 314, 341, 376, 1102, 1320, 1544, 1947, 1987.

(b) **Best t and eta.** Supremum of eta at t -> t*, rounded, at h = 1 then h = 1.002
(the exact fractions are in the run; eta(hi) is a proven lower bound, within 1e-12 of eta(lo)):

| level, middle | t* (about) | eta sup, h=1 | eta sup, h=1.002 |
| --- | --- | --- | --- |
| 101, 1 | 0.389 / 0.398 | 0.0728 | 0.0687 |
| 551, 2 | 0.413 / 0.420 | 0.0945 | 0.0906 |
| 1059, 0 | 0.160 / 0.176 | 0.0117 | 0.0059 |
| 1561, 1 | 0.335 / 0.351 | 0.0353 | 0.0308 |
| 1320, 0 | 0.030 / 0.031 | 0.188 | 0.185 |
| 314, 0 / 1 / 2 | 0.446 / 0.345 / 0.144 | 0.603 / 0.314 / 0.269 | 0.602 / 0.311 / 0.266 |
| 341, 0 / 1 / 2 | 0.454 / 0.454 / 0.295 | 0.482 / 0.482 / 0.373 | 0.480 / 0.480 / 0.371 |
| 376, 0 / 1 / 2 | 0.403 / 0.309 / 0.418 | 0.513 / 0.448 / 0.535 | 0.511 / 0.446 / 0.533 |
| 1102, 0 / 1 / 2 | 0.352 / 0.425 / 0.153 | 0.452 / 0.627 / 0.385 | 0.450 / 0.626 / 0.383 |
| 1544, 0 / 1 / 2 | 0.491 / 0.195 / 0.461 | 0.507 / 0.309 / 0.422 | 0.505 / 0.306 / 0.420 |
| 1947, 0 / 1 / 2 | 0.465 / 0.441 / 0.233 | 0.520 / 0.465 / 0.358 | 0.518 / 0.463 / 0.355 |
| 1987, 0 / 1 / 2 | 0.368 / 0.333 / 0.418 | 0.493 / 0.471 / 0.555 | 0.491 / 0.469 / 0.553 |

These agree with note 107's rounded eta for the four sampled levels (it states eta greater
than 0.07, 0.09, 0.01, 0.03 at h = 1). A grid of t = k/100 picked the same values to 3
places, and the chem file checks `gate` against the exact decision at every t = k/20.
The old note takes t slightly above t*, so its eta is a little below the supremum.
The gate at h = 1.002 is weaker than at h = 1 in every case (f increases with h).

(c) **Levels with no gate for any t.** 183 of 195. For each, every middle body fails
f(1+h) < K at both h, so condition (1) fails for every t in (0,1), not just on a grid.
The closest misses (best margin K/f(1+h) over the middle bodies, h = 1):

| level | margin |
| --- | --- |
| 1126 | 0.989 |
| 71 | 0.987 |
| 1743 | 0.986 |
| 460 | 0.959 |

Levels 71 and 1743 pass the small-y test f(1) < K but fail at y = 2. Level 1126 is
within 1.1 percent at y = 2 but also fails f(1) < K (K/f(1) = 0.9948), as does 460
(0.966). Their y = 2 test fails too, so no level fails on f(1) alone. No level fails only because of eta, nor only f(1) < K: every
failure is the large-y test y = 1+h. The large-y test is where (1) is lost.

The test at y = 1+h is the triangle-inequality worst case (the third pair can be as large
as the sum of the two). So it measures how little shape information the bound uses, not
a physical obstruction. A sharper shape bound at large y might recover some levels. That is
a new argument, not in note 107.

## What this means for S2's transfer case

- On the 12 levels the hand argument (note 107, sections 1-2) applies as written: a switch
  of the nearest pair in the band requires E_jk < -eta W < 0 at that instant. The gap bound G0
  of section 2 is not recomputed here.
- On the other 183 levels, note 107 gives nothing for the transfer case. The transfer node
  there is wholly open under this method.
- Even on the 12 levels the gate does not close S2's transfer. Note 107 section 2 says the
  negativity of E_jk is instantaneous and may fail after leaving the band, and section 3 leaves
  repeated band passages open. The chem file states this as the named sorry
  `the_gate_does_not_control_a_transfer_beyond_the_band`. It stands for: carry the margin
  across a change of nearest binary with the new Jacobi variables (node M2 of `LEAF_B.md`).

## Hand joins (not checked by any program)

- H1: sign of f' from the checked identity, and the monotonicity of C in z (elementary).
- H2: everything in note 107 sections 1-2 (that (1), eta > 0 imply E_jk < -eta W in the band).
- H3: that `-energy(rows).hi` bounds W from below, that `draw("litmas", n)` is the intended
  start, and that the 195 list is the right set of residual levels.
- H4: the bisection (50 steps) only brackets t*. The brackets are checked by exact `f` values
  in the code. No separate proof of the final decision is needed beyond those evaluations.

## Status

**Proved-conditional** on H2 (note 107 as read) for the decision table, which is exact and
rests on no float. The one named sorry is the transfer step beyond the band, which is
outside this lemma's computation but is what S2 needs. Not run: full tests and ruff
(deferred as told).

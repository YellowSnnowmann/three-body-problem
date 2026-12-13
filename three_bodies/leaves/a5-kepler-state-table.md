# a5: the Kepler state table at t = 0

Serves node A of `LEAF_B.md`. Kind: computation.

**Status: proved-conditional (adversarial check: one gap, see 6a).** Every formula is derived and the exact identities are checked in
`a5-kepler-state-table.chem.py` (6 theorems, 1 named sorry). It rests on the hand joins J1 to J4
and on lemmas a1/a2/a4. It does not say what the certificates S, R, M, P read: I did not read their
definitions in full, so the table lists the scalars named in the task, plus a few that they need.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `three_bodies/what_could_be_kept_map.py`, `energy`, `_state`, `_row` (field names `pair energy`, `spin2`, `u`, `v`, `lean`, `R`, `r`) | read for those functions |
| `three_bodies/leaves/a2-radical-sign-sound.md`, `b_radical_sign.py` | read (a2 is stated there, with its own hand join a1) |
| `three_bodies/leaves/a4-sign-tower.chem.py` | read the first 200 lines; its general correctness is a named sorry there |
| `LEAF_B.md` (nodes S1, S2, P2, A) | read |
| `notes/16-b-radial-graph.md` | first 40 lines only. The critical speed v* is not used beyond its name. |
| `the_end_state.chem.py`, `negative_energy_tree.chem.py`, `b_anypair.chem.py`, `notes/89-b-binary-clock.md` | **not read** for this leaf. Nothing here rests on them. |
| lemma a3 of LEAF_B | **correction by the adversarial check:** `a3-multiquad-reduction.md` exists in this worktree. It treats polynomials in inverse pair distances as elements of a multiquadratic field K. This table's E, E_in, u, e^2, a are of that kind; I did not re-check them against a3's exact statement. The earlier reading "a3 = linear sums of roots (a2)" was a guess. |

Joins no program checks:

* **J1.** Centre-frame kinetic energy is the sum over pairs of m_a m_b |v_a - v_b|^2 / (2M). The repo
  uses this in `energy`. The chem file checks it equals (n/2)|u|^2 + (f/2)|V|^2 exactly.
* **J2.** Kepler facts: energy per reduced mass eps = |u|^2/2 - K/r, apsides satisfy the radial
  equation, and e is the length of the Laplace-Runge-Lenz vector. Textbook, not looked up.
* **J3.** The chemlean checks use random rational samples, not all inputs. The proofs for all inputs
  are the short algebra below. The sample is a check of my algebra, not a proof.
* **J4.** The sign procedures themselves (a1, a2, a4).

## 0. Two faults in the statement as given

1. "Total energy E" must be the **centre-of-mass** energy. The input velocities need not sum to
   zero momentum. E in a moving frame differs by (M/2)|V_cm|^2, with a different sign in general.
   The repo's `energy` uses the centre frame. I do the same.
2. "R-dot in Q(|R|)" has no meaning at R = 0 (far body at the inner centre of mass). Then
   Rdot is undefined. This is flagged below; the other fields are still defined.

Also: `u` in the repo is the normalised (E_in - E)/(-E). Both are given in section 4.

## 1. Setup, for one choice of far body k, inner pair {i, j}

All inputs are rational: masses m, G, d, positions x, velocities v in Q^3 (3 dimensions, nothing
planar is used). Write

    Mp = m_i + m_j,  M = Mp + m_k,  n = m_i m_j / Mp,  f = m_k Mp / M   (rational)
    al = m_j / Mp,   be = m_i / Mp,  K = G Mp                           (rational)
    q = x_j - x_i,   u = v_j - v_i                                      (rational vectors)
    Y = x_k - (m_i x_i + m_j x_j)/Mp,  V = v_k - (m_i v_i + m_j v_j)/Mp (rational vectors)

Then x_k - x_i = Y + al q and x_k - x_j = Y - be q. Swapping i and j sends q to -q and u to -u:
every square and every dot product of q with u below is unchanged. So the labelling of the pair is
immaterial. The three choices of k permute the three gaps.

## 2. The rational block (field Q, exact, no radicals)

Each is a polynomial of degree at most 4 in the rational input.

| Scalar | Formula | Field |
| --- | --- | --- |
| r_ij^2, r_ik^2, r_jk^2 | q.q, (Y+al q).(Y+al q), (Y-be q).(Y-be q) | Q |
| floor tests | r_ab^2 >= d^2, for all three pairs (d > 0, so same as r_ab >= d) | Q, decided |
| rho, R, V, u dot products | q.q, q.u, u.u, Y.Y, Y.V, V.V, q.Y, q.V, u.Y, u.V | Q |
| h2 = \|q x u\|^2 | (q.q)(u.u) - (q.u)^2 | Q |
| L_in^2 | n^2 h2 | Q |
| L (total, centre frame) | n (q x u) + f (Y x V), a rational vector; \|L\|^2 = L.L | Q |
| outer spin h_out^2 = \|Y x V\|^2 | (Y.Y)(V.V) - (Y.V)^2 | Q |
| Rdot^2 | (Y.V)^2 / (Y.Y), if Y.Y > 0 | Q |
| sign of Rdot | sign(Y.V), if Y.Y > 0 | Q, decided |
| T (kinetic, centre frame) | (n/2) u.u + (f/2) V.V | Q |

The identity L = n q x u + f Y x V is the angular momentum of the three bodies about their centre
of mass: it follows from x_a - x_c in terms of (q, Y) by bilinearity (cross terms cancel because
the inner centre of mass is the weighted mean). Checked exactly in theorem 1, for all three labellings.
**Nothing in this block is transcendental, or even irrational.** The floor test at t = 0 is therefore
exact with no radicals. This holds for all three gaps, not only r_ij.

## 3. Rdot and the outer motion

Rdot = (Y.V)/|Y| with |Y| = sqrt(Y.Y). It lies in Q(|Y|) and equals (Y.V) sqrt(Y.Y) / (Y.Y),
so it is a rational multiple of sqrt(Y.Y). Its sign is the sign of Y.V, a rational number.
Therefore the test "Rdot >= 0" or "Rdot > 0" needs **no radical**. A comparison "Rdot^2 <= c/R"
(the unresolved-ascent test of note 16, units K = 1) reads (Y.V)^2/(Y.Y) - c/sqrt(Y.Y) <= 0: a
linear sum of two radicals (1 and sqrt(Y.Y)), covered by a2. If Y.Y = 0, Rdot is undefined and
all of S, R, M, P must treat the start as "no far body": flagged, not decided here.
The outer energy f Rdot^2/2 + h_out^2 f/(2 Y.Y) - G m_k Mp / R is in Q + Q sqrt(Y.Y).

## 4. The energy block (depth 1 to 3, all linear in the inverse distances)

Let r = sqrt(r_ij^2), r_ik, r_jk likewise, and 1/r = r / r^2 (so 1/r is a rational multiple of r).

    E_in = (n/2) u.u - G m_i m_j / r                   in Q(r), linear: 1, r
    E    = T - G m_i m_j/r - G m_k m_i/r_ik - G m_k m_j/r_jk
                                                       linear in 1, r, r_ik, r_jk   (a2)
    u    = E_in - E = -(f/2) V.V + G m_k (m_i/r_ik + m_j/r_jk)

**The inner distance r drops out of u.** So u lies in Q + Q r_ik + Q r_jk (a2). Theorem 2 checks this
identity exactly (zero of a radical sum, via `radical_sign`), on 40 samples times three labellings.
The proof is the line: E_in cancels the inner terms of E.

E is the same number for all three labellings. E_in and u change with k.

The repo's normalised fields: with w = -E > 0,

    u_norm = (E_in - E)/w,     star2 = n (G m_i m_j)^2 / (2 w),
    v_norm = L_in^2 / star2 - 1 = 2 w L_in^2 / (n (G m_i m_j)^2) - 1.

These live in the multiquadratic field F = Q(r, r_ik, r_jk), degree at most 8. Division by w is a
field inverse and needs w != 0. The E < 0 branch means w > 0, decided by a2. v_norm is linear in w,
hence in the radicals. u_norm needs no inverse for any test: its sign is the sign of u (a2) since
w > 0, and "u_norm >= c" is "u - c w >= 0", a linear radical sum (a2). So the whole of section 4 is
a2-class. Only the value of u_norm as a number would be a quotient (a4-class).

## 5. The Kepler block (Q(r), then depth 2)

Per unit reduced mass: eps = E_in / n = u.u/2 - K/r. This is in Q(r) = Q + Q r. Bound pair iff
eps < 0, decided by a2 (sign of u.u/2 - K/r; equivalently r u.u < 2K by squaring: rational test
(u.u)^2 s < 4K^2 when both sides positive; the program uses radical_sign anyway).

**Eccentricity.** e_vec = (u x h)/K - q/r with h = q x u. Then u is orthogonal to h, and
(u x h).q = h.(q x u)... so

    e^2 = (u.u) h2 / K^2 - 2 h2 / (K r) + 1 = 1 + h2 (u.u - 2K/r)/K^2 = 1 + 2 eps h2 / K^2.

Here (u x h).q = h.(q x u) = h2 and |u x h|^2 = (u.u) h2. So **e^2 is in Q(r)**, linear in 1 and r.
Theorem 3 checks, exactly in the field Q(r) with a dedicated arithmetic, that |u x h / K - q/r|^2
equals the formula, on 60 samples times three labellings. e^2 >= 0 is automatic (a squared norm).
For a bound pair also e^2 < 1 iff eps h2 < 0, i.e. iff eps < 0 and h2 > 0 (h2 = 0 gives e = 1,
a degenerate "collision orbit", flagged).

**Semi-major axis.** a = -K/(2 eps) = K r / (2 K - r u.u) (bound case). In Q(r), by a field inverse:
the conjugate of c1 + c2 r is c1 - c2 r, so 1/(c1 + c2 r) = (c1 - c2 r)/(c1^2 - c2^2 s), with the
denominator nonzero iff eps != 0. Exact. Depth 1.

**Apsides.** The turning radii rho solve 2 eps rho^2 + 2 K rho - h2 = 0 (at a turn Rdot_inner = 0, so
eps = h2/(2 rho^2) - K/rho). Discriminant = 4 K^2 + 8 eps h2 = 4 K^2 e^2. So

    periapse = a (1 - e),    apoapse = a (1 + e),    e = sqrt(e^2),   e^2 in Q(r).

Both are elements of Q(r)(sqrt(e^2)): **depth 2**, one nested root over Q(r), covered by a4. The
sqrt is legal because e^2 >= 0. The tower is Q, Q(r), Q(r)(e). If e^2 is zero, e = 0 and the
tower collapses; a4's sqrt handles zero (returns the constant).

## 6. The depth-2 floor test needs only depth 1

The certificates ask "periapse >= d". Write q(rho) = 2 eps rho^2 + 2 K rho - h2, with eps < 0.
q is a concave parabola with roots rho_- <= rho_+ (periapse and apoapse), vertex at a = -K/(2 eps)
which is their midpoint. **Claim:** for eps < 0,

    periapse >= d   iff   d <= a  and  q(d) <= 0.

*Proof.* (=>) If rho_- >= d, then d <= rho_- <= a. And q is increasing on (-inf, a], so q(d) <= q(rho_-) = 0.
(<=) If d <= a and q(d) <= 0, then since q is increasing on (-inf, a] and q(rho_-) = 0 with rho_- <= a,
q(d) <= q(rho_-) forces d <= rho_-. The case d = a means rho_- >= a, so rho_- = a = rho_+ and the
claim holds as q(a) <= 0. QED. (The strictness variant is the same with "<" throughout.)

Both d <= a and q(d) <= 0 are sign tests on elements of Q(r) (a is Q(r); q(d) = 2 d^2 eps + 2 K d - h2
is Q(r)). So **a linear radical sum (a2) decides "periapse >= d"**. The same for "apoapse <= D":
D >= a and q(D) <= 0. Theorem 4 checks the equivalence against 80-digit decimals on the random
bound pairs (more than 100 cases): evidence, not proof. The proof is the paragraph above.

## 6a. Gap found by the adversarial check: eps >= 0

Section 6 treats only eps < 0 (bound inner pair). For eps >= 0 the periapse is the positive
root of q, so (q convex, q(0) = -h2 <= 0) for d > 0: periapse >= d iff q(d) <= 0 (eps > 0 and
h2 > 0; the same sign test in Q(r)). For eps = 0, q is linear and periapse = h2/(2K), so the test
is d <= h2/(2K), rational in Q(r)-free terms. These are hand statements, not checked in the chem
file, and the unbound apsides (no apoapse; a < 0) are not in the checked theorems. Whether the
certificates read unbound periapse is not known, since S, R, M, P were not read.

## 7. The complete table

Field codes: Q rational; L1 = linear sum of square roots (a2); T2 = depth-2 tower (a4).

| Scalar | Exact formula | Field | Decision |
| --- | --- | --- | --- |
| r_ab^2, all three pairs | section 2 | Q | exact |
| floor r_ab^2 >= d^2 | rational compare | Q | exact |
| Jacobi dot products | section 2 | Q | exact |
| L_in^2, \|L\|^2, h_out^2 | section 2 | Q | exact |
| sign Rdot | sign(Y.V), needs Y.Y > 0 | Q | exact |
| Rdot value | (Y.V) sqrt(Y.Y)/(Y.Y) | Q(\|Y\|) | L1 |
| E_in | (n/2)u.u - G m_i m_j/r | Q + Q r | L1 |
| E | T - sum G m m / r_ab | Q + Q r + Q r_ik + Q r_jk | L1 |
| u = E_in - E | -(f/2)V.V + G m_k(m_i/r_ik + m_j/r_jk) | Q + Q r_ik + Q r_jk | L1 |
| u_norm, v_norm | section 4 | F (deg <= 8) | sign by L1 on u, w; compare as linear |
| e^2 | 1 + 2 eps h2 / K^2 | Q(r) | L1 |
| a | -K/(2 eps) | Q(r) | L1 (after one field inverse) |
| e | sqrt(e^2) | Q(r)(sqrt e^2) | T2 |
| periapse, apoapse | a(1 - e), a(1 + e) | depth 2 | T2; floor test by section 6 in L1 |

No transcendental quantity appears at t = 0 for any of these. The only items that do need more than
the table are **flagged**:

1. **The critical speed v\* of note 16 (P2).** It is defined as a limit of motion; no closed form is
   given and I did not show it algebraic. The table gives Rdot exactly, and the test
   "Rdot = v\*" would need v\* to be an exact number: that is a named sorry in the chem file.
2. **Y = 0** (Rdot undefined) and **h2 = 0** (e = 1, collision orbit) and **eps = 0** (a undefined).
   These are exact rational/L1 tests, so they are decided, but each yields "no value", not a number.
3. **The condition "R >= 8 r" or "R large"** of `at_a_turn_the_pair_keeps_back` involves R = sqrt(Y.Y)
   and r = sqrt(r_ij^2): the comparison R >= 8 r is the rational test Y.Y >= 64 s. Exact.
   (I did not read that hypothesis in its source; it is quoted in `m2-turn-margin-formula.md`.)

## 8. What this proves, and what it does not

**Proved (hand, with exact checks):** each scalar of the task is an explicit element of Q, a depth-1
field Q(r) or Q(|Y|), a linear radical sum, or a depth-2 tower, with the stated formula, for all
three labellings in 3 dimensions with rational masses. The decision of any of the listed tests is a
finite sequence of calls to the sign procedure of a2 or a4. In particular, the floor test at t = 0
and the sign of Rdot are rational, the inner distance drops out of u, and "periapse >= d" is a
depth-1 test.

**Conditional on:** J1 to J4: the Kepler facts (textbook), and the soundness of a2 (lemma a1) and of
a4 (named sorry in its file). a3 exists (`a3-multiquad-reduction.md`) but was not read for this leaf; its fit with the table is unchecked.

**Not shown:** that the list is the complete reading of S, R, M, P. I did not read their
definitions in full. If a certificate reads a further scalar, it must be added and put in a field by
the same method. The table in section 7 is closed under the operations used here (sums, products,
quotients in a field, one nested root of a proven non-negative element).

## 9. Run

    uv run chemlean three_bodies/leaves/a5-kepler-state-table.chem.py
    uv run chemlean --sorries three_bodies/leaves/a5-kepler-state-table.chem.py

The first reports 6 theorems, resting 1 on sorry (the critical speed). The program uses seeded random
rational data, so it is repeatable.

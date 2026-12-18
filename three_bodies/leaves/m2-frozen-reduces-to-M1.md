# m2-frozen-reduces-to-M1: after the gate freezes the pair

Serves node M2 of `LEAF_B.md`. Kind: reduction.

**Status: reduced, with one half refuted.** The task asked which holds when d > G0 and
2Wd <= m_i m_j (Case II): the diameter bound of note 107 section 4, or the problem M1 for one pair.

- The diameter bound **fails** on Case II. Section 5 gives an exact rational start in Case II that
  is safe for all time while the far body k leaves at positive speed. The numbers are checked
  exactly in totum. The analysis is a full hand proof (a bootstrap), the sorry
  `the_bootstrap_for_the_escaping_start`.
- So no inequality H_R0 > 0, from any data, can give a diameter bound on all of Case II.
  This settles what the previous attempt only argued about the method.
- What is left of Case II is exactly M1 for one fixed pair, **for orbits in which k does not
  escape**. Escapes belong to the nodes F2 (positive speed) and P (zero speed) of `LEAF_B.md`.
  This is the sorry `m1_fixed_pair_diameter`.
- M2 is vacuous in the frozen case once the section is at least max(S1, 3b) (section 3). A compact
  moment when jk is nearest falls under S2 and the re-entry step of M1, not under M2.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `three_bodies/notes/107-b-handover-gate.md`, sections 1 to 5 | read in full |
| `three_bodies/notes/92-b-return-graph.md`, concavity estimate | quoted through note 107 only; nothing here rests on it beyond that quote |
| `LEAF_B.md`, whole file including the H tree | read |
| `three_bodies/the_end_state.totum.py`, lines 15 to 40 (S1, trips, turns) | read |
| `three_bodies/leaves/m2-gate-exact-decision.totum.py` | read in part (the formulas of G0) |
| notes 183, 184 | not read, not touched (subtree H) |

No outside paper is used.

Joins that no program checks:

1. Note 107 section 4: the gate freezes the order, r_ij <= b, and 2Wd > m_i m_j gives a
   diameter bound. The narrower sorry of `note_107_gate_and_concavity`. Its sections 1 and 2 (the
   gate, l <= G0, the binding bound) are shown since 2026-12-17 by
   [m2-note-107-gate](m2-note-107-gate.totum.py) for every state; read are its joins J1, J2 and
   J3.
2. The Jacobi equations, the tide bound, the rates of the pair energy and angular momentum, ODE
   continuation, and the continuity argument of section 5. Written out below, by hand. Sorry
   `the_bootstrap_for_the_escaping_start`. Every number it needs is checked exactly.
3. Section 3: that trips beyond a section of size max(S1, 3b) all have inner pair {i,j}, and that
   the statement of `the_end_state` stays true with a larger section. By reading.

Checked by totum (exact): the mass condition L1, the Kepler radial identity, the two tide
antiderivatives, the far body inequality, all gate and Case II numbers of the start, and all
bootstrap numbers. The printed decimals are for reading only.

## 1. Notation

As in note 107. Body i is the middle body, j its nearer neighbour, k the other.

    a = m_i m_j,   A = m_j m_k,   B = m_i (m_j + m_k),   M = m_i + m_j + m_k,
    W = magnitude of the (negative) energy,   L = angular momentum,   K = 2 W M L^2,
    D = B + A t^2 (h = 1),   G0 = A / (W (1 - B^2 D / K)),   d = the gap floor.

The gate is (1) of note 107 at y = t and y = 2, with h = 1, together with d > G0. Then (note 107
section 4) the order of r_ij and r_ik never changes on a safe prefix, and r_ij <= b = B/(W - A/d).

Case I is 2Wd > a. Case II is 2Wd <= a. Note 107 section 4 settles Case I.

## 2. Case II needs a heavy middle body (L1, totum)

If d > G0 and 2Wd <= a, then m_i > 2 m_k.

*Proof.* 1 - B^2 D/K lies in (0, 1), so G0 > A/W and d W > A = m_j m_k. With 2Wd <= m_i m_j this
gives 2 m_j m_k < m_i m_j. Divide by m_j > 0. QED.

So whenever m_i <= 2 m_k, a frozen input is in Case I and has a diameter bound.

## 3. In the frozen case M2 is vacuous

**F2 (totum, plus a triangle inequality).** If r_ij <= b and k is at R > 2b from the centre of
i and j, then r_ik and r_jk are at least R - b > b >= r_ij. So {i,j} is the nearest pair.

**Trips (by reading).** `the_end_state` counts trips beyond a size S1, with one far body on each
trip and a turn at the end. Take the section at S = max(S1, 3b). At size above 3b the largest gap
is above 3b, so it is r_ik or r_jk, since r_ij <= b. Then R >= (largest gap) - r_ij > 2b, and by
F2 the nearest pair is {i,j}, and k is the far body. So on every trip the inner pair is {i,j}.
M2 asks for a change of the inner pair between trips. There is none.

**Compact changes.** The gate for the middle body i says r_ij < r_ik. It does not stop jk from being
the nearest pair. But r_jk < r_ij <= b gives R <= r_jk + r_ij <= 2b. So such a moment is compact.
It lies between a re-entry and the next launch. In `LEAF_B.md` that span belongs to S2 (gaps in
compact encounters) and to the re-entry step of M1. It is not a change of inner pair between trips.
This answers the earlier open item `compact-pair-change`: it is not an M2 matter. It is still a
real part of S2 and M1, and is not solved here.

The one caveat is the join "a larger section is allowed". The proof in `the_end_state` uses only
that S1 is large enough, by its docstring. I did not re-read the proof of
`a_far_body_goes_out_or_turns_back` for this.

## 4. Case II: what the question really is

In Case II the pair axis a/(2W) is at least d. So the energy allows k to leave for ever while
{i,j} stays a safe binary at energy below -W. In Case I it does not: a pair with Kepler energy
at most -W has semi-major axis below d. That is why the concavity estimate works in Case I and
cannot work in Case II. Section 5 makes this a theorem: Case II contains a real escape.

So the correct statement of the remaining leaf is:

> **m1_fixed_pair_diameter.** Let d > G0 and 2Wd <= m_i m_j. Suppose the orbit has no final
> departure of k (no escape at positive or zero speed). Then there is a common margin at every
> turn beyond max(S1, 3b), for the fixed pair {i,j} and far body k, width <= b, floor d.

This is M1 for one fixed pair. The escaping orbits are not in B at all. They are decided by F2
(positive speed) or must be recognized by P (zero speed).

Whether Case II lies inside the band of H is not shown. I did not read notes 183 and 184. The start
of section 5 is a hierarchical triple with a nearly circular inner pair and positive spin, so some
Case II inputs are of the kind H studies. That is a remark, not a claim.

## 5. An exact Case II start that escapes

### The start

G = 1, d = 1/1000, m_i = m_j = 1, m_k = 1/100. Jacobi coordinates

    q = x_j - x_i,         Q = x_k - (m_i x_i + m_j x_j)/(m_i + m_j),
    q(0) = (3/1000, 0, 0), q'(0) = (0, 26, 0),
    Q(0) = (1, 0, 0),      Q'(0) = (3, 1, 0),

with the centre of mass at rest at the origin. The start is collinear, so every gap is rational:
r_ij = 3/1000, r_ik = 2003/2000, r_jk = 1997/2000. Write mu = m_i + m_j = 2, n1 = 1/2,
f1 = mu m_k / M = 2/201.

### It is in the frozen Case II (totum, exact)

`the_start_is_in_the_frozen_case_two` checks, in exact fractions, with t = 1/2:

- W > 0 (W is about 164.30);
- K > (A/y + B)^2 (A y^2 + B) at y = 1/2 and at y = 2 (K is about 1.583, the right sides about
  1.074 and 1.082);
- B^2 D < K and d > G0 (G0 is about 0.000175);
- 2Wd <= m_i m_j (2Wd is about 0.329);
- r_ij < r_ik and r_ij < r_jk, and m_i > 2 m_k.

The pair alone cannot pass the gate here. A circular pair with m_k small gives K close to
(m_i m_j)^3, which is about the right side. The outer spin, f1 R v_t = 2/201, makes the margin.

### The claim

For all t >= 0 the motion exists, 1/500 < |q(t)| < 1/250, and R(t) = |Q(t)| >= 1 + 3t/2. So every
gap stays above d for ever and the diameter tends to infinity.

### Equations (hand, standard)

Put F(x) = x/|x|^3, alpha_i = m_i/mu, alpha_j = m_j/mu. Then x_k - x_i = Q + alpha_j q and
x_k - x_j = Q - alpha_i q, and

    q'' = -mu F(q) + m_k [ F(Q - alpha_i q) - F(Q + alpha_j q) ]     (the bracket times m_k is the tide),
    Q'' = -(M/mu) [ m_i F(Q + alpha_j q) + m_j F(Q - alpha_i q) ].

The derivative of F is (I - 3 x x^T/|x|^2)/|x|^3, with norm 2/|x|^3. The two points in the
tide bracket are at distance |q| apart, and every point between them has norm at least
R - |q|. So, while |q| <= rho:

    |tide| <= 2 m_k rho / (R - rho)^3,         |Q''| <= M / (R - rho)^2.

Let e = |q'|^2/2 - mu/|q| and c = q x q'. Then e' = q'.tide and c' = q x tide.
By `the_kepler_radial_identity`, at every time f(|q|) >= 0, where f(r) = 2 e r^2 + 2 mu r - |c|^2
uses the current e and c.

### Constants

    rho = 1/250,  d* = 1/500,  V = 37,  w = 3/2,  X = R0 - rho = 249/250,
    tau = m_k rho / (w X^2),   DE = 2 V tau,   DC = 2 rho tau,
    e0 = 26^2/2 - 2000/3 = -986/3,   c0 = 78/1000.

tau is about 2.7e-5. It bounds the integral of |tide| over all time.

### The bootstrap

Let H(t) say that the motion exists on [0, t] and, for all s in [0, t]:

    (a) R(s) >= R0 + w s,   (b) d* <= |q(s)| <= rho,   (c) |e(s) - e0| <= DE,   |c(s) - c0| <= DC.

H(0) holds, with strict signs in (b) and (c). Assume H(t). For s in [0, t]:

1. **Speed of the pair.** |q'|^2 = 2(e + mu/|q|) <= 2(e0 + DE + mu/d*) <= V^2. Checked (c) of
   `the_bootstrap_numbers_close`.
2. **Pair elements.** By (a) and (b), |tide(s)| <= 2 m_k rho/(X + w s)^3. With
   `the_tide_integral_has_this_antiderivative`, the integral over [0, oo) of this is
   m_k rho/(w X^2) = tau. So |e(s) - e0| <= V tau < DE and |c(s) - c0| <= rho tau < DC.
3. **Pair distance.** e(s) is at most e0 + DE < 0, and |c(s)| lies in [c0 - DC, c0 + DC] with
   c0 - DC > 0. f grows with e and falls with |c| at fixed r > 0. Exact checks:
   f < 0 at d* and at rho for the largest e and the smallest |c|; f > 0 at m = mu/(-2 e0) for the
   smallest e and the largest |c|; and d* < m < rho. f is a downward parabola. So its set where
   f >= 0 is an interval inside (d*, rho). Hence d* < |q(s)| < rho, strictly.
4. **Far body.** Q(s) = Q0 + Q0' s + integral from 0 to s of (s - u) Q''(u) du. Dot with
   Q0/R0 = (1, 0, 0): R(s) >= 1 + 3 s - integral (s - u) M/(X + w u)^2 du
   >= 1 + s (3 - M/(w X)). By `the_far_body_bootstrap_closes` and v^2 X > 4M (checked),
   3 - M/(wX) > w. So R(s) > R0 + w s for s > 0.
5. **Gaps.** r_ij = |q| > d* > d. r_ik and r_jk are at least R - rho >= X > d. All checked.

So H(t) gives (a), (b), (c) with strict signs on (0, t], and (b), (c) strict at 0. Also
R'(0) = 3 > w. The right side of the three-body field is smooth where every gap is positive,
and on [0, t] the gaps are above d and the speeds are bounded (|q'| <= V, and |Q'| is bounded
by energy). So the motion continues past t, and by continuity H(t + eps) holds for some eps > 0.
The set of t with H(t) is closed, since every condition is a closed condition on a continuous
motion. It is open and contains 0. So H(t) holds for all t >= 0. QED.

The motion leaves at positive speed. So this start is decided by F2, and it is not in B.

### What this refutes

The task's first alternative, "if d > G0 and 2Wd <= m_i m_j then the same diameter bound still
holds", is false. The start above has no diameter bound on its safe prefix, which is all time.
The second alternative holds only in the corrected form of section 4: Case II is M1 for the fixed
pair after the escaping orbits are removed.

It also answers the request for an inequality H_R0 > 0 weaker than 2W - a/d > 0. Any condition on
(masses, W, L, d, gate) alone that is true at this start cannot give a diameter bound. One would
need data that tell apart escape and return, such as the outer energy at a turn.

## 6. Corrections to the statement

1. "The order of r_ij, r_ik never changes, so the nearest pair stays {i,j}." True only beyond
   R > 2b (F2). In compact moments jk can be nearest.
2. "M2 is vacuous." True with the section at max(S1, 3b), since then every trip has inner pair
   {i,j}. Compact jk moments go to S2 and to M1's re-entry step.
3. "The same diameter bound, or M1 exactly." The bound is false on Case II (section 5). The
   remainder is M1 for one pair, restricted to orbits where k does not escape.
4. The recursion "M2 cases = frozen cases (M1) + gate-crossing cases" is exhaustive only if the
   frozen part is read as "M1 or a final departure of k", with the departures sent to F2 and P.

## 7. What remains

| Item | Status |
| --- | --- |
| Gate (note 107 sections 1, 2) | totum, `m2-note-107-gate`, every state |
| Width b, frozen order, Case I bound (section 4) | note 107, read, sorry `note_107_gate_and_concavity` |
| F2, nearest pair beyond 2b | totum plus triangle inequality |
| L1, m_i > 2 m_k in Case II | totum |
| M2 vacuous at section max(S1, 3b) | hand, by reading `the_end_state` |
| Case II contains a safe escape | numbers totum exact; analysis hand, sorry `the_bootstrap_for_the_escaping_start` |
| Case II without escape: common margin | open, sorry `m1_fixed_pair_diameter` |
| Compact jk-nearest moments | belong to S2 and M1 re-entry; not solved here |
| Case II inside band H | not shown, not claimed |

`--sorries` on this file lists three: `note_107_gate_and_concavity`,
`the_bootstrap_for_the_escaping_start` (waited on by `case_two_has_no_diameter_bound`), and
`m1_fixed_pair_diameter`.

~~~sh
uv run totum three_bodies/leaves/m2-frozen-reduces-to-M1.totum.py
uv run totum --sorries three_bodies/leaves/m2-frozen-reduces-to-M1.totum.py
~~~

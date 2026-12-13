# S2 leaf: dwell time and finiteness for hysteresis changes of the far body

Serves node S2 and node M2 of `LEAF_B.md`. Kind: textbook calculus.

## Sources and joins

Read in full for this leaf: [note 107](../notes/107-b-handover-gate.md)
(sections 1 to 5). Headers only (quoted, nothing rests on them): notes 92, 93, 94.
No outside paper is used.

Joins made by reading, checked by no program:

- J1. The analysis in sections 2 to 5 below (Lipschitz gaps, intermediate value
  step, counting). Elementary, by hand.
- J2. The statement that note 107 section 1 applies to the exchanged pair at a
  change (section 5 below). It is read from note 107, not re-proved here.
- J3. The chemlean file checks only the algebra: the Lagrange identity (one
  coordinate; vectors by summing coordinates), the value of the gap difference at a
  switch, and the arithmetic of tau. It has no `sorry`.

## 1. Status

**Proved**, under the hypotheses of section 2, with corrections to the
statement as given:

0. Part (iii) holds for changes at t > 0 only; a change at t = 0 may lie outside
   the band edge (section 5).
1. The speed constant is V^2 = 2S/(d mu_min), where S = m1m2 + m1m3 + m2m3 is the
   sum of all three mass products and mu_min is the least of the three pair reduced
   masses. In note 107 notation S = A + B for any choice of i, so "A_max, B_max"
   is just S. No maximum is needed.
2. The rule must be stated exactly (section 3). "Changes when the ratio crosses the
   band edge" is too loose: one must say which pair it changes to when two pairs
   qualify, and what happens at time 0. The proof below needs the switch-to-the-
   smallest-gap rule.

The claim that the dwell time is only (h-1)d/(2V) is sharp for this method. It is
a lower bound, not the true minimum.

## 2. Hypotheses

Three bodies, masses m1, m2, m3 > 0, G = 1, a solution on [0, T] (T may be
infinity) with energy E < 0 in the centre-of-mass frame, and gaps
g12, g13, g23 >= d > 0 on [0, T]. Fix h > 1. Gaps are written g_P for a pair P.

## 3. The hysteresis rule

A state of the rule is a pair P (the current binary; the far body is the third
one). Let gmin(t) = min over pairs of g_X(t).

- Let P be the current pair. The change time is the first time t with
  g_P(t) = h gmin(t), if any, at or after the time the pair P was taken.
- At a change, the new pair Q is any pair with g_Q = gmin at that time.
- At t = 0 the initial pair P0 is arbitrary. If g_P0(0) >= h gmin(0), there is a
  change at t = 0 to a minimizing pair. This counts as a change.

This is the same as "abandon the old binary only when another pair's gap is
smaller by the factor h". Note that the band [1/h, h] of note 107 is the band
max(g_ij, g_ik) <= h min(g_ij, g_ik).

Well posed: right after a change to Q, g_Q < h gmin strictly (Step 3). So the set
{t >= t1 : g_Q(t) >= h gmin(t)} is closed and does not contain t1. Its first
point t2 exists if the set is nonempty, t2 > t1, and by the intermediate value
theorem g_Q(t2) = h gmin(t2).

## 4. Proof

**Step 1. Speed bound.** Put u_a = v_a - v_cm. Kinetic energy in the centre frame is
T = sum m_a |u_a|^2 / 2. For one pair (a, b) the identity (checked in the chem file,
per coordinate)

    (ma+mb)(ma|ua|^2 + mb|ub|^2) = ma mb |ua-ub|^2 + |ma ua + mb ub|^2

gives ma|ua|^2 + mb|ub|^2 >= mu_ab |ua - ub|^2. The third body adds a nonnegative
term. So T >= mu_ab |v_a - v_b|^2 / 2.

Since E = T - U < 0, T < U. Each gap is >= d, so U <= S/d. Therefore

    |v_a - v_b|^2 <= 2 U / mu_ab <= 2S/(d mu_min) = V^2.

**Step 2. Gaps are Lipschitz.** Since g_ab >= d > 0, g = |x_a - x_b| is C^1 with
g' = (x_a - x_b).(v_a - v_b)/g, so |g'| <= |v_a - v_b| <= V. (Also, for the record,
|g''| <= V^2/d + (m_a + m_b + 2 m_c)/d^2 =: C2 <= V^2/d + 2M/d^2. This follows from
g'' = (|v|^2 - g'^2)/g + (unit vector).(relative acceleration) and the force law.
It is not used below. Only V is needed for the dwell time.)

**Step 3. State right after a change.** Suppose P changes to Q at time t1. Then
g_Q(t1) = gmin(t1) <= g_X(t1) for every pair X, and g_P(t1) = h g_Q(t1) (or
g_P(t1) >= h g_Q(t1) if t1 = 0). Since g_Q(t1) > 0 and h > 1, we get
g_Q(t1) < h g_Q(t1) = h gmin(t1). So the switch condition for Q fails strictly at
t1, and by continuity on a right neighbourhood. Hence the next change time t2, if
any, satisfies t2 > t1 and g_Q(t2) = h gmin(t2).

**Step 4. Dwell time.** Let t1 < t2 be consecutive changes, P to Q at t1 and Q to R
at t2. Let X be a minimizing pair at t2, so R = X and X != Q, and
g_Q(t2) = h g_X(t2). Define

    f(t) = g_Q(t) - g_X(t).

At t2: f = (h-1) g_X(t2) >= (h-1) d.
At t1 we know g_Q(t1) <= g_X(t1) (Step 3, Q was minimal). So f(t1) <= 0.

Hence f increases by at least (h-1)d between t1 and t2. By Step 2,
|f'| <= |g_Q'| + |g_X'| <= 2V. So (t2 - t1) 2V >= (h-1)d, that is

    t2 - t1 >= tau_h = (h-1) d / (2V).

Here X may equal P (the old pair) or the third pair. The argument is the same,
because Q was minimal at t1 against every pair. This proves (i).

**Step 5. Count.** If changes occur at t_1 < t_2 < ... < t_N in [0, T], then
t_N >= t_1 + (N-1) tau_h, so N - 1 <= T/tau_h. That gives (ii):

    N <= 1 + T/tau_h = 1 + 2VT/((h-1)d).

For T = infinity the same gives t_n >= (n-1) tau_h: the change times are strictly
increasing and tend to infinity, and every compact interval [0, T'] meets at most
1 + T'/tau_h of them. So the sequence of Jacobi-variable changes is well defined
and locally finite. It may be infinite. This is the statement S2 and M2 need, and
no more is claimed.

## 5. The band statement (iii)

At every change at a time t1 > 0, g_P = h g_Q with g_Q minimal. (A change at
t = 0 is the exception: there only g_P >= h g_Q is known, so the state may lie
outside the band edge, and (iii) is not claimed for it. If one wants (iii) at
t = 0 too, require the initial pair to satisfy g_P0(0) < h gmin(0), so that
there is no change at t = 0.) For t1 > 0: The two pairs P and Q share exactly
one body i, and the state satisfies max(g_P, g_Q) = h min(g_P, g_Q) with the third
gap >= the minimum. So the state lies on the boundary of the closed band
max(r_ij, r_ik) <= h p of note 107 section 1, for the shared body i, and the band
hypothesis there holds with that h. Note 107 section 1 then gives y < t if its
inequality (1) holds for that i, with K = 2 W M L^2 fixed along the orbit. Section 2
of note 107 gives E_jk < -eta W under eta > 0.

Note also: at such a change Q is minimal, so the third gap is at least the
minimum, that is y >= 1 in the notation of note 107. If (1) holds for the shared
body i with some t < 1, then y < t < 1 contradicts this, so no change at t > 0
through that body can occur. This is a consequence read from note 107, not
needed here.

Precisely what is proved here: the *hypothesis* of note 107 section 1 (membership in
the band, at the edge value h) is satisfied at every change. Whether (1) holds is a
condition on the masses, h and K, and is not implied by the hysteresis. Nothing
other than membership in the band is used about the exchanged pair. This is join J2.
It also needs i to be the body shared by the two pairs, not necessarily the
heaviest; note 107's sampled levels fix i as the heaviest.

## 6. Why the hysteresis is part of the statement

Without hysteresis (switch when g_P - g_Q changes sign) there is no dwell time from
this argument. For a C^2 function f with |f''| <= C2, zeros can be as close as
you like: f(t) = a cos(w t) with a w^2 <= C2 has zeros pi/w apart, which tends to 0
as a tends to 0. So bounded second derivative alone gives no separation.

What is *not* shown: that a genuine three-body orbit realizes such a function with
gaps >= d. For an actual orbit the gaps are real-analytic, so on [0, T] the zeros of
g_P - g_Q are finite unless the two are identical on an interval, but with no bound
uniform in the orbit. I claim only that the argument fails without hysteresis, not
that the conclusion is false. This is a remark, not part of the lemma.

## 7. Check commands

    uv run chemlean three_bodies/leaves/s2-hysteresis-dwell-time.chem.py
    uv run chemlean --sorries three_bodies/leaves/s2-hysteresis-dwell-time.chem.py

Both report 3 theorems ok and no sorries. A float run is not used anywhere.

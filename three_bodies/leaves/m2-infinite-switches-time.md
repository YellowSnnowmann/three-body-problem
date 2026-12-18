# m2-infinite-switches-time: a switch of side costs time with jk bound

Serves node M2 of [LEAF_B.md](../../LEAF_B.md). Kind: computation. Status: **proved-conditional**
on the gate of note 107 (named hypothesis GATE below: the test (1) holds on the level). What GATE
gives in the band is shown for every state by `m2-note-107-gate` since 2026-12-18. The "positive
upper density" ending of the task is not proved by this argument (it is not shown false either). A
corrected ending is proved.

## Joins by reading, and sources

- J1. GATE: note 107 sections 1 and 2. Shown for every state in space by
  [m2-note-107-gate](m2-note-107-gate.md), which `note_107_gate` calls (its joins J1 to J3 are
  read: its unknowns are note 107's state, the named unknowns have one value each, and each claim
  is modus ponens from its checked theorems). Its band has h >= 1, so it covers the h > 1 here.
- J2. The chain rule |d r_ab/dt| <= |v_ab| almost everywhere, and the choice of disjoint
  intervals in section 3. Analysis by hand, no program checks it.
- J3. The Jacobi split of the kinetic energy (section 1). The split, and `mu_ab |v_ab|^2 <= 2T`,
  are proved by the theorem `jacobi_split` for all masses and velocities with zero total
  momentum. That its T is the kinetic energy in the centre frame is the join.
- J4. That the arithmetic in the chem file is the arithmetic used in sections 2 to 4.
- J5. Nothing here checks that any sampled level of note 13 satisfies GATE. Note 107 section 3
  gives the numbers; they are quoted, not recomputed.

Sources:

| Source | Status |
| --- | --- |
| [note 107](../notes/107-b-handover-gate.md) sections 1 to 3 | read in full |
| [note 41](../notes/41-b-matched-limits.md) | read, but only for the idea of a speed bound; V below is derived in section 1 |
| [the end state](../the_end_state.totum.py) | read in part (turns and S1) |
| [m2-note-107-gate](m2-note-107-gate.md) | called: note 107 sections 1 and 2 for every state |

What the program checks: the six small inequalities listed in section 6, with the prover, and the
Jacobi split; `note_107_gate` calls m2-note-107-gate. `uv run totum --sorries` lists one sorry:
`switches_versus_turns_beyond_S1`.

## 0. Setting

G = 1, masses m_i, m_j, m_k > 0, centre of mass at rest, energy E = -W < 0 (so W > 0 is
conserved). Write A = m_j m_k, B = m_i (m_j + m_k), M = m_i + m_j + m_k, and
S = A + B, the sum of the three products of masses.

Safe on [0, T] with floor d > 0: all three gaps r_ij, r_ik, r_jk are at least d. Then the
motion is real analytic there.

Write p = min(r_ij, r_ik), l = r_jk, y = l/p, and D = r_ij - r_ik. The band of height h > 1 is

    Band(h) = { max(r_ij, r_ik) <= h p } = { |D| <= (h-1) p }.

Equality D = 0 lies in the band. "Outside the band" means |D| > (h-1) p.

**GATE (hypothesis, note 107 sections 1 and 2).** For the given masses, W and L, there is
t in (0,1) and h > 1 such that inequality (1) of note 107 holds at y = t and y = 1+h, and
eta = 1 - (A+B)^2 C / K > 0. Then at every time in Band(h):

    y < t,      E_jk <= -eta W / (1-y) < -eta W,

where E_jk = n|q'|^2/2 - A/l is the instantaneous two-body energy of the pair jk. The gate
is a statement about all times in the band, on the closed band. It does not need the floor d.
Note 107 section 3 lists four sampled levels where GATE holds at h = 1.002 (quoted).

Two things GATE does not say. It does not say E_jk stays negative outside the band (note 107
says so too). And it does not say jk stays a Kepler binary: the energy is instantaneous.

## 1. The speed bound V

Claim. On a safe prefix, for each pair ab,

    |v_ab|^2 <= 2 T / mu_ab < 2 S / (d mu_ab),      mu_ab = m_a m_b / (m_a + m_b).

Proof. In the centre frame T = mu_ab |v_ab|^2 / 2 + m_c (m_a+m_b) |w|^2 / (2M), where w is the
velocity of c relative to the centre of a and b (Jacobi split, J3). The second term is not
negative, so mu_ab |v_ab|^2 <= 2T. Energy: T = U - W < U, and U is the sum of three terms
m_a m_b / r_ab, each at most m_a m_b / d, so U <= S/d. Hence mu_ab |v_ab|^2 d <= 2S. The chem
theorem `a_pair_speed_squared_is_bounded_by_the_total_pair_over_d` checks the last step. []

Define

    V^2 = 2 S / (d mu_min),     mu_min = min(mu_ij, mu_ik).

This is the V of note 107 (A + B is S, and note 107 takes mu_min over the pairs it needs).
Then |v_ij|, |v_ik| <= V. A cruder choice, from Lagrange's identity alone, would give the extra
factor M / (m_a + m_b) and is not needed.

Since r_ab >= d > 0, r_ab is differentiable, |r_ab'| <= |v_ab| (the derivative of a norm), so

    |D'(t)| <= |r_ij'| + |r_ik'| <= 2V.                                         (2)

## 2. Transit time through the band

**Lemma 1 (half transit, note 107 section 3).** If D(s) = 0 and h > 1, then |D(t)| <
(h-1) d for |t - s| < (h-1) d / (2V). So the orbit stays in Band(h) on that open interval.

Proof. By (2), |D(t)| <= 2V |t-s| < (h-1) d <= (h-1) p(t), since p >= d. []

So the last paragraph of note 107 section 3 holds as written: travel from equality to a band
edge takes at least (h-1) d / (2V) (chem: `a_half_transit_from_equality_to_an_edge_takes_the_notes_time`).

**Lemma 2 (full transit).** Suppose s_a < s_b, both outside the band, with D(s_a) > 0 and
D(s_b) < 0. Then there is an interval J = [a, b] inside [s_a, s_b] with

1. J is contained in Band(h),
2. b - a >= (h-1) d / V.

Proof. Put a = sup{ t in [s_a, s_b] : D(t) > (h-1) p(t) }. The function D - (h-1)p is
continuous, the set is open and contains s_a, so a is not in it, a > s_a, a < s_b, and at a the
value is 0: D(a) = (h-1) p(a) > 0 is the upper edge. Put b = inf{ t >= a : D(t) < -(h-1) p(t) }. Then b <= s_b (the set contains s_b, and is open, so b < s_b), and D(b) = -(h-1) p(b).
On (a, b) neither strict inequality holds (by the choice of a and b, and D(t) < -(h-1)p(t) cannot
occur before b, while D(t) > (h-1)p(t) cannot occur after a). So |D| <= (h-1) p on [a,b].
That gives claim 1. Along J, D falls from (h-1) p(a) to -(h-1) p(b), so by (2)

    2 V (b - a) >= (h-1)(p(a) + p(b)) >= 2 (h-1) d.

This gives claim 2. The chem theorem
`a_transit_between_the_band_edges_takes_at_least_h_minus_one_d_over_V` checks the arithmetic,
with u = h-1 and w = V (b-a). []

Note the gain of a factor 2 over the single half transit: a full transit crosses two half
transits. Both constants are valid. Use c = (h-1) d / V.

## 3. The count

A **switch sequence** on [0,T] is a list s_0 < s_1 < ... < s_N <= T of times, all outside the
band, with D(s_k) of alternating sign. Let N(T) be the largest such N (zero if there is no
such pair). It counts changes of sign of D (r_ij > r_ik to r_ij < r_ik and back) between times outside
the band. Lemma 2 is stated for D positive to negative; the other sign is the same by symmetry. It does not count order changes of r_ij, r_ik that take place without leaving the
band (see section 5).

Apply Lemma 2 to each consecutive pair (s_{k-1}, s_k). It gives intervals J_1, ..., J_N with
J_k inside [s_{k-1}, s_k]. These can share at most an endpoint. They
cannot overlap, because the parent intervals [s_{k-1}, s_k] meet only at s_k, and s_k is
outside the band, so s_k is not in any J. So they are pairwise disjoint, each of length at least c.

**Theorem 1 (time with jk bound).** Assume the orbit is safe on [0,T] with floor d, and GATE.
Let B(T) = { t in [0,T] : E_jk(t) < -eta W } and |.| the length. Then

    |B(T)| >= N(T) c,     c = (h-1) d / V = (h-1) d^{3/2} sqrt(mu_min) / sqrt(2 (A+B)).

Proof. Each J_k is in the band, so by GATE E_jk < -eta W on J_k. The J_k are disjoint, so
|B(T)| >= sum |J_k| >= N c. []

**Corollary (linear growth).** |B(T)| <= T, so N(T) <= T / c = V T / ((h-1) d). (Chem:
`bound_time_grows_at_least_linearly_in_the_switch_count`.) The note's weaker constant (h-1)d/(2V)
gives N(T) <= 2VT/((h-1)d).

This bound is explicit and only needs the floor d, W > 0 and the masses.

## 4. What a switch looks like at each time of J

On every t in any J_k:

1. y(t) < t_gate (the 0 < t < 1 of GATE). So the pair jk is the nearest pair: l < t p < p. The
   far body is i. (Chem: `the_far_body_is_farther_than_the_pair_gap_over_t`.)
2. E_jk(t) < -eta W, hence, since the kinetic term is not negative, A / l > eta W, so
   l < A / (eta W). (Chem: `a_negative_pair_energy_confines_the_pair_to_a_small_gap`.)
   The pair gap is at most G_jk = A / (eta W), a bound with no reference to the diameter.
3. max(r_ij, r_ik) <= h min(r_ij, r_ik), and min(r_ij, r_ik) > l / t_gate.

So the picture is a "hierarchical exchange" only in the weak sense of ratio: i is at distance
more than l / t from j and from k, equal to within the factor h. Note 107 section 3 gives
t between 0.16 and 0.42, so the ratio p / l is above about 2.4 to 6. That is not a limit
ratio. Nothing here says the quadrupole error is small. It is the data m2-band-transfer
receives, with the weak ratio as a hypothesis.

Across a switch the outside-band endpoints only say which of ij, ik is shorter (D > 0 means ik
is shorter). Nothing is claimed about the nearest pair overall outside the band: jk may be
nearest there too. Inside J the nearest pair is jk. So the reading is: (shorter of ij, ik) ->
jk nearest -> (the other of ij, ik shorter), not a direct exchange.

## 5. The infinite case, and the corrected ending

Assume the orbit is safe on [0, infinity) with floor d, GATE holds, and there are infinitely
many switches outside the band, i.e. N(T) -> infinity. (Changes of order inside the band are
dealt with below.)

**Theorem 2 (what infinitely many switches give).** There is a sequence of pairwise disjoint
closed intervals J_1, J_2, ... in [0, infinity), each of length at least c, on each of which

    y < t_gate,   E_jk < -eta W,   r_jk < A/(eta W),   min(r_ij, r_ik) > r_jk / t_gate,
    max(r_ij, r_ik) <= h min(r_ij, r_ik).

Consequently inf J_k -> infinity, and |B(infinity)| = infinity.

Proof. N(T) -> infinity means the sign of D, at times outside the band, changes infinitely
often. So there is an infinite list s_0 < s_1 < ... of outside-band times with alternating signs
(pick each next time after the last, with the opposite sign). Lemma 2 on each consecutive pair gives
J_k inside [s_{k-1}, s_k], pairwise disjoint as in section 3, each of length at least c. A bounded
set meets at most (bound)/c + 1 of them, so their left ends go to infinity. Sections 3 and 4 give
the rest. []

**Theorem 3 (density, the corrected ending).** Let N(T) be as above. Then

    upper density of B  >=  c * limsup_{T -> infinity} N(T) / T.

So if the switches have positive upper density in the sense limsup N(T)/T > 0, then a compact
bound jk persists on a set of positive upper density, and this density is at least c times the
switch density, and at most 1.

Proof. |B(T)| / T >= c N(T) / T by Theorem 1. []

**What is NOT true.** The statement "infinitely many switches imply a compact jk binary on a set
of positive upper density" does not follow. Infinitely many switches make |B| infinite, and give
infinitely many intervals of fixed length c on which jk is bound. But switches at the times
2^n (say) have N(T) ~ log T, and then the argument gives |B(T)| >= c log T only: zero density.
The linear bound N(T) <= T/c does not rule this out. Nothing in note 107 does. I know of no
argument in this repo that does; the bounded-diameter hypothesis does not supply one, because
the time between two switches is not bounded above by anything here: the orbit can be out
of the band, on one side, for as long as it likes. Hypothesis names:

- DENS: limsup N(T)/T > 0.

Under DENS, the density statement holds. Without DENS, only |B| = infinity (infinitely many
bound passages, each of length at least c) holds.

**Band-internal order changes.** Zero crossings of D need not be switches outside the band.
But Lemma 1 gives more, and it removes the outside-band restriction.

**Theorem 4 (every order change costs time).** Around each zero s of D the whole interval
(s - tau, s + tau), tau = (h-1) d / (2V), is in the band, so E_jk < -eta W there, and the interval
has length 2 tau = c. Any change of order of r_ij, r_ik passes through a zero of D. D is real
analytic on a safe orbit (no min is needed). So either D == 0 on [0, infinity) (the orbit is in
the band for ever, no change of order), or the zeros are isolated, finite in every [0,T], and
infinitely many order changes give infinitely many zeros going to infinity. Pick zeros z_1 < z_2
< ... with z_{k+1} - z_k >= c. The intervals (z_k - tau, z_k + tau) are disjoint, each of length c,
so |B(infinity)| = infinity, and |B(T)| >= c M(T), where M(T) is the largest number of zeros in
[tau, T - tau] with gaps >= c. The density statement again needs limsup M(T)/T > 0. Zeros that
cluster (gaps < c) give one interval of time, not many: no count beyond M(T).
(J2: analyticity of the n-body flow away from collision, by hand. A zero of D at which D does not
change sign is an order touch, not a change; it still gives an interval.)
Also, if the orbit is in the band for all large t, then E_jk < -eta W for all large t: jk is
compact for ever, and i is the far body for ever, which is a statement that no switch occurs.

## 6. Exact consequence for M2

Hypotheses: exact input, safe with floor d on [0, infinity), E = -W < 0, GATE at some h > 1.

(a) If the order of r_ij, r_ik changes infinitely often (by Theorem 4 this needs no outside-band
restriction; for outside-band switches N(T) is unbounded), then there are infinitely many disjoint time intervals J_k, each of length
at least (h-1) d / V, going to infinity, with r_jk < A/(eta W), E_jk < -eta W, and i at
distance more than r_jk / t from both j and k, the two distances within the ratio h. That is
the required "subsequence of times with j and k forming a bound binary and i orbiting both",
with the following restrictions: "bound" is the instantaneous two-body energy; "orbiting both"
is only the distance statement (no Kepler orbit for i is claimed); and the times have positive
length c but the density is unproved without DENS.

(b) Under DENS the set of times with E_jk < -eta W has positive upper density at least
c limsup N(T)/T.

(c) The count satisfies N(T) <= V T / ((h-1) d) always.

(d) If N(T) stays bounded, M2 reduces to finitely many switches, hence to M1 with the final pair
fixed. That case needs the output of m2-frozen-reduces-to-M1.

M2 is not closed by this lemma. For M2 one must carry the margin across each J_k, which needs
what m2-band-transfer will have to prove. This lemma gives the geometry and the duration of
each J_k.

## 7. Turns beyond S1

The task asks to show that the switch intervals cannot all coincide with turns beyond S1.
This is ill-posed as written. A turn (R' = 0 beyond S1, in the end-state sense) is an instant.
A switch interval is a set of length at least c. Corrected version:

- Each J_k has a far body i, at distance p > l / t from both j and k, with l below
  A / (eta W). Whether J_k contains a turn beyond S1 depends on whether p exceeds S1 there; the
  gate gives no upper bound on p, nor a lower one beyond l / t.
- If J_k lies where p < S1 (below the turn section), it contains no turn beyond S1.

What would be needed to say the J_k avoid turns beyond S1: a bound p <= S1 on J_k, e.g. from the
diameter bound of M0, or the opposite. That is a named sorry in the chem file
(`switches_versus_turns_beyond_S1`); nothing is proved about it.

## 8. Checks

~~~sh
uv run totum three_bodies/leaves/m2-infinite-switches-time.totum.py
uv run totum --sorries three_bodies/leaves/m2-infinite-switches-time.totum.py
~~~

Evidence class: everything above is a hand proof or a prover-checked inequality. No float run is
used. The only quoted numbers are from note 107 section 3.

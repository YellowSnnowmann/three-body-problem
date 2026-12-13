# c5-s2tail-A5: does the GMPS regime of A1 meet the family of subtree H?

Serves core problem c5-s2tail, strategy A. Kind: consistency check, read only.
H and its notes are not edited.

**Status: reduced (proved conditional on two named joins).** The answer is **no** for
every window size eta below a positive eta_pl. The separating hypothesis is the
**energy interval** |E + 1/2| <= eta p^2 of H, read with the floor of one. It is not
the polar band and not the outer eccentricity. Since H claims only that *some* eta
works, no GMPS orbit can refute H as stated. A1 and H are consistent, given note 100.

Program: [c5-s2tail-A5-consistency-check-against-subtree-H.chem.py](c5-s2tail-A5-consistency-check-against-subtree-H.chem.py).
`uv run chemlean` on it prints the `@main` line and "not finished (14 theorems; resting 3
on sorry, 8 on assumptions)". `--sorries` lists three: `note_100_statement_holds`,
`gmps_orbits_keep_a_positive_floor`, and `planar_passage_map_has_forced_point_of_size_w_p2`.
The last is a heuristic for the size of eta_pl. The main claim does not use it.
`general_theorem.chem.py` was not run. It is not touched.

## Sources, and what was read

| Source | Status |
| --- | --- |
| `LEAF_B.md`, the tree and the H section | read |
| Note 184 (`../notes/184-b-polar-band.md`), statement, section 1, start of section 2 | read. Sections 3 to 5 (H4, H5) not read. |
| Note 183 (`../notes/183-b-polar-torque.md`), section 1 (units, p, E, the band) | read |
| Note 100 (`../notes/100-b-polar-alignment.md`), sections 1 to 6 | read. It is a hand proof. No program checks it. |
| `c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md` | read |
| `c2-m1-a5-which-repo-starts-are-in-the-gmps-regime.md` | read |
| Guardia, Martin, Paradela, Seara, arXiv 2207.14351 (GMPS) | **not read by me.** Used only as A1 and c2-m1-a5 report it: planar, m0 != m1, Theta large, pair nearly circular, third body nearly parabolic, orbits oscillatory in one or both time directions (Thm 1.3). |
| The coplanar octupole forced eccentricity (5/4) delta (a/a_out) e_out/(1 - e_out^2) (as in Lee and Peale 2003) | **quoted from memory, not read.** Used only in the heuristic of section 5. Nothing rests on it. |
| Notes 95, 89, the GMPS proofs | not read |

## Joins made by reading (no program checks them)

| Join | Content | Status |
| --- | --- | --- |
| J-100 | Note 100 section 1: along a sequence with P = \|h0\|^2/K -> infinity, E + 1/2 = o(1/P), \|A0\| -> 1, a recurrent future that keeps the weak floor, one has \|k x A0\| -> 0. | read. A hand proof there. Sorry `note_100_statement_holds`. |
| J-G | The GMPS orbits that A1 uses keep a positive floor for all time and are oscillatory in at least one time direction. This is A1's join J-G. | not shown. Sorry `gmps_orbits_keep_a_positive_floor`. |
| J-cp | The contrapositive of J-100 gives one constant eta_pl > 0 (section 3). | a sequence argument, by hand, here. |
| J-U | Units of notes 95 and 183: floor one, inner gravitational parameter one. H's p = rho sqrt(K)/\|L\| and note 100's 1/sqrt(P) agree up to a factor 1 + O(p). | by reading. |
| J-E | At parabolic infinity the total energy is the Kepler energy of the pair (A1's J-E). | by hand, a Kepler fact. |
| J-184 | H section 1: an unbounded safe prefix in H's family makes -rho B/p^2 traverse [d, 6d] for every small d. Section 2: in that band b/p^2 -> 0, \|A\| -> 1, and note 100 section 3 applies. | read. Hand proposals of note 184. Used only in section 4. |

## 1. The two families

**H** (note 184, read). Units of note 183: floor one, inner gravitational
parameter one, unequal inner masses, delta = alpha - beta != 0. Fix b0 > 0.
The claim is that there **exist** eta > 0, p0 > 0 and C0 such that if, at the start,

    pair 12 closest,   all gaps >= 1,   0 < p < p0,
    |E + 1/2| <= eta p^2,   -rho B >= b0 p^2,

then the diameter is at most C0/p^2 on every safe prefix. Safe means all gaps >= 1.
The space is three dimensional. Planar starts are allowed. "Polar" is not assumed.

**A1's GMPS regime** (as A1 reports GMPS). Planar. m0 != m1. Total angular
momentum Theta large, so p is of order 1/Theta. The pair {0, 1} is nearly circular.
Body 2 is on a nearly parabolic orbit far away. A1 uses the orbits that are
oscillatory forward (OS+): the liminf of the diameter is finite and the limsup is infinite.

## 2. First, the trivial separation at A1's own floor

The floor is a choice of unit. H fixes it at one. A1 fixes it at a d chosen in the
window 2 a m_k/m_i < d < a(1 - e_max) - s, with slack s >= 0. In units with floor one
the pair axis is a/d. By J-E the energy is -d/(2a), so

    E + 1/2 = (a - d)/(2a) >= e_max/2 + s/(2a).

The program checks both lines for all a, d > 0, e >= 0, s >= 0
(`energy_excess_in_floor_units`, `the_floor_window_of_A1_gives_an_excess_...`).
At A1's instance (a = 1, d = 7/10) the excess is exactly 3/20
(`the_A1_instance_has_excess_three_twentieths`). That is of order one. It is above
eta p^2 once p is small, whatever eta is (`an_order_one_excess_leaves_every_window`).

So **with the floor that A1's Case II gate needs, A1's orbits are far outside H's
window.** The gate needs d > G0, and G0 tends to 2 a m_k/m_i, a fixed fraction of a.
So the slack a - d is of order a, and so is E + 1/2.

This is not yet the whole answer. One can rescale a GMPS orbit at its own smallest
gap instead. Then the slack is only the eccentricity and the small change of the axis.
That case is section 3.

## 3. The real separation: the energy window, through note 100

**Proposition A5.** Assume J-100, J-G, J-U and J-E. Fix mass ratios with delta != 0.
There are eta_pl > 0 and Theta_1 such that the following holds. Take any planar orbit
with Theta >= Theta_1 that keeps a positive floor for all time and is oscillatory in at
least one time direction. Rescale it so that any floor it keeps is one. Then

    |E + 1/2| > eta_pl p^2.

In particular, for every eta <= eta_pl, no such orbit is ever in H's family, at any time
and for any b0. This holds whatever its outer binding is.

*Step 1: the contrapositive of note 100 (J-cp).* Call a state *planar-recurrent* if it is
planar, pair 12 is closest, and its future is recurrent and keeps the weak floor. Claim:
there are eta_pl > 0, alpha > 0 and P_1 such that no planar-recurrent state has

    P >= P_1,   |E + 1/2| <= eta_pl / P,   | |A0| - 1 | <= alpha.

If not, then for each n there is a planar-recurrent state with P >= n,
|E + 1/2| P <= 1/n and | |A0| - 1 | <= 1/n. This sequence meets (1) of note 100.
By J-100, |k x A0| -> 0. But in a planar state the inner spin direction k is normal to
the plane and A0 lies in it, so |k x A0| = |A0| -> 1
(`planar_cross_product_is_the_whole_of_A`). That is a contradiction.

Where note 100 bites in the planar case: its bracket is k x [F A + (5/2)(k.A)(k - c m)]
with F = (1 - 5c^2)/4. Planar means c = +-1. Then F = -1 (`planar_multiplier_is_minus_one`)
and k - c m = 0 (`planar_second_term_vanishes`). So the bracket is -k x A. It is not zero.
Note 100 section 3 says exactly this ("If |c| = 1 the bracket is -A, impossible").

*Step 2: GMPS orbits give such states.* Take a forward oscillatory orbit with a positive
floor (J-G), rescaled to floor one. Because its limsup diameter is infinite and its liminf is
finite, it has radial maxima R0 of the outer body as large as we like, each followed by a
return. At such a maximum pair 12 is closest, since body 2 is far. Note 100 gives
|A0| = |P/R0 - 1| there. So choosing R0 >= 2P/alpha gives | |A0| - 1 | <= alpha. The future
from that point is recurrent and keeps the floor. So the state is planar-recurrent.
P is of order Theta^2 (J-U), so P >= P_1 once Theta >= Theta_1. By step 1,
|E + 1/2| > eta_pl/P. E and |L| are conserved, and 1/P = p^2 (1 + O(p)) by J-U, so the bound
holds for the whole orbit with eta_pl replaced by eta_pl/2, say, for Theta large.

An orbit that is oscillatory only in the past is handled by time reversal. Reversal keeps
E, |L|, the floor and planarity, and turns past oscillation into future oscillation.

Any floor below the smallest gap gives a larger E + 1/2 (section 2), so one bound covers
every choice of the floor at once.

*Step 3: the logic against H.* H says: there exists eta. A GMPS orbit refutes H only if it is
inside the window for the eta that H uses. Take eta <= eta_pl. By step 2 the orbit is outside
the window at every time. So the existence of GMPS orbits is consistent with H. QED, given the joins.

Nothing in this argument uses a constant of GMPS: not Theta*, not the size of the section,
not the smallest excursion. The previous attempt needed those (its S1 and S3). It does not
need them now.

## 4. Why the outer binding is not the separator, and what a contradiction would really need

The earlier attempt named the outer binding -rho B >= b0 p^2 as the primary separator.
That depended on how far below b0 the GMPS orbits stay, which is in GMPS sections 3 to 5
(not read). Section 3 makes it unnecessary: the energy window already excludes every GMPS
orbit with a one-sided oscillation, at every time and for every b0.

There is a stronger point. Suppose some planar orbit, GMPS or not, refuted H for some eta.
It would be in H's family at some time and unbounded later. By J-184 (H section 1) its scaled
binding would traverse [d, 6d] for each small d. In that band H section 2 asserts b/p^2 -> 0
and |A| -> 1, and runs note 100 section 3 on circuits there. In the planar case that step is
the bracket -k x A again, which is not zero. So **a planar counterexample to H is exactly a
counterexample to the planar case of note 100 section 3, run on a band.** It cannot come from
the polar parts H22 to H44. The GMPS orbits are planar. So the only way A1 could contradict H
is that note 100's planar step is wrong.

This also covers GMPS orbits that are bounded in the past and escape in the future (B- with PE3+
or HE3+). Step 2 does not reach them, since they have no recurrent direction with |A0| near one
that I can show. But if one of them refuted H, it would be a planar counterexample, so by the
paragraph above it would refute the planar step of note 100 inside H section 2. Orbits that are
bounded in both directions cannot refute H, which only asserts a bound.

So the whole check reduces to one statement about planar orbits:

> **(P)** A planar orbit with delta != 0, P large and outer orbit near parabolic, that keeps the
> floor for a long recurrent stretch, cannot keep its inner eccentricity at o(p^2).

(P) is what J-100 says in the planar case. GMPS do not contradict (P). As A1 and c2-m1-a5 report
them, the GMPS orbits keep the pair eccentricity below rho* Theta^(-3/2). That is of order
p^(3/2), which is much larger than p^2. So GMPS allow eccentricities of size p^2, and (P) asks
for no more than that.

## 5. How large eta_pl is (heuristic, not used above)

This section is a sketch. It is the sorry `planar_passage_map_has_forced_point_of_size_w_p2`.
The constant comes from a formula quoted from memory.

In H units the outer orbit has semi-latus rectum l = |h|^2/K = P (note 100 uses the conic
V = K m x (A + N)/|h|), so a/l = p^2. Over one outer passage the planar quadrupole turns the
inner eccentricity vector by an angle theta of order p^3. The octupole pushes it by an amount
of order p^5 along the apsidal line A. Per passage the map is then

    e' = R_theta e + (I - R_theta) e_f + o(p^5),   |e_f| = |w| |A| p^2 (1 + o(1)),   w = 5 delta/4.

This e_f is the quoted coplanar forced eccentricity (5/4) delta (a/l) e_out, with e_out = |A|.
It is the same w as in note 183. The outer apses turn by order p^4 per passage, much more slowly
than theta. Between passages almost nothing happens, so long far excursions do not matter.

For the exact linear map, e' - e_f = R (e - e_f) (`a_step_with_forcing_is_a_rotation_about_the_forced_point`),
so |e - e_f| is constant (`a_rotation_keeps_the_distance_to_the_forced_point`). A vector that
turns by theta < pi at each step cannot stay in the open half plane {v : e_f . v < 0} for more than
pi/theta steps. When e_f . (e - e_f) >= 0 we get |e| >= |e_f|
(`on_the_far_half_plane_the_eccentricity_is_at_least_the_forced_one`). So within about p^-3
passages the eccentricity reaches at least |e_f|. The program checks one exact instance as well,
with cos 119/169 and sin 120/169 (`an_exact_instance_from_a_circle_reaches_the_forced_size`).
An instance is not a proof of the general step. The general step is the half-plane argument above.

The floor gives a(1 - e) >= 1, so E_in + 1/2 >= e/2. Note 184 gives E_in + 1/2 = (E + 1/2) + t p^2
up to O(p^6), with t = -rho B/p^2. Together, on any long safe planar stretch:

    (E + 1/2)/p^2 + t  >=  (5|delta|/8) |A| (1 - o(1)).

Two readings follow.

* **GMPS** (t near 0, |A| near 1): E + 1/2 >= (5|delta|/8 - o(1)) p^2. So eta_pl is about 5|delta|/8.
* **Planar starts inside H's window** with eta < 5|delta|/8: t can never fall below the root of
  t + eta = (5|delta|/8)|A(t)|. So the planar orbits in H's family stay a fixed distance above the
  parabolic level. This is H's conclusion for planar data, reached without H4.

The errors in the map must be o(p^5) per passage, so that they add up to o(p^2) over p^-3 passages.
I expect O(p^6) from the next multipole and the averaging change of note 183. That is not shown.

## 6. Answer to the question

> Does the GMPS regime of A1 meet the family on which H claims an all-time diameter bound?

* **No, for every eta <= eta_pl** (Proposition A5, given J-100 and J-G). The separating hypothesis
  is the **energy interval** |E + 1/2| <= eta p^2, read with the floor of one. Floor one and energy
  near -1/2 together cap the inner eccentricity at about 2(eta + t) p^2. A planar orbit with a near
  parabolic outer body needs about (5|delta|/4) p^2 (heuristic size, section 5).
* At A1's own floor (section 2) the separation is exact and crude: E + 1/2 is of order one.
* **Not the polar band** as a hypothesis. H does not assume it. But it is the mechanism. The window
  forces polar alignment at the near parabolic end (note 100), and planar orbits cannot align.
* **Not the outer eccentricity, and not the outer binding.** Neither is needed once the window
  separates. The outer binding would separate only through GMPS constants that were not read.
* So A1 gives no counterexample to H. If A1's orbits ever contradicted H, then note 100's planar step
  (P) would be false. That would break both note 100 and H section 2.

## 7. Corrections to the previous attempt

1. It called the outer binding the primary separator and the window secondary, "only if eta is small".
   But H only claims that some eta works, so a small eta is always allowed. The window is the separator,
   and it does not need any GMPS constant.
2. Its S1 and S3 (the size of the outer binding along GMPS orbits) are no longer needed for the
   consistency question. They are still open as facts about GMPS.
3. Its S2 is replaced by Proposition A5, which uses note 100 by contraposition. S2's quantitative
   form is kept only as the heuristic of section 5.

## 8. What is left, as smaller statements

| Id | Statement | Status |
| --- | --- | --- |
| J-100 | Note 100 statement (2), planar case: equivalently (P) of section 4. | hand proof in note 100. Not audited here beyond the planar bracket, which the program checks. |
| J-G | A1's join: GMPS orbits keep a positive floor for all time. | open (A1's S-G). |
| Q-5 | The planar passage map of section 5, with errors o(p^5) per passage, and eta_pl = 5\|delta\|/8 - o(1). | heuristic. Its proof would also give (P) with an explicit constant, independently of note 100. |
| Q-esc | GMPS orbits that escape in one direction and are bounded in the other: covered only through J-184 (H section 2), not through step 2. | reduction in section 4. |

No number here comes from a float run. The program checks only exact algebra and one exact instance.

~~~sh
uv run chemlean three_bodies/leaves/c5-s2tail-A5-consistency-check-against-subtree-H.chem.py
uv run chemlean --sorries three_bodies/leaves/c5-s2tail-A5-consistency-check-against-subtree-H.chem.py
~~~

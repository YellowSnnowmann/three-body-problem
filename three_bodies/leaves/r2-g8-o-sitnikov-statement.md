# r2-g8-o-sitnikov-statement: the exact statement of Theorem T

Serves g8-o (kind textbook). This is a reading task, not a new proof.

**Status: reduced.** This round I read two primary sources as text: Alekseev's
"Quasirandom dynamical systems III" (English translation) and Sitnikov's 1960
note (Russian original). Theorem T, in a sharper form than o3 states, is
Alekseev III Theorem 8 together with Theorem 9. Nothing here proves those two
theorems. They stay named sorries, now with page numbers from the source.

The main changes from round 1 and from o3:

1. The error "zero spacing = 2 pi n_i + o(1)" **is** in the primary source, in
   its uniform form. Alekseev's Theorem 8 says: for every delta > 0 there is an
   N such that every symbol sequence with symbols >= N is realised, with each
   gap within delta of its target (eq. (171), p 29). Round 1 said no source had
   this. That was wrong; round 1 had not read Alekseev.
2. Alekseev's Sitnikov theorem has **two** regular (homoclinic) phases, tau = 0
   and tau = pi (Theorem 9, p 38-41). So gaps of an odd number of **half**
   periods are also realised. Whole periods are one special case.
3. "Alekseev covers all 0 < e < 1" and "Alekseev covers a small positive third
   mass" are **not** in Alekseev I-III. Theorem 9 is for sufficiently small e
   only. Part II, p 511, says the case m3 > 0 "will be done separately".
   Sitnikov 1960 has every e != 0 and small m3 > 0, but only for the existence
   of oscillation. It has no symbols and no spacing law.

## Joins made by reading, and sources

"Read" means I fetched the text and read the passage named. The page numbers are
the journal pages printed on the scan.

| Source | Status |
|---|---|
| V. M. Alekseev, Quasirandom dynamical systems III, Mat. Sb. 78(120) (1969) 3-50 = Math. USSR Sb. 7 (1969) 1-43. mathnet.ru, English scan sm3540 | **READ**: p 1-4, 9-13, 18, 29-30, 35-42. The theorems as stated; the proofs of Prop 16-17 and Lemma 9 only skimmed. Some formulas are lost in the OCR. For p 1-4, 29 and 38 I read the page images. |
| Alekseev, ... II, Math. USSR Sb. 6 (1968) 505-560, scan sm4070 | **READ**: introduction, p 510-512, only. |
| Alekseev, ... I, Math. USSR Sb. 5 (1968) 73-128, scan sm4008 | Downloaded, **NOT read**. Thm 8 rests on its Prop 4 and Thms 3-4, which I take on Alekseev's word. |
| K. Sitnikov, Dokl. Akad. Nauk SSSR 133:2 (1960) 303-306, Russian, mathnet dan23819 | **READ** in full (OCR; some formulas garbled). |
| R. McGehee, J. Diff. Eq. 14 (1973) 70-88 | **READ** as OCR text with garbled formulas: Sect. 1, Theorem 1, Sect. 7 (Prop. 11 and the Sitnikov section). |
| J. Moser, Stable and Random Motions (1973) | Table of contents read (publisher preview). Body **NOT read**. Nothing here rests on it. |
| J. Llibre, C. Simo (1980) | **NOT read**. Title from memory only: "Oscillatory solutions in the planar restricted three-body problem", Math. Ann. 248. |
| Scholarpedia, Vasiliev-Pavlov, Gil Rams, Guardia, Robinson, Knill | Read in round 1. Secondary. Used here only to name the claims I check. |

Joins that no program checks:

- J1. Alekseev III Theorem 8 (p 29), with Proposition 15 (p 3-4), Definition 4
  (p 10) and Theorem 4 (p 13), as read. Sorry `alekseev_theorem_8`.
- J2. Alekseev III Theorem 9 (p 38-41), as read: the Sitnikov equation meets
  his conditions 1°-8° with p = 2, for all small e. Sorry `alekseev_theorem_9`.
- J3. The change of units between Alekseev's equation and o3's (Section 1).
  The arithmetic is checked (`units_match_o3`). That I read his units right
  (p 38) is a reading join.
- J4. A hand argument that the two regular phases are exactly 0 and pi
  (Section 3, Q2). It is not checked by a program. Sorry
  `regular_points_exactly_at_zero_and_pi`. Only the half-period form needs it.
- J5. That "floor(x) = m" follows from "2m < 2x < 2m + 2" for whole m. This is
  one line by hand. The program shows the two strict inequalities.
- J6. The H1-H4 report (Section 4) joins the pages read to o3's list by hand.

## 1. The equation and the units

o3: z'' = -z / (z^2 + r(t)^2)^(3/2), r(t) = (1 - e cos E)/2, E - e sin E = t.

Alekseev III, p 38, eq. (191) and Theorem 9: total mass of the primaries 1, the
larger semi-axis of each primary's orbit 1, period 2 pi, so the gravitational
constant is 8. Each primary is at distance r_A(t) = (1 - e^2)/(1 + e cos phi(t))
= 1 - e cos t + ... from the centre. The planetoid moves on the axis by

    x'' = -8 x / (x^2 + r_A(t)^2)^(3/2).

Note r_A = (1 - e^2)/(1 + e cos phi) is exactly 1 - e cos E. Put x = 2z and
r_A = 2r. Then 2 z'' = -16 z / (8 (z^2 + r^2)^(3/2)), so o3's equation holds,
with o3's r and the same time. Checked: `units_match_o3`. Alekseev's escape
speed at e = 0 is v = 4 (v^2/2 = integral of 8x/(x^2+1)^(3/2) = 8). In o3's
units it is z' = 2, as in o3. Same normalisation as o3. No change.

Alekseev's tau = 0 is the time when phi = 0. There r_A = 1 - e, its least
value: the primaries are at pericentre. tau = pi is apocentre.

Sitnikov 1960 uses general mass M, semi-axis R and any e != 0 (p 303).

## 2. Theorem T as Alekseev states it

Alekseev studies x'' = -Q(x, t) with Q odd in x and 2 pi periodic in t,
under conditions 1° to 8° (p 1-2, p 18). The section is the plane Phi of
pairs (v, tau). These are the speed v = |x'| and the time tau of a zero of x,
taken mod 2 pi, used as polar coordinates. S maps a zero to the **next** zero,
of either sign (p 2). The "trace" of a solution is the sequence of all its
zeros (p 29). J = integral over (0, inf) of the averaged force Q_0. For
Sitnikov J is finite (escape is possible). Pi^+ and Pi^- are the curves of
data whose forward (backward) motion is parabolic. A regular point is a
transverse crossing of Pi^+ and Pi^- (Definition 3, recalled p 2).

**Graph (Definition 4, p 10, case J finite).** Its vertices are the
transitions (m, i) with m >= N and i in {1, ..., p}. They also include
entrances and exits, which are speeds v in [0, small]. Every pair of
transitions is an edge: (m, i) -> (m', j) is allowed for all m, m' >= N and all
i, j. Theorem 4 (p 13) says S has a route process isomorphic to this graph.

**Theorem 8 (p 29), read.** Let Q satisfy 1°-8°, with regular points
(v_i, tau_i), i = 1..p. Then for every delta > 0 there exist an open set V in
Phi and an N such that the solutions whose traces lie in V correspond one to
one to the complete paths of the graph. To the path with vertices
a_n = (m_n, i_n) there corresponds a solution whose zeros t_n satisfy

    |t_n - tau_{i_n}| < delta/2   (mod 2 pi),
    |t_{n+1} - t_n - tau_{i_{n+1}} + tau_{i_n} - 2 pi m_{n+1}| < delta.   (171)

If the path begins at an entrance (v, i), then |x'(t)| -> v as t -> -inf. If
it ends at an exit u, then |x'(t)| -> u as t -> +inf. Here v = 0 is parabolic
and v > 0 is hyperbolic. A path may be finite, half infinite or doubly
infinite.

The estimate (171) comes from Proposition 15 (p 3, eq. (104)). Its proof is on
p 4: the standard neighbourhoods U_i can be chosen as thin in tau as one
likes. The constant N depends on delta.

**Theorem 9 (p 38), read.** The Sitnikov equation above, with 2 pi periodic r_A
from (191), "satisfies conditions 1°-8° (the last for p = 2) for sufficiently
small e". So the results apply with J finite. In the proof (p 38-41), 8° comes
from Corollary 12 (p 37). Regular points sit near the simple zeros of a
first-order Melnikov-type integral A(tau). For Sitnikov, A(tau) = -16 sin tau
times a positive integral (192). So its zeros are tau = 0 and tau = pi, and
p = 2. The positivity of that integral is proved by a convexity argument
(p 39-41). I read it, but the OCR lost part of it.

**What follows, in o3's units** (same time, so the same gaps):

- **T (whole periods, uniform error).** There is e0 > 0. For each 0 < e < e0
  and each delta > 0 there is N(e, delta), and every doubly infinite sequence
  of integers n_i >= N is realised. That is, some solution has consecutive
  zeros t_i with |t_{i+1} - t_i - 2 pi n_i| < delta, and every zero lies within
  delta/2 of the pericentre times 2 pi Z. Proof: Theorem 8 with all i_n = 1,
  and Theorem 9. The arithmetic is `same_phase_gap_is_whole_periods`, and
  the assembly is `t_prime_whole_periods`. e0 does not depend on delta:
  Theorem 9 fixes the smallness of e, and Theorem 8 then holds for every delta.
- **Moser's floor form (as quoted in round 1).** Every doubly infinite sequence
  s_k >= N is realised with floor((t_{k+1} - t_k)/(2 pi)) = s_k. Proof: use
  p = 2 and let the zeros alternate between the phases near 0 and near pi.
  On a step 0 -> pi take m = s. The gap over pi is then 2m + (d2 - d1) + err.
  This lies strictly between 2m and 2m + 2 when 2h + delta/pi < 1. Here h
  bounds how far tau_1, tau_2 sit from 0 and pi. On a step pi -> 0 take
  m = s + 1. The gap over pi is 2m - (d2 - d1) + err, strictly between 2m - 2
  and 2m. Both are shown for all real values (`one_to_two_gap_has_floor_m`,
  `two_to_one_gap_has_floor_m_minus_one`; J5 for the floor). This needs
  only that the two phases are near 0 and pi, which Theorem 9 gives. It does
  not need J4. So Moser's form follows from Alekseev, with m(e) = N(e, delta)
  for any fixed delta < pi/2 and h < pi/4 (in time units).
- **Half periods.** For each delta > 0, every doubly infinite sequence of
  integers k_i >= 2N + 1 is realised with |t_{i+1} - t_i - pi k_i| < delta.
  Choose the phases by parity. If k is even, stay at the same phase and take
  m = k/2. If k is odd, switch phase and take m = (k - 1)/2 (0 -> pi) or
  m = (k + 1)/2 (pi -> 0). In each case m >= N (`half_period_symbol_needs_m_at_least_n`).
  This form needs the phases to be **exactly** 0 and pi, which is J4. Without
  J4 the error is delta + 2h instead of delta, and h -> 0 as e -> 0 by
  Corollary 12.

## 3. The four questions of the task

### Q1. The value or form of e0

There is no explicit value. Theorem 9 says "for sufficiently small e". Its proof
uses e <= 1/2 for conditions 3°°-6° (p 38: 1/2 <= r_A <= 3/2 and
|r_A'| <= 2e/sqrt 3). Condition 8° comes from a limit as e -> 0 with an o(e)
remainder (Prop 18, eq. (181)-(183); Cor 12). That gives no number. So:

- e0 <= 1/2 is all the proof uses explicitly, and the true e0 of the proof is
  not effective.
- N(e, delta) is also not explicit. It comes from Lemma 9 and Theorem 4 (p 11,
  p 13), through the size of the standard neighbourhoods. I found no formula.
- Round 1 quoted Robinson: the least period of the horseshoe orbits goes to
  infinity as e -> 0. That fits, but I did not find it in Alekseev.

The range "all 0 < e < 1" (Scholarpedia) and "all but a discrete set" (Knill)
are **not** in Alekseev III. Sitnikov 1960 has every e != 0 (p 303), for a
weaker statement: for every sequence S_k there is a solution that passes the
centre infinitely often and after the k-th pass goes farther than S_k (p 303,
p 305-306). That has no shift, no symbol sequence, and no gap law. So the
large-e shift stays open: sorry `shift_for_large_e`.

### Q2. Symbols: whole periods or half periods

Both, in Alekseev. His symbol is a pair (m, i): the whole number of periods m,
and the regular phase i in {0, pi}. The gap is 2 pi m + tau_j - tau_i, up to
delta. With i fixed, the gaps are whole periods. Changing i adds or removes
half a period. o3's "whole primary periods" is the sub-shift with i fixed,
and it is correct as far as it goes. The half-period form needs J4.

Hand argument for J4 (not checked). r_A is even in t, so if x(t) solves the
equation, so do x(-t) and -x(-t). The data (v, tau) of a forward solution become
the data (v, -tau) of a backward one. So h^+(v, -tau) = h^-(v, tau), and the set
Pi^+ ∩ Pi^- is mapped to itself by (v, tau) -> (v, -tau). In Corollary 12 the
regular point near (4, 0) is the zero of a map with non-zero Jacobian at e = 0
(p 38). For small e that zero is unique in a fixed neighbourhood. Its mirror
image is a zero in the same neighbourhood, so it is the same point, and
tau_1 = -tau_1 mod 2 pi. Since tau_1 is near 0, tau_1 = 0. The same argument at pi
gives tau_2 = pi, since -pi = pi mod 2 pi. One gap remains: uniqueness needs the
implicit function theorem to hold uniformly in e. That needs (182)-(183) to hold
up to e = 0 with C^1 control, and I did not check this.

### Q3. The uniform error in "spacing = 2 pi n_i + o(1)"

The right form, as read in Theorem 8:

> for every delta > 0 there is N(e, delta) such that every sequence with all
> n_i >= N is realised with |gap_i - 2 pi n_i| < delta for **all** i.

This is uniform in i and in the sequence. It is a "for every delta" statement,
not an error that tends to 0 along one orbit. The stronger claim is T''. It says
there is one solution for each sequence with |gap_i - 2 pi n_i| -> 0 as
n_i -> inf along that orbit. It is not stated in Alekseev III, since Theorem 8
fixes one delta for all gaps. It stays open: sorry `error_decays_along_one_orbit`.
g8-o should use only the form above. Note that one delta for all gaps
already gives the o3 height law: each peak is 2 (n_i + O(delta))^(2/3)
= 2 n_i^(2/3)(1 + O(1/n_i)).

Round 1 proposed T' with a hand argument that the rectangle shrinks. That
argument is Alekseev's own proof of (104) (p 3-4): U_i is chosen thin in tau,
so |tau(P) - tau_i| < delta/2. Round 1's sorry `gap_error_refinement` is
replaced here by J1.

### Q4. Lower bound only, or also an upper bound

Lower bound only. In the graph for J finite, every pair of transitions
(m, i) -> (m', j) with m, m' >= N is an edge (Definition 4, p 10). There is
no upper bound, so unbounded sequences are allowed. This differs from the
graph for J infinite (Definition 5, p 11), where |m - m'| <= phi(min(m, m'))
limits each jump. Sitnikov is the J finite case (Theorem 9). Finite and
half-infinite paths end at entrances or exits, which give escape and capture
with an asymptotic speed v. The case v = 0 is parabolic.

## 4. Hypotheses H1-H4 as in o3

**H1. Parabolic infinity has stable and unstable manifolds.**
- Alekseev (III p 2, recalling II): Pi^+ = {h^+ = J} and Pi^- = {h^- = J} are
  smooth Jordan curves in the (v, tau) plane when J is finite. h^+ is C^1. These
  curves are the parabolic data. Alekseev uses his own construction, not
  McGehee's.
- McGehee 1973 (Sect. 1 and the Sitnikov section of Sect. 7): with a periodic
  orbit put at infinity, the Poincare map is f = id + p + r. Here Df(0) is the
  **identity** and p is homogeneous of degree >= 2; for these problems it has the
  form (7.3) with K > 0. Theorem 1 makes the parabolic set a real-analytic arc.
  McGehee's Sitnikov section has **all three masses non-zero**, with negative
  energy. So the manifolds exist for m3 > 0. He shows only that; there is no
  shift.
- **Differs from o3:** "eigenvalues are zero" holds for the vector field in
  McGehee's coordinates, whose linear part vanishes. The Poincare map has
  Df = id, with eigenvalues 1. Both say "degenerate". o3 should say which
  object it means.

**H2. At e = 0 the manifolds coincide; for e > 0 they split.**
- Alekseev III p 36 (proof of Prop 18): at e = 0, h^± = v^2/2 does not depend
  on tau. So Pi^+ = Pi^- = the circle v = 4 (z' = 2 in o3's units).
  For e > 0, (181) gives h^+ - h^- to first order in e.
- **Differs from o3:** the section is the map from one zero of x to the next
  (zeros of either sign), on the (v, tau) plane. It is not the time 2 pi map.
  This matches round 1. The content is the same.

**H3. Transversality.**
- Alekseev III Corollary 12 (p 37-38) and the proof of Theorem 9 (p 39-41).
  Each simple zero of A(tau) gives a regular point for small e. For Sitnikov
  A(tau) = -16 sin(tau) I with I > 0, so there are two transverse points per
  period, at tau = 0 and tau = pi.
- **Differs from o3:** there are two homoclinic phases, not one. The
  computation is a first-order (Melnikov-type) expansion in e. Alekseev does
  not use that name.

**H4. The shift with infinitely many symbols.**
- Alekseev III Theorem 4 (p 13), Lemma 9 (p 11), Propositions 15-17
  (p 3-8), Theorem 8 (p 29). The symbol is (m, i). For J finite there is no
  upper bound and no bound on jumps.
- **Differs from o3:** o3 said "the number of periods spent outside the
  strip". Alekseev's symbol is the whole number m in (171), plus the phase
  index i. For fixed i, m is the gap over 2 pi up to delta/(2 pi).

**Positive third mass (o3 Section 5, item 1).** Not in Alekseev I-III (II,
p 511: "will be done separately"). Sitnikov 1960 (p 306) treats m3 < alpha for
oscillation only. His Lemma 3 (closeness of the primaries to Kepler motion on
bounded time windows) is stated without proof there. McGehee 1973 gives the
parabolic manifolds for m3 > 0. The shift for m3 > 0 stays open:
sorry `shift_for_positive_third_mass`.

## 5. The statement g8-o should use

**Theorem T (Alekseev III, Thms 8 and 9; read, not shown here).** Let
z'' = -z/(z^2 + r(t)^2)^(3/2), r = (1 - e cos E)/2, E - e sin E = t.
There is e0 in (0, 1/2] such that for every 0 < e < e0 and every delta > 0
there is an integer N = N(e, delta) with the following property. For every
doubly infinite sequence of pairs (m_i, i_i), with m_i >= N whole and phase
i_i in {0, pi}, there is a solution whose consecutive zeros t_i (i in Z) satisfy

    |t_i - phase_i| < delta/2 (mod 2 pi),
    |t_{i+1} - t_i - 2 pi m_{i+1} - phase_{i+1} + phase_i| < delta.

The phases are the regular points of Theorem 9. They are within h(e) of 0 and
pi, with h(e) -> 0, and they are exactly 0 and pi if J4 holds. Finite and
half-infinite sequences, ended by a speed v >= 0, give escape and capture
orbits. No e0, N or h(e) is explicit.

Special cases g8-o may use, each resting on T: the whole-period form
(`t_prime_whole_periods`), Moser's floor form (`moser_floor_form_from_alekseev`,
m(e) = N), and the half-period form (`t_half_periods`, which also rests on J4).

g8-o must not use any of these: an explicit e0 or N; e not small; m3 > 0;
an error that tends to 0 along one orbit (T'').

## 6. The program

`r2-g8-o-sitnikov-statement.chem.py`. `uv run chemlean` prints the line in
its `# Prints:` comment and ends "not finished (14 theorems; resting 9 on
sorry, 7 on assumptions)". The assumptions are the `given` blocks of the
inequality lemmas. Those lemmas are shown for all real values under their
hypotheses. `--sorries` lists six named sorries:

- `alekseev_theorem_8` (J1, read)
- `alekseev_theorem_9` (J2, read)
- `regular_points_exactly_at_zero_and_pi` (J4, hand)
- `error_decays_along_one_orbit` (T'', open)
- `shift_for_positive_third_mass` (open)
- `shift_for_large_e` (open)

The exact checks without a sorry are `units_match_o3`,
`same_phase_gap_is_whole_periods`, `one_to_two_gap_has_floor_m`,
`two_to_one_gap_has_floor_m_minus_one` and
`half_period_symbol_needs_m_at_least_n`. Round 1's sorries
`moser_shift_small_e`, `alekseev_all_e`, `alekseev_positive_mass` and
`gap_error_refinement` are gone. The first and last are now derived from J1 and
J2. The middle two were misattributions; they are now the open sorries
`shift_for_large_e` and `shift_for_positive_third_mass`.

I did not run the test suite or ruff, as instructed.

## 7. What is left (strictly smaller)

1. J4: check that the implicit function step of Corollary 12 is uniform up to
   e = 0. This needs C^1 control in (182)-(183). Only the half-period form
   needs it.
2. T'': an error that tends to 0 along one orbit. Not needed by g8-o.
3. Large e: find where (if anywhere) the shift is shown for e not small, and
   read it. Alekseev III and Sitnikov 1960 do not show it.
4. m3 > 0: read Alekseev's later work, which part II promises, or another
   source for the shift in the isosceles problem with m3 > 0.
5. Read Alekseev I, Proposition 4 and Theorems 3-4, on which Theorem 8 rests.
   Read the OCR-damaged parts of III p 39-41 against the Russian original.

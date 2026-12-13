# m1o-trip-map-normal-form: a normal form for the one-trip map

Node M1 of `LEAF_B.md`, kind new-math. Status: **reduced, and the statement as
given is ill-posed and wrong in its exponent**. Nothing is proved in full.

What is shown:

- The trip map T of the statement runs through the compact phase, where the
  tide expansion in a/R does not apply. So no remainder (a/S)^(k+1) can hold
  for T as defined, unless a phase-free scattering claim (not shown) is true.
  This part is an argument with a named `sorry`, not a refutation.
- Even for the far legs alone, the exponent k+1 is wrong. The first omitted
  multipole has a nonzero secular part, and the remainder is exactly of order
  (a/S)^(k+1/2) (shown for the first two multipoles, exact arithmetic).
- The corrected statement N_k (section 6) is the far-leg normal form. Its spin
  part at k = 2 follows from the hand Lemma AV of an earlier leaf. The rest is
  a named `sorry`.

## Joins by reading and sources

- Read in full for this task: `LEAF_B.md`, `leaves/README.md`,
  `leaves/m1o-reentry-same-pair-gap-floor.md` (and its `.chem.py`),
  note 105 (all of it), and the head of
  `leaves/s2-transversal-exit-section.md` (first 70 lines).
- Note 108 was read only as far as its section headings (section 5 title).
  I did not read its proof that W(S) is infinite. I use only the claim, from
  `m1o-no-summable-shortcut`, that absolute sums diverge. Notes 49, 50, 51, 92
  were **not opened**. Nothing below rests on them.
- Read: the torque formula `s'/(3c) = T2/R^3 + lam T3/(2 R^4) + error` is taken
  from note 105 section 1 and not re-derived. That it is the right tide is a
  **join by reading**. The Kepler time means of T2 and T3 are recomputed here
  by exact moments in the `.chem.py`. The T2 mean agrees with the formula
  (5/2) a^2 e^2 (N.P)(N.Q) of the earlier leaf (54/125 at e = 3/5).
- HAND JOIN 1: sizes of integrals of R^-m over a leg (section 4). Lemma L and
  Theorem A of `m1o-reentry-same-pair-gap-floor` are used as proved there by
  hand. They inherit its hand joins 1 to 4.
- HAND JOIN 2: Lemma AV (averaging along the Kepler flow) is used from the
  same leaf. Its constants exist by compactness and are not computed.
- Literature: Neishtadt normal forms and Arnold-Kozlov-Neishtadt ch. 5, Fejoz,
  Kozai-Lidov averaging. **Recalled, not read.** Nothing here rests on them.
- The program checks only: the Kepler means of T2 and T3 at a point, and
  exponent arithmetic. Everything else is by hand or a `sorry`.
- No float is used.

## 1. The statement, and what it leaves open

Setting: negative level, angular momentum J, masses fixed, hit floor d, large
section S, pair (i, j) nearest, K = safe launches at R = S (outward crossing).
T = launch -> next launch of the same pair. Claim: for each k there are an
analytic near-identity Psi_k and a phase-free T0_k (Kepler-averaged inner
motion, tide to order R^-k) with |Psi_k T Psi_k^-1 - T0_k| <= C_k (a/S)^(k+1).

Three things are not fixed by the text.

1. **"Near-identity" has no size.** Without a bound on Psi - id the claim says
   nothing. Reason: the inner phase advances by about (S/a)^(3/2) in a trip, so
   Psi may jump by g(w, phi) - g(w', phi') of order |g|. A drift of size
   eps can be hidden in Psi if |g| is of order eps. So a size must be
   stated. The size that Lemma AV forces is S^-3 (section 4). With
   |Psi - id| = O(S^-3) the drift terms of order S^-3/2 and S^-5/2 cannot be
   hidden. I take that as the reading.
2. **What T0_k is.** Take it as the time map over the trip of the averaged
   multipole tides up to the stated order. Its dependence on the outer leg is
   through the outer Kepler elements, not R_max alone. The outer leg has two
   parameters (energy and spin). Two legs with equal R_max and different spin
   have different weights. "Through R_max only" is false; I use the outer
   elements.
3. **"Order R^-k" and "(a/S)^(k+1)".** See section 4. Counting is off.

## 2. T is not a map K -> K, and it is not continuous

The earlier leaf (section 8) already says the inbound crossing is not a launch.
Between the inbound crossing (R' < 0) and the next outward crossing the third
body is inside S. The next outward crossing can appear or vanish at a tangency
(R' = 0), and the assigned far body can switch label. These are the two
discontinuities named in `s2-transversal-exit-section` (read, first 70 lines;
the label jump was found there by review). So T is defined only on a subset of
K, which is not open in general, and an analytic Psi on K for the whole map has
no meaning. The claim needs the domain restricted to an open set where the next
crossing is transversal and the label is stable. That is the third `sorry`
(`next_launch_map_regularity`).

## 3. The compact phase kills the S-scaling

Split T = C o F. F is the far leg, from the launch at R = S to the inbound
crossing at R = S. C is the compact phase from there to the next outward
crossing.

**Fact (read, earlier leaf, Theorem A).** On F everything is perturbative:
|I - I0| = O(S^-3), |A - A0| = O(S^-3/2), the peak M obeys the trip-time bound.
This uses R >= S throughout.

**C is not perturbative in a/S.** The total angular momentum J is fixed, and
the outer spin h obeys mu_o h = |J - m_red s|, with s bounded on the compact
level set. So h is of order one, and the outer pericentre is about
h^2/(2 M0) in the near-parabolic regime (R_max >= S, E_out near zero). It does
not grow with S. In C the third body goes down to R of the order of that
pericentre, which is a number independent of S. There the tide is of relative
size a/p_o, and no power of S small enters. So the effect of C on the binary is
a fixed map C_inf in the limit S -> infinity (the pair's parabolic scattering
map), up to O(S^-3/2) from the far legs. A bound C_k (a/S)^(k+1) -> 0 would force
C_inf to be phase-free, up to the S^-3 size of Psi, as S -> infinity. That is a strong claim and false in the generic scattering picture.

**What is and is not shown.** I do not prove that C_inf depends on the inner
phase. Hence the S-scaling failure is an argument, not a refutation: it is the
named `sorry` `compact_phase_is_not_removable_by_averaging`. Conversely, if
p_o >> a, averaging over the inner phase in C holds with error exponentially
small in (p_o/a)^(3/2), and the effect is a power series in a/p_o. So the
correct compact claim has remainder (a/p_o)^(k+1), not (a/S)^(k+1). The
hypothesis p_o >> a is not in K as defined, since K only asks a safe launch.
For equal masses and small a/p_o this is the hypothesis of the circular launch
leaf (`m1o-equal-mass-circular-launch`, not re-read).

## 4. The exponent on the far legs is k + 1/2, not k + 1

**Size of a leg integral.** For m >= 3 let L_m = integral of R^-m dt over the
far leg. On the leg R >= S and the radial time law is that of a radial
Kepler arc. By Theorem A (read), |R'| >= sqrt(2 gamma (1/R - 1/M_T)), and by
Lemma L (read) the time spent in [S, 2S] is at least S^(3/2)/sqrt(2 Gamma) on a
radial launch. So

    (2S)^-m S^(3/2) / sqrt(2 Gamma)  <=  L_m  <=  C_m S^(3/2 - m).

The upper bound is HAND JOIN 1 (it is the bound of Theorem A for m = 3, and the
same integral in z for other m). So L_m is of exact order S^(3/2 - m) on the
radial family. The multipole j has weight R^-(j+1). So its effect is of order
S^(3/2 - (j+1)) = S^-(j - 1/2) (checked as exponent arithmetic in
`order_of_the_far_leg_effect_of_multipole_j`): j = 2 gives S^-3/2, j = 3 gives
S^-5/2.

**Secular parts are nonzero.** Quadrupole: the mean z torque of T2 is
(5/2) a^2 e^2 (N.P)(N.Q), which is 54/125 at e = 3/5, N = (3/5, 4/5). This
is `quadrupole_mean_matches_the_secular_spin_rate`. Octupole: with the same
orbit and direction, the mean z torque of T3 is **-498/625**, not zero
(`octupole_secular_torque_does_not_vanish`). The octupole spin rate carries the
factor lam = alpha - beta, so it is nonzero for unequal inner shares. The
pair of means at a second direction (5/13, 12/13) is not proportional to the
first (`octupole_mean_is_not_a_multiple_of_the_quadrupole_mean`), so the
octupole term is not a rescaling of the quadrupole term. (For equal masses
lam = 0 and the next nonzero term is the hexadecapole, j = 4, order S^-7/2; see
`m1o-equal-mass-octupole-vanishing`, not re-read.)

**Nothing absorbs it.** After averaging the quadrupole, the oscillatory part is
the boundary term [w G] of Lemma AV, of order S^-3 (read). That is smaller
than S^-5/2 by S^-1/2. So Psi - id = O(S^-3) cannot hide the octupole drift of
order S^-5/2 (`oscillatory_boundary_term_is_of_order_s_minus_3`).

**Conclusion.** Keep multipoles j <= k. The first omitted multipole is j = k+1,
of exact order S^-(k + 1/2) when its secular coefficient is nonzero
(`truncation_after_multipole_k_leaves_order_k_plus_half`). So the remainder
cannot be (a/S)^(k+1) for such k, on the radial family of Theorem B.

Reading in potential order ("tide to order R^-k" means the potential R^-k, so
the quadrupole is k = 3): the first omitted potential R^-(k+1) is multipole
j = k, effect S^-(k - 1/2). The claim (a/S)^(k+1) is again too strong, by 3/2.
For k = 3 (quadrupole kept) the true remainder is S^-5/2 against the claimed
S^-4. Both readings fail for the same reason. For k = 2 (no tide kept) the
quadrupole drift S^-3/2 is claimed away to S^-3: false, since the drift is not
in Psi - id.

(This is a statement about the generic coefficient. The exponent k + 1/2 holds
for each k at which the secular part of the next multipole is nonzero. I have
checked this only at j = 2 and j = 3.)

## 5. What the leaf of the same pair already gives for k = 2

For the spin component, `m1o-reentry-same-pair-gap-floor` section 6 steps 1 to 4
is a hand normal form for the quadrupole: by Lemma AV the oscillatory part
costs O(S^-3), the octupole and higher remainder is O(S^-5/2), and the outer
direction turns by only O(S^-2). So for the spin on F:

    Delta s = (quadrupole average) + O(S^-5/2),   Psi - id = O(S^-3).

This is the case k = 2 of N_k below, for one component. The other components
(I, A, outer elements) and the C^1 dependence on K are not covered. The energy
I changes by only O(S^-3) (exact identity, read) and A by O(S^-3/2) with the
secular rate not computed in this leaf.

## 6. Corrected statements

**N_k (far-leg normal form, open).** Fix level, J, masses, d. Let K_ret be the
launches of Theorem A (S >= S_0) with trip time and peak bounded and transversal
return, R'^2 >= rho^2 at the crossing. F: launch -> inbound crossing. For each
k >= 2 there are Psi_k analytic, Psi_k - id = O(S^-3), and F0_k, the time map of
the averaged multipole tides j <= k, with the outer legs described by their
outer Kepler elements, such that

    |Psi_k F Psi_k^-1 - F0_k| <= C_k S^-(k + 1/2)   uniformly on K_ret,

with the inner phase absent from F0_k. The exponent is sharp for each k at
which the multipole k+1 has a nonzero secular part. Proved: not in general.
Argued: spin, k = 2 (section 5). Named `sorry`: `far_leg_normal_form_to_every_order`.

**N_k^C (compact phase, open).** If the outer pericentre p_o satisfies
p_o >= lambda a with lambda large, then the same holds for C with remainder
C_k (a/p_o)^(k+1), up to terms exponentially small in (p_o/a)^(3/2), and the
fast phase eliminated. Without p_o >> a, C does not factor through a phase-free
map (section 3, argument only).

**Domain.** T is defined on an open subset of K (section 2) and T maps into
launch data only after the S2 passage is shown safe.

## 7. What this does for M1

The point of the lemma was to carry errors in a normal form, not as
accumulated |Delta eps|. Two things survive:

1. The per-trip effect of the far legs is a definite averaged map F0_k with
   sharp remainder. That is the structure that leaves 3 and 4 can use.
2. The remainder does not decay faster than S^-(k + 1/2), so for a fixed k the
   remainder is not the S^-(k+1) of the statement. It still sums badly over
   unbounded returns (see `m1o-no-summable-shortcut`). The normal form helps
   only if the accumulated map F0_k has a structural property (a conserved
   quantity or a Lyapunov function), and that is not shown here.

## 8. Sublemmas left, in order of use

1. `far_leg_normal_form_to_every_order` (N_k): all components, all k, C^1 in K.
2. `compact_phase_is_not_removable_by_averaging`: prove or refute that the
   parabolic scattering map of the pair depends on the inner phase at
   order one, for a stated pair of masses. A single exact example settles it.
3. `next_launch_map_regularity`: the open domain of transversal next
   crossings with a stable label, and T analytic there.
4. The nonzero secular coefficient of every multipole j >= 4 (needed only to
   say the exponent k + 1/2 is sharp for all k, and not only for j = 2, 3).

## Checks run

```sh
uv run chemlean three_bodies/leaves/m1o-trip-map-normal-form.chem.py
uv run chemlean --sorries three_bodies/leaves/m1o-trip-map-normal-form.chem.py
```

Nine theorems: six pass outright, three rest on a named `sorry` (sublemmas 1 to 3
above). The full test suite and ruff were not run.

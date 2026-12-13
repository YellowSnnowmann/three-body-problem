# r2-g3-s2-caseII-trip-energy-exchange: what the step u_{n+1} - u_n can give

Serves g3-s2. Kind: new-math.

**Status: reduced, with the candidate structure refuted as stated.**

- The claim "u_{n+1} - u_n = Delta_n" is a definition, not a law (section 1).
- "Some sign or structure of Delta_n gives inf u_n > 0 for every no-escape orbit" is the same
  statement as Q_II of `r2-g3-s2-caseII-restated-trichotomy`. It is open (section 2).
- No step-local sign law exists (section 3, hand join on time reversal).
- The twist-map proposal is ill-posed in two ways (section 6): the return map is four-dimensional,
  and a separating circle bounds only what lies above it.
- Three strictly smaller statements are proved (sections 4 and 5): a rate theorem, its sharpness,
  and a coboundary theorem that does give a margin. The coboundary hypothesis is the exact form of
  the structure that is needed. Whether it holds is open.

Check: `r2-g3-s2-caseII-trip-energy-exchange.chem.py` (14 theorems, 3 named `sorry`).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g3-s2-caseII-restated-trichotomy.md` (all) | **read.** Bounds (U), (L), Theorem T, Q_II. |
| `m2-frozen-reduces-to-M1.md` (all, section 5 for the start) | **read.** The numbers of section 5 are checked there. Not recomputed here. |
| `m1o-no-summable-shortcut.md` (all) | **read.** |
| `m1o-reentry-same-pair-gap-floor.md` (header, section 1) | **read in part.** The exponent 3/2 is taken from the header, not re-derived. |
| `r2-g2-m1-moser-trapping-planar.md` (sections 1 to 3) | **read.** Used for the adversary of section 6. |
| `r2-g2-m1-energy-adiabatic-defect.md` (header) | **read (header only).** Used for the leg coboundary. |
| `r2-g2-m1-planar-slow-reduction.md` (header) | **read (header only).** Used for the dimension count. |
| Note 107, 108 | not opened. The per-trip bound C R^-3 is taken from the m1o leaf as a hypothesis. |
| Subtree H | not read. |
| Kepler map, Sitnikov, Alekseev, Moser twist theorem | **not read.** Named in remarks only. Nothing rests on them. |

No outside paper. No float is used.

Joins that no program checks:

1. **J-T.** Theorem T and bounds (U), (L) of the trichotomy leaf. Those are conditional on its own
   joins J1 to J4. I did not re-prove them.
2. **J-rev.** The time reversal of the three-body flow maps the turn map Phi to its inverse
   (rho Phi rho = Phi^-1) and keeps u. Named `sorry` `the_reversing_symmetry_of_the_turn_map`.
3. **J-p.** The rate theorem for a general exponent p. Only p = 3 is run in chemlean. Named `sorry`
   `the_rate_theorem_for_a_general_exponent`. The chord bound is written out in section 4.
4. **J-leg.** That the first-order change of u over one outer leg is a difference of a state
   function (the dressed margin). Read from the header of the adiabatic-defect leaf. Not rechecked.
5. **J-dim.** The dimension count in section 6, read from the header of the planar-slow-reduction
   leaf (its item F1).
6. **Open.** `the_compact_passage_exchange_is_a_state_coboundary`. This is Q_II.

`--sorries` lists exactly three: J-rev, J-p and the open one.

## 0. Setting

The frozen Case II setting of `r2-g3-s2-caseII-restated-trichotomy`: pair {i,j}, far body k,
E = -W < 0 constant, no hit, no final departure, r_ij <= b, turns are local maxima of R beyond
S = max(S1, 6b). Write c = m_k (m_i + m_j) and E_pair for the Kepler energy of {i,j}. At a turn

    u = E_pair - E = Phi - K,       (2/21) c / R <= u <= c / (R - b).        (2)

(2) is the trichotomy leaf. Turn n has radius R_n and margin u_n.

## 1. The step is a definition

E is conserved. So u_n = E_pair(n) - E, and

    u_{n+1} - u_n = E_pair(n+1) - E_pair(n) =: Delta_n.

Also the outer energy E_out = K - Phi = E - E_pair equals -u at a turn. So u_n is the binding
energy of the outer orbit, and Delta_n is minus the change of E_out. This is
`the_step_is_the_pair_energy_change`. It says that Delta_n is the net energy given by the outer
orbit to the pair. There is nothing to prove, and nothing in it gives a sign.

Where does Delta_n come from? The step from turn n to turn n+1 has three parts: the outward leg
past S, the compact passage (R < S) and the inward leg. Over a leg the pair is nearly Kepler and
the change of u is small. Over the compact passage nothing small is known:

    |Delta_n| < c / (S - b)       (all that (2) gives; `a_step_is_bounded_only_by_the_range_of_u`)

because both u_n and u_{n+1} lie in (0, c/(S - b)]. That is of the size of u itself. So a bound
"Delta_n is of order R_n^-3" holds, if at all, for the legs only. Whether it holds for the whole
step is the compact-passage question S2 of `LEAF_B.md`. I take it as a hypothesis where used, and
say so.

## 2. The lemma is Q_II

By Theorem T of the trichotomy leaf: inf_n u_n > 0 iff sup_n R_n < infinity iff the orbit is
bounded (kind B). So

> "inf_n u_n > 0 for every Case II orbit with no escape"

is word for word "kind O is empty in Case II", which is Q_II. A "sign or structure of Delta_n" is
a way to prove it, not a different claim. The task asks for the structure. The rest of this file
says what structure would do, and what is known not to.

What is known not to work, with the status of each:

- **N1. Sums of independent error classes** (`m1o-no-summable-shortcut`, read). If the step is
  only known to satisfy c R^-p <= |d_n| <= C R^-3 with signs free, then d_n = -C R_n^-3 and
  R_n^3 = n + n0 gives u_n -> -infinity. Conditional on the abstract class, as that leaf says.
  Section 4 shows what changes when R_n is tied to u_n.
- **N2. Same-pair re-entry floor** (`m1o-reentry-same-pair-gap-floor`, header read). For equal
  masses the sharp loss of the gap floor over one re-entry is of order S^-3/2, not S^-2. A margin
  taken from that floor loses R_n^-3/2 per trip. That is a larger loss than R_n^-3, so it is not
  better than N1 for this purpose. I did not re-derive it, and it is a different margin (a gap
  floor, not u).
- **N3. The diameter bound of note 107.** False when escape is possible (section 5 of
  `m2-frozen-reduces-to-M1`, an exact escaping start). It cannot be used for orbits with a
  final departure, and the leaf here is only about orbits without one.

## 3. No step-local sign

**Claim.** Suppose Phi is the turn map (state at turn n to state at turn n+1) and there is a
reversing involution rho of the turn section with rho Phi rho = Phi^-1 and u o rho = u. Then for
each state x with a next turn,

    Delta(rho Phi x) = -Delta(x).

*Proof.* Phi(rho Phi x) = rho Phi^-1 Phi x = rho x. So u(Phi rho Phi x) = u(rho x) = u(x), and
u(rho Phi x) = u(Phi x). Hence Delta(rho Phi x) = u(x) - u(Phi x) = -Delta(x). The algebra is
`reversal_turns_a_step_into_its_negative`. QED, up to J-rev.

So a step with value D is always paired with a step with value -D, and the paired state is a
state of the same kind (same E, same masses). If Delta >= 0 on all states then Delta = 0
(`a_one_signed_law_forces_zero_step`). Two consequences.

- No law "every step is >= 0" (u never falls) and no law "<= 0" holds for steps of all states
  with a next turn. Any sign structure has to refer to the whole future of the orbit (such as
  "no escape"), and cannot be a one-step law.
- A sign law can hold along an orbit only because of where the orbit has been. That is
  an invariant set, not a one-step property.

The reversed state is a valid start of the same kind only if its own future has no final
departure. The claim above is for one step, so it does not use the future. It shows that one-step
information cannot be one-signed. It does not show that a given orbit cannot have Delta_n >= 0 for
all n.

Remark (not proved). Delta not identically 0 is expected from the quadrupole drift of the
secular leaves. I did not show an exact nonzero Delta here.

## 4. A rate theorem, and why it does not give a margin

Hypothesis (D): there is C > 0 such that at every turn, for the **whole step** (compact passage
included), the loss is at most cubic in u:

    u_{n+1} >= u_n - C u_n^3,    and  C u_n^2 <= 1/2.        (D)

How (D) comes from the per-trip bound: if |Delta_n| <= C_d R_n^-3, then by (2)
R_n^-1 <= 21 u_n/(2c), so |Delta_n| <= C_d (21/(2c))^3 u_n^3. Put C = C_d (21/(2c))^3. The
condition C u_n^2 <= 1/2 holds for S large, since u_n <= c/(S - b) by (2). Note (D) is one-sided:
it controls only the loss.

**Theorem R (p = 3).** Under (D), for all n,

    u_n^-2 <= u_0^-2 + 6 C n.        so   u_n >= (u_0^-2 + 6 C n)^(-1/2) > 0,
                                          R_n <= b + c (u_0^-2 + 6 C n)^(1/2).

*Proof.* Put x = C u_n^2 in (0, 1/2]. (D) gives u_{n+1} >= u_n (1 - x). On [0, 1/2] we have
(1 - x)^2 (1 + 6x) >= 1: the left side minus 1 is x (4 - 11 x + 6 x^2) = x (1 - 2x)(4 - 3x) >= 0.
Hence u_n^2 <= u_{n+1}^2 (1 + 6 x), that is u_{n+1}^-2 <= u_n^-2 + 6 C
(`the_cubic_step_loses_at_most_six_C_in_inverse_square`). Induction on n gives
`the_inverse_square_grows_at_most_linearly`. The last bound is (2): R_n <= b + c/u_n. QED.
Checked in chemlean (algebra and induction), up to J-T.

So (D) gives: u_n stays positive for ever, and the turn radii grow at most like sqrt(n). Compare
N1: in the abstract class with free R_n the margin can become negative. When R_n is tied to u_n,
the margin cannot cross zero. That is new, and it is the reason the cubic loss matters.

**Theorem S (sharpness).** The step u_{n+1} = u_n (1 - C u_n^2) satisfies (D) with equality of
the loss, and u_{n+1}^-2 >= u_n^-2 + 2 C, so u_n^-2 >= u_0^-2 + 2 C n and u_n -> 0.
Proof: (1 + 2x)(1 - x)^2 = 1 - 3x^2 + 2x^3 <= 1 for 0 <= x < 1
(`the_extreme_step_is_in_the_class_and_has_cubic_loss_exactly`, then the induction
`the_inverse_square_of_the_extreme_orbit_grows_at_least_linearly`). QED.

So **(D) alone cannot give inf u_n > 0.** The class (D) has a member with u_n -> 0 like n^-1/2.
This is a statement about the abstract class. I do not claim that the three-body flow realizes
the extreme member. It says that a bound of size R^-3 on each step needs a second ingredient.

**General exponent (hand, J-p).** If the loss is at most C u^p with p > 1 and C u^(p-1) <= 1/2,
then u_n^-(p-1) <= u_0^-(p-1) + 2 (2^(p-1) - 1) C n. Proof: (1 - x)^-(p-1) is convex, so on
[0, 1/2] it lies under its chord, 1 + 2 (2^(p-1) - 1) x. Then as above. So u_n is at least a constant times n^(-1/(p-1)). For p = 3 the exponent is 1/2. For the leg residual p = 9/2 of the adiabatic-defect
leaf (header read) it is 2/7. In every case R_n = O(n^(1/(p-1))) and no margin: a loss that is a
power of u, repeated n times, never gives a constant floor without a sign.

## 5. The structure that does give a margin

**Theorem C.** Suppose there is a function G of the turn state, with |G(x)| <= C u(x)^3,
such that the step is a difference of G along the orbit:

    u_{n+1} - u_n = G(x_{n+1}) - G(x_n)  for all n,   and  C u_n^2 <= 1/2.

Then w = u - G is the same at all turns, and inf_n u_n >= u_0/3 > 0. The orbit is bounded.

*Proof.* w_0 = u_0 - G_0 >= u_0 (1 - C u_0^2) >= u_0/2. At turn n, u_n = w_0 + G_n >= w_0 - C u_n^3,
so u_n (1 + C u_n^2) >= w_0 >= u_0/2. Since 1 + C u_n^2 <= 3/2, u_n >= u_0/3. QED
(`a_state_coboundary_gives_a_margin`, algebra only). By Theorem T the orbit is of kind B.

This is the exact meaning of "Delta_n is a gradient". The function G must be a function of the
state at the turn, with the size of the step. The word "coboundary" alone is empty: for any
orbit, u_n - u_0 is a difference of G_n := u_n - u_0, and this G is not small
(`without_a_state_function_every_orbit_is_a_coboundary`). Nothing is shown by it.

**What is known about the first-order part.** The adiabatic-defect leaf (header read) says: on one
outer leg the nearly conserved part of the margin is I - g, with g a function of the inner phase at
the two ends, so the first-order drift per leg is a coboundary g_E - g_L of size S^-3, and a
residual of S^-9/2 per leg remains. That is the shape of Theorem C at first order. It stops
short of C in two places.

- The residual S^-9/2 per leg does not decay with the peak. So it sums to n S^-9/2 over n legs
  (that leaf, F5). By section 4 with p = 9/2 this gives only R_n = O(n^(2/7)).
- The compact passage is not a coboundary of anything known. There it is not small, by section 1.

So the exact open statement is:

> **Q_exch.** For the full step (outward leg, compact passage, inward leg) in the frozen Case II
> setting, is u - G invariant for a state function G with |G| <= C u^3? Or at least: is there G with
> |G| <= C u^3 so that u_{n+1} - u_n - (G_{n+1} - G_n) is summable in a way that is uniform in n?

Q_exch implies Q_II (Theorem C). It is stronger than Q_II as stated. A "no" to Q_exch does not
give "yes" to O. This is the `the_compact_passage_exchange_is_a_state_coboundary` sorry.

## 6. The twist-map proposal

The proposal: (u, phase) -> (u', phase') is an exact area-preserving twist map above some
threshold, so a separating invariant circle (as in H4) or Birkhoff recurrence gives bounded u.

**(a) The return map is four-dimensional.** In the plane problem, the cross-section of the turn
map is four-dimensional (item F1 of `r2-g2-m1-planar-slow-reduction`, header read). A
two-dimensional (u, phase) map appears only for the normal form at fixed angular momentum
L. The step changes the pair eccentricity, the pair angular momentum and the pericentre argument at
the same order as u itself (the quadrupole term and the swept-angle shift, in the same leaf and in
`r2-g2-m1-moser-trapping-planar` section 2, items I4 and I6). A circle in the (u, phase) plane is
a set of codimension two in a four-dimensional section. It does not separate. In space the section
is larger still. So the candidate statement, "the exchange map is an exact area-preserving twist
map", is **ill-posed**: there is no such map unless the other variables are frozen.
The statement "u_{n+1} - u_n is a function of u_n and the outer phase alone" is not shown, and the
dimension count says it should be false.

**(b) The compact passage is not near the identity.** The twist and the Poincare-Birkhoff
machinery need the step to be a small perturbation of a shear. By section 1 the step over the
compact passage is only bounded by c/(S - b), the size of u. (The planar-slow-reduction leaf says
the compact phase "is not near the identity", item I5 of the Moser leaf, read.) The twist model is
a model of the legs, not of the step.

**(c) A circle bounds only what lies above it.** Suppose the model were two-dimensional, exact,
and had an essential invariant circle {u = g(phase)} with min g > 0. An orbit that starts above
it stays above it (the circle separates the cylinder, and the map keeps both ends). So inf u > 0 for
that orbit. An orbit below the circle is not constrained by it. Circles are needed below every
starting point. That is a statement about a sequence of circles accumulating on u = 0, and it
needs a smallness condition on the kick at every scale of u.

**(d) The zero mean is true in the model and is not enough.** In a two-dimensional exact
symplectic cylinder map, the area between an essential circle and its image is zero. So the mean of
the kick over the image curve is zero. This is the statement that "Delta is a gradient with zero
mean". It holds for each of the maps in the Moser leaf (section 3 there, join J1). And that leaf
gives an orbit of such maps, each exact, each within O(S^-3) of a shear, that leaves any strip
after about S^3 steps, because the phase of the kick is chosen along the orbit. So zero mean
per map gives no bound. A bound needs a **common** structure for the whole sequence of maps. That
is Theorem C's G, one function for all n.

**(e) A model estimate (not a proof).** In a Kepler-map model, the outer period grows like
u^(-3/2), so the twist dT/du grows like u^(-5/2), and a kick of size u^3 has stochasticity
parameter of order u^(-5/2) u^3 = u^(1/2), which tends to 0 as u -> 0. The exponent arithmetic is
in the program (`the_kepler_map_stochasticity_exponent`). So the legs, as a model, become
more integrable as u -> 0, which is the picture behind the "perhaps" for circles. It does not
include the compact passage, and the Kepler map is not read. This is a remark, not a lemma.

**Verdict on the candidate.** The statement "the exchange map is an exact area-preserving twist
map in a region u > threshold, so that H4 or Birkhoff gives bounded u" is refuted as stated by
(a) and (b). The version that survives is Theorem C, with G a state function and the whole step.

## 7. Birkhoff recurrence

The proposal also mentions Birkhoff recurrence. A finite invariant measure for the turn map (if one
existed on the region u <= u_max) gives, by Poincare recurrence, that almost every orbit returns
near its start. This gives liminf R_n < infinity along the orbit, which is the hypothesis "no final
departure" already used. It does not give sup R_n < infinity. A recurrent orbit can have u_n small
at some turns (the set u < e has positive measure and a recurrent orbit may visit it). So recurrence
does not bound u. It is consistent with kind O. This is by reading of Theorem T, and the invariant
measure itself is not shown to exist for the turn map.

## 8. What remains

| Item | Status |
| --- | --- |
| u_{n+1} - u_n = Delta_n | definition. Checked. |
| lemma = Q_II | Theorem T of the trichotomy leaf, by reading. |
| step bounded only by c/(S - b) over a compact passage | checked (algebra) |
| no step-local sign | proved up to J-rev |
| rate theorem (D) => u_n >= (u_0^-2 + 6 C n)^-1/2 | proved for p = 3 in chemlean; general p hand |
| (D) alone does not give a margin | proved in the abstract class (sharpness) |
| state coboundary with |G| <= C u^3 => u_n >= u_0/3 | proved, algebra checked |
| the coboundary for the full step (Q_exch) | **open** |
| twist-map candidate | refuted as stated (dimension, compact passage) |
| Birkhoff recurrence | does not bound u |

**Smaller precise statements, ranked.** (1) Q_exch for the legs with the residual
summed by a second-order state function (so that the leg gives a coboundary to every order that
matters). (2) A bound of the compact-passage exchange as a function of the pericentre: if it
were a state coboundary with G = O(u^3) for pericentre above some level, Theorem C applies to those
trips; trips with lower pericentre are the S2 case. (3) Whether (D) can be strengthened by
reversing the sign: with the exact symmetry of section 3, a loss of -C u^3 at a state pairs with
a gain +C u^3 at the reversed state. A closed invariant set under rho on which the loss is
dominated by the gain would give a margin. That is not shown.

Honest summary: nothing here shows Q_II. The step has no sign by itself. The exact condition that
would make the lemma true is Theorem C, and the truth of that condition for the full step,
including the compact passage, is the same open question as Q_II.

## 9. Checks

~~~sh
uv run chemlean three_bodies/leaves/r2-g3-s2-caseII-trip-energy-exchange.chem.py
uv run chemlean --sorries three_bodies/leaves/r2-g3-s2-caseII-trip-energy-exchange.chem.py
~~~

The first runs with no false claim. `--sorries` lists three: `the_reversing_symmetry_of_the_turn_map`,
`the_rate_theorem_for_a_general_exponent`, `the_compact_passage_exchange_is_a_state_coboundary`.

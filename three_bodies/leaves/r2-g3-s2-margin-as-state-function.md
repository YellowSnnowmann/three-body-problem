# r2-g3-s2: the margin as a state function

Serves node S2 (infinite compact tail, with M2). Kind: new-math. Program:
`r2-g3-s2-margin-as-state-function.totum.py` (16 theorems, 3 named sorries, `--sorries` lists them).

**Status: reduced. The claim as stated is ill-posed.** In one reading it is empty, in the
other it is only half true. What is true is shown below: the margin is an exact state function,
so no per-switch loss has to be *estimated*; but the question is then exactly "find a forward
invariant set inside {u >= eps}", and that is the original problem again, not a smaller one.
No state in the closure with u = 0 is joined to an orbit that stays compact (named sorry).

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `leaves/s2-switch-certificate-carry.md` section 4 | read in full. Source of the additive-loss picture. |
| `leaves/m1o-no-summable-shortcut.md` | read (sections 1 to 3). Its impossibility is relative to an abstract class, which the state-function view leaves. |
| `three_bodies/the_end_state.totum.py`, docstring | read in full. Used: the margin u, and the Liouville remark that no J is a funnel (quoted by reading, section 5). |
| `leaves/m2-turn-margin-formula.md` section 1 | read. Source of the exact split u = U - T. |
| `leaves/s2-hysteresis-dwell-time.md` | read via `s2-switch-certificate-carry.md`. The rule is taken as there. |
| Any outside paper | none used. |

Hand joins:

* J1. Jacobi split E = E_P + T - U (textbook; checked only as an identity in the chem file).
* J2. The state is (x, label P). The label is part of the state; u is continuous in x for a fixed label.
* J3. I about the centre of mass satisfies M I = sum over pairs m_a m_b r_ab^2 (textbook). Used only for D(S) in section 2.
* J4. Liouville for the hybrid flow (named sorry, section 5).
* J5. Closure of a labelled orbit is forward invariant (named sorry, section 4).

No float run is used as proof. One float run is mentioned as evidence in section 3.

## 0. Definitions

G = 1, E = -W < 0, masses m_i, m_j, m_k, P = (i, j) the label, k the far body.
M_P = m_i + m_j, mu = m_i m_j / M_P, mu_k = m_k M_P / M, w = v_i - v_j, r = x_i - x_j.

    E_P = (1/2) mu |w|^2 - m_i m_j / |r|
    T   = (1/2) mu_k |rho'|^2          rho = x_k - (centre of the pair)
    U   = m_k ( m_i / r_ik + m_j / r_jk )
    u   = E_P - E = E_P + W = U - T                                     (1)

(1) is exact: chem `the_margin_is_the_pair_energy_plus_the_binding`, `the_margin_is_the_far_pull_minus_the_far_motion`.
So u is a function of the state (x, v, label). It is not a sum of anything.

## 1. What the claim says, and why it is not a statement

Claim: on a forward invariant compact Omega (gaps >= d, I < S), inf_Omega u > 0 iff u is
bounded below by a function of W and sup T over Omega.

**Reading A (the function may depend on Omega).** Take the constant function
F = inf_Omega u. Then "u >= F" is true by definition and "F > 0" is the left side. The two sides
are the same sentence. Nothing is learned. The "iff" holds and is empty.

**Reading B (F is one fixed function of W, sup T, the masses, d, S).** Then:

* (sufficient, proved) By (1), U >= U_min(S) on Omega, where U_min = m_k M_P / D(S), D the
  largest gap allowed by I < S. Then

        u >= U_min(S) - sup_Omega T.                                   (2)

  Positive if sup T < U_min. (chem `a_bound_from_the_pull_and_the_motion_is_only_sufficient`.)
  Size: M I = sum m_a m_b r_ab^2 (J3) gives r_ab^2 < M S / (m_a m_b) <= M S / m_min^2, so
  D(S) = sqrt(M S) / m_min is enough.
* (necessary, false) A positive margin does not force sup T < U_min. U is large when the far
  body is near the pair, and T is then large too. u >= eps asks only T <= U - eps **pointwise**.
  Both can be far above U_min. So no function of (W, sup T) of the form (2) is necessary.
* (W alone) By E_P >= -m_i m_j / g (kinetic part is not negative), u >= W - m_i m_j / g, g the
  gap of P. This is positive only for g > m_i m_j / W, a *wide* pair. A compact tail has g close
  to d, so W gives nothing there. (chem `a_bound_that_uses_only_the_binding_needs_a_wide_pair`.)
* (circular) sup_Omega T is a property of Omega. In the tail it is as unknown as inf u.

**Corrected statement (proved).** For an orbit with all gaps >= d and I < S forever, let
e(t) = u(x(t), P(t)) and let c_k be the actual change of u from launch k to launch k+1. Then

    e_n = e_0 - (c_0 + ... + c_{n-1})     exactly,                       (3)

(chem `the_actual_losses_telescope_to_the_state_function`), so

    inf_n e_n > 0   iff   sup_n (c_0 + ... + c_{n-1}) < e_0.             (4)

The right side asks only that the partial sums of the **signed** losses stay below e_0 - eps.
It does not ask the sum of |c_k| to converge. Example: e_n alternating 3/2, 1/2, 3/2, ...
has inf e = 1/2 > 0 and sum |c_k| = N after N steps (chem
`a_margin_can_stay_positive_with_losses_that_do_not_sum`, exact, 2000 terms; the sum of the
absolute losses is plainly N for all N). So **summability of the losses is sufficient, not
necessary**, and the answer to "is loss summability required" is no, in this sense: what is
required is (4).

## 2. The trap lemma, and its converse

**Lemma T (trap).** Let Omega be a set of labelled states, forward invariant under the
hysteresis flow, with u >= eps on Omega. Then every state of an orbit that starts in Omega has
margin >= eps at every later time, in particular at every launch. No loss is summed.

*Proof.* The margin at time t is u of the state at time t, which is in Omega. []
(Finite check only in the chem file; the lemma is one line.)

**Converse C.** If an orbit has inf_t u > 0, then Omega = closure of its labelled forward orbit
is compact (gaps >= d and I < S bound it), contained in {u >= inf u} (u is continuous in x for a
fixed label and labels are discrete, so the infimum over the closure equals that over the
orbit), and is forward invariant **provided** the flow of the hybrid system is semicontinuous on
the closure. Named sorry `the_labelled_closure_of_an_orbit_is_forward_invariant`: at a grazing
state g_P = h g_min exactly, the limit of the flows need not be the flow of the limit.

**What this shows.** Lemma T and Converse C make "uniform margin along the orbit" and "orbit
lies in an invariant Omega inside {u >= eps}" the same statement (C needs J5). So "the infinite tail reduces to
finding Omega" is true and gains nothing: finding Omega is already the tail question.
This is the honest answer to the request. The additive-loss picture is an artefact of a *method*
(Lipschitz chain); the state-function picture is the same fact written without a method.

## 3. u = 0 does occur in the region, and the all-times form is too strong

**Exact state with u = 0.** Equal masses 1, G = 1. Positions (0,0), (1,0), (2,0). Velocities
(-1/2, 0), (-1/2, -1), (1, 1). Label P = (1, 2), far body 3. Checked exactly (chem
`an_exact_state_with_zero_margin_and_a_wide_enough_floor`): momentum 0, centre of mass (1, 0)
(at rest is not needed for u), gaps 1, 1, 2 so every gap >= 1 and the pair (1, 2) is a nearest
pair (tied with (2, 3), allowed by the rule), E = -3/4, T = U = 3/2, so **u = 0**. The same
positions with the far body at rest relative to the pair centre have u = 3/2 > 0, so u crosses
zero inside the region {E = -3/4, gaps >= 1}: the zero set is a hypersurface, not an edge.

**What is not shown.** That an orbit through this state, or an orbit approaching it, keeps
all gaps >= d and I < S for all t. T = U means the far body has non-negative energy about the
pair at that moment. It would have to be flung back by a later encounter. Named sorry
`an_orbit_through_a_zero_margin_state_stays_compact`. So the request "give a state in the
closure with u = 0 and an orbit approaching it" is **only half answered**: the state, not the
orbit.

**Evidence, not proof.** A float run over 300 random equal-mass planar starts with E < 0 (steps
cut when a gap passes 12 or falls below 1/100) found u < 0 on the compact part of the run for
one start (u about -1.4 at gap 0.08). That orbit is a transient and is not claimed bounded.
Two other runs, with the figure-eight (exact period 6.3256, 7 hysteresis switches, h = 1.002) and
the Pythagorean 3-4-5 start up to t = 40, had u > 0 at all sampled times (minima 1.04 and 5.9).
So u >= eps at all times is not impossible on a periodic orbit, and is not automatic.

**Consequence for the statement.** The claim takes inf over all of Omega. The mathematics needs u
only at *turns beyond S1* (`the_end_state.totum.py`: STAY iff margin at every turn). Positivity
at all times in Omega is stronger than needed, and the state above shows it is not free. The
right set is the **launch section** Sigma = {states at a turn with R' = 0 beyond S1} inside Omega,
and the right claim is inf over Sigma, not over Omega. Restricting to Sigma loses nothing that
the end state uses, and avoids demanding u >= 0 during close three-body passages.

## 4. Non-vacuous examples of Omega

Two compact invariant sets with u constant and positive (so (1) gives no loss at all):

* **Lagrange, equal masses** (chem `the_equal_mass_lagrange_orbit_has_margin_five_quarters`):
  a = 1, omega^2 = 3, K = 3/2, E = -3/2, E_P = -1/4, so u = 5/4 at every time. All gaps are
  equal, so g_P = h g_min never holds for h > 1: the label never changes.
* **Euler, equal masses** (chem `the_equal_mass_euler_orbit_has_margin_nine_sixteenths`):
  bodies at -1, 0, 1 rotating rigidly, omega^2 = 5/4, E = -5/4, E_P = -11/16, u = 9/16 at every
  time. Gaps 1, 1, 2 are constant, no switch.

Both are the families of the third row of `the_end_state.totum.py` (Lagrange triangle and Euler
line). Hand join: that these rigid rotations exist (textbook; the chem file checks the
centripetal balance as numbers). They show that the claim "inf_Omega u > 0 for some invariant
compact Omega" has instances. They give no Omega through an exact start with no symmetry.

## 5. The honest content: a tangency condition and a Liouville obstruction

**Exact rate.** Between switches E is constant, so du/dt = dE_P/dt. With
w' = -M_P r / |r|^3 + D, where D = A_i - A_j is the far body's tidal acceleration on the pair
(A_i = m_k (x_k - x_i) / r_ik^3), and mu M_P = m_i m_j,

    du/dt = mu w . D.                                                    (5)

(chem `the_rate_of_the_margin_is_the_tidal_power`, scalar form.) No Lipschitz constant, no
Jacobi map. At a switch from P to Q the state does not move, so the jump is

    u_Q - u_P = E_Q - E_P  at that state                                 (6)

(chem `the_jump_of_the_margin_at_a_switch_is_a_difference_of_pair_energies`). It is the
difference of two pair energies at one state, sign included. The "per-switch loss" of the
sibling leaf is (6). It is not estimated, it is read off at the switch surface.

**The precise reduction.** Omega with u >= eps is forward invariant iff
(N1) on {u = eps} in Omega, away from switch surfaces, mu w . D >= 0 (Nagumo, inward or tangent);
(N2) on a switch surface P to Q in Omega, E_Q - E >= eps (so u_Q >= eps after the jump);
(N3) Omega contains the orbit's tail from some time on.
Each is a statement about states. (N1) has no sign in general: at fixed positions and fixed u the
vector w can be replaced by -w (momentum and E_P, T, u unchanged; the spin changes sign),
which flips the sign of (5). So {u >= eps} **alone** is not forward invariant: Omega needs
another kept quantity or phase constraint (the spin of the pair, or a KAM-type invariant). This is a hand
remark, not a chem theorem.

**Liouville obstruction (quoted).** `the_end_state.totum.py` ("What J has to be like", read) says
the motion keeps volume, so a bounded closed set that is never left is never entered either, and
its edge is made of whole motions. For Omega of positive volume: mu(phi_t Omega) = mu(Omega) and
phi_t Omega inside Omega give mu(Omega minus phi_t Omega) = 0, so Omega is invariant up to null
sets. The hybrid version is the named sorry `a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets`
(J4). Consequence: Omega is not found by checking that boxes are carried into boxes. It must be
a union of whole motions, hence level sets of a kept number beyond E and L, as that file says.
For an exact rational start with no symmetry nobody knows how to show membership (that file,
last bullet). So the reduction to Omega is a reduction to a known hard step, not an advance.

## 6. What is proved, and what is left

Proved (exact, hand plus chem):

1. (1) u = E_P + W = U - T, a state function.
2. (2) u >= U_min(S) - sup T, sufficient only; no necessary form in (W, sup T).
3. (3), (4): the loss picture is an identity; summability is sufficient, not necessary.
4. Trap lemma T: no loss summed when Omega is a margin trap.
5. (5), (6): exact rate and exact jump.
6. Two compact Omega with u = 5/4 and u = 9/16 (hand join: existence of the rigid rotations).
7. The exact state with u = 0 in {E = -3/4, gaps >= 1}.

Named sorries (not shown):

* `the_labelled_closure_of_an_orbit_is_forward_invariant`
* `an_orbit_through_a_zero_margin_state_stays_compact`
* `a_forward_invariant_set_of_positive_volume_is_invariant_up_to_null_sets`

**Strictly smaller precise statements left** (none proved here):

* Q1. For a given exact start with E < 0, find Omega: closed, forward invariant, inside
  {gaps >= d, I <= S, u >= eps on Sigma}, containing the tail (N1 to N3).
* Q2. Decide whether N1 can hold for any Omega of positive volume not made of level sets of a kept
  number beyond E, L (the Liouville remark says it cannot be a funnel; not whether it exists).
* Q3. The hybrid-flow semicontinuity at grazing switch states (J5).
* Q4. An orbit approaching the u = 0 state of section 3 that stays compact, or a proof none exists
  with the floor d. If none exists with I < S, then u > 0 would hold on all compact Omega with that
  floor, which would be a theorem about the tail. Nothing here points that way: the float
  evidence of section 3 is for a transient.

Not done: full tests, ruff, `--sorries` on `general_theorem.totum.py` (by instruction).

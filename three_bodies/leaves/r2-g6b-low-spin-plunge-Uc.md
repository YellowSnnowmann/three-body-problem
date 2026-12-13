# r2-g6b-low-spin-plunge-Uc: the low-spin plunge U_c

Leaf `r2-g6b-low-spin-plunge-Uc` (serves G6b-apsidal, residue U_c of
[h77](h77-degenerate-apsidal-cases.md) sec 4, kind new-math).
Program: [r2-g6b-low-spin-plunge-Uc.chem.py](r2-g6b-low-spin-plunge-Uc.chem.py)
(21 theorems, 5 `sorry`, listed in sec 7).

**Status: reduced.** The bound "R is at most a power of S for all later
times under NOHIT" is **not proved**, and the tools of notes 185 to 187
cannot give it. It is probably false on part of U_c (sec 5), but that is
a conditional refutation, not a proof. What is shown is the exact
point-mass picture of the plunge, the reason E and L cannot exclude it,
and a split of U_c into two precise open statements (sec 6).

## Joins made by reading (no program checks them)

1. Units and symbols of note 95 sec 1: G(m1+m2)=1, floor and hit size one,
   K = 1+gamma, rho = lambda/K, L = s + rho h conserved, E = eps + rho B - Psi
   conserved, B = |V|^2/2 - K/R. Read there, not re-derived.
2. h77 sec 4 join 4: K D(launch) = rho T (K - T/2) and p = sqrt(K)/H + O(p^2),
   H^2 = S T. Read from h77, which reads it from note 185 (2).
3. NOHIT means no pair ever reaches distance one (hit size d = 1 in the units
   of note 95). Read from note 186 sec 1 and the general theorem header. I did
   not check how "floor" and "hit" differ in `general_theorem.chem.py`.
4. Outer energy exchange in a slow flyby is exponentially small in P^(3/2).
   Only used as the named `sorry` `first_pass_energy_kick_formula`.
5. The identification of the barrier threshold with P^(3/2) ~ ln S (sec 4)
   uses h_* = exp(-a/p^3) and t_launch ~ T from notes 185 and h77 Prop C.

**Sources and read status.** Read: note 186 sec 1, 2, 6 (part), 7 start;
note 185 sec 1, 2 (part); note 95 sec 1; h77 in full; the README of this
folder; LEAF_B.md sections H, H6 and H7. Quoted only, not read: notes 183,
184, 187 (taken through h77). Textbook, not read and nothing rests on them:
Kepler problem (used in exact form, derived here); Heggie 1975 and Roy and
Haddow 2003 for slow-flyby energy exchange; the Kepler map of Petrosky and
Broucke (named in sec 5 as an analogy only). No outside source was read.

## 0. A correction to the statement of the task

The task writes T = |Y x V|^2 / S^2. That does not match "|Y x V|^2 = ST".
With z = sqrt(S) V and N = Y/S (note 186 sec 1), T = |N x z|^2
= |Y x V|^2 / S, so |Y x V|^2 = S T and, at an apsis (Y.V = 0),
|V|^2 = T/S. I use that. The first form would put |V|^2 = T/S^2 and
change every number below.

Also, H^2 = S T is the squared angular momentum of the third body about
the pair centre. Write

    P = S T / K = H^2 / K          (semi-latus rectum of the outer orbit).

U_c is P <= C0 (ln S)^(2/3) / K, so P is at most a power of ln S. It is not
small and it is not large in the sense of p -> 0 at fixed T.

## 1. The point-mass plunge (exact, in the Kepler model)

Treat the pair as a point of mass such that the relative motion of the third
body has parameter K. Launch at apocentre S (Y.V = 0, |V|^2 = T/S), 0 <= T < 2K.
The program proves, as identities in S, T, K:

* B = T/(2S) - K/S = -K/(2a), with a = K S / (2K - T).
  (`outer_binding_is_minus_K_over_two_a`)
* Pericentre: r_p = 2a - S = S T / (2K - T).
  (`pericentre_distance_is_S_T_over_two_K_minus_T`)
  For 0 < T <= K: S T/(2K) <= r_p <= S T/K
  (`pericentre_within_factor_two_of_the_naive_value`). As T -> 0
  r_p = S T/(2K) (1 + O(T/K)) = (P/2)(1 + O(P/S)). This is the value
  r_p ~ S T/(2K) asked for.
* Consistency: 2 r_a r_p/(r_a+r_p) = S T/K, and r_p^2 v_p^2 = S T with
  v_p^2 = (2K-T)^2/(S T) (`semilatus_rectum_is_h_squared_over_K`,
  `pericentre_speed_squared`,
  `angular_momentum_at_pericentre_equals_launch_value`).
  So v_p ~ 2K/H = 2 sqrt(K/P).
* First return to pericentre, one half period: t1^2 = pi^2 K^2 S^3/(2K-T)^3
  (`half_period_squared_over_pi_squared`). For 0 < T <= K,
  pi^2 S^3/(8K) <= t1^2 <= pi^2 S^3/K
  (`first_return_time_is_between_S_three_halves_multiples`). So t1 is of exact
  order S^(3/2). At T -> 0, t1 = pi S^(3/2)/(2 sqrt(2K)).
* Flyby time r_p/v_p: (r_p/v_p)^2 (2K-T)^4 = (S T)^3 = K^3 P^3
  (`flyby_time_squared_scales_as_P_cubed`). So the time spent near pericentre
  is of order P^(3/2), against an inner period of order 1.

These are statements about the two-body problem. Whether the real three-body
orbit follows it to the first pericentre is the `sorry`
`fall_tracks_kepler_to_first_pericentre` (sec 3).

## 2. Why E and L cannot exclude it

**Angular momentum.** At launch, |L| <= |s0| + rho sqrt(S T) with |s0| = O(1)
(sec 2a). So L is of order 1 up to a factor (ln S)^(1/3), **not** the large
L ~ rho H of the family of 185 to 187 with p -> 0.

2a. (Shown, `squared_spin_is_at_most_the_semi_major_axis` and
`squared_spin_bound_follows`, with the Lagrange identity
`lagrange_identity_in_the_plane`.) For a bound inner pair with e = -eps > 0,
|s|^2 <= r^2 u^2 = 2r - 2 r^2 e <= 1/(2e) = a_inner. The slack is
(1-2re)^2/(2e). The floor gives a_inner in [1/2, 2] at launch when
E <= -1/4 (eps >= -1/r >= -1 and eps <= -1/4 + o(1)).

2b. (Hand, one line.) L = s + rho h is conserved, so at every later time
rho |h(t)| <= |L| + |s(t)| <= 2 sqrt(a_inner(t)) + rho sqrt(S T) (the first
step by the triangle inequality, the second by 2a).
Hence **while the inner pair stays tight** (a_inner bounded) the third body's
angular momentum about the pair is at most of order (ln S)^(1/3) **for all
time**. Its osculating P(t) = h^2/K is at most of order (ln S)^(2/3). Every
later return to large distance is again a near-radial plunge. The low spin is
permanent, and the regime p -> 0 of notes 185 to 187 is out of reach at every
time, not only at launch. If a_inner grows (the pair loosens) |s| may grow;
that case is a pair-breaking encounter and is not covered.

**Energy.** E <= -1/4 and eps >= -1 (floor, NOHIT) give
rho B = E - eps + Psi <= 3/4 + Psi, so B can be positive: ejection of the
third body, or of a member, is allowed by energy. The integrals E and L fix
two scalars. They do not forbid any distance at all: the set {E = E0, L = L0,
all gaps >= 1} contains states with the third body at every R >= 2, by a
continuity argument I have not written out. **No direct E or L argument
excludes the plunge or its outcome.** An independent estimate is needed.

## 3. What the plunge does to the binary

There are two regimes, split by the adiabatic parameter of sec 1
(flyby time P^(3/2) against inner period O(1)). The constant P0 is not
computed; the float runs in sec 8 suggest 7 < P0 < 9 for one inner ellipse.

**U_c-near, P <= P0 (includes V = 0, T = 0, the radial fall from rest).**
r_p <= P0/2 + small, comparable to the inner scale. The hierarchy fails at
pericentre. The inner Kepler elements do not exist during the encounter. The
outcome is one of: a hit (excluded by NOHIT, so these launches simply leave
the family), a positive-speed escape of one body (F2 of D), a compact
three-body motion (S2 of D), or a return to a new far orbit with new energy.
The binary is changed by O(1) in energy: the exchange is of order the inner
binding, against the outer binding |B| ~ K/S. Nothing from H applies.

**U_c-mid, P0 < P <= C0 (ln S)^(2/3)/K.** The hierarchy holds at pericentre
(r_p >> inner size), the flyby is slow, and the inner eccentricity changes by a
power of 1/P (tide, secular). The exchange of energy with the outer orbit is
beyond all orders: of the form exp(-c P^(3/2)) (join 4, not read). So the
first pass changes the outer binding by delta(B) of that size, and

    delta(B) / |B| ~ S exp(-c P^(3/2)),

which is >= 1 exactly when c P^(3/2) <= ln S. This is the same threshold as
h_* = exp(-a/p^3) against t_launch ~ T = K P/S in note 185 and h77 Prop C
(`launch_inside_barrier_interval_iff_P_small` does the algebra; the match of
constants c and a is by reading). So U_c is the part of the launches where the
barrier interval [-h_*, 5 h_*] **contains** the launch value of the corrected
action: `launch_binding_is_rho_T_times_positive` gives K D = rho T (K - T/2),
so D ~ rho T <= 5 h_*. The barrier forbids crossing the interval from 5d
to 2d; a launch that starts inside it is not controlled. This is why the
tidal and barrier methods cannot reach U_c, and it is also why Prop C
of h77 stops at C0 (ln S)^(2/3).

The tide itself is harmless on the way in. Along the Kepler fall
dt ~ R^(1/2) dR, the torque is of order r^2/R^3, so
Delta h <= C r^2 r_p^(-3/2), against h ~ sqrt(K P): relative size P^(-2).
This is the sorry `fall_tracks_kepler_to_first_pericentre`; it needs a
bootstrap over time S^(3/2), including the region R ~ S where h is tiny
and the torque, not h, sets the direction of the first deflection.

## 4. The answer to "does NOHIT exclude it?"

* **P <= P0:** NOHIT excludes **only** the sub-set that actually hits in the
  first plunge (exact rational test: finite integration to time t1 plus an
  O(1) window; polynomial in S, hence finite for D). It does not exclude the
  rest, and it does not decide the later fate. These launches need exact
  finite integration and then the branches S1, S2 of D. No uniform theorem in
  S is claimed here.
* **P0 < P <= C0 (ln S)^(2/3):** NOHIT does not exclude the first pass (r_p is
  large enough). Hitting later is not excluded either. The outer orbit is reset
  by the kick. An independent estimate is needed, and it is **not tidal**: a
  beyond-all-orders lower bound on the energy exchange and its dependence on the
  inner phase, the opposite use of the exponential in 185, where only an upper
  bound was needed.

## 5. Is the all-time bound true on U_c-mid?

Heuristic (not a proof). After a kick of size delta(B) >> |B| the outer energy
is B' = B + delta(B), delta(B) = A(P) f(phi) with phi the inner phase.

* If B' > 0: escape with positive speed, handled by F2.
* If B' < -|B|: the new apocentre is below S.
* If B' in (-|B|, 0): the new apocentre exceeds S, up to any size.

Since f is continuous in the launch phase, if f changes sign
(`kick_takes_both_signs_in_the_inner_phase`) then by the intermediate value
theorem some phases give B' in (-S^(-c), 0) for any fixed c, and the third
body then reaches R >= S^c. The event is open in the launch data when there is
no hit, so it holds for an open set of launches, hence for rational launches.
**Then no bound R <= S^c on all later times holds on U_c-mid.** This needs two
steps that are `sorry`: the kick formula with a nonzero amplitude, and the sign
change. It is the same mechanism as the Kepler map for near-parabolic comet
orbits (named, not read). If true, the claim "bound for all later times" in the
lemma is false, not merely unproved, and the correct statement is a dichotomy
(sec 6, U1).

## 6. Corrected statement, reduced to two smaller ones

Let P0 be a fixed constant (not computed).

**U1 (U_c-mid; open, hand route known).** For rational Y.V = 0 launches with
P0 < P <= C0 (ln S)^(2/3)/K, under NOHIT, E <= -1/4: after the first
pericentre passage (time t1 of sec 1, up to relative error O(P^-2)) the third
body either (a) escapes with positive speed, (b) returns to apocentre S1 with
B1 = B + delta(B), delta(B) of size exp(-c P^(3/2)) up to a power of P times a
continuous function of the inner phase. No bound on all later times is claimed;
the **false** statement is "R <= S^c for all t". What D needs instead is a
decision procedure on the sequence of returns, which is an open problem of the
type O3 of the tree. Needs: the kick lower bound, the fall tracking.

**U2 (U_c-near; open, no perturbative handle).** For P <= P0, the same data
give a non-hierarchical encounter at distance r_p ~ S T/(2K) <= P0/2. D must
treat it by exact test and finite integration to time t1 (steps polynomial in S).
No statement uniform in S is available from E and L.

**What this leaf does not claim.** No counterexample has been exhibited, no
hit has been proved, no NOHIT-forever orbit has been shown to exist in U_c
(`nohit_forever_set_is_nonempty_in_U_c` is a sorry). The data of U_c exist
(sec 7). The inner floor can fail at the first plunge: the float runs show
the inner pair pumped below distance one for P <= 7.

## 7. Existence of the data, and the named sorries

Exact rational data in U_c (initial conditions only), checked in chemlean
(`witness_inner_energy_and_floor`, `witness_outer_data`): masses 3/4, 1/4, 1,
so K = 2. Inner pair q = (3/2, 0), u = (0, 3/4): eps = -37/96 <= -1/4,
s = 9/8, e = 5/32, periapsis 81/74 >= 1. Third body S = 10^4, H = |Y x V| = 4
(V perpendicular to Y), so P = 8, T = 16/10^4, r_p = 4.0016. Y.V = 0 holds by
choosing V perpendicular. That P = 8 lies in U_c needs C0 (ln S)^(2/3) >= 16,
i.e. C0 >= about 3.6 at S = 10^4, which is a choice of C0, not a result.

`uv run chemlean --sorries` lists five (nothing is hidden):

1. `fall_tracks_kepler_to_first_pericentre`: the three-body orbit follows the
   Kepler fall, with Delta h <= C r^2 r_p^(-3/2).
2. `first_pass_energy_kick_formula`: energy exchange A(P) f(phi), exponentially
   small in P^(3/2), with a lower bound for A.
3. `kick_takes_both_signs_in_the_inner_phase`: f changes sign.
4. `plunge_with_P_below_P0_is_a_non_hierarchical_encounter`: classification of
   the non-hierarchical encounter by exact test.
5. `nohit_forever_set_is_nonempty_in_U_c`.

## 8. Float evidence (a guess, not a proof)

My own RK integration (scipy DOP853, rtol 1e-12), masses 3/4, 1/4, 1, so K = 2,
inner circular r = 1.2 (eps = -0.417), launch at apocentre S, hit = any pair
distance reaching one. Script not kept in the repo.

* S = 300, P = 6: closest approach 2.97 at t = 4143.4. Sec 1 gives
  r_p = 3.03 and t1 = 4143.0. Agreement to 2 percent in r_p and 0.01 percent in t1.
* S = 200, four inner phases each: P = 3, 5, 7: all 12 runs reached distance
  one within about 60 time units after pericentre (the inner pair is pumped to
  eccentricity 0.3 to 0.9, or the third body comes within one). P = 9 and
  P = 12: no hit in any of the 8 runs. Change of the inner energy after the
  pass: P = 9, about -1.6e-3 to -3.6e-3; P = 12, about 2e-5 to 4e-5 (one
  phase of opposite sign). The binding rho |B| at S = 200 is about 1.3e-2.
  This fits the exponential drop of sec 3, and the sign change in phase (one
  run) is the first hint for the sign change of f. Four phases are not a test.
* S = 3000 runs were started and stopped; no number is claimed from them.

## 9. Where this leaves D

D must route Y.V = 0 launches with S T <= C0 (ln S)^(2/3) away from the
polar-barrier branch: they are tested exactly (Y.V = 0 and the size of
|Y x V|^2 are rational tests). For P <= P0 the branch is integration to t1
and then S1, S2. For P > P0 it is the Kepler-map type iteration (U1). Both
fall under T3 of the tree. This leaf does not change what U_c means for h77:
it makes the boundary precise (the barrier interval contains the launch) and
the missing estimates explicit.

# Is the margin of the new pair at a switch a function of the state?

Lemma `r2-g3-s2-switch-state-margin-decision` (serves node g3-s2, kind computation). Program:
`r2-g3-s2-switch-state-margin-decision.totum.py` (7 theorems, 3 named sorries, 4 theorems rest on
them; `--sorries` lists them).

**Status: proved-conditional, answer (a).** On each of the 183 ungated levels there is an exact
state with (S), all gaps at least a floor, the level's energy and angular momentum, and margin
u_Q = E_ik - E < 0 strictly. So no margin e'' > 0 that is a function of the state alone at the
switch exists on any of these levels. Conditional on two hand steps (H1, H2) that are short and
written out below. What is **not** decided: whether such a state is reachable from an admitted
launch. That decides whether (i) of `s2-switch-certificate-carry` is false as stated.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s2-switch-certificate-carry.md` | read in full. Setting (S), the rule, claim (i), and the open point (no state with T >= U built) are taken from it. |
| `s2-switch-gate-all-levels.md` | read; the list of 12 gated levels is **quoted, not recomputed** (H4). |
| `a6-parametric-family-qe.md` | method pointer only, not read for this leaf. No quantifier elimination is run. The decision is cut down by hand to one inequality (section 2) and a sampled search, then certified exactly. |
| `data/what_staying_needs.csv`, `any_start_map.draw("litmas", n)`, `energy`, `angular_momentum_squared` | read in use. The 195 numbers and each level's exact rows come from them (same join as the sibling leaf). |
| `b_handover_gate.confinement` | read (the default floor 1/1000). The floor is a parameter here, see H4. |
| Any outside paper | none. |

Hand joins, none checked by a program:

- H1. The Jacobi split E = E_ik + T_j - U_j in the centre-of-mass frame (textbook). The program
  checks it on three exact collinear states only (theorem `the_margin_identity_on_exact_collinear_states`).
  Named sorry `jacobi_split_in_general`.
- H2. The velocity step of section 2 (hand proof there). Named sorry `velocity_split_exists_iff_caps_reach_L`.
- H3. The h-range step of section 3 (hand, two monotonicity facts).
- H4. The 12 gated levels are quoted. The floor d is taken as 1/1000 and is not a stated
  parameter of the level. The witnesses need d <= s (their own gap, table in section 3).
- H5. W is the exact energy level. Only the outward-rounded bound W_up = -energy(rows).lo >= W is
  used. The certificate gets weaker when W grows, so it holds for the true W.
- Reachability of a witness from a launch: open, named sorry `the_witness_is_not_known_to_be_reachable`.

Floats are evidence only. They chose candidate shapes (a grid search, section 4) and checked the
built states (residual 1.4e-14). No float decides anything stated as proved.

Adversarial re-check (independent float build of Cartesian states for all 183 witnesses at h = 1 and 501/500, energy taken from `energy(rows)` midpoint, angular momentum from `angular_momentum_squared`): relative residuals below 2.1e-13, and the exact program reproduces gap 6.88e-6 at level 1783. No false step found. Joins H1 and H2 re-derived by hand: both are correct (E = T_ik + T_j - B/s - U_j; |rho x rho'| <= s|rho'| since |rho| = s).

## 1. Setting and the identity

G = 1, centre of mass at rest, E = -W < 0, angular momentum of size L, floor d. Bodies i (shared),
j (far body of the old pair), k. The switch is from (ij; k) to (ik; j) and has at t1

    r_ij = h r_ik,    r_jk >= r_ik,    h in [1, 501/500].                      (S)

Write s = r_ik and x = r_jk / s. Triangle inequality: x lies in [1, 1 + h]. Masses m_i, m_j, m_k,
M their sum, mu = m_i m_k / (m_i + m_k) (pair), nu = m_j (m_i + m_k) / M (far), B = m_i m_k. Jacobi
vectors: rho = r_k - r_i, R = r_j - (pair centre of mass). Then

    E = E_ik + T_j - U_j,   E_ik = (mu/2)|rho'|^2 - B/s,   T_j = (nu/2)|R'|^2,
    U_j = m_j m_i / r_ij + m_j m_k / r_jk.                                       (H1)

So **u_Q := E_ik - E = U_j - T_j**, the required identity. In (S) both terms are
fixed or bounded by the shape: U_j = (m_j / s)(m_i / h + m_k / x). By the Apollonius formula the
distance of j from the pair centre is R = s rho_x with

    rho_x^2 = (m_i h^2 + m_k x^2) / (m_i + m_k) - m_i m_k / (m_i + m_k)^2.

At the collinear shape x = 1 + h (j beyond i, away from k) this is rho_x = h + m_k / (m_i + m_k),
a rational number. Every distance is then rational: r_ik = s, r_ij = h s, r_jk = (1 + h) s.

## 2. An exact criterion for a state at a given shape and margin

Fix a shape (s, x, h) and a number u. Put

    a = u + B/s - W        (kinetic energy of the pair: E_ik = u - W, so (mu/2)|rho'|^2 = a)
    b = U_j - u            (kinetic energy of the far body: T_j = U_j - u from the identity).

**Lemma 1.** A state with this shape, energy -W, angular momentum of size L and E_ik - E = u exists
if and only if a >= 0, b >= 0 and

    L <= s sqrt(2 mu a) + R sqrt(2 nu b).                                          (C)

*Proof (H2, hand).* Energy -W with E_ik - E = u forces the pair kinetic energy to be a and the far
kinetic energy to be b (the identity of section 1). Necessity of a, b >= 0 is clear. The
angular momentum is L_tot = mu rho x rho' + nu R x R' (centre-of-mass frame). The pair term has size at
most mu s |rho'| = s sqrt(2 mu a), since |rho x rho'| <= s |rho'|. The far term has size at most
R sqrt(2 nu b). The triangle inequality gives (C). Conversely let (C) hold, and work in the plane of
the shape. Choose a number l_p with |l_p| <= s sqrt(2 mu a) and |L - l_p| <= R sqrt(2 nu b): the two
intervals [-s sqrt(2 mu a), s sqrt(2 mu a)] and [L - R sqrt(2 nu b), L + R sqrt(2 nu b)] meet
exactly when (C) holds. Give rho' a tangential part with mu s v_t = l_p, which has kinetic energy
l_p^2 / (2 mu s^2) <= a, and a radial part carrying the rest of a. Do the same for R' with
l_j = L - l_p. The two kinetic energies are then a and b, the total momentum is zero by
construction, and the total angular momentum is l_p + l_j = L. []

(C) is the one inequality that replaces the QE of a6. It also shows why the question is local in
the state: the shape and the number u are all that enters. Note what (C) says about the margin
of a state: for given shape, the allowed values of u are those with a, b >= 0 and (C). The
function of u on the right of (C) is concave, so the allowed u form one interval.

**Corollary.** u_Q <= 0 is possible at the shape iff some u <= 0 satisfies (C), a >= 0, b > 0.
In particular u_Q <= 0 forces B/s >= W + (kinetic energy of the pair) >= W, so s <= B/W.

## 3. Result: witnesses on all 183 ungated levels

Shape: collinear, x = 1 + h, rho_x = h + m_k / (m_i + m_k). For each ungated level the file holds
(i, j, k, s, u) with s, u rational and u < 0 (`WITNESS`). The certificate in the program is done
for **all h in [1, 501/500] at once** (H3): as h grows, U_j = (m_j/s)(m_i/h + m_k/(1+h)) only
falls, and R/s = h + m_k/(m_i + m_k) only grows. So the program uses

- b with U_j at h = 501/500 (its smallest value),
- the arm R / s at h = 1 (its smallest value),
- a with W_up (the largest W),
- X = s sqrt-lower(2 mu a), Y = s * arm * sqrt-lower(2 nu b), with rational square-root lower
  bounds (precision 1e-30, each checked by an exact squaring), and L_hi a rational upper bound of
  sqrt(L^2), L^2 being the exact rational `angular_momentum_squared`.

(C) holds with these cruder values when X + Y >= L_hi. Each is monotone in the right direction,
so (C) holds at every h in [1, 501/500] and for the true W. The program checks
`X + Y - L_hi >= 0` and u < 0 and a >= 0 and b > 0 and s >= 1/1000 on every one of the 183
levels (theorem `every_ungated_level_has_a_state_with_negative_margin`, run exact, no float).
The smallest gap X + Y - L_hi is 6.9e-6, at level 1783.

Four of the closest levels by the earlier table, with the witness (labelling i, j, k are indices
into the row order of `draw`):

| level | (i, j, k) | s | u (exact) | u as float |
| --- | --- | --- | --- | --- |
| 71 | (2, 0, 1) | 8563/10000 | -33873/1250000 | -0.0271 |
| 1743 | (2, 1, 0) | 1899/2500 | -33567/1250000 | -0.0269 |
| 460 | (1, 0, 2) | 502/625 | -77959/10000000 | -0.0078 |
| 1126 | (1, 0, 2) | 1599/1000 | -17599/5000000 | -0.0035 |

Floor: the smallest witness gap is s = 1/1000 (levels 799 and 1484), then 13/5000 (1004). If a
level has a floor above its s, its witness is not valid and another must be searched. I did not
do that.

**Theorem R2 (conditional on H1, H2).** On each of the 183 ungated levels, at every h in
[1, 501/500] and every floor d <= s(level), there is a state satisfying (S), all gaps >= d,
E = -W, angular momentum of size L, and u_Q = E_ik - E = U_j - T_j < 0. Hence for such a level
there is **no** e'' > 0 such that "u_Q >= e'' at every state with (S) on the level" holds, and no
function of (e, eta, t, h, m, E, L) alone can be such a lower bound unless it is <= u of the
witness, which is negative. So answer (a) of the task, and (b) is false on all 183.

Why this is not a surprise. u_Q <= 0 only needs the pair ik to be tighter bound than the whole:
E_ik <= E = -W. At a shape with s about B/W that is easy to have. The hysteresis rule asks only
for r_jk >= r_ik and r_ij = h r_ik, which fixes the shape near an isosceles triangle, and
imposes nothing on the speed of j. The gate of note 107 is the only thing in the programme that
bounds E_jk, and it does not touch E_ik (as `s2-switch-certificate-carry` section 3, point 1,
said).

## 4. Evidence from a search over the whole (S) set (floats, not proof)

For all 195 levels, all 6 labellings, h in {1, 1.002}, a grid of s (400 points between 1/1000 and
50 B/W, log scale) and x (41 points in [1, 1 + h]), I took the smallest u allowed by (C), by
bisection in floats. Results, evidence only:

- All 183 ungated levels have a negative smallest u. The least negative are about -0.0047
  (level 837), -0.0053 (level 1265), -0.0064 (level 1329) at h = 1. The most negative is about
  -120.
- The minimum was at x = 1 + h (collinear) for the cases printed. That is why the witnesses use
  that shape. This is a grid fact and not shown.
- The smallest u comes at s well above the floor (0.07 to 2.4 on the levels I printed), so the
  lower floor does not matter there.
- At the seven fully gated levels (314, 341, 376, 1102, 1544, 1947, 1987) the grid found no state
  with (S) at all (no u satisfies (C)). This agrees with Theorem A of `s2-switch-certificate-carry`
  (the gate excludes (S)). It is a consistency check on the model, not a proof. At the five
  partly gated levels (101, 551, 1059, 1320, 1561) the grid found states with negative u (about -0.009 to -0.097 at h = 1), all for labellings whose
  shared body is not gated (float only; the exact test of section 3 was not run on them).

A built state check (float, evidence): from each witness I built positions and velocities
in Cartesian coordinates at h = 501/500, using the midpoint of the W interval. Residuals of the
energy, the angular momentum, the total momentum and E_ik - E - u were all below 1.5e-14 on the
183 witnesses, and the gap ratio was r_ij / r_ik = h with r_jk >= r_ik.

## 5. What this says about the carry (and what it does not)

- The new-pair margin at the switch is **not** determined to be positive by the state of (S) and the
  level data. Any margin e'' is at most inf u_Q over (S), which is negative here. So if a carry
  keeps a positive margin, the reason must come from the history of the orbit (how it got to the
  switch), or from a smaller set than (S) that is proved reachable.
- Hence the summability question of section 4 of `s2-switch-certificate-carry` is not the first
  question. First: which states with (S) can occur on orbits that started at an admitted launch?
  Summing losses presupposes a margin that survives each switch, and a bound that depends on the state
  alone is not available.
- The claim (i) as written in the task is "a margin e'' that depends only on (e, eta, t, h, m, E, L)".
  e, eta, t are data of the previous turn and of the gate, not of the switch state. If those
  data exclude the witness states, (i) is not refuted. I do not know whether they do. So (i) is
  refuted **as a function of the state of (S)**, and still open as a function of the history.

## 6. Not decided

1. **Reachability.** Whether any witness state (or any state with (S) and u_Q <= 0) is on an orbit
   that starts at an admitted launch with margin e and proceeds without a hit. Named sorry
   `the_witness_is_not_known_to_be_reachable`. Everything about (i) rests on it.
2. Levels with a floor above the witness gap (section 3).
3. A proof of the minimum of u over the whole (S) set. Section 4 is a float grid. It is not
   needed for the result, since one state per level suffices.
4. Gated levels: only the exclusion of changes between bodies sharing a gated body is used from
   the sibling (not recomputed).
5. Step H1 in general, and the claim H3 that the certificate is monotone in h, are hand.
   Both are two lines of algebra, and I did not run a check of H3 beyond the construction.

## 7. Corrected statement and next smaller leaves

Corrected statement. On each of the 183 ungated levels, for every floor d <= s(level), there is a
state with (S) and u_Q < 0. A positive margin on the new pair at a switch is therefore never a
consequence of the state at the switch.

Smaller precise statements:

- R2-a. (reachability, open) Is some state with (S), E = -W, angular momentum L and u_Q <= 0
  contained in the forward set of the admitted launches? If not, give the exclusion as an
  invariant. A candidate: an energy-level region of the pair ik that the previous turn margin e
  forbids.
- R2-b. (history form of (i)) A lower bound of u_Q at the first switch time in terms of the
  margin e of the previous turn and the time since it (not of the state alone). This is
  the content of C2 of `s2-switch-certificate-carry`.
- R2-c. (floor) Redo the certificate with the floor of each level given in the source that
  defines it, if it is not 1/1000.

## 8. Not done

Full tests and ruff, by instruction. The three named sorries are listed by `--sorries`.

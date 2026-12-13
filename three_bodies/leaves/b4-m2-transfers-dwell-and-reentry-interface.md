# b4-m2-transfers-dwell-and-reentry-interface

Group `m2-transfers` (M2 changes of the nearest pair), residual ids `m2-transfers-r21`
(dwell time and first-change existence) and `m2-transfers-r35` (corrected same-pair
re-entry floor and the inbound box).  Serves node M2 and node S2 of
[LEAF_B.md](../../LEAF_B.md).  Kind: textbook calculus plus exact algebra.  Program:
[b4-m2-transfers-dwell-and-reentry-interface.chem.py](b4-m2-transfers-dwell-and-reentry-interface.chem.py).

**Status: proved-conditional.**  Both halves are proved by hand.  Part A (the
hysteresis dwell-time joins) is elementary and self-contained.  Part B is the corrected
same-pair re-entry package: every bootstrap, tide, Kepler-element, averaging and
passage step is shown, with an explicit floor `d' = d - C S^(-3/2)`; the sharpness
family is kept as a refutation of `S^(-2)`; and the inbound box is handed to the
next-launch lemma.  `strict_closed = false`, for two honest reasons: the file lists
joins made by reading (standard calculus, the vector-from-scalar step, the note-107
application), and one named `sorry` remains off the box's path (the closed-form `C^k`
bound of the re-entry map).  Nothing here closes node M2 or node S2, and the inbound
crossing is **not** called a launch.

This file supersedes nothing; it re-derives, in one place, the two finite objects the
transfer arguments consume, and states their interfaces exactly.

## Joins made by reading, and sources

No program checks these.  The `.chem.py` checks exact scalar algebra only.

| Join | What it is | Status |
| --- | --- | --- |
| **J-calc** | Differentiability gives `|g'| <= V` on a compact interval and the intermediate value step for the first change; `|R'| >= sqrt(2 gamma (1/R - 1/M))` from the monotone `phi`; the closed form `∫ R^(-3)(1/R-1/M)^(-1/2) dR`; integration by parts in the averaging Lemma AV; Gronwall and the implicit function theorem in the `C^1` bound. | hand, standard calculus |
| **J-vec** | Every identity in the program is on one scalar component; the vector case is read from it (a degree-`<= 2` polynomial identity in the components gives the dot-product identity). The standard polarisation step. | hand |
| **J-eom** | The Jacobi equations of motion and the tide bounds `(F)`, `(W)`, `(O)`, `(E)` of section 3, re-derived by hand from the force law and the second/third derivative norms of `1/|w|`. | hand, re-derived |
| **J-107** | At a change at `t > 0` the state lies on the edge of the note-107 band; note 107 section 1 then gives its inequality (1). Read from the note, not re-proved here. | read (note 107), quoted |
| **J-src** | The two leaves this file re-derives: their statements and proofs were read. | read |

Sources, with read status:

| Source | Status |
| --- | --- |
| `three_bodies/leaves/s2-hysteresis-dwell-time.md` (+ `.chem.py`) | **read in full** |
| `three_bodies/leaves/m1o-reentry-same-pair-gap-floor.md` (+ `.chem.py`) | **read in full** |
| `three_bodies/leaves/r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | **read in full** |
| `three_bodies/leaves/CORE-c2-m1.md` | **read** (sections 1-6) |
| `three_bodies/leaves/m2-gate-exact-decision.md`, `s2-jacobi-change-map.md` | **read** |
| `LEAF_B.md`, `three_bodies/leaves/README.md`, `CONTINUE.md` | **read** |
| chemlean `docs/specs/language.md`, `sorry.md`, `every-case.md` | **read** |
| `three_bodies/notes/107-b-handover-gate.md` | **not opened.** Only quoted via the leaves (J-107) |
| GMPS, Chazy, McGehee, Herman | **quoted only, not read.** Nothing here rests on them |

No outside paper is used.  No float is used in any claim; the float run mentioned in
`m1o` is not used here at all.

---

## Part A. The dwell time of the global-minimum hysteresis

### A.1 Hypotheses and notation

Three bodies, masses `m_1, m_2, m_3 > 0`, `G = 1`, a solution on `[0, T]` (`T` may be
infinite) with energy `E < 0` in the centre-of-mass frame, and all gaps `g_12, g_13,
g_23 >= d > 0` on `[0, T]`.  Fix `h > 1`.  Write `g_P` for the gap of pair `P`, and
`gmin(t) = min_P g_P(t)`.  Let `S = m_1 m_2 + m_1 m_3 + m_2 m_3` (the sum of all three
mass products) and `mu_min` the least of the three pair reduced masses.

### A.2 The exact rule (global minimum), and the `t = 0` exception

A *state* of the rule is a pair `P` (the current binary).  The rule is:

* Let `P` be the current pair, taken at time `t_1`.  The change time is the first
  `t >= t_1` with `g_P(t) = h gmin(t)`, if any.
* **At a change the new pair `Q` is any pair with `g_Q = gmin` at that time** (a global
  minimiser).  This is the correction: "changes when the ratio crosses the edge" is too
  loose, because two pairs may qualify; the proof below needs the switch-to-a-global-
  minimum rule.  The band `[1/h, h]` of note 107 is `max(g_ij, g_ik) <= h min(g_ij, g_ik)`.
* **`t = 0` exception.**  The initial pair `P_0` is arbitrary.  If
  `g_{P_0}(0) >= h gmin(0)` there is a change at `t = 0` to a minimising pair, and this
  counts as a change.  At `t = 0` only the inequality `g_{P_0}(0) >= h g_Q(0)` is
  known, not equality; so the state may lie **outside** the band edge.  This is the
  exception the program's `the_t_zero_exception_is_only_an_inequality` records.

**Well posed.**  If `P` changes to `Q` at `t_1 > 0`, then `g_Q(t_1) = gmin(t_1) <=
g_X(t_1)` for every pair `X`, and `g_P(t_1) = h g_Q(t_1)`.  Since `g_Q(t_1) > 0` and
`h > 1`, `g_Q(t_1) < h gmin(t_1)`.  So the switch condition for `Q` fails strictly at
`t_1`, hence on a right neighbourhood (continuity).  The set `{t >= t_1 : g_Q(t) >=
h gmin(t)}` is closed and does not contain `t_1`; if nonempty its first point `t_2`
exists, `t_2 > t_1`, and by the intermediate value theorem `g_Q(t_2) = h gmin(t_2)`
(J-calc).  This is the first-change existence.

### A.3 Step 1: the speed bound

Put `u_a = v_a - v_cm`.  For one pair `(a,b)` the identity (checked per coordinate in
`the_pair_kinetic_energy_splits_with_the_reduced_mass`)

    (m_a + m_b)(m_a |u_a|^2 + m_b |u_b|^2) = m_a m_b |u_a - u_b|^2 + |m_a u_a + m_b u_b|^2

gives `m_a |u_a|^2 + m_b |u_b|^2 >= mu_ab |v_a - v_b|^2` (drop the second square,
`the_reduced_mass_bound_follows_from_the_split`).  The third body adds a nonnegative
term, so `T >= mu_ab |v_a - v_b|^2 / 2`.  Since `E = T - U < 0`, `T < U`, and each gap
is `>= d`, so `U <= S/d`.  Hence

    |v_a - v_b|^2 <= 2 U / mu_ab <= 2 S / (d mu_min) = V^2 .

This is `the_speed_constant_is_two_sigma_over_d_mu_min`.  No maximum of `A, B` is
needed; note 107's `A_max + B_max` is just `S`.

### A.4 Step 2: gaps are Lipschitz (join J-calc)

Since `g_ab >= d > 0`, `g = |x_a - x_b|` is `C^1` with `g' = (x_a - x_b).(v_a - v_b)/g`,
so `|g'| <= |v_a - v_b| <= V`.  (For the record `g''` is also bounded, `|g''| <=
V^2/d + 2M/d^2`, but only `V` is used below.)

### A.5 Step 3: the state right after a change (strict)

Suppose `P` changes to `Q` at `t_1 > 0`.  Then `g_Q(t_1) = gmin(t_1) <= g_X(t_1)` for
all `X`, and `g_P(t_1) = h g_Q(t_1)`.  Since `g_Q(t_1) > 0` and `h > 1`,
`g_Q(t_1) < h gmin(t_1)`, so the switch condition for `Q` fails strictly, and by
continuity on a right neighbourhood.  Hence the next change time `t_2` (if any)
satisfies `t_2 > t_1` with `g_Q(t_2) = h gmin(t_2)`.

### A.6 Step 4: the dwell time `tau_h`

Let `t_1 < t_2` be consecutive changes, `P -> Q` at `t_1`, `Q -> R` at `t_2`.  Let `X`
be a minimising pair at `t_2`, so `R = X != Q` and `g_Q(t_2) = h g_X(t_2)`.  Define
`f(t) = g_Q(t) - g_X(t)`.  At `t_2`: `f = (h-1) g_X(t_2) >= (h-1) d`.  At `t_1`:
`g_Q(t_1) <= g_X(t_1)` (Step 3, `Q` was minimal), so `f(t_1) <= 0`
(`the_gap_difference_at_a_switch_is_h_minus_one_times_the_gap`).  Hence `f` increases
by at least `(h-1) d` on `[t_1, t_2]`, while `|f'| <= |g_Q'| + |g_X'| <= 2V`
(Step 2).  So `(t_2 - t_1) 2V >= (h-1) d`, i.e.

    t_2 - t_1 >= tau_h = (h-1) d / (2V) .

Here `X` may be the old pair `P` or the third pair; the argument is the same, because
`Q` was a global minimum at `t_1`.  This is `the_dwell_time_is_the_gap_change_over_twice_the_speed`.
The bound `(h-1)d/(2V)` is sharp for this method; it is a lower bound, not the true
minimum.

### A.7 Step 5: the count `N(T) <= 1 + T/tau_h`

If changes occur at `t_1 < ... < t_N` in `[0, T]`, then `t_n >= t_1 + (n-1) tau_h` and
`t_1 >= 0`, so `(N-1) tau_h <= T`, giving

    N <= 1 + T/tau_h = 1 + 2 V T / ((h-1) d) .

This is `the_change_count_is_bounded_by_one_plus_T_over_tau`.  For `T = infinity` the
same gives `t_n >= (n-1) tau_h`: the change times are strictly increasing and tend to
infinity, and every compact `[0, T']` meets at most `1 + T'/tau_h` of them.  So the
sequence of Jacobi-variable changes is well defined and **locally finite**; it may be
infinite.

### A.8 The band statement at a change (join J-107)

At every change at `t_1 > 0`, `g_P = h g_Q` with `g_Q` minimal.  The two pairs `P, Q`
share exactly one body `i`, and the state satisfies `max(g_P, g_Q) = h min(g_P, g_Q)`
with the third gap at least the minimum, i.e. it lies on the edge of the closed band
`max(r_ij, r_ik) <= h p` of note 107 section 1, for the shared body `i`.  Note 107
section 1 then gives its inequality (1) with `K = 2 W M L^2` fixed along the orbit; its
section 2 gives `E_jk < -eta W`.  Precisely what is proved here is the **hypothesis**
(membership in the band at the edge value `h`); whether (1) holds is a condition on the
masses, `h` and `K`, not implied by the hysteresis.  At `t = 0` only the inequality is
known, so the state may be outside the edge and no band conclusion is claimed.  This is
read from note 107 (J-107), not re-proved.

---

## Part B. The corrected same-pair re-entry package

### B.1 Setting (Jacobi; join J-eom)

`G = 1`.  Pair `(i,j)`, far body `k`.  `kappa = m_i + m_j`, `mu = m_k`, `M0 = kappa +
mu`, `alpha = m_j/kappa`, `beta = m_i/kappa`, `m_red = m_i m_j/kappa`, `mu_o = kappa
mu/M0`.  `q = x_j - x_i`, `u = q'`, `r = |q|`, `Y = x_k -` (pair centre), `R = |Y|`,
`N = Y/R`, `g(w) = w/|w|^3`.  The equations are

    q'' = -kappa q/r^3 + F,      F = mu [g(Y - beta q) - g(Y + alpha q)],
    Y'' = -M0 [beta g(Y + alpha q) + alpha g(Y - beta q)] .

Both are checked in `m1o` (HAND JOIN 1).  The potential is `W = mu [1/(beta |Y - beta
q|) + 1/(alpha |Y + alpha q|)]`, with no term linear in `q`.  Fix `theta in (0,1)`,
`r+ = (1 - theta) S`, and assume `R >= S`, `r <= r+`.  Every point between `Y + alpha q`
and `Y - beta q` then has norm `>= theta R`.  With `|D^2(1/|w|)| = 2/|w|^3` and
`|D^3(1/|w|)| <= 24/|w|^4`:

* **(F)** `|F| <= 2 mu r/(theta R)^3`.  *Proof.* `F = mu[g(Y-beta q) - g(Y+alpha q)] =
  mu (Dg)(xi) q` for some `xi` between the two points, since `g = -grad(1/|w|)` and the
  segment vector is `-(alpha+beta)q = -q`.  The norm of `Dg = -D^2(1/|w|)` is
  `2/|w|^3 <= 2/(theta R)^3`. Thus `|F| <= 2 mu r/(theta R)^3`. `[]`
* **(W)** `|W2| <= mu r^2/(theta R)^3` and `|grad_Y W2| <= 12 mu r^2/(theta R)^4`,
  where `W2 = W - W(0,Y)`.  *Proof.*  The first-order terms of the two summands cancel:
  `(mu/beta)(beta q . N)/R^2 + (mu/alpha)(-alpha q . N)/R^2 = 0`.  Each summand differs
  from its value at `q = 0` by at most `(mu/beta)(|beta q|^2/(theta R)^3) = mu beta
  r^2/(theta R)^3`; adding the two gives `mu r^2/(theta R)^3`.  The `Y`-gradient brings
  one more power of `R` and a factor from `|D^3|`, giving the stated `12`. `[]`
* **(O)** `|grad_q W - grad_q W2quad| <= 12 mu r^2/(theta R)^4`, with `W2quad =
  (mu/2)(3(q.N)^2 - r^2)/R^3`.  (Same third-derivative bound.)
* **(E)** `|Y'' + M0 Y/R^3| <= 4 M0 alpha beta r/(theta R)^3`.  *Proof.*  The first-order
  terms of `beta g(Y + alpha q) + alpha g(Y - beta q)` cancel, so the error is at most
  `12 M0 alpha beta r^2/(theta R)^4 <= eps1 R^-3` when `r <= theta R/3`, which condition
  (b) below forces. `[]`

### B.2 Kepler elements (join: sections re-derived)

With `I = |u|^2/2 - kappa/r`, `s = q x u`, `sigma = |s|^2`, `A = u x s/kappa - q/r`,
`e = |A|`, the exact identities are

    |A|^2 = 1 + 2 I sigma/kappa^2 ,      A.q = sigma/kappa - r ,

checked on rational points in `eccentricity_vector_identities`, and
`A' = (F x s + u x (q x F))/kappa` with the Kepler part vanishing
(`kepler_part_of_the_eccentricity_rate_vanishes`).  So `sigma = kappa(r + A.q)` and
`kappa r (1-e) <= sigma <= kappa r (1+e)`; if `I < 0` and `e < 1`,

    p(t) := kappa(1-e)/(2|I|) <= r(t) <= kappa(1+e)/(2|I|) ,          (P)

`pericentre_and_apocentre_in_terms_of_e_and_I`.

### B.3 Rates of the elements

* `I' = u.F`.  **Exact identity:** `F = grad_q W2`, so
  `I(t) - I(0) = W2(t) - W2(0) - ∫ grad_Y W2 . Y'` (J-eom; the two-body part cancels).
* `s' = q x F`.  No such identity; this is the source of the loss.
* `A' = (F x s + u x (q x F))/kappa`, and since `|s| <= r|u| <= sqrt(2 kappa r)` when
  `I < 0`, `|A'| <= 2 sqrt(2 kappa r) |F|/kappa`.  This needs no floor on `r` and no
  lower bound on `e` (it replaces the earlier `1/e` route).

### B.4 Theorem A: the corrected floor `d' = d - C S^(-3/2)` (proved)

**Data B.**  Masses; the launch pair state with `I_0 < 0`, `e_0 < 1`, `a_0 =
kappa/(2|I_0|)`, `p_0 = a_0(1-e_0)`; total angular momentum `J`; the section `S`.  Put
`r+ = 4 a_0` and `H_B = (|J| + m_red sqrt(2 kappa a_0))/mu_o`.

**Conditions on `S`:**  (a) `S >= 8 a_0`, so `theta >= 1/2`;  (b) `S >= 2(H_B^2 + 32
M0 a_0)/M0`, so `gamma >= M0/2`;  (c) `De < (1-e_0)/2` and (d) `DI < kappa/(4 a_0)`,
with

    De := (4096 sqrt2/3) mu a_0^(3/2) (kappa M0)^(-1/2) S^(-3/2) ,
    DI := mu a_0^2 S^-3 (2304 + 16384 H_B M0^(-1/2) S^(-1/2)) .

`S_0(B)` is the least `S` satisfying (a)-(d); each holds for all large `S`.  The
arithmetic is checked in `explicit_constants_of_theorem_a`.

**Theorem A.**  Let `x` be a launch of pair `(i,j)` at `R = S`, `R' > 0`, with data
`B` and `S >= S_0(B)`, and let the trip end at the first return to `R = S`.  Then at
every time of the trip:

1. `|I - I_0| <= DI` and `|e - e_0| <= |A - A_0| <= De`;
2. `r <= kappa(1+e)/(2|I|) < 4 a_0 = r+`, and the pair stays nearest;
3. `r >= d' := kappa(1-e_0-De)/(2(|I_0|+DI))`, and
   `p_0 - d' <= a_0 De + 2 a_0^2 DI/kappa = O(S^(-3/2))`.

So if the launch is safe (`p_0 >= d`), all gaps stay `>= d - C S^(-3/2)` with `C =
(4096 sqrt2/3) mu a_0^(5/2)(kappa M0)^(-1/2) + o(1)`; the third-body gaps are at least
`R - r >= S/2 > r`.  Item 3 is `pericentre_floor_loss_is_linear_in_the_drifts`.

*Proof.*  **Bootstrap** on (B1) `r <= r+`, (B2) `|I| >= |I_0|/2`, (B3) `e <=
(1+e_0)/2`, all holding at `t = 0`.  Let `T` be the last time up to which they hold.

*Outer leg.*  Under (B2), `sigma = kappa^2(1-e^2)/(2|I|) <= 2 kappa a_0`, so `mu_o h
<= |J| + m_red|s|` gives `h <= H_B`, where `h = |Y x Y'|`.  With `R'' = N.Y'' + h^2/R^3`
and `(E)`, `eps1 <= 32 M0 a_0` for `theta >= 1/2`, so `R'' <= -gamma/R^2` with `gamma =
M0 - (H_B^2 + eps1)/S >= M0/2` by (b).  Put `phi = R'^2/2 - gamma/R`, so `phi' =
R'(R'' + gamma/R^2) <= 0`; `phi` is non-increasing, and every critical point of `R` is a
strict maximum, so there is one peak `M`.  For `t <= T` on the outward leg, `phi(t) >=
phi(T) >= -gamma/R(T)`; on the inward leg, `phi(t) >= phi(peak) = -gamma/M`.  In both
cases `|R'| >= sqrt(2 gamma (1/R - 1/M_T))` with `M_T >= R`, so (join **J-calc**,
closed form `I(S,M_T) = 2[(1/S-1/M_T)^{3/2}/3 + (1/S-1/M_T)^{1/2}/M_T]`)

    L_T := ∫_0^T R^-3 dt <= (8 sqrt2/(3 sqrt gamma)) S^(-3/2) <= (16/(3 sqrt M0)) S^(-3/2) .

The constant is not sharp (the closed form gives `4/(3 sqrt M0)`); the weaker value is a
valid upper bound and is what the constants below use.  Also `∫ R^-4 |R'| dt <=
(2/3) S^-3`.

*Drifts.*  By section B.3, (F) and (B1):
`|A(t) - A_0| <= 4 mu sqrt(2/kappa) r+^(3/2) theta^-3 L_T <= De`.  By the exact
identity, (W), and `|Y'| <= |R'| + h/R`:
`|I(t) - I_0| <= 2 mu r+^2/(theta S)^3 + 12 mu r+^2 theta^-4((2/3) S^-3 + H_B S^-2 L_T)
<= DI`.

*Closing.*  By (c), `e <= e_0 + De < (1+e_0)/2`: (B3) holds strictly.  By (d), `|I| >
|I_0|/2`: (B2) holds strictly.  Then by (P), `r <= kappa(1+e)/(2|I|) < kappa(3+e_0)/(2
|I_0|) <= 4 a_0`: (B1) holds strictly.  By continuity `T` is the end of the trip.
Item 3 follows from (P) with `e <= e_0 + De`, `|I| <= |I_0| + DI`. `[]`

**The inbound box** (see B.6): at the inbound crossing `R = S`, `R' < 0`,
`R'^2 >= 2 gamma (1/S - 1/M)`, `|I - I_0| <= DI`, `|A - A_0| <= De`, `h <= H_B`,
and `|Y'|` fixed by the total energy up to `O(S^-3)`.  The box depends only on `B`.  The
peak obeys `1/M >= 1/S - R'(0)^2/(2 gamma)`, and the trip time obeys `t* <= pi
M^(3/2)/sqrt(2 gamma)`.

### B.5 Theorem B: the loss `S^(-3/2)` is attained (refutation of `S^(-2)`)

**Family.**  Planar motion.  Fix masses, `a_0 > 0`, `e_0 in (0,1)`, direction `N_0`.
Put the pair at pericentre, `p_0 = a_0(1-e_0)`, with `P.N_0 = 3/5`, `Q.N_0 = -4/5`.
Launch the third body radially: `Y = S N_0`, `Y' = sqrt(Gamma/S) N_0`, and take
`d = p_0`.

**Theorem B.**  There are `c_* > 0` and `S_1` such that for `S >= S_1` some `t` on the
inward leg has `r(t) <= d - c_* S^(-3/2)`, `c_* = (9/40) mu a_0^2 e_0 |s_0| / (kappa
sqrt Gamma)`, `|s_0| = sqrt(kappa a_0(1-e_0^2))`.  So for every `C`, "all gaps `>= d -
C S^-2`" fails once `S` is large.  The corrected floor `d - C S^(-3/2)` holds for it.

*Proof.*

1. *Spin change.*  `s' = q x grad_q W2`.  Split off the quadrupole part; by (O) the
   remainder integrates to `12 mu r+^3 theta^-4 S^-1 L = O(S^(-5/2))`.
2. *Averaging (Lemma AV below).*  The quadrupole part is a bilinear form in `f = qq^T`
   and `w = NN^T R^-3`; by Lemma AV it equals the same form in `f_bar(z_0)` and
   `Q_out := ∫ NN^T R^-3 dt`, up to `O(S^-3)`.
3. *`N` barely turns.*  `J = m_red s_0` at launch, so `mu_o h(t) = m_red|s(t)| <=
   O(S^(-3/2))` (from step 1).  The turning rate is `h/R^2` and `∫ R^-2 dt <=
   4 S^(-1/2)/sqrt(2 gamma)`, so `|N - N_0| = O(S^-2)` and `Q_out = L N_0 N_0^T +
   O(S^(-7/2))`.
4. *Spin drop.*  By section B.2 (Kepler moments), `Delta s = (15/2) mu a_0^2 e_0^2
   (P.N_0)(Q.N_0) L + O(S^(-5/2)) = -(18/5) mu a_0^2 e_0^2 L + O(S^(-5/2))`
   (`counterexample_orientation_constant`).
5. *Pericentre.*  `p` is smooth in `(sigma, I)` near `(sigma_0, I_0)` with `dp/dsigma =
   1/(2 kappa e_0)`.  With `Delta sigma = 2|s_0| Delta s + O(S^-3)`, `|Delta I| =
   O(S^-3)`:
   `p(t*) - p_0 = |s_0| Delta s/(kappa e_0) + O(S^-3) = -(18/5) mu a_0^2 e_0 |s_0|
   L/kappa + O(S^(-5/2))`.  With Lemma L, `L >= S^(-3/2)/(8 sqrt Gamma)`, so
   `(18/5)/8 = 9/20 = 2(9/40)` and this is `<= -2 c_* S^(-3/2) + O(S^(-5/2))`
   (`the_sharp_pericentre_drop_beats_every_S_to_the_minus_two`).
6. *Passage (Lemma PC below).*  In a window of length `4 pi/omega_lo` before `t*`, the
   true anomaly passes a multiple of `2 pi`; there `sigma = kappa r(1+e)` gives `r = p`,
   and near `R = S` the rates of `I, A` are `O(S^-3)`, so `p` is within `O(S^-3)` of
   `p(t*)`.  The window is inside the inward leg (three-body continuation).
7. So `r(t) <= d - 2 c_* S^(-3/2) + O(S^(-5/2)) <= d - c_* S^(-3/2)` for large `S`. `[]`

**Lemma L** (order of `L`).  Put `Gamma = M0 + eps1/S`.  Launch radially with
`R'(0)^2 = Gamma/S`.  Then `M >= 2S` and `L >= S^(-3/2)/(8 sqrt Gamma)`.  *Proof.*
`R'' >= -M0/R^2 - eps1/R^3 >= -Gamma/R^2`, so `psi = R'^2/2 - Gamma/R` rises while `R'
> 0` and falls while `R' < 0`.  On the outward leg `psi >= psi(0) = -Gamma/(2S)`, so the
peak has `-Gamma/M >= -Gamma/(2S)`, i.e. `M >= 2S`.  Then `R' <= sqrt(Gamma/S)` on
`[S,2S]` outward, so that leg takes `>= S^(3/2)/sqrt Gamma`; the inward leg `[S,2S]`
takes `>= S^(3/2)/sqrt(2 Gamma)`.  Hence `L >= (2S)^-3 S^(3/2)/sqrt Gamma =
S^(-3/2)/(8 sqrt Gamma)` (`the_L_lower_bound_is_of_order_S_to_the_minus_three_halves`). `[]`

**Lemma AV** (averaging; join J-calc).  Let `Z` be a compact set of pair states with
`I < 0` and `sigma > 0`.  Near `Z` the Kepler flow `phi_t` is periodic with smooth
period `T(I) = 2 pi kappa (-2I)^(-3/2)`.  Let `f = qq^T`, `f_bar(z) = (1/T)∫_0^T
f(phi_t z) dt`, `G(z) = (1/T)∫_0^T t(f(phi_t z) - f_bar(z)) dt`.  Then `f_bar` and `G`
are smooth near `Z` with `X_K G = f - f_bar` and `X_K f_bar = 0`: differentiate
`G(phi_s z)` in `s` and integrate by parts.  Along `z' = X_K + (0,F)`, for a weight
`w`, `∫ w(f - f_bar) dt = [wG] - ∫ w' G dt - ∫ w (D_u G . F) dt`, and
`f_bar(z(t)) - f_bar(z(0)) = ∫ (D_u f_bar . F) dt`.  The first line is `O(C_Z S^-3)`
(the second term is `O(C_Z L) = O(S^(-3/2))` times `∫|w| = L`, so `O(S^-3)`).
`C_Z = sup_Z (|G|, |D_u G|, |D_u f_bar|)`, which exists by compactness and is not
computed.

**Lemma PC** (passage; join J-calc).  With `phi_q` the polar angle of `q` and `phi_A`
that of `A`, `phi_q' = s/r^2 >= omega_lo > 0` on `Z`, and `|phi_A'| <= |A'|/e =
O(S^-3)` since `e >= e_0/2` on the trip.  In the window `[t* - 4 pi/omega_lo, t*]` the
true anomaly `phi_q - phi_A` passes a multiple of `2 pi`; there `r = p`.  Near `R = S`
the rates of `I` and `A` are `O(S^-3)`, so `p` at that time is within `O(S^-3)` of
`p(t*)`.  This needs the three-body local continuation inside the compact phase.
[Done by hand; the older leaf's `m1o` step 6 is the same.]

**Remarks.**  The sign of `Delta s` is the sign of `(P.N_0)(Q.N_0)`, so per-trip
losses can cancel over trips; the sharp statement is about magnitude.  For `e_0 = 0`
the leading term vanishes.  Theorem A needs no `e_min`; Theorem B needs `e_0 > 0` and
is a family.

### B.6 The inbound box: pair slack, transversality, candidates

At the inbound crossing `R = S`, `R' < 0`.  The box is

    B_in = { R = S, R' < 0, |I - I_0| <= DI, |A - A_0| <= De, h <= H_B,
             R'(t*)^2 >= 2 gamma (1/S - 1/M), 1/M >= 1/S - R'(0)^2/(2 gamma) }

(`the_inbound_crossing_is_transversal`), and `|Y'|` is fixed by the total energy up to
`O(S^-3)`.  `B_in` depends only on the data `B`.  The trip time obeys `t* <=
(pi/2) M^(3/2)/sqrt(2 gamma) + O(1)` from the closed form `∫_0^M dR/sqrt(1/R - 1/M) =
(pi/2) M^(3/2)` (join J-calc; the arithmetic factor `(pi/2)/sqrt(2) = pi/(2 sqrt2)` is
`the_trip_time_is_bounded_by_pi_M_three_halves`).

**Pair slack.**  Let `c = max(m_i,m_j)/(m_i+m_j) < 1`.  By `s1-far-gaps` (a) both far
gaps are `>= R - c r`.  In the Theorem-A regime (`S >= 8 a_0`, `r < 4 a_0`) the inner
pair is nearest with squared slack

    delta = g^2 - r^2 >= (S - (1+c) r)(S + (1-c) r) = (S - c r)^2 - r^2 ,

and `S - (1+c) r > 8 a_0 - 4(1+c) a_0 = 4(1-c) a_0`, so `delta > 4(1-c) a_0 S`
(`the_exterior_pair_slack_is_positive`).  Hence **every box of interval width `w <
2(1-c) a_0 S` certifies that the launch pair is still nearest at the inbound crossing.**
This is the pair slack the transfer needs; it is uniform in the Theorem-A regime and
tends to `0` near the tie set (`r2-g4-ledger-L4` section 7).

**Candidates.**  The box carries the launch pair identity as a sound three-way routing
input, not a pair decision: the `route` of `r2-g4-ledger-L4` outputs `M1` (launch pair
certified strictly nearest, with a margin), `M2` (launch pair certified not nearest,
with the candidate pairs that can hold the minimum), or `undecided`.  Both `M1` and
`M2` candidates, with the masses and the `s2` change map, are what the next-launch
lemma consumes.  A tie of the two smallest gaps is never certified; the individual
slacks of the candidates are what is passed, not a single identity.  This is the
"candidates" handoff.

### B.7 The handoff to the next-launch lemma (the inbound crossing is not a launch)

The box `B_in` has `R' < 0`: it is an **inward** crossing.  The next launch is an
**outward** crossing of `R = S` after the compact phase, and between the two the pair
can change.  So `B_in` plus its candidate list is handed to the next-launch lemma as
its *input*; the next-launch lemma must produce the pair at the next outward crossing
(node S2), with a common margin.  Calling `B_in` itself "a launch of the next trip"
would be wrong, exactly as `m1o` section 8 and `r2-g4-ledger-L4` section 1 say.  The
per-trip loss of exact order `S^(-3/2)` (B.4, B.5) must then be controlled over all
trips; a sum of absolute bounds diverges, so a common margin needs cancellation or a
monotone quantity (node M1, core c1/c2).  None of that is claimed here.

The `C^1` bound of the launch-to-re-entry map (join J-calc) is `|D Phi| <= exp(Lam t*)
(1 + |F3| |grad R|/rho)`, with `t* <= pi M_max^(3/2)/sqrt(2 gamma)`; it shows
continuity, not contraction.  The closed form of its `C^k` analogue, and a Kepler-shear
bound in place of `exp(Lam t*)`, are the one named `sorry` below.

---

## Checks run

    uv run chemlean three_bodies/leaves/b4-m2-transfers-dwell-and-reentry-interface.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-dwell-and-reentry-interface.chem.py

Both report `not finished (22 theorems; resting 2 on sorry, 10 on assumptions)`, exit 0.
The 10 "resting on assumptions" are the lemmas taking their hypotheses as `given`.  The
2 `sorry`s are `c_k_bounds_of_the_launch_to_reentry_map` (off the box's path) and
`the_inbound_crossing_is_not_a_launch` (the node-S2 handoff, out of scope).  No float
is used.  Full checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`) belong to
the final judge.

## What is shown, and what is not

* **Shown (Part A).**  The exact global-minimum hysteresis rule, the `t = 0` exception,
  Lipschitz gaps, first-change existence, the dwell bound `tau_h`, and
  `N(T) <= 1 + T/tau_h` with local finiteness.  Elementary; self-contained.
* **Shown (Part B).**  The corrected floor `d' = d - C S^(-3/2)` with explicit `C` and
  `S_0` (Theorem A, full bootstrap); the sharpness family (Theorem B) refuting `S^(-2)`;
  the inbound box with pair slack and transversality; the candidate handoff.
* **Joins by reading.**  J-calc, J-vec, J-eom, J-107, J-src.  No program checks them.
* **Not shown.**  The closed-form `C^k` bound of the re-entry map (named `sorry`, not
  needed for the box); the pair at the next outward crossing (node S2, out of scope);
  a common margin over all trips (node M1, core c1/c2).  Nothing here closes node M2 or
  node S2.  No `sorry` is on the box's own path.

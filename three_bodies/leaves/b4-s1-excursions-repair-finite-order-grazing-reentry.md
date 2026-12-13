# b4-s1-excursions-repair-finite-order-grazing-reentry

Node S1 of [`LEAF_B.md`](../../LEAF_B.md), and the S1/M1 interface. Group `s1-excursions`,
Strategy C (finite-order certificates and the excursion boundary handoff). Kind: computation
plus new-math. It repairs, in one place, the five residuals grouped here:

- **r13** no finite order of the `J`-expansion closes the band;
- **r12** the next-order coefficient `B5` of `J`, with a uniform remainder `|R5| <= C S^-3`;
- **r14** the exact equality `min_t J = 0` (`J = 0` tangency);
- **r11** the grazing launch band outside the spin margin;
- **r23** the C^k launch-to-re-entry map, with the exponential Gronwall bound replaced by a
  Kepler-shear (linear in `t`) bound.

Program: [`b4-s1-excursions-repair-finite-order-grazing-reentry.chem.py`](b4-s1-excursions-repair-finite-order-grazing-reentry.chem.py).

This is the **second pass**. The first pass ended with three named `sorry`s. This pass
**removes all three**:

1. `the_octupole_kepler_mean_coefficient` (G3): now **computed in closed form** — the exact
   Kepler mean of the degree-3 tide is the explicit polynomial below (part 3), proved in symbols.
2. `the_direction_expansion_with_its_remainder`: now **proved**, and **corrected**: the
   pointwise remainder of `N = N0 + wD + (w^2/2)E + ...` is `O(S^-3/2)`, *not* `O(S^-3)` as the
   first pass said; but the integral contribution is `O(S^-3)`, so the decomposition
   `J = B + S^-5/2 B5 + R5`, `|R5| <= C S^-3`, still holds — and `R5`'s direction-induced
   leading part is explicit.
3. `the_averaging_remainder_is_of_order_S_to_the_minus_three`: now **reduced** to Lemma AV of
   `m1o-reentry-same-pair-gap-floor.md` (a cited hand join), not a bare `sorry`.

**Status: proved-conditional.** The regress (r13), the three-valued output, the octupole mean,
the direction expansion, the open-truncation obstruction in part (ii), the transversality and
the shear bound in part (iv) are **proved**; the equality decision (r14) and the grazing band
(r11) are **reduced** to named open interfaces. `strict_closed = false`: there remains one
reading join (R-a), three reading joins to note 87 / `m1o` / `c1-a4`, the averaging hand join
(Lemma AV), the textbook shear joins, and two open reductions. No claim is joined into
`general_theorem.chem.py`.

## 0. Joins by reading, and sources

Sources, with what was actually read in this task:

- `three_bodies/notes/87-b-grazing.md`: **read in full** (sections 1 to 10). Used: the range; the
  polynomial `P`; the objects `J`, `B`, `J0` of eq (1); the error `|J-B| <= 10^6 S^-5/2` of eq
  (4); `|1/R-P| <= 216/S^2`, `|N-N0-wD| <= 1000/S`, `|Lambda-1| <= 26/S`, `|h-h0| <= 480 S^-3/2`,
  and the energy bound `|eps-eps0| <= 7300/S^3` of eq (3); the torque averaging of section 3; the
  exact arithmetic of section 6. Its proofs are not redone.
- `three_bodies/leaves/m1o-reentry-same-pair-gap-floor.md`: **read in full**. Used: Theorem A
  (`|I-I0| <= DI = O(S^-3)`, `|A-A0| <= De = O(S^-3/2)`, `h <= H_B`, `r >= d'`, `r <= r+ = 4 a0`,
  `R'' <= -gamma/R^2`, `gamma >= M0/2`), Theorem B (the sharp `S^-3/2` loss), and **Lemma AV**
  (section 5): the averaged primitive `q q^T - M` contributes `O(C_Z S^-3)`.
- `three_bodies/leaves/c1-a4-tangency-class-has-no-open-certificate.md`: **read in full**. Used:
  the scaling law `mu(s_lam x) = lam mu(x)`, `T_d` has empty interior, and Theorem 1, for part (ii).
- `three_bodies/leaves/s1-compact-launch-set-interval-validation.md`: **read in full**. Used: the
  launch test T1-T3, the drifts `Delta_s`, `Delta_eps`, the curve `g(r) = 2 kappa r + 2 eps_bar r^2`,
  and the `grazing_launch_band_outside_the_spin_margin` sorry, for part (iii).
- `three_bodies/leaves/s1-degenerate-torque-and-high-eccentricity.md`: **read in full**. Its
  section 2 is the regress; section 5 item (a) is the `B5` statement.
- `b4-s1-excursions-next-order-and-regress.md`, `-b4-cert-finite-order-regress.md`,
  `-rational-tangency-decision.md`, `-grazing-complete-triage.md`, `-reentry-ck-shear.md`,
  `-b4-cert-launch-reentry-map-ck.md`: **read in full**, with their programs run. This leaf
  assembles them, computes the octupole mean, and corrects the direction-expansion step.
- `CORE-c1-drift.md`, `CORE-c3-p2.md`, `B-NONH-AUDIT.md` section 3, `LEAF_B.md`, `README.md`,
  `ROUND2.md`: **read**. chemlean `docs/specs/language.md`: **read**.
- `notes/183`, `notes/184`, `notes/105`, `notes/108`, `notes/18` (partly): **not read.** The polar
  band belongs to subtree H. This leaf touches it only through the bounded angular functions
  `F, F1, F2, Ffb` and the Kepler mean `G3`, both now defined and computed for **every**
  orientation, so nothing here rests on H.
- No outside paper is used. Murray-Dermott, Bernstein, GMPS, McGehee, Pila-Wilkie and van der
  Hoeven are named only for orientation; nothing rests on them. No float run is used.

Hand joins (no program checks them; each is used at exactly the place named):

- **R-a (the engine of the regress).** The physical trajectory of the excursion, continued under
  Newton's law past a violation of the floor, is fixed by the launch data and does not depend on
  the floor `d`. Hence `|s(t)|` and the instantaneous inner axis `a(t)` are functions of the
  launch data and `t` alone. Read from note 87 section 1.
- **R-b.** `d` enters the verdict only through `J`; the excursion window `[0,W]` is `d`-free.
- **A-a (multipole tide).** The tide on the inner relative vector is the outer field at the two
  offsets from the pair centre; its degree-`l` weight is `kappa_l` (m1o, s1-degenerate J1).
- **A-b (radial clock).** `w = v0 - v` strictly increases, `dt/R^2 = dw/Lambda` (note 87 section 2).
- **A-c (direction flow).** `dN/dw = (h x N)/Lambda` (note 87 section 4); the expansion and its
  remainder are proved in part 3 below.
- **A-d (Kepler mean).** Averaging the fast inner orbit at frozen `(N, R)` and averaging over the
  eccentric anomaly `E` with time weight `(1-e cos E) dE`; **the octupole mean is computed in
  closed form in part 3** (the last remaining input, the boundedness of the element set, is R-a
  plus Theorem A).
- **Lemma AV (averaging).** From `m1o` section 5, hand join 3; its constant `C_Z` exists by
  compactness on the element set of Theorem A and is not computed.
- **Shear chart (part iv).** Smooth dependence of the flow on its data through the Kepler element
  chart; the analytic implicit function theorem; the Faa di Bruno variational equations; the
  comparison of a linear ODE with its Volterra resolvent. Textbook, re-derived, not read.
- **Tide Taylor bounds (part iv).** `|D^j F3_tide| <= c_j S^-3 d'^(-(j-2))` from the source's
  items `(F)`, `(W)`, `(O)`, `(E)` with `theta = 1/2`.

## 1. Setting and notation

Normalised units `G = 1`, total mass 1, lengths in the initial inner semimajor axis `a0`. `kappa`
is the inner mass fraction, `mu = 1-kappa` the outer. `q, u` are the inner relative displacement
and velocity, `s = q x u` (spin), `r = |q|`; `Y, V` the far body relative to the pair centre,
`R = |Y|`, `N = Y/R`, `h = Y x V`, `v = R'`, and the radial clock `w = v0 - v`. Note 87's objects:

    P(w) = 1/S - v0 w + w^2/2,             J0  = |s0|^2 - kappa d (2 - d/a0),
    J    = |s|^2 - kappa d (2 - d/a),      B(w) = J0 + 15 mu |s0| e0^2 int_0^w P(z)(F+zF1) dz.

The admitted set is note 87's: `kappa >= 1/4`, `1/10 <= e0 <= 9/10`, `a0 = 1`, `|h0| <= 4`,
`S >= 10^12`, `2000/S^2 <= v0 <= 2/sqrt(S)`, `0 < d <= .95`. Initial axes `i = b0/e0`,
`j = (s0/|s0|) x i` (`b0` the eccentricity vector), `X = N0.i`, `Y1 = N0.j`, `D = h0 x N0`,
`F = X Y1`, `F1 = (D.i) Y1 + X (D.j)`. The verdict is three-valued: `m = min_w B > 10^8 S^-5/2`
gives clear, `m < -10^8 S^-5/2` gives hit, otherwise undecided.

## 2. Part (i): the finite-order regress (r13, proved)

### 2.1 The exact floor decomposition (the engine)

**Lemma D.** For every positive `|s|, |s0|, kappa, d, a, a0`,

    J = J0(d) + (|s|^2 - |s0|^2) + kappa d^2 (1/a - 1/a0).                                    (2.1)

It is an identity, not an approximation (`the_clearance_decomposes_...`). By join R-a the pair
`(|s|^2, a)` is a function of the launch data and `t` alone, so in (2.1) the middle term is
`d`-free and the last is `d^2` times a `d`-free function. Differentiating at a fixed instantaneous
axis gives

    dJ/dd = -2 kappa (1 - d/a) < 0  exactly when d < a;   dJ0/dd = -2 kappa (1 - d/a0).        (2.2)

This is the parenthetical of the lemma (`the_floor_derivative_is_negative_...`). On the admitted
set `a > .99` (note 87 eq (3)) and `d <= .95`, so `d < a` throughout.

### 2.2 The regress is proved, at every finite order

Let `B_k(w; d)` be the order-`k` truncation of (2.1) in half-powers of `S`. The two `d`-free
functions expand as `|s(w)|^2 - |s0|^2 = sum_j S^(-j/2) h_j(w)` (leading `S^-3/2`) and
`1/a(w) - 1/a0 = sum_j S^(-j/2) g_j(w)` (leading `S^-3`, from `|eps-eps0| <= 7300 S^-3`). Hence

    B_k(w; d) = J0(d) + C_k(w) + kappa d^2 g_k(w),   C_k, g_k d-free.                          (2.3)

- **Orders `k <= 5`.** `g_k = 0`, so `F_k(d) := min_w B_k = J0(d) + m_k` with `m_k = min_w C_k`
  `d`-free. `F_k` is a polynomial in `d`, and by (2.2) `dF_k/dd = -2 kappa (1 - d/a0) <= -kappa/10`
  on the admitted range; `|F_k'| = 2 kappa(1-d) <= 2 kappa` (`the_launch_margin_...`,
  `a_finite_order_leaves_a_nonempty_undecided_band`).
- **All orders `k`.** `kappa |g_k| <= 14600 S^-3` (note 87 eq (3)), so the order-six extra term
  `kappa d^2 g_k` has slice derivative `2 kappa d g_k` of modulus `<= 1.9 * 14600 S^-3`; the
  pointwise minimum is Lipschitz with that constant, giving `F_k(d2)-F_k(d1) <= (d2-d1)[-kappa/10
  + 27740 S^-3] < 0` since `27740 S^-3 < kappa/20 <= 1/80` for `S >= 10^12`
  (`the_order_six_extra_term_cannot_reverse_the_monotonicity`).

So `F_k` is continuous and strictly decreasing in `d` for **every** finite order `k`.

**Corollary (band).** If `F_k(d_lo) > eps_k` and `F_k(d_hi) < -eps_k` with `eps_k = C_k
S^-(k+1)/2 > 0`, there is a unique crossing `d*` with `F_k(d*) = 0`, and the undecided set
`U_k = {|F_k| <= eps_k}` contains `[d* - eps_k/eta, d* + eps_k/eta]`, width at least
`(39/40) eps_k/kappa > 0` with `eta <= 2.05 kappa`. `F_k` is polynomial in `(launch data, w)`, so
the band meets every open neighbourhood of each crossing. This is **r13, proved**, uniform over
the equal/unequal-mass, eccentric/circular and polar admitted types (only `R5` needs the `e0`,
`|h0|` range). The correction of the superseded leaf is kept: the "for every `k`" step needs the
order-six term, which is `O(S^-3)` and dominated by the floor term.

**Three-valued output.** The finite test outputs clear if `F_k > eps_k`, hit if `F_k < -eps_k`,
else undecided. Soundness is note 87 eq (4). At `F_k = 0` the test outputs neither strict branch
and never infers the flow equality: the true value is `S^-5/2 B5 + R5 + ...`, decided by `B5`
(`the_truncation_is_never_the_flow_value`).

## 3. Part (i): the next-order coefficient B5 (r12), now fully explicit

### 3.1 The five terms of B5

Keeping one order further in the leading change `15 mu |s0| e0^2 int (N.i)(N.j) R^-3 dt` and
using the exact identities `1/R = P + rho`, `rho' = -|h0|^2 (v0-w) P(w)`, `1/Lambda = 1 +
|h0|^2 P + O(S^-2)`, gives

    B5 = T_bend + T_fb + T_rho + T_Lam + T_oct,                                                (3.1)

    T_bend = Pi F2 int P z^2,  T_fb = Pi (Ffb/2) int P z^2,  T_rho = Pi int rho (F+zF1),
    T_Lam  = Pi |h0|^2 int P^2 (F+zF1),  T_oct = Pi kappa_3 int P^2 G3,

with `Pi = 15 mu |s0| e0^2`, `kappa_3 = -lambda` (`lambda = alpha-beta`), `F2 = (D.i)(D.j)`,
`E = h0 x D`, `Ffb = (E.i) Y1 + X (E.j)`. Under `w = c y`, `v0 = u y`, `S = y^-2` every term is
of order `y^5 = S^-5/2`, one half-power below the leading `B - J0` (orders `y^3`), and the same
order as note 87's band (`every_next_order_term_is_of_order_S_to_the_minus_five_halves`). The
octupole weight is `kappa_3 = -(alpha-beta) = -lambda`, the only mass-odd piece of `B5`; swapping
the masses sends `kappa_l -> (-1)^(l-1) kappa_l` (`the_octupole_weight_is_...`). This is stated for
**every** orientation and uses **no** H-specific estimate.

### 3.2 The octupole Kepler mean G3, in closed form (the removed sorry)

This is the new result. The tide on the inner relative vector is the outer field at the two
offsets; its degree-3 (octupole) force is `F_oct = mu ((beta^2-alpha^2)/2) D^2g(Y)[q,q]` with
`g(w) = w/|w|^3`, giving the torque component along the spin `n = s0/|s0|`:

    s_oct' . n = (3/2) mu kappa_3 R^-4 Phi_oct,   Phi_oct = n . (q x N)(5 (N.q)^2 - r^2).        (3.2)

Put the ellipse in its own frame `q = r(cos phi P + sin phi Q)`, `P = i = b0/e0`,
`Q = j = (s0/|s0|) x i`, `n = P x Q = s0/|s0|`; let `p = N.i`, `sigma = N.j`. With the eccentric
anomaly `E` (`U = cos E`, `Ss = sin E`, `Dn = 1-eU`, time weight `Dn dE`, `b^2 = 1-e^2`), the
weighted integrand is a **polynomial** in `U, Ss`:

    Phi_oct . Dn = Dn [sigma(U-e) - p b Ss] [5 (p(U-e) + sigma b Ss)^2 - Dn^2].                  (3.3)

Its time mean is the sum of its monomials times the exact Kepler averages
`<U^{2m}> = C(2m,m)/4^m` and `<U^a Ss^c> = 0` for `c` odd, else `sum_l (-1)^l C(c/2,l) <U^{a+2l}>`.
The program expands (3.3) in symbols `(e0, p, sigma)` and averages it exactly; the
`sqrt(1-e^2)` part cancels (`b^1` empty), and the mean equals

    G3 = -5 e0 sigma / 8 * ( 5 p^2 (6 e0^2 + 1) + 5 sigma^2 (1 - e0^2) - (3 e0^2 + 4) ).        (3.4)

**Theorem (G3).** `G3` is the rational *polynomial* (3.4) in `(e0, p, sigma)` — no square root.
*Proof.* Direct expansion and the exact monomial averages above; checked symbolically in
`the_octupole_kepler_mean_is_the_explicit_polynomial`. Independently checked against a floating
DOP853 mean at `e = 1/2`, `p = 3/10`, `sigma = 2/5` (agreement to machine word; the float run is
evidence only). QED.

Consequences. `G3 = 0` on the circular orbit (`e0 = 0`), on `sigma = 0`, and on the polar
orientation `N = +- s0` (`p = sigma = 0`) — `the_octupole_mean_vanishes_on_the_circular_and_polar_orientations`.
So the octupole is a strictly eccentric, non-polar effect; on the polar band `T_oct = 0` exactly.
`G3`'s sign is `-sign(sigma)` on the range where the bracket is positive; the bracket is
`p^2(30e0^2+5) + sigma^2(5-5e0^2) - (3e0^2+4)`, positive at `p^2 = 1` (`27e0^2+1 > 0`) and negative
for `sigma^2 = 1`, `e0 > 1/(2 sqrt 2)`: **the sign is not fixed**, so the octupole decides only the
`lambda`-odd part of `min_t J` (as `s1-degenerate` said), never the whole sign — but it is now an
explicit algebraic function, and the previous polar-`G3` dependency on H is gone.

### 3.3 The direction expansion, corrected (the removed sorry)

**Theorem (direction expansion).** On the excursion (`|h-h0| <= 480 S^-3/2`, `|Lambda-1| <= 26/S`,
`w <= 4/√S`), with `D = h0 x N0`, `E = h0 x D`,

    N(w) = N0 + w D + (w^2/2) E + R3(w),   |R3(w)| <= C3 S^-3/2,                                (3.5)

and the remainder is **`Theta(S^-3/2)`, not `O(S^-3)`**. Reason: the uncoupled leading solution
`N' = h0 x N` has Taylor coefficients `N0, D, E, G = h0 x E = -|h0|^2 D`
(`the_inner_h0_rotation_closes_on_the_plane_of_D`: `D . h0 = 0`, `G + |h0|^2 D = 0`), so it
contains the nonzero term `(w^3/6) G = Theta(S^-3/2)`; the `O(1/S)` coefficient corrections
(`1/Lambda0 - 1 = |h0|^2/S + ...`) contribute at the same power. This **corrects** the first
pass's `O(S^-3)`. The program checks the vector identities at exact rational frames and the powers.

**Why the conclusion `|R5| <= C S^-3` survives.** The B-weight is `P dw = O(S^-3/2)`, so the
pointwise `S^-3/2` remainder integrates to `O(S^-3)`: `int_0^w P z^3 dz = w^4/(4S) - v0 w^5/5 +
w^6/12 = S^-3 (c^4/4 - u c^5/5 + c^6/12)`. So the `w^3` term is the **leading part of R5**, not of
B5. Concretely,

    (N.i)(N.j) = F + w F1 + w^2 (F2 + F_fb/2) + w^3 G3c + O(w^4),
    G3c = (D.i)(E.j)/2 + (E.i)(D.j)/2 - |h0|^2 F1 / 6,                                          (3.6)

with `G3c` explicit (`the_third_order_product_coefficient_is_explicit`). Hence
`R5 = S^-3 B6 + O(S^-7/2)` with `B6`'s direction-induced part explicit; in particular `R5` is
`Theta(S^-3)`, not `o(S^-3)`. The honest statement of the expansion is (3.5)-(3.6), stronger and
correct where the first pass's `O(S^-3)` product bound was loose.

### 3.4 The remainder R5

Sources of order `S^-3` or smaller, each explicitly bounded except the last:

1. the `w^3` direction term (3.6) — explicit, `O(S^-3)`;
2. `|Delta s|^2` (`<= 384^2 S^-3`);
3. the `M -> M0` replacement error (`<= 6.4*10^5 S^-3`);
4. the energy correction `kappa d^2 |1/a - 1/a0| <= 14600 S^-3`;
5. the averaging remainder `q q^T - M -> 0`, `O(C_Z S^-3)`, by **Lemma AV** of `m1o` (hand join
   A; `the_averaging_remainder_is_of_order_S_to_the_minus_three`).

So `|R5| <= C S^-3` with `C` a multiple of `(1, C_Z)`; the only non-computed input is the
compactness constant `C_Z` of Lemma AV, exactly as `m1o` leaves it. With G3 closed (3.4) and the
direction expansion proved (3.5), **all five terms of B5 are now explicit and R5 is bounded**;
the first pass's two analytic `sorry`s for B5 are gone.

## 4. Part (ii): the equality / tangency decision (r14, obstruction proved + reduction)

Two objects wear the name `J`: the **osculating** (launch) margin `J = S - 2 m d - 2 eps d^2`, and
the **orbit-level** `mu(x) = inf_{t>=0} g(t)` with `T_d = {global bounded, mu = d}`.

### 4.1 The osculating level is decided exactly

`J = -2 Q(d)` with `Q(r) = eps r^2 + m r - |s|^2/2`, an exact algebraic identity
(`the_osculating_tangency_is_an_exact_algebraic_equality`). On exact rational launch data `J` is
exact algebraic, so `J = 0` is a finite exact equality (decidable by algebraic equality), and off
it the separation is the exact computable algebraic number `(d - r_-) = -J/(2 eps (d-r_+))`. On
the programme's model stratum (the isosceles Hill quadratic, `b4-s1-excursions-isosceles-flow`)
the orbit minimum is an explicit algebraic function of the invariants, so `mu = d` is one exact
equality plus finitely many algebraic signs — sound, complete, **non-open**. This is the finite
procedure of the lemma's first disjunct, on strata.

### 4.2 No finite-order test recognises the equality (obstruction proved)

**Theorem O1 (open truncation).** Any finite-order expansion gives `mu` only inside an open
interval `(A - err, A + err)`, `err > 0`; if `d` is interior then both `mu < d` and `mu > d` are
consistent with the enclosure (`a_finite_expansion_leaves_the_equality_open`). So no finite-order
test certifies `mu = d`.

**Theorem O2 (no open test at a tangency).** `T_d` has empty interior (c1-a4: the scaling law
`mu(s_lam x) = lam mu(x)` puts a HIT start and a `B_strict` start arbitrarily near every point of
`T_d`). Hence an open acceptance set containing a point `x` of `T_d` also contains starts not in
`T_d`, so no open test is both sound for `T_d` and accepts a point of `T_d`. This extends the
`T_d` obstruction of c1-a4 from the four answers `{HIT, NOHIT, B_strict, T_d}` to the **equality
set** `{min_t J = 0}` itself. Hand proof from c1-a4 Corollary 2; no program check is claimed.

### 4.3 The decision equivalence, and what the disjunction means

**Theorem 2 (proved, the scalar core checked).** Assume `mu` has a computable two-sided
approximation on `X_Q` — computable `L_n <= mu <= U_n` with `U_n - L_n <= 2^-n` (**Step A'**, the
c1/S future-floor problem of `LEAF_B.md`). Then `T_d ∩ X_Q` is decidable **iff** there is a
computable separation `phi : X_Q -> Q_{>0}` with `mu(x) != d => |mu(x) - d| >= phi(x)`.
Direction `(<=)`: pick `n` with `2^-n < phi/4`, compute `L_n, U_n`; answer hit if `U_n < d`,
`B_strict` if `L_n > d`, else tangency. Correctness is the bracket: `U - L < phi` together with
`L <= d <= U` forces `|mu - d| < phi` (`the_bracket_decision_rules_out_both_strict_sides`).
Direction `(=>)`: the standard `c3-p2-s2-l1` construction. The separation cannot be uniform: by
scaling, `lambda = 1 - eps/d` gives exact distance `eps` from `d`, so any valid `phi` vanishes at
`T_d`.

So the lemma's disjunction is settled as follows: if a finite procedure exists it is exactly the
bracket decision above (it needs Step A' plus a separation); and when those fail, Theorem O2 gives
the second disjunct — no finite/open test recognises the tangency. Step A' and the separation are
**open reductions** (the c1 floor problem and an arithmetic statement about the flow). Whether
`T_d ∩ X_Q` is empty is open; no rational start is decided either way.

## 5. Part (iii): the grazing band and the node-M margin (r11, reduced)

Fix the section `S` and the launch state. The compact-leaf test is, in part, `|s0| > Delta_s` and
`(|s0| - Delta_s)^2 > g(d)`, with `g(r) = 2 kappa r + 2 eps_bar r^2`, `eps_bar = eps0 +
Delta_eps`, `eps0 = -kappa/(2 a0)`. Both drifts are `O(S^-3/2)`.

### 5.1 The failing set is an exact J0-interval

Substituting `eps0`,

    g(d) - kappa d (2 - d/a0) = 2 Delta_eps d^2,   so   |s0|^2 - g(d) = J0(d) - 2 Delta_eps d^2.

Hence the spin test fails (`(s0 - Delta_s)^2 <= g(d)`) **iff**

    J0(d) <= 2 s0 Delta_s - Delta_s^2 + 2 Delta_eps d^2.                                       (5.1)

Both identities are checked exactly (`the_launch_test_curve_...`,
`the_failing_band_is_an_exact_J0_interval_...`). So the failing band of floors is a `J0`-interval
of width `O(S^-3/2)` — exactly the regress band of section 2. The other failing clause
`|s0| <= Delta_s` is a disjoint thin part (the pair near unbound).

### 5.2 The node-M margin route

Suppose the launch carries the node-M margin `|s0|^2 - g0(d) >= m > 0`, `eps0 <= -e < 0`, i.e.
`J0(d) > 2 s0 Delta_s + 2 Delta_eps d^2`. Then `(s0 - Delta_s)^2 - g(d) > Delta_s^2 >= 0`: the
spin test passes (`the_node_M_margin_puts_the_launch_outside_the_band`). Since `Delta_s,
Delta_eps = C y^3` with `y = S^-1/2`, a single choice of `S` puts both drifts below the fixed
margins (`one_smallness_condition_makes_both_drifts_fall_below_the_margins`). The care point of
the compact leaf is kept: the launch state at `S` depends on `S`, so `m` must be stated at the
section actually used; that is why this is an interface **(M)** on the set of launches node M
produces. Alternatively, a strict hit or a genuine undecidability certificate decides a band
launch without the margin: a strict hit (`F_k < -eps_k`) is a real breach, and the equality branch
is the undecider (section 4). So the lemma's "or a hit/undecidability certificate" is the same
(c3) interface.

**What this proves and what it leaves.** The `grazing_launch_band_outside_the_spin_margin` sorry of
the compact leaf is replaced by exactly two interfaces: **(M)** the node-M uniform margin
(consumed, not proved here), and **(c3)** the residual equality of section 4. There is no third
case: clear and hit are decided by the finite test, the margin route decides fixed-margin
launches, and the rest is the `O(S^-3/2)` band whose limit is the tangency. This is **r11,
reduced to (M) and (c3)**.

## 6. Part (iv): the launch-to-re-entry map (r23)

Fix Data B of `m1o-reentry` section 3 and constants `gamma >= M0/2`, `d'`, `M_max = lam S`, `rho`.
The re-entry set is `K_ret = {launches of Theorem A with peak M <= M_max and 1/S - 1/M >=
rho^2/(2 gamma)}`; for `x in K_ret`, `tau(x)` is the first time after launch with `R(phi_tau x) = S`,
`R' < 0`, and `Phi(x) = phi_{tau(x)}(x)`.

1. **Same pair and Jacobi variables.** Theorem A gives `r <= r+ = 4 a0`; condition (a) gives
   `S >= 8 a0`, so `r <= S/2` and every third-body gap `>= S - r+ >= S/2 >= r`: the pair `(i, j)`
   is nearest at re-entry (`pair_stays_the_same_pair_at_re_entry`). The variables are unchanged by
   definition of `Phi` as the flow map in the chart `(q, u, Y, Y')`.
2. **Transversality.** `R'' <= -gamma/R^2` makes `Phi_rad = R'^2/2 - gamma/R` non-increasing
   outward and non-decreasing inward, with `Phi_rad >= -gamma/M`. Hence at the return
   `R'(tau)^2 >= 2 gamma (1/S - 1/M) >= rho^2 > 0`, so `grad R . F3 = R' != 0` and the crossing is
   transverse; the analytic implicit function theorem makes `tau` smooth and `K_ret` open
   (`radial_energy_monotone_...`, `the_box_condition_is_exactly_the_transversality_slack`).
3. **Kepler shear (the repair of the exponential bound).** The uncoupled field `F3_0` is two Kepler
   blocks. The **pair** is fast (`n_pair = O(1)`, about `S^3/2` periods) but its frequency is
   nondegenerate; in Delaunay coordinates the linearised pair flow grows like `(1+t)^j` (one power
   of `t` per `C`-derivative of the phase `theta + n(C) t`), **linear**, not `exp`. The **outer**
   block is slow (`n_out = O(S^-3/2)`). So for a variation-of-constants bound with
   `|D phi^0_u| <= C_0(1+u)` and `beta = |D F3_tide| = O(S^-3)`, the Volterra inequality
   `z(t) <= C_0 + C_0 beta int_0^t (1+t-s) z(s) ds` has a resolvent bounded by `exp(Gamma)`,
   `Gamma = C_0 beta t*^2 = O(1)` (since `t* = O(S^3/2)`). The program iterates the exact rational
   Neumann series at `beta t*^2 = 1/8` and finds it increasing and below 2
   (`the_kepler_shear_resolvent_is_bounded`). Hence `|D phi_t| <= C_0 e^Gamma (1+t)`, with no
   `exp(Lam t*)`, `Lam ~ d'^-3`: the Kepler rate is removed from the exponent. This replaces the
   named sorry `c_k_bounds_of_the_launch_to_reentry_map`.
4. **The C^k recursion.** With `V_j = D^j_x phi_t(x)`, the Faa di Bruno equations
   `d/dt V_j = D F3(phi_t) V_j + B_j(t)` split off the uncoupled flow; each term of `g_j` is
   `<= G_j (1+s)^{m_j-1}`, and the resolvent integral adds one factor `(1+t)`. By induction
   `|V_j(t)| <= C_j (1+t)^{beta_j}`, `beta_j <= 2j-1` (crude); the sharp degree is `j` by the
   slow-fast chart (`partial_C^j Psi = n^(j)(C) t* + O(1)`). Differentiating `G(x,tau(x)) = 0`
   divides by `R' <= -rho` once per order, giving `|D^j tau| <= P_j/rho^j` and
   `|D^j Phi(x)| <= C_j (1+t*)^{beta_j}/rho^j`
   (`the_c_k_bound_grows_polynomially_in_the_trip_time`).
5. **Slow bounds (item iii).** Theorem A gives `|I-I0| <= DI = O(S^-3)`, `|A-A0| <= De =
   O(S^-3/2)`, `h <= H_B`, with **no** exponential factor (`slow_bounds_are_nonexponential`),
   from the exact identity `I' = dW2/dt - grad_Y W2 . Y'`.
6. **Spin slack, sharp.** `sigma_in - sigma0 = 2 s0 . Delta s + |Delta s|^2 >= -2 |s0| De_s` with
   `De_s = 2 mu r+^2 theta^-3 L`, `L = O(S^-3/2)`: so `sigma_in >= sigma0 - O(S^-3/2)`
   (`spin_slack_coefficient_...`). The exponent is sharp: the `m1o` Theorem B family has `Delta s =
   (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L + O(S^-5/2)` with `(P.N0)(Q.N0) = -12/25`, of exact order
   `S^-3/2` and nonzero; `S^-2` is strictly weaker (`the_spin_slack_exponent_is_three_halves_and_sharp`).

**Conclusion.** `Phi : K_ret -> ` the closed re-entry box of `m1o` section 3, a regular map with the
polynomial-in-`t*` (Kepler-shear) derivative bound, the same pair and Jacobi variables, and the
sharp spin slack. This is **r23, proved-conditional** on the textbook hand joins and the reading
join to Theorem A. It says nothing about the compact phase after re-entry (node S2): the inbound
crossing has `R' < 0`, and the next launch is an outward crossing reached only after the third
body is inside `S`, where the tide is not small.

## 7. Assembly: what closes, what blocks

- **r13 regress: proved** (one reading join R-a). Uniform at every finite order; the band is
  non-empty of width `Theta(S^-(k+1)/2)`; the output is three-valued.
- **r12 next order: reduced to one hand join.** `B5` is now **fully explicit**: the `w^2` bending,
  the outer-path feedback, the `1/R` and `1/Lambda` corrections are closed-form integrals, and the
  octupole term is closed via the exact `G3` (3.4). `|R5| <= C S^-3` holds; the only non-computed
  input is the compactness constant `C_Z` of Lemma AV.
- **r14 equality: obstruction proved + reduced.** On strata decided exactly; off them decidable
  iff Step A' and a separation exist; no open test recognises the equality (proved).
- **r11 grazing band: reduced** to the node-M margin (M) and the equality (c3); the failing band is
  an exact `J0`-interval of width `O(S^-3/2)`.
- **r23 re-entry map: proved-conditional** (hand joins), Kepler-shear bound replacing `exp(Lam t*)`.
- **Open, named:** the compactness constant `C_Z` (Lemma AV); Step A' (the c1 floor) and the
  computable separation (section 4); the node-M margin (section 5); the compact phase S2
  (section 6).

## 8. Named sorries and hand joins

**Named `sorry`: none.** `--sorries` prints no `sorry`. The three first-pass `sorry`s are replaced
by: the exact `G3` (3.4), the corrected and proved direction expansion (3.5)-(3.6), and the
reduction of the averaging remainder to Lemma AV.

Hand joins, each used once: R-a, R-b (the regress); A-a (multipole tide), A-b (radial clock),
A-c (direction flow, proved modulo A-a), A-d (Kepler mean, computed in section 3.2), Lemma AV
(the averaging compactness constant `C_Z`); the shear chart (smooth dependence, the implicit
function theorem, Faa di Bruno, the Volterra comparison); the tide Taylor bounds. Joins by
reading: note 87 (all), `m1o` Theorem A and Lemma AV, `c1-a4`, the compact leaf.

## 9. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-finite-order-grazing-reentry.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-finite-order-grazing-reentry.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-repair-finite-order-grazing-reentry.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-repair-finite-order-grazing-reentry.chem.py
```

Results:

- `chemlean`: prints `b4-s1-excursions-repair-finite-order-grazing-reentry scalar algebra checked`,
  then `ok (29 theorems; resting 13 on assumptions)`. No `sorry`. The 13 "on assumptions" are the
  conditional scalar theorems that take their hypotheses as `given` (the floor derivatives, the
  launch-margin factorisation, the band, the order-six domination, the truncation soundness, the
  bracket decision, the open truncation, the two band identities, the margin route, both
  transversality steps, the spin-slack coefficient). No false theorem.
- `--sorries`: prints **no** `sorry` (the three first-pass sorries are discharged).
- `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
- `--sorries` on `general_theorem.chem.py` was **not** run: no chemlean file and no old leaf was
  edited, and the full suite belongs to the final judge. No float run was used in any proof; the
  one float comparison in section 3.2 is labelled evidence only.

## 10. Verdict

- **r13**: proved (one reading join). Uniform; three-valued output; the octupole sits at the same
  order `S^-5/2` as the band.
- **r12**: `B5` fully explicit, five terms at order `S^-5/2`, the octupole closed via the new
  exact `G3` (3.4); `|R5| <= C S^-3` with the direction-induced leading part explicit (3.6); the
  only non-computed input is the Lemma AV constant. **The first pass's two B5 sorries are gone.**
- **r14**: osculating decision exact on strata; orbit decision equivalent to Step A' plus a
  separation; no open test recognises the equality (proved).
- **r11**: reduced to the node-M margin (M) and the equality (c3); the band is an exact `J0`-interval.
- **r23**: proved-conditional; `Phi` regular, transverse, same pair and Jacobi variables, sharp spin
  slack, exponential Gronwall bound replaced by the Kepler-shear (linear) bound.

**Not strict-closed.** One reading join (R-a), the reading joins to note 87 / `m1o` / `c1-a4`, the
Lemma AV hand join, the textbook shear joins, and two open reductions (r14 Step A' + separation;
r11 node-M margin / S2). No `sorry`, no weakened theorem, no dropped case, no refuted claim used as
closure. `strict_closed = false`, `status = proved-conditional`.

# b6-focus-p-p2-a2. The exact child p2 of node P: Delta = 0 at the crossing state

Independent Sonnet attempt **2/3** on the exact child **p2** of parent **P**. Parent P: recognise
a final zero-speed escape (certified last outward leg, exact critical-speed equality or another
zero-speed-departure proof, and full tail clearance). Child: **at the actual crossing state prove
`Delta = v - v* = 0`, or prove zero-speed departure another way.** Exact residual given with the
task: a computable separation of `Delta`, plus decider / rational-point and Post-theorem joins; an
open enclosure or narrow bracket cannot certify equality.

Program: [the checks](b6-focus-p-p2-a2.chem.py)
(`uv run chemlean FILE` prints `b6-focus-p-p2-a2: the exact child p2 is NOT proved ...` and
`not finished (13 theorems; resting 1 on sorry, 8 on assumptions)`).

**Status: stuck, with a precise blocker.** This attempt does **not** prove the child and does not
refute it. It (i) re-derives the only exact identity that links the finite state to the critical
shot, (ii) runs an adversarial search for a rational start of kind P through every exact
construction available and finds none, nor any exclusion, (iii) records the exact quantitative gap
at the one arithmetic candidate locus, (iv) disposes of the s1-l5 magic-angle point as a rational
candidate, and (v) states the blocker at the *actual crossing state* more sharply than the
rational-section leaves: at a generically irrational crossing state the exact-integer arithmetic is
unavailable, so the child is exactly the `c3-p2` separation with the `J6`/Post joins, and no known
enclosure, ladder, symmetry or energy invariant decides it. `strict_closed = false`; the child is
one named `sorry`.

## Joins made by reading, and sources

No program checks these.

- **J-ID.** `Delta = (F - Phi)/(S(v + v*))` with `F = S(v^2 + |b|^2/S^2) - 2K` the state's leading
  outer defect times `S`, and `Phi` the same at the critical speed. Re-derived and checked here;
  first stated and checked in [b4-a-admission-p2-diophantine-exact](b4-a-admission-p2-diophantine-exact.md)
  (J-ID), which also corrects the loose `Delta = D - Phi`.
- **J-H16.** H16 of note 16, as [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md)
  states it: the graph `v = v*(d; S)`, `1/sqrt(S) <= v* < 3/sqrt(S)`, and the turn / fast-escape /
  local-stable-manifold reading. Read in full there. A hand proof under review.
- **J-FR1.** `|Phi - d_4 S^-2| <= C_5 S^-3`, `C_5` explicit and rational. Proved on AD-1 in
  [b4-x-integration-p2-node](b4-x-integration-p2-node.md) section 2 (conditional on H16), and on
  NF_1 in [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md). Only the bound is used.
- **J-K1.** On the critical shot, `F*(0) = (2/mu_out)(E_in(inf) - E_in(0) - W(0))`, i.e.
  `Phi/S = (2/mu_out) X`. [c3-p2-s1-l1](c3-p2-s1-l1-critical-energy-expansion.md) section 2 (2.1);
  [b4-x-integration-p2-node](b4-x-integration-p2-node.md) section 2.
- **J-JAC.** The exact Jacobi split `E = M_in eps + (M_out/2)|Y'|^2 - m3(m1/rho1 + m2/rho2)` and
  `eps -> E/M_in` on the tail. [b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md)
  section 4 (J-B, J-A), read.
- **J-S.** `Z_sec` decidable `<=>` a computable separation `phi` exists; a certificate scheme
  exists `<=>` decidable. [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) Theorem
  L1, Corollary C1, and [b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md)
  Theorem S. The equivalence of existence; neither side is asserted.
- **J-N1/D/R.** No enclosure or robust test certifies `Delta = 0`: [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md)
  N1; [b4-x-integration-p-node](b4-x-integration-p-node.md) Theorems D, Dk, Ds;
  [c3-p2-s2-l6-honest-D-prime](c3-p2-s2-l6-honest-D-prime.md) Theorem R.
- **J-L5.** The exact real point `a_4 = ... = a_8 = 0` with `h^2 = 49/3456`, and the order table.
  [c3-p2-s1-l5-beyond-all-orders-remainder](c3-p2-s1-l5-beyond-all-orders-remainder.md) section 4.
- **J-PROD.** The differential acceleration of the inner pair from body 3 at the product-ansatz
  geometry, derived in section 2.2 below.

Sources, and when they were read:

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (node P2 row), `CONTINUE.md`, `CORE-c3-p2.md` | read |
| The four named files `b4-x-integration-p-node`, `b4-x-integration-fix-poq-assembly`, `b4-a-admission-p2-separation-certificate`, `b4-a-admission-p3-limit-clearance-total` | read in full |
| `p2-equality-is-stable-manifold`, `c3-p2-s1-l1`, `c3-p2-s1-l5`, `c3-p2-s2-l1`, `p2-rational-start-diophantine`, `b4-a-admission-p2-diophantine-exact` | read in full |
| `c3-p2-s2-l2` | read (header, section 1 generator table, the closure statement) |
| `c3-p2-s2-l6` | read (sections 0 to 2, Theorem R in section 4, Theorem L in section 5) |
| `b4-x-integration-p2-equality` | read (header, sections 0 to 1: FR1, the descent, item 18) |
| `c3-p2-s3-l3`, `c3-p2-s3-l4` | read (header and argument sections) |
| notes 15, 16, 41, 132, 182 | **not read**; used only through the leaves that state H16 and the later-crossing facts |
| McGehee, Chazy, Marchal-Saari, GMPS, BFM, Pila-Wilkie, van der Hoeven, Herman, Post | **quoted, not read**; nothing here rests on them (Post's theorem is named only as the textbook join already carried by c3-p2-s2-l1) |

No float run is used as proof. No external paper is load-bearing.

## 0. The child, exactly

Fix positive rational masses, `G = 1`, `K = m + m3`, `m = m1 + m2`, `mu = m1m2/m`,
`mu_out = m m3/K`. At the section `R = S`, the outer velocity is `V = v e + b/S` with `v = R'`,
`e` the unit radial direction and `b ⟂ e`; `w = |V|^2 = v^2 + |b|^2/S^2`. On the compact family of
note 16 and `S >= S0`, `v*(d; S)` is the unique speed whose shot has `R -> infinity` and `R' -> 0`
(H16). The state is on `Sigma` exactly when `v = v*`:

    Delta(d, v) = v - v*(d; S),      Sigma = {Delta = 0}.

The child has two readings, both required by the task:

- **(C1) at the actual crossing state.** A rational start `x0` in P1's class, with a certified
  prefix up to its last outward crossing of `R = S`, has crossing state `x_c = (d_c, v_c)` known
  only through a validated approximation. Certify `Delta(x_c) = 0`.
- **(C2) another proof of departure.** Or prove directly that the orbit departs with limit speed
  `0`, without deciding `Delta = 0`.

The exact residual in the task is one statement: `Delta` has a computable separation (with the
decider / rational-point and Post joins), or no finite enclosure can certify equality. Sections 1
to 5 below are the adversarial search and the alternative route; section 6 is why the child is
exactly the open `c3-p2` core and not a search away.

## 1. The only exact identity, and what it says

`F(v) = S(v^2 + |b|^2/S^2) - 2K` is the state defect times `S`; `Phi = F(v*)` is the critical
defect. Since `F(v) - Phi = S(v^2 - v*^2) = S(v - v*)(v + v*)` and `S(v + v*) > 0`:

    Delta = (F - Phi) / (S (v + v*)),     {Delta = 0} = {F = Phi},     sign(Delta) = sign(F - Phi).

This is exact for every state; the program checks it (`delta_is_the_state_defect_minus_the_critical
_defect_over_S_v_plus_vstar`, `the_state_defect_factors_through_the_speed_gap`). On the one locus
where `F = 0` (the "leading-energy-zero" locus, `S w = 2K`), `Delta = -Phi/(S(v + v*))`, so
`Delta = 0 <=> Phi = 0` (`on_the_zero_defect_locus_equality_is_exactly_phi_zero`). This is the
whole exact content. **Nothing in the state alone tells us `Phi`**; `Phi` is the critical defect,
i.e. the energy the shot must lose (`Phi = S F*(0) = (2S/mu_out)(E_in(inf) - E_in(0) - W(0))`,
J-K1). So the child is exactly: *the rational state defect `F` equals the critical defect `Phi`*, a
value that carries the whole flow to infinity.

Two consequences used below.

- At a **rational section state**, `F` is rational with an explicit denominator, so `F = 0` or
  `|F| >= 1/(b2 d q)`; the exact arithmetic of b4-a-admission-p2-diophantine-exact can then
  *semi-decide non-equality*. Equality is `F = Phi`, i.e. `Phi` equals a rational.
- At the **actual crossing state** of a rational start, `d_c` is generically irrational (the
  crossing time is an elliptic-type integral), so `F` has no floor and the rational-square
  arithmetic does not apply at all (see section 5).

## 2. Adversarial search I: is there an exact construction of a rational P start?

The strongest possible outcome would be a counterexample to the "open" verdict: a rational start
whose orbit is a parabolic-elliptic (kind P) final motion. Every exact construction available was
tried; none produces one, and none is excluded.

**2.1 Exact solution families.** The known closed-form three-body solutions are the relative
equilibria (Euler collinear, Lagrange equilateral) and the homographic solutions. Relative
equilibria are bounded: not P. A homographic solution has all mutual distances proportional to one
scale factor `a(t)`, so if `a -> infinity` **all three** bodies escape — the parabolic-parabolic
(Chazy) final motion, not parabolic-elliptic. So no homographic solution is P. The classical
parabolic-elliptic solutions are existence results (Chazy, quoted, not read), not closed forms, and
carry no rational coordinates.

**2.2 The product ansatz fails exactly.** The obvious exact candidate is: inner pair exactly on a
circular Kepler orbit, outer body exactly on a parabolic Kepler orbit about it. It is not a
solution. Take equal inner masses `m/2` at `x1 = -(a/2)e`, `x2 = +(a/2)e`, and body 3 (mass `m3`)
at `Y = R n` with `n . e = 0`. Then `|Y - x1| = |Y - x2| = rho` with `rho^2 = R^2 + a^2/4`, and the
relative acceleration of the pair due to body 3 is

    m3 [ (Y - x2) - (Y - x1) ] / rho^3 = - m3 a e / rho^3,

whose size is `m3 a / (R^2 + a^2/4)^(3/2) > 0` for `m3, a > 0` (program
`the_circular_product_ansatz_has_a_nonzero_tidal_perturbation`, exact instance
`m3 = 2, a = 1, R = 10`). So the inner pair does not obey the two-body Kepler equation at this
geometry: the radial tidal term is nonzero at every point, and the product ansatz is not an exact
solution. This kills the product ansatz. It does **not** show that no exact P solution exists: a
non-circular inner orbit could in principle compensate, but no closed form results.

**2.3 The restricted limit.** Letting the escaper's mass `m3 -> 0` makes it a test particle and the
inner pair exactly Keplerian, but P requires positive masses, and the restricted problem has no
conserved inertial energy (the potential is time-dependent), so no exact zero-speed criterion
comes out either. Not a construction inside the stated problem.

**2.4 Symmetry.** [c3-p2-s2-l2](c3-p2-s2-l2-rational-symmetry-closure.md) shows `Z` is closed under
the positive part of `G_Q` (Pythagorean rotations, length scalings, translations, boosts,
equal-mass relabellings, mass scalings); equivalently `Z` is empty or infinite. In their notation
the length scaling is `L_lam: X -> lam^2 X, V -> V/lam, S -> lam^2 S, t -> lam^3 t`; in the
parametrisation `x -> lambda x`, `t -> lambda^(3/2) t` (their `lam^2 = lambda`) with masses fixed
it is exact and maps rational to rational, and it preserves `Delta = 0` (`v` and `v*` both scale
as `lambda^(-1/2)`). So a rational P start would give a whole ray of them. s2-l2 section 1 records
(from r2-g5-p2-rational-points-on-sigma) that the scalings "never create" a rational point. A
symmetry that preserves the property cannot supply a first point, and it does not reduce the
codimension of `{Delta = 0}` in the rational set.

**2.5 Time reversal.** The equations are reversible. At parabolic infinity the invariant set (inner
Kepler family times outer rest at infinity) is invariant under the involution, so a forward
parabolic escape that is reversible is automatically a homoclinic. Reversibility can thus produce
*real* homoclinic P orbits in symmetric submanifolds. It does not make the start rational, and it
does not remove the codimension-one hitting condition for a rational start. No exact rational
member follows.

**Verdict of search I.** No rational start of kind P is known, and none is excluded. The exact
routes are closed by the reasons above, not by a missing computation. This is the same existence
question as `c3-p2` (`Z = W ∩ Q^n` empty?).

## 3. Adversarial search II: can a candidate exact criterion certify equality?

The natural "exact" criteria are tested here and each fails with a proved reason.

**3.1 The `F = 0` / rational-square locus is a power-law *gap*, not equality.** This is the locus
where the leading energy vanishes and the arithmetic can make the speed rational
(`2K S` a rational square). On it, equality needs `Phi = 0`, and `Phi` is not zero:

Let `u = S^(-1/2)`, so `S = u^(-2)`, `S^(-2) = u^4`, `S^(-5/2) = u^5`. By J-FR1,
`|Phi - d_4 u^4| <= C_5 u^6`. If `d_4 != 0` and `S > 2 C_5/|d_4|`, then the `d_4` term dominates
and `Phi` has the sign of `d_4` with `|Phi| >= (|d_4|/2) u^4`. On `F = 0`, `v <= sqrt(2K/S)`, and
by H16 `v* < 3/sqrt(S)`, so `v + v* <= M u` with `M = sqrt(2K) + 3`. Therefore

    |Delta| = |Phi| / (S (v + v*))  >=  (|d_4| / (2M)) u^5 = (|d_4| / (2M)) S^(-5/2) > 0.

For the circular 1:3 binary in its plane (`d_4 = 9/16`, `2K = 12 < 16` so `M < 7`) this is
`|Delta| >= (9/224) S^(-5/2)`. The program checks both the sign cases and the constant
(`a_positive_leading_coefficient_keeps_phi_positive...`, the negative mirror,
`the_zero_defect_locus_is_a_power_law_gap_away_from_sigma`,
`the_circular_one_three_gap_has_the_rational_lower_bound_nine_over_224`). So the most natural
rational-menu exact candidates are **provably off** `Sigma`, by a *power* `S^(-5/2)`, not by an
unknown exponentially small amount. This confirms Theorem E of the p-node quantitatively and rules
out "the rational-square locus is where equality lives".

**3.2 The s1-l5 magic-angle point is not a rational candidate, and `V_8` is not `Sigma`.** The
exact real point of [c3-p2-s1-l5](c3-p2-s1-l5-beyond-all-orders-remainder.md) with
`a_4 = ... = a_8 = 0` has `h^2 = 49/3456`. A **rational** section state has `h = Y x V` rational
(both `Y` and `V` rational), so `h^2` would be a rational square. But `3456 = 2^7 3^3` has
squarefree part `6`, and `58^2 < 3456 < 59^2`, so `49/3456` is not a rational square: `h` is
irrational (program `the_l5_cancelling_spin_is_irrational`). So the point is not a rational section
state. Even if it were rational, being on `V_8` only says the first ladder rungs vanish, not that
`Phi = 0`: on `V_8` the normal form to order 9 gives `Phi = d_9 S^(-9/2) + ... = O(u^9)`
(conditional on the order-9 normal form, s1-l1's `NF_N` with `N = 8`; the constant's existence,
not an explicit value, is what is used), while a nonzero rational state defect `F` has
`|F| >= 1/(b2 d q)`. If `1/(b2 d q) > C u^9` (i.e. `S^(9/2) > C b2 d q`), then `F - Phi` has the
sign of `F` and `Delta != 0` (program
`a_nonzero_defect_on_v8_is_excluded_above_the_ninth_power_threshold`). So a `V_8` point could be on
`Sigma` only if `F = 0` **and** the beyond-all-orders remainder vanishes exactly — precisely the
untouchable object. The magic-angle family is not a shortcut.

**3.3 The exact integer floor is a semi-decision of non-equality only.** On the rational grid,
`F = N/(b2 d q)` with `N` a whole number; `N != 0` gives `|F| >= 1/(b2 d q)` and, above the
threshold `S^2 > C_F b2 d q`, `Delta != 0` with `sign(Delta) = sign(N)`
([b4-a-admission-p2-diophantine-exact](b4-a-admission-p2-diophantine-exact.md) Theorem D). It can
never prove `N = 0`; off the locus above the threshold that is the complete story, and on the locus
it reduces to `Phi = 0`. Below the threshold it is silent. So the arithmetic route, taken as far as
it goes, leaves exactly the equality question.

**3.4 No enclosure and no finite ladder.** `Sigma` is a `C^1` hypersurface of empty interior
(p2-equality Theorem C1). No nonempty robust/open predicate is sound for `Delta = 0` (p-node
Theorem D, s2-l6 Theorem R). A finite ladder rung only ever proves `Delta != 0`; no rung certifies
equality (p-node Theorem Dk, s1-l3). A separation of the form `c S^(-k)` cannot work (p-node
Theorem Ds). So the failure in 3.1 to 3.3 is structural, not a bad choice of bracket.

**Verdict of search II.** Every candidate exact criterion either proves non-equality with an
explicit margin, or reduces to `Phi = 0` while never deciding it. None certifies equality at any
rational point. No counterexample (a rational `Sigma` point) is found.

## 4. Alternative exact route: the energy identity, and where it blocks

The child permits "prove zero-speed departure another way". The one exact identity that could do
this is J-K1: on the critical shot `F*(0) = (2/mu_out)(E_in(inf) - E_in(0) - W(0))`. Inserting it
into J-ID, equality at a state is

    F(v) = (2S/mu_out) (E_in(inf) - E_in(0) - W(0)).

Here `E_in(0)` and `W(0)` are explicit functions of the section data; the only non-explicit object
is `E_in(inf)`, the inner Kepler energy at infinity. Equivalently, by J-JAC,
`E_in(inf) = M_in eps_inf = E - (M_out/2) v_inf^2`; so proving `eps_inf = E/M_in`, i.e.
`E_in(inf) = E`, *is* proving `v_inf = 0`. The route is circular unless `E_in(inf)` can be
computed exactly.

Two further checks close the other "energy" hopes.

- **`E < 0` does not force `v_inf = 0`.** At infinity `E = M_in eps_inf + (M_out/2) v_inf^2` with
  `eps_inf < 0` (bound pair). With `M_in = 1`, `eps_inf = -2`, `M_out = 2`: `v_inf = 1` gives
  `E = -1 < 0`, `v_inf = 0` gives `E = -2 < 0` (program
  `a_negative_energy_allows_both_a_zero_and_a_positive_asymptotic_speed`). Both are energetically
  admissible; the boundary is extra.
- **A conserved quantity does not decide it.** `E` and `L` are conserved, but the limit pair energy
  `eps_inf` and the limit spin `s_inf = (L - M_out h_inf)/M_in` involve `h_inf`, the outer angular
  momentum limit, a flow limit ([b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md),
  I.4, J-A). The invariants fix `eps_inf` and `s_inf` only up to `h_inf`, and `rho_inf` hence depends
  on a flow limit. So no invariant identity forces `v_inf = 0`.

**Verdict of the alternative route.** The only exact identity reduces the child to the value of
`E_in(inf)` (equivalently the critical defect `Phi`), which is a flow limit with no closed form and
whose asymptotic expansion has an unproven beyond-all-orders remainder. The route blocks at exactly
the same object as the ladder: the remainder on `V_inf` (`BS-S` of s1-l5).

## 5. The blocker at the actual crossing state (sharper than the rational section)

This is the part the task's residual names, and where this attempt adds a precise statement.

**(a) The crossing state is a computable real, but that is not a decider.** For a rational start in
P1's class, validated integration and root isolation give `x_c = (d_c, v_c)` to any rational
accuracy. To make `Delta(x_c)` a computable real one also needs `v*` at the *real* `d_c`: a
computable modulus of `v*` in `d`. That is `J6` of
[c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) section 5, a named open input
there (H16(f) gives a Lipschitz bound after aligning directions, which supplies a modulus once the
constant is made explicit; s2-l1 keeps it as a sorry). Without `J6`, `Delta(x_c)` is only a
two-sided c.e. sign test, not a computable real.

**(b) Even with a computable `Delta(x_c)`, zero-testing needs a separation.** By J-S (Theorem S),
deciding `{Delta = 0}` on the domain is equivalent to a computable `phi > 0` with
`Delta != 0 => |Delta| >= phi`. The step from `Delta` computable to `{Delta = 0}` decidable is
exactly this `phi`. "Validity of `phi`" is a `Pi^0_1` sentence: the bad set
`{0 < |Delta| < phi}` is c.e., and no finite run proves it empty. So a decider for the actual
crossing state is, by Theorem S, *the same object* as a valid `phi` on the whole domain.

**(c) The rational integer floor does not reach the actual crossing state.** At a rational section
state, `F` is rational with denominator `b2 d q`, giving the semi-decision of non-equality of
section 3.3. At the actual crossing state `d_c` is generically irrational, so `F` is not known
rational, there is no numerator `N`, and the available route to non-equality is an enclosure plus
the work bound `|Phi| <= C_F/S^2`. When the enclosure proves `|F| > C_F/S^2`, `Delta != 0` and its
sign is decided (sound, finite). The child lives exactly in the complementary box
`|F| <= C_F/S^2`, where the sign is not decided and `Delta` can be zero.

**(d) A narrow bracket cannot close the box.** Inside `|F| <= C_F/S^2` the section state and the
`Sigma` graph both lie in the box; a sound rule reading a finite box cannot conclude equality
(J-N1/D/R), and by J-S a *uniform* positive separation is impossible near `Sigma` (s2-l1 section
6.5). So the box can be closed only by an exact closed condition — a real-analytic identity forcing
the state onto `Sigma` — or by a per-state `phi`. No such identity is known; the search of section
2 found none, and sections 3.1 to 3.3 show the arithmetic candidates are either off `Sigma` with a
power gap or reduce to `Phi = 0`.

**The precise blocker.** At the actual crossing state the child is the sentence

    the computable real Delta(x_c) = v_c - v*(d_c; S) is zero,

for a rational start `x0`, and there is no known finite sound rule that decides it: it is exactly
the `c3-p2` separation (J-S) plus `J6` plus the Post-theorem joins. Equivalently, in existence
form for the rational first section: `Z_sec != empty` iff **there are rational `d` in the compact
family and rational `S >= S0` with `v*(d; S)` rational**; equivalently `F = Phi` at that state,
where `Phi` is the critical defect. Nothing known decides whether such rational data exist: no
rational `Sigma` point is known, and none is excluded.

## 6. Why this is the open core, not a missing computation

- The child at a rational section state is `{Delta = 0}` on a decidable set of rational tuples, and
  J-S makes it equivalent to a computable separation; that is the exact shape `c3-p2` leaves open.
- The child at the actual crossing state adds `J6` and the Post joins, and removes the integer
  floor; it is not easier.
- The three impossibilities (p-node Theorems D, Dk, Ds) say a better search, a narrower bracket, or
  any finite number of ladder rungs cannot supply it. The arithmetic search (section 3) confirms
  this concretely: its candidates are *provably off* `Sigma`, by `S^(-5/2)` at the `F = 0` locus.
- The only exact handle on equality is J-K1's `E_in(inf)` (section 4), whose beyond-all-orders
  remainder (`BS-S` of s1-l5) is open.

So the three routes named by the p-node remain the only ones: (1) prove `Z = W ∩ Q^n` empty;
(2) construct a computable separation `phi` on the whole family; (3) exhibit an exact closed
condition landing a rational start on `Sigma`. This attempt rules out no route and proves none.

## 7. What the program checks

`uv run chemlean three_bodies/leaves/b6-focus-p-p2-a2.chem.py`:

```
b6-focus-p-p2-a2: the exact child p2 is NOT proved. Checked exactly: the identity Delta = (F - Phi)/(S(v + v*)) and its zero/sign forms; the D = 0 gap |Delta| >= (d4/(2M)) S^(-5/2) (9/224 for the circular 1:3 binary); the V_8 exclusion above its ninth-power threshold; 49/3456 is not a rational square; the product ansatz carries a nonzero tidal term; E < 0 allows a positive asymptotic speed. The child remains one sorry.
three_bodies/leaves/b6-focus-p-p2-a2.chem.py: not finished (13 theorems; resting 1 on sorry, 8 on assumptions)
```

- `--sorries` lists exactly one: `the_child_delta_zero_at_the_actual_crossing_state`, the child
  itself. It is recorded, not proved.
- The 8 "on assumptions" are the `given` hypotheses of the inequality lemmas (all on symbols: the
  exact identity's positivity, the FR1 bound carried as `A, B` with `A > 2B`, the `V_8` floor and
  remainder, the substitution `F = Phi`). No mathematical hypothesis is hidden there.
- `ruff check` passes; `ruff format --check` reports the file already formatted. No float is used;
  every number is an exact `Fraction` or an exact symbolic identity.

## 8. What is shown, and what is not

**Shown (exactly, conditional only on H16 / J-FR1 / J-K1 where stated):** the identity and its
zero and sign forms; the quantitative gap `|Delta| >= (|d_4|/(2M)) S^(-5/2)` on the `F = 0` locus
(`9/224 S^(-5/2)` for the circular 1:3 binary); the `V_8` exclusion above `S^(9/2) > C b2 d q`; the
irrationality of the s1-l5 point's spin `h^2 = 49/3456`; the nonzero tidal perturbation of the
product ansatz; that `E < 0` admits both zero and positive asymptotic speeds.

**Not shown, and not claimed:** the child (C1) or (C2) for any rational start; existence or
non-existence of a rational `Sigma` point; a computable separation `phi`; any exact value of
`E_in(inf)` or of `Phi` at a rational or actual crossing state; `J6`; any transport through later
crossing legs (GL). No sibling leaf is edited; where a sibling is sharper it is cited.

The outcome of this independent attempt is therefore **stuck**: the child is exactly the open
`c3-p2` existence/separation core, with the crossing-state form sharpened to the `J6` + `phi` +
Post joins, and the natural exact routes eliminated rather than left as unexplored cases.

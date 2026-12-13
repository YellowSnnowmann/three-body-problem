# b4-x-integration-gmps-sources: U (uniform control) and LS (large symbol, far excursion) read off GMPS

Serves group `x-integration` (source-reading). The parent is the M1/S2 route of
`LEAF_B.md`; `CORE-c2-m1.md` §6 states the lemma as
`c2-m1-a6-gmps-uniform-control-and-symbol-size`, and `CONTINUE.md` names its next
step as "read GMPS sections 5, 7, 9 to 12 to discharge U and LS". This leaf does
that read and reports the outcome.

**Status: proved-conditional.** U and LS are genuine consequences of the GMPS
construction, and both are **uniform**: every constant depends only on fixed data
(the masses, `L0`, `nu`, and the section parameters `a`, `delta`, `rho`), never on
the time `t` and never on the symbol. There is **no** non-uniform step, so there is
no counterexample to either property. What does fail is a stronger, *effective*
reading: every GMPS threshold is stated existentially (`exists Theta* >> 1`), with
no numeric value, so U and LS decide no exact rational start and supply no numeric
`Theta_U`. That, together with the repo's own section-radius gap SEC, is what keeps
this conditional. Strict closure is **not** claimed.

The arithmetic of the extraction is checked in
`b4-x-integration-gmps-sources.chem.py` (14 theorems; `--sorries` lists 5). The
five named `sorry`s are the analytic joins into GMPS plus the two gaps; the nine
other theorems check the exact algebra.

## 1. Sources, and whether they were read

Read in full for this leaf:

- GMPS = A. Guardia, P. Martin, A. Paradela, T. M. Seara, *Hyperbolic dynamics
  and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351. Read through
  the ar5iv HTML rendering, sections 1 to 12 and Appendices A, B, C.
- `c2-m1-a2-gmps-dictionary.md` and its program (read): the dictionary and its
  sorries U, LS, SEC.
- `c2-m1-a3`, `c2-m1-a4`, `c2-m1-a5` (read): the oscillatory-orbit existence, the
  no-open-certificate result, and the "Theta* is not effective" finding.
- `c1-c1`, `c1-c2`, `c1-c5` (read): the drift / finite-horizon / no-open-B leaves.
- `c5-s2tail-A1`, `c5-s2tail-A2` (read): the Case-II gate and its refutation.
- `LEAF_B.md`, `CONTINUE.md`, `CORE-c2-m1.md`, `CORE-c5-s2tail.md`, `leaves/README.md`.

Quoted but **not** read for this leaf: Chazy (1913), McGehee, Moser, Conley,
Easton; the McGehee blow-up and Chazy classification are used only as the standard
background GMPS themselves cite. Nothing rests on an unread source beyond the
statement a named `sorry` carries. No float run is used; the one place a number
appears it is exact rational arithmetic in the program.

## 2. The regime, and the two properties, stated exactly

GMPS work in the planar problem with masses `m0 != m1`, pair `{0, 1}` near-circular
and body `2` far along a near-parabolic orbit, at energy `K = -nu/(2 L0^2)` and
large total angular momentum `Theta`. Jacobi variables: `q = q1 - q0` (the pair
separation), `Q = q2 - (m0 q0 + m1 q1)/(m0 + m1)` (the far body from the pair
centre). Scaled radii `rho = mu1 m0 m1 |q|`, `r = kappa |Q|`, with
`mu1 = m0 m1/(m0+m1)`, `kappa = mu2 m2 (m0+m1)`, `mu2 = m2 (m0+m1)/M`,
`M = m0+m1+m2`. Near-parabolic energy `G0 = Theta - L0 + eta0 xi0`, bounded below
by `Theta - 3` for large `Theta` (GMPS (23)). The invariant set is
`X = { orbits of the horseshoe }`, a hyperbolic set conjugate to the Bernoulli
shift on `N^Z`.

**U (uniform control).** There are `0 < c1 <= c2` and a threshold `Theta_U` with:
for **every** orbit of `X` and **every** real `t`,

    c1 L0^2 <= |q(t)| <= c2 L0^2      and     |Q(t)| >= 2 |q(t)|.

The constants `c1`, `c2` and the ratio `2` do not depend on `t` and do not depend
on the symbol `omega`.

**LS (large symbol => far excursion).** There are increasing functions
`r_-, r_+ : N -> (0, infinity)`, with `r_-(n) -> infinity`, such that the apocentre
on the `n`-th return of an orbit lies in `[r_-(omega_n), r_+(omega_n)]`.

The two properties are what the M1 route needs: U keeps the pair in a fixed annulus
for all forward time (the "regime" the repo's S1 asks for), and LS turns a large
symbol into a far excursion (so the far body reaches beyond any fixed `S1`).

## 3. Proof of U, uniform in time and in the symbol

U is read off four GMPS facts. None of them is quantified over `t` or over the
symbol; each is uniform on the whole set `X`.

**U-a (the eccentricity is uniformly small).** By GMPS (10), (15) the squared pair
eccentricity is `e^2 = 1 - Gamma^2/L^2` with `Gamma = L - eta xi`, so
`e^2 L^2 = 2 L N - N^2`, `N = eta xi`. On `X` the Poincare variables obey the
local bounds of Theorem 4.3: `|eta| <= rho_* Theta^(-3/2) + C Theta^(-3) ln Theta`,
so `N <= rho_*^2 Theta^(-3) + ...`. Hence `e <= C' Theta^(-3/2) < 1/2` for
`Theta >= Theta_U`, uniformly in `t` and in the symbol. (Program: the reduced form
`e^2 L^2 = 2 L N - N^2` with `N <= 2L` gives `e^2 <= 4N`, so `e -> 0`.)

**U-b (the pair radius stays in a fixed annulus).** GMPS section 5.1: in the
symplectic coordinates `(q, p) = ((x-y)/2, (x+y)/2)` one has the even normal form
`L = L0 + (1/(2 nu))(x^2 - y^2) + O_2(x^2, y^2)`. On the section `{q = a}` this is
`x = a + p`, `y = a - p`, so `x^2 - y^2 = 4 a p` and `L - L0 = O(a^2)` uniformly.
On the whole local neighborhood `V_rho` one has `x, y in [0, O(rho)]`, so
`L = L0 + O(rho^2)`, and by conservation of energy along the flow this holds for all
`t`. Then `|q| = L^2 (1 - e cos E)` with `cos E in [-1, 1]`; with `L in
[L0/2, 3 L0/2]` and `e <= 1/2` this gives `(1/8) L0^2 <= |q| <= 4 L0^2`. So
`c1 = 1/8`, `c2 = 4` (program: `the_pair_distance_has_a_uniform_upper_bound`,
`the_pair_distance_has_a_uniform_lower_bound`).

**U-c (the far body is at least twice as far).** `|Q| = r/kappa`,
`|q| = rho/(mu1 m0 m1)`. On `X`, `r >= G0^2/2` and `rho <= P` for fixed `P`, with
`G0 >= Theta - 3`. So `|Q| >= 2 |q|` holds as soon as
`G0^2 mu1 m0 m1 >= 4 kappa P`, i.e. for `Theta >= 3 + 2 sqrt(kappa P/(mu1 m0 m1))`.
The threshold is uniform in `t` and in the symbol (program:
`the_far_body_is_at_least_twice_as_far`).

**U-d (all coordinate systems agree).** The two legs of a return (the "local"
piece near the section and the "global" piece near the homoclinic channel) are
composed by GMPS sections 5 to 9. On the global leg the orbit stays in the tube
around the channel `Gamma^i ⊂ W^u ∩ W^s`, where `|eta| <= rho_* Theta^(-3/2)` and
`L = L0 + O(q^2)`; on the local leg U-a to U-c apply. So U-a to U-c hold on every
piece, hence for all `t`. No step introduces a `t`- or symbol-dependent constant.
(Program: `U_uniform_control_for_all_time_and_all_symbols`, the quantifier join.)

This proves U. The four ingredient bounds are GMPS Theorems 1.3, 4.3, 4.5 and
section 5.1, whose proofs were read; each is uniform in `t` and in `omega`.

## 4. Proof of LS, uniform in the symbol and increasing

**LS-a (the strips shrink onto the manifold).** GMPS section 6 defines strips
`H_n` in the section coordinates with thickness tending to zero, and `H_n -> {p=0}`,
which on the section is `W^u cap Sigma_2`, the tip of the homoclinic channel
`Gamma^i`.

**LS-b (the apocentre on the manifold is infinite at the tip).** On `W^u` the
McGehee normal form has `q dot = q (q+p)^3 > 0` and `p = 0`, so `x = q`, `y = q`,
`r_tilde = 2/x^2 -> infinity` as `q -> 0`. The apocentre functional is continuous
on `W^u` and tends to infinity at its tip.

**LS-c (the spread over a strip is the strip thickness).** GMPS Proposition 6.4
gives `sup_n Lip h_{2,n}^+ < infinity`, **uniform in `n`**, and Proposition 6.5 the
hyperbolic cones with `kappa_u = O(delta) + O(kappa_tilde)`, `mu = O(kappa_tilde)`,
also uniform in `n`. So the apocentre spread over `H_n` is bounded by `Lip` times
the strip thickness, which tends to zero (program:
`a_uniform_lipschitz_strip_bound_gives_a_bounded_apocentre_width`).

From LS-a to LS-c, the apocentre over `H_n` tends to infinity as `n -> infinity`,
so `r_-(n) -> infinity`, and one can take `r_-`, `r_+` increasing (discarding
finitely many `n`). This proves LS, uniformly in the symbol. The ingredient bounds
are GMPS Theorem 5.4, Propositions 6.4 and 6.5, read in full (sections 11 and 12
give their proofs).

## 5. The one thing that does not come out: effective thresholds

The task asks for the first step where a constant is not uniform in time or in the
symbol, or a counterexample. There is none. U and LS are uniform. The step that
fails is a different one: **effectiveness**.

Every GMPS threshold is stated existentially. `Theta* >> 1` (Theorem 1.3);
`rho_*`, `delta_0` (Theorem 5.2); `kappa_0` and the block parameter `M(kappa)`
(Theorem 4.7); the constants `C(i, j)`, `C(i, j, k)` of the Melnikov remainders
(Theorem 4.3, Prop 4.2, Appendix B). No numeric value is given for any of them.
Consequently U and LS hold for `Theta >= Theta_U`, but `Theta_U` is not a number:
no exact rational start is decided, and no numeric `Theta_U` can be read off. This
is the same obstruction `c2-m1-a5` records as "Theta* is not effective" (its J-star
join). It is an obstruction to deciding starts, not a failure of uniformity.

Two consequences, kept open and linked:

- **I1 (existential thresholds).** `GMPS_thresholds_are_existential_not_effective`.
  A numerical `Theta_U` would need the explicit constants of GMPS Theorems 4.3,
  4.7, 5.2; the paper does not give them. Whether they can be extracted (a
  different, computational task) is open.
- **SEC (the repo's section radius).** `the_repo_section_radius_beyond_S1_is_not_
  supplied_by_GMPS`. The repo's S1 (the pair turning in a fixed annulus) is not
  GMPS's section. Reading a GMPS orbit as a repo orbit needs a radius comparison
  the paper does not state: GMPS's section radius `rho` is not quantified in
  `Theta`. This is the gap `c2-m1-a2` names (`section_radius_exceeds_S1`), and it
  is **not** supplied by the paper. It is a genuine additional obligation.

## 6. Replay of every dependent outside-H leaf

Each dependent leaf was re-read against this extraction. None is unblocked into a
closed state; each keeps its open dependencies, now with a sharper reason.

- **a2 (dictionary).** Its U and LS sorries are now discharged as reads of GMPS
  (uniform); its SEC sorry is confirmed open (I1/SEC above). Status unchanged
  (reduced).
- **a3 (fixed-pair oscillatory orbit exists).** Uses U to keep the pair in the
  annulus for all forward time. U is uniform, so the only residue is the
  existential `Theta_U`. Status unchanged (proved-conditional).
- **a4 (no open certificate near the horseshoe).** Independent of the effective
  threshold; unchanged (proved-conditional).
- **a5 (which repo starts are in the regime).** Its finding stands and is
  reinforced: with an existential `Theta_U`, no exact rational start is decided.
  Status unchanged (reduced).
- **c1-c1 (real M1 orbits without a U margin).** The hole it names ("a regime GMPS
  Theorem 1.3 does not state") is the SEC gap; U itself is uniform, so the hole is
  the section-radius comparison, not a non-uniformity. Status unchanged
  (proved-conditional).
- **c1-c2 (finite-horizon rules defeated near a horseshoe).** Unchanged (reduced);
  its 9 sorries are prior and untouched.
- **c1-c5 (local Herman implies no open B certificate).** Unchanged (reduced).
- **c5-s2tail-A1 (orbits meet the Case-II gate).** Its J-G join (uniform gap
  control on X) is exactly U-d, now read: uniform. Status unchanged
  (proved-conditional), but its dependency is discharged to a read.
- **c5-s2tail-A2 (q2 is false over the reals).** Follows from A1; still reaches no
  rational start (I1). Status unchanged (proved-conditional).
- **T4 interface (equal mass).** GMPS require `m0 != m1`: at equal masses the
  leading correction `N3 = m2^6 (m0+m1)^7 (m1-m0)/(m0^5 m1^5)` vanishes (program:
  `equal_masses_kill_the_leading_correction`). So the equal-mass T4 interface is
  **outside** the GMPS regime, and no uniform control is claimed there
  (`the_equal_mass_T4_interface_needs_m0_ne_m1`). This is a condition, not a
  counterexample.

No conditional counterexample is presented as a theorem: the counterexample to a
*stronger* statement (a M1 uniformity over the reals, or an effective rational
decision) is exactly the capability `a4` and `a5` already record; here it is
localized to I1 and SEC.

## 7. The repaired M1 / S2 parent route

Where the M1 route had "read GMPS to get U and LS", the repaired route is:

1. **U and LS are facts** (this leaf): uniform in `t` and in the symbol, proved
   from GMPS Theorems 1.3, 4.3, 4.5, 5.4 and Propositions 6.4, 6.5 (read).
2. **The regime gate is per-start**, not global: `Theta_U` is existential (I1), so
   the parent must carry `Theta >= Theta_U` as a hypothesis on the start, exactly as
   `a5` concluded. The parent does **not** claim to decide a rational start.
3. **SEC is a separate obligation**: the section-radius comparison beyond S1 is
   not in GMPS (`c2-m1-a2`), and the parent must supply it, or carry it as a
   hypothesis.
4. **The equal-mass interface is excluded**: `m0 != m1` is required.

So the M1 route reads: *given* `m0 != m1`, `Theta >= Theta_U`, and the SEC
comparison, an M1 orbit has the pair in the annulus `[L0^2/8, 4 L0^2]` for all
time and the far body at least twice as far (U), and a large symbol forces a far
excursion (LS). None of the three hypotheses is discharged by this paper. This is
what now blocks the parent.

## 8. Joins made by reading, and the sorries

Hand joins (no program checks them; each names its GMPS location):

- J1 GMPS section 5.1: the normal form `L = L0 + (1/2 nu)(x^2 - y^2) + O_2` and
  the change `(q, p) = ((x-y)/2, (x+y)/2)`. Read. (Program checks the reduced
  algebra `x^2 - y^2 = 4 q p`.)
- J2 GMPS Theorem 4.3 and section 5: `|eta| <= rho_* Theta^(-3/2) + C Theta^(-3)
  ln Theta` on `X`, uniform in `t` and in the symbol. Read.
- J3 GMPS Theorem 5.4: the parabolic Lambda lemma; the strips `H_n -> {p = 0}`.
  Read (section 11).
- J4 GMPS Propositions 6.4 and 6.5: `sup_n Lip h_{2,n}^+ < infinity` and the cone
  constants `O(delta) + O(kappa_tilde)`, `O(kappa_tilde)`, uniform in `n`. Read
  (section 12).
- J5 GMPS (23): `G0 >= Theta - 3`; the threshold inequality
  `G0^2 mu1 m0 m1 >= 4 kappa P`. Read.

Sorries (the five `sorry`s `--sorries` lists, in order):

1. `U_uniform_control_for_all_time_and_all_symbols` — U, the quantifier join.
2. `LS_a_large_symbol_means_a_far_excursion` — LS, the continuity / limit join.
3. `GMPS_thresholds_are_existential_not_effective` — I1.
4. `the_repo_section_radius_beyond_S1_is_not_supplied_by_GMPS` — SEC.
5. `the_equal_mass_T4_interface_needs_m0_ne_m1` — the equal-mass exclusion.

## 9. Checks

    $ uv run chemlean --sorries three_bodies/leaves/b4-x-integration-gmps-sources.chem.py
    done
    three_bodies/leaves/b4-x-integration-gmps-sources.chem.py: not finished
      (14 theorems; resting 5 on sorry, 9 on assumptions)
      ... theorem 'U_uniform_control_for_all_time_and_all_symbols' ...
      ... theorem 'LS_a_large_symbol_means_a_far_excursion' ...
      ... theorem 'GMPS_thresholds_are_existential_not_effective' ...
      ... theorem 'the_repo_section_radius_beyond_S1_is_not_supplied_by_GMPS' ...
      ... theorem 'the_equal_mass_T4_interface_needs_m0_ne_m1' ...

The nine remaining theorems check the exact algebra and rest only on their `given`
hypotheses (the standard chemlean "assumptions" status): the Cartesian dictionary,
the normal form at the section, the annulus bounds, the far-body ratio, the `N2`
and `N3` signs, and the uniform Lipschitz strip bound. `ruff check` and
`ruff format --check` pass.

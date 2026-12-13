# b4-x-integration-source-gmps: reading GMPS for U and LS (round 2)

Group `x-integration`, residual id **r88** (GMPS source). Serves the M1/S2 route of
[LEAF_B.md](../../LEAF_B.md); `CORE-c2-m1.md` section 6 names the target lemma
`c2-m1-a6-gmps-uniform-control-and-symbol-size` and says the next step is "read GMPS sections 5, 7
and 9 to 12 to discharge U and LS". This leaf does that read and reports what the paper proves, what
it only asserts, and what it does not contain.

Program: [b4-x-integration-source-gmps.chem.py](b4-x-integration-source-gmps.chem.py) (runs;
20 theorems; `--sorries` lists 4).

**Status: proved-conditional for U (read estimates plus one precisely stated join);
reduced for LS (the quantitative form is not in the paper). `strict_closed` is false.**
This supersedes [b4-x-integration-gmps-sources.md](b4-x-integration-gmps-sources.md) and refines the
first pass of this leaf. What changed in round 2 is section 3: U's **two** halves are shown to
reduce to **one** analytic fact (the flow orbit lies on the far parabola), not to a lump called
"coverage by two charts"; and section 4 pins LS to two exact missing estimates.

## 1. Sources, and whether they were read

**GMPS = A. Guardia, P. Martin, A. Paradela, T. M. Seara, *Hyperbolic dynamics and oscillatory
motions in the 3 Body Problem*, arXiv:2207.14351v1** (107 pages). The v1 PDF was downloaded and its
`pdftotext` rendering read for this leaf.

Read in full: the abstract and table of contents; section 1.1 (Theorems 1.3 and 1.4); section 2.2-2.5
(the proof outline, including the stated regime); section 3.2 (the Poincare variables (15)-(20));
section 4.1 (the unperturbed homoclinic manifold, Lemma 4.1 (23)-(29)); section 4.2 (Theorem 4.3 and
its estimates (36)-(41)); section 4.3 up to Proposition 4.6; section 5.1 (McGehee coordinates
(52)-(54) and the normal form `L = L0 + (x^2-y^2)/(2 nu) + O2`); section 5.2 (Theorems 5.2 and 5.4,
with all four items); section 6.1 (the return map, the sections (59), the maps (60)-(67)); section 6.2
(the strips and the qualitative large-symbol passage); and the opening of the proof of Proposition
6.4 in section 12.2 (Lemma 12.2 and the first step of its proof).

Read in the key statements: Theorem 4.5 and Proposition 4.6 (section 4.3); Theorem 6.1/6.3 and
Propositions 6.4/6.5 (section 6.2); Theorem 7.4 and Proposition 7.5 (section 7.4, the fixed point);
Lemma 11.1 (202) at the head of section 11; Appendix A (the invariance-equation rewrite); Appendix B
(Lemma B.1, the Fourier estimates).

**Not read**: section 7.1-7.3 and 7.5, section 8, section 9 beyond its statements, section 10, the
body of section 11, section 12.1/12.3/12.4, Appendix C. Nothing here rests on them.

Repo files read: `c2-m1-a2-gmps-dictionary.md`, `c2-m1-a5`, `c1-c1`, `c1-c2`,
`c5-s2tail-A1-gmps-orbits-meet-the-case-II-gate.md`, `CORE-c2-m1.md`,
`b4-x-integration-gmps-sources.md`, `b4-x-integration-h-interface.md`,
`b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.md`, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`,
`leaves/ROUND2.md`, `B-NONH-AUDIT.md`. Chazy, McGehee, Moser, Conley, Easton, Fejoz, Lazutkin are
cited by GMPS as background and are **quoted only**, through GMPS; nothing rests on them. No float
run is used anywhere.

## 2. U and LS, stated exactly

Both are about the **GMPS set X** of Theorem 1.4: a Cantor set in `Q_delta^2` (65) in the section
`Sigma_2` (59), invariant under the return map `Psi` (66)-(67), on which `Psi` is conjugate to the
shift on `N^Z`. Here `m0 != m1`, `Theta` is the total angular momentum (large), the energy level is
fixed, `L0 in [1/2, 2]` is the binary action, and the far body is body 2 at distance `r_e = |Q|` from
the centre of `{0, 1}`.

* **(U)** There are `0 < c1 <= c2` and a threshold `Theta_U` with, for **every** orbit of `X` and
  **every** real `t`: `c1 L0^2 <= |q0(t) - q1(t)| <= c2 L0^2` and `|Q(t)| >= 2 |q0(t) - q1(t)|`.
* **(LS, one-sided, "LS-b")** a **bounded** symbol sequence `omega` gives a **bounded** orbit.
* **(LS, two-sided quantitative, "LS-div")** there are increasing `r_-, r_+ : N -> (0, inf)` with
  `r_-(n) -> inf`, such that the apocentre on the `k`-th return of the orbit with symbol `omega`
  lies in `[r_-(omega_k), r_+(omega_k)]`.

The task text says LS is "bounded symbols => bounded excursions", i.e. **LS-b**. The M1 route needs
both: `a4` uses the bounded-symbol side, `a3` needs the unbounded side (`limsup R_n = inf`). This
leaf reports both. Note that LS-div is a statement about `omega_k` **alone**, and `X` is homeomorphic
to `N^Z x T`, so the apocentre of a point genuinely depends on the whole `omega`, not only on
`omega_k`; section 4 shows this is a real strengthening, not a cosmetic one.

## 3. U: read, and reduced to one fact

U is a conjunction of two inequalities. Round 2's finding is that **both reduce to the same single
fact**: the flow orbit of every point of `X` stays on the far parabola of Lemma 4.1, i.e. in the
region where the McGehee coordinates satisfy `x, y <= rho` (`rho` the fixed normal-form radius of
Theorem 5.2), so the normal form and the far-distance estimates hold at **every** time.

**3.1 The far fact (this is what the paper does give).** GMPS section 2.2 states the regime in words:
"we consider a configuration such that the first two bodies perform approximately circular motions
whereas the third body performs approximately parabolic motion along a parabola which is taken
arbitrarily large compared with the circle of the two first bodies" (this leaf's section 1 read). The
parabola's periapsis is pinned by Lemma 4.1: (23)-(24) give `r_e = G0^2 r_hat(u)` with
`r_hat(u) = r0(tau(u)) = (tau^2 + 1)/2 >= 1/2`, and `G0 = Theta - L0 + eta0 xi0 >= Theta - 3` (33).
So `r_e >= G0^2/2 >= (Theta - 3)^2/2`, uniform in `u`, in the phase, and in the symbol. Theorem 4.3
makes the perturbed channels `O(e^{-nu Theta^3/(3 L0^3)})`-close to the unperturbed one (its `M`
estimates (39)-(41)), so the same lower bound holds for the perturbed channels up to a negligible
term. Program pieces `G0_is_at_least_Theta_minus_three`,
`the_third_body_stays_far_along_every_channel`.

**3.2 U's second half from the far fact.** `|Q| = r_e >= (Theta-3)^2/2`. With the pair distance
`|q| <= 27 L0^2/8` from 3.3 below, `L0 <= 2`, and `Theta >= 11`,
`(Theta-3)^2/2 >= 32 >= 27 >= 27 L0^2/4 = 2 (27 L0^2/8) >= 2 |q|`. So `|Q| >= 2 |q|` at every time
of every orbit (the all-time quantifier is the join of 3.4), with an explicit threshold `Theta_U >=
11`; the paper's `Theta_U` is larger but not a number (section 5). Program
`the_periapsis_bound_clears_the_pair_bound`, `the_far_body_is_at_least_twice_as_far`.

**3.3 U's first half from the far fact.** On `x, y <= rho` the energy-level normal form of section 5.1
gives `L = L0 + (x^2 - y^2)/(2 nu) + O2(x^2, y^2)`, i.e. `|L - L0| = O(rho^2)`; with `2 nu (L - L0 -
rem) = x^2 - y^2` and `x^2, y^2 <= rho^2` this is `|L - L0| <= O(rho^2)`, so `L in [L0/2, 3L0/2]`
for `rho` small (program pieces `the_normal_form_moves_L_by_at_most_rho_squared_upper`,
`..._lower`, `L_stays_within_half_of_L0`). The eccentricity: `X` is built from strips whose
`J`-range lies in `(0, kappa~)` by the definition of a horizontal rectangle (68), with `kappa~` small
(Theorem 4.7's isolating block); equivalently the periodic orbits the strips shadow have `(eta0, xi0)`
in the scattering domain `D_tilde = D_{rho Theta^{-3/2}}(0,0) \ D_{rho Theta^{-2}}(eta_bad, eta_bad)`
(44), so `|eta0| <= rho Theta^{-3/2}`, and Theorem 4.3 (36) bounds the excursions `|alpha*| <=
Theta^{-3}`, `|beta*| <= C Theta^{-3} ln Theta`. Either way `|eta| = O(Theta^{-3/2})`, so by (10)
`e_c^2 L^2 = 2 L N - N^2` with `N = |eta|^2` the eccentricity obeys `e <= 2 |eta| = O(Theta^{-3/2})
<= 1/2` (program `the_eccentricity_is_at_most_twice_eta`). Finally (11) `rho_tilde = L^2 (1 - e cos
E)` with `cos E in [-1, 1]` gives `L0^2/8 <= rho_tilde <= 27 L0^2/8` up to the constant units
`1/(mu1 m0 m1)`; these are `c1`, `c2` (program `the_pair_distance_upper_bound`,
`the_pair_distance_lower_bound`). The local map's own exponent bracket `0 < 1 - Ca < 1 < 1 + Ca < 2`
(Theorem 5.4 (1)) is program piece `the_local_map_exponents_bracket_one`; it is read but not needed
for U.

**3.4 The one join.** The paper proves the estimates on the section maps (Theorem 4.3 on the
parameterization domains, Theorem 5.4 on `V_rho x K x T`) separately; it never writes the single
all-time statement "for every orbit of `X` and every `t`, `L = L0 + O(rho^2)`". Turning the two
into U needs: the flow orbit of a point of `X` is covered at every time by the region on which these
estimates hold (`x, y <= rho`), and `X` is forward/backward invariant so the orbit stays in the
controlled region. This is continuity on the compact stretch between two sections plus the invariance
of `X` (Theorem 1.4 / 6.3); the paper's stated regime (3.1) is exactly what makes the intermediate
flow stay far. It is not shown in the paper as an all-time theorem, so it stays a named `sorry`,
`the_flow_orbit_stays_in_the_parabola_region`. Everything else in U is a read GMPS estimate or exact
algebra.

So U is **proved-conditional** on one join, and the join is a reading of the paper's stated regime,
not new mathematics. This is what makes `c2-m1-a2`, `a3`, `a4`, `c1-c1`, `c1-c2` and `c5-A1` stop
resting on a **quoted** paper: their U input is now GMPS's read estimates plus one named reading.

## 4. LS: the paper's datum is an upper bound, never a lower envelope

**4.1 What the paper says.** At the end of section 6.2, after Theorem 1.3 (quoted exactly): the
symbol "keeps track of the proximity of corresponding strip to each point in `X` to the invariant
manifolds of infinity. That is, the larger the symbol the closer the strip is to the invariant
manifolds. This implies that these points get closer to infinity. For this reason, **by
construction**, if one considers a bounded sequence in `Sigma`, the corresponding orbit in `X` is
bounded. If one considers a sequence `{omega_k}` which is unbounded both as `k -> +-inf`, the
corresponding orbit belongs to `OS^- cap OS^+`."

This is a **qualitative** sentence, labelled "by construction", with no proof written out: it gives
**LS-b** (bounded symbol => bounded orbit) and the unbounded => OS direction. It does not give
`r_-(n) -> inf`, nor that the apocentre is a functional of `omega_n`, nor monotonicity.

**4.2 What the proofs give.** Proposition 6.4 (proved in section 12.2 via Lemma 12.2) gives the
strips `H_n = {h^-_{1,n}(tau,phi) <= p <= h^+_{1,n}(tau,phi), h^-_{2,n}(tau,phi) <= J <=
h^+_{2,n}(tau,phi)}` with `h^+-_{1,n} -> 0` **uniformly** in `n` (Hausdorff `H_n -> {p = 0}`) and
`sup_n Lip h^+-_{2,n} = O(kappa~) + O(delta)`, **uniform in `n`**; and
`Psi(H_{tau1,tau2}) cap Q_delta^2 = union_n H_n`. Section 12.2 proves the strip thicknesses tend to
zero (`sup_{T in [n,n+delta]} pi_p Lambda_1 -> 0`) as a **limit with no rate**. Proposition 6.5
(section 12.4) gives the cone constants `kappa_u = O(delta) + O(kappa~)`, `kappa_s = O(1)`,
`mu = O(kappa~)` and `H2`, again uniform in `n`.

**4.3 The obstruction, new in round 2.** Every estimate the paper prints about the strips is
**uniform in `n`**:
* Proposition 6.4: `h^+-_{1,n} -> 0` uniformly, `sup_n Lip h^+-_{2,n} = O(kappa~) + O(delta)`;
* Lemma 12.2 (12.2): `sup_n |partial_tau h_{n,1}| = O(delta)`, `sup_n |partial_tau h_{n,2}| =
  O(delta) + O(kappa~)`;
* Lemma 12.3 (12.3), Proposition 6.5 (12.4): cone and differential bounds uniform in `n`.

From such data one gets a **uniform Lipschitz strip bound**: if the apocentre functional `A` is
`ell`-Lipschitz over `H_n` and two points of `H_n` are within `2 tau_n`, then their apocentres differ
by at most `2 ell tau_n`. This is an **upper bound on the apocentre spread over `H_n`**; a spread
bounds differences, never the size. Two exact, machine-checked witnesses:

1. **Upper envelope only.** Keep a base apocentre `base = 0` and a uniform half-width `s <= 1`; then
   every apocentre obeys `A <= base + s <= 1`. So the paper's uniform strip datum is consistent with
   **bounded** apocentres, and gives an upper envelope `r_+(n) = base + s` **constant in `n`**
   (program `a_uniform_apocentre_spread_gives_only_an_upper_envelope`).
2. **Consistency of the witness.** The constant apocentre family `A = base = 0` satisfies the datum
   (`A <= base + s` for every `s >= 0`) while the strips still shrink (`h^+-_{1,n} -> 0`): a shrinking
   width does **not** force a diverging apocentre (program
   `a_constant_apocentre_family_satisfies_the_strip_datum`).

A lower envelope `A_n >= r_-(n)`, `r_-(n) -> inf`, needs a **rate** (how fast `H_n` approaches
`{p = 0} = W^u`) and an **apocentre functional** (how far a point at distance `eps` from `W^u` goes).
Neither is in the paper. The strips sit in `Sigma_2 = {q = a}` where `r_e = 2/(a+p)^2` is **order
one**, not large; the far excursion happens during the flow off the section, and the paper never
quantifies it in `n`.

**4.4 The fiber strengthening, also new.** LS-div asks for `r_±(omega_k)` depending on `omega_k`
**alone**. Since `X` is homeomorphic to `N^Z x T` under `h`, the point, its orbit, and its
`k`-th-return apocentre depend on the whole `omega`. So LS-div demands a bound **uniform over the
fiber** `{omega : omega_k = n}`. The paper gives no such fiber-uniform divergence; its uniform-in-`n`
estimates are fiber-uniform bounds only on the spread. So LS-div demands more than section 6.2 asserts,
and is a named `sorry`:
`LS_large_symbol_means_a_far_excursion`. The one-sided **LS-b** is read from section 6.2 but only
**asserted** there, so it too is a reading join, weaker than a proof.

## 5. Residuals kept open

* **I1 (effectivity).** Every GMPS threshold is existential: `Theta* >> 1` (Thm 1.3), `rho_*, delta_0`
  (Thm 5.2), `rho, C` (Thm 5.4), `kappa_0, M` (Thm 4.7), `C(i,j), C(i,j,k)` (Thm 4.3, Prop 4.2,
  App B, C). No numeric value appears. So `Theta_U` is not a number and no exact rational start is
  decided. Sorry `GMPS_thresholds_are_existential_not_effective`. This is the same obstruction
  `c2-m1-a5` records. (U's arithmetic gives `Theta_U >= 11`; the paper's own thresholds are larger
  and unnamed.)
* **SEC (out of scope here).** The repo's `S1` is not GMPS's section; a radius comparison beyond `S1`
  is needed and the paper does not state it (`c2-m1-a2` section 4.3). Round 2 **drops** this from the
  sorry list: it is a repo-to-GMPS dictionary gap, not part of U or LS. It lives in `c2-m1-a2`
  (`section_radius_exceeds_S1`) and is unchanged there.
* **T4 / equal mass.** GMPS require `m0 != m1`: the octupole constant `N3 = m2^6 (m0+m1)^7 (m1-m0) /
  (m0^5 m1^5)` (34) vanishes at `m0 = m1` (program `equal_masses_kill_the_leading_correction`,
  `the_N3_cleared_product_has_the_sign_of_m1_minus_m0`). The equal-mass interface is outside the
  regime where U and LS hold. Sorry `the_equal_mass_T4_interface_needs_m0_ne_m1`. This is a
  condition, not a counterexample.

## 6. The dependent outside-H leaves, replayed

* **c2-m1-a2 (dictionary).** Its U sorry `x_orbits_stay_uniformly_in_the_regime` is now a **read** of
  GMPS (Thm 4.3 (36), Thm 5.4, section 5.1, Lemma 4.1) plus the one join; its LS sorry
  `a_large_symbol_means_a_far_excursion` is identified with `LS_large_symbol_means_a_far_excursion`;
  its SEC sorry is unchanged and out of scope here. Status unchanged (proved-conditional);
  dependencies now precise.
* **c2-m1-a3 (fixed-pair OS+ exists).** Rests on `gmps_uniform_control` (U -> one join) and
  `gmps_symbol_size` (LS -> still a sorry). Status unchanged (proved-conditional).
* **c2-m1-a4 (no open certificate near the horseshoe).** Its `J-sym` (a far turn with small margin
  for an unbounded symbol) uses LS qualitatively, read from section 6.2 but not proved there; the
  margin handling is unchanged. Status unchanged (proved-conditional).
* **c1-c1 (real M1 orbits without a U margin).** Its `J-G` **is** U: now read (Thm 4.3/5.4 + Lemma
  4.1 + one join). The hole it names is the join, not a non-uniformity. Status unchanged.
* **c1-c2 (finite-horizon rules defeated near a horseshoe).** `H1` (topological conjugacy) and the
  strip geometry are now read (Thm 1.4, Prop 6.4, section 6.2); the symbol-to-margin half still needs
  LS. Status unchanged (reduced).
* **c5-s2tail-A1 (orbits meet the Case-II gate).** Its `J-G` (uniform-in-time lower bounds on the
  three gaps along an `X`-orbit) is U (pair gap from the annulus; far gaps from `|Q| >= 2|q|` and the
  triangle bound). Now read to one join. Status unchanged.
* **H interface leaves.** U is imported as a read input with the one join; LS as a named sorry. No H
  node is used.

No conditional counterexample is presented as a theorem. The refutations of `a2` (c) and the
`a4`/`a5` capabilities are untouched.

## 7. Joins made by reading, and the sorries

Hand joins (no program checks them; each names its GMPS location):

* **J1** section 5.1, (54), (181), Theorem 5.2: the normal form and the change
  `(q, p) = ((x-y)/2, (x+y)/2)`, `|L - L0| = O(rho^2)` on `V_rho`. Read.
* **J2** Theorem 4.3 (36), Theorem 7.4, Prop 7.5: `|Lambda*| <= C Theta^{-6}`, `|alpha*| <=
  Theta^{-3}`, `|beta*| <= C Theta^{-3} ln Theta`, uniform in the phase `gamma`. Read.
* **J3** Theorem 5.4 (202), Lemma 11.1, section 11: the local leg with constants uniform in the
  point. Read. (Lemma 11.1 prints `z`-exponents `a^{N(1+3Ca)} q^{N(1-3Ca)}` where Theorem 5.4 has
  `a^{N(1+Ca)} q^{N(1-Ca)}`; only "the center variables move little in one local passage" is used, so
  nothing rests on which exponent is right. A read observation.)
* **J4** Lemma 4.1 (23)-(24), (33): the unperturbed homoclinic manifold, `r_hat(0) = 1/2`, and
  `G0 = Theta - L0 + eta0 xi0`. Read. This is U's far-fact input.
* **J5** section 2.2, (44), Theorem 4.5: the third body's parabola is "arbitrarily large compared
  with the circle", and `|eta0| <= rho Theta^{-3/2}` on the scattering domain. Read.
* **J6** sections 6.1-6.2, (59)-(67): `X` is invariant under `Psi`, and the flow orbit is the
  concatenation of the local and global legs. Read. J1+J4+J5+J6 is the join `J-U`.
* **J7** section 6.2, section 12.2 (Lemma 12.2), Prop 6.4: the strips, uniform in `n`. Read. Gives
  the spread, not the rate.
* **J8** Prop 6.5, section 12.4: the cone constants and `H2`, uniform in `n`. Read.
* **J9** Appendix B (Lemma B.1): the Fourier estimates of `P1` with constant `K` and decay
  `e^{-|q| sigma}`; Appendix A (Prop 7.1): the invariance-equation rewrite. Read. These feed section
  7's fixed point; no separate constant is extracted here.

Sorries (the four `--sorries` lists, in order):

1. `the_flow_orbit_stays_in_the_parabola_region` — U's single join (J1 + J4 + J5 + J6).
2. `LS_large_symbol_means_a_far_excursion` — LS-div (J7 gives the spread, not the rate; J8 gives the
   cones). LS-b is read from section 6.2 but asserted.
3. `GMPS_thresholds_are_existential_not_effective` — I1.
4. `the_equal_mass_T4_interface_needs_m0_ne_m1` — the equal-mass exclusion.

The 16 other theorems check exact algebra: the section dictionary; the `O(rho^2)` normal-form shift
(both sides); `L in [L0/2, 3L0/2]`; `e^2 <= 4N`; the annulus `[L0^2/8, 27L0^2/8]`; `G0 >= Theta-3`;
`r_e >= (Theta-3)^2/2`; the explicit far-ratio threshold (`Theta >= 11`); the local-map exponent
bracket; the two LS obstructions; and the `N3` sign and vanishing.

## 8. Checks

    $ uv run chemlean three_bodies/leaves/b4-x-integration-source-gmps.chem.py
    done
    three_bodies/leaves/b4-x-integration-source-gmps.chem.py: not finished
    (20 theorems; resting 4 on sorry, 16 on assumptions)

    $ uv run chemlean --sorries three_bodies/leaves/b4-x-integration-source-gmps.chem.py
    done
    ...: not finished (20 theorems; resting 4 on sorry, 16 on assumptions)
      ... theorem 'the_flow_orbit_stays_in_the_parabola_region' ...
      ... theorem 'LS_large_symbol_means_a_far_excursion' ...
      ... theorem 'GMPS_thresholds_are_existential_not_effective' ...
      ... theorem 'the_equal_mass_T4_interface_needs_m0_ne_m1' ...

`uv run ruff check` and `uv run ruff format --check` pass on the program. Only this leaf's two files
were written; no old leaf, chemlean, or other worktree was touched; nothing was committed.

# b4-m1-margin-local-08: the GMPS source extraction for (U), (LS), (J-top), (J-WIN) and SEC

Node M1 outside H (the margin for every trip; same inner pair on consecutive trips). Covers the
residual ids m1-margin-r10, r11, r14, r15, r16. Program:
[b4-m1-margin-local-08-gmps-control.chem.py](b4-m1-margin-local-08-gmps-control.chem.py).

The task of this leaf was: read the proofs in GMPS sections 5, 7, 9-12 and Appendices A-B, and
either prove (U), (LS), (J-top), (J-WIN/J-LS+) and SEC, or locate the first failure of each;
extract the effective thresholds; run the exact regime test on the 195 starts; conclude the
unequal-mass real OS+ orbit and the bounded/unbounded points in every relatively open `W` meeting
`X`.

## Status

**proved-conditional; normative extraction done; first failure located; strict closure not met.**

* The four claims **(U), (LS), (J-top), (J-WIN)** are all **present in GMPS** as qualitative
  statements at fixed `Theta`, uniformly in the symbol sequence. So the joins `J-U`, `J-LS`,
  `J-top`, `J-G` of a2/a4, which their files marked "proof not read", are **read here** and are
  conditions on GMPS as a published theorem, not on an unread proof.
* **SEC** is **not** in GMPS. It is not merely unread: the section radius is set by a free parameter
  `a` that GMPS fix and never compare with the repo's `S1`. Use the corrected dictionary `(c')` of
  a2, and say what is lost (below).
* The **one real failure** is effectiveness: every threshold in GMPS (`Theta*`, `rho_*`, `kappa~_0`,
  `M`, `delta`, `rho`, the constant `b0`, and the constants `C(i,j)`) is **existential**, printed as
  "large enough" or "small enough". The **first** such constant is `Theta*` in **Prop 4.2**. This is
  reported, not replaced by a number. The regime test (Theorems A1, A2) therefore decides **no**
  exact start.

Every dynamical step is a named `sorry` or a join by reading (section 6). The program proves only
exact arithmetic and the counts. `strict_closed = false`.

## 1. Sources, and what was read

Read is meant literally: the proof text was read, not the statement only.

| Source | Status |
| --- | --- |
| GMPS, Guardia-Martin-Paradela-Seara, arXiv:2207.14351, **sections 1, 2, 3, 4** | read earlier (a2, a5), statements only for 4.2-4.3 |
| **Section 5** (5.1 McGehee coordinates, 5.2 `C^1` behavior; Prop 5.2 normal form, Thm 5.4 Lambda lemma) | **read, all** |
| **Section 6** (return map, symbolic dynamics; Prop 6.4, Thm 6.3, Prop 6.5, Thm 6.1, the paragraph after 6.5) | **read, all** |
| **Section 7** (Thm 7.4, Prop 7.5; the weighted Fourier norm `Xn,m`) | **read**: 7.4 and Prop 7.5 in full; 7.1-7.3 by statement |
| **Section 8** (difference of the invariant manifolds, proof of Thm 4.3) | **not read** (only the section outline) |
| **Section 9** (9.1 scattering maps, proof of Thm 4.5; 9.2 isolating block, proof of Thm 4.7) | **read, all** |
| **Section 10** (parabolic normal form, proof of Thm 5.2; Lemmas 10.1-10.5) | **read, all** |
| **Section 11** (parabolic Lambda lemma, proof of Thm 5.4; Lemmas 11.1-11.5) | **read, all** |
| **Section 12.1, 12.2, 12.4** (differentials; horizontal/vertical strips, proof of Prop 6.4; cone fields, proof of Prop 6.5) | **read, all** |
| **Section 12.3** (differential of the high iterate; Prop 12.4) | **read** at the statement of Prop 12.4 and its role |
| **Appendix A** (proof of Prop 7.1), **Appendix B** (estimates for the perturbing potential, Lemma B.1) | **read, all** |
| **Appendix C** (Melnikov potential, proof of Prop 4.2) | read earlier (a2, a5); **not re-read here** |

No other source is used. All joins by reading that no program checks are listed in section 6.

## 2. The four claims, extracted

Notation (GMPS sec 3.1-3.2): Jacobi pair `q = q1 - q0`, `rho = |q|`; far body `Q` from the pair
centre, `R = |Q|`; Delaunay action `L`; Poincare `eta = sqrt(L - Gamma) e^{i phi}`, `xi = conj
eta`; total angular momentum `Theta = G + Gamma`; energy level `K = -nu/(2 L0^2)`, `L0 in [1/2,2]`;
`Theta tilde = Theta - L0`; `G0 = Theta - L0 + eta0 xi0`; the `N^Z` coordinate of a point is its
**symbol sequence**. Sections `Sigma_1 = {p = a}`, `Sigma_2 = {q = a}` (eq (59)), at a **fixed**
McGehee radius `r_Sigma = 2 K0^{2/3}/a^2 (1 + O(a))`, `K0 = L0^3/(4 nu)` (sec 5.1).

### (U) time- and symbol-uniform pair-size, nearest-pair and gap bounds on X

**Present in GMPS at fixed `Theta`.** Read:

* Pair size. Eq (11): `rho tilde = L^2 (1 - e cos E)`, so `L^2(1-e) <= rho tilde <= L^2(1+e)`.
  Sec 5.1: on the level, `L = L0 + (x^2 - y^2)/(2 nu) + O2(x^2, y^2)`. Sec 4.2 gives `|eta0| Θ^{3/2}
  <= rho_*`. Hence `rho tilde` is pinned between two constants of order `L0^2` (a2 sec 3).
* Nearest pair. Sec 3.1: the far distance is `R ~ r tilde = 2/x^2`. In the regime `x`, `y` are
  uniformly small at the sections (`p`, `q < rho`, Thm 5.2), so `R` is of order `1/rho` while
  `rho <= L0^2 (1+e)`. The triangle inequality gives `|Q| >= R - sigma rho > 2 rho` once `Theta` is
  large (a2 sec 3, `the_pair_is_nearest_when_the_far_body_is_twice_the_pair_size_away`).
* Gap. All three distances are at least `c1 L0^2`; `NOHIT(d)` holds for `d <= c1 L0^2`.

The uniformity is over **time** (the local map keeps `z` within `O(delta)` of the section value, Thm
5.4 item 1, and the global map is a diffeomorphism on a compact domain, sec 6.1) and over the
**symbol** (the pair does not see the symbol, and large symbols only push `R` out). What is **not**
uniform is `Theta`: `c1, c2` and the factor `2` depend on the thresholds below, which are not printed.

### (LS) bounded symbols give bounded apocentres; unbounded symbols give far excursions

**Present in GMPS, qualitatively.** Sec 6.2, paragraph after Prop 6.5:

> "the larger the symbol the closer the strip is to the invariant manifolds of infinity. ... if one
> considers a bounded sequence in `Sigma`, the corresponding orbit in `X` is bounded. If one considers
> a sequence `{omega_k}` which is unbounded both as `k -> ±infinity`, the corresponding orbit belongs
> to `OS^- cap OS^+`. ... the orbit keeps visiting for all forward and backward times a fixed
> neighborhood of the homoclinic channel ... but at the same time keeps getting closer and closer to
> infinity because the sequence is unbounded."

The mechanism is read in the proof: Prop 6.4 / Lemma 12.2 (sec 12.2) build horizontal rectangles
`H_n` with `h^{-}_{1,n}, h^{+}_{1,n} -> 0` (i.e. `H_n -> {p = 0} = W^u(E_inf)`) and vertical `V_n`
with `v_n -> 0` (`V_n -> {tau = 0} = W^s(E_inf)`), and `F(V_n) = H_n` homeomorphically. A point in
`H_n` starts at distance `~ h_{1,n}` from `W^u`; the local map (Thm 5.4) sends small `p` to large
excursion. Bounded symbol `=>` in finitely many fixed strips `=>` bounded; unbounded symbol `=>`
`R_max` beyond every bound.

### (J-top) the homeomorphism and window topology

**Present in GMPS as a cited theorem.** Thm 1.4: `X` is homeomorphic to `N^Z x T` and `P^M|X` is
topologically conjugate to `(omega, theta) -> (sigma omega, theta + f(omega))`. Thm 6.1 (read):
`F` satisfying `H1, H2` has `X subset Q_{2 delta}` and a homeomorphism `h : X -> Sigma = N^Z` with
`h circ F|X = sigma circ h`. GMPS say this "is a direct consequence of Theorems 2.3.3 and 2.3.5 of
[Wig90]" (the Smale/Moser horseshoe conjugation theorem). The topology is the one generated by the
cylinder sets `J_j = {s : s_k = s^*_k, |k| < j}` (sec 6.2). So `J-top` rests on **Wig90** (quoted,
not read here), and on GMPS reading the section with the **subspace** topology.

### (J-WIN / J-LS+) the stable-window statements

**Present in GMPS.** Prop 6.4 (read, proof sec 12.2): `H_n cap H_n' = empty`, `V_n cap V_n' = empty`,
`Lip h_n = O(delta) + O(kappa~)`, `Lip v_n = O(1)`, `H_n -> {p=0}`, `V_n -> {tau=0}`. Prop 6.5
(proof sec 12.4): cone conditions with `kappa_u = O(delta) + O(kappa~)`, `kappa_s = O(1)`,
`mu = O(kappa~)`. These are the windows and the hyperbolicity that make the symbol carry the size of
the excursion. Uniform in `n`; not effective in `Theta`.

## 3. The first failure

**Effectiveness.** Every threshold in the construction is existential:

* **Prop 4.2** (the Melnikov potential): "there exists `Theta* >> 1` and `0 < rho_* << 1`", with
  residual constants `C(i,j)`, `C(i,j,k)` that are "independent of `Theta`" and given **no value**.
  This is the **first** failure: nothing downstream can be more effective than the input that decides
  transversality.
* Thm 4.3, Thm 4.5, Thm 4.7: "`Theta >> 1` large enough" (Thm 4.7 also "take `M` large enough").
* Thm 7.4: `G0 >> 1`, `|eta0| G0^{3/2} << 1`, `b0 > 0` (no value).
* Lemma 9.1, 9.5: "for `Theta > 0` large enough"; block size `kappa~ << 1`; `M` in
  `[1/(4 b1 kappa~), 1/(2 b1 kappa~)]`, `b1` not printed.
* Thm 5.2: "for any `N >= 1`, there exists a neighborhood `U`". Thm 5.4: "there exists `0 < rho < 1`
  and `C > 0` with `C rho < 3/5`".
* Appendix B, Lemma B.1: constant `K`, with `zeta0 G0^{3/2} << 1`.

**The LS rate is the second failure.** Prop 6.4 / Lemma 12.2 prove `h_{1,n} -> 0` and `v_n -> 0`,
with bounds `O(delta)`, `O(kappa~)`, `O(1)` that are **independent of `n`**. So the statement is
"for every `B` there is `N(B)` with `R_max(n) >= B` for `n >= N(B)`" — no function `r_-(omega_k)`
is produced. The task's **explicit** `r_-(w), r_+(w)` is therefore **not** in GMPS.

**What this costs the repo.** (i) The regime test of section 5 cannot decide an exact start, because
`Theta*` has no value (Theorems A1, A2 need it). (ii) `T3`/`L5'` needs an **effective** certificate;
a published existential `Theta*` supplies none. (iii) Nothing here is a defect of GMPS: it is the
correct reading that the construction is not made effective.

## 4. SEC, and the corrected dictionary (c')

**SEC is not in GMPS.** The sections `Sigma_1`, `Sigma_2` sit at `r_Sigma = 2 K0^{2/3}/a^2 (1 +
O(a))` (sec 5.1), and `a` is a **free but fixed** parameter of the construction (sec 5.2, 6.1). The
repo's spin lemma gives only a lower bound `kappa S1 >= 4 Theta^2`, `kappa = mu2^2 M` (a2 sec 4), so
it does not decide whether `r_Sigma >= S1` or `r_Sigma < S1`. Both quantities are of order `Theta^2`;
the comparison is a comparison of constants that GMPS never make. `SEC_is_exactly_a_small_enough_
section_parameter` records the exact form: `SEC` holds iff `a^2 <= 2 K0^{2/3}/S1`.

**With SEC, a2's (c) holds.** **Without SEC**, use a2's `(c')`: for an orbit of `X` with a symbol
sequence unbounded forward, there are infinitely many excursions with apocentre above any `B` (in
particular above `S1`); each maximal `R > S1` interval is one trip with a unique apocentre; at every
turn beyond `S1` the margin sandwich `0.74 B/R_n <= u_n <= 1.01 B/R_n` holds, so `liminf u_n = 0`.
**What is lost** without SEC is only the claim that **every** excursion of `X` crosses `S1`; the
unbounded-symbol orbits still do, so `(c')` and the M1 counterexample are unaffected.

## 5. The exact regime test on the 195 starts

Run by the program (exact rational arithmetic; square roots enclosed by rational intervals whose
ends are checked by squaring; no float decides anything). Reproduced from a5, which is the reference
for the start data.

```
starts: 195; planar: 30; spatial: 165
equal-pair starts: 15
A2 candidates (planar unequal pairs passing the circle test): 34 in 26
A1 (conserved size only): max 2*TE over planar unequal pairs = 1652.97
A2 (circle test):         max 2*TE over candidates        = 7.76
```

* **Planar/spatial.** 30 planar, 165 spatial, none rank 1. GMPS is planar, so the 165 spatial starts
  are outside it for every `Theta*`.
* **Energy and equal pairs.** All `E < 0` (exact). 15 starts hold exactly one equal pair, none two;
  so every start has at least two unequal pairs, and GMPS excludes only the one equal pair.
* **Conserved size.** `TE = Theta_GMPS/L0` is conserved, `TE^2 = 2|E| Theta^2/(mu^3 M^2)`
  (`the_conserved_size_is_scale_free`). On `X`, `Theta_GMPS = L0 TE >= Theta*(L0)`, so `4 TE^2 >=
  Theta*^2` (`a_level_start_needs_L0_times_TE_at_least_theta_star`).
* **Theorem A1.** If `Theta*(L0) > 1653` for all `L0`, no planar start is on `X`: `4 TE^2 < 1653^2`
  for every planar unequal pair (largest: start 726, `k = 0`, `2 TE = 1652.97`). Needs only `J-level`.
* **Theorem A2.** If `Theta*(L0) > 7.77` and `rho_* <= 1`, no planar start is on `X`: a pair unbound
  at the start, or with `s TE^4/(16 T) > 1` (`s = 1 - sqrt(1 - e^2)`), is never the pair of `X`;
  the largest survivor is start 341, `k = 1`, `2 TE = 7.76`. Adds `J-ecc`.
* **No start is decided.** `Theta*` has no value (section 3), so A1/A2 are necessary-condition tests
  only. Start 341 (`2 TE = 7.76`) is not excluded for `Theta*` in `(7.48, 7.76]`.

## 6. What this concludes

* **The unequal-mass real OS+ orbit exists**, for every choice of inner pair with `m_i != m_j` and
  every far mass `m_k > 0`, conditional on GMPS (read) and the joins `J-U`, `J-LS`, `J-top`, `J-G`,
  `J-S`: a real planar start with `E < 0`, `NOHIT`, nearest pair `{i,j}` for all time, outside every
  polar band, with infinitely many same-pair trips beyond `S1` and `liminf u_n = 0`. So M1 read as
  "same pair on consecutive trips gives a common positive margin" is **false** outside the band.
* **Every relatively open `W` meeting `X` holds both fates.** By `J-top`, `W cap X` is a nonempty
  relatively open subset of `X`; its image under `h` contains a cylinder `J_j x I`. Two sequences in
  `J_j`: a bounded one (`s^b_k = 1` for `|k| >= j`) and an unbounded one (`s^u_k = k` for `k >= j`).
  By `J-LS` the bounded one has a bounded orbit (a common margin, node B) and the unbounded one has
  `limsup R = infinity` and `liminf R < infinity` (node O, M1 fails). This is a4 Lemma A4; here its
  two joins `J-top` and `J-LS` are read in GMPS rather than assumed.
* **What still blocks the parent.** (i) The effective `Theta*` (section 3) — without it no exact
  start is decided. (ii) `SEC`, or the acceptance of `(c')`. (iii) Equal inner masses: GMPS needs
  `m_i != m_j` (the octupole `N3 ~ (m_1 - m_0)`, (35)); nothing here covers `m_i = m_j`. (iv) The
  `S` and `T3` nodes of `LEAF_B.md` are untouched.

## 7. Joins made by reading (no program checks them)

| Join | Content | Where read | Sorry |
| --- | --- | --- | --- |
| `J-level` | `X` on the level `K = -nu/(2 L0^2)`; physical energy `E = -mu1 (m0 m1)^2/(2 L0^2)`; `c nu = mu1 (m0 m1)^2` | GMPS 3.1, 4.1; eq (8) misprint fixed | `gmps_level_and_energy_dictionary` |
| `J-U` | (U): pair-size, nearest-pair, gap bounds on `X`, all `t`, all symbols | GMPS 5, 6.1, 7 (Thm 7.4), 9.2 | `U_uniform_pair_size_nearest_pair_and_gap_bounds` |
| `J-LS` | (LS): bounded symbols bounded; unbounded symbols `R_max -> infinity` | GMPS 6.2, Prop 6.4 / Lemma 12.2 | `LS_symbol_rate_and_windows` |
| `J-top` | `h : X -> N^Z x T` homeomorphism | GMPS Thm 1.4, 6.1 (= Wig90 2.3.3, 2.3.5) | `J_top_homeomorphism_and_window_topology` |
| `J-WIN` | windows `H_n -> {p=0}`, `V_n -> {tau=0}`; cone fields | GMPS Prop 6.4, 6.5 (12.2, 12.4) | `J_WIN_horizontal_and_vertical_windows` |
| `SEC` | section radius vs `S1` | **not** GMPS | `SEC_or_the_corrected_dictionary_c_prime` |
| `J-eff` | no effective threshold | **not** GMPS | `effective_thresholds_are_not_printed` |

Two joins are **quoted, not read**: Wig90 Thm 2.3.3, 2.3.5 (inside `J-top`), and the GMPS-cited
`[BFdlLM07]`, `[GK12]`, `[Her83,86]`, `[DdlLS00,06,08]` (inside the proofs read, for the parabolic
manifold, the nullcline function `alpha_0`, and the KAM theorem). Nothing here rests on them beyond
GMPS resting on them.

## 8. Sorries listed by the program

```
gmps_level_and_energy_dictionary
U_uniform_pair_size_nearest_pair_and_gap_bounds
LS_symbol_rate_and_windows
J_top_homeomorphism_and_window_topology
J_WIN_horizontal_and_vertical_windows
SEC_or_the_corrected_dictionary_c_prime
effective_thresholds_are_not_printed
```

Theorem A1 and A2 rest on `gmps_level_and_energy_dictionary` (and A2 on `J-ecc`, kept inside a5).
The program proves 11 theorems outright: the counts and exact facts about the 195 starts, the eq (8)
dimension check, scale-freedom of `TE`, the `L0 TE >= Theta*` reduction, the `1 - sqrt(1-u) >= u/2`
bound, the circle-test algebra, the SEC algebra, and monotonicity of the regime test in `Theta*`.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-local-08-gmps-control.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-local-08-gmps-control.chem.py
```

Both print the five-line summary of section 5, then "not finished (20 theorems; resting 9 on sorry,
9 on assumptions)". `uv run ruff check` and `uv run ruff format --check` pass. No theorem is false.

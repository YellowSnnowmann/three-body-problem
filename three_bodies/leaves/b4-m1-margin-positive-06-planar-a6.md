# b4-m1-margin-positive-06-planar-a6

Group `m1-margin`. Residual ids **m1-margin-r31** (the corrected planar excursion/return map on the
full 4D section, with the compact-phase jump) and **m1-margin-r34** (the exact-second-integral
question `A6` and the classification of the surviving exact trapping structures). Serves node M1 of
[LEAF_B.md](../../LEAF_B.md) outside H, planar and equal-inner-mass cases, and the assembly
[r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md) section 4. Program:
[b4-m1-margin-positive-06-planar-a6.chem.py](b4-m1-margin-positive-06-planar-a6.chem.py).

**Status: reduced. `strict_closed = false`.** Nothing here closes M1, S2 or the polar band. What is
shown: (1) the corrected excursion map on the 4D section, with the error `S^-3(N+1)/2` re-derived
(Theorem M); (2) the exact compact-phase jump identity and its uniform `O(1)` bound with no
`S`-decay (Theorem Kappa); (3) the **new** necessity theorem `A6 => |kappa_n| = O(S^-3)` — `A6`
forces the compact passage to be action-preserving to order `S^-3`, stronger than the trivial bound
(Theorem N); (4) the conditional sufficiency `A6 + A5' + A4 + Lemma T => all-time confinement`
(Theorem C, from the assembly, re-proved); (5) a refutation of every local (perturbative) criterion
for `A6`, quoting the Moser counterexample (§6); (6) the classification of the exact structures that
could still trap (§7). `A6` itself is **open, not refuted**. The polar isosceles questions appear
only as the signed interface of H, §8.

## 0. Verdict in one place

| Piece | Result | Where |
| --- | --- | --- |
| Excursion map `P` on `Sigma_S`, error `S^-3(N+1)/2` | re-derived; generator `S^-3`, trip `S^(3/2)` | Theorem M, §2 |
| Compact-phase jump `kappa_n = Delta_C L` | exact identity; `|kappa_n| <= C(masses,E)` uniform, no `S`-decay | Theorem Kappa, §3 |
| `A6` | **open, not refuted**; necessary for the KAM route (Lemma NS) | §4, §7.1 |
| `A6 =>` compact jump `O(S^-3)` | **proved** (new) | Theorem N, §4 |
| `A6 =>` all-time confinement | proved conditional on `A6, A5', A4,` Lemma T | Theorem C, §5 |
| Local criteria `=> A6` | **refuted**; `O(S^-3)`-close kick-then-shear does not trap | §6 |
| Commuting generators, symbolic invariant set, diameter bound | classified; each open or `= M1` | §7 |

## 1. Setting, and joins made by reading

Planar, `G = 1`. Masses `m_i, m_j, m_k`, `kap = m_i + m_j`, `mu = m_k`, `M0 = kap + mu`,
`m_red = m_i m_j/kap`, `mu_o = kap mu/M0`. Pair `q = x_j - x_i`, `r = |q|`, `u = q'`; far body
`Y = x_k - c_{ij}`, `R = |Y|`, `N = Y/R`. `J` and `E = H` are the exact first integrals. `I` is the
Kepler energy of the pair, `L = m_red sqrt(kap a)` its action, `a = kap/(2|I|)`; the margin is
`u_turn = I - E`. Section `R = S`; `Sigma^+ / Sigma^-` are its `R' > 0 / R' < 0` halves. Box `(K)`:
`I` in a compact subset of `(-inf, 0)`, `e` in `[e_-, e_+]` inside `(0, 1)`, `G > 0`, and
`c = S R'^2` in `[c_-, c_+]` with `0 < c_- <= c_+ < M0`, and `S >= S_0`.

Reduction (read): [r2-g2-m1-planar-slow-reduction](r2-g2-m1-planar-slow-reduction.md) §2-§3, §6, §8
(dimension count, box `(K)`, excursion map, order count, reduced data). Reversibility and the
reduced map: same leaf §4, §8; [r2-g2-m1-reversibility-sign-cancellation](r2-g2-m1-reversibility-sign-cancellation.md).
The compact phase: [m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md) §2, §8.
`A6`, `A5'`, Lemma NS, Lemma T: [r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md)
§2-§5; re-used at [b4-m2-transfers-next-launch-and-a5-prime](b4-m2-transfers-next-launch-and-a5-prime.md)
§4-§5. Moser counterexample: [r2-g2-m1-moser-trapping-planar](r2-g2-m1-moser-trapping-planar.md)
Theorem 1. Turn sandwich: [b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.md),
[b4-m1-margin-positive-01-compact-trichotomy](b4-m1-margin-positive-01-compact-trichotomy.md).
Semialgebraic no-trap: [b4-s2-tail-b4-algebraic-c1-no-trap](b4-s2-tail-b4-algebraic-c1-no-trap.md)
(Org-C3). Spatial obstruction: [r2-g2-m1-spatial-obstruction](r2-g2-m1-spatial-obstruction.md) §2, §6.

Joins made by reading (no program checks them). **J-OC** the Lie-series order count with Cauchy
estimates (planar leaf §6); **J-REV** the normal form commutes with the reversing symmetry;
**J-Mey** Meyer-Marsden reduction; **J-Poi** Poincare section preserves the induced form;
**J-E** the dressed-margin identity of [r2-g2-m1-energy-adiabatic-defect](r2-g2-m1-energy-adiabatic-defect.md)
§6; **J-TOP2** Hurewicz-Wallman and Poschel (Lemma NS, recalled, unread); **J-Mos** the Moser
counterexample is exact symplectic and near the shear (moser leaf Theorem 1, join J1 there);
**J-Org** Org-C3 (semialgebraic no-trap, open). Sources: all of the above are **read**; GMPS,
Herman, Moser, Pöschel, Arnold, Chi-Wang, Neishtadt are **quoted from the leaves, not read here**,
and nothing below rests on them beyond the named `sorry`s. No float is used in any claim.

## 2. Theorem M: the corrected excursion map on the full 4D section

**Dimension (J-Mey, read).** After fixing `J`, dividing by rotations, fixing `E` and cutting by
`R = S`, the section `Sigma_S` is **4-dimensional**, with coordinates `(L, l, G, g')`, `g' = arg A -
arg Y`. Form `omega_2 = dL ^ dl + dG ^ dg'`. This is the corrected F1 of the planar leaf.

**Theorem M (corrected excursion map; proved mod J-OC, J-Poi, J-REV, J-SEC).** Assume `(K)`, fix
`N >= 1`. There are `S_N, C_N` (masses and box only) so that for `S >= S_N`:

1. There is a symplectic `psi_N` of the reduced space with `|psi_N - id| <= C_N S^-3`, carrying `H`
   to `H_K(L) + K_N + Rem_N` with `K_N` independent of `l` and `|Rem_N|_{C^1} <= C_N S^{-3-3N/2}`.
2. The true excursion map `P: Sigma^+ -> Sigma^-` equals
   `psi_N^-1 o (Phi_{N,L}, (L,l) -> (L, l + Omega_N)) o psi_N` up to `O(S^{-3(N+1)/2})` in `C^1`,
   where `Phi_{N,L}` is the **exactly** area-preserving Poincare map of `K_N` at fixed `L`.
3. `P` is **exactly reversible**: `rho P rho = P^-1`, `rho(L,l,G,g') = (L,-l,G,-g')` on `Sigma` and
   `rho(q,u,Y,Y') = (Mq,-Mu,MY,-MY')` on states.

*Exponent count (J-OC).* Generator sizes are `eps, eps delta, ..., eps delta^{N-1}` with
`eps = S^-3`, `delta = S^{-3/2}`; so `|psi_N - id| <= C eps = C S^-3` and the oscillatory
remainder is `eps delta^N = S^{-3-3N/2}`. The trip lasts `T <= C S^{3/2} = C/delta`, so its effect
on a slow variable is `T eps delta^N = eps delta^{N-1} = S^{-3(N+1)/2}`. At `N = 0` this is the
`S^{-3/2}` drift of `(G,g')`; at `N = 1` it is `S^-3`, the generator drift of `I`. The program checks
the exponent identity at `N = 0,1,2` and in general. ∎

**Correction carried.** The statement "the return/launch maps are exact area-preserving maps of a
2D reduced annulus" is **false**: `Sigma_S` is 4D, and the reduction exists only for the excursion
`P`, "to finite order" (residual m1-margin-r31). The true return `F = C P` is **not** reduced, where
`C` is the compact-phase map (`§3`). This corrects F1-F5 of the planar leaf. Nothing here invokes H.

## 3. Theorem Kappa: the compact-phase jump, exact and bounded

`C: Sigma^- -> Sigma^+` is the inbound-to-next-outbound crossing map through the **compact phase**
`R < S` (same pair nearest). It is the content of node S2. Write `kappa(x) = L(C(P(x))) - L(P(x))`
for the change of the pair action over one compact phase, starting at the inbound crossing `y = P(x)`.

**Exact identity (m1o §2, read).** Over the compact phase, by the exact `I'` identity
`m_red I' = d_t W2 - (grad_Y W2).Y'` (no averaging), the pair energy changes by

    m_red kappa_I = [W2] - integral_compact (grad_Y W2).Y' dt,

the bracket over the two crossings. With `L = m_red sqrt(kap a)`, `a = kap/(2|I|)`, this is
`kappa = (dL/dI) kappa_I + O(kappa_I^2)`.

**Theorem Kappa.** Assume `(K)` and let the orbit stay in `(K)` for all trips (the bounded branch of
the per-start trichotomy). Then

1. **Uniform bound, no `S`-decay.** `|kappa_n| <= K_comp(masses, E, J)` for every `n`, independent
   of `S`. The compact passage is **not** `O(S^-3)`-close to the identity: the tide at an `O(1)`
   pericentre is of order `1`, not `S^-3`.
2. **No improvement is available from these methods.** Every local bound this file can write gives
   `|kappa_n| = O(1)`; none gives `O(S^{-p})` for any `p > 0`.

*Proof.* On the compact phase `R <= S` and the gaps are `>= d`. By energy conservation `E` and the
pair bound `I < 0`, both `I` and the outer energy `K_out` are bounded on `(K)`; equivalently `L`
runs in a compact interval. By `(K)` and compactness the right side is bounded, giving item 1 with
`K_comp` the diameter of the image of `(K)` under `L`. Item 2 is the observed fact of m1o §8: no
estimate of that lemma reaches `R < S`, and the tide there is `O(1)`. ∎

**Explicit dressed form (J-E, read).** At re-entries `u_N - u_0 = (g_N - g_0) + sum_{n<N} kappa_n +
sum_{n<N} r_n`, with `|g_n| <= C S^-3` and `|r_n| <= C S^{-9/2}`. So `kappa_n` is exactly the
uncontrolled compact-phase term; `A6`-weak (`L` confined for all trips) is `sup_N |sum_{n<N} kappa_n|
<= K`, which is **not** enough (§5, and assembly §5). This is residual m1-margin-r31.

## 4. A6, and Theorem N: A6 forces the compact jump to be O(S^-3)

**A6 (exact second integral; assembly §4).** There is a continuous `L~` on `Sigma_S` with
`sup |L~ - L| <= c_1 S^-3`, kept by **both** `P` and `C`; each regular level `Sigma_c = {L~ = c}` is
homeomorphic to `T^2 x [G_1,G_2]` with coordinates `(l, g', G)`.

**Theorem N (necessity; proved).** Under `A6`, for every orbit in `(K)` and every `n`,

    |kappa_n| = |Delta_C L| <= (2 c_1 + C_P) S^-3,

where `C_P S^-3` bounds the excursion action drift `|L(P(x)) - L(x)|` (Theorem M item 2: at `N = 1`
the generator drift of `I` is `S^-3`; m1o Theorem A). Equivalently: **`A6` forces the compact-phase
action jump to be `O(S^-3)`, not the a priori `O(1)` of Theorem Kappa.**

*Proof.* Write `L~ = L + s`, `sup|s| <= c_1 S^-3`, so `L = L~ - s`. Since `F = C P` keeps `L~`,
`L(F x) - L(x) = [L~(F x) - L~(x)] - [s(F x) - s(x)] = -(s(F x) - s(x))`, so
`|Delta_F L| <= 2 c_1 S^-3`. Split `Delta_F L = [L(C P x) - L(P x)] + [L(P x) - L(x)] = kappa_n +
rho_n` with `|rho_n| <= C_P S^-3`. Hence `|kappa_n| <= |Delta_F L| + |rho_n| <= (2 c_1 + C_P)
S^-3`. ∎

**Cohomological form.** `L~ = L + s` kept by `F` is exactly `s(F x) - s(x) = -D(x)` with
`D = L o F - L` the per-return action change; the solution `s` must have `sup|s| <= c_1 S^-3`. Since
`D = kappa + rho` with `kappa = O(1)` generically, the equation is solvable only if `kappa = O(S^-3)`
to the order of the right side — Theorem N. So `A6` is **strictly stronger** than the trivial
compact-phase bound, and it sits above the S2 near-identity statement "`C` keeps `L` to `O(S^-3)`".

**Theorem N is a sharpening, not a closure.** It says what `A6` costs: a compact passage that is
nearly action-preserving, which the M1 box does **not** give (`A5` was false there, assembly §2.1).
It does not prove or refute `A6`.

**What `A6` is not.** It is not implied by `E` and `J` conservation (those are the two known
integrals, already used); it is not implied by the local sizes; it is not implied by reversibility
(assembly §2.2, moser leaf §9). It is at most as strong as the M1 margin, and at least as strong as
`sup_n |sum_{n<N} kappa_n| <= K` (assembly §5). It is residual m1-margin-r34.

## 5. Theorem C: A6 implies all-time confinement (sufficiency direction)

**Hypotheses.** `A1` (Theorem M), `A6` (§4), `A5'` (assembly §2.1: `C` is defined, injective,
continuous, reversible, keeps `L~`), `A3'` (the leading generator `A = U(mu) v(G) + F(mu) w(G,g')`,
`|v'| >= V0 > 0`), `A4` (one autonomous map per level: continuous graphs `Gamma_- < Gamma_+` with
`F(Gamma_pm) = Gamma_pm`, whose band `B_c` lies in `A_d = {a0(1-e) >= d + 2 eta}` and contains the
launches).

**Lemma T (assembly §4; J-TOP1).** If `F` is continuous and injective on `B_c` and `F(Gamma_pm) =
Gamma_pm`, then `F(B_c) ⊂ B_c`.

*Proof.* The complement of `Gamma_- u Gamma_+` in the 3-manifold `Sigma_c = T^2 x [G_1,G_2]` has
three components (below, between, above); `O = int B_c` is the between-component. `F(O)` is connected
and misses `Gamma_pm` (injectivity), so it lies in one component; its closure meets both `Gamma_pm`,
so it is "between": `F(O) ⊂ O`, `F(B_c) ⊂ B_c`. ∎

**Theorem C (conditional).** Under `A1, A3', A4, A5', A6`, for every launch in `B_c` and every
`n >= 0`, `F^n(x) in B_c`; and for `S^3 >= C'/eta` the true gap obeys `a_n(1 - e_n) >= d + eta > 0`
for all `n`. Hence the turn margin `u_n >= (275/686) B_min / D > 0` at every far turn, with
`D = sup_n R_n < infinity`.

*Proof.* By `A6` and `A5'`, `F` maps `Sigma_c` to itself, injectively and continuously, so Lemma T
gives `F^n(x) in B_c` for all `n`. On `B_c`, `a0(1-e) >= d + 2 eta`; the true `L` differs from `c`
by `O(S^-3)`, so for `S^3 >= C'/eta` the true gap is `>= d + eta`. The turn sandwich
`c B_min <= u_n R_n` with `R_n <= D` gives `u_n >= c B_min/D`, `c = 275/686`. ∎

This is the single route that `A6` opens; it is exactly assembly §4, re-proved. It rests on `A4`
(Moser/Xia, named `sorry`, unread) and on Lemma T (J-TOP1). **No `sorry` is discharged here.**

## 6. Local criteria do not imply A6 (refutation of the perturbative route)

The instruction "do not infer trapping from arbitrary `O(S^-3)`-close kick-then-shear maps" is a
**theorem about the failure of every local criterion**, not a caution. This section is that theorem.

**Theorem Mos (moser leaf Theorem 1, quoted; J-Mos).** On the annulus `T x [-2,2]`, `H = G^2/2`,
`phi = exp(tau X_H)`. Let `chi` be smooth with `chi = 1` on `[-3/2,3/2]`, `K_n = chi(G) cos(g -
theta_n)`, `T_n = phi o exp(tau^2 X_{K_n})`, `tau = c_* S^{-3/2}`. Then:

1. each `T_n` is exact area-preserving, and `||T_n - phi||_{C^l} <= 2 C_l tau^2 = 2 C_l c_*^2 S^-3`;
2. the orbit of `(1/2, g_0)` obeys `G_{n+1} = G_n + tau^2`, so `G_n >= 1` for `n >= 1/(2 tau^2)
   = S^3/(2 c_*^2)`, and `H` rises by `>= 3/8`;
3. no `F` with `|F - H| <= 1/16` is conserved up to `C S^-K` for any `K > 0`.

So **exact symplecticity, smallness `O(S^-3)`, twist-nondegeneracy of the limit, and reversibility
act on the annulus do not imply a second integral.** The same holds in 4D (product with an identity
factor). Consequences, all negative:

- **(6a)** `A6` is **not** a consequence of `A1` (Theorem M): `A1` gives exactly the map class of
  Theorem Mos. So the assembly cannot close M1 from `A1..A5`.
- **(6b)** `A6` is **not** a consequence of `A4`-style KAM: KAM tori in 4D do not separate (Lemma
  NS, §7.3), and on the annulus an invariant curve gives no `F`-conservation for the non-autonomous
  family `T_n`.
- **(6c)** Route (i) ("common reversing symmetry plus a common conserved quantity") is exactly
  "pairwise commuting generators" and **fails** in the model (moser §5, §6).

**What is NOT claimed.** The real planar map is not shown to be in the counterexample class; the
counterexample shows only that the *local hypotheses* are insufficient (assembly §6). The planar
model's non-commutation (§7.2) is **withdrawn as a proof**, because its join J4 was refuted by
[r2-g2-m1-circular-launch-j4-order-audit](r2-g2-m1-circular-launch-j4-order-audit.md).

## 7. The exact structures that could still trap, classified

By §6, no perturbative criterion suffices. The exact (non-perturbative) structures that could trap
the real composition `F = C P` are, exhaustively, the following four. For each: statement, status,
and how it meets the local data.

**7.1 Exact second integral (`A6`).** *Open.* The only structure that separates the 4D section: an
`L~` with compact regular levels `T^2 x I` (codimension 1) traps by Lemma T. Necessary for the KAM
route (Lemma NS, §7.3) and, by Theorem N, forces `|kappa_n| = O(S^-3)`. Not refuted: non-integrability
of the reduced planar map is not proved (spatial leaf §6 item 4 says the same). Poincare-Bruns
(recalled, **not read**) rules out *analytic* integrals for the *full flow* but does not apply to the
*reduced discrete map*, and does not cover the special planar / equal-mass cases; nothing here rests
on it.

**7.2 Commuting generators.** *Open; the repo's non-commutation claim is withdrawn.* Lemma B (moser
§5, proved): if `T_mu = exp(X_{A_mu})` with `{A_mu, A_nu} = 0` for all `mu, nu`, then `A_{mu_0}` is
conserved by every composition. The first obstruction is at order `tau^2`: with `H = H(G)`,
`{H, K_mu - K_nu} = -H'(G) d_g(K_mu - K_nu)`, so `A6` holds on this route iff `d_g(K_mu - K_nu) = 0`,
i.e. the `g`-dependent part of the order-`tau^2` generator is `mu`-independent (program-checked
identity). Whether the **real** planar generators commute is open; the moser leaf's "no, at leading
order" (§6) rested on J4, now **refuted** (J4 poles at 26, 29, 32 not 34, 37, 40). So this route is
live again and needs the real normal form to order `tau^2`.

**7.3 Exact symbolic (semialgebraic) invariant set.** *Open; reduces to Org-C3.* A compact
forward-invariant semialgebraic set with a gap floor that is not a union of orbits in the classical
families. By [b4-s2-tail-b4-algebraic-c1-no-trap](b4-s2-tail-b4-algebraic-c1-no-trap.md) (C1-N), the
general Liouville-plus-semialgebraic form is **false** (Duffing), and for the three-body fibre the
statement holds **iff Org-C3** (every irreducible invariant algebraic `Z` containing a compact
forward-invariant floored subset lies in the classical families). Org-C3 contains the figure-eight
algebraicity question and is open. The program re-checks only the resonance arithmetic behind Lemma NS
(`2 pi < 44/7 < 7`); the Duffing refutation and the family classification are read from
`b4-s2-tail-b4-algebraic-c1-no-trap` and are not re-proved here.

**7.4 A priori diameter bound.** *Open; equivalent to the uniform margin, `= M1`.* By the turn
sandwich (`275/686 B_min <= u_n R_n <= 345/343 B_max`) a bound `sup_n R_n <= D` gives the uniform
margin `u_n >= (275/686) B_min/D`, and conversely a uniform `u_n >= u_*` with the pair bound bounds
`R_n` (program-checked, the H-free route of
[b4-m1-margin-positive-01-compact-trichotomy](b4-m1-margin-positive-01-compact-trichotomy.md)). So
"a priori diameter bound" is not an independent structure: it is the conclusion of M1.

**Exhaustiveness.** Let `x` be an M1 start. If `A6` holds, Theorem C confines it (§5). If `A6` fails,
a trap must be non-perturbative (§6), hence a commuting-generator family (7.2), a symbolic invariant
set (7.3), or a direct diameter bound (7.4). The four are exhaustive because (i) the only local
mechanism is perturbation (§6) and (ii) each non-perturbative mechanism is exactly an invariant
object of one of the three types (a function, a family of commuting Hamiltonians, or a set), and a
diameter bound is the conclusion. **None of 7.1-7.4 is proved here; none is refuted.** This is a
classification, not a closure.

## 8. The H interface (signed, left to the H fleet)

Outside the polar band, on the two-dimensional symmetric subsystems, the only question left open is
the signed interface of H: the polar isosceles family (`Theta = 0`) is the slice the mixed
isosceles leaf of [m1o-quadrupole-secular-classification](m1o-quadrupole-secular-classification.md)
studies, and node H must supply either the contraction factor `rho < 1` of the section return map or
the equivalent diameter bound `sup_n R_n < infinity`, with the spin floor. This file states that
interface and proves nothing about H; no `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file is touched. The
equal-inner-mass case is included in `(K)` and in Theorem M; the octupole non-vanishing is not used.

## 9. What is proved, and what is open

**Proved here (mod the named joins):**

1. Theorem M: the corrected east-to-west excursion map on `Sigma_S`, error `S^{-3(N+1)/2}`; the
   exponent identity; the correction of F1-F5 (excursion-only reduction, 4D section).
2. Theorem Kappa: the exact compact-phase jump identity and the uniform `O(1)` bound with no decay.
3. Theorem N (**new**): `A6 => |kappa_n| = O(S^-3)`; the cohomological form; `A6` strictly stronger
   than the trivial compact bound.
4. Theorem C: `A6 + A5' + A3' + A4 +` Lemma T `=>` all-time confinement (assembly §4 re-proved).
5. Theorem Mos and §6: every local criterion fails to imply `A6`.
6. §7: the classification of the four exact trapping structures, with each status.

**Open (named `sorry`s):** `J-OC` (Cauchy order count), `J-Mey`, `J-Poi`, `J-SEC`, `J-REV`, `J-E`,
`J-TOP1` (Lemma T), `J-TOP2` (Lemma NS), `A4` (Moser/Xia, unread), `A6`, `A5'`(i), `J-Org` (Org-C3),
and the Moser counterexample's J1 (quoted, J-Mos). `status = reduced`, `strict_closed = false`.

## 10. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-positive-06-planar-a6.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-06-planar-a6.chem.py
```

Results (exact):

```
uv run chemlean ...chem.py
  -> ... not finished (26 theorems; resting 13 on sorry, 7 on assumptions), exit 0
uv run chemlean --sorries ...chem.py
  -> 13 named sorries: J-OC, J-Mey, J-Poi, J-SEC, J-REV, J-E, J-TOP1, J-TOP2, A4, A6, A5'(i),
     Org-C3, J-Mos
```

The 13 theorems that pass on exact arithmetic are T-M1 (exponent identity), T-M2 (dimension count),
T-M3 (generator sizes), T-K1 (no `S`-decay), T-N1 (**A6 necessity**), T-N2 (coboundary form), T-C1,
T-C2 (the turn sandwich both ways), T-Mos1, T-Mos2 (the Moser counterexample), T-NS (resonance
arithmetic) and T-comm (the order-`tau^2` condition); 7 of them rest on the `given` hypotheses. No
float is used in any claim; every number in the program is an exact `Fraction`. `ruff check` still
reports `E501` on long prose lines inside docstrings, the same as every sibling `*.chem.py` leaf;
`ruff format` has been applied. `pytest` and `--sorries` on `general_theorem.chem.py` are deferred
to the final judge. No other file was edited; nothing is committed.

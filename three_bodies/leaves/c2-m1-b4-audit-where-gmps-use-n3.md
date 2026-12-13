# c2-m1-b4: where GMPS use N3 != 0

**Status: reduced.** The audit is done, and the equal-mass theorem is not proved. This second
pass finds what has to break the ring of zero rotation, and how large it is. It also shows that
every candidate lies below the error floors that GMPS print. Program:
`c2-m1-b4-audit-where-gmps-use-n3.chem.py` (31 theorems; 19 pass outright, 12 `sorry`s, named
in section 10). No float runs. Every number is exact algebra on a printed formula or on the
leading term of a frozen model.

## 0. Sources, read status, joins by reading

| Source | Status |
| --- | --- |
| GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. Sections 1 to 4, 6.1, 9.1, 9.2, Appendix C. | **read** (PDF text). In this pass I re-read Prop 4.2, Thm 4.3 with (36) to (41), Remark 4.4, Thm 4.5 to Thm 4.7 and the end of 9.1, (160) and (161). |
| GMPS section 8 (8.1, the start of 8.3, Lemmas 8.14 to 8.16) | read. The proofs of 8.2, 8.3 and 8.5 were only skimmed. |
| GMPS sections 5, 7, 10, 11, 12 and Appendices A, B | **not read.** I have their statements and a text search for `N3`, `bad` and `m0 != m1`. |
| Leaves c2-m1-b2 and c2-m1-b3 (this tree) | read: their heads and statements. They agree with section 7 here (`Theta^(3/2)` for `L^[2]`; powers `lambda^(3/2)`, `lambda^(1/2)` for `m = 2, 0`). Nothing here rests on them. |
| GMS16, arXiv:1207.6531; GSMS17, arXiv:1506.04551 | **quoted only.** Nothing rests on them. |
| Heggie and Rasio 1996: no quadrupole secular change in a coplanar parabolic encounter | **recalled, not read.** Section 7.4 computes the fact itself. |

Hand joins (no program checks them):

1. The printed formulas of Prop 4.2, (40), (41), (45) to (48), (161), (167) and (168), as typed
   into the program.
2. Symmetry `R` of the equal-mass Hamiltonian (section 4).
3. The channel phases `sigma_j` and the signs in section 4.
4. Lemma 8.14 gives a bound for each harmonic, and Lemma 8.16 sums them.
5. The printed bound `|d^i d^j R1| <= C Theta^((-1+3i+3j)/2)` says "for i, j >= 1". I read it
   as `i + j >= 1`.
6. **The frozen model** (section 7). The outer body moves on Barker's parabola. The inner binary
   is a Kepler ellipse. The potential is the Legendre series. Kepler's `x + iy = e^{iE} - e + O(e^2)`
   is used. Contour shift and saddle-with-pole leading term. Above all, the step from this model
   to the Melnikov potential (32) of GMPS is not shown. It is checked only on the two printed
   `Theta`-exponents of `L^[1]`, which it reproduces exactly.
7. The inner-averaged planar quadrupole has the form `R^-3 (|z|^2 + c Re(e^{-2i phi} z^2))` with
   `c = 5`. This comes from `<r^2 P2> = a^2 [ (1/4)(1 + 3e^2/2) + (15/8) e^2 cos 2(w - phi) ]`.
   It is recalled, not derived.
8. The pendulum normal form at the ring (section 8). The normalisation of `d psi ^ dI` changes
   only constants.

## 1. Short answer

1. **`m0 != m1` is not used in the twist `T`, the frequencies `omega_j`, the separation (48), or
   the existence of two channels.** All of these contain only `N2 > 0`. This is checked exactly.
2. **`N3` enters in exactly two places:** the constant term of `L^[1]` and the linear term of
   `L^[0]`. Through them it does three things. (a) It fixes the channel phase near the fixed
   points, so (161) can be evaluated at `sigma = j pi`. (b) It moves the two elliptic centres to
   `15 xi_bad`. (c) It creates the excluded ball around `xi_bad`.
3. **Channel (2), first order in `e`, is already in GMPS.** It is the `eta0` slope of `L^[1]`,
   and it drives (48). A fixed `e0 > 0` is outside Thm 4.3 and is not needed.
4. **At `N3 = 0` the two elliptic points become a ring.** Each scattering map is, to the order
   GMPS compute, a rotation about `0`. The rotation includes a term `-+ b/|z|`. The ring of zero
   rotation of channel 1 has radius
   `r* = b/(kappa A1) = (2/sqrt(pi)) L0^(1/2) Theta^(9/2) e^{-a}`.
5. **New: two concentric rotations give no isolating block** (section 7.1). Something that
   depends on `arg z` must break the ring. That term is necessary.
6. **New: the sizes of every ring breaker, relative to the ring term `b r*`** (section 7). This
   corrects the first pass, which had these sizes the wrong way round.
   * the `conj(z)` slope of `L^[1]` (Hansen `m = 0`, a pole of order 2): `eps_beta = 1/(6 lambda) ~ Theta^-3`.
     This is the leading first-order term.
   * the second-order power-law anisotropy (`kappa^2`): also `~ Theta^-3`. It is nonzero in the
     frozen model (`(5/3) pi i c0^2 c`).
   * the hexadecapole: `Theta^-4`. Channel (1), the second harmonic `L^[2](0) ~ Theta^(3/2) e^{-2a}`:
     only `Theta^(-9/2)`.
   So channel (1) of the task text is **not** the ring breaker. The breaker is a channel-odd
   ellipticity of relative size `Theta^-3`.
7. **New: none of these terms can be read off from GMPS.** The first-harmonic gradient error of
   (41) is above the `conj(z)` slope by `Theta^(1/2) log^2 Theta` (F9). The power-law error of
   (40) is `O(Theta^-6)`, the same order as the `kappa^2` term (F10). The equal-mass theorem needs
   a **second-order** splitting estimate that GMPS do not give.
8. Because `kappa lambda = pi nu^2 L0` holds exactly, the two `Theta^-3` parts scale
   differently. If the `L0` powers inside them are as stated, their sum vanishes for at most one
   value of `nu^2 L0` (section 7.5).
9. With the ring broken, `S^1` has islands of width `2 r* sqrt(eps) ~ r* Theta^(-3/2)`. `S^2`
   moves them along the ring by `2 omega r* ~ r* Theta^-3`, a small fraction of their size. This
   is the analogue of the GMPS displacement. Here the displacement is **smaller** than the torus;
   in GMPS it is larger.
10. GMPS already cover `(m, m, m2)` with `m2 != m`, by relabelling. For M1 the inner pair is
    fixed, so equal inner masses remain a real gap.

## 2. The audit, step by step

Notation: `a = nu~ Theta~^3/(3 L0^3)`, `kappa = nu~ pi L0^4 Theta~^-3`, `z = (eta0, xi0)`, `b` the slope
of `L^[1]` in `eta0` (the `N2` term).

| # | Step in GMPS | Uses N3 != 0? | Holds at N3 = 0 with channel (2)? |
| --- | --- | --- | --- |
| 1 | Prop 4.2, `L^[0]`: `(N2/8)(1 + 3 eta xi/L0 - ...)` and the `-N3 (15/64)... (eta0 + xi0)` term | the second term | **Yes.** The formulas are valid for all masses (Lemma C.2 never divides by `N3`). The linear term is absent. By section 4, `L^[0]` is even. |
| 2 | Prop 4.2, `L^[1]` | the constant term | **Yes as a formula.** The error `R1 = O(Theta^-1, |eta0|, |eta0|^2 Theta^(5/2))` is **not** good enough (F3). |
| 3 | `xi_bad = N3 L0^(5/2) Theta^-2/(24 sqrt2 N2)` | entirely | At `N3 = 0` it is `0`. The excluded ball `D_{rho Theta^-2}(xi_bad)` is centred at the origin: `D~` is an annulus. Program: the formula equals `A/B`. |
| 4 | Theorem 4.3 (difference of manifolds) | no | **Yes**, on its own domain. But its error in `M_Lambda` is `e^{-a} Theta^(-5/2) ln^2 Theta`, first order (F1). |
| 5 | Thm 4.5, domain `D~`, claim `L^[-1] >~ Theta^(-1/2)` on `D~` | yes | **Fails** for `|z| < Theta^-2` (F2). Replaced by the parity argument of section 4. |
| 6 | (156): `gamma_j = omega u + (j-1) pi + O(Theta^(-1/2))` by dividing by `-2 L^[-1]` | yes (phase) | **Fails** (F4). The phase of `L^[1]` is `arg(eta0)`. |
| 7 | (45): `S^j = z - i kappa[A1 eta0 + 2 A2 eta0^2 xi0 + A3 Theta^-2] + R^j` | `A3` only | `A1`, `A2` do not contain `N3`. `A3 = 0`. The exponentially small term is hidden in `R^j`; at `N3 = 0` it is not smooth (F8). |
| 8 | (47) fixed points `eta0^j = 5 N3 L0^(5/2)/(8 sqrt2 N2) Theta^-2` | linear in `N3` | **They do not exist** as isolated points. Program: `-A3/A1` equals the printed value; ratio to `xi_bad` is 15. |
| 9 | (48) separation `4/sqrt(pi) L0^(1/2) Theta^(9/2) e^{-a}` | **no** (exponent 0, program) | Holds as the diameter of the ring, `2 r*`. |
| 10 | Prop 4.6: `mu_j = e^{i omega_j}`, `omega_j = kappa A1`, `T = -4 i nu~ pi L0^4 A2 != 0`, `P2 = O(Theta^-5)`, `P3` | no for `mu_j`, `T` | `mu_j`, `T`, `T != 0`: **yes** (`N2` only). The expansion about `z0^j` and the bound on `P2`: **fail** (F8). |
| 11 | Thm 4.7 (1) normal form, (2) block `R`, (3) hyperbolicity; Lemmas 9.1 to 9.6 | only through the centres | The KAM step needs an analytic elliptic point. **Not available.** See section 6. |
| 12 | Section 9.1, `Eα`, `Eβ`, the implicit function step for (48) | no | **Yes.** It uses `d_eta0 M_alpha = -(3i/8) nu~ pi L0^3 Theta~^-3 N2` and `E_alpha ~ N2`. |
| 13 | Section 6 (return map, `Psi = Psi_{1,2} o Psi_{1,1}^{M-1} o Psi_{2,1}`), 12 (shift) | no | Black boxes on 4.5 and 4.7. Not read past 6.1. |
| 14 | Thm 1.3 from 1.4; the symbols in `N` | no | Same as 13. |
| 15 | Appendix C, `C^{n,m}_q = O(e^{|m-q|})`, the integrals `N(q,m,n)` | octupole `V2` only | **Yes.** All pieces of `L^[1]` for equal masses are `O(|z|)`, by the selection rule `m - q` odd. |

## 3. What the program checks (exact)

In units of `nu~` and `e^{-a}`, as monomials in `N2, N3, L0, pi, Theta, sqrt2`:

* `A/B = xi_bad`, with `A`, `B` the two coefficients of `L^[1]`. Equals the printed `xi_bad`.
* `-A3/A1 Theta^-2` equals the printed (47). The ratio of the fixed point to `xi_bad` is exactly 15.
  So the excluded ball misses the fixed points only if `14 |xi_bad| > rho Theta^-2`. The constant `rho` of
  Thm 4.5 depends on `N3/N2`. It is not uniform as `m0 -> m1`.
* `2 b/(kappa A1) = (4/sqrt(pi)) L0^(1/2) Theta^(9/2)`: equals (48), exponent of `N3` is 0. The fixed
  points themselves have `N3` to the power 1.
* **Discrepancy in the paper.** Eq. (168) prints `6/sqrt(pi)`. Eq. (48) prints `4/sqrt(pi)` and the
  computation from the printed `E_alpha` and `d_eta0 M_alpha` gives 4. Only the order enters later, so
  nothing in the argument changes. Reported, not resolved with the authors.
* `N3/N2 = m2^2 M^2 (m1 - m0)/(m0^2 m1^2)` and the multipole weights
  `w_n = m0 (-s0)^n + m1 s1^n`: `w_1 = 0`, `w_3 = m0 m1 (m0 - m1)/M^2`; for `m0 = m1` every odd `w_n`
  (`n <= 15`) is zero and every even one is not. Checked on a rational grid. The general-`n` statement is
  textbook (parity of `P_n`), not proved here.
* The centre-offset to ring-radius ratio:
  `|z_N|/r* = (5 sqrt(pi)/(16 sqrt2)) L0^2 (N3/N2) Theta^(-13/2) e^{a}`.
  The GMPS picture needs this `>> 1`. For fixed masses it is true for `Theta` large. It is false at `N3 = 0`.
* Ring twist: with `phi(I) = -kappa(A1 + 2 A2 I) + b I^(-1/2)` (channel 1), on the ring
  `phi'(I*) = -(3 N2 kappa/16)[-3/L0^2 + 1/(L0 I*)] < 0` for `I* < L0/3`. Strong, nonzero twist.

## 4. Equal masses: what is true (hand proofs)

**Lemma P (parity).** Let `m0 = m1`. Then `R: (lambda, eta, xi) -> (lambda + pi, -eta, -xi)` (the other
variables fixed) is a symplectic involution commuting with the flow of `K~`.

*Proof.* For `m0 = m1`, `sigma~0 = sigma~1`, so the potential (7) is
`nu~/r~ [ m0 (1/|1 + s x| + 1/|1 - s x|) - 2 m0 ]`, `x = (rho~/r~) e^{i(theta - alpha)}`: even in `x`.
Shifting `theta` by `pi` is `g -> g + pi`, so `phi -> phi + pi`, `rho~` and `v` do not change at fixed
`ell`. In Poincare variables `eta/xi = e^{2 i phi}` is unchanged, `ell = lambda - phi` is unchanged
(so `lambda -> lambda + pi`), `eta xi` is unchanged, and `e^{i(v + phi)} -> -e^{i(v + phi)}`. The Kepler
part and `(Theta - L + eta xi)^2/(2 r~^2)` do not move. `d lambda ^ dL + i d eta ^ d xi` is preserved. []

*Consequences.* (i) `R` maps `P_{z0}` to `P_{-z0}` and the manifolds `W^{u,s}` to each other. (ii) From the
integral (32): `L(sigma + pi, -z0) = L(sigma, z0)`. So the Fourier coefficient `L^[q]` is odd in `z0` for
odd `q` and even for even `q`. At equal masses `L^[1](0) = 0`, and
`L^[1] = -b eta0 (1 + O(Theta^(-1/2)))` on the real slice, with `b = nu~ e^{-a}(3 N2/4) sqrt(pi) L0^(7/2) Theta^(3/2)`.
This is also visible in Appendix C: `C^{n,m}_q = O(e^{|m-q|})` and `m - q` is odd for `q = 1` when `n` is
even. (iii) Each scattering map is odd: `S^j(-z) = -S^j(z)`.

The parametrisations (30) are unique under their asymptotic conditions, so `R` carries them to
themselves. I take this as a join (sorry 1).

**First-harmonic error.** `M_Lambda + d_sigma L` is bounded by `e^{-a} Theta^(-5/2) ln^2 Theta` and has
gradient in `z0` bounded by `e^{-a} Theta^(-1) ln^2 Theta` (the bound (41), `i + j = 1`). Its first harmonic
in `gamma` is odd in `z0`. So it is at most `C Theta^(-1) ln^2 Theta e^{-a} |z|`, which is smaller than
`b |z|` by `Theta^(-5/2) ln^2 Theta`. (Join: sorry 2.)

**Channels.** On the real slice `L = L^[0] - 2 b |z| cos(psi + sigma)` (`psi = arg eta0`). The zeros of
`d_sigma L` are `sigma_j = -psi + (j-1) pi`, `j = 1, 2`. So there are two channels, but their phases rotate
with `psi`. (GMPS print `sigma = omega u - gamma + O(Theta^(-1/2))`; that needs `arg L^[1]` small.)

**Scattering maps near the origin.** (161) gives `S^j_eta = eta0 [ 1 - i kappa(A1 + 2 A2 |z|^2) + i (-1)^(j-1) b/|z| ] + O(Theta^-6)`.
That is a rotation by `-kappa(A1 + 2 A2 I) + (-1)^(j-1) b/sqrt(I)`, `I = |z|^2`. Each map preserves `I` to
this order. It is the time-one map of `H0 - (-1)^(j-1) 2 b sqrt(I)`.

* Channel 1: the two terms oppose. The rotation is zero on the ring `|z| = r*`, `r* = b/(kappa A1)`. Near
  it the rotation is `-kappa A1 ( 1 - r*/|z| )`: strong twist (program).
* Channel 2: the rotation is `-2 kappa A1` at `r*` and never zero.
* `2 r*` is exactly the separation (48). In GMPS (`N3 != 0`) the same `b` appears as a constant
  translation `+-b`, and the two fixed points are `z_N -+ r*`. At `N3 = 0` the translation rotates with
  `arg z`, and the points `z_N -+ r*` become the ring.

## 5. Where the printed inequalities fail at N3 = 0 (exact)

* **F1 (error floor).** Thm 4.3 controls `M_Lambda` only to `e^{-a} Theta^(-5/2) ln^2 Theta`. At the ring
  `|z| = r*`: `b r* = (3 N2/2) L0^4 Theta^6 e^{-a} (in units e^{-a}) `, so the ratio of main term to
  error is `~ Theta^(17/2) e^{-a}/ln^2 Theta << 1`. Without parity the ring is below the printed error.
  With parity (section 4) it is not.
* **F2 (lower bound).** `|L^[1]| >~ Theta^(-1/2)` on `D~` is false for `|z| <= Theta^-2`: there
  `|L^[1]| = b|z| <= Theta^(-1/2) e^{-a}`.
* **F3 (R1).** `R1 = O(Theta^-1)` has a constant term, larger than `b|z|` for `|z| < Theta^(-5/2)`. At
  equal masses `R1(0) = 0` by parity, and `|R1| <= C Theta |z|` from the first-derivative bound
  (join 5 of section 0).
* **F4 (phase, (156)).** `L^[1] = A - B eta0 = -B(eta0 - xi_bad)` even for `N3 != 0`. At distance
  `rho Theta^-2` from `xi_bad` its argument is any angle, not `O(Theta^(-1/2))`. This does not hurt GMPS,
  who use only a ball of radius `Theta^(11/2) e^{-a}` around `z0^j`, where `arg L^[1]` is near `pi`. It
  does hurt at `N3 = 0`, where the phase rotates everywhere. The derivative bound (157), `Theta^(-1/2-2(i+k))`, is false for the same reason (`|d arg eta0| ~ 1/|z|`).
* **F5 (higher harmonics).** Channel (1) needs the harmonic `l = 2` of the remainder at size `e^{-2a}`.
  Lemma 8.16 states the sum at size `e^{-a}`. Lemma 8.14 has the per-harmonic bound, so this is a
  re-statement (sorry 3), plus an asymptotic formula for `L^[2]` that is not in the paper (sorry 4).
* **F6 (fixed eccentricity).** `e0` of order one violates `|eta0| Theta^(3/2) <= rho*` (Lemma 8.9, Thm 8.10).
  Not needed (sorry 8 is there only to say so).
* **F7 (R^j order).** Thm 4.5 prints `R^j = O(Theta^-5)`; the `N3` term in (45) is `kappa A3 Theta^-2 = O(Theta^-5)`.
  Same order. (47) needs the true remainder near `z0^j` to be `o(Theta^-5)`; (161) gives `O(Theta^-6)`, which is
  enough, but the printed Thm 4.5 bound is not. At `N3 = 0` parity gives `R^j(0) = 0`.
* **F8 (Taylor coefficients).** The term `t(z) = (+-) i b z/|z|` is homogeneous of degree 0:
  `|D^k t| ~ b |z|^(1-k)`. At `|z| = r*` the quadratic coefficient is `~ b/r* = kappa A1 ~ Theta^-3`.
  Prop 4.6 prints `b2_ij = O(Theta^-5)`. So that bound fails by `Theta^2`. Taylor expansion is only usable on a
  ball of radius `<< r*`.

## 6. Correction to the first pass

The first pass of this leaf (old section 6) gave the angular terms as "(a) `m = 0` part of
`L^[1]`, relative `Theta^(-9/2)`; (b) second harmonic `Theta^(7/2) e^{-2a}`, ratio `Theta^(-5/2)`".
Both sizes were wrong. (b) used the printed **upper bound** of Prop 4.2 for `L^>=`. That bound
is `Theta^2` too large: the pole-order rule gives `Theta^(3/2) e^{-2a}`, as leaf b2 also finds.
(a) is `Theta^-3`, not `Theta^(-9/2)`, because its pole has order 2 against 4 (section 7.3). The
first pass also said that transversality needs both a channel-even and a channel-odd angular
term. One nonzero angular term in `L*_1` is enough (section 8).

## 7. What breaks the ring, and at what size (new)

### 7.1 Necessity

Suppose `S^1` and `S^2` both preserve `I = |z|^2`. Then so does every composition, and every
orbit of `(S^1)^M o S^2` lies on a circle. Theorem 4.7 (2) and (3) need a rectangle `R`, with
`D S` hyperbolic on it, that the map stretches across itself. An `I`-preserving map has `I` as
an invariant, so it has an eigenvalue 1 along the gradient of `I`, and `D S` is not hyperbolic
with eigenvalue at least `kappa^-1`. So the block cannot exist. To the order of (161), both
maps at `N3 = 0` preserve `I` (section 4). The block must therefore come from a term that
depends on `psi = arg z`.

### 7.2 Where an angular term can come from

The parity lemma makes `L^[1]` odd in `z`, so `L^[1] = alpha z + beta conj(z) + O(|z|^3)` on the
real slice. On channel `j`, the reduced Poincare function is
`L*_j(z) = L^[0](z) -+ 2 |L^[1](z)| + 2 Re(L^[2](z) e^{2 i sigma_j}) + ...`, and
`|L^[1]| = |alpha| |z| |1 + (beta/alpha) e^{-2 i psi}|`. Bring the elliptic linear part of the
power-law map to a circle by a linear symplectic change. Its anisotropy `t` then moves into the
channel-odd term. So there are four sources, each a coefficient of `e^{2 i psi}`:

| source | channel | relative to `b r*` |
| --- | --- | --- |
| `beta/alpha` (quadrupole, Hansen `m = 0`) | odd | `1/(6 lambda) ~ Theta^-3` |
| `t` at second order (`kappa^2`, quadrupole) | odd | `~ kappa ~ Theta^-3` |
| `t` at first order, hexadecapole | odd | `~ Theta^-4` |
| `L^[2](0)` (channel (1)) | even | `~ Theta^(-9/2)` |

Terms of degree 4 in `z` are smaller by `r*^2`, which is exponentially small.

### 7.3 The frozen model and the pole-order rule

Use Barker: `R = (Theta^2/2)(1+s^2)`, `e^{-i phi} = (1-is)/(1+is)`, `t = (Theta^3/2)(s + s^3/3)`.
For the multipole of degree `l`, the outer harmonic `e^{-i m phi}` and the frequency `q`, the
integrand is `2^l Theta^(1-2l) (1-is)^(m-l) (1+is)^(-m-l) e^{i q lambda (s + s^3/3)/2}`. The
phase is exactly `-1/3 - w^2/2 + i w^3/6` at `s = i + w`. The pole at the saddle has order
`k = l + m`. The leading term is

`2^m i^-k J_k Theta^(1-2l) (q lambda)^((k-1)/2) e^{-q lambda/3}`, with `J_k = int_{R - i0} e^{-u^2/2} u^-k du`.

Exact values: `J_0 = sqrt(2pi)`, `J_2 = -sqrt(2pi)`, `J_4 = sqrt(2pi)/3`, `J_6 = -sqrt(2pi)/15`.
They come from `k - 1` integrations by parts, Hermite polynomials and Gaussian moments, and
all are nonzero. The `Theta`-exponent `(1-2l) + 3(k-1)/2` gives `-1/2` for the octupole with
`m = 1`, and `3/2` for the quadrupole with `m = 2`. **These are exactly the printed exponents of
the `N3` term and the `eta0` slope of `L^[1]`.** That is the only check of the dictionary.

The Hansen coefficients to first order in `e` are exact Laurent algebra in `x = e^{il}`:
`X_1^{2,0} = -e` and `X_1^{2,2} = -3e`. With the Legendre weights `1/4` (`m = 0`) and `3/8`
(`m = 2`):

`eps_beta = [(1/4)(-1) i^-2 J_2 lambda^(1/2)] / [(3/8)(-3) 2^2 i^-4 J_4 lambda^(3/2)] = 1/(6 lambda)`.

The two slopes multiply `e^{-i w}` and `e^{+i w}` respectively, so they cannot mix. With
`lambda = 3a ~ Theta^3`, the `conj(z)` slope is `Theta^(-3/2) e^{-a}`.

### 7.4 The power-law anisotropy

First order. The weight is `R^-(l+1) dt ~ (1 + cos phi)^(l-1) d phi`. Exactly,
`int (1+cos phi) e^{2i phi} = 0`, so the planar quadrupole has no `conj(z)` term at first order.
For the hexadecapole, `int (1+cos phi)^3 e^{2i phi} = 3 pi/2`, which is not zero.

Second order. Take `dz/dt = i c0 w(t)(z + c e^{2i phi} conj z)`. Its `conj z` coefficient at
order 2 is
`D2 = c0^2 c int int_{t1<t2} w1 w2 (e^{2i phi2} - e^{2i phi1}) = c0^2 c (2 I - W_tot I0)`, where
`I = int w (phi + pi + sin phi) e^{2i phi} d phi = 5 pi i/6` and `I0 = 0` (both exact). So `D2 != 0`.
The invariant ellipse of `R_theta(1 + D2-part)` has eccentricity `|D2|/theta ~ kappa ~ Theta^-3`.
This is a model term. Mixed second-order terms, the power-law part times the first harmonic,
are of the same order and were not computed.

### 7.5 The two `Theta^-3` parts scale differently

`kappa = nu pi L0^4 Theta^-3` and `lambda = nu Theta^3/L0^3` give `kappa lambda = pi nu^2 L0`
exactly. The ring modulation is
`eps = Theta^-3 L0^3 (p/nu + q nu L0)(1 + o(1))`. Here `p = 1/6` in frozen units comes from
`beta`, and `q` collects every term of order `kappa`. If `p` and `q` carry no other `L0`
dependence (not shown), then `eps = 0` for at most one value of `nu^2 L0`. Since `p != 0`, one
can choose `L0` in `[1/2, 2]` away from that value. This is a reduction, not a proof (sorry
`the_relative_ellipticity_at_order_theta_minus_three_is_nonzero`).

### 7.6 The failing inequalities (exact exponents)

* **F9.** (41) with `i + j = 1` bounds the first harmonic of `M_Lambda + d_sigma L` per unit `|z|`
  by `Theta^-1 log^2 Theta e^{-a}`. The `beta` slope is `Theta^(-3/2) e^{-a}`, so it is
  **below the floor by `Theta^(1/2) log^2 Theta`**. Prop 4.2 also hides it in `R1 = O(|eta0|)`.
* **F10.** (40) bounds every `z`-derivative of the power-law error by `C Theta^-6`. The
  `kappa^2` anisotropy is `Theta^-6`, **the same order**, so it is not resolved. (161) carries
  the same `O(Theta^-6)`. GMPS themselves note that (48) "cannot use (161)" and subtract the two
  channels instead. That trick removes the common part `F`, but the ring sits in a single channel.
* **F11.** The islands of section 8 have Hamiltonian depth `b r* eps ~ Theta^3 e^{-2a}`. The
  error of (41) at `|z| = r*` is `Theta^(7/2) log^2 Theta e^{-2a}`: too large by the same factor
  as in F9.

So the statement to prove is this. **A second-order version of Thm 4.3 for `m0 = m1`, with the
linear-in-`z` first harmonic known to `o(Theta^(-3/2)) e^{-a}` and the power-law linear part known
to `o(Theta^-6)`.** Nothing less determines the ring.

## 8. The island picture (exact sizes, dynamics not shown)

On the ring, `S^1` is close to the time-one map of
`H_1 = omega I - 2 b sqrt(I)(1 + eps cos 2(psi - psi0))`, where `omega = kappa A1 = b/r*`. This
is a 1:1 resonance, so the angular term does not average out. The ring breaks into 2 elliptic
and 2 hyperbolic fixed points. They come in `+-` pairs because `S^1` is odd. The pendulum has
`H'' = (b/2) r*^-3`, depth `A = 2 b r* eps`, separatrix half-width `dI = 2 sqrt(A/H'') = 4 r*^2 sqrt(eps)`,
and so `dr = 2 r* sqrt(eps) ~ r* Theta^(-3/2)` (exact, checked). `S^2` is close to `S^1` followed
by the rotation through `2 omega`. It moves an island by `2 omega r* ~ r* Theta^-3` along the
ring. A libration curve `T*` of `S^1` and its image `S^2(T*)` then cross near the two radial
extremes of `T*`. They cross transversally when these extremes are nondegenerate. This gives
the form of Theorem 4.7 (1): `S^1` is integrable in libration action-angle coordinates, and
`d_phi S^2_J != 0`. The block of Theorem 4.7 (2) and (3) near an island is the open sorry
`a_block_near_the_ring_...`.

## 9. Corrected hypothesis list for an equal-mass version of Thms 1.3 and 1.4

Setting: `m0 = m1 = m > 0`, `m2 > 0` arbitrary (`m2 = m` included), `L0` in `[1/2, 2]`, `Theta` large.

* **H1.** Prop 4.2 and Thm 4.3 as printed. No change.
* **H2.** Lemma P (parity) and the oddness of the manifold parametrisations. [sorry 1]
* **H3.** The first-harmonic error is linear in `z`. [sorry 2]
* **H4.** Each harmonic of the remainder has its own exponential bound. [sorry 3]
* **H5.** On an annulus, the scattering maps are `S^j = F + (-1)^(j-1) i b z/|z|`. [sorry]
* **H6a.** The `conj(z)` slope of `L^[1]` of (32) has the frozen leading term `alpha/(6 lambda)`. [sorry]
* **H6b.** A second-order splitting estimate, with the precision stated at the end of 7.6. [sorry]
* **H6c.** `eps(nu, L0)`, the `Theta^-3` ring modulation, is not identically zero in `L0`. [sorry]
* **H6d.** The resonant normal form of `S^1` at the ring, with remainder `<< b r* |eps|`. [sorry]
* **H7.** An isolating block near one island, for `(S^1)^M o S^2`. [sorry]
* **H8** (not needed). An asymptotic formula for `L^[2]`. Relative size `Theta^(-9/2)`. [sorry]
* **H9** (not needed). Thm 4.3 for a fixed `e0`. [sorry]

Theorem 1.4' then has the conclusion of 1.4 with `M = M(kappa~)`, and 1.3' follows from it as
in GMPS. Under these hypotheses the twist `T` and the frequencies are unchanged. The domain
`D~` becomes an annulus around the ring.

## 10. Reading for the project, and the run

For M1, the GMPS orbits do not by themselves give an unbounded-margin-loss orbit for equal inner
masses. The ring argument would give one if H6a to H7 hold. Its bottleneck is H6b, a
second-order estimate of the splitting, which is a new piece of analysis and not a citation.
Nothing here changes a claim in `LEAF_B.md`. The final audit theorem is conditional.

`--sorries` lists 12: the symmetry; the first-harmonic error; per-harmonic bounds; the
second-harmonic formula; the annulus maps; H6a; H6b; H6c; H6d; the isolating block; fixed
eccentricity; and (through them) the audit theorem.

```sh
uv run chemlean three_bodies/leaves/c2-m1-b4-audit-where-gmps-use-n3.chem.py
uv run chemlean --sorries three_bodies/leaves/c2-m1-b4-audit-where-gmps-use-n3.chem.py
```

`--sorries` on `general_theorem.chem.py` was not run. That file did not change.

# h4-k4-cnew-exact-poincare-skew-map

Leaf of core k4-cnew, of node H4. Kind: **new-math** (second route, independent of the flow normal
form). Program: [h4-k4-cnew-exact-poincare-skew-map.chem.py](h4-k4-cnew-exact-poincare-skew-map.chem.py).
`uv run chemlean` on it: **ok (16 theorems; resting 6 on assumptions)**; `--sorries` lists nothing.
The 6 "on assumptions" are the `given` hypotheses of the algebra (frame orthonormality, bounded
eccentricity), not gaps.

## Verdict

**proved-conditional.** The structural core is shown:

- **A.** transversality gives a C^k first-return map `P_p` on `Sigma`, with the return time as an
  implicit-function root (section 2);
- **B.** `P_p` preserves the restricted form `omega|_Sigma` (Poincaré–Cartan, section 3), and
  `omega|_Sigma` is nondegenerate;
- **C.** the inner Kepler flow `U_s` is an exact `R/Z` circle action that preserves `Sigma` (section 4);
- **D.** the skew slow/fast split `P_p = (lambda + omega_p + fast, t + fast, Z_p + fast)`, with the
  fast part the unique zero-mean oscillatory remainder (section 5);
- **E.** the homological operator that removes the fast part is the inner-action primitive `d_lambda`,
  whose spectrum is the integers, gap `1`; the return-rotation operator `e^{2 pi i k omega} - 1` is
  *not* used, so there is no small divisor (section 6);
- **F.** the `xi`-weighted sizes in the exterior chart (section 7);
- **G.** the periapsis/opposition patch that keeps the anomaly chart regular (section 8).

The conditional parts are exactly the named steps of section 9: **S-red** (Marsden–Weinstein),
**S-trans** (transversality `d theta/dt != 0`), **S-fast** (the map remainder is `O(p^N)` in `C^k`),
**S-couple** (`U_s` preserves the full `Sigma` only up to the fast remainder), **J-xi** (the
exterior-chart weights of note 185), **J-cyl** (the section is the outer periapsis/opposition), and
the read joins to note 183's rows. None is shown here. Under the strict rule the leaf is **not closed**.

## 0. Where this leaf sits, and the two strategies

The core k4-cnew moves H3 and H4 to the barrier `C_new` after the physical-`C` refutation
([r3-k4-cnew-definition](r3-k4-cnew-definition.md), [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md)).
The peer route builds `C_new` from the **continuous-flow normal form** of note 183 (1): a composition
of time-one maps `exp(X_{G_j})`, whose generators are zero-mean primitives along the inner Kepler flow,
with a Lie remainder. Its analytic cost is the remainder estimate and the `D0` derivative loss of
[r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 8.

This leaf builds the object differently. **Section-only Poincaré normalisation:** construct the exact
first-return map `P_p` on the fixed-energy, fixed-`L`, rotation-quotient section `Sigma = {theta = 0}`
and normalise *that map* directly. The fast (`lambda`-)dependence is removed by the exact periodic
inner Kepler circle action, whose homological operator is `d_lambda` (integer spectrum); the large
return rotation `omega_p` is only the rotation number of the slow map and is never inverted. So the
strategy has no `e^{i k omega} - 1` small divisor and no `D0 R` derivative loss. It produces a section
barrier `C_P` with direct `C^k` estimates. `C_P` may be identified with `C*` a posteriori by
uniqueness, but the H3/H4 proof does not need that identification.

## 1. Setting and coordinates

Use the units, masses and coordinates of [note 183](../notes/183-b-polar-torque.md) sections 1–2. The
total angular momentum is `L = s + rho h`, conserved, with `s = q x u` the inner angular momentum and
`h = Y x V` the outer one; `rho = gamma/(K nu)`, `K = 1 + gamma`. The total Hamiltonian is
`H = E_0 + rho B - Psi`, where `E_0 = |u|^2/2 - 1/|q|` is the inner Kepler Hamiltonian, `B` the outer
Kepler energy, and `Psi` the Newton potential of the third body on the pair. The inner Kepler flow is
`U_s`, the flow of `E_0`, acting trivially on the outer variables `(Y, V)`.

Frame (note 183 section 2): `k = s/|s|`, `m = h/H`, `c = k.m`, `l = sqrt(1 - c^2)`,
`f = (k - c m)/l`, `g = m x f`, `i = (m - c k)/l`. Outer apsidal data `A = X f + Y_1 g`,
`N = x f + y g` with `x = cos theta`, `y = sin theta`; `theta` is the angle of the outer position
direction `N` in the frame. The section is `theta = 0 (mod 2 pi)`.

**Program (section D).** With `k = (1,0,0)`, `m = (c,l,0)`, `l^2 = 1-c^2`: `f = (l,-c,0)`,
`g = (0,0,-1)`, `i = (0,1,0)`; `f.i = -c`, `f.k = l`, `g.k = g.i = i.k = 0`; `k x i = -g`,
`k x g = i`, `i x g = -k`; and `N.i = -c x`, `N.g = y`, `N.k = l x`. So the frame and `theta` are
functions of `k` and `m` only. This is the algebra behind section 4.

## 2. The section, the reduction, and the return map

Let `M` be the (reduced) phase space and `omega` its symplectic form. Fix the regular values `E` of
`H` and `L_0` of the momentum map `J` (the total angular momentum), and let `R_psi` be the rotation
about the axis `L_0`.

**Definition.** `Sigma := {theta = 0} cap {H = E} cap {L = L_0} / R_psi`, the section at fixed energy
and angular momentum, quotiented by the rotations about `L_0`.

The rotation `R_psi` fixes `theta`: it rotates `k`, `m`, the frame and `N` together, and an angle
between two co-rotated vectors is unchanged. So `theta` descends to the quotient, and `Sigma` is
well-defined.

**Step S-red (named; standard).** Marsden–Weinstein reduction at `L = L_0` is smooth, and it gives a
symplectic form `omega_{L_0}` on the reduced space, whose further restriction to `{theta = 0}` I write
`omega|_Sigma`. The flow `phi_t` of `H` and the inner action `U_s` are `R_psi`-equivariant (both are
rotation-covariant), so both descend; `H` descends. `Sigma` is even-dimensional. The dimension count:
`dim M - 4` (fix `L_0` and quotient `R_psi`) `- 1` (fix `E`) `- 1` (fix `theta`) is even when
`dim M = 12` (note 183's reduced pair), giving a `6`-dimensional `Sigma`.

**Step S-trans (named; the dynamical input).** The flow crosses the section transversally:
`d theta/dt = d theta(X_H) != 0` on `Sigma`, and `|d theta/dt| >= nu > 0` on a neighbourhood of
`Sigma`. This is a fact about the actual three-body motion; it is not derived here.

**Lemma A (transversality gives a smooth return map).** *Assume S-red and S-trans, and that the flow
`phi_t` is `C^r` jointly in `(t, z, p)` on the band.* Then:

1. there is a neighbourhood `U` of `Sigma` and a `C^r` **return time** `tau : U -> R` with
   `phi_{tau(z)}(z) in Sigma` and `tau|_Sigma = 0`;
2. the **first-return map** `P_p(z) = phi_{tau(z)}(z)` is a `C^r` diffeomorphism `Sigma -> Sigma`,
   with inverse the backward first-return map;
3. the return time is the root the implicit function theorem gives, and its differential is the
   transverse slope `d tau = -(d theta o d phi_{tau}) / (d theta/dt)`.

*Proof.* 1. The functions `theta` (lifted to `R`) and `H` are smooth. Transversality means the flow
is not tangent to the level sets. Extend `theta` off `theta = 0` and fix a point `z in Sigma`. Define
`Xi : U x (-eps, eps) -> R`, `Xi(z, t) = theta(phi_t(z)) - theta(z)`. Then `Xi(z, 0) = 0` for
`z in Sigma`, and `d_t Xi(z, 0) = d theta(X_H)(z) != 0` by S-trans. The implicit function theorem gives
a unique `C^r` root `t = tau(z)` near `(z, 0)`, i.e. `theta(phi_{tau(z)}(z)) = theta(z) = 0`; the
`H = E` and `L = L_0` constraints are preserved by the flow (both conserved) and by the quotient, so
`phi_{tau(z)}(z) in Sigma`. Uniformity of `nu` on the band makes `tau` defined on the whole `U`.

2. `P_p = phi_tau` is `C^r` as a composition. It is onto `Sigma` locally and its inverse is the
backward return map `P_p^{-1} = phi_{-tau^-}` with `tau^-` the backward return time, defined the same
way from `d theta/dt` for the reverse flow; so `P_p` is a `C^r` diffeomorphism.

3. Differentiate `Xi(z, tau(z)) = 0` along `z`:
`(d theta o d phi_{tau})(z) + d theta(X_H)(phi_{tau}(z)) d tau(z) = 0`; divide by `d theta/dt`, which
is `!= 0`. (`d phi_t` is the flow differential, a `C^{r-1}` matrix.) `square`
**Program (section B).** The linear isolation `nu t + Xi_z = 0 => t = -Xi_z/nu` and the derivative
identity `d tau = -Xi_z/nu` are checked exactly; the division is licensed by `nu != 0`.

## 3. Poincaré: the return map is symplectic

**Lemma B.** *Assume S-trans. Then `omega|_Sigma` is nondegenerate and `P_p^*(omega|_Sigma) = omega|_Sigma`.*

*Proof.* **Nondegeneracy.** On the energy level `{H = E}`, `omega` has one-dimensional kernel
`span(X_H)`, since `omega(X_H, .) = -dH` and `dH != 0` there. The section `Sigma` is transverse to
`X_H` (S-trans), so `T_z Sigma cap span(X_H) = 0` and `omega|_Sigma` is nondegenerate.
**Invariance.** On `M x R` put `Omega = omega + dt ^ dH` (with `t` the `R`-coordinate and `dH` the
pullback of `dH`). Let `X = X_H + d/dt`. Then `d Omega = 0`, and
`iota_X Omega = iota_{X_H} omega + iota_{d/dt}(dt ^ dH) = -dH + dH = 0`
(the cross terms `iota_{X_H}(dt ^ dH)` and `dH(X_H) dt` vanish because `dt(X_H) = 0` and
`dH(X_H) = 0`). Hence `L_X Omega = d iota_X Omega + iota_X d Omega = 0`, and the **extended flow**
`Phi_s(z, u) = (phi_s(z), u + s)` satisfies `Phi_s^* Omega = Omega`.

Let `e_0 : Sigma -> M x R`, `e_0(z) = (z, 0)`, so `e_0^* Omega = omega|_Sigma` (`dt` pulls back to
`0`). Let `F : Sigma x R -> M x R`, `F(z, s) = Phi_s(z, 0) = (phi_s(z), s)`. Then
`F^* Omega = e_0^* Phi_s^* Omega = e_0^* Omega = omega|_Sigma` (as a form on `Sigma x R` with no
`ds`-component). Put `epsilon(z) = Phi_{tau(z)}(z, 0) = (P_p(z), tau(z))`; that is,
`epsilon = F o g` with `g(z) = (z, tau(z))`. Then
`epsilon^* Omega = g^* F^* Omega = g^*(omega|_Sigma) = omega|_Sigma`
(`g` is a graph, and `omega|_Sigma` has no `ds`-component). On the other hand
`epsilon^* Omega = P_p^*(omega|_Sigma) + d tau ^ P_p^*(dH) = P_p^*(omega|_Sigma)`, because
`P_p(z) in Sigma subset {H = E}` gives `P_p^* dH = d(H o P_p) = 0`. Therefore
`P_p^*(omega|_Sigma) = omega|_Sigma`, i.e. `P_p` is symplectic. `square`

**Program (section C).** The twist model `(lam, r) -> (lam + w(r), r)` has determinant `1`; a
Hamiltonian perturbation `(lam + eps d_r S, r - eps d_lam S)` has vanishing first-order bracket
`d_lam(d_r S) - d_r(d_lam S) = 0` (checked on a general polynomial `S`); and transversality makes the
restricted two-form nondegenerate (the `2 x 2` block has determinant `1`). These are the three
algebraic inputs of Lemma B.

## 4. The inner Kepler circle action

**Lemma C.** *The inner Kepler flow `U_s` is an exact `R/Z` circle action on `M` that preserves
`Sigma` in the normal-form coordinates of note 183 (1); it preserves `theta = 0`, `L = L_0` exactly,
and the total energy `E` exactly in those coordinates.*

*Proof.* `U_s` is the flow of `E_0`. The inner Kepler problem is completely integrable and its flow is
**periodic**: at fixed inner energy `E_0 < 0` the period is `2 pi (-2 E_0)^{-3/2}`, and the inner mean
longitude `lambda` advances monotonically by exactly `2 pi` per period. Parameterise `U_s` by `lambda`
(so `U_1` = one inner period); then `U : R/Z x M -> M` is a genuine circle action, `U_0 = id`,
`U_{s + s'} = U_s o U_{s'}`. This is the exact circle action of the lemma.

*Preservation.* `U_s` conserves `s = q x u` and the inner Laplace–Runge–Lenz vector (Kepler first
integrals), hence `k = s/|s|`; it acts trivially on the outer variables, hence conserves `h`, `Y`, `V`
and `m = h/H`. By section 1 the frame `(f, g, i)` and `N` are functions of `k` and `m` and the outer
variables, and `theta` is the angle of `N` in the frame; so `U_s` fixes the frame, `N` and `theta`. It
conserves `s` and `h`, hence `L = s + rho h = L_0`. So `U_s` preserves `{theta = 0}` and `{L = L_0}`.

*Energy.* `E = E_0 + rho B - Psi`. `U_s` conserves `E_0` and `rho B` (it fixes the outer variables),
but it moves `q`, hence moves `Psi`, so in the original coordinates `{E = const}` is not `U_s`-
invariant: `dE(X_{E_0}) = {E, E_0} = -{E_0, Psi}`, which need not vanish. In the **normal-form
coordinates** of note 183 (1) the energy is replaced by its `lambda`-average up to the remainder:
`E = -1/(2 I^2) + rho B - <Psi> + p^12 D + O(p^n)`, whose right side is `lambda`-independent. There
`U_s` (which moves only `lambda`) preserves `E` exactly, hence preserves `Sigma`. The coordinate
mismatch in the original chart is `O(p^n)` and is part of the fast remainder; this is named **S-couple**.
`square`

**Remark.** `U_s` commutes with the full flow `phi_t` iff `{E_0, Psi} = 0`, i.e. iff the perturbation
is `lambda`-free — exactly the case for the averaged energy. Thus `U_s` commutes with `phi_t` to the
order of the normal form, and the failure is the fast part of section 5. No commuting is used in
Lemma A/B; only the fact that `U_s` acts on `Sigma` (needed in sections 5–6).

**Program (section D).** The frame identities and `N.i = -c x`, `N.g = y`, `N.k = l x` are checked
exactly; they are what makes `theta` a function of `k`, `m` and the outer data, hence what makes `U_s`
preserve `theta`.

## 5. The skew expansion

**Lemma D.** *In coordinates `(lambda, t, z)` on `Sigma`, with `lambda` the `U_s`-time (section 4) and
`(t, z)` the slow variables (`z = (u_1, u_2, phi, v)` of note 183, `t` the centred action of note 185),
the return map splits uniquely as*

    P_p(lambda, t, z) = ( lambda + omega_p(t, z) + fast_lambda(lambda, t, z),
                          t + fast_t(lambda, t, z),
                          Z_p(t, z) + fast_z(lambda, t, z) ),

*where `omega_p`, `Z_p` are the `lambda`-means of the respective components and the **fast parts** have
zero `lambda`-mean. Given S-fast, the fast parts obey `||fast||_{C^k} <= C_k p^{N_k}` for any
preassigned `N_k`, `k`.*

*Proof.* Write `P_p = (Lambda, T, Zc)` componentwise; each is `C^r` and `1`-periodic in `lambda`
(the inner angle is a circle coordinate). Define the mean over the inner action
`<f>(t, z) = int_0^1 f(lambda, t, z) d lambda` and the zero-mean part `f~ = f - <f>`. This is a
unique orthogonal split (`<f~> = 0`, and `<f~> = 0` forces `f~` = the zero-mean part). Hence
`omega_p = <Lambda> - lambda`-mean and `Z_p = <Zc>`, `fast_lambda = Lambda~`, `fast_z = Zc~`, and
`fast_t = T - t` after noting that the leading map conserves `t` (note 184 section 3: "on the map with
the remainder dropped, the section return is `(lambda, t, z) -> (lambda + omega(t,z), t, Z(t,z))`"), so
`<T> - t` is itself part of the oscillatory remainder. The split is unique. The `C^k` bounds on the
fast parts are exactly S-fast, the normal-form remainder statement of note 184 section 3: the exact map
differs from the averaged map by `O(p^N)` in `C^k` for any preassigned `N`, `k`, taking a high enough
fixed order in note 183 (1). `square`

**Program (section E).** Character orthogonality `sum_j turn(k j / n) = 0` for `n` not dividing `k`
(checked for `n = 3,4,5,6,8,12`) is the fact that a nonconstant Fourier mode has zero mean, i.e. that
the slow/fast split is unique and the fast part is what the mean projection removes.

## 6. The homological operator, and no small divisors

To normalise `P_p` (remove the fast part) one conjugates by a `lambda`-dependent map. The linearised
equation is a cohomological equation on the fast angle.

**Lemma E (no small divisors).** *On `1`-periodic functions of `lambda` with zero mean, the operator
`d_lambda` has spectrum `{2 pi i k : k in Z, k != 0}`, of gap `2 pi`; its inverse has multiplier
`1/(2 pi i k)`, of modulus `1/(2 pi |k|) <= 1/(2 pi)`. So the inner-action primitive is bounded on
`C^k` by `C_k ||f||_{C^k}` with `C_0 = 1`: no small divisor. In contrast the **return-rotation**
operator `u -> u - u(. + omega)` has multiplier `1 - e^{2 pi i k omega}`, which vanishes at `k = q`
whenever `omega = p/q` is rational.*

*Proof.* Fourier expansion in `lambda`. `d_lambda` multiplies the `k`-th mode by `2 pi i k`; on
zero-mean functions (`k != 0`) this is invertible with the stated multiplier, and `|1/(2 pi i k)| =
1/(2 pi |k|) <= 1/(2 pi)`. The shift `u -> u(. + omega)` multiplies the `k`-th mode by
`e^{2 pi i k omega}`, so `u - u(. + omega)` multiplies it by `1 - e^{2 pi i k omega}`, which is zero
when `k omega in Z`. `square`

**Consequence.** The section-only strategy removes the fast dependence with the **inner Kepler circle
action** primitive `d_lambda^{-1}` (gap `2 pi`), not with the shift by the large return rotation
`omega_p`. The rotation number `omega_p = O(p^{-3})` is only the slow advance; it is never inverted, so
no `e^{i k omega} - 1` divisor arises. This is the point of the strategy: it is genuinely free of the
`D0 R` derivative loss of [r3-k4-cnew-definition](r3-k4-cnew-definition.md) section 8, because that
loss came from differentiating the fast dependence of `R`, which here is removed by `d_lambda` instead
of bounded and differentiated.

**Program (section A).** `1/|k| <= 1` for every nonzero integer (gap `1` in the integer
normalisation); `turn(q omega) - 1 = 0` at `omega = p/q` in lowest terms (the return-rotation
resonance). The two operators differ in kind: `1/(2 pi i k) != 0`, but `e^{2 pi i k omega} - 1 = 0`
at resonance.

## 7. The xi-weighted estimates in the exterior chart

Use the exterior chart of note 185 section 2: `xi = 1/(p^2 R)`, `N = Y/R`, `zeta = V/p`.

**Lemma F (conditional on J-xi).** *The change `Phi` and the fast part of `P_p` carry the weights of
note 185 (1): inner entries `O(p^6 xi^3)`, `N` and `zeta` by `O(p^7 xi^4)`, `xi` by `O(p^7 xi^5)`;
each `lambda`-derivative of the fast part costs at most three powers of `p`, so the `j`-th
`lambda`-derivative is `O(p^{6 - 3j} xi^3)` for `j = 0, 1, 2`. The pullback error is `O(p^4 xi^3)`
(note 185 (2)).*

*Proof.* The weights of `Phi` are J-xi, read from note 185 (1) (the Lie series with `xi`-weighted
majorants). The `lambda`-derivative loss `p^{-3}` per derivative is note 184 section 3 ("the
oscillatory remainder loses at most three powers per `lambda` derivative and a fixed additional power
for time scaling"). The pullback error `O(p^4 xi^3)` is note 185 (2): `D(t) = -rho B_physical/p^2 +
O(p^4 xi^3)`, whose leading term is the mean tide `|<Psi>| <= C Psi p^6 xi^3`, i.e. `p^4 xi^3` after
division by `p^2`. `square`

**Program (section F).** Exact exponent arithmetic: `(6 - 3j) + 3j = 6` for every `j`, the `xi`-weight
is `3` throughout, and the pullback `p^4 xi^3` is one power below the section size `p^5 xi^3` in `v`
(this is the `O(p)` of the exterior expansion).

## 8. The periapsis/opposition patch

The outer orbit is near-parabolic at small `p` (`|A| -> 1`). The Kepler anomaly chart from the true
anomaly `psi` to the transverse coordinate `W = 1 + e cos psi` has a square-root derivative at every
apsis; the loss differs by the apsis distance.

**Lemma G (conditional on J-cyl).** *At the periapsis/opposition section `psi = 0 (mod pi)` one has
`W = 1 + e >= 1`, so every power of `1/W` is `O(1)`. At the apocentre `psi = pi` one has
`W = 1 - e = O(d)` (note 185: `1 - e^2 = 2 q_0 D/(rho K)`, `D ~ t ~ d`, `e -> 1`), so `1/W = O(d^{-1})`
and the apocentre anomaly Jacobian `d psi / dW = 1/sqrt(2 e (W - (1-e)))` is `O(d^{-1/2})`. The patch
places the section at the periapsis/opposition alignment, where no such `d^{-1/2}` loss enters.*

*Proof.* `W = 1 + e cos psi`. At `psi = 0`, `W = 1 + e >= 1`; at `psi = pi`, `W = 1 - e`. Near
`psi = pi` put `psi = pi - delta`: `W = 1 + e cos(pi - delta) = 1 - e + e delta^2/2 + O(delta^4)`.
Clearing, `W - (1 - e) = e delta^2/2`, so `delta = sqrt(2(W - (1-e))/e)` and
`d delta / dW = 1/sqrt(2 e (W - (1 - e)))`. With `1 - e^2 = (1-e)(1+e) <= C d` and `1 + e >= 1`, we
get `1 - e <= C d`, so the apocentre Jacobian is at least `(2 C d)^{-1/2} = O(d^{-1/2})`. At the
periapsis section the apsis distance is `W - 0 = 1 + e = O(1)`, and the same square root is `O(1)`.
`square`

**Program (section G).** `1 + e >= 1` and `1 - e <= 1` at the two apsides; the cleared identity
`(1 - e + e delta^2/2) - (1 - e) = e delta^2/2`; and `1 - e <= C d` from `1 - e^2 <= C d`, `e <= 1`.

## 9. The rows as circuit integrals; what is joined, and what is a sorry

**Rows as circuit integrals (join to [r3-k4-cnew-rows](r3-k4-cnew-rows.md)).** Let
`D_0 f = [f(P_p(z)) - f(z)] / Delta`, `Delta = 2 pi a_0 p^3`, the section increment. In the section-only
picture this is the circuit integral of the map; the fast part contributes zero to the *mean* increment
(Lemma E), so the leading rows of note 183 (2) are read off from `omega_p`, `Z_p`. The identification
of `D_0 f` with the note-183 rows and with the ledger's `D_0` is a join, S-rows.

### Named steps (not shown here)

| Name | Stands for |
|---|---|
| **S-red** | Marsden–Weinstein reduction at `L = L_0` is smooth, gives `omega|_Sigma`, and `theta, phi_t, U_s` descend; `Sigma` is even-dimensional. Standard, not written out. |
| **S-trans** | Transversality: `d theta/dt = d theta(X_H) != 0` on `Sigma`, with a uniform positive lower bound `nu` on the band. A fact about the actual motion; not derived. |
| **S-fast** | The fast part of `P_p` is `O(p^N)` in `C^k` on the band for any preassigned `N, k` (the map normal-form remainder, note 184 section 3). |
| **S-couple** | `U_s` preserves the full `Sigma = {theta=0, E, L}` only up to the fast remainder; exactly in the normal-form coordinates of note 183 (1) (the energy there is `lambda`-free). |
| **J-xi** | The exterior-chart weights of note 185 (1), (2): `dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)`, pullback `O(p^4 xi^3)`. Read, not derived. |
| **J-cyl** | The section `theta = 0` is the outer periapsis/opposition alignment `psi = 0 (mod pi)`. Coordinate identity, read from notes 184/185. |
| **S-rows** | `D_0 f = [f(P_p z) - f(z)]/Delta` is the circuit integral and equals the note-183 rows (2) (link to [r3-k4-cnew-rows](r3-k4-cnew-rows.md)). |

### Joins made only by reading (no program checks them)

1. **S-lie / S-fast** (note 183 sections 1–2; note 184 section 3). The normal form (1) exists with a
   `lambda`-free average and remainder `O(p^n)`; the section return takes the form
   `(lambda + omega(t,z), t, Z(t,z))` with the remainder dropped. Quoted from the notes.
2. **J-xi** (note 185 sections 1–2). The `xi`-weighted sizes. Quoted; the leading powers are
   cross-checked in section 7, not derived.
3. **J-cyl** (notes 184 section 2, 185 section 3). The two points `phi = 0, pi` are the alignments and
   the section is near periapsis. Quoted.
4. The frame algebra of section 1 is a reading of note 183 section 2; the program checks the identities
   it yields, not the definition of the frame from `s` and `h`.

### Sources, with read status

- [note 183](../notes/183-b-polar-torque.md) sections 1–4. **Read.** The form of `E`, the frame,
  `C, v`, rows (2), `D_0`.
- [note 184](../notes/184-b-polar-band.md) all. **Read.** The section and quotient, the graph map
  `(lambda, t, z) -> (lambda + omega, t, Z)`, the `C^8`/`O_d(p^N)` remainder, the `lambda`-derivative
  loss.
- [note 185](../notes/185-b-shrinking-band.md) all. **Read.** The exterior chart, the `xi`-weights (1),
  (2), the periapsis section, the apocentre estimates.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md),
  [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md), [r3-k4-cnew-rows](r3-k4-cnew-rows.md),
  [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md),
  [r3-k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md), [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md),
  [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md). **Read** (statements and joins).
- [h44-shadow-and-crossing](h44-shadow-and-crossing.md). **Read.** The cylinder coordinates, the graph
  map, the tube.
- [H-README.md](H-README.md), [H-ROUND3.md](H-ROUND3.md) (k3, k4), [LEAF_B.md](../../LEAF_B.md)
  (H, H6, H7). **Read.**
- Herman's invariant curve theorem (Lazzarini–Marco–Sauzin, arXiv:1507.02050 section 3.6). **Quoted
  only** (through notes 184/185 and leaf h43); not read. Nothing here rests on it: this leaf supplies
  the section map and its normal form, not the circle argument.
- Textbook facts used: the implicit function theorem, Poincaré–Cartan invariance, Marsden–Weinstein
  reduction, Kepler periodicity, Fourier multipliers. **From memory**, standard.
- No outside paper; no float run.

## 10. Verdict

**proved-conditional**, strict closure **not** met. The structural core (Lemmas A, B, C, D, E) is
shown; the conditional inputs are S-red, S-trans, S-fast, S-couple, J-xi, J-cyl and S-rows (section 9).
The program checks the algebra (16 theorems, no `sorry`). What this leaf supplies to H3/H4: a
self-contained exact section map `P_p` with `C^k` regularity, symplecticity, an exact inner circle
action, the skew slow/fast form, and a homological operator with no small divisor. What it does **not**
supply: the numerical `C^k` constants of the actual three-body map (S-fast), an effective `p_0`, and
the link to the barrier rows (S-rows, owed to [r3-k4-cnew-rows](r3-k4-cnew-rows.md)). It also does not
close H4: the invariant circle (H43/Herman) and the H5 contradiction are outside this leaf.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-exact-poincare-skew-map.chem.py`: ok (16 theorems;
resting 6 on assumptions). `uv run chemlean --sorries` on the same file: no `sorry`. Ruff, the test
suite and `--sorries` on `general_theorem.chem.py` were not run: this leaf edits no file that program
imports.

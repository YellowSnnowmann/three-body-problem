# c5-s2tail-C2: no invariant algebraic hypersurface in the floored set

Serves node S2 of `LEAF_B.md`, strategy C (what finite certificates can exist for the compact tail).
Kind: reduction plus a corrected statement. Program:
`c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.chem.py`
(`uv run chemlean FILE`, then `--sorries`). It runs clean: 16 theorems, 5 resting on `sorry`.

**Status: reduced.** The lemma as worded is ill-posed in four places (section 1). The corrected
lemma, Q-C2, is **not proved and not refuted**. This round adds three things to the first attempt.

1. **Theorem D (new; closes the old join J4).** For all masses, all `h` and all `c`, the fibre
   `M_{h,c}` has no nonempty compact open-and-closed subset off collisions. The proof is short:
   `f = h + U - c^2/(2I)` is **strictly subharmonic** on the centre-of-mass configuration space,
   since `1/I` is harmonic in dimension 4 and `Lap U > 0` in the plane. The algebra is checked
   exactly. So every full-dimensional class-K certificate has a **nonempty** invariant boundary of
   dimension 5 (Theorem A now holds without the empty-boundary case). The proof needs no list of
   central configurations, no Moulton count, and no path lifting. That makes it shorter than step 6
   of `s2-tail-sufficient-invariant.md`.
2. **Lemma E.** A certificate can be made rotation invariant. Its boundary is then stable under
   both `X` and the rotation field `X_L`.
3. **Lemma F and the reduction R.** If an invariant hypersurface `Z` contains an orbit `Gamma` at a
   smooth point, then the normal variational equation along `Gamma` has an invariant hyperplane.
   The covector `dg` is a solution of the adjoint equation twisted by the cofactor (identity
   checked exactly). So Q-C2 follows from two precise statements: **M**, that `Z` meets an
   elliptic Lagrange orbit at a smooth point, and **G**, that the Lagrange normal variational
   equation fixes no hyperplane. Both are open. G is **false at eccentricity 0**: the circular
   Lagrange orbit has constant coefficients in the rotating frame. So G must be stated for `e != 0`,
   which is the case on every regular fibre that carries a Lagrange orbit.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Maciejewski, Przybylska, *Darboux polynomials and first integrals of natural polynomial Hamiltonian systems*, Phys. Lett. A 326 (2004), arXiv math/0404366 | read in round 1: abstract, definitions, and the statements of Theorems 1 and 2. Proofs not read. It needs a **polynomial** potential, so it does not apply. Nothing rests on it. |
| Julliard Tosel, *Bruns' theorem: the proof and some generalizations*, Celest. Mech. 76 (2000) | **abstract only.** Quoted in section 6. Nothing rests on it. |
| Bruns 1887 | not read, not found. |
| Tsygvintsev (Crelle 2001; CMDA 2003; CMDA 99 (2007), arXiv math/0610951) | abstracts, plus the intro of math/0610951, read in round 1. Not used in any step. |
| Maciejewski, Przybylska, *Non-integrability of the three-body problem*, CMDA 110 (2011) | abstract and intro, read in round 1. Not used. |
| Combot, Maciejewski, Przybylska, arXiv 2502.01426 | statement of Theorem 1.1 and the variety `M_{h,c}`, read in round 1. Used only to fix the setting. |
| Przybylska, arXiv 0903.5063; Combot, *Higher variational equation techniques* (2016 chapter); Acosta-Humanez, Lazaro, Morales-Ruiz, Pantazi, arXiv 1707.04446 | **search snippets only, this round.** Statement of the Morales-Ramis theorem (Liouville integrable implies an abelian identity component of the variational Galois group). **Quoted.** Lemma F does **not** use them. It is proved by hand from scratch. |
| Kimura's criterion for reducible hypergeometric monodromy; Roberts 2002 and Meyer-Schmidt on the elliptic Lagrange variational equations | **from memory, not read.** Named only to say where G would be attacked. Nothing rests on them. |
| Julliard-Packard | **not found** (searched in round 1). Nothing rests on it. |
| `s2-tail-sufficient-invariant.md`, step 6 of Theorem 2 | **read.** Theorem D proves the same fact for all `h`, `c`, with fewer joins. |
| `c5-s2tail-C1` (top, section 1) | read. Its gmin is the least mutual distance. Its join J3 is Theorem D here. |
| J1. Liouville measure on a regular fibre is invariant | **hand join**, textbook. Named `sorry`. |
| J2. Semialgebraic facts (dimension of Zariski closure; frontier of a regular closed set has codim 1; Tarski-Seidenberg) | **textbook, Bochnak-Coste-Roy, not read.** Named `sorry`. |
| J3. Birkhoff ergodic theorem | **textbook.** Used only in Proposition C. |
| J6. Parameter counts of the classical families | **by reading**, section 5. |
| J7. The mass Laplacian of a translation-invariant function is the Laplacian on the centre-of-mass space | **hand**, section 4.4, three lines. The program checks `Lap_m I = 8 = 2 * 4` as a consistency test. |
| Q-C2 (J5), M, G | **open.** Named `sorry`s. |

Checked by chemlean, exactly (rational masses 2, 3, 5, G = 1, no float): P1 to P6 of the program.
Nothing in this note is a float run.

## 1. What is wrong with the lemma as worded

The task lemma: for rational masses, the reduced planar flow on a negative-energy level has no
invariant real-algebraic hypersurface whose real part meets `{gmin >= d}` in a compact set that
separates the level, beyond those built from E, L and the classical subproblems.

1. **The level.** On the energy level alone, `L - c` is a Darboux polynomial with cofactor 0. Its
   zero set is invariant and separates the level. The right object is the **fibre**
   `M_{h,c} = {E = h, L = c}`. A certificate belongs to one orbit, so to one `(h, c)`.
2. **The hypothesis.** A certificate gives a compact invariant piece `Sigma` of codimension one
   inside a real zero set. It does not say that the whole zero set is compact in the floored set.
   The hypothesis belongs on `Sigma`.
3. **A polynomial.** The coordinate ring of the fibre need not be a unique factorisation domain.
   The right object is an `X`-stable prime ideal of height one. When it is principal, its
   generator is a Darboux polynomial.
4. **The known Darboux polynomials.** Besides E and L the extended field has `rho_ab` and the
   relations `R_ab`. Their real parts are empty or everything on the fibre. They do not matter,
   but the list in the lemma was incomplete.
5. **Rational masses.** Rationality matters only for what a program can decide, not for truth.
   Special mass ratios are not excluded here.

## 2. Setting, and what is checked exactly

Planar, G = 1, masses `m_a > 0`, coordinates `q_a, p_a`, and `rho_ab` standing for `1/|q_a - q_b|`.
The **extended field** `X` (15 variables) is

    q_a' = p_a / m_a,   p_a' = - sum_b m_a m_b rho_ab^3 (q_a - q_b),
    rho_ab' = - rho_ab^3 (q_ab . v_ab),   v_ab = p_a/m_a - p_b/m_b.

The true system lives on `V = {R_ab = 0}`, `R_ab = rho_ab^2 |q_ab|^2 - 1`, with `rho_ab > 0`.
`E = sum |p_a|^2/(2 m_a) - U`, `U = sum m_a m_b rho_ab`, `L = sum q_a x p_a`.

* **P2 (exact).** `X E = 0`, `X L = 0` in the free ring.
* **P3 (exact).** `X R_ab = -2 rho_ab^2 (q_ab . v_ab) R_ab`. So `V` is invariant.
* **rho is Darboux (exact).** `X rho_ab = -rho_ab^2 (q_ab . v_ab) rho_ab`. Its zero set misses `V`.

The fibre `M_{h,c}` is the real part of `V` cut by `E = h`, `L = c`, with centre of mass at rest
at the origin. It has dimension 6. It is smooth off the relative equilibria. Take `(h, c)` a
regular value. `nu` is the Liouville measure on it (J1).

## 3. Class K

A **certificate of the infinite compact tail** for `x0` is a finite union `S` of semialgebraic
sets in `(q, p, rho)` with (K1) `x0 in S`, `S` compact, `S` inside `M_{h,c} cap {gmin >= d}`,
`d > 0`, and (K2) `Phi_t(S) in S` for `t >= 0`. The flow is complete near `S`.
"Full dimensional" means: `S` is the closure of its interior in `M_{h,c}`, and that is nonempty.

## 4. Results

### 4.1 Theorem A (full dimensional certificates)

Let `S` be full dimensional. Then (1) `Phi_t(S) = S` for all real `t`; (2) `Sigma = dS` (frontier
in `M_{h,c}`) is compact and flow invariant; (3) the ideal `I(Sigma)` is `X`-stable; (4) `Sigma` is
**nonempty** and has dimension 5, and its Zariski closure is an `X`-stable hypersurface of the fibre.

*Proof.* (1) By K2 and J1, `S \ Phi_t(S)` is relatively open in `S` and has measure zero. A
nonempty relatively open subset of a regular closed set contains an open set of positive measure.
So it is empty, and `Phi_t(S) = S` for `t >= 0`. Injectivity of `Phi_t` gives `t < 0`.
(2) `Phi_t` is a homeomorphism near `S` and maps `S` onto `S`, so it maps the frontier onto the
frontier. `Sigma` is closed in `S`, hence compact. (3) For `f` in `I(Sigma)` and `x` in `Sigma`,
`f(Phi_t x) = 0` for all `t`. Differentiate at `t = 0`: `(X f)(x) = 0`. (4) If `Sigma` were empty,
`S` would be a nonempty compact open-and-closed subset of `M_{h,c}`. Theorem D says there is none.
So `Sigma` is a nonempty frontier of a regular closed semialgebraic set. It has dimension 5, and so
does its Zariski closure (J2). `QED` (hand; J1, J2, Theorem D.)

In round 1, part (4) rested on the open join J4. **It now rests on Theorem D.**

### 4.2 Theorem B (any dimension)

Let `S` satisfy K1 and K2. Then `I(S)` is `X`-stable. Either `x0` lies in a proper `X`-stable
algebraic subvariety of the fibre, or `S` contains a full dimensional certificate `S' = cl int S`.
Theorem A then applies to `S'`.

*Proof.* As in Theorem A(3), with the right derivative at 0 (only `t >= 0` is known). If `S` is
not Zariski dense, then the zero set of `I(S)` is a proper invariant subvariety containing `x0`. If
it is dense in a component of dimension 6, it has interior (J2). The interior is forward
invariant. So `cl int S` satisfies K1 (with some other start point) and K2. `QED` (hand; J2.)

So an impossibility theorem for class K needs two lists: all invariant **hypersurfaces** carrying
a compact invariant frontier (Q-C2), and all invariant subvarieties of **codimension at least 2**
carrying a compact trap (Q-C3, leaf C3).

### 4.3 Proposition C (the cofactor has mean zero)

Let `S` be full dimensional and let `X p = K p` on the fibre. On `U = S cap {p != 0}`:
`p(Phi_t x) = p(x) exp(int_0^t K)`. For `nu`-almost every `x` in `U` the time mean of `K` is 0, and
`int_W K d nu = 0` for every invariant measurable `W` in `U`. If `K` has one sign on `U`, then
`K = 0` there and `p` is a first integral on `U`.

*Proof.* The forward mean is at most 0, since `|p|` is bounded on `S`. The backward mean is at
least 0, for the same reason. By Birkhoff (J3) they are equal almost everywhere. `QED` (hand; J3.)

A necessary condition only: a cofactor may change sign.

### 4.4 Theorem D (no compact open-and-closed piece of the fibre). New.

**Statement.** Let `m_a > 0` and `h, c` be any reals. Let `M = M_{h,c}`, the collision-free fibre
with centre of mass at rest at the origin. Then `M` has no nonempty subset `A` that is compact and
open-and-closed in `M`.

**Setting for the proof.** Let `W` be the configurations with `sum m_a q_a = 0`. It has dimension 4.
Give it the mass metric `<q, q'> = sum m_a q_a . q'_a`, so that `I(q) = |q|^2`. Let `W°` be `W`
minus collisions, and `pi : M -> W°` the projection `(q, p) -> q`. Put

    f(q) = h + U(q) - c^2 / (2 I(q))  on W°,     H = {f >= 0}.

**Step 1. Fibres of pi.** Write `v_a = p_a / m_a`. Then `sum p_a = 0` reads `v in W`. Also
`L = <J q, v>`, where `J` turns each `q_a` by 90 degrees, and `T = |v|^2 / 2`. Note `Jq` is in `W`
and `|Jq|^2 = I`. Over `q`, the fibre is `{v in W : <Jq, v> = c, |v|^2 = 2(h + U(q))}`. This is an
affine 3-plane (nearest point `c Jq / I`, at squared distance `c^2 / I` from 0) cut by a sphere.
It is a 2-sphere of squared radius `2 f(q)` if `f(q) > 0`, one point if `f(q) = 0`, and empty if
`f(q) < 0`. So `pi(M) = H`, and **every fibre of `pi` is connected**. (The program checks the
Lagrange identity `2 T I - L^2 = D^2 + sum of squares`, which gives `T >= L^2/(2I)` exactly.)

**Step 2. pi is closed.** For compact `K` in `H`, `pi^{-1}(K)` lies in `K` times the ball
`|v|^2 <= 2(h + max_K U)`. It is closed and bounded, so compact. A proper map into a metric space
is closed.

**Step 3. Saturation.** Let `A` be nonempty, compact and open-and-closed in `M`. If `y` is in
`pi^{-1}(pi(A))`, its fibre is connected and meets `A`. Since `A` is open-and-closed, the whole
fibre is in `A`. So `A = pi^{-1}(pi(A))`. Then `pi(A)` and `pi(M \ A)` are disjoint, closed (Step 2),
and cover `H`. So `K = pi(A)` is nonempty, compact, and open-and-closed in `H`.

**Step 4. A local maximum.** `f` is continuous on the compact `K`. Let `q*` be a point where it is
largest. `K` is open in `H`, so there is a ball `B` around `q*` in `W°` with `B cap H` inside `K`.
For `q` in `B`: either `q` is not in `H`, and `f(q) < 0 <= f(q*)`; or `q` is in `K`, and
`f(q) <= f(q*)`. So `q*` is a local maximum of `f` on the open set `W°`.

**Step 5. f is strictly subharmonic.** Let `Lap_m = sum_a (1/m_a) Lap_{q_a}` on the full
configuration space `R^6`. This is the Laplacian of the mass metric. `U` and `I` are translation
invariant. `R^6` splits orthogonally (in the mass metric) into `W` and the translations, and the
Hessian of a translation-invariant function vanishes on translations. So `Lap_m` of such a function
is its Laplacian on `W` (J7, by hand). The program checks exactly:

* `Lap_m U = sum_ab (m_a + m_b) rho_ab^3 (1 + 3 R_ab)`, so on `V` it is
  `sum (m_a + m_b) / r_ab^3 > 0`. (In the plane, `Lap (1/|y|) = 1/|y|^3`.)
* `I Lap_m I = 2 |grad_m I|^2`, which is `Lap_m (1/I) = 0`. So `1/I` is harmonic on `W`.
  (In `R^n`, `Lap |x|^{-2} = 2(4 - n)|x|^{-4}`, which is 0 exactly when `n = 4`.) Also `Lap_m I = 8`.

So `Lap f = Lap U > 0` on `W°`. At a local maximum the Hessian is negative semidefinite, so its
trace is at most 0. This contradicts Step 4. `QED`

*What it rests on:* J7 (three lines of linear algebra above), and the exact checks P5. No central
configuration list, no Moulton count, no path lifting, and no sign of `h` or `c`.

**Remark.** The same proof gives more. The Hill region `H` has no compact component in `W°`, and
no component of `M` is compact off collisions. `M` has no compact component, so every component
reaches a collision or infinity. In the spatial problem the centre-of-mass space has dimension 6,
and `Lap |x|^{-2} < 0` there, so `-c^2/(2I)` is again subharmonic. But `L` is then a vector, so
Step 1 changes. The spatial case is not treated.

### 4.5 Lemma E (rotation saturation)

Let `S` be a certificate, and let `S° = union over theta of R_theta S`. Then `S°` is a certificate
for the same `x0`. It is rotation invariant, and it is full dimensional if `S` is.

*Proof.* Rotations commute with the flow. They keep `E`, `L`, the centre of mass, and `gmin`.
`S°` is the image of `S^1 x S` under the polynomial map `((u_1, u_2), x) -> R(u) x`, with
`u_1^2 + u_2^2 = 1`. So it is semialgebraic (Tarski-Seidenberg, J2) and compact. It is forward
invariant. Each `R_theta S` is regular closed, so the union is in `cl int S°`. `QED`

So in Theorem A we may take `Sigma` rotation invariant. Then `I(Sigma)` is stable under `X` and
under the rotation field `X_L` (linear, polynomial), by the same derivative argument.

### 4.6 Lemma F (an invariant hypersurface fixes a hyperplane of the variational equation)

Let `g` be a polynomial in the 15 extended variables with

    X g = K g + A (E - h) + B (L - c) + sum C_ab R_ab,

for polynomials `K, A, B, C_ab`. So `g` generates an `X`-stable principal ideal on the fibre. Let
`Z = {g = 0}` in the fibre (real or complex). Let `gamma(t)` be an orbit in `Z`, real or
complex time, with one point where `dg` restricted to `T M` is not zero. Put `xi(t) = dg(gamma(t))`.

1. In coordinates, `d(X g)_i = X(d_i g) + sum_j (d_i X_j) d_j g`. On `Z cap M` the right side of the
   display has differential `K dg + A dE + B dL + sum C_ab dR_ab`. So
   `xi' = -(DX)^T xi + K xi + A dE + B dL + sum C_ab dR_ab` along `gamma`.
2. `dE`, `dL`, `dR_ab` span the conormal space `N*` of `M`. Each one solves the adjoint equation
   twisted by its own cofactor (0, 0, and that of `R_ab`; same identity). So `N*` is an invariant
   subbundle, and the class `[xi]` in `T*M = T*ambient / N*` solves
   `[xi]' = -(DX|TM)^T [xi] + K [xi]`.
3. `[xi]` is nonzero at one point, so nonzero everywhere (a linear equation).
4. `xi(X) = X g = 0` on `Z cap M`. If `Z` is also `X_L`-stable (Lemma E), then `xi(X_L) = 0`. The
   fields `X` and `X_L` solve the variational equation along `gamma`, since `[X, X_L] = 0`. So `[xi]`
   lies in the annihilator of `span(X, X_L)`, which is the dual of the **reduced normal bundle**
   `N = TM / span(X, X_L)`, of rank 4.
5. `eta = exp(-int K dt) [xi]` solves the untwisted adjoint normal variational equation. The entries
   of `[xi]` are polynomials in the coordinates of `gamma`, and `exp(-int K)` has logarithmic
   derivative `-K`. So every element of the differential Galois group over the field of functions
   on `gamma` maps `eta` to a multiple of itself.

**Conclusion.** The line `C eta` is Galois-stable. Equivalently, the hyperplane `ker eta` of the
normal variational equation (NVE) is Galois-stable. `QED` (hand. The program checks the identity of
step 1 exactly, for `g` = `E`, `L`, `R_ab`, `rho_ab` with their cofactors.)

If `gamma` lies in the singular locus of `Z`, replace `g` by a partial derivative of the lowest
order that does not vanish on `Z`. That is the standard trick. It is not carried out here, and it
is why M below asks for a smooth point.

## 5. The classical families are not hypersurfaces of the fibre

Inside a fibre (dimension 6). Counts by reading (J6); the arithmetic and one exact rank are checked.

| Family | Dimension in `M_{h,c}` | Note |
| --- | --- | --- |
| collinear on a fixed line | 4 | needs `c = 0` |
| mirror symmetric, two equal masses | 4 | needs `c = 0` |
| homographic, relative equilibria | at most 3 | finitely many shapes |

Each has codimension at least 2. No invariant hypersurface of the fibre is known.

## 6. What the literature gives, and what it does not

All from abstracts or statements (see the table); no proof read; nothing below is a step.

* **Bruns (via Julliard Tosel, quoted).** A first integral algebraic in positions, momenta and time
  is an algebraic function of the classical integrals. That kills only the cofactor-zero, **whole
  space** version. A Darboux polynomial of one fibre need not extend to a first integral of the
  family. Its extension satisfies `X P = K P + A(E-h) + B(L-c)`, which is not Darboux. Even with
  cofactor 0 it may depend on `(h, c)` in a transcendental way. **Q-C2 is strictly stronger than
  Bruns, even for cofactor 0.**
* **Maciejewski-Przybylska Darboux theorem.** It needs a polynomial potential. Not applicable.
* **Morales-Ramis, Tsygvintsev, Combot et al. (quoted).** They exclude a **complete** set of
  integrals, through an abelian identity component of the Galois group. One invariant hypersurface
  is weaker: by Lemma F it gives an **invariant hyperplane**, a reducibility. An abelian connected
  group is triangularisable and so has invariant lines. Non-abelian results therefore do not
  exclude reducibility. **G is a different Galois statement from the published ones.**

## 7. The corrected statements, and the reduction R

**Q-C2 (open core, J5).** Let `m_a > 0` be rational and `(h, c)` a rational regular value with
`h < 0`. There is no compact, flow-invariant, 5-dimensional semialgebraic set
`Sigma in M_{h,c} cap {gmin >= d}` that is the frontier of a compact regular closed set in
`M_{h,c}`. By Theorems A and D and Lemma E, this is the same as: no `X`- and `X_L`-stable height-one
prime of the coordinate ring of the fibre has such a `Sigma` in its real zero set.

**Reduction R.** Q-C2 follows from M and G below, applied to the principal case. (For a
non-principal prime, take a generator `g` of the prime localised at a smooth point of `Z`. Lemma F
is local, so the same proof applies. This is a hand step, not written out.)

* **M (meeting; open).** The complex Zariski closure `Z` of any `Sigma` as in Q-C2 contains a
  complex orbit `Gamma` of an elliptic Lagrange homographic solution in the complexified fibre, and
  `Z` is smooth at some point of `Gamma`. Note: the Lagrange set of the complex fibre is a
  surface. It is swept by the complex flow and complex rotation. `Z` either contains a whole
  orbit of this group or meets the surface only in a smaller invariant set. M fails exactly when
  `g`, restricted to the Lagrange surface, has no zero there off the singular locus, for example
  when it is a unit. Nothing here excludes that.
* **G (irreducibility; open).** For the fibre's eccentricity `e != 0`, the differential Galois
  group of the reduced rank-4 NVE along the elliptic Lagrange orbit, over the field of rational
  functions on `Gamma`, fixes no line in the dual (no invariant hyperplane).

*Proof of R from M and G.* Given `Sigma`, Lemma E makes it rotation invariant. Theorem A and D
give a nonempty `Sigma` and `Z`. M gives `Gamma` in `Z` with a smooth point, and Lemma F gives an
invariant hyperplane of the NVE along `Gamma`. This contradicts G. `QED`

**A trap in G, found here: G is false at `e = 0`.** For a circular Lagrange orbit the variational
equation has constant coefficients in the rotating frame. Its solutions are exponentials times
polynomials, and its Galois group over `C(exp(i omega t))` is abelian and has invariant lines. Circular
Lagrange orbits are relative equilibria, so they lie only on **critical** fibres. A regular fibre
has its Lagrange orbits at a fixed `e`. That is real with `0 < e < 1` if `h c^2` is in the
elliptic range, and complex otherwise. So G is needed only for `e != 0`. But it cannot be
proved by a perturbation from `e = 0`.

**Where G would be attacked (from memory, nothing rests on it).** In the true anomaly, the
elliptic Lagrange variational equations (Meyer-Schmidt, Roberts) have coefficients rational in
`cos f`. With `z = exp(i f)`, they become a Fuchsian system on the sphere, with singular points at
`0`, `infinity`, and the two roots of `e z^2 + 2 z + e = 0`. Reducibility of a Fuchsian system with
four singular points can be decided from local exponents and monodromy. That is a finite
computation for given rational masses and rational `e^2`, but it is not done here. For the
parabolic orbit (`h = 0`) the blocks are hypergeometric, and Kimura's criterion decides reducibility.
But `h = 0` is not our fibre.

**Q-C2-family (weaker; quoted from Bruns).** There is no polynomial `P` in `(q, p, rho)` with
`X P = 0` on `V` other than functions of E, L and the centre-of-mass integrals.

**Q-C3 (open, leaf C3).** The invariant subvarieties of codimension at least 2 that carry a compact
invariant semialgebraic set are the classical families.

**Corrected claim of strategy C.** Granting Q-C2 and Q-C3 (J4 is no longer needed), a class-K
certificate for `x0` exists only if `x0` is in a classical invariant family. Without them, the
proved part is Theorems A, B, D and Lemmas E, F.

## 8. Other routes looked at, and why they fail

* **Weight homogeneity.** `X` is quasi-homogeneous (`q`: 1, `p`: -1/2, `rho`: -1; `X` lowers weight
  by 3/2). But the ideal of the fibre has unit initial forms in both directions: `E - h` has
  top part `-h` (weight 0 > -1), and `L - c` has lowest part `-c`. So weight degeneration takes the
  fibre to the empty set. It gives nothing on one fibre.
* **Cofactor sign (Proposition C), Lyapunov exponents.** The normal exponent of an invariant measure
  on `Sigma` is `int K d mu`. Reversibility allows any value. It is a necessary condition only.
* **Reversibility.** `(q, p) -> (s q, -s p)`, with `s` a reflection, keeps `M_{h,c}` and reverses
  time. It maps certificates to certificates. No contradiction.
* **KAM.** Positive measure families of invariant tori are not semialgebraic. A compact separating
  invariant hypersurface in a 5-dimensional reduced energy surface (3 degrees of freedom) is not
  forbidden by any general theorem I know. It would block Arnold diffusion in a region. So Q-C2
  is specific to the algebraic and three-body structure. Theorem D's subharmonicity is the only
  structure used so far, and it says nothing about hypersurfaces.

## 9. Sublemmas

| Name | Status |
| --- | --- |
| C2.0 `E`, `L`, `R_ab`, `rho_ab` Darboux | **proved**, exact |
| C2.1 Theorem A, with a nonempty frontier | proved by hand, modulo J1, J2; uses D |
| C2.2 Theorem B | proved by hand, modulo J2 |
| C2.3 Proposition C | proved by hand, modulo J3 |
| C2.4 classical families have codim at least 2 | count by reading (J6), arithmetic exact |
| C2.5 Q-C2-family | **quoted**, Bruns via Julliard Tosel, abstract only |
| C2.6 Theorem D (old J4): no compact open-and-closed piece of `M_{h,c}` | **proved**: hand topology plus exact algebra; J7 by hand |
| C2.7 Lemma E, rotation saturation | proved by hand, modulo J2 |
| C2.8 Lemma F, invariant hyperplane of the NVE | proved by hand; identity exact on examples |
| C2.9 Reduction R: Q-C2 follows from M and G | proved by hand (non-principal case sketched) |
| M meeting lemma | **open**, named `sorry` |
| G irreducibility for `e != 0` | **open**, named `sorry`; false at `e = 0` |
| J5 = Q-C2 | **open core**, named `sorry` |
| Q-C3 | open, leaf C3 |

## 10. What was not done

Not run: the test suite, ruff, or `--sorries` on `general_theorem.chem.py` (the task says not to
run the suite; this leaf is not imported there). No other file is edited. Subtree H was not read.
No float run. G was not computed, not even as a float monodromy.

# R2 G1-H21. Replace the Casimir p(L) by a constant

Round 2 leaf of H21 in [LEAF_B.md](../../LEAF_B.md), reduction.
Program: [r2-g1-h21-fixed-parameter-reduction.chem.py](r2-g1-h21-fixed-parameter-reduction.chem.py).
Sibling: [h21-equivariant-normal-form.md](h21-equivariant-normal-form.md).

**Status: proved-conditional, with a corrected statement.** Parts (i) and
(ii) of the claim are true and proved here by hand. Part (iii) is true
for orbits, which is all the dynamics needs, but two sentences around
it are wrong as written: the scaling is not conformally symplectic, and
reading the family off does **not** give one canonical map on a range of
`L`. Section 4 gives the corrected claim. One `sorry` remains: that the
sibling scheme runs verbatim with `p0` a parameter (it does; section 5
shows why, but the Cauchy estimates themselves stay in the sibling leaf).

## Joins by reading, and sources

Nothing below is checked by a program except what section 6 names.

* J1. **Setting.** Note 183 section 1 (read): `L = s + rho h`,
  `p = rho sqrt(K)/|L|`, `E = -1/(2I^2) + rho B - Psi`, outer bracket
  `{Y, V} = 1/rho`. Not rederived.
* J2. **The scaled form of `E`.** `rho B = rho p0^2 J'` and
  `Psi = p0^6 psi(q, Y'; p0^2)`. The first is shown in section 2. The
  second, with `psi` analytic in `p0^2`, is the multipole expansion,
  read from note 183 and the sibling leaf (its J2 and J6). **Not
  rechecked.**
* J3. **The circle action.** Kepler flow of `H0` as a symplectic
  `2 pi`-periodic action on a complex tube, commuting with simultaneous
  rotation, acting on `(q, u)` only. Note 52 section 2 (read), and J3 of
  the sibling leaf.
* J4. **The sibling scheme and its estimates** (weights, Lie series,
  Cauchy). Taken from the sibling leaf, not redone.
* J5. **Downstream use.** That the later leaves use the normal form only
  at fixed `E` and `L` was read in `h21-return-map-differentiated`
  (its J3, "fixed E, L"). The other users were **not audited**.

Sources: note 183 section 1 and note 52 (read), the two sibling leaves
(read). No outside source. Nothing is quoted only.

## 1. The objects

Let `S = S_{p0}` be the linear map

    (q, u, Y, V)  ->  (q, u, Y' = p0^2 Y, V' = V / p0).

It commutes with simultaneous rotation, since rotation acts the same
way on every vector. The original brackets are `{q, u} = 1` and
`{Y, V} = 1/rho`. Push them forward and call the result the
**p0-bracket**:

    {q, u}_{p0} = 1,       {Y', V'}_{p0} = p0 / rho.

Then `S` is, by its definition, a Poisson isomorphism from the
original bracket onto the p0-bracket. A time-one map of a function `G`
for the p0-bracket, written back in the original coordinates, is
`S^{-1} o Phi_G o S`. That is a time-one map of `G o S` for the
**original** bracket. So it is canonical in the original sense.

**Correction of the wording.** The claim calls `S` a conformally
symplectic change with factor `1/p0`. That is false on the whole space.
The inner form is unchanged (factor 1) and only the outer form is
multiplied by `1/p0`. There is no single constant factor. It does not
matter: what is used is the sentence above, that `S` is a Poisson
isomorphism onto the p0-bracket. The program checks the two block
factors on Jacobians at rational `p0`.

## 2. The energy in the scaled variables

`E` is one fixed function on phase space. It does not contain `p`.
Only the coordinates do. With `Y = Y'/p0^2`, `V = p0 V'`:

    B = V^2/2 - K/|Y| = p0^2 (V'^2/2 - K/|Y'|) = p0^2 J'.

So `E_{p0} := E o S^{-1} = -1/(2I^2) + rho p0^2 J'(Y', V') - Psi`, and
`Psi = p0^6 psi(q, Y'; p0^2)` is J2. This is exact for every `p0 > 0`.
At this point no relation between `p0` and `L` has been used.

## 3. The claim, part by part

Let `Phi_{p0}` be a finite composite of time-one maps of functions
`G(q, u, Y', V'; p0)` that are invariant under simultaneous rotation,
with Hamiltonian fields for the p0-bracket.

**(i) Equivariance and `L o Phi = L`.** Rotation is a Poisson map of
the original bracket, `S` commutes with it, so it is a Poisson map of
the p0-bracket. An invariant `G` therefore has a rotation equivariant
field, and its flow commutes with rotation. Next, in scaled variables

    L = s + (rho/p0) Y' x V'.

Its p0-field is simultaneous rotation: the inner part generates rotation
of `(q, u)` with factor 1, and the outer part `(rho/p0) Y' x V'` is
`rho h`, which generates rotation of `(Y', V')` because
`{Y', V'}_{p0} = p0/rho`. Hence for invariant `G`

    {L, G}_{p0} = dG (X_L) = 0,

so `L` is constant along the flow of `G`, and `L o Phi_{p0} = L`
exactly, for any finite composite. Proved.

**(ii) Only the frozen bracket occurs.** Every bracket in the scheme is
the p0-bracket, and `p0` is a number. The function `E_{p0}` of section
2 is a fixed analytic function of `(q, u, Y', V')` with the parameter
`p0`. No function of `L` is differentiated, so no chain rule through
`p(L)` occurs. Proved. The earlier step 0 (J5 of the sibling leaf) is
not needed.

**(iii) Reading off.** Let an orbit have `|L| = rho sqrt(K)/p0`, that is
`p(L) = p0`. `E` is rotation invariant, so `L` is conserved by its flow.
`Phi_{p0}` keeps `L`. So the true `p(L)` is `p0` along the orbit and
along its image. This is exact. The identity

    E o Phi^{orig}_{p0} = -1/(2I^2) + rho B - <Psi> + p0^12 D + R

holds as a function on the tube, and the flow of `E` on the orbit is
conjugated exactly: `phi^E_t = Phi o phi^{E o Phi}_t o Phi^{-1}`
wherever the orbit stays in the domain. The only use of `p(L) = p0` is
to put the orbit in the real scaled domain (the band `b0 <= -B/p0^2 <=
b1` of note 183). True.

## 4. What does not follow, and the corrected claim

The claim ends: "Hence H21 may be proved for the family indexed by the
constant `p0`, with `p0` only a parameter, and then read off on each
orbit." That is right if "read off" means orbit by orbit. The original
H21 asks for one canonical `Phi` with `p = p(L)`. The family does not
give it. Define the glued map `Phi(z) = Phi_{p(L(z))}(z)`. It preserves
`L`, and on each level set of `L` it agrees with a canonical map. But
it is in general **not canonical**.

Reason. For a family `Phi_p` of canonical maps put `d/dp Phi_p = X_{K_p}
o Phi_p`. For `Phi(z) = Phi_{P(L(z))}(z)` one gets

    Phi^* omega - omega = +P'(L) dL ^ d(K_p o Phi_p),

with the convention `i_X omega = dK` (so `x' = dK/dpx` for `omega = dx ^
dpx`). Derivation: write `Phi(z) = F(z, P(z))`, `F(., p) = Phi_p`
canonical. Then `(Phi^* omega - omega)(a, b) = dP(a) omega(X_K, F_z b) -
dP(b) omega(X_K, F_z a) = dP(a) dK(F_z b) - dP(b) dK(F_z a)`. The sign
was checked on the toy below (K = px^2/2, P' = 2 py gives +2 py px dpy^dpx,
equal to the program's defect). This vanishes only when `K_p o Phi_p` depends on `z` only
through `L`. A rotation invariant `K_p`, such as the `p`-derivative of
a generator, has no reason to do that.

Toy (program, exact). Take `(x, px, y, py)` with `omega = dx^dpx +
dy^dpy`, symmetry `y -> y + t`, `L = py`. The frozen maps `(x + c px,
px, y, py)` are canonical for every constant `c`. The glued map with
`c = py^2` has defect `2 py px dpy ^ dpx`, nonzero. The true time-one
map of the glued generator `py^2 px^2/2` is `(x + py^2 px, px, y + py
px^2, py)`, which is canonical. It differs from the glued map by the
shift `y -> y + py px^2`, the analogue of the rotation from `p(L)` that
section 3 of the sibling leaf adds. That shift moves no function that
is invariant under the symmetry, which is why `E o Phi` is unchanged.

**Corrected claim.**

> Fix `p0` in `(0, p*]`. The map `S_{p0}` is a Poisson isomorphism onto
> the p0-bracket (not conformally symplectic). For rotation invariant
> `G`, (i) the p0-flows commute with rotation and keep `L` exactly,
> (ii) every bracket is the frozen one, (iii) `E o S^{-1}` is the fixed
> function of section 2. The H21 normal form therefore holds for every
> fixed `p0`, as an exactly canonical map of the **original** phase
> space with the identity above, and it applies to each orbit with
> `p(L) = p0`. It does **not** assemble into one canonical map across
> different `L`. Statements about dynamics at fixed `L` need nothing
> more. A statement that compares different `L` (a canonical `Phi`
> on an `L`-interval) needs the extra rotation correction.

## 5. Why the scheme runs with `p0` a parameter

In the sibling scheme replace `p` by `p0` everywhere and do not
differentiate in it. The data of the scheme are `H0`, `rho B`,
`Psi`, the circle mean `A`, the primitive `chi`, and brackets. `H0` and
`A` live on `(q, u)` and are independent of `p0`. `rho B` has scaled
field `rho p0^2 * (p0/rho) = p0^3`, the p0-bracket factor is `p0/rho`.
These are the weights W1 to W3 of the sibling leaf, with `p` read as
`p0`. The tube is fixed in the scaled variables, so the constants
(sibling J4) are uniform in `p0`. The displacement is `O(p0^6)` inner
and `O(p0^7)` outer from the Lie series alone. **The "rotation from
`p(L)`" term, which came from `dG/dp`, is absent.**

What remains of the old J6. Analyticity of `Psi` in `p0^2` is still
needed for N1 of `h21-return-map-differentiated` (the normal form is a
polynomial in `p` with coefficients smooth through `p = 0`). It is no
longer needed for the displacement bounds. So J6 is reduced to N1, and
N1 is the dependence of the data on a parameter, which is J2.

## 6. What the program checks

`uv run chemlean` on the program: six theorems, one `sorry`.

* each frozen toy map is canonical (zero defect);
* the glued toy map has defect exactly `2 py px dpy ^ dpx`, nonzero at
  the sample points;
* the true toy flow is canonical, and equals the Hamiltonian field of `G`
  (`x' = dG/dpx`, `y' = dG/dpy`, `px`, `py` constant, so time one is
  exact);
* the scaling gives bracket factor 1 inner and `p0` outer.

The `sorry` names: the form of the real `E` in scaled variables with
`psi` analytic in `p0^2`, and the verbatim run of the sibling scheme
with generators rotation invariant. The toy is an illustration of the
non-canonicity. It does not prove it for the real `Psi`. The general
formula of section 4 is a short hand computation (derived in two lines
there, and its sign matches the toy); the toy shows the defect is not zero in general, which is the
only thing used.

## 7. Residual joins

* J2, J3, J4 as above, taken from the sibling leaf.
* J5: other users of H21 may use a global canonical `Phi` across `L`.
  Not audited. If one does, it needs the corrected claim's last
  sentence.
* The Cauchy estimates are not redone.

# h6-shared-join-9-h-kepler-third-law: the Kepler period and mean motion, proved once

Shared join **H-KEPLER-OMEGA** (the two-body third law, a classical-mechanics fact, not a chemlean rule):
for the inner Kepler problem of the consumer,

    qddot = -q/|q|^3,     E = H_inner = (mu/2)|qdot|^2 - mu/|q|,     I = mu sqrt(a),

the mean motion is `omega = a^{-3/2} = (-2E/mu)^{3/2} = mu^3/I^3`, and `dH_inner/dI = omega`.
This closes, once, the first display of section 1 of
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md), lines 105-111, quoted below.

The source states the law and calls it "Kepler theory". This file **derives** it rather than quoting
it: from energy and angular-momentum conservation, the radial integral, and the elementary
substitution `r = a(1 - e cos xi)` it obtains the period `T = 2 pi a^{3/2}` and the closure of the
ellipse (`Delta theta = 2 pi`). No textbook and no note of this tree is a premise.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The base is the standard one-variable calculus and the consumer's own Hamiltonian ODE,
stated in section B. Chemlean cannot check a real integral, a derivative in time, or a conservation
law, so by [H-CLOSURE](H-CLOSURE.md) the node is barred from strict closure exactly as the consumer
already records for its own hand proof. The join itself is no longer a read join: it is a theorem
with a written proof.

## The shared statement

Let `mu > 0`. Let `q: R -> R^n \ {0}` (`n = 2` or `3`) be a solution of the Kepler equation

    qddot = -q/|q|^3,          |q| = r,

with energy and angular momentum

    E = (mu/2)|qdot|^2 - mu/r,          L = q x (mu qdot),          ell = |L|,

both constant. Suppose `E < 0` and `ell > 0`. Put

    a := -mu/(2E) > 0,        I := mu sqrt(a).

**H-KEPLER-OMEGA.** The motion is periodic. Its least period is

    T = 2 pi a^{3/2},

and with the mean motion defined by `omega := 2 pi / T`,

    omega = a^{-3/2} = (-2E/mu)^{3/2} = mu^3 / I^3.

Moreover

    H_inner = E = -mu^3/(2 I^2),        dH_inner/dI = mu^3/I^3 = omega,

and `omega` is a function of `E = H_inner` and `mu` alone. In particular it is free of the outer
parameters `p` and `d`.

The normalization is the consumer's: the acceleration is `-q/|q|^3`, i.e. the Kepler parameter is
`GM_eff = 1`, while the mass `mu` sits in the kinetic term. This is why `a = -mu/(2E)` and not
`a = -1/(2E)`; the period `2 pi a^{3/2}` itself carries no `mu`, as section D explains.

**What the statement does not claim.** It says nothing about `E >= 0` (parabolic and hyperbolic
motions, which have no finite period), nothing about the radial case `ell = 0`, and nothing about
the outer parameters. It is an exact algebraic identity once the period is known; it does not
assert the exponential tail, the `1/W` pole, or any constant with a `p` or `d` power.

## Consumer

Only one consumer is listed in the task.

* **[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md)**, section 1, lines
  105-111 (the task cites 105-110; the same sentence continues on 111):

      For this normalisation the relative acceleration is ddot q = -q/|q|^3 ...
      so the Kepler parameter is GM_eff = 1. The semimajor axis is a = -mu/(2E) and
          omega = omega(E) = a^{-3/2} = (-2E/mu)^{3/2} = mu^3/I^3,   I = mu sqrt(a).
      omega depends only on E, hence only on H_inner; and dH_inner/dI = mu^3/I^3 = omega,
      so I is a primitive of 1/omega in H_inner.

  That double display **is** H-KEPLER-OMEGA, and section C checks each of its uses against the statement.
  The downstream uses in the same file are: section 4 (`T_* = 4 pi/omega_min + 1`, which needs a
  positive `omega` bounded below on the compact energy interval), Remark 4.2 and Lemma 6.1
  (`g_{2 pi} = Phi_{2 pi/omega}` is the identity, the "one Kepler period is `2 pi/omega`" step),
  section 6 (`X_I = (1/omega) X_{H_inner}`, `I` a primitive of `1/omega`), section 7
  (`chi_D = (1/omega) W`), and section 9 (`omega`, `1/omega`, `I`, `X_I` are `p,d`-free).

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): the header, the Statement,
  sections 1, 2, 4, 5, 6, 7, 8, 9, 10 and 11, **read in full**. The consumer's program
  (h4-k3-twist-fixed-tube-majorant.chem.py) was skimmed for its `omega` conventions; the
  identities used here are the text's.
* [H-CLOSURE](H-CLOSURE.md) and [H-README](H-README.md): read for the strict-closure rule and for
  the existing "analysis base" bar.
* [h6-shared-join-7-h-ode-uniqueness](h6-shared-join-7-h-ode-uniqueness.md) and the program of
  [h6-shared-join-8-h-kepler-ellipse-invariant](h6-shared-join-8-h-kepler-ellipse-invariant.chem.py):
  read as companion files in the same series, for format and for the ellipse relation `(E)`.
  Neither is a premise: the relation `ell^2 = mu^2 a (1 - e^2)` is re-derived here in A.2 and A.3.
* **No external paper, textbook or note of this tree was read.** In particular, "Kepler's third
  law" is not quoted from Newton, Kepler, Goldstein or any other source; the derivation in A.3 is
  self-contained. Classical mechanics is the subject, not a cited authority.

## Joins made by reading (none)

No assertion of a note, leaf or paper is a premise. The only inputs are B1-B4 of section B:
one-variable calculus, the consumer's Hamiltonian ODE, the definition of the square root on
positive reals, and the elementary integral of `1/(1 - e cos xi)`. B1-B4 are general analysis and
are stated in full; none is a claim about this problem, and none is read from a source.

## A. The proof

### A.0 Notation and the reduction to a plane

Write `r = |q| > 0`, `v = qdot`, and `x` for the cross product in `R^3` (the scalar
`q_x p_y - q_y p_x` when `n = 2`). The momentum of the consumer is `p = mu qdot`. The Hamiltonian
is `H_inner = |p|^2/(2 mu) - mu/|q|`, so the Hamiltonian equations are

    qdot = p/mu = v,        pdot = -mu q/|q|^3,        equivalently qddot = -q/r^3.

*Planarity.* `q . L = q . (q x (mu qdot)) = 0` by the scalar triple product, and `L` is constant
by A.1. Since `ell = |L| > 0`, the plane `Pi = {x : x . L = 0}` is two dimensional and `q(t)`
stays in it. So the problem reduces to `n = 2` with `q = r (cos theta, sin theta)`, `r > 0`,
`theta` a real angle. Nothing below uses `n = 3` beyond this reduction.

### A.1 Energy and angular momentum are conserved

**Lemma A.1.** Along any solution, `E` and `L` are constant.

*Proof.* Differentiate `E` along the flow. With `grad_q H = mu q/r^3`, `grad_p H = p/mu`,

    dE/dt = (mu q/r^3) . qdot + (p/mu) . pdot
          = (mu q/r^3) . (p/mu) + (p/mu) . (-mu q/r^3) = 0.

For the angular momentum,

    dL/dt = qdot x p + q x pdot = (p/mu) x p + q x (-mu q/r^3) = 0 + 0 = 0,

because `p x p = 0` and `q x q = 0`. Both are classical central-force facts, proved here in two
lines. QED

### A.2 Radial reduction, turning points, and the semimajor axis

**Lemma A.2.** With `E` and `ell` constant and `ell > 0`, put `a = -mu/(2E)`. Then `a > 0`, and the
radius obeys

    rdot^2 = -1/a + 2/r - ell^2/(mu^2 r^2).                             (R)

There are numbers `e in [0,1)` and `r_-, r_+` with

    r_- = a(1 - e),     r_+ = a(1 + e),     ell^2 = mu^2 a (1 - e^2),

and `r` stays in `[r_-, r_+]` for all time. In particular `r >= a(1-e) > 0`, so the orbit never
reaches the collision `q = 0`.

*Proof.* Since `E < 0`, `a = -mu/(2E) > 0`. In polar coordinates `qdot = rdot u_r + r thetadot u_theta`.
The angular momentum is `L = q x (mu qdot)`, so `ell = mu r^2 thetadot`, i.e.
`r thetadot = ell/(mu r)`. Hence

    |qdot|^2 = rdot^2 + (r thetadot)^2 = rdot^2 + ell^2/(mu^2 r^2).

Substituting into `E = (mu/2)|qdot|^2 - mu/r` and dividing by `mu/2` gives

    rdot^2 = 2E/mu + 2/r - ell^2/(mu^2 r^2) = -1/a + 2/r - ell^2/(mu^2 r^2),   (R)

which is the first claim.

*Turning points.* Multiply (R) by `r^2 > 0` and use `2E/mu = -1/a`:

    r^2 rdot^2 = -r^2/a + 2r - ell^2/mu^2.

At a turning point `rdot = 0`, so `r` solves `r^2 - 2 a r + a ell^2/mu^2 = 0`. Call this convex
quadratic `P(r)`, with minimum at `r = a` and minimum value `a^2(ell^2/(mu^2 a) - 1)`. Since (R)
reads `rdot^2 = -P(r)/(a r^2)`, a real motion (`rdot^2 >= 0` somewhere) forces `P <= 0` somewhere,
hence `min P <= 0`, that is `ell^2 <= mu^2 a`. Its discriminant is

    4 a^2 - 4 a ell^2/mu^2 = 4 a^2 (1 - ell^2/(mu^2 a)) >= 0.

Define

    e := sqrt(1 - ell^2/(mu^2 a)) in [0, 1).

Because `ell > 0`, `e < 1` (and `e = 1` would force `ell = 0`). The roots are
`r_- = a(1-e)` and `r_+ = a(1+e)`, and they satisfy `r_- r_+ = a^2(1-e^2) = a ell^2/mu^2`, i.e.
`ell^2 = mu^2 a(1-e^2)`.

Finally, (R) has the sign of the concave quadratic `-r^2/a + 2r - ell^2/mu^2` on its right side;
that quadratic is nonnegative exactly between its roots `r_-` and `r_+`. So `rdot^2 >= 0` exactly
on `[r_-, r_+]`, and `r` cannot leave that interval. Since `a > 0` and `e < 1`,
`r >= a(1-e) > 0`. QED

**Remark A.2b (semimajor axis).** The roots have midpoint `(r_- + r_+)/2 = a`. So `a` is the
semimajor axis and `e` the eccentricity. The identity `ell^2 = mu^2 a(1-e^2)` is the consumer's
equation (E) `1 - e^2 = L^2/(mu^2 a)`, re-derived here, not read from
[h6-shared-join-8](h6-shared-join-8-h-kepler-ellipse-invariant.chem.py).

### A.3 The period and the closure of the ellipse

On `(r_-, r_+)` we have `rdot != 0`, so time is a function of `r` on each branch. Define the radial
period

    T := 2 int_{r_-}^{r_+} dr / sqrt(-1/a + 2/r - ell^2/(mu^2 r^2)),

the factor two counting the outward and inward halves.

**Lemma A.3 (the period).** `T = 2 pi a^{3/2}`.

*Proof.* Treat first `0 < e < 1`. Put `r(xi) = a(1 - e cos xi)`, `xi in [0, 2 pi]`. Then `r`
increases from `r_-` at `xi = 0` to `r_+` at `xi = pi`, and returns to `r_-` at `xi = 2 pi`;
this parametrises one full radial oscillation. Let `u = 1 - e cos xi`, so `r = a u`,
`dr/d xi = a e sin xi`. Using `ell^2/mu^2 = a(1-e^2)`,

    -1/a + 2/r - ell^2/(mu^2 r^2)
      = (1/a)[ -1 + 2/u - (1-e^2)/u^2 ]
      = (1/(a u^2))[ -u^2 + 2u - (1-e^2) ]
      = (1/(a u^2))[ -(u-1)^2 + e^2 ]
      = (1/(a u^2))[ -e^2 cos^2 xi + e^2 ]
      = (1/a) e^2 sin^2 xi / u^2.

Hence `|rdot| = e |sin xi| / (sqrt(a) u)`, and

    |dt/d xi| = |dr/d xi| / |rdot| = a e |sin xi| / (e |sin xi| / (sqrt(a) u))
              = a^{3/2} u = a^{3/2}(1 - e cos xi).

Therefore, with `dt` and `dr` carrying the same sign on each branch so the absolute values combine
without a sign error,

    T = int_0^{2 pi} a^{3/2}(1 - e cos xi) d xi = a^{3/2} (2 pi - e [sin xi]_0^{2 pi})
      = 2 pi a^{3/2}.

The integrand has the finite limits `a^{3/2}(1-e)` at `xi = 0, 2 pi` and `a^{3/2}(1+e)` at
`xi = pi`, so the improper integrals at the turning points converge; no boundary term is lost.

The case `e = 0` is separate because the substitution is constant. There `r = a`, `rdot = 0`, and
(R) gives `ell^2 = mu^2 a`, so `r thetadot = ell/(mu a) = 1/sqrt(a)` and `thetadot = 1/a^{3/2}`;
the motion is uniform circular with period `T = 2 pi / thetadot = 2 pi a^{3/2}`. This agrees with
the limit `e -> 0` of the formula. QED

**Lemma A.4 (closure).** Over one radial oscillation the angle advances by `Delta theta = 2 pi`.

*Proof.* On each branch `d theta / d r = (d theta/dt)/(dr/dt) = (ell/(mu r^2))/rdot`, so

    Delta theta = 2 int_{r_-}^{r_+} (ell/(mu r^2)) dr / |rdot|.

With `r = a(1 - e cos xi)`, `dr = a e sin xi d xi`, and `|rdot| = e sin xi/(sqrt(a) u)` from A.3,

    (ell/(mu r^2)) dr / |rdot|
      = (ell/(mu a^2 u^2)) (a e sin xi d xi) / (e sin xi/(sqrt(a) u))
      = (ell/(mu sqrt(a))) d xi / u.

Thus

    Delta theta = 2 (ell/(mu sqrt(a))) int_0^{pi} d xi/(1 - e cos xi).

The elementary integral (B4) is `int_0^{pi} d xi/(1 - e cos xi) = pi/sqrt(1-e^2)`. Also
`ell/mu = sqrt(a(1-e^2))` by Lemma A.2 (both sides are positive). Therefore

    Delta theta = 2 (sqrt(a(1-e^2))/sqrt(a)) (pi/sqrt(1-e^2)) = 2 pi.  QED

So after time `T` the radius and the angle both return, and `(q, p)` returns. No smaller time does,
because `theta` is strictly monotone (`thetadot = ell/(mu r^2) > 0`). Thus `T` is the least period
and the flow satisfies `Phi_T = id` on the orbit.

### A.4 The mean motion in the energy and the Delaunay action

**Lemma A.5.** Define `omega = 2 pi/T`. Then
`omega = a^{-3/2} = (-2E/mu)^{3/2} = mu^3/I^3`, and `E = -mu^3/(2I^2)`.

*Proof.* By A.3, `omega = 2 pi/(2 pi a^{3/2}) = a^{-3/2}`. By A.2, `a = -mu/(2E)`, so
`1/a = -2E/mu > 0` and `a^{-3/2} = (1/a)^{3/2} = (-2E/mu)^{3/2}`. By the definition
`I = mu sqrt(a)`, `I^2 = mu^2 a`, hence `I^3 = mu^3 a^{3/2}` and `mu^3/I^3 = a^{-3/2}`. Finally,
`E = -mu/(2a)` and `a = I^2/mu^2`, so `E = -mu/(2 (I^2/mu^2)) = -mu^3/(2I^2)`. QED

### A.5 The derivative, and independence of the outer parameters

**Lemma A.6.** `dH_inner/dI = mu^3/I^3 = omega`, so `dI/dH_inner = 1/omega`. Nothing in `a, I,
omega` depends on the outer parameters `p` and `d`.

*Proof.* By A.5, `H_inner = E = -mu^3/(2 I^2)` as a function of `I > 0`. Differentiating,

    d/dI (-mu^3/(2 I^2)) = -mu^3/2 * (-2 I^{-3}) = mu^3/I^3 = omega.

This is nonzero, so `dI/dH_inner = 1/omega`. The quantities `a = -mu/(2E)`, `I = mu sqrt(a)`,
`omega = a^{-3/2}` are functions of `mu` and `E = H_inner` alone; the outer parameters `p` and `d`
of the consumer do not appear, and differentiating any of them in `p` or `d` gives zero. QED

### A.6 The theorem

Lemmas A.1 to A.6 together prove H-KEPLER-OMEGA. Conservation (A.1) gives the radial equation; A.2 gives the
semimajor axis, the eccentricity, and the collision floor; A.3 gives the period; A.4 gives closure
and the least-period statement; A.5 gives the mean motion in the three forms; A.6 gives the
derivative and the `p,d`-independence. No case of `E < 0`, `ell > 0` is left out: `e = 0` (circular)
is handled separately in A.3, and `0 < e < 1` is the general elliptic case. QED

## B. The analysis base (not read, stated)

The proof uses four textbook facts. They are the analysis base, not joins made by reading a source
of this tree.

* **B1 (one-variable calculus).** The fundamental theorem of calculus, the substitution rule for a
  `C^1` change of variable, and the derivative of `cos xi` is `-sin xi`. Used in A.1 and A.3.
* **B2 (the consumer's Hamiltonian ODE).** A solution `(q, p)` of `qdot = p/mu`,
  `pdot = -mu q/|q|^3` is `C^2` in time with `r > 0`. This is the definition of the flow in the
  consumer (sections 1 and 4); the conservation laws of A.1 are proved from it, not assumed.
* **B3 (positive square roots).** For `x > 0` the positive square root `sqrt(x)` is unique and
  `(sqrt x)^3 = x^{3/2}`; `x -> x^{-3/2}` is decreasing and positive on `(0, inf)`. Used in A.5.
* **B4 (the elementary integral).** For `0 <= e < 1`,
  `int_0^{pi} d xi/(1 - e cos xi) = pi/sqrt(1-e^2)`. Derivation, for completeness, with
  `t = tan(xi/2)`: `cos xi = (1-t^2)/(1+t^2)`, `d xi = 2 dt/(1+t^2)`, so
  `1 - e cos xi = [(1-e) + (1+e)t^2]/(1+t^2)` and the integral becomes

      int_0^inf 2 dt / [(1-e) + (1+e) t^2]
        = (2/(1-e)) (pi/2) / sqrt((1+e)/(1-e)) = pi / sqrt(1-e^2).

  Used in A.4.

No fact in B1-B4 is a claim about the three-body problem, and none is read from a note or paper.

## C. The consumer's instance

Take the setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).

1. **Section 1, lines 105-111.** Its `qddot = -q/|q|^3`, `E = H_inner`, `a = -mu/(2E)`,
   `I = mu sqrt(a)` are exactly the data of H-KEPLER-OMEGA; its display is A.4 and A.5. Read.
2. **Section 4, `T_* = 4 pi/omega_min + 1`.** The consumer needs `omega > 0` and bounded below.
   H-KEPLER-OMEGA gives `omega = a^{-3/2}` with `a = -mu/(2E)`; on the compact interval
   `E in [E_-, E_+] subset (-inf, 0)`, `-2E/mu` ranges in a compact interval of `(0, inf)`, so
   `omega` ranges in a compact interval of `(0, inf)` and `omega_min > 0` exists. `omega` depends
   only on `E`, so there is no separate variation in `p` or `d`. Read (section 4 and section 2's
   `1/omega_min`).
3. **Remark 4.2 and Lemma 6.1, `g_{2 pi} = id`.** The consumer writes "one Kepler period is
   `2 pi/omega`; hence `g_{2 pi} = Phi_{2 pi/omega}` returns every real elliptic state", and its
   program's `a_full_turn_is_the_identity_on_each_mode` records the same closure ("the Kepler
   ellipse closes after one period"). H-KEPLER-OMEGA's
   A.3 and A.4 prove that `2 pi/omega = T = 2 pi a^{3/2}` is the least period of the real elliptic
   state, so this step is supplied. The complex extension from the real elliptic set to the tube
   `U` is the consumer's own Lemma 4.1 and `T-Identity'` (section 10), not part of this join. Read.
4. **Section 6, `X_I = (1/omega) X_{H_inner}`.** The consumer uses `dH_inner/dI = omega`, i.e.
   `dI/dH_inner = 1/omega`, to write `X_I = (dI/dH_inner) X_{H_inner}` and to call `I` a primitive
   of `1/omega` in `H_inner`. This is A.6. Read.
5. **Section 7, `chi_D = (1/omega) W`.** Only the value `1/omega` and its holomorphy are used.
   `omega = a^{-3/2}` is a function of `E = H_inner`; on the consumer's complex disc avoiding
   `E = 0`, `omega = (-2w/mu)^{3/2}` is a holomorphic branch with `1/omega` holomorphic (section 2
   of the consumer). H-KEPLER-OMEGA supplies the identity and says nothing against the holomorphic branch;
   the consumer's section 2 is the analytic statement. Read.
6. **Section 9, `p,d`-independence.** A.6 states that `a, I, omega, 1/omega, X_I` depend only on
   `mu` and `E = H_inner`. This is the scalar content of the consumer's section 9. Read.

The one thing this file does **not** supply is the consumer's analytic extension of these real
formulas to a fixed complex tube and to complex time (its sections 2, 3 and 4). Those are separate
standard-analysis inputs the consumer already carries. H-KEPLER-OMEGA is the scalar/real Kepler law, which is
exactly what the task's source lines state.

## D. Sharpness: the hypotheses that cannot be dropped

1. **`E < 0` is needed for a finite period and `a > 0`.** For `E = 0` the motion is parabolic:
   `a = inf`, `T = inf`, and there is no period. For `E > 0` it is hyperbolic, with no return. So
   the sign in `a = -mu/(2E)` is not decoration. (The consumer's `K` has `E <= E_+ < 0`.)
2. **`ell > 0` is needed for an ellipse.** If `ell = 0` the motion is radial, `e = 1` in A.2,
   `r_- = 0`, and the orbit reaches `q = 0`; there is no positive collision floor and no periodic
   orbit. The consumer assumes `L >= l_0 > 0`.
3. **The normalization `GM_eff = 1` fixes the constant.** If the acceleration were `-kappa q/|q|^3`
   with `kappa > 0`, the same calculation gives `T = 2 pi sqrt(a^3/kappa)` and `omega^2 a^3 = kappa`,
   so `omega = a^{-3/2}` holds exactly at `kappa = 1`. The consumer's line 105 records
   `GM_eff = 1`; the companion program checks the general-`kappa` form
   (`a_nonunit_gravitational_parameter_leaves_its_square_in_the_law`). This is the one place the
   consumer's normalization enters, and it is stated there, not assumed here.
4. **The mass `mu` cancels from the period.** `T = 2 pi a^{3/2}` has no `mu`; `mu` enters only
   through `a = -mu/(2E)` and `I = mu sqrt(a)`. So the identity `omega = mu^3/I^3` is a rewriting
   of `omega = a^{-3/2}`, not a second dynamical fact.

## E. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo B1-B4:** conservation of energy and angular momentum; the
  radial equation; the turning points, eccentricity, semimajor axis, and collision floor; the
  period `T = 2 pi a^{3/2}`; the closure `Delta theta = 2 pi` (so `T` is the least period); the
  mean-motion identities `omega = a^{-3/2} = (-2E/mu)^{3/2} = mu^3/I^3`; `E = -mu^3/(2I^2)` and
  `dH_inner/dI = omega`; and `p,d`-independence. No case of `E < 0`, `ell > 0` is dropped.
* **No `sorry`:** the companion program has none, and `--sorries` lists none.
* **No join made by reading:** no note, leaf or paper is a premise. B1-B4 are general analysis,
  stated in full.
* **No open reduction:** the proof is not reduced to another open obligation. The ellipse relation
  `(E)` is re-derived here (A.2), so it is not a read join either.
* **The exact blocker to `strict_closed`:** B1-B4 are analytic. Chemlean works with exact
  arithmetic and its `change`/`lasts` machinery; it has no rule for a continuous real interval, a
  derivative in time, an integral, a substitution in an integral, or a conservation law. So the
  hand proof cannot be kernel-checked, exactly the "bar from an unshown analysis base" that
  [H-CLOSURE](H-CLOSURE.md) applies to the k7 clock family and that the consumer already records
  for its own section-10 inputs. A kernel-checked version would require a genuinely new chemlean
  rule (a real-analysis/ODE conservation base) with its part in `certificates.py`, its tests, and
  an ADR; that would be a separate chemlean pull request. It is **not** proposed or needed here:
  the join is a classical fact, and the standard derivation closes it without a new rule. This
  file does not edit chemlean.
* **Status:** `proved`, `strict_closed = false`, residual B1-B4 and the absent independent
  second-agent check in this pass.

## F. Checks

The companion program
[h6-shared-join-9-h-kepler-third-law.chem.py](h6-shared-join-9-h-kepler-third-law.chem.py) checks
only finite exact scalar algebra in the `p`-free, `d`-free constants `mu, E, a, I, omega, T`:
`a > 0` and `a(-2E/mu) = 1` from `2aE = -mu`; `a^{-3} = (-2E/mu)^3`; `I^2 = mu^2 a` and
`mu^6/I^6 = a^{-3}` from `I = mu sqrt(a)`; `sqrt(a^{-3}) = mu^3/I^3`; `E = -mu^3/(2I^2)`; the third
law `omega T = 2 pi`, `T = 2 pi a^{3/2}` gives `omega^2 = a^{-3}`; the energy and action forms of
`omega^2`; `d/dI(-mu^3/(2I^2)) = mu^3/I^3`; zero derivative in `p` and in `d`; and the general
`kappa` form `omega^2 a^3 = kappa`. It proves no integral, no derivative in time and no
conservation law; those are the hand proof above.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-9-h-kepler-third-law.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-9-h-kepler-third-law.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-9-h-kepler-third-law.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-9-h-kepler-third-law.chem.py

## G. Run results

Exact output in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    three_bodies/leaves/h6-shared-join-9-h-kepler-third-law.chem.py: ok (11 theorems; resting 11 on assumptions)
    three_bodies/leaves/h6-shared-join-9-h-kepler-third-law.chem.py: ok (11 theorems; resting 11 on assumptions)   [--sorries]
    ruff: All checks passed!
    ruff format --check: 1 file already formatted

`--sorries` lists no `sorry`. The eleven "resting on assumptions" are exactly the conditional form
of the join: every theorem takes as `given` one or more of its genuine hypotheses `E < 0`,
`2 a E = -mu`, `I = mu sqrt(a)`, `omega T = 2 pi`, `T = 2 pi a^{3/2}`, or the general-`kappa`
period. None is an unproven step; the hypotheses are the data of H-KEPLER-OMEGA. `--evidence` shows only
those `given` facts, no agreement, no measurement and no reduction. The program checks scalar and
symbolic-differentiation identities only; it checks no integral, no derivative in time and no
conservation law, which are the hand proof of sections A and B. Ruff and ruff format pass on the
program. No float run, no full test suite, and no `general_theorem.chem.py --sorries` run is made
here; those full-repo checks belong to the final judge. Only the two owned files were written (this
`.md`, and the program's docstring to match the proof); no other file, and no chemlean source, was
edited.

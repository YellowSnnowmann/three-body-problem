# h6-shared-join-8-h-kepler-ellipse-invariant: the Kepler ellipse invariant, proved once

Shared join **8** (a classical fact, not a chemlean rule): the Kepler ellipse invariant that the
consumer records as equation (E). The task source is
[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) section 1, lines 105-126, and
its program `the_ellipse_invariant_uses_mu_squared`. The consumer marks the relation "standard Kepler
theory", that is, a read join. This file derives it from the Laplace-Runge-Lenz (LRL) vector. The
join is no longer a read join: it is a theorem with a written proof.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, and no open reduction. The base is
the standard one-variable analysis of the consumer's section 10: the product rule, the chain rule
along a `C^1` curve, the derivative of `t |-> |q(t)|`, and "a `C^1` function on an interval with zero
derivative is constant". Chemlean checks the finite polynomial algebra but cannot check that base,
so by [H-CLOSURE](H-CLOSURE.md) the leaf is barred from strict closure exactly as the consumer is
barred for its own section-10 inputs. The statement itself is not weakened and no case is dropped.

## The shared statement

Let `mu > 0`. Let `q, p` be real vectors in `R^2` or `R^3` with `q != 0`. Write

    r = |q|,        L = |q x p|,        H(q,p) = |p|^2/(2 mu) - mu/r,

where `q x p` is the scalar `qx py - qy px` in the plane and the vector cross product in `R^3`; `L`
is always the nonnegative scalar magnitude. Define the LRL vector

    A = p x L - mu^2 q/r.

In `R^3`, `L` in the first term is the vector `q x p` and `p x L` is the vector cross product. In the
plane, view both vectors as `(qx, qy, 0)`, `(px, py, 0)`; then `q x p = (0, 0, L)` and
`p x L = (py L, -px L, 0)`. This is the convention of the companion program.

**KI (Kepler ellipse invariant).** At every state with `r > 0`:

1. `|A|^2 = mu^4 + 2 mu H L^2`;
2. `e^2 := |A|^2/mu^4 = 1 + 2 H L^2/mu^3`;
3. with `a := -mu/(2H)` when `H < 0`:
   `1 - e^2 = 2|H| L^2/mu^3 = L^2/(mu^2 a)`;
4. `a (1 - e^2) = L^2/mu^2`.

Moreover, on every `C^1` solution of the Kepler ODE `q'' = -q/|q|^3` (with `p = mu q'`), the three
quantities `L`, `H` and `A` are constant in time. Hence `e` is constant on the orbit.

For real states, `e` is the eccentricity of the conic `A.q = L^2 - mu^2 r`, and `a` is its
semimajor axis when `H < 0`. In particular `H < 0` and `L > 0` give `0 <= e < 1`. The task's
`mu = 1` case is the special case `mu = 1`; the consumer and the program use general `mu`, and the
proof below is for general `mu`.

**Why the statement is not weakened.** It keeps the consumer's general `mu`, its exact power
`L^2/(mu^2 a)` (not `mu a`), its energy sign `H < 0`, its definition `a = -mu/(2H)`, and its
`L = |q x p|`. The only extra words are the definitions of `A` and `e`; they are what make the
sentence provable. No inequality is assumed and no covariance claim is made.

## Consumer

Only one consumer is listed in the task.

* **[h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md)**, section 1, "Ellipse
  invariant", lines 113-120. It states, with `k = mu`,
  `e^2 = 1 + 2 H_inner L^2/(mu k^2)` and, since `a = -mu/(2H_inner)`,
  `1 - e^2 = 2|H_inner| L^2/mu^3 = L^2/(mu^2 a)` (equation (E)), and insists on `mu^2 a`, not
  `mu a`. That is exactly KI 2 and KI 3 below. Its program
  `the_ellipse_invariant_uses_mu_squared` checks only the circular sample `mu=2, a=3, e=0`, giving
  `L^2 = mu^2 a = 12` against the wrong `mu a = 6`; it does not derive KI. I read the program.

  The same section uses (E) once more, and also needs the conservation below. (i) The collision floor
  is `1 - e^2 = L^2/(mu^2 a) >= l_0^2/(mu^2 a_max) =: c_0 > 0`, from `L >= l_0` and `a <= a_max`; it
  needs only KI 3 and the positivity of `1 - e^2`. (ii) Sections 4 and 6 use that the flow conserves
  `H_inner` and the angular momentum (`omega` is constant along the flow, and `L != 0` on `K`); that
  is part C below. Section 2 then continues the eccentricity data holomorphically on the complex
  tube. The identities KI are polynomial or rational identities in `(q, p, r)`, and the conservation
  is the same finite cancellation under the complex ODE, so the displayed equalities hold on the
  complex domain wherever `r^2 = q.q`, `r != 0`, `H != 0` and `L != 0`. The geometric reading of `e`
  and `a` is used only on the real set `K`, where the state is real.

I read sections 1, 2, 4, 5, 6 and 11 of the consumer in full; I read sections 7 to 10 to check that
no other passage uses (E), `H` conservation or eccentricity. No statement of the consumer is a
premise below: only its statement of what is to be proved is matched.

## Sources actually read

* The consumer [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): section 1 read
  in full; sections 2, 4, 5, 6 and 11 read; sections 7 to 10 scanned for uses of the invariant.
* Its program [h4-k3-twist-fixed-tube-majorant.chem.py](h4-k3-twist-fixed-tube-majorant.chem.py):
  `the_ellipse_invariant_uses_mu_squared` and `the_collision_floor_is_positive_with_mu_squared` read.
* No paper or textbook was read. The standard analysis base (part H) is recalled and stated, not
  looked up. In particular no unread source is quoted for the LRL derivation; the derivation is
  given here.

## Joins made by reading (none)

No assertion of another leaf, note or paper is a premise. The only inputs are the definitions of
`H`, `L`, `A` and `e`; the Kepler ODE; and the standard analysis base of part H. `A` being conserved
is derived in part C, not read. Chemlean checks the finite algebra in the companion program; the
calculus base is the same one the consumer's section 10 already carries, so this file adds no
problem-specific read join.

## A. The algebraic identities at one state

All identities below are polynomial or rational identities in the coordinates and `r`, valid over
`R` and, wherever the denominators are nonzero, over `C` by the same computation. Work in `R^3`;
the planar case is the slice `z = 0`.

**A.1 (`L` is perpendicular to `q` and `p`).** `q x p` is perpendicular to `q` and to `p`, so
`q.L = 0` and `p.L = 0`. In the plane, `L = qx py - qy px` and
`p.(p x L) = px py L - py px L = 0`, `q.(p x L) = qx py L - qy px L = L^2`; the same two facts.

**A.2 (`|p x L|^2 = |p|^2 L^2`).** By Lagrange's identity,
`|p x L|^2 = |p|^2 |L|^2 - (p.L)^2 = |p|^2 L^2`, since `p.L = 0` and `|L| = L`.

**A.3 (`(p x L).q = L^2`).** `(p x L).q = L.(q x p) = L.L = L^2`.

**A.4 (`|A|^2 = |p|^2 L^2 - 2 mu^2 L^2/r + mu^4`).** Expanding `A = p x L - mu^2 q/r`:

    |A|^2 = |p x L|^2 - (2 mu^2/r) (p x L).q + (mu^4/r^2) |q|^2
          = |p|^2 L^2 - 2 mu^2 L^2/r + mu^4,

using A.2, A.3 and `|q| = r`.

**A.5 (`|p|^2 = 2 mu H + 2 mu^2/r`).** This is the definition `H = |p|^2/(2 mu) - mu/r` solved
for `|p|^2`.

**A.6 (KI 1).** Substitute A.5 into A.4:

    |A|^2 = (2 mu H + 2 mu^2/r) L^2 - 2 mu^2 L^2/r + mu^4 = mu^4 + 2 mu H L^2.

**A.7 (the conic equation).**

    A.q = (p x L).q - (mu^2/r)(q.q) = L^2 - mu^2 r,

by A.3 and `q.q = r^2`.

**A.8 (KI 2).** Divide A.6 by `mu^4` and use `e^2 = |A|^2/mu^4`:

    e^2 = 1 + 2 H L^2/mu^3.

This is the displayed equation of the consumer with `k = mu`.

## B. The conic and the eccentricity (real states)

Assume now the state is real and `L > 0`; write `p_sl := L^2/mu^2` (the semilatus rectum). Let
`e = |A|/mu^2 >= 0`. By A.7,

    A.q = |A| r cos(nu) = mu^2 e r cos(nu) = L^2 - mu^2 r,

where `nu` is the angle from the fixed vector `A` to `q` (if `A = 0`, take `e = 0` and omit `nu`).
Dividing by `mu^2 r`,

    r (1 + e cos(nu)) = L^2/mu^2 = p_sl.        (B.1)

If `e = 0`, then A.7 gives `r = L^2/mu^2 = p_sl`, a circle of radius `p_sl` and eccentricity `0`;
its semimajor axis is `p_sl`.

If `e > 0`, (B.1) is the focus-at-the-origin conic with eccentricity `e` and semilatus rectum
`p_sl`. For `0 <= e < 1` it is an ellipse. Its pericentre and apocentre radii are
`p_sl/(1+e)` and `p_sl/(1-e)`, so its semimajor axis is

    a_conic = (1/2)(p_sl/(1+e) + p_sl/(1-e)) = p_sl/(1 - e^2).        (B.2)

For `e = 1` it is a parabola and for `e > 1` a hyperbola; in all cases `|A|/mu^2 = e` is the
eccentricity of the conic (B.1). This is the only place where `e` is identified geometrically.

For `L = 0`, `q` and `p` are parallel; A.7 reads `A.q = -mu^2 r`, while `A = -mu^2 q/r`, so
`e = 1` and (B.1) degenerates to a radial line. KI 2 gives `e^2 = 1`, and KI 3 gives
`1 - e^2 = 0 = L^2/(mu^2 a)`. The consumer has `L >= l_0 > 0`, so the degenerate case is recorded
but not used.

## C. The dynamics: `L`, `H` and `A` are conserved

Let `t |-> (q(t), p(t))` be a `C^1` solution of the Kepler ODE, so `q' = p/mu` and
`p' = -mu q/r^3`, with `r = |q| > 0` on its interval. The product rule and the chain rule give the
following. The companion program checks each finite cancellation in components.

**C.1 (`L` is conserved).**

    L' = (q x p)' = q' x p + q x p' = (p/mu) x p + q x (-mu q/r^3) = 0 + 0 = 0.

**C.2 (`r' = q.p/(mu r)`).** Differentiate `r^2 = q.q`: `2 r r' = 2 q.q' = 2 q.p/mu`, so
`r' = q.p/(mu r)`.

**C.3 (`H` is conserved).**

    H' = (p.p')/mu - mu d(1/r)/dt
       = (p.(-mu q/r^3))/mu + mu r'/r^2
       = -(q.p)/r^3 + mu (q.p/(mu r))/r^2 = -(q.p)/r^3 + (q.p)/r^3 = 0.

**C.4 (`A` is conserved).** By C.1, `L` is constant, so `(p x L)' = p' x L`. Also
`(mu^2 q/r)' = mu^2(q'/r - q r'/r^2)`. Hence

    A' = p' x L - mu^2 (q'/r - q r'/r^2)
       = (-mu q/r^3) x L - mu^2 (p/(mu r)) + mu^2 q (q.p/(mu r))/r^2
       = -mu (q x L)/r^3 - mu p/r + mu q (q.p)/r^3.

By the vector triple product, `q x L = q x (q x p) = q (q.p) - p (q.q) = q (q.p) - p r^2`. Therefore

    -mu (q x L)/r^3 = -mu q (q.p)/r^3 + mu p/r,

and the three terms of `A'` cancel: `A' = 0`.

**C.5 (consequences).** `L` and `H` are constant on the orbit, and `A` is a constant vector. Thus
`e = |A|/mu^2` is constant. KI 2 is an identity at each time, and all its terms are constant; KI 3
and KI 4 below then hold with the same constant `e`. In particular the eccentricity of the conic
(B.1) does not change along the orbit.

## D. The semimajor axis and the `mu^2` arithmetic

Assume `H < 0` and put `a := -mu/(2H) > 0`. This is the consumer's `a = -mu/(2E)`, and it is also
the conic semimajor axis by B.2 and D.2 below.

**D.1 (KI 3).** From KI 2, `1 - e^2 = -2 H L^2/mu^3 = 2|H| L^2/mu^3`. Since `a = mu/(2|H|)`,

    L^2/(mu^2 a) = L^2/(mu^2 . mu/(2|H|)) = 2|H| L^2/mu^3 = 1 - e^2.

This is the consumer's equation (E) with `mu^2 a`, not `mu a`. The exact power `mu^2` comes from
`a = mu/(2|H|)` together with the `mu^3` denominator of KI 2: one `mu` from the energy and two from
`e^2`. The consumer's program checks the same power on a circular sample.

**D.2 (KI 4).** Multiply D.1 by `mu^2 a`: `mu^2 a (1 - e^2) = L^2`, that is
`a (1 - e^2) = L^2/mu^2 = p_sl`. Comparing with B.2, `a = p_sl/(1 - e^2) = a_conic`, so the `a` of
D.1 is the conic semimajor axis. Equivalently, `L^2 = mu^2 a (1 - e^2)`, the form the consumer's
program checks.

**D.3 (range of `e`).** For `H < 0` and `L > 0`, KI 2 gives `e^2 = 1 - L^2/(mu^2 a) < 1`, so
`0 <= e < 1`, and D.1 gives `1 - e^2 > 0`. If `L = 0`, `e = 1` by part B. The sign is the
consumer's: on `K`, `H_inner <= E_+ < 0` and `L >= l_0 > 0`, hence `e <= e_max < 1`. The collision
floor follows from D.1 with `a <= a_max = -mu/(2E_+)` and `L >= l_0`:

    1 - e^2 = L^2/(mu^2 a) >= l_0^2/(mu^2 a_max) = c_0 > 0.

This uses only KI 3 and positivity; nothing is assumed about a particular orbit.

**D.4 (periapsis form).** At periapsis `r_p = a(1-e)` the position and velocity are perpendicular, so
`L = |q x p| = mu |q x q'| = mu r_p v_p`, that is `L^2 = mu^2 a^2 (1-e)^2 v_p^2`. The specific
energy is `E_m = |q'|^2/2 - 1/r = H/mu = -1/(2a)` by C.3 and `a = -mu/(2H)`. At periapsis
`v_p^2/2 = 1/r_p - 1/(2a) = 1/(a(1-e)) - 1/(2a) = (1+e)/(2a(1-e))`, so
`v_p^2 = (1/a)(1+e)/(1-e)`. Substituting gives `L^2 = mu^2 a (1-e^2)`, agreeing with D.2. This is
the consumer's "equivalently at periapsis" sentence; both lines are consequences of C.3 and D.2,
not new assumptions. (The program does not check this paragraph; D.2 is already proved without it,
so no join rests on it.)

## E. The consumer's instance, checked

Take the inner relative problem of the consumer: `mu = G m_i m_j/(m_i+m_j)`,
`H_inner = |p|^2/(2 mu) - mu/|q|`, `L = |q x p|`, `a = -mu/(2 E)` with `E = H_inner < 0`. Then KI 1
is A.6, KI 2 is A.8 with `k = mu`, KI 3 is D.1, and KI 4 is D.2. Every symbol matches: the same
`mu`, the same `L` (canonical momentum, so `L = mu |q x q'|`), the same sign convention
`q'' = -q/|q|^3` (the consumer's "Kepler parameter one"), the same `a = -mu/(2H_inner)`. The
consumer's two uses of (E) (collision floor; holomorphic continuation on `D`) are covered by D.3
and the complex remark in the Consumer section. The consumer's `mu^2 a` arithmetic is D.1 and D.2.

## F. The companion program

[h6-shared-join-8-h-kepler-ellipse-invariant.chem.py](h6-shared-join-8-h-kepler-ellipse-invariant.chem.py)
checks the finite algebra of parts A and C in exact arithmetic over the rationals:

* `cross_second_factor_is_L_squared` and `norm_square_of_p_cross_L`: A.2 and A.3 in components;
* `angular_momentum_is_conserved` and `energy_is_conserved`: C.1 and C.3 in components;
* `lrl_norm_identity_components`: A.4, under the definition `r^2 = q.q`;
* `lrl_norm_is_mu4_plus_two_mu_H_L2`: A.6, under the same definition;
* `lrl_vector_is_conserved`: C.4 in components, using C.1 for the constancy of `L`;
* `conic_equation_components`: A.7;
* `eccentricity_squared_is_one_plus_two_H_L2_over_mu3`: A.8;
* `ellipse_invariant_uses_mu_squared`: D.1 with `H < 0` and `a = -mu/(2H)`, including `a > 0`;
* `semilatus_rectum_is_L2_over_mu2`: D.2;
* `the_power_is_mu_squared_not_mu`: the circular sample `mu=2, a=3, e=0`, `L^2 = 12` against
  `mu a = 6`, the consumer's fourth-pass repair;
* `one_exact_inner_kepler_state`: the exact state `mu=2, q=(3,0), p=(0,1)` checks `r=3`, `L=3`,
  `H=-5/12`, `A=(-1,0)`, `e=1/4`, `a=12/5`, KI 2 and KI 3 all at once.

The program proves no ODE and no calculus statement: `angular_momentum_is_conserved` and the other
finite cancellations are polynomial identities under the substitutions `q' = p/mu`,
`p' = -mu q/r^3`, `r' = q.p/(mu r)`. The chain rule that produces those substitutions is the
analysis base of part H. No float run is made. There is no named `sorry`.

**Run results.** `uv run chemlean three_bodies/leaves/h6-shared-join-8-h-kepler-ellipse-invariant.chem.py`
prints `ok (13 theorems; resting 4 on assumptions)`. `--evidence` shows the four assumptions are all
the single definition `-qx^2 - qy^2 + r^2 == 0`, that is `r^2 = q.q`; they are the definition of
`r = |q|`, not a new join. `uv run chemlean --sorries ...` lists no sorry. `uv run ruff check` and
`uv run ruff format --check` pass on the file.

## G. What is proved, and the exact blocker to strict closure

**Proved, every step shown.** A.1 to A.8 (the algebraic identities, including KI 1 and KI 2),
B.1 and B.2 (the conic equation, the identification of `e` as the eccentricity, the semimajor
axis), C.1 to C.5 (conservation of `L`, `H`, `A`, hence constancy of `e`), D.1 to D.4 (KI 3,
KI 4, the sign and range, the collision-floor input), and E (the consumer's instance). The
consumer's `mu^2 a`, not `mu a`, is D.1.

**Named sorries:** none. **Joins made only by reading:** none. **Open reductions:** none.
**Missing cases:** the plane and `R^3` are both covered (the plane is the `z = 0` slice); `L > 0`
and `L = 0` are both recorded; `H < 0` (the consumer's case) is the sign used in KI 3 and D.3;
`A = 0` (circular) is separated in part B.

**Exact blocker to strict closure.** The proof uses the product rule, the chain rule along a `C^1`
curve, the derivative of `t |-> |q(t)|`, and "derivative zero on an interval implies constant".
Chemlean checks finite polynomial algebra, not these. Under [H-CLOSURE](H-CLOSURE.md) a node is
closed only with no `sorry`, no read join, no open reduction, no missing case **and** no bar from an
unshown analysis base. The first four hold; the last does not. This is the same bar the consumer
records for its own section 10, and the same one the sibling
[h6-shared-join-7-h-ode-uniqueness](h6-shared-join-7-h-ode-uniqueness.md) records. So
`strict_closed` is left false, and the honest verdict is **proved, not strictly closed**. A reader
who accepts the standard calculus base can check the whole argument, and chemlean checks the exact
arithmetic. No new proof rule is needed; no change to chemlean is asked for.

## H. The standard analysis base (not read, stated)

The proof of parts B and C uses only the following textbook facts. They are not read from a paper,
a note or another leaf; they are stated here for the reader.

* **Product rule and chain rule** for `C^1` curves into `R^N`. Used to differentiate `q x p`,
  `p.p` and `H` in part C.
* **Differentiation of `r = |q|`.** From `r^2 = q.q`, `2 r r' = 2 q.q'`, so `r' = q.p/(mu r)`
  (C.2).
* **Derivative zero implies constant** on an interval, for a `C^1` function. This is what turns
  `L' = H' = A' = 0` into the constancy of `L`, `H`, `A` and hence of `e` (C.5).
* **Vector triple product (Lagrange's formula)** `q x (q x p) = q (q.p) - p (q.q)`, used in C.4.
* **The focus-directrix conic.** Equation (B.1) for `0 <= e < 1` describes an ellipse with
  eccentricity `e`; its extremal radii are `p_sl/(1+-e)`, giving B.2. This is a definitional
  geometric reading of the algebraic equation (B.1), not a quoted theorem.

These are the same inputs the consumer's section 10 already carries. Chemlean cannot check them,
which is the exact bar to strict closure recorded in part G.

# r2-g4-moser-not-needed: Moser normalisation is not part of the argument

Round 2 leaf for gap G4, serving [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md).
Kind: textbook. Program: [r2-g4-moser-not-needed.totum.py](r2-g4-moser-not-needed.totum.py).

**Verdict: proved-conditional.** Parts (i), (ii) and (iii) are shown by hand and by scalar
programs. The conditions are: Herman's theorem as printed (S, proof not read), the chart facts of
h43-herman-normal-form (R1 to R3 there), and one named `sorry` C for textbook calculus.
Nothing was weakened. Adversarial check (round 2) corrected one false remark: a `C^4` lower bound in `||a_lambda||` does exist (Claim B'). One claim in the task is made sharper (see 2.4): the correction `e` is
nonzero exactly when the density depends on `lambda`, and it is then small only if that
dependence is small.

## Joins made by reading, and sources

- Herman's theorem, as printed in Lazzarini-Marco-Sauzin arXiv:1507.02050 sec 3.6 (hypotheses
  (3.53) to (3.55), comment 1): **read** in leaf
  [r2-g4-herman-statement-read](r2-g4-herman-statement-read.md), not re-read here. Herman's own
  text (Asterisque 103-104, 1983): **not read, quoted only**. The truth of the theorem is the
  `sorry` S of that leaf. Nothing here proves it.
- Moser 1965, *On the volume elements on a manifold*: **not read, quoted by title only**. Nothing
  rests on it. The change in part 2 is built by hand, and it does not use Moser's theorem.
- Note 184 sec 4 (the density `2 pi p^2 dt^dlambda` and the intersection argument) and leaf
  h43-herman-normal-form sec 7 (the density `~ 2 pi p^5 |Omega0'|^-1 dr^dlambda`): **read**. The
  value of the density is taken from there and is not re-derived.
- Join J1: the map `Psi: (lambda,t) -> (lambda,r)` is a diffeomorphism of the strip onto the
  cylinder, with `lambda` unchanged (h43-herman-normal-form part 2, shown there, conditional on
  R1 to R3).
- Join J2: the base map `G` on the graph has the intersection property for every simple essential
  curve in the working band (note 184 sec 4; leaf h42-area-density-and-crossing, `proved-conditional`
  with its own joins). I take that as given. I do not use how it is proved except in part 3.
- Join J3: the density `a` is a positive `C^1` function on the closed cylinder. Sorry C is textbook
  calculus: implicit function derivative, Leibniz rule, norm containment.

## Setting

After `Psi` the graph map is `F(lambda,r) = (lambda + gamma0 + r, r + phi(lambda,r))` on
`A = T x [-2,2]`, with `phi` small in `C^4` (h43-herman-normal-form part 3). The invariant
two-form restricted to the graph is `omega = a(lambda,r) dlambda^dr` with `a > 0`, and

    a = 2 pi p^5 |Omega0'|^-1 (1 + small)

is not constant. The worry in the README: Herman needs `dlambda^dr`.

## 1. Part (i): Herman's theorem has no area hypothesis

Read from the printed statement (leaf r2-g4-herman-statement-read, sec 2, fact (iii)): the
hypotheses are `delta > 0`; `gamma` with `0 < Gamma <= q|q gamma - p|` for all `q >= 1`, `p`;
`F` an embedding of the exact form `(theta + gamma + r, r + phi)` with `phi` in `C^4`; the
essential circle intersection property; and the size bound (3.54) on the derivatives of `phi` of
orders 1 to 4. "Symplectic" occurs only in comment 1, where the paper explains why *its own* map
has the intersection property. It is a remark, not a hypothesis.

So a non-constant `a` violates nothing. The hypothesis that must be shown for `F` is the
intersection property. Reading, not checked: if a different statement of the theorem (for
instance Herman's 1983 text, not read) has an area hypothesis, this part fails. I found no
sign of one in the text I read.

## 2. Part (ii): the Moser repair breaks the exact first slot

### 2.1 The family of changes

Let `abar > 0` be a constant and `c(lambda)` any `C^1` function. Put

    s(lambda,r) = c(lambda) + (1/abar) * integral_0^r a(lambda,r') dr',     Phi(lambda,r) = (lambda, s(lambda,r)).

Then `s_r = a/abar > 0`, so each fibre map `r -> s` is increasing and `Phi` is a diffeomorphism
onto its image. Since `dlambda^ds = s_r dlambda^dr`, we get `omega = abar dlambda^ds`: the form
becomes constant. Every fibre-preserving change with `d_r s = a/abar` has this shape, `c` being
the constant of integration in `r`. (Moser's theorem produces some change with constant form.
The fibre-preserving ones are the family named in the task, and the only ones where `lambda` is
untouched. A change that moves `lambda` is treated in 2.5.)

A side remark about the domain. The image of `{|r| <= 2}` under `Phi` is the set
`c(lambda) + [S_-(lambda), S_+(lambda)]` with `S_+(lambda) - S_-(lambda) = (1/abar) integral_{-2}^{2} a dr`.
It is a product cylinder only if `integral_{-2}^{2} a dr` does not depend on `lambda` (and then we
choose `c` to centre it). So the family does not even preserve the shape of the domain unless the
fibre area is constant in `lambda`. This is a second cost, separate from the first slot.

### 2.2 The conjugated first slot

Let `R(lambda,s)` be the inverse of `r -> s(lambda,r)`, and `e(lambda,s) = R(lambda,s) - s`. The map
`F' = Phi o F o Phi^-1` has first slot `lambda + gamma0 + R(lambda,s) = lambda + gamma0 + s + e(lambda,s)`,
because `F` has first slot `lambda + gamma0 + r` with `r = R(lambda,s)` and `Phi` leaves `lambda` alone.
So `F'` has the form `theta + gamma + r` (twist one, no correction) **iff** `e == 0`.

### 2.3 The exact formula for `e_lambda`

Differentiate `s(lambda, R(lambda,s)) = s` in `lambda` at fixed `s`: `s_lambda + s_r R_lambda = 0`, with
`s_lambda = c'(lambda) + (1/abar) integral_0^R a_lambda dr'` (Leibniz; the `R_lambda` term is
`s_r R_lambda`, already counted). Multiply by `abar`:

    abar c' + J + a(lambda,R) R_lambda = 0,   J = integral_0^R a_lambda dr'

(scalar step `implicit_derivative_of_the_inverse_fibre_coordinate`). Since `e_lambda = R_lambda`
(`s` is held fixed):

    e_lambda(lambda,s) = - N(lambda,R) / a(lambda,R),     N(lambda,R) = abar c'(lambda) + integral_0^R a_lambda(lambda,r') dr'.

### 2.4 Nonvanishing and the lower bound

**Claim A.** `e_lambda == 0` on the image iff `a_lambda == 0` and `c' == 0`. And `e == 0` iff
`a == abar` and `c` is constant (then `s = r` up to that constant, taken to be 0).

*Proof.* `e_lambda = -N/a`, so `e_lambda == 0` iff `N == 0` for all `(lambda,R)`. `N = abar c'(lambda) +
integral_0^R a_lambda`. If `N == 0` then differentiating in `R` gives `a_lambda == 0` (Leibniz,
sorry C), and then `abar c' == 0`. The converse is read off the formula. For the second sentence:
`e == 0` means `R(lambda,s) = s`, i.e. `s(lambda,r) = r`, so `s_r = a/abar = 1` and `c = 0`. `qed`.

*Result.* The first slot keeps the form `theta + gamma + r` only if `a` is the constant `abar`, which
is to say only when no change was needed. When `a = a(r)` depends on `r` alone, `e` is a function of
`s` alone and not zero, so the twist is no longer 1; there the right move is to stay in the chart
`r`, where the first slot is exact. The interesting case is `a_lambda != 0`.

**Claim B (lower bound).** For every `c`,

    ||e||_{C^4} >= ||e_lambda||_{C^0} >= (1/2) sup_{lambda; r1 < r2} | integral_{r1}^{r2} a_lambda(lambda,r') dr' | / ||a||_{C^0}.

*Proof.* Take `lambda`, `r1 < r2` and `I = integral_{r1}^{r2} a_lambda`, assumed `> 0` (else swap the
roles of the two ends or change sign). Then `N(lambda,r2) - N(lambda,r1) = I`
(`the_numerator_difference_is_the_r_integral_of_a_lambda`; the unknown `c'` cancels). Either
`N(lambda,r1) <= -I/2` or `N(lambda,r2) > I/2`
(`one_of_the_two_numerators_is_at_least_half_the_integral`). So some `R in {r1,r2}` has
`|N| >= I/2`, and `|e_lambda| = |N|/a >= (I/2)/||a||_{C^0}` at the point `(lambda, s(lambda,R))`. The
`C^4` norm contains the `C^0` norm of the first derivative (sorry C, trivial). `qed`.

The bound does not depend on `c`: no choice of the constant of integration helps. It is sharp up
to the factor 2 in the example below.

**Corollaries in the words of the task.**

- If `a_lambda` has a fixed sign on a block `lambda in L`, `r in [r1,r2]` with `|a_lambda| >= m` there,
  then `||e||_{C^4} >= (1/2)(r2 - r1) m / ||a||_{C^0}`. In particular, with the whole strip
  `[-2,2]` and `|a_lambda| >= m` of one sign on it: `||e||_{C^4} >= 2 m / ||a||_{C^0}`.
- **Claim B' (bound in `a_lambda` itself, added in adversarial check).** `e_s = R_s - 1 = abar/a(lambda,R) - 1`.
  Differentiate in `lambda` at fixed `s`: `e_{s lambda} = -abar a^-2 (a_lambda + a_r R_lambda)`, with
  `R_lambda = e_lambda`. So `a_lambda = -(a^2/abar) e_{s lambda} - a_r e_lambda`, and as `(lambda,s)` runs over the image,
  `(lambda,R)` runs over the whole domain. Hence

      ||e||_{C^4} >= ||a_lambda||_{C^0} / ( ||a||_{C^0}^2 / abar + ||a_r||_{C^0} ).

  This is the bound the task asked for, in terms of `||d_lambda a||`. It needs `a` in `C^3` for `e` to be in `C^4`
  (J3 above says only `C^1`; the bound is meaningful for the `C^2` part of the norm with `a` in `C^1`). It uses the
  derivatives `e_s`, `e_{s lambda}`, which Claim B does not. The scalar algebra is checked in
  `derivative_of_e_s_gives_a_lambda_in_terms_of_e`. Claim B and B' are different: B is a bound for `e_lambda`
  that is independent of `c`; B' bounds `||e||_{C^4}` below by the whole `a_lambda`, with a constant that
  involves `a_r`. (An earlier draft said such a bound "does not exist". That was wrong for the `C^4` norm.
  It is right only for `||e_lambda||_{C^0}` alone, where fast `r`-oscillation of `a_lambda` can make `e_lambda` small.)
- Example. `a = 1 + eps cos(2 pi lambda)`, no `r` dependence, `c = 0`, `abar = 1`. Then
  `a_lambda = -2 pi eps sin(2 pi lambda)`, and over `[-2,2]` the integral is `-8 pi eps sin(2 pi lambda)`,
  of size `8 pi eps` at `lambda = 1/4`. Claim B gives `||e_lambda|| >= 4 pi eps / (1 + eps)`. The true
  value at `lambda = 1/4`, `R = 2` is `N/a = 4 pi eps`: the bound loses only the factor `1 + eps`
  here (`relative_density_example_lower_bound_arithmetic` checks `4 eps/(1+eps) < 4 eps`; the
  `pi` factor is common to both sides).
- Size in our setting. By note 184 sec 4, `a` is `2 pi p^5 |Omega0'|^-1` up to a relative error
  that the graph error `O(p^J)` makes small. So `a_lambda / a` is `O(p^J)` and Claim B gives only
  a **lower bound of that tiny size**, not a large defect. The honest conclusion is: `e` is small
  but is **not zero** in general (it vanishes only if the graph error vanishes in the sense of
  `a_lambda`). I have not computed that it is nonzero for the real graph. I only show that
  nothing in the argument forces it to vanish. Even if `e` is small, Herman's theorem as printed
  does not cover `lambda + gamma0 + s + e`: the first slot is a hypothesis (fact (ii) of
  r2-g4-herman-statement-read), and the threshold (3.54) bounds `phi`, not `e`. A perturbative
  version (twist `1 + small`) is not in the text I read.

### 2.5 The second change cannot absorb the correction

The task says "unless `a` depends on `lambda` only through a factor that a second change can
absorb, and the second change generally moves the first slot again". Here is that statement made
precise for the factor case.

Let `a = b(lambda) a0(r)`. Do the first change in `r` alone (`s = A0(r)`, `A0' = a0`), then `omega =
b(lambda) dlambda^ds`. A second change `mu = M(lambda)`, `M' = b/bbar` makes the form `bbar dmu^ds`. It moves the
first slot to

    M( M^-1(mu) + gamma0 + s' ),   with s' the new radial coordinate, s' = R(s) the old radial one.

For this to equal `mu + gamma0 + s'` for all `mu` and all `s'` in an interval, differentiate in
`s'`: `M'( M^-1(mu) + gamma0 + s' ) = 1` for all `mu` and `s'`. As `mu` runs over the circle the
argument runs over the whole circle, so `M' == 1`, i.e. `b == bbar` constant
(`a_lambda_reparametrisation_moves_the_first_slot_only_by_a_translation` checks the last algebra
step). So **the second change keeps the first slot iff it is a translation, iff `b` was constant**.
Combined with the first change this shows, for the factor case, that the pair of changes keeps the
form exactly when `a` is constant. (A change that moves both variables might do better in
principle. I did not examine it. The claim "Moser is not usable" is therefore proved for the
fibre-preserving family and for `lambda`-reparametrisations, and not for all conjugacies.)

## 3. Part (iii): the route is intersection by Stokes with variable density

The only property of the chart used is: **`F = Psi G Psi^-1` has the essential circle intersection
property.**

*Proof from J1 and J2.* Let `C` be a simple essential curve in the cylinder `A`. Because `Psi` keeps
`lambda`, the curve `Psi^-1 C` is simple, lies in the working band, and has degree one in `lambda`:
it is essential. By J2 `G(Psi^-1 C)` meets `Psi^-1 C`. Apply `Psi`: `F(C)` meets `C`. `qed`. (The
curves of the definition lie in the strip, which is a smaller band than the one where J2 holds.)

J2 itself, in the smooth case, is Stokes with the density `a > 0` (h42-area-density-and-crossing
sec 5): if `C` and `G(C)` were disjoint, the region `W` between them has `integral_W omega > 0`,
since `a > 0`, and `integral_W omega = integral_{G C} theta - integral_C theta = 0` by exactness of the
graph map. Only `a > 0` enters, never `a = const`. The follow-up leaf named in the task,
`r2-g4-stokes-intersection`, was not available to me; this paragraph is a recall of h42 sec 5 and
is not a new proof. The non-smooth case (Jordan curves) is the polygon argument of h42, joins as there.

So the chain is: density positive (note 184 sec 4) -> Stokes gives intersection for `G` (h42) ->
`Psi` preserves it (above) -> Herman applies to `F` with exact form `(lambda + gamma0 + r, r + phi)`
(h43-herman-normal-form), with `phi` small in `C^4`. Moser normalisation does not occur. The
density enters only through `a > 0`.

## 4. What is shown, and what is not

Shown (by hand, checked scalar steps in the program):

- The Moser-type fibre-preserving change has first slot error `e` with the exact formula
  `e_lambda = -N/a`, and `e` vanishes only for constant `a` (2.2 to 2.4).
- The lower bounds of Claims B (independent of `c`) and B' (`C^4` norm in terms of `a_lambda`).
- A `lambda`-reparametrisation keeps the first slot only if it is a translation (2.5).
- `Psi` preserves the intersection property (part 3).

Not shown:

- **S.** Herman's theorem as printed. Proof not read.
- **C.** Textbook calculus steps (program sorry).
- That `a_lambda != 0` for the real graph. Only that `a > 0` is used.
- That no other conjugacy (moving both variables) puts `F` in exact Herman form with constant
  density. That is not needed: the route in part 3 does not use density at all.
- J2 for the real graph (h42 `sorry`s and its constraint list).
- Whether a perturbative version of Herman (twist `1 + small`, correction `e` small) exists in the
  literature. Not looked up. It would give a second route, but the leaf does not rely on it.

The task asks for "an explicit lower bound for `||e||_{C^4}` in terms of `||d_lambda a||`". Claim B' gives
it, with a constant that involves `||a||` and `||a_r||`. Claim B is the finer bound for `e_lambda` alone,
in terms of `r`-integrals of `a_lambda`; it reduces to `m (r2 - r1) / (2 ||a||)` when `a_lambda` has one sign.

## 5. Effect on the ranked gaps

The area-form clause of gap 4 in the README ("The area form also is not constant after the change
to `r`") is **closed as a worry**: Herman does not need it, and the only property of the chart used is
the intersection property, which `Psi` preserves. The rest of gap 4 (that `phi` is small enough in
`C^4` for (3.54), and the proof of the theorem) is unchanged.

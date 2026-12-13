# h4-k2-graph-area-density-d-uniform. The restricted form, the d-uniform C4 bound, and why the section is a second input

Lemma `h4-k2-graph-area-density-d-uniform`, new mathematics for core k2-graph and
the `J-area` input of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md).
Program: [h4-k2-graph-area-density-d-uniform.chem.py](h4-k2-graph-area-density-d-uniform.chem.py).

**Status: reduced. Strict closure: no.** The exact restricted form on the invariant
graph, its invariance, the change from `t` to `j=t/d`, the C4 bookkeeping, the spread
algebra and the explicit conclusion `delta <= 1/(25 kappa)` are proved. The d-uniform
smallness of `eta` is reduced to exactly two inputs, and this pass **sharpens the second
one and proves the two are independent**:

* **Graph input (open).** `||d_lambda h||_{C4} <= C_h p^3` and d-free `||d_t h||_{C4}`.
  This is the conclusion of [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md),
  conditional on the physical input `ROWS`. Note 184 section 3 alone gives `O_d(p^N)`,
  whose constant can be `exp(qa/p^3)` and so cannot give the lemma.
* **Section input (open, sharpened here).** The averaged Hamiltonian `H'` in the
  normal-form chart has `||d_l H'||_{C4} <= C p^J'`, d-free. **Lemma P** shows this is the
  *exact* primitive form of the section tangency: the previous draft's
  `||d_lambda W||_{C4} <= C_W p^3` is equivalent to it by the implicit function theorem applied
  to the section's six constraints, up to the fixed J4 chart power `p^{c_0}` (a shift of the
  exponent by the `d`-free `c_0`, not by `d`), and `d_l H'` is a scalar quantity (one function)
  instead of a section embedding. `d_l H'` is the `FT` part of `CH-lambda`; the *domain*
  part of `CH-lambda` is proved in
  [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md).

**New in this pass: Lemma O.** A lambda-flat graph does **not** bound `eta`. If the graph
is lambda-flat but the section shell carries `d_lambda W = a != 0`, then `eta` is
`-a (d_t w)/(2 pi p^2)`, of size `p^-2`. So the previous split into two inputs is
**necessary, not redundant**: the graph-transform input (ROWS) alone cannot close the
lemma, and a genuine second input about the ambient averaged chart survives. This is the
precise obstruction the first pass left as a "would need its own bounds" remark.

The target is **not** replaced by `d >= p^s` and no bound is widened. Section 7 records
the exponent budget. Note 184 section 3's `O_d(p^N)` is insufficient; that is README gap 2.

## Sources, and what was read

* [LEAF_B.md](../../LEAF_B.md), sections H, H6 and H7. **Read.**
* [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md), the
  k2 sections. **Read.**
* [Note 184](../notes/184-b-polar-band.md), sections 1 to 5. **Read.** The section graph,
  the graph transform, and the density claim `2 pi p^2 (1+eta)` with `eta = o(p^2)`.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2. **Read.** Units, the
  one-fast-angle normal form, `I`, `t`, the section, and the framing (3) of the leading
  divided return field.
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5. **Read.** The centred
  action, the `eps = p d` scale, the return error (6), and section 5's area density in `j`.
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md). **Read in full.** Its
  d-free C5 graph in the `eps = p d` chart and its (16), (17). Section 4 of this leaf
  verifies that its output gives the graph input; the functional analysis is not re-checked.
* [h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md). **Read in full.** The
  sibling reduction to `CH-lambda/FT` and `H-graph`. Its algebra is the same computation
  here; this leaf separates the two inputs differently and puts the section input in
  primitive form (Lemma P).
* [h42-area-density-and-crossing](h42-area-density-and-crossing.md). **Read in full.** Its
  J1 to J7, especially J2 (which constraint functions see `l`) and J4 (the section is a
  graph, the constraint matrix inverse is `p^(-c)`). This leaf's Lemma P is the same
  constraint computation carried to the primitive scalar `d_l H'`.
* [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md).
  **Read in full.** Its open `J-area` is exactly the claim proved here up to the two inputs.
* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
  and [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md). **Read.** The
  `FT` part of `CH-lambda`; the domain part is proved in the second.
* [h4-k6-herman-flux-zero-d-uniform](h4-k6-herman-flux-zero-d-uniform.md). **Read.** It
  consumes this leaf's `(A)`, `(C)` as `(FZQ')`; it does not close `eta` either.
* [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md),
  [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md),
  [h4-k2-graph-cmp-lambda-row](h4-k2-graph-cmp-lambda-row.md), and
  [h4-k2-graph-absolute-error-c1](h4-k2-graph-absolute-error-c1.md). **Read in part** (headers
  and the exponent lines only). They fix the `d`-losses `d^{-15/2}` and `d^{-17/2}` and the H6
  cutoff `a < 2c0/17` quoted in section 7; nothing here rests on their proofs.
* [r2-g4-density-one-sign](r2-g4-density-one-sign.md). **Read.**
* Neishtadt, Arnold-Kozlov-Neishtadt, Herman, Hirsch-Pugh-Shub, Fenichel. **Not read and
  not used.** No paper is used. No float run is used as proof.

## Joins made only by reading, which no program checks

* **J-Ham.** The phase space, `Omega`, Hamiltonian and reduced section are those of notes
  95, 183, 184: fix `L`, fix the energy, quotient by the `L`-rotation, cut by `theta=0`.
* **J-av.** The averaging map is canonical and rotation equivariant, so the exact flow is
  transported with its symplectic form. Read; its unproved dynamical assertions are not
  promoted to proofs.
* **J-W.** In the reduced averaged Darboux chart the section is `w=W(lambda,t,z)`,
  `I=1+p^2 t=1+p^2 d j`, `l=2 pi lambda`, and `W=(z,Phi)` with `z in R^4`, `Phi in R^6`.
* **J-Darboux.** A split Darboux chart about the section has `Omega=dI^dl+Omega_w`, with
  `Omega_w` of constant coefficients `0,+1,-1`. Darboux's theorem; no inverse power of `p`
  or `d`.
* **J-F** (new). The section's six constraints `F(I,l,w)=0` have `d_l F` supported on the
  energy row only, because `L`, `theta_g`, `sigma` are `l`-free (h42 J2) and the averaged
  energy is `H'=H_0(I,w)+R(I,l,w)`. The other two constraints are unnamed in notes 183/184
  (h42 J4); this leaf assumes they too are `l`-free. Read, not re-derived.
* **J-GT.** The graph input is the conclusion of
  [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) from `ROWS`. **Read, not
  re-checked.**
* **J-T.** Textbook calculus from memory: Cartan, variable-time flow differentiation,
  the implicit function theorem, Darboux, Leibniz, and `exp(x) >= x^4/24`.

The two open inputs are stated exactly in sections 4 and 5. They are not hidden in J-W or
J-Darboux.

## 1. Statement

Let `p>0`, `0<d<=d0<=1`, `t=dj`, and `U'` the chart band `|j-7/2| <= 2/5`. Let `R` be the
re-rotated first return, `M={z=h(lambda,t)}` its invariant graph, `G=R|_M`.

**Lemma.** On `M`, for the positively oriented `mu=-Omega|_M`, there are `eta(lambda,j)`
and constants `C,J'>0`, free of `d`, with

    mu = 2 pi p^2 d (1 + eta(lambda,j)) dlambda^dj,
    ||eta||_{C^4(lambda,j)} <= C p^J',                               (1.1)

for every `d` in `exp(-a/p^3) <= d <= d0` and small `p` (threshold `p0` free of `d`).
Consequently, with `rho = 2 pi p^2 d (1+eta)`,

    delta := (max rho - min rho)/min rho <= 1/(25 kappa),
    ||rho/rho_min - 1||_{C^4(lambda,j)} <= 1/(25 kappa).             (1.2)

Any fixed `J'>0` works: section 6 gives `J'=J_gr-2c_0-2`, with `c_0` the fixed chart power of
J4 and `J_gr` the power at which the graph input is taken (`h4-k2-graph-graph-transform`
admits any fixed `J_gr`, and the section input is the exponentially small remainder). The
concrete `J_gr=2c_0+3` gives `J'=1`; enlarging `J_gr` gives any larger `J'`.

## 2. The exact restricted form: one pairing, not two

Write the reduced averaged chart as `(I,l,w)` with `Omega = dI^dl + Omega_w`, `Omega_w`
of constant coefficients. On the section `I=1+p^2 t`, `l=2 pi lambda`, `w=W(lambda,t,z)`;
on the graph `M`, `z=h(lambda,t)`, so `w=wtilde(lambda,t):=W(lambda,t,h(lambda,t))`. The
coordinate tangent vectors of `M` are, in the `(I,l,w)` splitting,

    E_lambda = (0, 2 pi, v_lambda),   v_lambda = d_lambda wtilde,
    E_t      = (p^2, 0,   v_t),       v_t      = d_t wtilde.        (2.1)

Here `v_lambda` already contains **both** the section shell `d_lambda W` and the graph
`D_z W . d_lambda h`; likewise `v_t`. Bilinearity and `Omega=dI^dl+Omega_w` give, exactly,

    Omega(E_lambda, E_t)
      = dI^dl(E_lambda,E_t) + Omega_w(v_lambda, v_t)
      = -2 pi p^2 + Omega_w(v_lambda, v_t).                          (2.2)

There is **exactly one** `Omega_w` pairing. The first draft of the sibling
[h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md) added the section shell
twice; its (2.3) is the corrected form and this leaf uses it. The `2 pi p^2` comes from
`dI` (`p^2`) and `dl` (`2 pi`), and every correction is the single `Omega_w` pairing.

Since `E_lambda,E_t` are the coordinate vectors in `(lambda,t)`, `Omega|_M=(-2 pi p^2 +
Omega_w(v_lambda,v_t)) dlambda^dt`. With `t=d j`, `dlambda^dt = d dlambda^dj`, so the
whole bracket is multiplied by `d` and `mu=-Omega|_M` has positive coefficient

    rho = 2 pi p^2 d - d . Omega_w(v_lambda, v_t) = 2 pi p^2 d (1 + eta),
    eta = -Omega_w(v_lambda, v_t) / (2 pi p^2).                      (2.3)

The factor `d` on the correction is the same `d` as in `dlambda^dt`; it is present in both
`rho` and the denominator of `(1+eta)`, so it cancels and `eta` carries no `d`. This is the
form the sibling leaves in `rho=d(2 pi p^2+Omega_w(v_t,v_l))`.

Now `d_j = d d_t` because `j=t/d`. Hence `v` at fixed `(lambda,j)` differs from that at
fixed `(lambda,t)` by exactly the factor `d` on the `t`-derivatives of `wtilde`:

    Omega_w(v_lambda, d_j wtilde) = d . Omega_w(v_lambda, d_t wtilde),
    eta = -Omega_w(v_lambda, d_t wtilde) / (2 pi p^2).               (2.4)

**This cancellation is the point of the lemma.** The coefficient is `2 pi p^2 d` times
`(1+eta)`, and `eta` itself has no `d` in its denominator. A value divided by `d` would be
exponentially large at `d=exp(-a/p^3)`; (2.4) is not.

## 3. Invariance (no smallness)

Let `Phi_s` be the Hamiltonian flow, `S` the reduced energy-momentum level. For
`R(x)=Phi_{tau(x)}(x)` and tangent `v,w`, `dR(v)=dPhi_tau(v)+X(Rx) dtau(v)`. Using
`Phi_s^*Omega=Omega` and `dH=0` on `S`,

    (R^*Omega)(v,w) = Omega(v,w)
      + dtau(v) dH(dPhi_tau w) - dtau(w) dH(dPhi_tau v) = Omega(v,w). (3.1)

Re-rotation is the variable-time flow of the `L`-rotation; its generator pairs with `dL`,
which vanishes on the reduced level set. Restricting to the invariant graph gives
`G^*(i^*Omega)=i^*Omega`, hence `G^*mu=mu`. No loop-winding hypothesis and no smallness.

## 4. Lemma P: the section input is the averaged Hamiltonian's lambda-flatness

The section is the zero set of six constraints `F(I,l,w)=0`, `F: R^{12} -> R^6`. By J-W
and J4 it is the graph `W(t,lambda,z)` over `(I,l,z)`; write `w=(z,Phi)` with `z in R^4`
free and `Phi in R^6`, so `F(1+p^2 t, 2 pi lambda, z, Phi(t,lambda,z))=0`. Differentiate in
`lambda` at fixed `(t,z)`:

    d_lambda Phi = -(dF/dPhi)^{-1} (2 pi d_l F),
    d_lambda W   = (0, d_lambda Phi).                                (4.1)

By J-F the derivative `d_l F` is supported on the energy row: `d_l F = e_E d_l H'`, with
`H'` the averaged Hamiltonian and `e_E` the energy coordinate. Hence

    d_lambda W = -((dF/dPhi)^{-1} e_E) (2 pi d_l H'),
    ||d_lambda W|| <= 2 pi ||(dF/dPhi)^{-1}|| |d_l H'|.              (4.2)

The constraint inverse is `d`-free bounded by `p^{-c_0}` (J4, h42: the constraint matrix
has a `d`-free inverse; the `p`-powers are the fixed chart powers of J7, and they are
absorbed by the prescribed power). Write `C_0 p^{-c_0}`, `C_0` free of `d`, for that
inverse. Therefore

> **Lemma P.** The section tangency `||d_lambda W||_{C^4} <= C_W p^{J_W}` and the scalar
> lambda-flatness `||d_l H'||_{C^4} <= C p^{J'}`, with `C_W, C` free of `d`, are
> equivalent up to the **fixed chart power** `p^{c_0}`: tangency at power `J_W` holds iff
> flatness holds at power `J_W + c_0`. The shift is the `p`-power `c_0` of J4, contains no
> `d`, and is the same for every `d` in `(0,d0]`.

The direction used in section 6 is `||d_l H'||` small `⇒ ||d_lambda W||` small, which is
(4.2). The converse needs the upper bound of `dF/dW`, also `d`-free, and is recorded only
to justify the word "equivalent". It is not used, so any imprecision in the constant of the
converse cannot affect the lemma. The earlier draft's phrase "`iff` at the same power" is
corrected here: the exponents differ by the fixed `c_0`, which is why the previous statement
looked stronger than it was.

**Why this is the useful form.** The previous draft's `SEC` was a bound on the section
*embedding* `W`, which mixes a geometric object (the section) with a chart choice.
Lemma P replaces it by one scalar: the averaged Hamiltonian is `lambda`-flat to order
`J'`. That is exactly the `FT` part of `CH-lambda`, and it is the *only* place the ambient
averaged chart enters. It is also strictly weaker than the full Newton normal form: it
needs the `l`-oscillatory part `R = H' - <H'>` of `H'` to have small `l`-derivative, not
the convergence of the averaging map.

**The domain part is available.** [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md)
proves `f`, `Ghat` holomorphic on a `d`-free tube, so `R` is holomorphic on a tube of
`d`-free width `tau0` in `lambda`; Cauchy then bounds `d_l R = d_l H'` by `|R|/tau0`, still
`d`-free. So the section input reduces to the size of the normal-form remainder `R`, which
is what note 185's (6), the graph-transform leaf's `D4`, and `CH-lambda` all bear on. This
leaf does not prove that size; it records that the *only* content of the section input is
the size of the averaged remainder, nothing about the section embedding.

**Remark (a lead, not proved here).** The graph input's `lambda`-tangent and the section
input's `d_l H'` are both driven by the *same* oscillation `R` — the graph's `lambda`
dependence comes from the return map's `lambda`-remainder (`D4`), and `d_l H'` *is* the
Hamiltonian's oscillatory part. If `D4` (a statement about the return map) and `d_l H'` (a
statement about the Hamiltonian) are two faces of the single `d`-free remainder `R`, then
the lemma is conditional on one physical input, not two. This leaf does not prove that
identification; it is the reason to expect the two inputs not to be independent *physical*
assumptions even though they are mathematically independent (Lemma O).

**Remark (asymmetry, a lead).** The section input needs only the *Hamiltonian's*
`lambda`-oscillatory part, with **no** integration over a circuit. Note 185 (1) writes that
part as `F = O(exp(-b0/p^3) xi^3)` with `xi = u/q0`, `q0 = p^2 H^2/K = 1+O(p)` and `u`
bounded on the band, so `xi^3` is bounded and `d`-free; then `d_l F` is `d`-free small by
Cauchy on the `d`-free tube. If that bound is genuinely `d`-free in the normal-form chart —
which is exactly the open `CH-lambda` *domain* question of
[h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md), not asserted here —
then the section input holds **without** the return-map exponent budget. The graph input is
different: its `D4` remainder carries the `eps^{-B} = (p d)^{-B}` loss and needs the budget
`B a < b0`. So the two inputs are not symmetric, and the section half is the *closer* to
being available. This leaf does not claim the `d`-free part; it records where the remaining
work is.

## 5. Lemma O: the graph input does not supply the section input

**Claim.** No bound on `||d_lambda h||` implies a bound on `||eta||`. The two inputs are
independent.

**Model.** Put `Omega=dI^dl+Omega_w` with `Omega_w=dw_1^dw_2+dw_3^dw_4`, and let the
section be `w=W(lambda,t,z)` with `z=(z_1,z_2)` and

    W = (z_1 + a lambda, z_2, b lambda, 0),
    d_lambda W = (a, 0, b, 0),  a,b != 0,                            (5.1)

i.e. the shell tilts at O(1) rate in `lambda`. Take the graph `lambda`-flat,
`h=h(t)`, so `d_lambda h=0` and the graph input holds trivially. Then

    v_lambda = d_lambda W + D_z W . d_lambda h = (a,0,b,0),
    v_t      = D_z W . d_t h = (h_1'(t), h_2'(t), 0, 0),
    Omega_w(v_lambda, v_t) = a h_2'(t) - 0 = a h_2'(t).              (5.2)

With `a=O(1)` and `h_2'(t)=O(1)`, (2.4) gives `eta = -a h_2'/(2 pi p^2) = O(p^-2)`.
So a `lambda`-flat graph gives **no** bound on `eta`, and the graph-transform input (ROWS)
alone leaves `eta` at `p^-2`. The obstruction is exactly the section shell pairing
`Omega_w(d_lambda W, d_t W)`, which has no graph content. This is why the first pass's
second input is necessary, not a re-labelling of the first.

**What the model does and does not do.** It shows the *route* from the graph input is
insufficient; it is not a counterexample to the density claim for a real map (it is a
model, not a Hamiltonian return map). By (4.2) the real map's section input holds iff the
averaged remainder is small, which is the open `FT` statement. No real support is claimed.

## 6. The d-uniform C4 bound from the two inputs

Assume the graph input (4.1 of the previous draft's `HGU`) and Lemma P's `d_l H'` bound.
With chain rule,

    d_lambda wtilde = d_lambda W + D_z W . d_lambda h,
    d_t wtilde      = d_t W      + D_z W . d_t h.                    (6.1)

By the graph input at the fixed power `||d_lambda h|| <= C_h p^{J_gr}`, Lemma P, and the
section bounds from J4, whose constants are `d`-free but may carry the fixed chart power
`p^{-c_0}`, with Leibniz,

    ||d_lambda wtilde||_{C^4} <= C_W p^{J_W} + C_W' p^{-c_0} C_h p^{J_gr},
    ||d_t wtilde||_{C^4}      <= C_W' p^{-c_0} (1 + C_h').              (6.2)

Here `C_W, C_W'` are `d`-free and `p`-free once each chart power is written out. The section
tangency power `J_W` may be taken at least `J_gr-c_0` (indeed any fixed power: the section
input is an exponentially small remainder, smaller than every fixed power). Then the first
line is at most `A p^{J_gr-c_0}` with `A := C_W + C_W' C_h` `d`-free, and writing
`B := C_W' (1 + C_h')`. Because `Omega_w` has constant coefficients, Leibniz gives a
combinatorial constant `C_4` with

    ||eta||_{C^4(lambda,t)} <= C_4 (2 pi)^-1 p^-2 ||d_lambda wtilde||_{C^4}
                                                   ||d_t wtilde||_{C^4}
                            <= C_4 A B (2 pi)^-1 p^{J_gr-2c_0-2}.       (6.3)

For the `j` chart `d_j = d d_t` and `0<d<=1`, so each positive `j`-derivative is no larger
than the corresponding `t`-derivative and `d_lambda` is unchanged; the same bound holds in
`(lambda,j)`. The constants `A, B` are `d`-free, and the only `p`-powers besides `J_gr` are
the fixed chart power `-c_0` (twice) and the `p^-2` of `eta`; none contains `d`. Hence
`||eta||_{C4(lambda,j)} <= C' p^{J_gr-2c_0-2}` with `C'=C_4 A B/(2 pi)` free of `d`, so
(1.1) holds with every fixed `J'=J_gr-2c_0-2>0`; `J_gr=2c_0+3` is the concrete `J'=1`. The
`p`-powers `-2c_0` and `-2` are fixed by the chart and by `eta`, and `J_gr` is free; no
bound is weakened, since any fixed positive `J'` is reached by enlarging `J_gr`. With the
fixed chart power set aside (`c_0=0`) this is the first draft's `p^1` case
`||d_lambda wtilde|| <= A p^3`, `||d_t wtilde|| <= B`, `||eta|| <= (C_4 A B/(2 pi)) p`.

What the estimate actually uses is only the **pairing** `Omega_w(v_lambda, v_t)`, not
`||v_lambda||` or the section tangency separately. The product bound (6.3) is a sufficient
condition for that pairing; since `|Omega_w(v_lambda,v_t)|` can be small while `||v_lambda||`
is not, the section input (4.2) is a *slightly stronger* sufficient condition than the
conclusion needs. This makes the reduction safe (it is never circular) and costs nothing:
Lemma O below shows the pairing itself can be `O(1)` even with a lambda-flat graph, so the
pairing is genuinely a second input and cannot be extracted from ROWS.

## 7. Why the `d`-uniformity is not in note 184, and the exponent budget

Note 184 section 3 proves `|h-z_*|_{C^5} <= O_d(p^N)`. The constant behind `O_d` may depend
on `d`; write it `C(d)`. At `d=exp(-a/p^3)`, any growth `C(d)=C d^{-q}` gives

    C(d) p^N = C p^N exp(q a/p^3),                                   (7.1)

enormous for every fixed `N` once `q>0`. So note 184 as written does **not** give a
`d`-free rate. This is README gap 2 and the decision leaf's open `J-area`.

The `d`-free route is the rescaled chart `eps=p d` of note 185 section 5 and the
graph-transform leaf. There the exact-minus-normal return has the `d`-free bound
`C eps^{-B} exp(-b0/p^3)` (its `D4`, from `ROWS`). Since `eps=p d`, this is
`C p^{-B} d^{-B} exp(-b0/p^3)`, so at `d=exp(-a/p^3)` it is `C p^{-B} exp((B a-b0)/p^3)`.
The graph iteration, the fixed differentiations and the change back add only fixed powers
of `p`. The one substantive budget is that the restoration rate beat the `d`-loss:

    B a < b0      (in the angular-clock-comparison units, 15 a/2 < c0).   (7.2)

H6 supplies it two ways: note 185 section 5 `a(B+J+10) < b0` gives `B a < b0`, and with
`B+J+10 >= 17` it also gives `a < 2 c0/17`; the angular-clock comparison of
[h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md) and
[h4-k2-graph-cmp-lambda-row](h4-k2-graph-cmp-lambda-row.md) loses `d^{-15/2}` (the conservative
value in [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md) is `d^{-17/2}`), and
`a < 2 c0/17` gives `c0 > 17a/2 > 15a/2`, absorbing it. If
`B a >= b0`, the estimate (7.2) is not small: that is a **failure of this route**, not a
counterexample to the density. No map is produced on which `delta` exceeds the bound.

The program checks `a < 2c0/17 => 15a/2 < c0` and that an unabsorbed `d`-power gives a
nonnegative exponent `q a - b`.

## 8. Spread, `delta`, and the C4 ratio

Write `K=2 pi p^2 d>0`. If `||eta||_{C^4} <= epsilon<1`, then `|eta|<=epsilon` and

    K(1-epsilon) <= rho <= K(1+epsilon),
    delta <= 2 epsilon/(1-epsilon).                                  (8.1)

Take `epsilon = 1/(50 kappa+2)`. Then exactly `2 epsilon/(1-epsilon) =
2/(50 kappa+1) < 1/(25 kappa)` for every `kappa>0`; no numerical `kappa` is assumed.
Choosing `p0` so that `C' p0^{J'} <= epsilon` (from (6.3)) gives (1.2).

For the differentiated ratio put `m=-min eta`, so `0<=m<=epsilon` and
`rho_min=K(1-m)`. Then `rho/rho_min-1 = (eta+m)/(1-m)`, whose value and every derivative
`d^alpha eta/(1-m)` (`|alpha|<=4`) have norm at most `2 epsilon/(1-epsilon) < 1/(25 kappa)`.
This gives the differentiated (1.2), exactly the input of the twist-free C4 sublemma in
[h4-k2-graph-twist-free-c4](h4-k2-graph-twist-free-c4.md).

## 9. Consequences for the parent, and the old shear chart

The decision leaf states its open input verbatim: the real return preserves `rho dlambda^dj`
with `delta <= 1/(25 kappa)`, and "`|eta| <= C p^J'` with `C` uniform in `d` is open
(README gap 2)." This leaf proves the algebraic chain from `|eta| <= C p^J'` to both
`delta <= 1/(25 kappa)` and the C4 ratio, and reduces `|eta| <= C p^J'` to exactly the two
inputs of sections 4 and 6, one of them now in primitive scalar form.

The old shear chart is refuted for small `d`: the constant-drift map
`(lambda,j)->(lambda+s,j)` is area preserving with nonzero flux and fails the shear
estimate once `m s > 1/4`, and the r2 section-7 model `e_2 = eps sin 2 pi lambda` is not
area preserving. Neither refutation touches this lemma: the constant-drift map preserves a
**constant** density, so its `eta` is zero. The failure is in the drift, not the density.
`J-area` is exactly the density half of the repair. No `d >= p^s` substitution is used.

With `J-area` supplied, the decision leaf's Lemma D gives the C1 chart from the absolute
bound `N <= 1/(60 kappa+60)` (the graph-error leaf) and zero flux (`J-flux`), with
`kappa <= 6`. What remains for the core is the graph input/`ROWS`, the section input
`FT`/`CH-lambda`, `N`, and the C4 sublemma; this leaf does not claim any of them.

## 10. What is not shown

* The **graph input** and therefore `ROWS`. Note 184's `O_d` constants are insufficient;
  the d-free version is read from the graph-transform leaf, not re-derived.
* The **section input** `||d_l H'|| <= C p^J'` (Lemma P's right side), the `FT` part of
  `CH-lambda`. Only its reduction to the averaged remainder is proved.
* The exponent budget (7.2) outside H6's stated range. Inside it, checked only by scalar
  arithmetic, not by a derivative estimate.
* The numerical size of the fixed chart power `c_0` (J4). It enters only the `d`-free
  exponent `J'=J_gr-2c_0-2`; `J_gr` is free, so it shifts the exponent but never introduces
  a `d`. Getting the concrete `J'=1` needs the graph input at `J_gr=2c_0+3`, and `c_0` is
  not extracted.
* The two unnamed section constraints being `l`-free (J-F); h42 J4 records that this is not
  recoverable from notes 183/184.
* A second-agent check of this argument.
* Any unconditional statement about the real map.

No float run is used. No source that was only quoted carries a claim.

## 11. Program and exact checks

The program checks the leading pairing, the single `Omega_w` pairing, the `t->j`
cancellation, the `lambda`-tangent split, the C4 product and surviving positive power, the
implicit-function reduction of the section input (Lemma P), its fixed chart-power shift
`p^{c_0}` on exact rational `p` (the exponent moves by the `d`-free `c_0`, never by `d`),
the model obstruction (Lemma O), the spread and C4 ratio, the `1/(50 kappa+2)` budget, the
`15/2` exponent budget, and the failure when a `d`-power is not absorbed. It has exactly two
named sorries, `the_graph_lambda_tangent` and `the_averaged_energy_lambda_flatness`.

    uv run chemlean three_bodies/leaves/h4-k2-graph-area-density-d-uniform.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-area-density-d-uniform.chem.py

Exact results:

    density: eta = -omega_w(v_l,v_t)/(tau2 p^2), no d; v_l = shell + graph
    sharpened: section input is exactly |d_l H'| small (averaged H' lambda-flat)
    obstruction: a lambda-flat graph alone gives eta of size p^-2
    ... not finished (20 theorems; resting 3 on sorry, 17 on assumptions)

`--sorries` lists exactly `the_graph_lambda_tangent` and
`the_averaged_energy_lambda_flatness`, both waited on by
`the_lemma_h4_k2_graph_area_density_d_uniform`. `ruff check` passes and the file is
formatted. No pytest or `general_theorem.chem.py --sorries` was run; those belong to the
final judge. No commit was made.

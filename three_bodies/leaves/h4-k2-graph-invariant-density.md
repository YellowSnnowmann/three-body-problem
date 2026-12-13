# h4-k2-graph-invariant-density. The exact density and its C4 smallness

Lemma `h4-k2-graph-invariant-density`, new mathematics for core k2 and the
absolute-smallness route of H6. Program:
[h4-k2-graph-invariant-density.chem.py](h4-k2-graph-invariant-density.chem.py).

**Status: reduced. Strict closure: no.** The exact restricted form, its
invariance, and the scalar spread estimates are proved below. The previous
draft contained two real errors, now corrected: (2.3) below no longer counts
`Omega_w(v_t,v_l)` twice, and the old use of the direct h41 graph transform is
withdrawn because its A2 hypothesis is refuted uniformly in `d`. The old S3
ambient-form `sorry` is also unnecessary: on the invariant symplectic
submanifold, a split Darboux chart has constant coefficients on the symplectic
complement. The remaining reduction is to two explicit analytic inputs,
**CH-lambda/FT** and **H-graph**. They are not proved here. No `d >= p^s`
substitute is used.

## Sources, and what was read

* [Note 95](../notes/95-b-forced-pair.md), sections 1 and 2. **Read.** Units,
  Jacobi variables, `s,h,L,E`, and the exact Kepler identities.
* [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read.** The
  canonical averaging statement, the frame, `I`, `t`, and the section.
* [Note 184](../notes/184-b-polar-band.md), sections 1 to 5. **Read.** The
  section graph, graph transform, area claim and graph map. Its `O_d` bounds
  are not read as `d`-free.
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5. **Read.**
  The centred action, lambda-clock mechanism, twist formula (5), return-error
  formula (6), and the rescaled graph iteration. Its differentiated data are not
  quoted as a proof of H-graph; section 5 below explains what remains open.
* [Note 52](../notes/52-b-averaging.md), sections 1 to 4. **Read.** Circle
  averaging, canonical Lie flows, and preservation of rotation equivariance.
* [r2-g4-density-one-sign](r2-g4-density-one-sign.md), sections 1 to 7.
  **Read.** The older conditional density statement and its Stokes use.
* [h42-area-density-and-crossing](h42-area-density-and-crossing.md), all.
  **Read.** Its frame pairing is correct. Its J1/J4/J7 fixed-power joins are
  not needed after the Darboux argument below.
* [h42-exact-reduced-return](h42-exact-reduced-return.md), sections 1 to 5.
  **Read.** Cartan, the lifted re-rotation, and symplecticity of the reduction.
* [h41-graph-transform-gap](h41-graph-transform-gap.md), all. **Read.** Its A2
  is not available uniformly in `d`; no conclusion of that direct transform is
  imported here.
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), all. **Read.**
  It refutes direct A2. Its last Neumann transport estimate is not used: the
  exponential-assembly sibling identifies the missing `p^-5` graph gap.
* [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md), all.
  **Read.** Source of the precise remaining H-graph obstruction and the
  symplectic Lie reduction.
* [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md), all. **Read.** It
  proves the full-polydisc bounds for `f` and isolates field tameness FT.
* [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md), all. **Read.**
  The exact canonical normal form and zero normal-form action drift.
* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md),
  all. **Read.** CH-lambda and the lambda-clock recursion.
* [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
  all. **Read.** Lemma F and the density input of the C1 estimate.
* [h4-k2-graph-twist-free-c4](h4-k2-graph-twist-free-c4.md), all. **Read.** Its
  `Delta` is the C4 norm of `rho/rho_min - 1` in the **original** `(lambda,j)`
  variables (section 9), not a C4 norm in the shear chart.
* [h4-k2-graph-absolute-graph-error](h4-k2-graph-absolute-graph-error.md), all.
  **Read.** The unit `j=t/d` forces an exponential rate for the graph return
  error. This does not force a `d`-power in the density on a `d`-free tube.
* Neishtadt, Arnold-Kozlov-Neishtadt, Herman, Hirsch-Pugh-Shub, Fenichel:
  **not read and not used.** No paper is used. No float run is used as proof.

## Joins made only by reading, which no program checks

* **J-Ham.** The phase space, `Omega`, Hamiltonian and reduced section are those
  of notes 95, 183 and 184. The reduction fixes `H` and `L`, quotients by the
  `L`-rotation, cuts by `theta=0`, and uses the slice `g=g0`.
* **J-W.** On the averaged symplectic chart the section is `w=W(t,lambda,z)`,
  `z=(u_1,u_2,phi,v)`, with `I=1+p^2 t`, `l=2 pi lambda`.
* **J-G.** The invariant graph is `M={z=h(lambda,t)}`; the extended map equals
  the true return map on the working band. Existence and C5 bounds are **not**
  assumed proved by J-G: they are the open H-graph input below.
* **J-rot.** Re-rotation is the variable-time Hamiltonian flow of the
  `L`-rotation, with `L` constant on the reduced level set.
* **J-T.** Textbook calculus used from memory: Cartan's formula, variable-time
  flow differentiation, Darboux's theorem, Cauchy on a polydisc, Faa di Bruno,
  the inverse function theorem and the exponential series. The exponential
  series step is written in section 7, not left to a numerical run.

The two open inputs are stated exactly in sections 4 and 5. They are not hidden
in J-W or J-G.

## 1. Statement

Let `p>0`, `0<d<=d0<=1`, `j=t/d`, and let `U'` be the full chart band (the exact
compact interval in `j` is immaterial). Let `R` be the re-rotated first return,
`M` its invariant graph and `G=R|_M`.

**Lemma.**

* **(A) Exact form.** In the averaged Darboux chart, let `mu` be the positively
  oriented restricted area form; in the coordinate convention below this is
  `mu:=-Omega|_M = rho dlambda^dj`, and

      rho = 2 pi p^2 d (1 + eta),
      eta = Omega_w(v_t,v_l)/(2 pi p^2),                              (1.1)

  where `v_t,v_l` are the `w`-components of the graph tangent vectors in (2.2).
  The leading term is exact.
* **(B) Invariance.** `G^*mu=mu`, without smallness.
* **(C) Uniform C4 smallness.** Assume CH-lambda/FT and H-graph below. For
  every `epsilon_rho>0` there is `p0`, independent of `d`, such that for all
  `0<p<p0` and `exp(-a/p^3)<=d<=d0`,

      ||eta||_{C^4(lambda,t)} <= epsilon_rho,
      ||eta||_{C^4(lambda,j)} <= epsilon_rho.                         (1.2)
* **(D) Spread and C4 ratio.** With `rho_min=min rho`,

      delta:=(rho_max-rho_min)/rho_min <= 2 epsilon_rho/(1-epsilon_rho),
      ||rho/rho_min-1||_{C^4(lambda,j)} <=
          2 ||eta||_{C^4(lambda,j)}/(1-epsilon_rho).                 (1.3)

  At `epsilon_rho=1/400`, `delta<=2/399<1/150`. For any budget `b_H`, choosing
  `epsilon_rho<=b_H/(2+b_H)` gives `delta<=b_H`; choosing
  `epsilon_rho<=b_H/(2+b_H)` also makes the ratio norm at most `b_H`.

The differentiated C4 ratio in (1.3), which the older draft inferred from a C0
argument without writing the derivatives, is exactly the input used by
twist-free-c4.

## 2. Proof of (A): one pairing, not two

Use a Darboux split `Omega=dI^dl+Omega_w` about the section, with `w` a
10-dimensional symplectic complement. The section frame is

    e_t=p^2 d_I+d_t W,   e_l=2 pi d_l+d_lambda W,   e_z=d_z W.        (2.1)

On the graph `z=h(lambda,t)` put

    E_t=p^2 d_I+v_t,   E_l=2 pi d_l+v_l,
    v_t=d_t W+D_z W.d_t h,   v_l=d_lambda W+D_z W.d_lambda h.          (2.2)

Bilinearity gives, exactly,

    Omega(E_t,E_l)=2 pi p^2+Omega_w(v_t,v_l).                          (2.3)

There is no additional `Omega_w(d_t W,d_lambda W)`: `v_t` already contains
`d_t W`, and `v_l` already contains `d_lambda W`. The earlier draft's equation
(2.5) added the section correction a second time. Its estimates nevertheless
remain valid because (2.3) is the same expression the draft eventually bounded.

Since `E_t,E_l` are the coordinate vectors in `(lambda,t)`,

    Omega|_M=(2 pi p^2+Omega_w(v_t,v_l)) dt^dlambda.                   (2.4)

With `t=dj`, `dt^dlambda=-d dlambda^dj`. Thus `mu=-Omega|_M` has positive
coefficient `rho=d(2 pi p^2+Omega_w(v_t,v_l))`, which is (1.1). Choosing `-mu`
instead would only reverse the orientation and leave every estimate unchanged.
This derives note 184's leading `2 pi p^2`; it does not quote its `o(p^2)`
assertion.

**The coefficients of `Omega_w` are constant, with no S3 hypothesis.** Write
the 12-dimensional Darboux form as `sum_{r=1}^6 dq_r^dp_r`, with `(I,l)=(q_1,p_1)`
and `w=(q_2,p_2,...,q_6,p_6)`. Then

    Omega_w=sum_{r=2}^6 dq_r^dp_r,

so every coefficient is `0,1` or `-1`. More invariantly, a Darboux split about
a symplectic submanifold makes the induced form on the symplectic complement
constant. Hence `||Omega_w||_{C^4}` is a fixed finite number, independent of
`p`, `d`, averaging order and graph order. No extra fixed inverse power is
needed. The old S3 `sorry` is therefore discharged.

## 3. Proof of (B): preservation on the reduced section

Let `Phi_s` be the Hamiltonian flow, `i_X Omega=dH`, and `S subset H^{-1}(e)`.
For `R(x)=Phi_{tau(x)}(x)` and tangent `v,w`,

    dR(v)=dPhi_tau(v)+X(Rx) dtau(v).                                   (3.1)

Using `Phi_s^*Omega=Omega`,

    (R^*Omega)(v,w)=Omega(v,w)+dtau(v)dH(dPhi_tau w)
                              -dtau(w)dH(dPhi_tau v).                  (3.2)

Both `dH` terms vanish because `S` is in an energy level and the flow preserves
`H`. Thus `R^*Omega=Omega` on `S`. The same computation applies to re-rotation:
its generator pairs with `dL`, and `dL=0` on the fixed-`L` reduced level set.
Restriction to an invariant graph yields `G^*(i^*Omega)=i^*Omega`, and hence
`G^*mu=mu` for `mu=-i^*Omega`. No loop winding hypothesis and no area smallness
enters this proof.

## 4. The section input CH-lambda/FT

On the twelve-dimensional averaged space the section is cut by six independent
constraints: the three components of `L=L0`, the energy `H'=e`, the slice angle
`theta_g=0`, and the outer section angle `sigma=theta=0`. The five constraints
other than energy are lambda-independent. After fixing `L` and quotienting by
its circle action, these leave the six-dimensional section of J-W. This also
supplies the two constraints missing from the older h42 list: `L` is a vector,
not only the scalar `|L|`.

**CH-lambda/FT (open input).** On a full polydisc of mass-only width about the
real band, the lambda-clock data `f,Ghat` are holomorphic, real and periodic,
`f` is lambda-free, `|f|<=C_f p^3`, `|Ghat|<=g0`, and all fixed Cauchy norms
are free of `d`. The lambda-clock Newton normal form produced from these data
has d-free C8 bounds and an exponentially small energy remainder. Consequently
the section embedding satisfies

    ||d_lambda W||_{C^4} <= C_W p^{-K_W} exp(-b_W/p^3),                (4.1)
    ||d_t W||_{C^4}+||D_z W||_{C^4} <= C_W,                             (4.2)

with `C_W,K_W,b_W` independent of `d`.

The first estimate follows from the implicit constraint equations: on the
lambda-clock Newton normal-form chart the only `l`-derivative on the right is
the exponentially small remainder; the averaged constraint matrix has d-free
inverse. The C4 statement follows by Cauchy on the d-free tube. The full-
polydisc analyticity and bounds of `f` are proved in lambda-tube. Its FT part,
the holomorphy and mass-only bounds of `X_x` and `delta_l`, is still open. This
is not a claim that CH-lambda is proved.

If desired, (4.1) can be taken as the precise section specialization of
CH-lambda rather than introducing another hypothesis; nothing weaker is used.

## 5. The graph input H-graph

**H-graph (open input).** There is a C5 invariant graph `M={z=h(lambda,t)}` for
the exact return map on the full band, and there are `C_h,K_h,b_h`, independent
of `d`, such that

    ||h-z_*||_{C^5(lambda,t)} <= C_h p^{-K_h} exp(-b_h/p^3),            (5.1)

where `z_*` is the lambda-independent regular zero, with d-free C5 bounds. In
particular `||d_lambda h||_{C^4}` has the same exponential bound, while
`||d_t h||_{C^4}+||D_z W||_{C^4}` is bounded by a d-free constant.

This is the correct replacement for the previous draft's (4.3). It does **not**
invoke direct h41 A1-A6. The graph-transform sibling refutes A2 uniformly in
`d`, and the exponential-assembly sibling shows why its last `O(E_N)` Neumann
transport is unjustified: a graph gap `kappa p^5` naturally costs `p^-5`. Thus
H-graph remains a genuine open dynamical input, not a consequence of the
normal form asserted here.

The symplectic Lie route supplies the lambda-free normal form and zero
normal-form action drift conditionally. On lambda-independent graphs it removes
the large shear from the graph operator. But the differentiated fixed-point
transport back to the exact graph still has to be proved with its `p^-5` gap.
That missing estimate is precisely H-graph. No weaker graph statement is
substituted.

## 6. Proof of (C) from the two inputs

Because `Omega_w` has constant coefficients, its derivatives of positive order
vanish. Evaluating it on `v_t,v_l` therefore needs no derivative of `Omega_w`
along the graph. Leibniz gives a constant `C_4`, depending only on dimension
and derivative order, with

    ||eta||_{C^4(lambda,t)}
      <= C_4 (2 pi)^-1 p^-2 ||v_t||_{C^4} ||v_l||_{C^4}.                (6.1)

By (4.2), (5.1), and the d-free bounds for `z_*`, for small `p`,

    ||v_t||_{C^4}
      <= ||d_t W||_{C^4}+C ||D_z W||_{C^4} ||d_t h||_{C^4}
      <= C_t,                                                           (6.2)

and, crucially,

    ||v_l||_{C^4}
      <= ||d_lambda W||_{C^4}+C ||D_z W||_{C^4} ||d_lambda h||_{C^4}
      <= C_l p^{-K_l} exp(-b_l/p^3),                                    (6.3)

with `K_l=max(K_W,K_h)`, `b_l=min(b_W,b_h)` and d-free `C_t,C_l`. Thus

    ||eta||_{C^4(lambda,t)} <= C_eta p^{-K_eta} exp(-b_l/p^3),
    K_eta=2+K_l.                                                        (6.4)

For the relative chart, `d_j=d d_t` and `0<d<=d0<=1`, so each positive
`j`-derivative is no larger than the corresponding `t`-derivative. The lambda
derivatives are unchanged. Hence (6.4) holds in `(lambda,j)` as well. This is
the point where the density differs from the return error: no value is divided
by `d`, and every small factor lives on the d-free analytic tube.

For a prescribed `epsilon_rho`, section 7 gives `p0`, depending on
`C_eta,K_eta,b_l,epsilon_rho` but not `d`, with the right side of (6.4) at most
`epsilon_rho`. This proves (C).

## 7. The exponential step, written out

Let `C>0`, `K>=0`, `b>0`, `epsilon>0`. Choose an integer `N>K/3+1`. For
`0<p<1`, put `x=b/p^3`. Since `exp(x)>=x^N/N!`,

    C p^-K exp(-b/p^3)
      <= C N! b^-N p^(3N-K)
      <= C N! b^-N p^3.                                               (7.1)

Choose

    p0=min(1/2, epsilon/(2 C N! b^-N)).

Then for `0<p<p0`, the bound is below `epsilon`. This is a complete elementary
proof of the step previously marked `the_exponential_bound_goes_below_every_
epsilon`. It also makes clear that `p0` has no `d`-dependence.

## 8. Proof of (D), including the C4 ratio

Write `K=2 pi p^2 d>0`. If `|eta|<=epsilon_rho<1`, then

    K(1-epsilon_rho)<=rho<=K(1+epsilon_rho),                            (8.1)

so

    delta<=2 epsilon_rho/(1-epsilon_rho).                               (8.2)

Put `m=-min eta`, so `0<=m<=epsilon_rho` and `rho_min=K(1-m)`. Then

    rho/rho_min-1=(eta+m)/(1-m).                                      (8.3)

The denominator is constant. Differentiating this quotient, rather than only
estimating its value, gives

    ||rho/rho_min-1||_{C^4}
      <= (||eta||_{C^4}+m)/(1-m)
      <= 2 epsilon_rho/(1-epsilon_rho).                                (8.4)

This repairs the old text, which correctly bounded the C0 ratio by `delta` but
then asserted the same bound for its C4 norm without differentiating. At
`epsilon_rho=1/400`, both right sides are `2/399<1/150`. For a budget `b_H`,
`epsilon_rho<=b_H/(2+b_H)` gives the desired bound; strict inequality in the
choice gives a strict budget margin if required.

## 9. Consequences and obstruction for the parent

The density lemma no longer needs a separate fixed-power bound on `Omega_w`,
and it no longer relies on the refuted direct graph-transform hypothesis. Its
remaining substantive inputs are exactly:

1. **CH-lambda/FT.** The full-polydisc `f` statement is proved in lambda-tube;
   the field and chart tameness of `Ghat`, and the resulting Newton normal form,
   remain open.
2. **H-graph.** A d-free C5 invariant graph with exponentially small
   lambda-dependence. The graph operator's `p^-5` transport gap is not closed.

If either input acquires an unabsorbed `d^-q`, then at `d=exp(-a/p^3)` the
bound (6.4) becomes `C p^-K exp((q a-b_l)/p^3)`. Once `q a>b_l`, this proof
does not give smallness. That is a failure of the available estimate, not a
counterexample to the density. The absolute-smallness route then remains open;
the exponential chart route with its own stated rate restriction is the
fallback, not a replacement of the target by `d>=p^s`.

Zero flux cannot repair a bad density estimate: it constrains the map, not the
ambient chart. The twist-free C4 calculus consumes (1.3) in original
`(lambda,j)` coordinates. Extension of exactness to every circle of `|r|<=2`
belongs to the sibling full-band-exactness leaf, not to this one.

There has been no independent second-agent check of this revised argument, and
CH-lambda/FT and H-graph remain unproved. Strict closure is therefore not
claimed.

## 10. Program and exact checks

The program checks the corrected pairing, the absence of an extra section
term, the change to `j`, the two-factor estimate, the spread and C4 ratio, and
the rational exponential majorant. It has exactly two named sorries,
`ch_lambda_ft_the_section_embedding` and `h_graph_the_d_uniform_invariant_graph`.
No ambient-form sorry and no exponential-series sorry remain.

    uv run chemlean three_bodies/leaves/h4-k2-graph-invariant-density.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-invariant-density.chem.py

Exact run results:

    density: one Omega_w term; C4 ratio <= 2 eps/(1-eps)
    open inputs: CH-lambda/FT, H-graph
    three_bodies/leaves/h4-k2-graph-invariant-density.chem.py:
      not finished (19 theorems; resting 3 on sorry, 16 on assumptions)

`--sorries` lists exactly `ch_lambda_ft_the_section_embedding` and
`h_graph_the_d_uniform_invariant_graph`, both waited on by
`the_lemma_h4_k2_graph_invariant_density`. Ruff reports `All checks passed!`
and `1 file already formatted`. No full-repo tests, no
`general_theorem.chem.py --sorries`, and no commit were run or made; those
belong to the final judge and the assignment respectively.

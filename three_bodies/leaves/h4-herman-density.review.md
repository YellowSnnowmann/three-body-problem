# Independent review of h4-herman-density

**Verdict: sound as a reduction, with two local wording corrections.** The exact density formula,
the full-strip domain, the regularity argument, and the proposed sufficient estimate are correct.
The document does not prove the physical density claim and does not warrant strict closure. It is a
hand/read reduction only, not a chemlean proof.

`strict_closed: false`

## Checks that passed

### 1. Symplectic pairing: signs and factors are correct

With `I=1+p^2 t`, `l=2 pi lambda`, and `Omega'=dI^dl+Omega_w`, the tangent vectors in (1) give

    (dI^dl)(E_t,E_lambda)=p^2*(2 pi)-0=2 pi p^2.

All complementary contribution is exactly `Q=Omega_w(v_t,v_lambda)`. There is no second shell term:
`v_t` and `v_lambda` already contain both the shell derivatives and the graph corrections. Thus (4)
and (5) have the correct factor and orientation for `dt^dlambda`. This agrees with the independently
stated pairing in `h4-k2-graph-invariant-density`, section 2.

### 2. Coordinate Jacobian and leading power are correct

At fixed `lambda`, `r_t=calW_t/p^3`, so `T_r=p^3/calW_t`. Substitution gives

    dt^dlambda=T_r dr^dlambda=-T_r dlambda^dr,

hence `a=-T_r(2 pi p^2+Q)`, exactly (6). The main term is therefore of order `p^5`, not `p^2` or
`p^-1`. Since (2) gives `0<3m_d/4<=-calW_t<=M_d+m_d/4`, (Dpair) yields

    a >= 2 pi p^5(1-epsilon)/(M_d+m_d/4)>0,

which is the lower bound printed in (7). This proves the corrected audit's hypothesis D on the
required open cylinder `|r|<0.51`; that cylinder contains the whole swept region used in the
translated-graph argument and is fixed independently of Herman's output graph.

### 3. C1 regularity is sufficient and correctly obtained

The stated `C^3` embedding makes `v_t` and `v_lambda` at least `C^2`. In a full Darboux chart the
coefficients of `Omega_w` are constant, so `Q` is at least `C^2`. The normal-form inverse `T` is
`C^5`, making `T_r` at least `C^4`. Composition therefore gives `a` at least `C^1` on the strip.
No derivative smallness of `Q` is needed. The document's weaker regularity statement is safe.

### 4. R1--R3 really do not control the section-shell tangent

R1 controls the return map in the already chosen section coordinates `(lambda,t,z)`, R2 controls its
model longitude increment, and R3 controls the invariant graph `z=h(lambda,t)`. None supplies a
bound on the derivative `d_lambda W` of the ambient section embedding in a split Darboux chart.
Smallness of `D_z W.d_lambda h` controls only the graph-correction part of `v_lambda`.

The abstract model in section 4 correctly demonstrates this missing input. With
`Omega_w=dw_1^dw_2`, `d_lambda W=(1,0)`, and `d_t widetilde w=(0,1)`, the pairing is `-1` even when
`d_lambda h=0`. It is properly labelled as an abstract model, not a physical counterexample. Thus
R1--R3 plus (Ntw) do not determine the sign of `a`; the old graph-error assertion cannot be used
without its additional section-chart joins.

### 5. The separated sufficient estimate is correctly scaled

In (9), `||d_t widetilde w||<=B p^-c0` and the second displayed bound controls all of `v_lambda` by
`C p^(2+c0+q)`. Constant coefficients in the Darboux complement therefore give

    |Q| <= C' p^-c0 * p^(2+c0+q) = C' p^(2+q),

uniformly on the stated compact strip. For small `p`, this implies (Dpair), including the convenient
margin `epsilon=1/2`. There is no missing or extra power of `p`. Only the product needs to be small,
as the document correctly notes.

## Local corrections

1. **Line 151 proves too much as written.** (Dpair) is assumed only for `|r|<=0.51`, so the sentence
   “The same calculation on `|r|<=2` gives positivity there” requires extending (Dpair) to
   `|r|<=2`. This does not affect the required hypothesis D or the reduction on `|r|<0.51`.

2. **Section 5 should say sufficient remaining estimate, not logical equivalent.** A pointwise bound
   `|Q|<2 pi p^2` is exactly sufficient for a positive coefficient at fixed `p`, but `Q=o(p^2)` is a
   stronger asymptotic route, not necessary for one sign. For example, `Q=2 pi c p^2` with a fixed
   `0<c<1` is not `o(p^2)` but still gives positivity. Likewise (8) without a uniform `epsilon` is
   the sharp fixed-`p` positivity condition; compactness supplies a margin for each fixed `p`, but
   not automatically one margin uniform in a family as `p->0`. These wording issues do not invalidate
   the stated sufficient reduction.

## Status of the claim

No physical one-signed density has been established: (Dpair) remains an unproved analytic hypothesis
for the actual averaged section and graph. Exactness E-one cannot replace it, and R1--R3 cannot supply
it. Consequently neither H43 nor the physical H4 claim is closed here, and no `d`-uniform or
finite-traverse conclusion follows. Under the chemlean-only rule this document is at best a hand proof
of the conditional reduction; it is never a strict closure.

## Sources read

The reviewed file; `h43-herman-normal-form.md`; `h4-herman-source-audit.md` and its review and
recheck; `h42-area-density-and-crossing.md`; `h42-exact-reduced-return.md`;
`h43-herman-hypotheses-and-separation.md`; `r2-g4-density-one-sign.md`;
`h4-k2-graph-invariant-density.md`; note 184; and note 183 section 1. No external source or numerical
computation was used.

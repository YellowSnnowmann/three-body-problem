# m1-extract-h5-hyperbolic-max-step: mechanical micro-ledger

Date: 2026-12-14. Read-only extraction for child `h5-hyperbolic-max-step` under parent `H5`
(see [`m1-extract-h5.md`](m1-extract-h5.md), rows H5-24 to H5-34 and drops H5-D17 to H5-D20).

This splits the exact remaining claim of the child into single-step implications that current
totum can check as algebra, order, substitution or quotient/remainder. It writes no proof
program and edits no existing file. Every eligible row is a conditional implication whose
antecedents are the explicit scalar or discrete form of `(F)` and `(N)`; it does not disguise a
conclusion as a hypothesis. Nothing here closes the child, H5 or H, and no row is a self-declared
strict closure.

## Sources read

- [`h5-hyperbolic-max-step.md`](h5-hyperbolic-max-step.md) and its program
  [`h5-hyperbolic-max-step.totum.py`](h5-hyperbolic-max-step.totum.py): statement (section 1),
  proof (section 2), the join J1/J2 and the program's four named `sorry`.
- [`m1-extract-h5.md`](m1-extract-h5.md): the direct parent ledger, H5-24 to H5-34 and
  H5-D17 to H5-D20. Only this linked ledger is used to place the drops.

Nothing else. The child's claim touches note 184 section 3 and note 185 only through the joins
J1 and J2, which are dropped below; their results are **not** read here.

## The exact remaining claim, in scalar form

Constants `0 < g <= G <= 1/8`, `0 < th <= 1/8`, `0 < mu < r0`, `0 <= eps <= th*g*mu`; write
`k = g/2` and `c = 1+k`. `(F)` at node `j`, row `i`, rate `a = a_{j,i} in [g,G]`, is the real
identity and bound

```
y' = (1 + s*a)*y + d,   s = +1 on U, -1 on S,   |d| <= th*a*M + eps,   |y| = M,
```

and `(N)` is `M_j <= r0` at every node. The child's Lemma asserts, for any finite sequence with
`(F)` and `(N)`:

1. forward: `j<n`, `M_j>mu`, max in an unstable row `=> M_{j+1} >= c*M_j`;
2. backward: `j>=1`, `M_j>mu`, max in a stable row `=> M_{j-1} >= c*M_j`;
3. no reversal: case 1 keeps an unstable maximiser at `j+1`; case 2 keeps a stable one at `j-1`;
4. envelope: `M_j <= max(mu, r0*c^(-min(j,n-j)))` for every `j`;
5. tube: `M_j <= mu` for `L <= j <= n-L`.

Supporting one-step bound (0), used by claim 2: `M_{j+1} >= (1-2G)*M_j - eps`, and (0')
`M_j <= (7/5)*M_{j+1}` when `M_{j+1} > mu`.

## Eligible ledger (HMS-01 to HMS-14, dependency order)

`M` is a source maximum, `v` a component magnitude, `a` a row rate, `dd` an error bound.

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| HMS-01 | `a>0`; `a<=G`; `G<=1/8`; `th>0`; `th<=1/8`; `M>0`; `eps>=0`; row `v_lin=(1-a)*M`, `v>=v_lin-(th*a*M+eps)` | `v >= (1-2*G)*M - eps` | reverse triangle: `v >= (1-a)*M - th*a*M - eps`; `(1-a-th*a)-(1-2G)=2G-a*(1+th)>=2G-G*(9/8)=7G/8>0` |
| HMS-02 | `a>0`; `a<=G`; `G<=1/8`; `th>0`; `th<=1/8`; `M>0`; `eps>=0`; row `v_lin=(1+a)*M`, `v>=v_lin-(th*a*M+eps)` | `v >= (1-2*G)*M - eps` | reverse triangle; `(1+a-th*a)-(1-2G)=2G+a*(1-th)>=0` |
| HMS-03 | `a>0`; `G>=a`; `G<=1/8`; `th>0`; `th<=1/8`; `Mn>0`; `eps>=0`; `eps<=th*a*Mn`; `Mn >= (1-2*G)*Mp - eps` | `Mp <= 7*Mn/5` | `(1-2G)*Mp <= Mn+eps <= Mn*(1+th*a) <= Mn*(65/64)`; `1-2G>=3/4`; `Mp <= (65/48)*Mn < 7*Mn/5` |
| HMS-04 | `g>0`; `g<=a`; `a<=1/8`; `th>0`; `th<=1/8`; `k=g/2`; `mu>0`; `M>mu`; `eps>=0`; `eps<=th*g*mu`; unstable row `v>= (1+a)*M-(th*a*M+eps)` | `v >= (1+k)*M` | `eps<th*g*M<=th*a*M`, so `v >= (1+a-2*th*a)*M >= (1+g*(1-2*th))*M >= (1+g/2)*M`, using `a>=g`, `1-2*th>=3/4` |
| HMS-05 | `g>0`; `g<=a`; `a<=1/8`; `th>0`; `th<=1/8`; `k=g/2`; `M>0`; `Mp>0`; `Mp<=7*M/5`; `eps>=0`; `eps<=th*a*M`; `dd>=0`; `dd<=th*a*Mp+eps`; `v>=0`; `(1-a)*v>=M-dd`; stable row at previous node | `v >= (1+k)*M` | `dd <= (12/5)*th*a*M`; `(1-a)*v >= (1-(12/5)*th*a)*M >= (1-a/2)*M` (`(12/5)*th<=1/2`); `(1-a/2)/(1-a) >= 1+a/2 >= 1+g/2` |
| HMS-06 | `c>1`; `x>0`; `y>0`; `x>=c*y`; `y>=c*x` | contradiction: `x >= c*c*x` and `c*c*x > x` cannot both hold | chain `x >= c*y >= c*c*x > x`; no positive `x` satisfies `x>=(c^2)*x` with `c^2>1` |
| HMS-07 | `k>0`; `c=1+k`; finite list `M_j,...,M_n` (`j<=n`); `M_i>=0` each; `M_{i+1} >= c*M_i` for every `i` in `[j,n-1]` | `M_n >= c^(n-j)*M_j` | invariant `M_i >= c^(i-j)*M_j`; one recurrence step multiplies by `c`; `repeats` over the finite list |
| HMS-08 | `c>1`; `r0>0`; `Mj>=0`; `Mn >= c^(n-j)*Mj`; `Mn <= r0` | `Mj <= r0*c^(-(n-j))` | `Mj <= Mn*c^(-(n-j))` (multiply by `c^(-(n-j))>0`); substitute `Mn<=r0` |
| HMS-09 | `c>1`; `r0>0`; `Mj>=0`; `M0 >= c^j*Mj`; `M0 <= r0` | `Mj <= r0*c^(-j)` | `Mj <= M0*c^(-j)`; substitute `M0<=r0` |
| HMS-10 | `c>=1`; `mu>=0`; `r0>=0`; `(Mj<=mu) or (Mj<=r0*c^(-(n-j))) or (Mj<=r0*c^(-j))`; `min(j,n-j)<=n-j`; `min(j,n-j)<=j` | `Mj <= max(mu, r0*c^(-min(j,n-j)))` | three-case split; `c>=1` and `min<=n-j`, `min<=j` give `c^(-(n-j))<=c^(-min)`, `c^(-j)<=c^(-min)`; `max` covers the `mu` case |
| HMS-11 | `c>1`; `mu>0`; `r0>0`; `L>=0`; `r0 <= c^L*mu` | `r0*c^(-L) <= mu` | multiply `r0<=c^L*mu` by `c^(-L)>0` |
| HMS-12 | `j>=L`; `n-j>=L` | `min(j,n-j) >= L` | both `j` and `n-j` are `>=L`, so their minimum is `>=L` |
| HMS-13 | `mu>=0`; `Mj<=max(mu,A)`; `A<=mu` | `Mj <= mu` | `max(mu,A)=mu` when `A<=mu`; substitute |
| HMS-14 | `c>1`; `r0>0`; `L>=0`; `r0*c^(-L)<=mu`; `min(j,n-j)>=L` | `r0*c^(-min(j,n-j)) <= mu` | `c^(-min)<=c^(-L)` (`c>1`, `min>=L`); multiply by `r0>0`; substitute `r0*c^(-L)<=mu` |

`M` and `v` above are real components or maxima, `a` a row rate in `[g,G]`, `dd` an error
magnitude. No float, no integral, no trigonometric or phase average, no cited step appears in
any row.

## Coverage of every case of the child's claim

| Case of the child | Covered by | What stays outside the ledger |
|---|---|---|
| Claim 0, stable max at `j`: `M_{j+1}>=(1-2G)M_j-eps` | HMS-01 (max row is stable) | row-form existence J1 (HMS-D01), neighbourhood J2 (HMS-D02) |
| Claim 0, unstable max at `j` | HMS-02 (max row is unstable) | same |
| Claim 0', ratio `M_j<=(7/5)M_{j+1}` when `M_{j+1}>mu` | HMS-03 | `eps<=th*g*mu<th*a*M_{j+1}` is the row's own error bound under `M_{j+1}>mu`; uses nothing external |
| Claim 1, forward growth | HMS-04 | J1 |
| Claim 2, backward growth | HMS-03 (ratio) then HMS-05 | J1; the ratio's antecedent names the previous-node max |
| Claim 3, forward no reversal | HMS-06 on `x=M_j`, `y=M_{j+1}`; finite split on whether some unstable row attains `max` at `j+1` (else every maximiser is stable and claim 2 applies) | finite row split only; J1 |
| Claim 3, backward no reversal | HMS-06 mirrored on `x=M_j`, `y=M_{j-1}`; same finite split | mirror is by the stated `U`/`S` split, not a separate reading |
| Claim 4, big unstable node envelope | HMS-07 (chain `M_n>=c^(n-j)M_j`) then HMS-08 | type propagation along the chain (HMS-D06) |
| Claim 4, big stable node envelope | HMS-07 mirrored to `M_0>=c^j*M_j` then HMS-09 | type propagation (HMS-D06) |
| Claim 4, node not big | `M_j<=mu` is the disjunct itself, carried into HMS-10 | none: `M_j<=mu` is a hypothesis case of the envelope |
| Claim 4, envelope assembly and `min(j,n-j)` | HMS-10 | none |
| Claim 5, tube at `L<=j<=n-L` | HMS-12, HMS-14, HMS-13, fed by HMS-10 | the closed form of `L` and `r0<=c^L*mu` (HMS-D04) |
| `kappa=gamma/2`, `c=1+kappa` | definition, folded into HMS-04, HMS-05, HMS-07 | none |
| Endpoints `j=0`, `j=n`; any `n>=1`; any `m`; any split `U`/`S` | `min(0,n)=min(n,0)=0` in HMS-10, so both `<=r0`; rows hold for any finite `m` and any split since only the sign `s` enters | none |
| Bound `L<=4 ln(r0/mu)/gamma+1`, `L=O(p^-5 log(1/p))` | none | HMS-D03, HMS-D04, HMS-D05 |

Every clause of the child's claim is either an eligible row or a named dropped piece. The only
piece of the discrete Lemma not in an eligible row is the type propagation along a chain
(HMS-D06), and the only arithmetic pieces left out are the `ln` bounds (HMS-D03, HMS-D04).

## DROPPED (ineligible, with exact reason)

| id | dropped piece | why ineligible |
|---|---|---|
| HMS-D01 | J1: the exact return map has the row form `(F)` with constants `g,G,th,eps` of note 184 section 3 | unproved read-only join; dynamical derivative bounds and change of basis, no machine check; program `sorry` |
| HMS-D02 | J2: every node of the traverse has `M_j<=r0` | unproved read-only join (H3, note 184 section 2); program `sorry`; external dynamics |
| HMS-D03 | J3: `ln(1+x)>=x/2` on `(0,1]` | external calculus (concavity of `ln`); not finite algebra, order, substitution or quotient/remainder; program `sorry` |
| HMS-D04 | `L = ceil(ln(r0/mu)/ln(1+kappa))` and `L <= 4*ln(r0/mu)/gamma + 1`; hence `r0<=c^L*mu` | requires HMS-D03 and real logarithms; external analysis. Only the exact antecedent `r0<=c^L*mu` is used, and it is stated, not derived |
| HMS-D05 | `g=c*p^5`, `L=O(p^-5*log(1/p))`, the `p<p1` constants | asymptotic analysis with ineffective constants; external |
| HMS-D06 | closure of the node-type sets `A_U` under `j->j+1` and `A_S` under `j->j-1`, and the geometric growth of `M` along both | hand induction over sets and types; program `sorry`. Only the scalar `repeats` chain HMS-07 is kept; the per-step growth and no-reversal that would feed it are HMS-04 and HMS-06 |
| HMS-D07 | section 3 dictionary: rates `(1+-Delta*sqrt6)`, `(1+-Delta*p^2*sqrt(Lambda)*e(t))`, `gamma=c_d*p^5`, `G=O(p^3)<=1/8` | cited mathematical source (note 184 section 3) and dynamical identification; read, not derived |
| HMS-D08 | decomposition of `d_{j,i}` into coupling blocks, the quadratic remainder `r(x,y)-r(x,0)` with `C*r0<=th*gamma`, and the `t_j` to `t_{j+1}` basis change | unproved read-only join; "bounded" and "can be made small" are read from note 184, not checked |
| HMS-D09 | `eps` provenance: `r(x,0)=O_d(p^N)`, the `t`-drift of `z_*`, and `N>M_tube+5+log margin` | unproved read-only join and external analysis of the remainder |
| HMS-D10 | "`r0` must shrink like `p^5`", the constant in `r0/mu=p^-K`, `ln r0` dependence | external analysis over `p`; not a scalar implication |
| HMS-D11 | prose readings: that the backward assertion concerns the vector maximum and not one row; that "grows on the previous step" means `M_{j-1}>=c*M_j` | reading of the note's wording; nothing to check algebraically |
| HMS-D12 | the claim that `(F)` holds at every node including nodes far from `z_*` up to `M=r0` | unproved read-only join; part of J1 |
| HMS-D13 | cited sources: notes 184 and 185, Katok-Hasselblatt / Palis-Takens shadowing (not read), `b_polar_shadow.totum.py` (listed, not run), neighbouring leaf `h44-tube-entry-growth` | cited mathematical sources, not read or derived here; nothing rests on them |
| HMS-D14 | any float, `Decimal`, grid or CSV computation | numerical evidence; decides nothing |
| HMS-D15 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and every integral, trigonometric or phase-averaging atom | explicitly ineligible; this child's claim contains no such atom, and none is used |
| HMS-D16 | the four program `sorry`s (chain induction, `ln` bound, J1, J2) treated as closure | they name unshown steps, not proofs; no self-declared strict closure is made here |
| HMS-D17 | "this is the claim of note 184 section 5, first paragraph" | identification by reading; external cross-reference, not a scalar implication |

## Boundary

This ledger is a mechanical decomposition of `h5-hyperbolic-max-step`, not a proof of it. It does
not supply J1 or J2, does not prove the type propagation or the `ln` bounds, and does not close
the child, H5 or H. Every eligible row is one exact implication with the explicit scalar form of
`(F)` and `(N)` as antecedents; every piece needing `A06`, `A15`, wave-integral composition, a
cited source, an unproved read-only join, external analysis or numerical evidence is named in
DROPPED. `--sorries` on `general_theorem.totum.py` is unchanged.

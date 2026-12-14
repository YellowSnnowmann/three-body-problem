# m1-extract-a: mechanical micro-ledger for child A under parent B

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child `A`
of parent `B` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: no existing leaf, program or
ledger is edited, and no proof program is written. It extracts only elementary obligations that
current chemlean could check as exact algebra, order, substitution or quotient/remainder steps.
Nothing here closes `A`, `B` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of child A

`LEAF_B.md`, row `A` (read): **"Exact input and a specified family or invariant set -- decide
membership with its actual hypotheses. This starts the induction, but does not prove a suitable
set exists."** The leaf [`b4-a-admission-assembled-predicate`](b4-a-admission-assembled-predicate.md)
assembles the specified families as seven tests and states the honest residual: `admiss` is
total, terminating and sound for the seven named families, while acceptance coverage of `D` is
false and the genuine coverage of `D` is `T3` (OPEN), not `A`.

So the claim to split is:

> Given an exact rational start `x = (m_i>0, G>0, x_i, v_i)`, pairwise distinct positions, hit
> distance `d>0`, and one specified admission family `F` in {Kepler-critical, GMPS-X,
> Floored-P, K-(V), S1-launch, Tail-NB, F3-Moulton}, decide `x in F` with `F`'s actual
> hypotheses, and combine the seven decisions into one total, single-valued predicate that
> forwards each accepted branch.

The coverage map below shows every case of that claim. Rows are eligible; pieces that fail the
rule are listed with reasons in the DROPPED section. `A06` (FTC2), `A15` (symbolic trigonometry)
and wave-integral composition are not used by `A`; any route that would import them is excluded
in `D26`.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no field theory, no cited source, no read-only join,
no external analysis and no numerical evidence. Weakening a conclusion, widening a bound, or
assuming the desired conclusion as a hypothesis is not done. `sqrt` appears only where the
antecedent already gives a nonnegative square root; the general nested-radical decision (a4's
tower induction) and radical independence (a1) are dropped.

## Eligible ledger (AM-01 to AM-55, dependency order)

Legend: `Q` rational, `r_ab = sqrt(q_ab)`, `q_ab = r_ab^2`, `h = q x u`, `h2 = abs(h)^2`.
Every row is one step. `show`/`exact` means the step is an exact polynomial or rational
identity/inequality; no row needs a new proof rule.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| AM-01 | rational vectors `q,u,Y,V`; rational `al,be`; `r_ij^2=q.q`, `x_k-x_i=Y+al q`, `x_k-x_j=Y-be q` | `r_ik^2=Y.Y+2 al(Y.q)+al^2(q.q)` and `r_jk^2=Y.Y-2 be(Y.q)+be^2(q.q)` | expand the dot product bilinearly |
| AM-02 | rational `q,u`; `q'=-q`, `u'=-u` | `q'.q'=q.q`, `u'.u'=u.u`, `q'.u'=q.u` | substitute; each product has two sign changes |
| AM-03 | rational `q,u` in `R^3` | `abs(q x u)^2=(q.q)(u.u)-(q.u)^2` | component expansion, completing squares (Lagrange identity) |
| AM-04 | rational `n`; `L_in=n(q x u)`; `h2=abs(q x u)^2` | `L_in^2=n^2 h2` | substitute the definition and collect `n^2` |
| AM-05 | rational `n,f`; `L=n(q x u)+f(Y x V)`; `h2=abs(q x u)^2`; `h_out2=abs(Y x V)^2` | `L.L=n^2 h2+2nf((q x u).(Y x V))+f^2 h_out2` | expand the squared norm of a sum |
| AM-06 | rational `Y,V` in `R^3` | `abs(Y x V)^2=(Y.Y)(V.V)-(Y.V)^2` | Lagrange identity as AM-03 |
| AM-07 | `Y.Y>0`; `Rdot=(Y.V)/abs(Y)` | `Rdot=(Y.V)sqrt(Y.Y)/(Y.Y)` and `sign(Rdot)=sign(Y.V)` | `abs(Y)^2=Y.Y>0`; multiply by `abs(Y)` and keep the positive denominator |
| AM-08 | `d>0`, `r_ab>=0` | `r_ab>=d` iff `r_ab^2>=d^2` | squaring is strictly increasing on `[0,inf)` |
| AM-09 | `s=q_ij>0`; `R=abs(Y)`; `r=sqrt(s)` | `R>=8r` iff `Y.Y>=64s` | square the nonnegative inequality `R>=8r` |
| AM-10 | `q_ab=s_ab m_ab^2`, `s_ab>0`, `m_ab` rational; `1/r_ab=sqrt(s_ab)/(m_ab s_ab)`; `E_in=(n/2)u.u-G m_i m_j/r_ij`; `E=T-G m_i m_j/r_ij-G m_k m_i/r_ik-G m_k m_j/r_jk`; `T=(n/2)u.u+(f/2)V.V` | `E_in in Q+Q r_ij`; `E in Q+Q r_ij+Q r_ik+Q r_jk` | substitute `1/r_ab` and collect rational coefficients |
| AM-11 | `E_in=(n/2)u.u-G m_i m_j/r_ij`; `E=T-G m_i m_j/r_ij-G m_k m_i/r_ik-G m_k m_j/r_jk`; `T=(n/2)u.u+(f/2)V.V`; `u=E_in-E` | `u=-(f/2)V.V+G m_k(m_i/r_ik+m_j/r_jk)` | substitute and cancel the two inner terms `G m_i m_j/r_ij` |
| AM-12 | `w=-E>0`; `u_norm=(E_in-E)/w`; rational `c` | `sign(u_norm)=sign(E_in-E)`; `u_norm>=c` iff `E_in-E-c w>=0` | multiply or divide by the positive `w` |
| AM-13 | `h=q x u`; `eps=u.u/2-K/r`; `h2=abs(h)^2`; `e_vec=(u x h)/K-q/r`; `K!=0` | `(u x h).q=h2`; `abs(u x h)^2=(u.u)h2`; `e^2=(u.u)h2/K^2-2h2/(K r)+1` | expand `e_vec.e_vec`; use the scalar triple product and `u.h=0`; `q.q=r^2` |
| AM-14 | `eps=u.u/2-K/r`; `h2=abs(q x u)^2`; `K!=0` | `e^2=1+2 eps h2/K^2` | substitute `eps` and expand `2 eps h2/K^2` |
| AM-15 | `eps<0`; `h2>=0`; `K!=0` | `e^2<1` iff `eps h2<0`; `e^2=1` iff `h2=0`; if `h2>0` then `e^2<1` | `e^2-1=2 eps h2/K^2` with `K^2>0` and `2 eps<0` |
| AM-16 | `h2=0`; `eps<0` | `e^2=1` and `e=1` | substitute `h2=0`; take the nonnegative root |
| AM-17 | `eps!=0`; `eps=u.u/2-K/r`; `K!=0`; `a=-K/(2 eps)` | `a=K r/(2K-r u.u)` | `2K-r u.u=-2r eps`; substitute and cancel `r` |
| AM-18 | `q(rho)=2 eps rho^2+2K rho-h2`; `e^2=1+2 eps h2/K^2`; `K!=0` | discriminant `4K^2+8 eps h2=4K^2 e^2` | substitute `e^2` and expand `4K^2(1+2 eps h2/K^2)` |
| AM-19 | `eps<0`; `q(rho)=2 eps rho^2+2K rho-h2`; `a=-K/(2 eps)`; `d<=a`; `q(d)<=0`; `q(rho*)=0`; `rho*>0` | `rho*>=d` | if `rho*<d` then `q(rho*)-q(d)=(rho*-d)(2 eps(rho*+d)+2K)<0` since `rho*+d<2a=-K/eps`, so `q(rho*)<q(d)<=0`, contradiction |
| AM-20 | `eps>0`; `q(0)=-h2<0`; `K>0`; `d>0`; `q(d)<=0`; `q(rho*)=0`; `rho*>0` | `rho*>=d` | if `d>rho*` then `q(d)-q(rho*)=(d-rho*)(2 eps(d+rho*)+2K)>0`, so `q(d)>0`, contradiction |
| AM-21 | `eps=0`; `q(rho)=2K rho-h2`; `K>0`; `h2>0`; `rho*=h2/(2K)`; `d>0` | `rho*>=d` iff `d<=h2/(2K)` | solve the linear equation and compare rationals |
| AM-22 | `eps<0`; `q(rho)=2 eps rho^2+2K rho-h2`; `a=-K/(2 eps)`; `D>=a`; `q(D)<=0`; `q(rho+)=0`; `rho+>=a` | `rho+<=D` | if `rho+>D` then `q(rho+)-q(D)=(rho+-D)(2 eps(rho++D)+2K)<0`, so `q(rho+)<q(D)<=0`, contradiction |
| AM-23 | `e>=0`; scalars `a` | `periapse=a(1-e)`, `apoapse=a(1+e)`; if `e=0` both equal `a` | substitute `e=0` and reduce |
| AM-24 | `a>=0`, `b>=0` | `sqrt(a)sqrt(b)=sqrt(a b)` | both sides nonnegative; square both: `a b` |
| AM-25 | `y>=0`, `r>=0`, `x=r^2 y` | `sqrt(x)=r sqrt(y)` | `(r sqrt(y))^2=r^2 y=x`; both sides nonnegative |
| AM-26 | `z>0`, `s=sqrt(z)` | `s>0` and `s^2=z` | definition of the nonnegative square root; positivity from `z>0` |
| AM-27 | `s^2=z` | `(x+y s)(x-y s)=x^2-y^2 z` | expand and substitute `s^2=z` |
| AM-28 | `x>0`, `y<0`, `z>0`, `s>0`, `s^2=z` | `sign(x+y s)=sign(x^2-y^2 z)` | `x+y s>0` iff `x>abs(y)s>0` iff `x^2>y^2 z`; equality and `<` likewise |
| AM-29 | `x<0`, `y>0`, `z>0`, `s>0`, `s^2=z` | `sign(x+y s)=-sign(x^2-y^2 z)` | `x+y s=y s-abs(x)`; positive iff `y^2 z>x^2`; so `sign=sign(y^2 z-x^2)` |
| AM-30 | `s>0`; (a) `y=0`; (b) `x=0`; (c) `xy>0` | (a) `sign(x+y s)=sign(x)`; (b) `=sign(y)`; (c) `=sign(x)` | (a) the `s` term vanishes; (b) `ys` has the sign of `y`; (c) two terms of one sign add with that sign |
| AM-31 | `s^2=z`; `N=x^2-y^2 z!=0` | `1/(x+y s)=(x-y s)/N` | multiply numerator and denominator by `x-y s` and use AM-27 |
| AM-32 | `s>0`, `s^2=z>0`, `x^2=y^2 z`, `x!=0`, `y!=0`, `sign(x)=sign(y)` | `x+y s=2x` and `1/(x+y s)=1/(2x)` | `abs(x)=abs(y)s`; equal signs give `ys=x`; sum is `2x` |
| AM-33 | integers `s,n`; real `N`; `s^2<=n<=N<n+1<=(s+1)^2` | `0<=sqrt(N)-s<1` | monotonicity of `sqrt` on `[0,inf)`: `s<=sqrt(N)<s+1` |
| AM-34 | real `V,S,D`; integer `b>=0`; `abs(2^b V-S)<=D`; `abs(S)>D` | `sign(V)=sign(S)` | `2^b V=S+e`, `abs(e)<=D<abs(S)`; `S+e` has the sign of `S`; `2^b>0` |
| AM-35 | finite rationals `a_i`, positives `x_i`; one replacement `(a_i,x_i)->(a_i r,x_j)` with `x_i=r^2 x_j` | the real sum `sum a_i sqrt(x_i)` is unchanged | AM-25 gives `a_i sqrt(x_i)=a_i r sqrt(x_j)`; a finite sum is unchanged termwise |
| AM-36 | squarefree positive integers `d,e`; `g=gcd(d,e)`; `d'=d/g`; `e'=e/g` | `sqrt(d)sqrt(e)=g sqrt(d'e')` | `d e=g^2 d'e'`; apply AM-24 twice and AM-25 with `r=g` |
| AM-37 | `z=sum_d c_d sqrt(d)`, `w=sum_e f_e sqrt(e)` finite, `d,e` squarefree | `z w=sum_{d,e} c_d f_e g sqrt(d'e')`, `g=gcd(d,e)` | distribute and apply AM-36 to each product |
| AM-38 | `q_12=2`, `q_13=8` | `r_13=2r_12`, `r_12 r_13=4`; the monomials `1,r_12,r_13,r_12r_13` are `Q`-dependent | `8=4*2` gives `sqrt(8)=2 sqrt(2)` by AM-25; `2(sqrt 2)^2=4` |
| AM-39 | integers `a=m^2>0`, `b=n^2>0` | `sqrt(a/b)=m/n` | `(m/n)^2=a/b`; both sides nonnegative |
| AM-40 | `p in Q[x_1,...,x_n]`; exact rational `x in Q^n` | `p(x) in Q` and its sign is decided by exact rational arithmetic | substitute rationals; `Q` is closed under `+` and `*`, and ordered |
| AM-41 | `M_1,M_2,M_3>0`; `rho>0`; `A_1=M_2+M_3/(1+rho)^2`; `A_2=-M_1+M_3/rho^2`; `A_3=-M_1/(1+rho)^2-M_2/rho^2`; `P(rho)=M_1 rho^3(rho^2+3rho+3)+M_2(rho+1)^2(rho^3-1)-M_3(3rho^2+3rho+1)` | `rho^2(1+rho)^2[rho(A_1-A_2)-(A_2-A_3)]=P(rho)` | substitute the `A_i`, clear the denominators, collect powers of `rho` |
| AM-42 | as AM-41 | `P(rho)/rho^3=c5 rho^2+c4 rho+c3-d2/rho-d1/rho^2-d0/rho^3` with `c5=M_1+M_2`, `c4=3M_1+2M_2`, `c3=3M_1+M_2`, `d2=M_2+3M_3`, `d1=2M_2+3M_3`, `d0=M_2+M_3`, all `>0` | divide termwise and read each coefficient sign from `M_i>0` |
| AM-43 | `0<rho<t`; `c5,c4,c3,d2,d1,d0>0` | `f(t)-f(rho)>0` for `f(s)=c5 s^2+c4 s+c3-d2/s-d1/s^2-d0/s^3` | each difference `t^k-rho^k>0` and `1/rho^k-1/t^k>0`, multiplied by a positive coefficient |
| AM-44 | rational `rho>0` | the reversal `rho->1/rho` is rational | reciprocal of a nonzero rational is rational |
| AM-45 | integers `p,q` with `q!=0`; integer polynomial `P(rho)=sum c_k rho^k`, degree `5` | `q^5 P(p/q)=sum c_k p^k q^(5-k)`, an integer | substitute and clear the denominators `q^5` |
| AM-46 | `M_1=M_2=M_3=1`; `P` as AM-41 | `P(rho)=2rho^5+5rho^4+4rho^3-4rho^2-5rho-2` and `P(1)=0`; if `M_1=M_3` then `P(1)=0` | substitute the masses, expand; at `rho=1` collect `7M_1-7M_3` |
| AM-47 | `u>0`; `A_u={z in Sigma: mu(z)>=u}`; `mu=min(m4,j_R)`; `j_R(z)=-theta_R` on `Sigma`; `m4(z)<=m4*` | if `A_u` is nonempty then `u<=-theta_R` and `u<=m4*` | pick `z in A_u`; chain `u<=mu(z)<=j_R(z)` and `u<=mu(z)<=m4(z)<=m4*` |
| AM-48 | `u>0`; `u<=-theta_R`; `u<=m4*`; `z* in Sigma_K`; `m4(z*)=m4*`; `j_R(z*)=-theta_R`; `mu=min(m4,j_R)` | `z* in A_u` | `m4(z*)>=u` and `j_R(z*)>=u`, so `min>=u` |
| AM-49 | `u>0`; `A_u` nonempty; `j_R(z)=-theta_R` on `Sigma` | `theta_R<0` | `u<=-theta_R` and `u>0` give `-theta_R>0` |
| AM-50 | seven verdicts `v_i in {accept,reject,open}`; `admiss=OR_i [v_i=accept]`; `route=` first accepting index in a fixed finite order | `admiss` has one boolean value and `route` is at most one index | evaluate the finite OR; first match in a fixed list is unique |
| AM-51 | `admiss(x)=OR_i acc_i(x)` | `admiss(x)` is true iff some `acc_i(x)` is true | truth table of a finite disjunction |
| AM-52 | a disjunct is `open` on `x`; the convention maps `open` to not-accept | that disjunct contributes false to `admiss(x)` | apply the stated convention to the disjunct |
| AM-53 | `Sigma` a set; `I` a function; `Omega` a set; `Omega*={c: for all y in Sigma, I(y)=c implies y in Omega}`; `Phi(x0) in Sigma`; `I(Phi(x0))=I(x0)`; `I(x0) in Omega*` | `Phi(x0) in Omega` | instantiate `y=Phi(x0)`, `c=I(x0)` in the universal; both antecedents hold |
| AM-54 | for all `eps>0`, `Omega_eps` is a subset of `Omega_{eps/2}`; `Omega*_eps={c: for all y in Sigma, I(y)=c implies y in Omega_eps}` | `Omega*_eps` is a subset of `Omega*_{eps/2}` for all `eps>0` | `y in Omega_eps` implies `y in Omega_{eps/2}`; the universal is monotone |
| AM-55 | `I(Phi(x0))=I(x0)`; `Omega_face={y: I(y)=I0}` | `Phi(x0) in Omega_face` iff `I(x0)=I0` | substitute `I(Phi(x0))=I(x0)` in the defining equality |

## Coverage of every case of child A

| Case of `A` | Covered by | Status of the case |
| --- | --- | --- |
| Exact rational start and scalar table | AM-01 to AM-23, AM-40 | eligible table algebra; the table is not a membership decision |
| Kepler-critical family (`crit=0`, `Rdot=v*`) | AM-07, AM-08, AM-09 give the table fields; the accept test is D9 | accept decision DROPPED (v* is a flow limit/P2 core) |
| GMPS-X family | none | DROPPED in full (D20) |
| Floored-P family | none (AM-40 only evaluates a given rational polynomial) | DROPPED in full (D21) |
| K-(V) family | none | DROPPED in full (D19) |
| S1-launch family | AM-47 to AM-49 (set algebra of `A_u`) | flow identification and L2/L3 chain DROPPED (D24) |
| Tail-NB family | none | DROPPED in full (D22) |
| F3-Moulton family | AM-41 to AM-46 (polynomial core) | classification, existence and search DROPPED (D23) |
| Assembly `admiss` | AM-50 to AM-52 | finite logical core only; coverage/forwarding DROPPED (D25) |
| Integral saturation / face test | AM-53 to AM-55 | logic only; exact-integral constancy DROPPED (D18) |

No case of `A` is omitted: the eligible rows above are the mechanical part of each case that
survives the rule; every other part appears in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | a1 Lemma (`sqrt_independence`): distinct squarefree `sqrt(s_i)` are `Q`-independent; zero test | needs field degree and the tower law, cited standard facts; no chemlean field theory; named `sorry` (cited source, not mechanical) |
| D2 | a2 zero-test completeness and termination: `sum a_i sqrt(x_i)=0` iff merged coefficients vanish; nonzero-coefficient loop halts | rests on D1 |
| D3 | a2 exact `_rational_sqrt` "only if" (`p/q` square implies `p,q` squares) and `math.isqrt` floor correctness | coprime/unique-factorization argument and a Python library fact; external read-only join. Only the bracket conditional on the floor hypothesis is kept (AM-33) |
| D4 | a3 `[K:Q]=2^k`, d-form uniqueness, zero and sign decision over `K` | rests on D1; field theory |
| D5 | a3 squarefree-part existence/uniqueness and d-form key closure | unique factorization, not a chemlean step; external number theory |
| D6 | a4 correctness and termination of the tower sign by induction on the level | structural induction over towers, named `sorry`; no tower type in chemlean. Per-level rules only are kept (AM-26 to AM-32) |
| D7 | a4/a5 Kepler facts: `e` is the Laplace-Runge-Lenz length; apsides solve the radial equation; `e^2>=0` as a squared norm; periapse is the smaller root | cited textbook dynamics. AM-18 to AM-23 speak only about roots of the stated quadratic, not about the physical periapse |
| D8 | a5/kepler-total-table completeness of the scalar list read by S, R, M, P | read-only join J4; no program checks it |
| D9 | a5 critical speed `v*` and the Kepler accept condition `Rdot=v*` | `v*` is a flow limit and a P2-core object with no closed form; named `sorry`; dynamical/external analysis |
| D10 | a5 degenerate interpretations `Y=0` ("no far body"), `h2=0` ("collision orbit"), `eps=0` ("a undefined") | structural/read meanings, not algebra. The algebraic identities at those values are kept where they are exact |
| D11 | a6 Theorem T (Tarski-Seidenberg with effectiveness) and CAD | cited textbook theorem, unread, named `sorry` |
| D12 | a6 case 3 general algebraic `x`: minimal polynomial, primitive element, resultants, gcd, root isolation | field theory and cited algorithms |
| D13 | a6 Boolean-formula evaluation for arbitrary formulas and all complexity claims | no formula/algorithm type in chemlean; complexity is external. Only the fixed seven-fold OR is kept (AM-50 to AM-52) |
| D14 | a6/a7 toy examples, rational-grid checks and worked samples | illustrative or numerical evidence, not part of the claim |
| D15 | a7 validated Taylor-model integration, enclosure convergence, IFT continuity, halting theorem, and existence/uniqueness of the positive Moulton root by limits | external analysis and cited numerical-analysis sources (Lohner, Makino-Berz, Tucker); named `sorry` |
| D16 | a7 boundary starts not defined by integrals (`H-bd`), transcendental equality at a boundary | open; external analysis; no exact algebraic test |
| D17 | a7 non-semialgebraicity of the pullback, and the hypothesis that a certificate family is a semialgebraic `Omega` | unproved hand argument and read-only join J4 |
| D18 | a7 exact integrals `E`, `L` are constant along the flow | dynamical read-only join; used only as the antecedent of AM-53, never proved here |
| D19 | K branch: kind-(V) membership by a6 QE; invariant graph, torus and stable-manifold boundaries; KAM, Fenichel, Liouville, flux and a-posteriori arguments | requires D11 and cited theorems; external analysis; the classification of starts is read, not derived |
| D20 | GMPS branch: effective `Theta*`, uniform control `U`, symbol size `LS`, computable conjugacy `J5`; Sigma_2 recursion theory | cited paper (GMPS), unread recursion theory, no decision procedure; open |
| D21 | Floored branch: `P(x0)` is Pi-1, `H0(M_c)`, Zariski-dense exceptional rationals, explicit-start table | recursion theory and open; the concrete start arithmetic is instance evidence, not a general membership decision |
| D22 | Tail branch: `NB(d,S1)`, the all-time spin floor, residual `U` equal to statement P | Pi-1/semi-decidable and open; cited Liouville/Painleve/regularization; external analysis |
| D23 | F3 classification: Euler/Lagrange exhaustion, no-rational-Lagrange descent, rational-root theorem divisibility, non-homothetic stable manifold | cited standard results, named `sorry`, and open. Only the Moulton polynomial identities (AM-41 to AM-46) survive; existence of the root is D15 |
| D24 | S1 flow identification (`rho`, `mu`, `theta_R`, `m4*`, `A_u`) and the L2/L3 launch chain | hand joins J-A/J-radius/J-label/J-chain, ODE/IVT/MVT and external analysis. Only the min/order algebra of `A_u` survives (AM-47 to AM-49) |
| D25 | Assembly acceptance and definedness coverage, proper-subset/empty-interior, `D` has interior, forwarding-hypotheses equality | identity theorem and continuity (external analysis), read joins J1/J-an, and the open T3. Only the finite OR truth table and saturation logic survive (AM-50 to AM-55) |
| D26 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition and any integral or trig atom | explicitly ineligible by the round rule; node `A` has no integral or trigonometric atom, so no route may import them |
| D27 | every float, `Decimal`, seeded-random, grid or CSV computation in the A leaves | numerical evidence only; decides nothing |
| D28 | cited sources: Besicovitch/Mordell, Basu-Pollack-Roy, Bochnak-Coste-Roy, Tarski/Collins, GMPS, Fenichel, KAM (Figueras-Haro-Luque), Lohner/Makino-Berz/Tucker, Soare, Moulton/Wintner/Moeckel/Saari/McGehee | cited mathematical sources; not read or not derived here |
| D29 | read-only joins J1-J5 of a1 to a7 and J1-J4/J-an of b4-a-admission | unproved read-only joins; ineligible by the rule |

## Boundary

This ledger is a mechanical decomposition, not a proof of `A`. It does not decide any rational
start, does not prove a family is nonempty or covering, and does not close `A`, `B` or `D`. Every
eligible row is a single exact implication; every piece that needs independence, quantifier
elimination, a cited source, a read join, external analysis, `A06`/`A15`/wave-integral
composition, or numerical evidence is named in DROPPED. `--sorries` on
`general_theorem.chem.py` is unchanged: the sole parent `sorry` remains `what_is_left_is_open`.

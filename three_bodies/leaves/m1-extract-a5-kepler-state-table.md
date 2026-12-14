# m1-extract-a5-kepler-state-table: mechanical micro-ledger for child a5 under parent A

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`a5-kepler-state-table` of parent `A` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: no
existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean could check as exact algebra, order, substitution
or quotient/remainder steps. Nothing here closes `a5`, `A`, `B` or `D`, and no row is a
self-declared strict closure.

Read for this extraction: `three_bodies/leaves/a5-kepler-state-table.md` and
`three_bodies/leaves/a5-kepler-state-table.chem.py`; the directly linked dependency statements
`a1-sqrt-independence.md`, `a2-radical-sign-sound.md`, `a4-sign-tower.md` (their statements and
joins only, needed to name the blockers); and `LEAF_B.md` node A. The literature those leaves
name (Besicovitch 1940, Mordell 1953, Basu-Pollack-Roy, Bochnak-Coste-Roy, note 16) was **not
read** and nothing below rests on it. No source outside these files was used.

## The exact remaining claim of child a5

`a5-kepler-state-table.md` section 8 (read) states what the leaf does and does not show. The
claim to split, mechanically, is:

> Given a rational start `(m_a>0, G, x_a, v_a in Q^3)` and, for each far body `k`, the inner
> pair `{i,j}` and the derived rational scalars `Mp, M, n, f, al, be, K, q, u, Y, V`, each
> scalar of the start table is an explicit element of `Q`, of a depth-1 field `Q(r)` or
> `Q(|Y|)`, of a linear radical span, or of a depth-2 span `Q(r)(sqrt(e^2))`, with the formula
> displayed in sections 2 to 5; and the listed order tests (`floor`, `Rdot` sign, periapse
> lower bound, apoapse upper bound) reduce to finitely many exact sign tests on those elements.

The leaf's own residual, which the ledger must preserve rather than hide: section 6a (`eps>=0`)
is a hand statement not checked in the chem file; the list of scalars read by `S, R, M, P` is a
read join and not shown complete; `v*` is a named `sorry`; the fit with `a3` is unchecked; and
every sign decision leans on a1/a2/a4. The eligible rows below are exactly the self-contained
algebraic core of the claim. The rest appears in DROPPED with its reason.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no field theory, no cited source, no read-only join,
no external analysis and no numerical evidence. Weakening a conclusion, widening a bound, or
assuming the desired conclusion as a hypothesis is not done. `sqrt` appears only where the
antecedent already gives a nonnegative square root (or the row proves nonnegativity first).
The general zero/sign procedures of a1/a2/a4 (merge, termination, tower induction) are dropped;
only the per-level order rules of a depth-1 field are kept, as in AM-26 to AM-32 of
`m1-extract-a.md`.

## Eligible ledger (AK-01 to AK-45, dependency order)

Legend: `Q` rational, `r_ab = sqrt(s_ab)`, `s_ab = r_ab^2`, `h = q x u`, `h2 = |h|^2`,
`h_out2 = |Y x V|^2`, `R = |Y| = sqrt(Y.Y)`. Every row is one step. `expand`/`substitute`
means an exact polynomial or rational identity or inequality; no row needs a new proof rule.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| AK-01 | rational vectors `q,Y`, rational `al,be`; `s_ij=q.q`; `r_ik^2=(Y+al q).(Y+al q)`; `r_jk^2=(Y-be q).(Y-be q)` | `r_ik^2=Y.Y+2 al(Y.q)+al^2(q.q)` and `r_jk^2=Y.Y-2 be(Y.q)+be^2(q.q)` | expand the dot product bilinearly |
| AK-02 | rational `q,u`; `q'=-q`, `u'=-u` | `q'.q'=q.q`, `u'.u'=u.u`, `q'.u'=q.u`; every square and dot of `q,u` below is unchanged | substitute; each product has two sign changes |
| AK-03 | rational `q,u` in `R^3` | `abs(q x u)^2=(q.q)(u.u)-(q.u)^2` | component expansion (Lagrange identity) |
| AK-04 | rational `n`; `L_in=n(q x u)`; `h2=abs(q x u)^2` | `L_in.L_in=n^2 h2` | substitute the definition and collect `n^2` |
| AK-05 | rational `Y,V` in `R^3` | `abs(Y x V)^2=(Y.Y)(V.V)-(Y.V)^2` | Lagrange identity as AK-03 |
| AK-06 | rational `n,f`; `L=n(q x u)+f(Y x V)`; `c=(q x u).(Y x V)`; `h2,h_out2` as above | `L.L=n^2 h2+2 n f c+f^2 h_out2` | expand the squared norm of a sum |
| AK-07 | `Y.Y>0`; `Rdot=(Y.V)/abs(Y)` | `Rdot=(Y.V)sqrt(Y.Y)/(Y.Y)`; `Rdot^2=(Y.V)^2/(Y.Y)`; `sign(Rdot)=sign(Y.V)` | `abs(Y)^2=Y.Y>0`; multiply and divide by the positive denominator |
| AK-08 | `d>0`, `r_ab>=0` | `r_ab>=d` iff `r_ab^2>=d^2` | squaring is strictly increasing on `[0,inf)` |
| AK-09 | `s=q_ij>0`; `R=abs(Y)`; `r=sqrt(s)` | `R>=8r` iff `Y.Y>=64s` | square the nonnegative inequality `R>=8r` |
| AK-10 | `p in Q[x_1,...,x_n]`; exact rational `x in Q^n`; each floor test is `q_ab-d^2` evaluated at `x` | `p(x) in Q` and its sign is decided by exact rational arithmetic | substitute rationals; `Q` is closed under `+`,`*` and ordered |
| AK-11 | rational `n,G,m_i,m_j,s_ij>0`; `r_ij=sqrt(s_ij)`; `1/r_ij=r_ij/s_ij`; `E_in=(n/2)u.u-G m_i m_j/r_ij` | `E_in=(n/2)u.u-(G m_i m_j/s_ij) r_ij`, an element of `Q+Q r_ij` | substitute `1/r_ij` and collect rational coefficients |
| AK-12 | rational `n,f,G,m_i,m_j,m_k,s_ij,s_ik,s_jk>0`; `T=(n/2)u.u+(f/2)V.V`; `E=T-G m_i m_j/r_ij-G m_k m_i/r_ik-G m_k m_j/r_jk`; `1/r_ab=r_ab/s_ab` | `E=T-(G m_i m_j/s_ij)r_ij-(G m_k m_i/s_ik)r_ik-(G m_k m_j/s_jk)r_jk`, in `Q+Q r_ij+Q r_ik+Q r_jk` | substitute each `1/r_ab` and collect |
| AK-13 | `E_in,E,T` as AK-11, AK-12; `u=E_in-E` | `u=-(f/2)V.V+G m_k(m_i/r_ik+m_j/r_jk)`; the `r_ij` terms cancel; `u in Q+Q r_ik+Q r_jk` | substitute and cancel the two terms `G m_i m_j/r_ij` |
| AK-14 | rational masses, positions, velocities, `G`; `E(k)` expressed for inner pair `{i,j}` and far body `k` as in AK-12 | `E(k)=E(k')` for all choices of far body: the sum is over the same three unordered pairwise distances | reindex the sum over `{0,1,2}` pairs; addition is commutative and associative |
| AK-15 | `w=-E>0`; `u_norm=(E_in-E)/w`; rational `c` | `sign(u_norm)=sign(E_in-E)`; `u_norm>=c` iff `E_in-E-c w>=0`; `>` likewise | multiply or divide by the positive `w` |
| AK-16 | `w>0`, `n>0`, `G m_i m_j!=0`; `star2=n(G m_i m_j)^2/(2w)`; `v_norm=L_in^2/star2-1`; `L_in^2=n^2 h2` | `v_norm=2w L_in^2/(n(G m_i m_j)^2)-1=2w n h2/(G m_i m_j)^2-1` | substitute `star2`, invert the nonzero quotient, simplify |
| AK-17 | `h=q x u`; `K!=0`; `r>0`; `q.q=r^2`; `e_vec=(u x h)/K-q/r` | `u.h=0`; `(u x h).q=h2`; `abs(u x h)^2=(u.u)h2` | scalar triple product and `u.(q x u)=0`; Lagrange identity |
| AK-18 | as AK-17; `e^2=e_vec.e_vec` | `e^2=(u.u)h2/K^2-2h2/(K r)+1` | expand `e_vec.e_vec` using AK-17 and `q.q=r^2` |
| AK-19 | `eps=u.u/2-K/r`; `h2=abs(q x u)^2`; `K!=0`; `e^2` as AK-18 | `e^2=1+2 eps h2/K^2` | substitute `eps` and expand `2 eps h2/K^2` |
| AK-20 | `eps<0`; `h2>=0`; `K!=0`; `e^2=1+2 eps h2/K^2` | `e^2<1` iff `eps h2<0`; `e^2=1` iff `h2=0`; if `h2>0` then `e^2<1` | `e^2-1=2 eps h2/K^2`, with `K^2>0` and `2 eps<0` |
| AK-21 | `h2=0`; `eps<0`; `L_in^2=n^2 h2`; `v_norm` as AK-16 | `e^2=1`; `e=1`; `L_in^2=0`; `v_norm=-1` | substitute `h2=0`; take the nonnegative root |
| AK-22 | `eps=u.u/2-K/r`; `eps!=0`; `K!=0`; `r>0`; `a=-K/(2 eps)` | `a=K r/(2K-r u.u)` | `2K-r u.u=-2r eps`; substitute and cancel `r` |
| AK-23 | rational `c1,c2,s`; `s>0`; `r=sqrt(s)`; `N=c1^2-c2^2 s!=0` | `(c1+c2 r)(c1-c2 r)=N` and `1/(c1+c2 r)=(c1-c2 r)/N` | expand and use `r^2=s`; multiply numerator and denominator by the conjugate |
| AK-24 | `eps=c1+c2 r in Q(r)`, rational `c1,c2`; `eps!=0`; rational `K!=0`; `a=-K/(2 eps)` | `a=(-K/2)(c1-c2 r)/(c1^2-c2^2 s)`, an element of `Q+Q r` | apply AK-23 to `1/eps` and multiply by the rational `-K/2` |
| AK-25 | `q(rho)=2 eps rho^2+2K rho-h2`; `e^2=1+2 eps h2/K^2`; `K!=0` | discriminant `4K^2+8 eps h2=4K^2 e^2` | substitute `e^2` and expand `4K^2(1+2 eps h2/K^2)` |
| AK-26 | `eps<0`, `K>0`; `e>=0`; `e^2=1+2 eps h2/K^2`; `rho_-,rho_+` roots of `q(rho)=0` with `rho_-<=rho_+`; `a=-K/(2 eps)` | `rho_-=a(1-e)`, `rho_+=a(1+e)`; if `e=0` both equal `a` | quadratic formula with AK-25 discriminant `(2K e)^2`; `K/(2 eps)=-a` |
| AK-27 | `eps<0`, `K>0`, `a=-K/(2 eps)`; `q(rho)=2 eps rho^2+2K rho-h2`; `rho_-<=a`; `q(rho_-)=0`; `d<=a`; `q(d)<=0` | `d<=rho_-` | `q` is increasing on `(-inf,a]`; if `rho_-<d<=a` then `q(d)>q(rho_-)=0`, contradicting `q(d)<=0` |
| AK-28 | `eps<0`, `K>0`, `a=-K/(2 eps)`; `q` as above; `rho_-<=a<=rho_+`; `q(rho_-)=0`; `rho_->=d` | `d<=a` and `q(d)<=0` | chain `d<=rho_-<=a`; `q` increasing on `(-inf,a]` gives `q(d)<=q(rho_-)=0` |
| AK-29 | `eps>0`, `K>0`; `q(rho)=2 eps rho^2+2K rho-h2`; `q(0)=-h2<0`; `rho*>0` with `q(rho*)=0`; `d>0` | `rho*>=d` iff `q(d)<=0` | `q` is increasing on `[0,inf)`; its only positive root is `rho*` |
| AK-30 | `eps=0`, `K>0`; `q(rho)=2K rho-h2`; `rho*` with `q(rho*)=0`; `d>0` | `rho*=h2/(2K)`; `rho*>=d` iff `d<=h2/(2K)` | solve the linear equation; divide by the positive `2K` |
| AK-31 | `eps<0`, `K>0`, `a=-K/(2 eps)`; `q` as above; `rho_+>=a`; `q(rho_+)=0`; `D>=a`; `q(D)<=0` | `rho_+<=D` | `q` is decreasing on `[a,inf)`; if `rho_+>D>=a` then `q(D)>q(rho_+)=0`, a contradiction |
| AK-32 | `eps<0`; `eps=c1+c2 r`, rational `c1,c2`, `r=sqrt(s)`, `s>0`; `a=-K/(2 eps)`; `q(d)=2d^2 eps+2K d-h2` | `a` and `q(d)` lie in `Q(r)`; `a-d` and `q(d)` are elements whose signs the depth-1 rules of AK-33, AK-34 decide | AK-24 for `a`; substitute `eps=c1+c2 r` in `q(d)` and collect |
| AK-33 | rational `c1,c2`, `s>0`, `r=sqrt(s)` | (i) `c2=0` gives `sign(c1+c2 r)=sign(c1)`; (ii) `c1=0` gives `sign(c1+c2 r)=sign(c2)`; (iii) `c1 c2>0` gives `sign(c1+c2 r)=sign(c1)` | (i) the radical term vanishes; (ii) `c2 r` has the sign of `c2`; (iii) two terms of one sign add with that sign |
| AK-34 | rational `c1,c2`, `s>0`, `r=sqrt(s)`, `c1 c2<0` | `sign(c1+c2 r)=sign(c1^2-c2^2 s)`; `c1+c2 r=0` iff `c1^2=c2^2 s` | compare `abs(c1)` with `abs(c2) r` by squaring; `r^2=s>0` |
| AK-35 | `eps=0`; `eps=u.u/2-K/r`; `r>0` | `2K-r u.u=0`; the expression `K r/(2K-r u.u)` has a zero denominator and no value | multiply `eps=0` by `2r` |
| AK-36 | `K!=0`, `r>0`; real `q,u`, `h=q x u`; `e_vec=(u x h)/K-q/r`; `e^2=e_vec.e_vec` | `e^2>=0`; `e^2=0` iff `e_vec=0` | a sum of three real squares is nonnegative and vanishes iff each square vanishes |
| AK-37 | `eps=c1+c2 r`, rational `c1,c2`; rational `h2,K`, `K!=0`; `e^2=1+2 eps h2/K^2` | `e^2=(1+2 c1 h2/K^2)+(2 c2 h2/K^2) r`, an element of `Q+Q r` | substitute `eps` and collect rational coefficients |
| AK-38 | `e^2=0`; `e=sqrt(e^2)>=0`; `a=-K/(2 eps)` | `e=0`; `periapse=apoapse=a` | nonnegative root of zero is zero; substitute into AK-26 |
| AK-39 | `a in Q(r)`; `e^2 in Q(r)`; `e=sqrt(e^2)` | `a(1-e)=a-ae` and `a(1+e)=a+ae` lie in `Q(r)(e)`, linear in `e` over `Q(r)` | distribute; closure of a field under `+`,`*` and substitution of `e` |
| AK-40 | `Y.Y>0`; rational `Y.V`; `Rdot=(Y.V)/sqrt(Y.Y)` | `Rdot>=0` iff `Y.V>=0`; `Rdot>0` iff `Y.V>0`; `Rdot=0` iff `Y.V=0` | multiply by the positive `sqrt(Y.Y)` |
| AK-41 | three bodies with positions `x_0,x_1,x_2`; squared gaps `s_ab=abs(x_a-x_b)^2`; far body `k`, inner pair the other two | the multiset `{s_ab: a<b}` is independent of `k`; only the names `r_ij,r_ik,r_jk` permute | the three unordered pairs of `{0,1,2}` are the same for every `k`; relabel |
| AK-42 | rational vectors `a,b` in `Q^3` | `a.a in Q`, `a.b in Q`, `a x b in Q^3` | finite sums and products of rationals |
| AK-43 | rational `n,f`; rational vectors `u,V`; `T=(n/2)u.u+(f/2)V.V` | `T in Q` | AK-42 plus closure of `Q` under `+`,`*` |
| AK-44 | `w=-E=c0+c1 r_ij+c2 r_ik+c3 r_jk`, rational `c_l`; rational `L_in^2`; `n!=0`, `G m_i m_j!=0` | `v_norm=(2L_in^2/(n(G m_i m_j)^2))w-1` lies in `Q+Q r_ij+Q r_ik+Q r_jk`, linear | multiply the linear combination by the rational scalar and subtract `1` |
| AK-45 | `eps<0`, `K>0`, `a=-K/(2 eps)`; `q` as above; `rho_-<=a`, `q(rho_-)=0`, `d<a`, `q(d)<0` | `rho_->d`; conversely `rho_->d` gives `d<a` and `q(d)<0`; likewise `rho_+<D` iff `D>a` and `q(D)<0` | strict monotonicity of `q` on `(-inf,a]` and of `-q` on `[a,inf)`; same argument as AK-27/AK-31 with strict inequalities |

## Coverage of every case of child a5

| Case of `a5` | Covered by | Status of the case |
| --- | --- | --- |
| Section 2: squared gaps, all three pairs | AK-01, AK-41, AK-42 | eligible algebra |
| Section 2: floor tests `r_ab^2>=d^2` | AK-08, AK-10 | eligible order/algebra; `d>0` |
| Section 2: dot products, `h2`, `L_in^2`, `h_out2` | AK-03, AK-04, AK-05, AK-42 | eligible algebra |
| Section 2: total `L` and `abs(L)^2` | AK-06 | algebraic expansion only; the angular-momentum identification is DROPPED (DA-06) |
| Section 2: `T` (kinetic) | AK-43 | algebraic value only; the kinetic-energy identity is DROPPED (DA-06) |
| Section 2: `Rdot^2`, sign of `Rdot` | AK-07, AK-40 | eligible; needs `Y.Y>0` |
| Section 3: `Rdot` in `Q(abs Y)`, sign without radical | AK-07, AK-40 | eligible; `Rdot^2<=c/R` is DROPPED (DA-14) |
| Section 4: `E_in`, `E` field membership | AK-11, AK-12, AK-14 | eligible substitution |
| Section 4: `u=E_in-E`, inner distance drops out | AK-13 | eligible cancellation |
| Section 4: `u_norm` sign and comparison | AK-15 | eligible order algebra |
| Section 4: `star2`, `v_norm` | AK-16, AK-44 | eligible substitution; degree-`<=8` field claim DROPPED (DA-12) |
| Section 4: `u_norm` as a quotient (value) | none | DROPPED (DA-02, DA-12): needs a field inverse decided by a2/a4 |
| Section 5: `eps`, bound-pair sign | AK-19, AK-20 | algebra of `e^2` kept; physical bound-pair reading DROPPED (DA-05) |
| Section 5: `e^2` expansion and `Q(r)` membership | AK-17, AK-18, AK-19, AK-36, AK-37 | eligible algebra |
| Section 5: semi-major axis `a` | AK-22, AK-23, AK-24, AK-35 | eligible quotient; `eps=0` case algebra kept, meaning DROPPED (DA-11) |
| Section 5: discriminant, apsides `a(1±e)` | AK-25, AK-26, AK-38, AK-39 | eligible algebra; the tower *decision* DROPPED (DA-04) |
| Section 6: periapse `>=d`, both directions, `eps<0` | AK-27, AK-28, AK-32, AK-45 | eligible order algebra |
| Section 6: apoapse `<=D`, `eps<0` | AK-31, AK-45 | eligible order algebra |
| Section 6a: `eps>0` periapse test | AK-29 | eligible order algebra (hand statement now split into one step) |
| Section 6a: `eps=0` periapse test | AK-30, AK-35 | eligible linear solve |
| Section 7 flag 1: critical speed `v*` | none | DROPPED (DA-09): named `sorry`, flow limit |
| Section 7 flag 2: `Y=0`, `h2=0`, `eps=0` | AK-21, AK-35 | algebra at those values kept; "no far body/collision/a undefined" DROPPED (DA-11) |
| Section 7 flag 3: `R>=8r` | AK-09 | eligible rational test |
| Section 8: "each scalar is an explicit element ..." | AK-11 to AK-44 | eligible algebraic core; field-degree and completeness parts DROPPED (DA-10, DA-12) |
| Section 8: "decision is a finite sequence of calls to a2 or a4" | none | DROPPED (DA-13): rests on a1/a2/a4 |
| Section 8: all three labellings, 3 dimensions | AK-02, AK-14, AK-41, AK-42 | eligible relabelling algebra; the geometric read statement DROPPED (DA-18) |

No case of `a5` is omitted: every section of the leaf appears either as eligible rows or as a
named dropped piece with its reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| DA-01 | a1 Lemma `sqrt_independence`: distinct squarefree `sqrt(s_i)` are `Q`-independent, and the zero test derived from it | needs field degree and the tower law, cited standard facts; no chemlean field theory; named `sorry` in a1. Cited source, not mechanical |
| DA-02 | a2 `radical_sign` merge, termination and general zero-test completeness (`sum a_i sqrt(x_i)=0` iff merged coefficients vanish) | rests on DA-01 and on the `math.isqrt` read join J2 of a2; named joins, not a chemlean step |
| DA-03 | a3 multiquadratic reduction: `[K:Q]=2^k`, d-form uniqueness, zero and sign over `K`, squarefree-part existence/uniqueness | field theory and unique factorization; a3 itself was not read for a5, so its fit is unchecked (a5 joins table) |
| DA-04 | a4 correctness and termination of the tower sign by induction on the level (`the_decision_is_correct_for_every_tower`, named sorry) | structural induction over a tower type chemlean lacks; named `sorry`. Only per-level rules AK-33, AK-34 are kept |
| DA-05 | Kepler dynamical facts J2: `eps=abs(u)^2/2-K/r` as energy, apsides solve the radial equation, `e` is the Laplace-Runge-Lenz length, `e^2>=0` as a physical norm | cited textbook dynamics, "not looked up"; read join. The algebra of `e^2` is kept (AK-17 to AK-19, AK-36); the physical meanings are not derived |
| DA-06 | J1: centre-frame kinetic energy equals the pair sum `sum m_a m_b abs(v_a-v_b)^2/(2M)`, and `L=n q x u+f Y x V` is the angular momentum about the centre of mass | read join from `what_could_be_kept_map.energy`; not derived. Only the algebraic expansion AK-06 and the definitional value AK-43 are kept |
| DA-07 | J3: the seeded random-rational checks of theorems 1 to 4 | numerical evidence over samples, not all inputs; a sample cannot prove a universal algebraic identity |
| DA-08 | J4: the a1, a2 and a4 sign procedures themselves | read-only joins; their soundness is not shown in a5 |
| DA-09 | critical speed `v*` of note 16 and the test `Rdot=v*`; the named `sorry` `the_critical_speed_is_not_in_the_table` | `v*` is a flow limit and a P2-core object, no closed form, not shown algebraic; external dynamical analysis |
| DA-10 | completeness of the scalar list read by certificates `S, R, M, P` (a5 sections 0 and 8, "Not shown") | read-only join: `S, R, M, P` were not read in full; no program checks the list is complete |
| DA-11 | degenerate interpretations `Y=0` ("no far body"), `h2=0` ("collision orbit"), `eps=0` ("a undefined") | structural/physical meanings, not algebra. The exact algebra at those values is kept (AK-21, AK-35); the labels are not derived |
| DA-12 | field-degree claims: `u_norm, v_norm in F=Q(r_ij,r_ik,r_jk)` of degree `<=8`; tower `Q, Q(r), Q(r)(e)`; multiquadratic membership | field theory over the multiquadratic field, needing DA-01/DA-03. Only explicit linear membership (AK-37, AK-44) and field closure (AK-39) are kept |
| DA-13 | "the decision of any listed test is a finite sequence of calls to a2 or a4"; "periapse `>=d` is a depth-1 test"; "the whole of section 4 is a2-class" | decision procedures rest on DA-02 and DA-04; only the reduction to explicit sign conditions (AK-27 to AK-34) is kept |
| DA-14 | the unresolved-ascent comparison `Rdot^2<=c/R` "covered by a2" | a linear sum of radicals decided by `radical_sign`, i.e. DA-02; not shown here |
| DA-15 | theorem 4's 80-digit `Decimal` check of the periapse equivalence over more than 100 cases | numerical evidence; the hand order proof is the eligible part (AK-27, AK-28) |
| DA-16 | every float, `Decimal`, seeded-random, grid or sample computation in the a5 file and leaf (theorems 1 to 5, `dec`, `sample`) | numerical evidence only; decides nothing |
| DA-17 | the moving-frame discussion: "E in a moving frame differs by `(M/2)abs(V_cm)^2`" and the frame choice | physical/read statement; not an algebraic step of the table |
| DA-18 | geometric read statements: "nothing planar is used", the three choices of `k` "permute the three gaps" as a physical assertion | read, not derived. The algebraic content is kept (AK-02, AK-41); the geometric wording is dropped |
| DA-19 | the table is "closed under sums, products, quotients in a field, one nested root of a proven non-negative element" as a completeness claim | general field-closure and completeness; relies on DA-01, DA-03 and DA-10 |
| DA-20 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition and any integral or trigonometric atom | explicitly ineligible by the round rule; a5 has no integral or trigonometric atom, so no route may import them |
| DA-21 | cited sources: note 16, notes/89, `the_end_state`, `negative_energy_tree`, `b_anypair` (not read); a3 (not read); Besicovitch/Mordell through a1/a2; Basu-Pollack-Roy/Bochnak-Coste-Roy through a4 | cited or unread sources; nothing mechanical here rests on them |

## Boundary

This ledger is a mechanical decomposition, not a proof of `a5`. It does not decide the
certificates, does not show the scalar list is complete, and does not close `a5`, `A`, `B` or
`D`. Every eligible row is a single exact implication, including the `eps>0` and `eps=0`
cases that the leaf itself leaves as hand statements (AK-29, AK-30). Every piece that needs
radical independence or a sign procedure, a field-degree or multiquadratic claim, a cited
source, a read-only join, external analysis, `A06`/`A15`/wave-integral composition, or
numerical evidence is named in DROPPED. No desired conclusion is written as a hypothesis, and
no row is a self-declared strict closure. `--sorries` on `general_theorem.chem.py` is
unchanged by this read-only extraction.

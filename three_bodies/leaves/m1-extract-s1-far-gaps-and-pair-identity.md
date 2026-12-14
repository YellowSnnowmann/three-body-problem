# m1-extract-s1-far-gaps-and-pair-identity: mechanical micro-ledger for child s1-far-gaps-and-pair-identity under parent S1

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s1-far-gaps-and-pair-identity` of parent `S1` (`LEAF_B.md` row `S1`). It is read-only: no
existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean could check as exact algebra, order, substitution,
or quotient/remainder steps. Nothing here closes `S1`, and no row is a self-declared strict
closure.

## The exact remaining claim of the child

`LEAF_B.md`, row `S1` (read): **"An admitted exterior launch: Keep all gaps >= d up to re-entry,
or for the entire final leg. A spin value at one endpoint does not suffice."** The child
[`s1-far-gaps-and-pair-identity`](s1-far-gaps-and-pair-identity.md) is the far-gap and
pair-threshold sub-leaf. Its own closing line is "Nothing for this leaf. No sorry." The only
outside input it names is a bound `r_max` on the inner separation over the interval, which it
explicitly assigns to the node that uses the result, not to this leaf.

The content to split is therefore the leaf's two proved statements:

> (a) **Far gaps.** With `M = m1+m2`, `q = x2-x1`, `Y = x3-(m1 x1+m2 x2)/M`, `r=|q|`, `R=|Y|`,
> and `c <= max(m1,m2)/M < 1`: if `0 <= r <= r_max` and `R >= c r_max + d`, then each far gap
> `|x3-x1|`, `|x3-x2|` is at least `d`.
>
> (b) **Osculating pair threshold.** With the algebraic quantity
> `J = kappa a(1-e^2) - kappa d(2-d/a)`, `p = a(1-e)`, `P = a(1+e)` and `a,kappa>0`,
> `0 <= e < 1`: `J = (kappa/a)(p-d)(P-d) = (kappa/a)((a-d)^2 - a^2 e^2)`, and
> `J >= 0` iff `d <= p` or `d >= P`. Moreover `p >= d => J >= 0`, and `J >= 0` gives `p >= d`
> under `d <= a` or under `d < P`.

The coverage map below shows every case of that claim. Rows are eligible; pieces that fail the
rule are named with reasons in DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no cited source, no read-only join, no external
analysis, no numerical (float) evidence, and no use of `A06`, `A15` or wave-integral
composition. A desired conclusion is never written as a hypothesis. Where a physical reading
(Kepler facts, the vector/component join, the notes' uses) is needed, that reading is DROPPED
and only the pure scalar statement it would justify is kept.

## Notation

`m1,m2 > 0`, `M = m1+m2`. `Y, q` are real 3-vectors with `R = |Y|`, `r = |q|`, `dot = Y.q`;
`x` denotes the cross product. The algebraic threshold uses `a, kappa, d, e` scalars with
`p = a(1-e)`, `P = a(1+e)`, and the **declared** quantity
`J = kappa a(1-e^2) - kappa d(2 - d/a)`. Here `J`, `p`, `P` are definitions, not orbit facts;
the Kepler reading that would make them `|s|^2` and the apsidal radii is DROPPED in DF-01.

## Eligible ledger (SF-01 to SF-22, dependency order)

Every row is one step. `show`/`exact` style computations are exact polynomial, rational or order
steps that the existing leaf program already checks (`uv run chemlean` = ok, 19 theorems,
`--sorries` empty).

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| SF-01 | `m1>0`, `m2>0`; `M=m1+m2`; `q=x2-x1`; `Y=x3-(m1 x1+m2 x2)/M` | `x3-x1 = Y + (m2/M) q` | substitute `Y,M,q`, cancel `m2 x2/M`, collect `x1` |
| SF-02 | `m1>0`, `m2>0`; `M=m1+m2`; `q=x2-x1`; `Y=x3-(m1 x1+m2 x2)/M` | `x3-x2 = Y - (m1/M) q` | substitute `Y,M,q`, cancel `m1 x1/M`, collect `x2` |
| SF-03 | `m1>0`, `m2>0` | `m2/(m1+m2) < 1` | denominator `m1+m2 > m2 > 0`; divide the strict inequality by it |
| SF-04 | `m1>0`, `m2>0` | `m1/(m1+m2) < 1` | denominator `m1+m2 > m1 > 0`; divide the strict inequality by it |
| SF-05 | `Y,q` in `R^3` | `|Y|^2 |q|^2 - (Y.q)^2 = |Y x q|^2` | component expansion and completing squares (Lagrange identity) |
| SF-06 | `Y,q` in `R^3`; `R^2=|Y|^2`, `r^2=|q|^2` | `|rY+Rq|^2 = 2 R r (R r + Y.q)` | expand the squared norm; substitute `R^2`, `r^2`; collect |
| SF-07 | `q'=-q`; `r^2=q.q` | `q'.q'=q.q` and `r'=r` | substitute the sign; each component product has two sign changes |
| SF-08 | `R>=0`, `r>=0`, `lag>=0`, `w>=0`; `(R r)^2 - dot^2 = lag`; `w = 2 R r (R r + dot)` | `dot >= -R r` | if `R r>0` then `w>=0` gives `R r+dot>=0`; if `R r=0` then `lag=-dot^2>=0` forces `dot=0` |
| SF-09 | `c` scalar; `Y,q` in `R^3` | `|Y+cq|^2 = |Y|^2 + 2c(Y.q) + c^2 |q|^2` | expand the squared norm bilinearly; collect `c` |
| SF-10 | `R>=0`, `r>=0`, `c>=0`, `g>=0`, `dot>=-R r`; `g^2=R^2+2c dot+c^2 r^2` | `g >= R - c r` | if `R-c r<=0` trivial; else `g^2-(R-c r)^2=2c(R r+dot)>=0`, both sides nonnegative |
| SF-11 | `r>=0`, `r<=r_max`, `c>=0`, `c<=1`, `R>=r_max+d` | `R - c r >= d` | `c r<=r<=r_max`, so `R-c r>=R-r_max>=d` |
| SF-12 | `r>=0`, `r<=r_max`, `c>=0`, `R>=c r_max+d` | `R - c r >= d` | `c r<=c r_max`, so `R-c r>=R-c r_max>=d` |
| SF-13 | `a>0`; `J=kappa a(1-e^2)-kappa d(2-d/a)` | `J = (kappa/a)((a-d)^2 - a^2 e^2)` | multiply by `a`: `aJ=kappa(a^2-a^2e^2-2ad+d^2)=kappa((a-d)^2-a^2e^2)`; divide by `a>0` |
| SF-14 | `a>0`; `p=a(1-e)`, `P=a(1+e)`; `J` as SF-13 | `J = (kappa/a)(p-d)(P-d)` | `(a-d)^2-a^2e^2=(a-ae-d)(a+ae-d)=(p-d)(P-d)`; apply SF-13 |
| SF-15 | `a>0`; `p=a(1-e)`, `P=a(1+e)`; `J` as SF-13 | `J = kappa (p-d)(2-(p+d)/a)` | `P=2a-p`, so `(p-d)(P-d)=a(p-d)(2-(p+d)/a)`; apply SF-14 |
| SF-16 | `a>0`, `kappa>0`, `e>=0`; `p=a(1-e)`, `P=a(1+e)`, `p<=P`; `J=(kappa/a)(p-d)(P-d)` | `J>=0` iff `(d<=p` or `d>=P)` | `kappa/a>0`; with `p<=P`, trichotomy on `d` makes `(p-d)(P-d)>=0` exactly off `(p,P)` |
| SF-17 | `a>0`, `kappa>0`, `0<=e<1`, `d>0`; `p=a(1-e)`, `P=a(1+e)`, `p>=d` | `J>=0` | `p>=d` and `P-p=2ae>=0` give `P-d>=0`; `J=(kappa/a)(p-d)(P-d)` with `kappa/a>0` |
| SF-18 | `a>0`, `kappa>0`, `e>=0`, `d>0`, `d<=a`; `p=a(1-e)`, `P=a(1+e)`, `J>=0` | `p>=d` | if `e=0` then `p=a>=d`; if `e>0` then `P-d=a(1+e)-d>=ae>0`, so `(kappa/a)(P-d)>0` forces `p-d>=0` |
| SF-19 | `a>0`, `kappa>0`, `e>=0`, `d>0`, `d<P`; `p=a(1-e)`, `P=a(1+e)`, `J>=0` | `p>=d` | `P-d>0` and `J=(kappa/a)(p-d)(P-d)>=0` with `kappa/a>0` force `p-d>=0` |
| SF-20 | `a>0`, `kappa>0`, `0<=e<1`, `d>0`, `delta>=0`; `p=a(1-e)`, `P=a(1+e)`, `p>=d-delta` | `J >= -2 kappa delta` | if `p>=d`, `J>=0>=-2kd`; else `-delta<=p-d<0` and `0<P-d<2a`, so `J>=(kappa/a)(-delta)(P-d)>-2k delta` |
| SF-21 | `a=1`, `e=1/2`, `d=3/2`; `p=a(1-e)`, `P=a(1+e)` | `J=0`, `p<d`, `P=d<=2a` | exact rational substitution: `J=3/4-(3/2)(1/2)=0`, `p=1/2<3/2` |
| SF-22 | `a=1`, `e=1/2`, `d=7/4`; `p=a(1-e)`, `P=a(1+e)` | `J=5/16>0`, `p<d`, `d<2a` | exact rational substitution: `J=3/4-(7/4)(1/4)=5/16`, `p=1/2<7/4<2` |

Rows SF-16 to SF-20 use the declared form `J=(kappa/a)(p-d)(P-d)` from SF-14 as an antecedent,
never as a hidden conclusion. The threshold rows prove the scalar relation between `J`, `p`, `P`
only.

## Coverage of every case of the child's claim

| Case of the claim | Covered by | Status of the case |
| --- | --- | --- |
| (a) gap to body one, `x3-x1` | SF-01, SF-03, SF-05..SF-12 | component algebra and scalar order complete; assembling `|x3-x1|>=d` needs the join DF-02/DF-03 |
| (a) gap to body two, `x3-x2` | SF-02, SF-04, SF-07, SF-05..SF-12 | same; the sign flip uses SF-07 |
| (a) `c<=max(m1,m2)/M<1` | SF-03, SF-04 | both coefficients `<1`; the common bound `c` is the read DF-04 |
| (a) radius `R>=r_max+d` | SF-11 | scalar order only; `r<=r_max` is the input DF-05 |
| (a) sharp radius `R>=c r_max+d` | SF-12 | scalar order only; `r<=r_max` is the input DF-05 |
| (b) factorisation of `J`, squared form | SF-13 | exact algebra |
| (b) factorisation of `J`, apsidal margins | SF-14 | exact algebra |
| (b) linear form in `a` | SF-15 | exact algebra |
| (b) sign criterion `J>=0` iff `d` off `[p,P]` | SF-16 | exact order, `p<=P` from `e>=0` |
| (b) necessary direction `p>=d => J>=0` | SF-17 | exact order, no condition of `d` against `a` |
| (b) sufficient direction, `d<=a` | SF-18 | exact order; `e=0` and `e>0` split |
| (b) sharper sufficient direction, `d<P` | SF-19 | exact order |
| (b) near-miss bound (note-89 step, de-attributed) | SF-20 | exact order; `0<P-d<2a` from `e<1`, `d>0` |
| (b) false branch `P<=d<=2a`, `e=1/2` endpoint | SF-21 | exact rational counterexample, refutes the `d<=2a` form |
| (b) false branch `P<d<2a`, `e=1/2` interior | SF-22 | exact rational counterexample, refutes the `d<=2a` form |
| (b) `e=0` degenerate case | SF-18 (`e=0` branch), SF-16 | `p=P=a`; `J=kappa(a-d)^2/a>=0`; criterion holds |

No case of the child's claim is omitted: each case either has eligible rows above or its
non-mechanical part appears in DROPPED with a reason.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| DF-01 | Kepler facts for the negative-energy osculating ellipse: `|s|^2 = kappa a(1-e^2)`, `0<=e<1`, `min r = p = a(1-e)` over one orbit, `kappa=G(m1+m2)` | cited textbook dynamics ("Textbook, not looked up", leaf join list). A cited mathematical source, not read or derived here. Only the declared algebraic `J,p,P` stay (SF-13..SF-20); the readings `J=|s|^2-...` and `p=r_min` are dropped |
| DF-02 | "vectors are written by three components; that these are the vectors `q,Y` of the lemma is read", i.e. identifying `|Y+cq|` with the physical gap `|x3-x1|` | unproved read-only join in the leaf header. The scalar/component algebra is kept (SF-01, SF-02, SF-09); the identification is dropped |
| DF-03 | insertion of `lagrange_identity` and `scaled_sum_square` into `cauchy_schwarz_lower` as `lag=|Y x q|^2`, `w=|rY+Rq|^2` | the leaf states this substitution is "read", not checked. SF-08 keeps only the scalar implication from the named nonnegative `lag,w` |
| DF-04 | `max(m1,m2)/M` bounds both `m1/M` and `m2/M` | read join (leaf join list). SF-03/SF-04 keep only each individual coefficient `<1`; defining the common `c=max(m1,m2)/M` and using it for both gaps is dropped |
| DF-05 | the bound `r_max` on the inner separation `r` over the interval | a structural input; the leaf's Scope says the bound is an input and "supplying it belongs to the node that uses (a)". Not proved here |
| DF-06 | Note 87 section 5 reading: `a0=1`, `d<=.95`, `a` varies by `O(S^-3)`, hence `d<a` | external reading of a cited note. The algebra it invokes (SF-18) is kept; the note and its range data are dropped |
| DF-07 | Note 89 section 5 reading, the perturbed form `p>=d-delta => J>=-2 kappa delta` with `delta=2512 gamma a^4/R^3`, and the later `d<=a/2` line | external reading of a cited note and a perturbation context. Only the pure inequality is kept, de-attributed (SF-20) |
| DF-08 | the corrected criterion as a statement about the orbit: "`r_min>=d` iff `J>=0` and `d<=a`" and "`r_min>=d` iff `J>=0` and `d<a(1+e)`" | rests on DF-01 (`r_min=p`). Only the algebraic relation between `p` and `J` is kept (SF-17..SF-19, SF-16) |
| DF-09 | "the direction `r_min>=d => J>=0` is true for every `d>0`, with no condition against `a`" as an orbit statement | same Kepler reading as DF-08/DF-01. The scalar implication is kept (SF-17) |
| DF-10 | "nothing here is claimed for the perturbed flow", osculating-ellipse scope, and the node assignment for `r_max` | scope/structural statements, not implications; they define what the leaf does not prove |
| DF-11 | "the notes use only the safe direction" (the whole "Use in notes 87 and 89" audit) | external analysis: a reading of notes 87 and 89; the algebra behind it is checked separately (SF-18, SF-20) |
| DF-12 | the statement `P<=d<=2a` branch "is not empty when `e>0`" as a general existence claim over reals, and the `d<=2a` form of part (b) as a live claim | the general existential is an order remark not needed for the corrected claim; the `d<=2a` form is refuted by exact witnesses SF-21/SF-22 and is not an obligation of the corrected statement |
| DF-13 | the scratch-file prover refusal of the false `d<=2a` variant, and any float or tool run | tool output / numerical evidence; decides nothing. The counterexamples SF-21/SF-22 are exact rationals, not float evidence |
| DF-14 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition | explicitly ineligible by the round rule. The child has no integral or trigonometric atom; no route here imports them |
| DF-15 | cited sources `notes/87-b-grazing.md`, `notes/89-b-binary-clock.md`, `three_bodies/b_binary_clock.chem.py`, `fact_what_is_left.chem.py` | cited/read sources; nothing in this ledger rests on them. The leaf says no outside source was consulted, and these are the in-repo notes it reads |

## Boundary

This ledger is a mechanical decomposition, not a proof of `S1`. It does not prove that any gap
stays at least `d` along a flow, does not supply `r_max`, and does not close the far-gap or the
pair-identity claim as statements about orbits: those attach the scalar rows to `q`, `Y` and to
the osculating ellipse through the read joins DF-01, DF-02, DF-03 and the Kepler reading. Every
eligible row is a single exact implication checked by existing chemlean patterns; every piece
that needs a cited source, a read-only join, a structural input, external analysis, float
evidence, or `A06`/`A15`/wave-integral composition is named in DROPPED. `--sorries` on
`general_theorem.chem.py` is unchanged: the sole parent `sorry` remains `what_is_left_is_open`.

# m1-extract-r7-soft-exclusion-impossible: mechanical micro-ledger for child r7 under R

This is the Extract step of the mechanical micro-ledger round for child
`r7-soft-exclusion-impossible` under parent `R` of [`LEAF_B.md`](../../LEAF_B.md). It is
read-only: no existing leaf, program or ledger is edited, and no proof program is written.
It extracts only elementary obligations that current chemlean could check as exact algebra,
order, substitution, or finite Boolean/set-builder steps. Nothing here closes `r7` or `R`,
and no row is a self-declared strict closure.

## Read basis, and what is directly linked

- [`r7-soft-exclusion-impossible.md`](r7-soft-exclusion-impossible.md) and
  [`r7-soft-exclusion-impossible.chem.py`](r7-soft-exclusion-impossible.chem.py): read in
  full. The program has three named `sorry`s (countable-null, parabolic-escape existence,
  parabolic-escape nullness); it checks only the integer dimension count and one exact toy.
- [`LEAF_B.md`](../../LEAF_B.md) row `R` (line 109): read. `R` asks to exclude a final
  outward leg with no return; `r7` is the R child that rules out a measure-only route to it.
- [`r3-grid-approximation.md`](r3-grid-approximation.md) header: read. It is the arithmetic
  route the `r7` conclusion points to; nothing in `r7` depends on it.
- `three_bodies/notes/143-b-infinite-matches.md` header and section 1: read. It builds an
  orbit with arbitrarily high returns (kind O), **not** a parabolic escape; it does not give
  the set `Z`. The `r7` statement already records this mismatch and drops note 143.
- [`m1-extract-r.md`](m1-extract-r.md): read for the house ledger conventions and ID style.

Every blocker of `r7` is named inside its own two files. No further dependency ledger is
needed: the cited existence, stability and nullness facts (Chazy, McGehee, Marchal-Saari)
are marked "not read" there, and the arithmetic route (`r3` to `r4`) is outside `r7`.

`r7` reuses joins by reading J1 (that "a measure argument" uses `Z` only through its
Lebesgue measure class), J2 (the planar dimension reduction by centre of mass, `E`, `L`,
rotation), and J3 (node `R`'s parabolic form). Those joins are not checked by any program;
the eligible rows below take only their integer/arithmetic consequences.

## The exact remaining claim of child r7

The leaf is `proved-conditional, with the statement corrected`. Its operative claim is the
impossibility result of section 2, with the corrections of section 1:

> Let `Q_data` be the set of rational starts (countable), and let `Z` be the node-`R`
> parabolic-escape set. Then (Lemma 1) a countable set is Lebesgue-null; (Lemma 2) if `Z`
> is null then `Z ∪ C` and `Z \ C` are null for every countable `C`; and (Theorem) no proof
> that uses about `Z` only that it is null (or lies in any class closed under countable
> change) can establish `Z ∩ Q_data = ∅`. Consequently Marchal-Saari nullness, Chazy
> classification, dimension or Baire-category arguments cannot close `R`; the route to `R`
> must use arithmetic (notes `r3` to `r4`).

Alongside it the leaf states, as corrected or conditional material: the Fubini-slice
correction (a null set's slice on a fixed shell need not be null); the distinction between
rational data and rational `(E,L)`; the integer dimension count `12, 8, 6, 5`; and the
cited, unread hypotheses `H-exist`, `H-stable`, `H-null`. Part (b) and section 5 are lists
of things not claimed or still open.

The mechanical content of that claim is small: a finite geometric-series identity, exact
arithmetic on the dimension counts, the algebra that writes `E` as rational plus rational
multiples of the pairwise square roots, and finite Boolean/set-builder identities. The
measure-theoretic and metamathematical bodies of Lemmas 1 and 2 and of the Theorem are
outside this round's rule and are dropped below.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar, integer, or geometric hypotheses and whose one step is finite algebra,
order, substitution, or a finite Boolean/set-builder identity, with no measure theory, no
field theory, no cited source, no read-only join, no external analysis and no numerical
evidence. Weakening a conclusion, widening a bound, or assuming the desired conclusion as a
hypothesis is not done. The central impossibility theorem is not restated as a hypothesis:
its uniformity premise is metamathematical and is dropped.

## Eligible ledger (R7-E01 to R7-E19, dependency order)

Legend: `Q` rationals; `r_ij = sqrt(q_ij)` with `q_ij = |x_i − x_j|^2`. Every row is one
step. `show`/`exact` means the step is an exact polynomial, rational, integer or
Boolean/set-builder identity; no row needs a new proof rule.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| R7-E01 | three bodies; planar motion; each body has 2 position coordinates | position coordinate count `= 3·2 = 6` | multiply `3` by `2` |
| R7-E02 | three bodies; planar motion; each body has 2 velocity coordinates | velocity coordinate count `= 3·2 = 6` | multiply `3` by `2` |
| R7-E03 | position count `6`; velocity count `6`; phase space = positions + velocities | phase-space coordinate count `= 6+6 = 12` | add the two counts |
| R7-E04 | centre of mass has 2 position and 2 momentum coordinates | centre-of-mass coordinate count `= 2+2 = 4` | add the two counts |
| R7-E05 | phase count `12`; centre-of-mass count `4`; reduced = phase minus centre of mass | reduced coordinate count `= 12−4 = 8` | subtract `4` from `12` |
| R7-E06 | reduced count `8`; fixing `E` and `L` imposes two independent scalar conditions | shell coordinate count `= 8−2 = 6` | subtract the two conditions from `8` |
| R7-E07 | shell count `6`; quotienting by the one-parameter rotation group imposes one condition | shell-mod-rotation count `= 6−1 = 5` | subtract one |
| R7-E08 | `q∈Q`, `q>0`, `r∈R`, `r>0`, `r^2=q` | `1/r = r/q` | multiply numerator and denominator of `1/r` by `r`; substitute `r·r=q` |
| R7-E09 | `m_i,m_j,G∈Q`; `x_i,x_j∈Q^2`; `q_ij=|x_i−x_j|^2∈Q`, `q_ij>0`; `r_ij>0`, `r_ij^2=q_ij`; `c_ij=G m_i m_j/q_ij` | `G m_i m_j/r_ij = c_ij r_ij`, with `c_ij∈Q` | substitute R7-E08 (`1/r_ij=r_ij/q_ij`); collect the rational scalar; `Q` is closed under multiplication and division by `q_ij≠0` |
| R7-E10 | `m_i,G∈Q`; rational positions `x_i` and velocities `v_i`, pairwise distinct (`q_ij>0`); `T=(1/2)Σ_i m_i|v_i|^2`; `E=T−Σ_{i<j}G m_i m_j/r_ij`; `c_ij=G m_i m_j/q_ij` | `T∈Q` and `E=E_rat + c_12 r_12 + c_13 r_13 + c_23 r_23` with `E_rat=T∈Q`, `c_ij∈Q` (so `E∈Q+Q r_12+Q r_13+Q r_23`) | each `|v_i|^2` is a finite sum of rational squares, so `T∈Q`; substitute R7-E09 for each of the three potential terms and collect rational coefficients |
| R7-E11 | `S_1 := 2^{−1}` | `S_1 = 1−2^{−1} = 1/2` | evaluate both sides as the same rational |
| R7-E12 | integer `N≥1`; `S_{N+1}=S_N+2^{−(N+1)}`; `S_N=1−2^{−N}` | `S_{N+1}=1−2^{−(N+1)}` | substitute `S_N`; use `2^{−N}−2^{−(N+1)}=2^{−(N+1)}` (from `2·2^{−(N+1)}=2^{−N}`) |
| R7-E13 | `eps∈Q`, `eps>0`; integer `N≥1`; `S_N=Σ_{n=1}^N eps·2^{−n}`; `S_N=eps(1−2^{−N})` | `0 < S_N < eps` | multiply the R7-E11/R7-E12 identity by `eps>0`; use `0<2^{−N}<1`, hence `0<1−2^{−N}<1` |
| R7-E14 | `a∈R`; `S_a={(x,y): x=a}`; slice at `x=a` is `S_a∩({a}×R)` | `S_a∩({a}×R)={a}×R`; elementwise, `p` is in the slice iff `p=(a,y)` for some `y∈R` | set-builder: both sides equal `{(a,y): y∈R}` |
| R7-E15 | sets `Z,Q`; point `p` | `p∈(Z∪Q)∩Q ⇔ p∈Q` | finite Boolean truth table: `((z∨q)∧q) ↔ q` |
| R7-E16 | sets `Z,Q`; point `p` | `p∈(Z∪Q)\Q ⇔ (p∈Z ∧ p∉Q)` | finite Boolean truth table: `((z∨q)∧¬q) ↔ (z∧¬q)` |
| R7-E17 | sets `Z,Q`; `Q≠∅` | `(Z∪Q)∩Q ≠ ∅` | existential instantiation: choose `p∈Q`; R7-E15 gives `p∈(Z∪Q)∩Q` |
| R7-E18 | propositions `P,B`; `P⇒B`; `¬B` | `¬P` | four-row truth table of modus tollens |
| R7-E19 | `a=1/2`; `S_{1/2}={(x,y): x=1/2}` | `(1/2,0)∈S_{1/2}`, and `(1/2,0)` has rational coordinates | substitute `x=1/2`, `y=0` |

## Coverage of every case of child r7

| Case of the `r7` claim | Covered by | Status of the case |
| --- | --- | --- |
| Lemma 1: a countable set is null | R7-E11 to R7-E13 (finite geometric-sum core only) | the ball cover, union bound, and countable/limit passage are measure theory: DROP D3 |
| Lemma 2: subsets and countable unions of null sets are null | none (set identities R7-E15/R7-E16 only) | measure monotonicity and countable subadditivity: DROP D4 |
| Lemma 2: `Z∪C` and `Z\C` are null | R7-E15, R7-E16 (the set-algebra part) | the nullness itself follows from Lemma 2: DROP D4 |
| `Q_data` is countable | none | enumeration of `Q^k`: DROP D1 |
| `Q_data` is nonempty (rational starts exist) | none | existence/reading of an admissible rational start: DROP D2 |
| Theorem: no measure-only exclusion of `Q_data` | R7-E15 to R7-E18 (Boolean kernel only) | the uniformity premise over proofs is metamathematical: DROP D5 |
| Corollary: Marchal-Saari / Chazy / dimension cannot close `R` | none | consequence of D5 plus cited theorems: DROP D6 |
| Fubini correction: fixed `(E,L)` shell need not be null | R7-E14, R7-E19 (exact slice identities) | planar nullness, Fubini, and slice-measure statements: DROP D7 |
| Rational data versus rational `(E,L)` | R7-E08 to R7-E10 (`E` as rational plus radical terms) | "E is usually irrational" / shell meets no rational starts: DROP D8 |
| Existence of `Z` is not from note 143 | none | source mismatch; note 143 gives kind O: DROP D12 |
| Part (a) dimension count `12,8,6,5` | R7-E01 to R7-E07 (integer arithmetic) | the reduction by centre of mass, `E`, `L`, rotation is J2: DROP D14 |
| Part (a) `H-exist` | none | cited Chazy/McGehee: DROP D9 |
| Part (a) `H-stable` | none | cited McGehee blow-up; stable-manifold theory: DROP D10 |
| Part (a) `H-null` | none | cited Marchal-Saari: DROP D11 |
| Second form: immersed-hyperplane class does not decide membership | R7-E19 (rational point on `x=1/2`) | `{x=sqrt2}` has no rational point: number theory: DROP D13 |
| Part (b) non-claims and section 5 open sublemmas | none | open statements / negations, no implication: DROP D15 |

No case of `r7` is omitted. The eligible rows are the mechanical part of each case that
survives the rule; every other part appears in DROPPED with its reason. The central
impossibility is not proved by these rows; it is a hand/meta argument whose measure and
uniformity inputs are ineligible.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | `Q_data` is countable | countability of `Q^k` needs a pairing/enumeration and induction over the product; standard set theory, external to chemlean's scalar language |
| D2 | `Q_data` is nonempty ("rational starts exist") | asserts an admissible rational start (rational positions/velocities, pairwise distinct, hit distance); a structural/read fact, not a finite algebraic implication |
| D3 | Lemma 1 in full: cover `c_n` by a ball of measure `eps/2^n`, sum to `<= eps` over countably many `n` | needs ball-measure geometry, finite-union subadditivity of Lebesgue measure, and the countable/limit (sup) passage; external measure theory. Only the finite scalar sums R7-E11 to R7-E13 survive |
| D4 | Lemma 2 in full: subsets of null sets are null; countable unions of null sets are null | monotonicity and countable subadditivity of Lebesgue outer measure; external measure theory |
| D5 | Theorem "no measure-only exclusion": a proof using only nullness would also prove the false `Z'∩Q_data=∅` for `Z'=Z∪Q_data` | quantified over all proofs and methods; requires the metamathematical uniformity premise that the same proof applies unchanged to `Z'`. Assuming that premise would disguise the desired conclusion. Only the Boolean/set kernel R7-E15 to R7-E18 is eligible |
| D6 | Corollary: Marchal-Saari / Chazy classification / dimension / Baire cannot close `R` | follows from D5 plus the cited nullness theorem; cited source and meta argument |
| D7 | Fubini correction: a null `Z_all` has a null slice on a fixed shell; the toy `{x=1/2}` is null in the plane yet its slice is the whole line | planar nullness of a line, Fubini's theorem, and "a slice has full measure in itself" are measure theory. The exact slice set identity is kept (R7-E14, R7-E19); the measure claims are not |
| D8 | "Rational data and rational `(E,L)` are different": `E` is usually irrational, so a rational shell may contain few or no rational starts | needs algebraic degree/irrationality arguments (field theory) and is heuristic. Only the exact expression `E=E_rat+Σ c_ij r_ij` is kept (R7-E08 to R7-E10) |
| D9 | `H-exist`: `Z(e,l)` is nonempty on each shell `e<0` | cited Chazy 1922 / McGehee 1974, not read; named `sorry` `parabolic_escape_exists_on_shell`; perturbative existence needs a stable-manifold theorem |
| D10 | `H-stable`: `Z(e,l)` is a union of stable sets of non-hyperbolic equilibria at infinity, each an immersed submanifold of codimension at least 1 | cited McGehee-style blow-up, not read; external dynamical analysis and submanifold theory; the countable-union codimension claim is open |
| D11 | `H-null`: `Z_all` is null in the reduced phase space | cited Marchal-Saari 1976, not read; named `sorry` `parabolic_escape_is_null_in_phase_space` |
| D12 | Note 143 as a source of `Z` | the note constructs arbitrarily high returns (kind O), not a zero-speed parabolic escape; it does not give `Z`. Read header only; the task's citation is a source mismatch |
| D13 | Second form: the class of immersed hyperplanes does not decide rational membership; the line `{x=sqrt2}` contains no rational point | submanifold theory plus irrationality of `sqrt2` (prime-factorization number theory); external. The rational half `{x=1/2}` is R7-E19 |
| D14 | The dimension reduction `12→8→6→5` by centre of mass, fixed `E` and `L`, and rotation | a geometric/dynamical reading (J2); the standard reduction is not arithmetic. R7-E01 to R7-E07 do only the integer arithmetic given explicit count hypotheses |
| D15 | Part (b) non-claims and section 5 remaining sublemmas: `Z` contains / does not contain a rational start, `Q_data` dense in `Z`, any `H`-hypothesis holds, `R` true or false, positive-measure/generic claims | these are open statements or explicit non-claims; no implication is asserted, so there is no one-step obligation to extract |
| D16 | Any step needing `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, an integral or trigonometric atom, or numerical/float evidence | ineligible by the round rule. `r7` has no integral or trigonometric atom; no route here may import them |
| D17 | Read-only joins J1 to J3 of `r7`, and all cited sources (Chazy 1922, McGehee 1974, Marchal-Saari 1976) | unproved read-only joins and cited mathematical sources; ineligible by the rule |

## Boundary

This ledger is a mechanical decomposition, not a proof of `r7` or `R`. It does not prove the
impossibility theorem, does not decide `Z ∩ Q_data`, and does not close either node. Every
eligible row is a single exact implication. Everything that needs measure theory, set
cardinality, field theory, a cited source, a read-only join, external analysis,
`A06`/`A15`/wave-integral composition, or numerical evidence is named in DROPPED. `r7` stays
non-strict and `R` stays OPEN; no `strict_closed` is asserted.

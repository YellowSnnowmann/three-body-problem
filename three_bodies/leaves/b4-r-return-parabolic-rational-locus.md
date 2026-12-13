# b4-r-return-parabolic-rational-locus

Serves nodes **R** and **M0** of `LEAF_B.md`, and the **P2** endpoint (residual IDs
`r-return-r9`, `r-return-r24`; interface to `CORE-c3-p2.md`). Kind: new mathematics.
Files: this note and
[`b4-r-return-parabolic-rational-locus.chem.py`](b4-r-return-parabolic-rational-locus.chem.py).

**Status: reduced.** The exact algebra of the decoupled separatrix is proved and checked
(sections 2, 4.1, 5). The three dynamical interface conditions H-exist, H-stable, H-null are
stated precisely with their exact shell consequence, and **none is proved here** because their
sources (Chazy 1922, McGehee 1974, Marchal-Saari 1976) were **not read** (section 1). The
arithmetic decision the lemma asks for is carried to an exact open statement (section 4.3) and is
**not settled**. No rational start is exhibited on the true separatrix and none is excluded. No
timeout and no measure argument is used as proof. `strict_closed` is **false**.

The conclusion the task demands is *either* RETURN/global boundedness *or* an explicit exact
rational parabolic witness. This file delivers **neither** unconditionally: it proves the exact
rational witness for the **decoupled** model only (section 4.1), shows why that witness does not
transfer (section 4.2), and leaves the coupled decision open (section 4.3). That is a reduction,
not closure.

## 0. What is asked

Setting of `general_theorem.chem.py` (read). Positive rational masses, `G = 1`, `E < 0`, NOHIT
on the whole future, any choice of far body. A start has **kind P** when one body leaves with
`R -> infinity`, `R' -> 0`, and the other two stay a bound pair that never hits (Chazy's
parabolic-elliptic final motion). Node **R** is the complementary "last outward leg with no
return"; node **M0** is "no more distant excursions". The parabolic stable locus is the global
set `W^s` of this final motion; on a section `R = S` it meets the compact family of note 16 in
`Sigma = {Delta = 0} = {v = v*(d; S)}` (`CORE-c3-p2.md` section 1, read).

The lemma has five obligations.

1. **H-exist** with exact parameter ranges (section 3.1).
2. **H-stable**: `W^s` is a countable union of immersed pieces of codimension at least one on
   every fixed shell (section 3.2).
3. **H-null** with its **correct shell consequence** (section 3.3).
4. Defining equations of the parabolic stable locus, and the arithmetic decision of its
   intersection with rational starts (section 4).
5. Apply the same decision to the circular P2 boundary `Sigma = {Delta = 0}`: prove no rational
   point departs at zero speed, **or** exhibit an exact rational P2 witness and route it to P
   (section 5).

## 1. Sources, read status, joins

I had no network access in this pass. The three dynamical sources the lemma names are **not in
this repository**, so I **did not read** them.

| Source | Read status |
| --- | --- |
| Chazy 1922, final motions | **not read.** Named only; H-exist and the classification are cited from it, not proved. |
| McGehee 1974, triple collision / blown-up coordinates | **not read.** Cited for H-stable (normal-hyperbolic structure at infinity). |
| Marchal-Saari 1976, escape and parabolic sets | **not read.** Cited for H-null. |
| `LEAF_B.md` (nodes R, M0, P2), `CONTINUE.md` | read |
| `CORE-c3-p2.md` (all) | read |
| `r7-soft-exclusion-impossible.md` (all) | read. The correction to the shell consequence (section 3.3) is its section 1, item 1. |
| `r2-hypotheses-at-later-crossings.md` (all) | read. The tail limits (T4) cited in section 3.1 are its section 2, from note 41. |
| `p2-equality-is-stable-manifold.md` (all) | read. Prop. D (`v*^2 = 2K/S - abs(b)^2/S^2 + O(S^-3)`) is its section 7. |
| `b4-r-return-tail-calculus.md` (all) | read. Its (T1)-(T6) are the calculus inputs. |
| note 16 (H16), notes 41, 132, 178, 179 | **not read.** Named as where the classical statements live; nothing here rests on them. |

Joins made by reading (no program checks them): **J1** the three cited interface facts of section
3; **J2** the coupling defect of section 4.2 (the O(R^-4) tidal term is not identically zero);
**J3** the identification of the true separatrix with the graph `v = v*(d;S)` of p2 (which is
itself conditional on H16 and J5-J9 there). Nothing else is joined by reading. The program's
`show`/`must` checks are exact rational arithmetic; the numeric probe in section 6 is evidence
only.

## 2. The decoupled separatrix (proved)

The lemma's "radial-circular first-leg alternative" is cleanest on the model in which the outer
body moves in a **fixed** Kepler field of mass `K = m1 + m2`: this is the leading order of the
true equations (section 4.2), and it is exactly the model in which the arithmetic can be done.

Write the outer Jacobi data `Y`, `V`, `R = |Y|`, and the outer energy

    eps = |V|^2 / 2 - K / R.

**Proposition 2.1 (parabolic identity).** For `R > 0`: `eps = 0` iff `R |V|^2 = 2K`.
*Proof.* `eps = (R |V|^2 - 2K) / (2R)`, and `R > 0`. ∎ (program: `parabolic_energy_identity`,
both directions).

**Proposition 2.2 (the orbit is a clock).** On `R |V|^2 = 2K` with `K > 0`, a radial launch has
`|V| = sqrt(2K/R) > 0`; with `R' > 0` the radius is strictly increasing onto `[R(0), infinity)`
and `|V| -> 0`. So the identity is exactly a zero-speed departure. *Proof.* Squaring and the
sign of the positive root; the rest is the definition of a radial orbit. ∎ (program:
`radial_parabolic_is_a_clock` checks the identity `R |V|^2 = 2K` and `|V|^2 > 0`.)

At a section `R = S` the separatrix degenerates to the point `v*(S) = sqrt(2K/S)`, the leading
order of p2's `Prop. D`.

## 3. The three interface conditions

This section states H-exist, H-stable, H-null precisely and says what each supplies to R. **None
is proved here** (J1). They are the interface the lemma asked me to establish from the sources;
since I could not read the sources, they stand as the named `sorry`s `h_exist`, `h_stable`,
`h_null`.

### 3.1 H-exist, with the parameter ranges

Fix rational masses `m1, m2, m3 > 0`. Let `Sh(e,l)` be the reduced level set `{E = e < 0, L = l}`
of the planar problem. Let `Z(e,l)` be the starts on `Sh(e,l)` with NOHIT, one body leaving with
speed tending to 0, and the other two a bound pair.

**H-exist (cited: Chazy 1922; McGehee 1974 — not read).** For every fixed mass triple, every
`e < 0`, and every `l` in the interval the outer orbit can carry, `Z(e,l)` is nonempty. The
parameter range is `l >= l_min`, where the inner binary must be able to carry the energy `e`
(a bound binary) while the outer parabolic orbit carries the rest. `r7` section 1, item 1 is the
warning: existence is **not** supplied by note 143 (which builds kind-O orbits). It is the cited
stable-manifold theorem at infinity.

What it supplies: R and M0 are non-vacuous — there are orbits with the final motion, so R's
"return or global bound" is a real alternative and not an empty one. It does **not** supply the
return or the bound.

### 3.2 H-stable, with the codimension count

**H-stable (cited: McGehee-style blow-up — not read).** On every fixed shell `Sh(e,l)`, `Z(e,l)`
is a **countable union of immersed `C^1` pieces, each of codimension at least one**. The single
condition is the vanishing of the outer relative energy (`eps -> 0`, one scalar equation), so each
piece is codimension `>= 1`; the pieces are the stable sets of the non-hyperbolic equilibria at
infinity, of which there is a continuum, so a countable covering is needed to conclude anything
measure-theoretic.

The codimension count on the shell (r7 section 3, its join J2; program: `codimension_counts`):
planar reduced phase space `12 - 4 = 8`; the shell `{E, L}` cuts two more to `6`; the rotation
cuts one to `5`; the parabolic set is codimension `>= 1`, so `dim Z(e,l) <= 4`.

**The arithmetically relevant point (r7 section 2, its Theorem):** codimension, dimension, or
null-ness **cannot** exclude rational starts, because rational starts are themselves countable
and null. So H-stable is a structural fact, not the decision. What decides membership is the
**arithmetic** of the defining equation (section 4).

### 3.3 H-null, with the correct shell consequence

**H-null (cited: Marchal-Saari 1976 — not read).** `Z_all`, the set of all parabolic-escape
starts in the reduced phase space, is Lebesgue-null there.

**The correction (r7 section 1, item 1).** H-null alone gives only: `Z(e,l)` is null on `Sh(e,l)`
for **almost every** `(e,l)` (Fubini). It is **not** null on a **given** shell. The correct
consequence on a fixed shell needs the **countable** form of H-stable: `Z(e,l)` a countable union
of codimension-`>= 1` immersed pieces, whose union is null. This is the sense in which 3.2 and
3.3 must be taken together; H-null by itself is not enough. (Program: the statement is recorded as
`sorry h_null`; the Fubini caveat is prose, no measure is computed.)

## 4. Defining equations and the arithmetic decision

### 4.1 The decoupled model: an exact rational witness (proved)

**Theorem 4.1.** In the decoupled model of section 2, the separatrix at section `R = S > 0` is
`v*(S)^2 = 2K/S`, and an explicit family of **exact rational** section states lies on it:
for any rational `q > 0` and rational `S > 0` with `2 K S = q^2`, the speed `v = q/S` is rational
and satisfies `v^2 = 2K/S`.

*Proof.* `(q/S)^2 = q^2/S^2 = (2KS)/S^2 = 2K/S`. ∎ (program: `rational_locus_parametrisation`,
`explicit_rational_witness`.)

**Explicit witness.** Masses `m1 = m2 = 1`, so `K = 2`. Section `S = 4`, speed `v* = 1`. The
section state `Y = (4, 0)`, `V = (1, 0)` is rational, `|Y| = 4`, `|V| = 1`, and
`eps = 1/2 - 2/4 = 0` **exactly**. (Program: `explicit_rational_witness`; all in exact
fractions.) So in the decoupled model **rational parabolic starts exist** and form an explicit
Zariski-dense family indexed by the rational-square condition `2 K S in Q^2`.

**Why this matters for R.** It answers the *structural* half of the lemma: the arithmetic
obstruction is **not** in the outer Kepler problem. There the separatrix is an algebraic
(here, cubical) hypersurface with plenty of rational points, and no Liouville/height argument
applies to it. Any exclusion of rational parabolic starts must come from the coupling.

### 4.2 The coupling defect (J2, hand)

The true outer equation is not Kepler. From `b4-r-return-tail-calculus` (T1),

    Y'' = -K Y / R^3 + W,     |W| <= C_W / R^4,   C_W = 48 K a^2,

and `W` is the tidal term, **not identically zero** on the family (it vanishes only in the
degenerate case `a = 0`, i.e. the inner pair collapsed, forbidden by NOHIT). Consequently the
true separatrix is not `R |V|^2 = 2K` but the graph `v = v*(d; S)` of
`p2-equality-is-stable-manifold`, whose expansion is

    v*(d; S)^2 = 2K/S - |b|^2/S^2 + O(S^-3)          (p2, Prop. D),

and whose half-power coefficient at order `S^-2` is `d_4` (`c3-p2` s1-l1),
`d_4 = 9/16` for the circular 1:3 binary (`= (3/4)^2`), `d_5 = 0`. (Program:
`ladder_constant_d4_circular_1_3`, `ladder_leading_terms`; the `O(S^-3)` remainder is the named
`sorry coupling_defect_nonvanishing`.)

So the decoupled witness of 4.1 is **not** on the true separatrix: at `S = 4` the correction
`-|b|^2/S^2 - d_4 S^-2 + ...` shifts `v*` off the rational value `1` by a definite amount.
A rational section state on the true separatrix requires the whole series
`sum_{k>=4} d_k S^{-k/2}` (with the algebraic `d_k` of s1-l1, in `Q(m)[sqrt(2K), 1/nu]`) to sum
to a rational. **That is not determined by the leading term and is open.**

### 4.3 The exact open statement (no closure)

Combining 4.1 and 4.2, the arithmetic question the lemma asks is:

> **(Z_sec)** For rational section data `d` and rational `S`, is `v*(d; S)` ever rational?

This is exactly `CORE-c3-p2.md`'s `Z_sec`, the value of the separatrix at rational arguments of a
function whose series has algebraic coefficients. It is a **transcendence/approximation**
question about one real-analytic function, and it is **open**. Named `sorry`
`rational_transcendence_decision`.

Why the obvious routes fail (each is proved elsewhere, cited):

- **Grid/Liouville is dead.** The grid route (`r3-grid-approximation`) needs `C(H) < H`; the
  leaves `r2-g6-r-ch-exponent-chain` and `r4-exponent-comparison` refute it (`C(H) > 2H + 5`).
  The task instructs to abandon it, and 4.1 shows why: on the **algebraic** leading order there
  is nothing to exclude. So `b4-r-return-elementary-height-table` bounds heights but cannot
  decide membership.
- **Measure/dimension is dead** (r7 Theorem): rationals are countable-null, so no nullness or
  codimension argument can exclude them. This is why H-stable/H-null (section 3) do not close R.
- **Pila-Wilkie gives sparsity, never emptiness** (`CORE-c3-p2.md` section 4.2).
- **Robust/interval tests can never accept P** (`c3-p2` s2-l6, Theorem R); a decision needs an
  **exact** closed condition.

So the honest state of obligation 4 is: the decoupled answer is a proved YES (4.1); the coupled
answer is the open statement (Z_sec).

## 5. The radial-circular first-leg alternative

The lemma asks for a complete first-leg alternative. On the model of section 2 the first leg is
classified by the outer angular momentum `|b|`:

- **Radial leg (`b = 0`).** `h = 0`, the direction `e` is constant, and the radial equation
  `R'' = -K/R^2 + e.W` has **integer-power** expansion in `1/R` (the half-powers of the general
  case come from the centrifugal `h^2/R^3` term, absent here). The separatrix is a series in
  `1/S`; its leading term is `2K/S`. Rational membership is the condition (Z_sec) with `b = 0`.
- **Circular leg (`b != 0`, the inner pair circular).** The half-power expansion
  `v*^2 = 2K/S - |b|^2/S^2 + O(S^-3)` applies; `d_4 = 9/16` is the circular 1:3 value (4.2).
  Rational membership is (Z_sec) with the nonzero `|b|^2` term.

What is **proved**: the decoupled separatrix in both cases (section 2, 4.1) carries exact
rational states. What is **open**: the coupled decision (Z_sec) in both cases. The two extreme
cases are thus reduced to the same single open statement; neither is closed, and I do not claim
otherwise. The intermediate (eccentric, non-radial) case adds only more `d_k` and is not
separately easier.

**Route to P (honest version).** If (Z_sec) were answered YES for some rational `(d, S)` — which
would require an exact proof that the series sums to the rational `v*(d;S)`, e.g. a finite closed
form — then the section state `(d, S, v*)` is a rational P2 witness and by p2 Theorem B it lies on
`W^s_loc(N)`, routing the start to the P fleet (nodes P1, P2, P3: P1 locates the leg, P2 certifies
the equality, P3 the tail clearance). I exhibit no such coupled witness; the decoupled witness of
4.1 is **not** routed to P, because it is not on the true separatrix (4.2). Routing the decoupled
witness would be a false claim.

## 6. The no-timeout point for M0 and R

M0 (`m0-dichotomy-last-trip`, `m0-confinement-bound`) and R must not be closed by a search that
returns nothing. This file uses **no** timeout and **no** silence as proof: the alternatives are
"return or global bound" (not proved) and "exact rational witness" (proved only decoupled,
4.1). The incomplete alternative — "no rational start has zero-speed departure" — is exactly
(Z_sec) and is open. `m0-confinement-bound` supplies a diameter bound **conditional on
confinement**; that is a different conditional statement and is not invoked here as closure.

## 7. What the program checks, and its sorries

`uv run chemlean three_bodies/leaves/b4-r-return-parabolic-rational-locus.chem.py` reports
`not finished (13 theorems; resting 6 on sorry, 4 on assumptions)` and exits 0. It checks, in
exact fractions: the parabolic identity both ways; the clock property; the rational-locus
parametrisation; the explicit witness (`K=2, S=4, v*=1`, energy exactly 0); the two c3-p2 ladder
constants (`9/16 = (3/4)^2`, `9/16 - 3/64 = 33/64`, and the `S v*^2` leading form); and the
codimension counts `12-4=8, 8-2=6, 6-1=5, 5-1=4`.

`uv run chemlean --sorries ...` lists exactly **five**: `h_exist`, `h_stable`, `h_null` (the
cited, unread interface of section 3), `coupling_defect_nonvanishing` (J2), and
`rational_transcendence_decision` (Z_sec, section 4.3). No float run is used as proof; none is
recorded.

## 8. Status

- **Proved here:** the decoupled separatrix has the exact rational locus of 4.1, with an explicit
  rational parabolic witness (4.1); the codimension count (3.2); the Fubini correction to the
  shell consequence (3.3).
- **Named, not proved (cited, unread):** H-exist, H-stable, H-null (section 3).
- **Open:** the coupled arithmetic decision (Z_sec, section 4.3) — hence R and M0 are not closed,
  and the true P2 endpoint is not decided.
- **`strict_closed` is false.** No second agent has run a sound check; the interface facts are
  read-only joins of unread sources; the coupled arithmetic is an open reduction.

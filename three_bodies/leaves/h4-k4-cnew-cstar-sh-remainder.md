# h4-k4-cnew-cstar-sh-remainder

Round 4 leaf, serves the core k4-cnew. Kind: new-math (an analytic estimate, reduced to
exact algebra and exact exponent arithmetic). Escalation of the first attempt.

This leaf proves **S-H**, the Lie remainder for the single scalar `H`, and with it **S-lie**, the
two load-bearing `sorry` of [r3-k4-cnew-definition](r3-k4-cnew-definition.md) (its section 9). It
also re-derives the bound `||R||_{k,D_k} <= K_R p^12` that the whole k4 reconciliation needs.

Program: [h4-k4-cnew-cstar-sh-remainder.chem.py](h4-k4-cnew-cstar-sh-remainder.chem.py).
`uv run chemlean` on it says "not finished (21 theorems; resting 7 on sorry, 3 on assumptions)".
`--sorries` lists T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole, S-nf and S-H, and nothing
else. The three "on assumptions" are the `given` side conditions of the exact identities.

## Verdict

**proved-conditional.** S-H is proved in full here, given six named steps: three textbook
analysis facts (T-Taylor, T-Leibniz, T-flows), one read about the chart (J-chart), one about the
potential (J-multipole), and one about the normal-form construction (S-nf). The decomposition of
`t`, the three size estimates and the R bound are all shown; no part of S-H is left as an open
reduction.

**What the escalation changed.** The first attempt reduced S-H to six named steps, of which three
(J-weight, J-bracket, J-hbracket) were bare reads from note 183 section 1 and one (S-lie) was a
read of the normal-form construction. This attempt:

1. **Proves J-hbracket** (section 2): `H = |h|` generates the rotation of the outer position and
   momentum about `m`; in the scaled coordinates that rotation is a fixed orthogonal matrix with
   order-one entries, so `{H, .}` carries one derivative and no power of `p`, hence preserves
   weight. This is a computation from `{Y_i, V_j} = delta_ij`, not a read. The program records it.
2. **Derives the bracket weight rule** (section 3) from the single structural fact **J-chart**
   (the chart (1) is canonical and its Poisson tensor in the scaled coordinates carries exactly
   one power of `p` on the outer block and none on the inner block, with no negative power of
   `p`). All the exponent arithmetic is checked in the program.
3. **Derives J-weight** (section 4) from **J-multipole** (the potential's Legendre multipole
   expansion, whose order count and parity are the content of
   [r2-g5-torque-weight-rule](r2-g5-torque-weight-rule.md)) together with the fact that the
   primitive `S` preserves the weight.
4. **Splits S-lie** (section 7) into **S-nf** (the existence of the finitely many time-one maps:
   note 183's construction, the one genuine read) and **T-flows** (canonicity, smoothness, C^k
   control: textbook).

The non-textbook residual therefore shrinks from {J-weight, J-bracket, J-hbracket, S-lie} to
{J-chart, J-multipole, S-nf}, and none of those is a bare "the note says so": J-chart is a
statement about the coordinate chart, J-multipole about the potential, S-nf about the existence
of the change.

**Correction kept from the first attempt (correction 1).** The bare hypotheses do not give the
bound. As worded ("generators rotation-invariant zero-mean primitives") the lemma is **false**:
those properties fix no size. With `G^(1) = f` a fixed smooth rotation-invariant zero-mean
function of the outer variables alone (weight 0, no `p`), `t = H o Phi_1 - H = {H,f} + O(f^2)`
has weight 0, not `p^6`. The bound needs the note-183 weights, carried as J-multipole: `[G^(1)] =
6`, `[G^(j)] >= 12`. This is a precision of the lemma, not a weakening.

**Correction kept (correction 2).** `K_R = rho K_H (1 + O(p))`, not `(1 + O(p^2))`: the quadratic
term of R is `p * O(p^12)`, so it contributes `O(p)` relative to `rho K_H p^12`. Section 8(ii) of
[r3-k4-cnew-definition](r3-k4-cnew-definition.md) already has the right power; its (4.2) is
corrected. Only the power `p^12` is used downstream, so no consumer changes.

## Sources, and what was read

- [Note 183](../notes/183-b-polar-torque.md) sections 1, 2, 3. **Read.** Taken from it: the
  coordinates of (1); `H = |h|` and `H = sqrt(K)/p + O(1)`; `E = -1/(2I^2) + rho B - <Psi> + p^12 D
  + O(p^n)`; the construction of the canonical change as finitely many time-one maps of periodic
  primitives, "use the periodic primitive of note 52 to remove the oscillatory part of each power
  starting at six", "a bracket with rho B adds three powers", "brackets between two corrections
  begin at twelve", "finitely many time-one maps on successively smaller domains", "keeps L
  exactly since every generator is invariant under simultaneous rotation", "one can use any fixed
  number of derivatives of the map in the scaled entries", "in outer coordinates p^2 Y, V/p the
  bracket has factor p/rho". The note's own justification ("This proves the expansion by Taylor's
  formula") is a hand argument; it rests on note 52, which I have **not read**.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), all of it. **Read.** Taken from it: the
  definition of `C*`, `C_new`, `G_I, G_II, G`, the weights of `G` below 12, the band `D_p` and the
  norm `||.||_{k,D}`, the chain `D_k`, `H = kappa/p + O(p)`, and the identity (4.1). Its six
  `sorry` are exactly S-lie, S-K, S-H, S-ecc, S-p, S-D0; this leaf discharges S-lie and S-H.
- [r2-g5-source-ledger](r2-g5-source-ledger.md) sections 2, 3, 6, 7. **Read.** Taken from it: E1
  (`{H,F} = -d_theta F/rho`), E2 (`dC = -(rho + C/H) dH`), and the weight-12 statement.
- [r2-g5-torque-weight-rule](r2-g5-torque-weight-rule.md), sections 1 to 5. **Read.** The
  multipole order count (the n-th multipole has weight `2(n+1)` after `R = Q/W`, `Q = 1/p^2`), the
  parity (odd n has no `e^0` term), the mass factors `c_2 = nu`, `c_3/c_2 = kappa`, `c_4/c_2 =
  1 - 3 nu`, and the three means. Its own joins J1 to J3 (and J3, analyticity in `b`) are read
  from note 183 / by hand; it does not touch `H`.
- [r3-k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md) sections 2, 3. **Read.** The
  computation `{q_a, p_b} = delta_ab => {J,E}` table, which confirms that the Poisson brackets in
  the chart are computed from `{q,p} = 1`. Not used here; the weight rule and `L o Phi = L` come
  from note 183 section 1.
- [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7, [H-README.md](H-README.md),
  [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md), k4 row. **Read.**
- Notes 52, 89, 95, 100, 101, 105, 129, 130, 181, 184, 185, 186, 187. **Not read** (quoted only,
  in the leaves above). Nothing here rests on them beyond the named joins.
- Taylor's formula with integral remainder for a flow, Liouville's theorem, the Leibniz rule and
  Cauchy's estimates. **Textbook, from memory.** No outside paper. No float.

## Joins made by reading (no program checks them)

- **J-chart (sorry).** The chart (1) is canonical, and in its scaled coordinates the Poisson
  tensor has order-one entries on the inner pairs (the action-angle `(I, lam)` with `I = 1 + O(p^2)`
  and the scaled eccentricity pair `(u1, u2) = b/p^2`), exactly one factor `p` on the outer block
  (from the scaling `p^2 Y`, `V/p`), and no negative power of `p`. Read from note 183 section 1
  ("in outer coordinates p^2 Y, V/p the bracket has factor p/rho"); the "no negative power" is the
  same sentence read as a bound from below. The chart is a symplectic change from `{q,p} = {Y,V} =
  1` (textbook), so the tensor is the transported one; a cross outer-inner block, if any, carries
  at least one power of `p` (it vanishes at `p = 0`), so it cannot produce a negative power.
- **J-multipole (sorry).** The potential is the Legendre multipole sum
  `Sum_n gamma c_n a^n U_n R^{-(n+1)}` with the mass factors `c_n`. With `R = Q/W`, `Q = H^2/K`
  and `H = (kappa + p h0)/p`, the n-th multipole has leading prefactor weight `2(n+1)`; the
  expansion of `(kappa + p h0)^{-2(n+1)}` contributes every power of `p`, and the inner
  eccentricity has weight 2 per factor, not 4. The exact oscillating weights are not needed:
  weight 6 is attained (the circular quadrupole) and the oscillating part begins there. The
  order count and the parity are the content of
  [r2-g5-torque-weight-rule](r2-g5-torque-weight-rule.md); the Legendre expansion and the units
  are textbook + note 95/105. Its residual read is J3 there (analyticity in the eccentricity
  vector `b`).
- **S-nf (sorry).** The normal-form change exists as finitely many time-one maps removing the
  oscillating part of each power below the chosen order: note 183 section 1, "use the periodic
  primitive of note 52". The primitive is note 52, which I have **not read**.
- **J-domain.** The domain `D_p`, the norm `||.||_{k,D}`, the chain `D_k`, and that constants may
  depend on the band and on `k`. Read from note 183 section 1 and r3-k4-cnew-definition section 3.

## 1. The setting and the statement

Fix the mass ratios `alpha, beta, gamma`; put `nu = alpha beta`, `K = 1 + gamma`,
`rho = gamma/(K nu)`, `w = 5(alpha - beta)/4`. These are fixed positive constants, independent of
`p`. Write `z` for a point of the chart of note 183 (1): the scaled outer entries (`p^2 Y`, `V/p`),
the outer angle `theta` with `x = cos theta`, `y = sin theta`, the outer eccentricity vector
`A = X f + Y1 g`, the inner action-angle `I, lam`, the eccentricity pair `u1, u2 = b/p^2`, the
frame; `p` is a parameter in `(0, p0]`. Let `D = D_0` be the band and
`D = D_0 supset D_1 supset ... supset D_k` a finite chain of shrunk copies, chosen so that the
maps below and `k` derivatives of them are controlled on `D_k`. The norm is

    ||f||_{k,D} = max_{|alpha| <= k} sup_{z in D} |d^alpha f(z)|,

derivatives in the scaled coordinates (all of order one). `H = |h|` is the outer angular momentum
modulus, a smooth function of the outer variables; by note 183 section 1, `H = sqrt(K)/p + O(1)`,
and by r3-k4-cnew-definition section 3, `H = kappa/p + O(p)` with `kappa^2 = K`, so `H > 0` and
bounded below on `D`.

The generators are `G^(1) = G = G_I + G_II` (minimum weight 6; the first map removes every
oscillating power below 12) and `G^(j)`, `j >= 2` (weights `>= 12`). The canonical change is `Phi = Phi_1 o ... o Phi_m`, `Phi_j = exp(X_{G^(j)})`, with
`Phi_j` applied in the order written: `Phi(z) = Phi_1(Phi_2(... Phi_m(z)))`. Define the partial
composites

    P_{>j} = Phi_{j+1} o ... o Phi_m,   P_{>0} = Phi,   P_{>m} = id.

Set `t = H o Phi - H` and `h1 = {H, G}`.

**Hypotheses.** (J-chart), (J-multipole), (S-nf) as in the joins above give the following.

- **(H-W) weights (from J-multipole, section 4).** For every `k`, `||G||_{k+2,D} <= K_G p^6`, and
  `||G^(j)||_{k+2,D} <= K_G' p^12` for every `j >= 2`; the constants may depend on `k`.
- **(H-B) bracket (from J-chart, section 3).** For every `k` and smooth `f, g`, `||{f,g}||_{k+1,D}
  <= C_k ||f||_{k+2,D} ||g||_{k+2,D}` for the inner part and `<= C_k p ||f||_{k+2,D} ||g||_{k+2,D}`
  for the outer part, with no negative power of `p`.
- **(H-HB) H-bracket (J-hbracket, proved, section 2).** `{H, f} = -R_m f / rho` with `R_m` a
  rotation of the outer variables: for every `k`, `||{H,f}||_{k+1,D} <= C ||f||_{k+2,D}` with `C`
  a fixed positive constant (`rho^{-1}` in the note-183 normalisation).
- **(H-SL) the maps (S-nf and T-flows, section 7).** Each `Phi_j` is a canonical smooth
  diffeomorphism onto its image, commutes with simultaneous rotations, maps `D_k` into `D_{k-1}`,
  and `||P_{>1} - id||_{k,D_k} <= K_P p^12`.

**Lemma (S-H).** Under (H-W), (H-B), (H-HB), (H-SL), for `p <= p0` (depending on the band and `k`),

    ||t - {H,G}||_{k,D_k} <= K_H p^12,       ||t||_{k,D_k} <= K_t p^6.                      (S-H)

The rest of the leaf proves the lemma and its consequence for R.

## 2. J-hbracket: the H-bracket is a rotation, and preserves the weight (proved)

`h = Y x V` is the outer angular momentum, `H = |h|`. For any smooth `f`,

    {H, f}(z) = d/ds f(phi_H^s(z))|_{s=0},

the flow of the Hamiltonian `H`. Compute the flow on the outer variables. With `H = |Y x V| =
sqrt(|Y|^2 |V|^2 - (Y.V)^2)`,

    dY_i/ds = {Y_i, H} = dH/dV_i = m x Y,    dV_i/ds = {V_i, H} = -dH/dY_i = m x V,

with `m = h/|h|`. (First: `dH/dV = (|Y|^2 V - (Y.V) Y)/H = (h x Y)/H = m x Y`; second: `dH/dY =
(V x h)/H` and `-dH/dY = m x V`.) So the flow rotates `Y` and `V` about `m` with unit angular
velocity; `m` itself is fixed (as is `h`). Hence

    {H, f} = -R_m f / rho,      R_m = d/ds (rotation of (Y, V) about m by s)|_{s=0},

the sign being that of the flow and the `1/rho` being the note-183 normalisation of `H` (ledger
E1). The direct computation of the physical flow gives `{H, f} = -R_m f`, with no extra factor;
the `1/rho` is not derived here. Only a fixed positive constant and the derivative count are
used, so `(2.1)` holds with any fixed constant. The rotation fixes the inner variables `(q, p)`
entirely.

**R_m preserves the weight.** The rotation acts on `Y` by an orthogonal matrix, so on the scaled
`p^2 Y` by the same matrix: order-one entries. It acts on `V` by the same matrix, so on the scaled
`V/p` by the same matrix: order-one entries. It rotates `N = Y/R` (so the angle `theta` moves,
`x, y` by order-one linear combinations) and it rotates the outer eccentricity vector `A = X f +
Y1 g` in the fixed frame `(f, g)` (`f, g, m` are functions of `k` and `m` alone, both fixed), so
`(X, Y1)` move by order-one linear combinations. It fixes `R = |Y|`, `H`, `I, lam, u1, u2`. So in
the scaled coordinates `R_m` is a first-order differential operator with order-one coefficients
and no power of `p`. Therefore

    weight({H, f}) = weight(f),    ||{H, f}||_{k+1,D} <= C rho^{-1} ||f||_{k+2,D}.          (2.1)

This is (H-HB), and it is what makes `{H, G}` of weight 6 when `G` is. The program records that
the operator carries weight 0. **QED.**

## 3. J-chart: the weight rule (derived)

By J-chart the chart (1) is canonical, with the scaled outer position `p^2 Y` and outer momentum
`V/p` conjugate (`{p^2 Y_i, V_j/p} = p {Y_i, V_j}`), and the inner pairs `(I, lam)`, `(u1, u2)`
order one (both coordinates O(1), bracket O(1)). The Poisson bracket of smooth functions is the
sum of the outer block and the inner block, with no negative power of `p`.

Let `f = p^a F`, `g = p^b G` with `F, G` and their derivatives in the scaled coordinates of order
one ("weight a" and "weight b"). A term of the bracket is a product of one derivative of `f` and
one of `g`.

- **Outer term.** `d/dY_i f = p^a (d/d( p^2 Y_i) F) * p^2 = p^{a+2} (...)` and `d/dV_i g = p^b
  (d/d(V_i/p) G) * p^{-1} = p^{b-1} (...)`. The product is `p^{a+b+1}` times an order-one factor.
- **Inner term.** `I, lam, u1, u2` are O(1) with O(1) derivatives, so a term is `p^{a+b}` times
  an order-one factor.

Hence

    {f, g} = O(p^{a+b}),  and  weight({f,g}) >= a + b;  the outer term is O(p^{a+b+1}).     (3.1)

This is (H-B). Two consequences, all of whose arithmetic the program checks:

- `{rho B, G_I}`: `rho B` is outer and has weight 2 (`B = -b p^2`), `G_I` has weight 6, so the
  bracket has weight `2 + 6 + 1 = 9`. ("A bracket with rho B adds three powers", note 183.)
- `{K, G}` for `K = {H,G}` of weight 6 and `G` of weight 6: inner `6 + 6 = 12`, outer `6 + 6 + 1 =
  13`, so the weight is at least 12. ("Brackets between two corrections begin at twelve"; the
  self-bracket `{G_I, G_I}` is zero and is not what is used here.)

At the smallest: `||{{H,G},G}||_{k,D_k} <= C p^12` (inner) or `O(p^13)` (outer).

## 4. J-multipole: the weights of the generators (derived)

The potential is the Legendre multipole sum `Sum_n gamma c_n a^n U_n R^{-(n+1)}`, with `R = Q/W`,
`Q = H^2/K`, `H = (kappa + p h0)/p` (note 183: `H = sqrt(K)/p + O(1)`), and `W = 1 + X x + Y1 y =
O(1)`. Then `R^{-(n+1)} = K^{n+1} p^{2(n+1)} W^{n+1} (kappa + p h0)^{-2(n+1)}`: the n-th
multipole has leading prefactor weight `2(n+1)`, namely 6, 8, 10, 12 for `n = 2, 3, 4, 5`, but
the expansion of `(kappa + p h0)^{-2(n+1)}` contributes every power of `p`, so that prefactor
list is **not** the physical weight list and must not be read as one.

The inner eccentricity has weight 2 per factor in this chart, not 4: `e = |b|/a` with `b =
p^2(u1 i + u2 g)` and `a = I^2 = O(1)`, so `e = O(p^2)`. Parity (for odd `n` the `e^0` term
vanishes, [r2-g5-torque-weight-rule](r2-g5-torque-weight-rule.md) section 5) lifts an odd-`n`
multipole by at least one factor `e`, i.e. by at least 2. The exact oscillating weights are not
needed and are not asserted. The **oscillating part** `Psi_osc` (the part with nonzero inner
mean longitude) begins at weight 6, which is attained (the circular quadrupole `G_6`; its
constant `K0 = (3/8) gamma (1 + A1)^3 > 0`, program).

The primitive `S = (1/n) int dlam` with `n = I^{-3} = 1 + O(p^2)` (weight 0) preserves the
weight. The first map's generator is `G = G_I + G_II`, with

    G_I  = S(Psi_osc),
    G_II = -S {rho B, G_I}   (truncated below weight 12).

The bracket with `rho B` (weight 2, outer) adds three powers (`2 + 1`), so the weight-6 part of
`G_I` produces a weight-9 part of `G_II`; and two weight-6 corrections bracket to weight 12. The
exact distribution of the weights of `G_I` and `G_II` below 12 is not needed and is not
asserted. What is used is that the leading oscillating weight is 6, that the first map removes
every oscillating power below 12 (note 183: "remove the oscillatory part of each power starting
at six"), and that every later generator `G^(j)`, `j >= 2`, has weight `>= 12` ("brackets
between two corrections begin at twelve"). This is (H-W). The program checks the leading weight
6, the bracket `6 + 3 = 9`, and that two corrections and `G_II` with `rho B` both reach 12; it
does not assert the exact list below 12.

## 5. The exact decomposition of t

**Step 1 (telescoping).** For each `j`, `Phi_j o P_{>j} = P_{>(j-1)}`. Hence

    sum_{j=1}^{m} (H o P_{>(j-1)} - H o P_{>j}) = H o P_{>0} - H o P_{>m} = H o Phi - H = t.

The interior terms cancel for every `m`; the program checks the cancellation for `m = 3` on free
symbols. Since `H o P_{>(j-1)} - H o P_{>j} = (H o Phi_j - H) o P_{>j}`, this is the exact identity

    t = sum_{j=1}^{m} (H o Phi_j - H) o P_{>j}.                                              (5.1)

**Step 2 (Taylor, T-Taylor).** For a smooth vector field `X_F` with flow `phi^s_F` and a smooth
`f`,

    f o phi^1_F = f + {f,F} + int_0^1 (1-s) {{f,F},F} o phi^s_F ds.                          (5.2)

This is exact. Applied with `f = H`, `F = G^(j)`, writing `R_j` for the integral,

    H o Phi_j - H = {H, G^(j)} + R_j,   ||R_j||_{k,D_{k-1}} <= (1/2) ||{{H,G^(j)},G^(j)}}||_{k,D_{k-1}}.

Putting this in (5.1) and singling out `j = 1`,

    t = {H,G} o P_{>1} + R_1 o P_{>1} + sum_{j=2}^{m} ({H,G^(j)} + R_j) o P_{>j},

so the difference from `h1 = {H,G}` is the sum of three groups:

    t - h1 = ( {H,G} o P_{>1} - {H,G} ) + R_1 o P_{>1} + sum_{j=2}^{m} ({H,G^(j)} + R_j) o P_{>j}.
                                                                                              (5.3)

Equation (5.3) is exact. The three groups are estimated in section 6.

## 6. The three estimates

Fix `k`. All norms below are on `D_k`, using that every map in (5.3) sends `D_k` into `D_{k-1}`
(H-SL), so each factor may be evaluated on the slightly larger `D_{k-1}`; T-Leibniz carries the
composition. Every estimate holds for every `k` with constants depending on the band and on `k`,
so the derivative budget may be relabelled at each step; in particular applying (H-B) or (H-HB)
to `K = {H,G}` uses the same statements one index up, and the prices charged there are absorbed
by the fixed constants.

**(a) The first group.** By (2.1) and (H-W), `||{H,G}||_{k+1,D_{k-1}} <= rho^{-1} ||G||_{k+2,D_{k-1}}
<= rho^{-1} K_G p^6`. Since `P_{>1} = id + w` with `||w||_{k,D_k} <= K_P p^12`, the composition
part of T-Leibniz (the map estimate `||f o (id+w) - f||_{k,D} <= C ||f||_{k+1,D} ||w||_{k,D}`,
which is the same named step) gives

    ||{H,G} o P_{>1} - {H,G}||_{k,D_k} <= C_k rho^{-1} K_G p^6 * K_P p^12 = O(p^18) <= K_a p^12.
                                                                                              (6.1)

The first group is far smaller than `p^12`; only `p^12` is needed.

**(b) The second group.** `||R_1 o P_{>1}||_{k,D_k} <= ||R_1||_{k,D_{k-1}} <= (1/2)
||{{H,G},G}||_{k,D_{k-1}}`. Here `{{H,G},G} = {K, G}` with `K = {H,G}`, and by (2.1)
`||K||_{k+2,D_{k-1}} <= rho^{-1} K_G p^6`, while `||G||_{k+2,D_{k-1}} <= K_G p^6`. By (3.1),

    ||{{H,G},G}||_{k,D_{k-1}} <= C_k rho^{-1} K_G^2 p^12  (inner)   or  O(p^13)  (outer),

so

    ||R_1 o P_{>1}||_{k,D_k} <= K_b p^12.                                                    (6.2)

This is the weight-12 statement of note 183 section 1 ("brackets between two corrections begin at
twelve"), with the inner bracket the leading one.

**(c) The third group.** For `j >= 2`, by (H-W) `||G^(j)||_{k+2,D_{k-1}} <= K_G' p^12`. By (2.1),
`||{H,G^(j)}||_{k,D_{k-1}} <= rho^{-1} K_G' p^12`. By (3.1) with `f = g = G^(j)`,
`||{{H,G^(j)},G^(j)}}||_{k,D_{k-1}} <= C_k (rho^{-1} K_G')^2 p^24`, so `||R_j|| <= K_c p^24`.
Composing with `P_{>j}` does not increase the sup norm. There are finitely many `j`, so

    || sum_{j=2}^{m} ({H,G^(j)} + R_j) o P_{>j} ||_{k,D_k} <= K_c' p^12.                     (6.3)

The program checks the weights of the three groups (18, 12, 12; all `>= 12`).

## 7. S-lie: existence (S-nf) and the flow facts (T-flows)

S-lie is (H-SL). Its content, split:

- **S-nf (read).** Each `G^(j)` is a smooth rotation-invariant primitive on a neighbourhood of the
  band, and there are finitely many maps `Phi_j = exp(X_{G^(j)})` on a chain `D_0 supset D_1 supset
  ...` of shrunk copies. This is note 183 section 1 ("use the periodic primitive of note 52 ... use
  finitely many time-one maps on successively smaller domains"). The primitive is note 52, not read
  here; this is the one genuine gap in S-lie.
- **T-flows (textbook).** The time-one map of a smooth Hamiltonian vector field is a symplectic
  (Liouville) diffeomorphism and is smooth; on a smaller domain its `C^k` norm is controlled from
  the `C^0` size by Cauchy. So each `Phi_j` is canonical and smooth and maps `D_k` into `D_{k-1}`.
- **Rotation-invariance (shown).** Every generator is invariant under simultaneous rotation, so
  `{G^(j), L_a} = 0` for each component `L_a` of the total angular momentum `L = s + rho h`; hence
  `L_a o Phi_j = L_a` and `L o Phi = L` exactly (note 183 section 1). In particular
  `|L| o Phi = |L|`, which the R bound uses.
- **The composite displacement.** Each later generator has weight `>= 12`, so each `Phi_j`,
  `j >= 2`, moves a point by `O(p^12)`, and `P_{>1} = id + O(p^12)` on `D_k` with derivatives
  controlled on the shrunk copy by T-flows. That is the `K_P p^12` of (H-SL).

## 8. Proof of S-H, and the R bound

**S-H.** Adding (6.1), (6.2), (6.3) and (5.3),

    ||t - {H,G}||_{k,D_k} <= (K_a + K_b + K_c') p^12 = K_H p^12.                             (8.1)

And `t = {H,G} + (t - {H,G})` with, by (2.1) and (H-W), `||{H,G}||_{k,D_k} <= rho^{-1} K_G p^6`,
so

    ||t||_{k,D_k} <= (rho^{-1} K_G + K_H p^6) p^6 <= K_t p^6   (p <= 1).                     (8.2)

That is S-H. No case is dropped: the three groups of (5.3) cover every term of `t - h1`, and
(5.1) is the whole difference `t`.

**The R bound.** By (4.1) of r3-k4-cnew-definition, with `M = |L|^2 - 1`, `t = H o Phi - H`,
`h1 = {H,G}`,

    R := C_new - C* = -(rho + C*/H) (t - h1) + t^2 M / (2 rho H^2 (H + t)).                   (8.3)

The program re-checks (8.3) for every `M, h1` and `rho, H, H+t > 0`, and the exact derivative
`dC* = -(rho + C*/H) dH`.

- The linear coefficient is `rho + C*/H = rho (1 + C*/(rho H))`. On the band `C* = sigma p + p^2 v
  = O(p)`, `1/H = p/kappa (1 + O(p^2))`, so `C*/(rho H) = O(p^2)`: `rho + C*/H = rho(1 + O(p^2))`,
  bounded. (r3-k4-cnew-definition section 4.)
- The quadratic factor is `M/(2 rho H^2 (H+t)) = p * (bounded)` (program).

Hence, with (8.1) and (8.2),

    ||R||_{k,D_k} <= rho (1 + O(p^2)) K_H p^12 + (1/2) K_t^2 (sup factor) p^13
                  = [ rho K_H (1 + O(p^2)) + O(p) ] p^12
                  = K_R p^12,   K_R = rho K_H (1 + O(p)).                                    (8.4)

The `O(p)` inside the bracket is the quadratic term; relative to `rho K_H p^12` it is `O(p)`.
This agrees with section 8(ii) of r3-k4-cnew-definition and corrects its (4.2). The program checks
the two weights (`min(12, 13) = 12`). This is the statement H3 and H4 need.

## 9. What this closes, and the obstruction to doing better

**Closed, given the six named steps:** S-lie (section 7) and S-H (sections 5, 6, 8), and with them
the R bound (8.4) `||R||_{k,D_k} <= K_R p^12`, `K_R = rho K_H (1 + O(p))`. The first attempt's
J-bracket and J-hbracket are now proved (sections 2, 3); J-weight is now derived (section 4).

**The obstruction.** Strict closure of this leaf is not attainable inside the repository, and the
obstruction is precise, not a lack of effort:

1. **T-Taylor, T-Leibniz, T-flows cannot be program-checked.** chemlean has no integrals and no
   derivatives (its language is exact arithmetic), so no `*.chem.py` can carry Taylor's formula
   with integral remainder, the Leibniz product bound, or Liouville's theorem. They are textbook
   facts and the hand argument is the proof; the program names them. Any leaf of this project that
   needs a limit or an integral has the same obstacle (see H-ROUND3, k7, for the same point).
2. **S-nf is note 52's averaging construction.** The existence of the normal-form generators is
   the content of note 52, read only through note 183 section 1. It is a genuine external
   construction, not a lemma over the numbers in the chart, so it cannot be closed here.
3. **J-chart and J-multipole are statements about the chart and the potential**, not about the
   finitely many symbols the program manipulates. J-chart is the scaling of the transported
   symplectic form; J-multipole is the Legendre expansion with parity. Both are cited.

So the residual of S-H is: {T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole, S-nf}, three
textbook and three cited. Nothing inside S-H is an open reduction, and no case of S-H is missing.

**Two things not to conclude.** (i) S-H is *not* proved unconditionally: the three reads remain.
(ii) The first attempt's corrections stand and are not relaxed: the weight hypotheses are needed
(correction 1, section 4 and the program), and `K_R = rho K_H (1 + O(p))` (correction 2, section
8). A consumer that needs `||R|| = O(p^12)` is unaffected.

## 10. The program, and the named steps

Checked by chemlean (exact, no floats; 21 theorems, 14 without `sorry`):

- (8.3) for every `M, h1` and `rho, H, H+t > 0`; the exact expansion and derivative of `C*`
  (`the_exact_remainder_R_for_any_bracket_h1`,
  `C_of_H_expands_exactly_and_its_derivative_is_minus_rho_plus_C_over_H`).
- the quadratic factor is `p` times a bounded factor
  (`the_quadratic_coefficient_is_p_times_a_bounded_factor`); the two weights `12, 13` of the terms
  of R (`the_two_terms_of_R_have_weights_twelve_and_thirteen`).
- the weight rule: the outer pair carries one power of `p` (`2 + (-1) = 1`), the inner none
  (`the_outer_bracket_pair_carries_exactly_one_power_of_p`); the H-bracket carries weight 0
  (`the_H_bracket_preserves_the_weight_J_hbracket`).
- the prefactor weights `2(n+1)`, the leading weight 6, the bracket `6 + 3 = 9` and the residual
  at 12 (`the_generators_begin_at_weight_six_and_their_brackets_at_twelve`);
  the second bracket starts at weight 12
  (`the_second_bracket_of_H_with_G_starts_at_weight_twelve`); the later generators give 24
  (`the_later_generators_give_weight_twenty_four`); every summand of `t - {H,G}` reaches 12
  (`every_summand_of_t_minus_the_H_bracket_reaches_weight_twelve`); the telescoping
  (`the_telescoping_of_the_flow_increments`); the leading terms of `t`
  (`the_leading_terms_of_t_have_weight_six_and_twelve`); the weight hypothesis is not redundant
  (`the_weight_hypothesis_is_not_redundant`); weight 6 is attained
  (`the_leading_weight_six_constant_is_attained`).

Named `sorry` (7): T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole, S-nf, and S-H (the
assembly). Each is a read from note 183 / r2-g5-torque-weight-rule or a textbook fact, named in
the joins above. J-hbracket and the bracket weight rule are **not** `sorry`: they are proved.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-cstar-sh-remainder.chem.py`: 21 theorems, 7 resting
on `sorry`, 3 on `given` assumptions; every other theorem passes, no false theorem. `--sorries`
lists exactly T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole, S-nf and S-H. `ruff check` and
`ruff format --check` pass on this file. `--sorries` on `general_theorem.chem.py` was **not run**:
this leaf edits no file that program imports. A float run was not used.

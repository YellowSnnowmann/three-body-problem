# h4-k5-tie-symmetry-verdict: the tie sign on Sigma from T and O(3)

Lemma `h4-k5-tie-symmetry-verdict` (serves the k5 tie sign, G6b on Sigma; kind computation,
tractability 3/5). Program: [h4-k5-tie-symmetry-verdict.chem.py](h4-k5-tie-symmetry-verdict.chem.py).

**Status: proved-conditional.** The tie on Sigma **doubles**: the two signed terms of the
complete formal residue are equal and real, so the pair sums to twice the plus term with no
row cancelling. This is proved on the complete residue, not on one model row, and it does
not depend on any convention for the sigma of the division factor. It rests on the read
joins T, K, Id, K2 (and W for complex arcs); the per-row form and the radial phase need join
I. The two pole functionals that the doubling branch uses (the cubic/double pole at a zero of
G = F, and the order-six fifth pole) are exhibited as nonzero exact numbers. Two named
`sorry` steps stay (joins Id, I). `--sorries` on the program lists exactly those two.

`status=proved` and `strict_closed=true` are **not** claimed: the joins are read, not
re-derived, and no second agent has checked the whole argument.

## What the lemma asks

The task: compute the action of time reversal T and O(3) on the **complete formal residue**,
not on a model row. On Sigma, prove either `J_{N,-p} = J_{N,p}` including the radial phase,
or exhibit a genuine T-odd surviving term. If doubling holds, exhibit the nonzero
cubic/double-pole functional at a zero of `G = F` and the order-six functional. If
cancellation holds, enumerate the complete formal ideal past difference 6 until the first
nonzero T-even survivor. Do not invoke the refuted partial-cancellation branch. Do not
discard degenerate launches.

## 1. The complete formal residue

At the prime order `N_j = 2p+2+3j` the coefficient of `p^j J` on the arc is, by note 126 (3)
and note 181 sec 2 (join Id),

    Res_j = [ common real factor ] * sum_{sigma = +-1} h_sigma^{p-1} (sigma i)^{1-j} g_sigma . v_j ,
    g_sigma = (X - sigma i P)/2,   X = q - C,   P = r u,   v_j = B0^j V,

with the common factor `-(-A)^j c M_{p-2}/(f m)`, real and independent of sigma.

This is the **complete** residue at that degree, not one row. Every row of the lists of
notes 129 (3), (4), 130 sec 2, 181 sec 2, 187 sec 2 and 4 has the same sigma-structure: a
function `Phi_sigma` that either

* carries `G_sigma` (so `Phi_-(T) = Phi_+( -T)`, a reflection), or
* is even in T and sigma-independent (the radial row `1/R` and the order-six row `Y3^2/R^5`),

times the single division sign `(sigma i)^{-e}` with e divisions. So the whole residue depends
on sigma through exactly two things: the division sign and the reflection parity of `Phi_sigma`.
Nothing else inherits a sigma. The check that the three functions of note 181 sec 2
(`R^2/G_sigma^3`, `B0(R/G_sigma)`, `B0(1/R)`) and the order-six term have this one shape is
join Id, read from those notes.

Degenerate rows are kept: the reflection `(S)` of the Sigma leaf holds on all of
`Sigma = Sigma_l u Sigma_n` (including `n = 0`, `l = 0`, and the apsidal corners), so the
same `Phi_sigma` reflection covers them.

## 2. Joins made by reading, and sources

Nothing here is checked by a program except the algebra of the program's theorems.

* **T. Time reversal.** `T: (q,u,r,Y,V) -> (q,-u,r,Y,-V)` is an antisymplectic linear
  involution; the regularised Hamiltonian `G1 = G0 + f r B + r U` of note 122 sec 2 is T-even
  and O(3)-invariant, and `G0` is T-even and O(3)-invariant. Equivalently, `{F o T, H o T} =
  -{F,H} o T` and `G1 o T = G1`. Read: note 122 sec 2; note 124 sec 1. Textbook for the
  bracket and the O(3) action.
* **K. The Kepler operator.** `delta = {., G0}` acts on the polynomials of each bounded
  degree with eigenvalues `i k`, `k` integer ("frequency k"). Read: note 122 sec 2, note 126
  sec 1 ("all frequencies here have absolute value <= p+6 < 2p. Only +-p need be followed").
* **Id. Which part of the residue is the sigma-term.** The sigma-term
  `h_sigma^{p-1}(sigma i)^{1-j} g_sigma.v_j` is the frequency `sigma p` part of `p^j J`, and
  no other frequency contributes to the residue at degree `N_j`. Read: note 126 sec 1, note
  181 sec 2. Also that the rows of notes 129, 130, 181, 187 have the one shape of section 1.
  This is the one `sorry` of the program (`the_residue_is_the_pm_p_part_of_J`).
* **K2. Imposing Sigma on the arc.** A sequence of launches lying exactly on Sigma lets the
  descent impose the Sigma equations `r.rdot = 0`, `Y.rdot = 0`, `V.r = 0`, `Y.V = 0` as
  identities on the arc (as note 187 imposes `w = 0`). Read from the Sigma leaf sec 4 and
  note 187 sec 2.
* **W. Witt, complex arcs only.** Two lists of vectors in `C^3` with equal Gram matrices and a
  nondegenerate span differ by an element of `O(3,C)`; a polynomial invariant under `O(3,R)`
  is invariant under `O(3,C)`. Textbook, quoted.
* **I. Independence / radial phase, per-row form only.** The row functions of note 181 sec 2
  for both signs are independent as functions on states, and the radial scalar is real. Read
  from note 181 sec 5 and the r2 radial-scalar leaf. This is the second `sorry`
  (`radial_phase_is_real`). Without I the total of all rows at each degree still doubles
  (section 3 below), which is what the single-quadratic pole comparison needs.

| Source | Status |
| --- | --- |
| Note 122 sec 2 (construction of J), note 124 sec 1 | read |
| Note 126 secs 1 and 2 (formula (3), the frequency split) | read |
| Note 181 secs 2 and 5 (the row table, independence) | read |
| Note 129 secs 3, 4 (the division factors), note 130 sec 2, note 187 secs 2 and 4 | read |
| Sigma leaf `r2-g6b-sigma-symmetric-set-classification` secs 1 to 7 | read |
| `r3-k5-tie-reality-parity-principle`, `r3-k5-tie-single-convention-derivation` | read |
| `r3-k5-tie-cancel-branch-next-order`, `r3-k5-tie-pole-comparison-on-G-eq-F` | read |
| Notes 127 (row sums), 74, 128 | **only quoted**; nothing here rests on them beyond Id |
| Antisymplectic reversibility, Fourier/eigenspace splitting, Witt | textbook, quoted |

## 3. The action of T and O(3) on the complete residue

**Lemma R (J is T-even and O(3)-invariant), hand proof, recapped.** `J = lambda T_comp^{-1}
Z/(f m)` with `T_comp G1 = G0 + Z`, `delta Z = 0` (note 122 sec 2). delta maps T-even to
T-odd and back (join T): `delta(F o T) = -delta(F) o T`. The split `X = delta M/(lambda k^2)`
keeps M even and makes chi odd, so `exp({., chi})` commutes with `o T`, and `Z`, hence J, is
even. O(3)-invariance is the same with "commutes with g" for g in O(3), since g is symplectic
and G1, G0 are invariant. This is the same Lemma R as the reality-parity leaf; I restate it,
I do not re-derive the normal form.

**Theorem A (time reversal swaps the frequencies).** For a T-even O(3)-invariant polynomial F
with frequency split `F = sum_w F_w` (join K), for every w and every state x,

    F_{-w}(x) = F_w(T x),        F_w(g x) = F_w(x)   for g in O(3).

*Proof.* By join T, `delta(F_w o T) = -(delta F_w) o T = -i w (F_w o T)`, so `F_w o T` has
frequency `-w`. As `F = F o T = sum_w F_w o T` and the split is unique, `F_{-w} = F_w o T`.
The O(3) part is the same comparison with g commuting with delta. QED

**Reality.** J has real coefficients, so delta is real and `conj(F_w(x)) = F_{-w}(x)` for real
x.

**Corollary B (the complete residue doubles).** Let x0 be a real launch with (S) of the Sigma
leaf, so `T x0 = g x0` for some g in O(3) (Sigma leaf Theorem 1). Apply Theorem A to
`F = J_N`, any order N, at `w = p`:

    J_{N,-p}(x0) = J_{N,p}(T x0) = J_{N,p}(g x0) = J_{N,p}(x0).

By reality `J_{N,p}(x0) = conj J_{N,p}(x0)`, so `J_{N,p}(x0)` is **real** and the sigma-pair
is `2 J_{N,p}(x0)`. This holds for every N, every frequency, every derivative count, and it
covers all of `Sigma_l u Sigma_n` including the degenerate corners. By join Id the residue
`Res_j` is the `+-p` part of `p^j J`, so **`Res_j` doubles for every j**, row by row and in
total.

The only way a pair can cancel at a symmetric point is for the quantity to be T-odd
(program `even_quantity_doubles_and_odd_cancels`). The clock J is not T-odd (Lemma R). So on
Sigma nothing cancels.

**Coverage of the complete residue, not one row.** The program checks the sigma-structure
itself: `division_sign_is_one_sigma` (`(s i)^{1-j} = s^{1-j} i^{1-j}` for `j = 1..8`),
`reflection_swaps_the_generators` (`gamma g_sigma = g_{-sigma}`, `gamma v_j = (-1)^{j+1} v_j`,
hence `a = (-1)^{j+1} a`, `b = (-1)^j b`), `complete_residue_is_time_reversal_even`
(`term_s(T x) = term_{-s}(x)` for `j = 1..8`), and `complete_residue_doubles_on_sigma`
(`term_+ = term_-` and real). These are instances of Theorem A on the one object where the
sigma-structure is written out; they do not replace joins T, K, Id.

## 4. The row-level form and the pair factor

For a single row, write `term_sigma = kappa_sigma (sigma i)^{-e} D^m Phi_sigma(0)`, with `e`
the number of divisions and `m` the number of real-time derivatives. A G-row has
`Phi_-(T) = Phi_+( -T)`, so `D^m Phi_-(0) = (-1)^m D^m Phi_+(0)`. Then

    term_- / term_+ = (-i)^{-e} (-1)^m / i^{-e} = (-1)^{-e} (-1)^m = (-1)^{e+m},

and the pair sum factor is `1 + (-1)^{e+m}`: even `e+m` doubles, odd cancels. The program
computes this ratio and the sum factor for `e, m = 0..8`
(`pair_factor_is_even_net_count`). An even row (radial, order-six) has `Phi_- = Phi_+` and
`Phi_+` even, so `D^m Phi(0) = 0` for odd m and the pair doubles on the surviving even m
(`even_rows_vanish_on_odd_derivatives`).

Both forms agree: the operator form of section 3 says the pair doubles for the actual clock J
whatever the labels; the row form says this is `e + m` even for every listed row. Corollary D
of the reality-parity leaf: T-evenness forces `kappa_-/kappa_+ = (-1)^{e+m}`, so `e + m` even
is a **consequence**, not an extra convention. In particular the reading `r = (-1)^m` (a
T-odd scalar) is refuted: a T-even J cannot have such a row. Dropping the sigma of the
division factor breaks reality (`dropping_the_sigma_breaks_reality`), so that reading is also
refuted.

## 5. The nonzero functionals (doubling branch)

On Sigma the second quadratic equals the first (`F = G`, Sigma leaf sec 5), so the doubled
identity of note 187 sec 3 is

    2 c1 R^2/G^3 + 2 c2 (a/R) d(R/G)/du + c3 a d(1/R)/(R du) = const,

with `R = 1+u^2`, `G = A(1-u^2) + 2 J u`, and at least one of `c1, c2` nonzero by note 181.
The program exhibits the functionals at the exact `Sigma_l` launch `N = (3/5, 0, 4/5)`,
`P = (0,1,0)`, where `A = C = 3/10`, `J = -i/2`, `D = i/2`, `l = 0`, `n = 4/5`.

* **Cubic pole functional at a zero of G = F.** `G` has the two simple zeros `u0 = -3i` and
  `u0 = -i/3`; `G'(u0) = 4i/5, -4i/5` and `R(u0) = -8, 8/9` are nonzero
  (`zeros_of_G_are_simple_and_off_the_critical_points`). The coefficient of `(u-u0)^{-3}` in
  `R^2/G^3` is `R(u0)^2/G'(u0)^3`, computed exactly as **`125 i`** and **`-125 i/81`**,
  nonzero (`cubic_and_double_pole_functionals_at_a_zero_of_G`). It forces `c1 = 0`.
* **Double pole functional at the same zero.** The coefficient of `(u-u0)^{-2}` in
  `(a/R)(R/G)'` is `-a/G'(u0)`, computed as **`5 i/4`** and **`-5 i/4`**, nonzero; it forces
  `c2 = 0` once `c1 = 0`.
* **Radial cubic pole at u = +-i.** The merged radial function has a pole of exact order 3 at
  `u = +-i` with coefficient `a/4 = 1/4`, nonzero (`radial_row_has_a_cubic_pole_at_i`); it
  forces `c3 = 0`.
* **Order-six fifth pole.** At `u = +i` the fifth-order pole of
  `[A(n(1-u^2)+2lu)^2 + C(n(1-u^2)-2lu)^2]/R^5` is `8 A (n^2 - l^2)` when `C = A`, computed
  as **`192/125`**, nonzero on Sigma since `|n^2-l^2| >= mu` and `A != 0`
  (`order_six_functional_doubling_and_cancellation`). When `C = -A` it is `16 i A n l`.

So the doubled row-one and row-two columns have nonzero leading coefficients at the poles of
`G`, the radial column has its own cubic pole at `+-i`, and the order-six functional is
nonzero. The pole comparison of note 187 sec 3 to 4 runs on the single quadratic `G = F` and
closes. This is the same conclusion as the pole-comparison leaf, now with the doubled
functionals exhibited explicitly.

## 6. The cancellation branch: consequences of both refutations

The task names two refutations to carry through; both bear on the parent proof.

1. **The partial-cancellation branch is refuted.** The first attempt's branch "rows one and
   two cancel, but the order-six term survives with a tie-independent coefficient" is false.
   By the row-level pair factor of section 4 the parity class `c = e - m` is **the same for
   every listed row** of notes 129, 130, 181 (the cancel-branch leaf Theorem 1: the order-six
   row also has `e = m`, one division per B0). So the tie is uniform: either every listed row
   doubles, or every listed row cancels on Sigma. There is no split. In the cancelling
   convention the order-six fifth pole is `16 i A n l`, which is **0 on Sigma** (`n l = 0`),
   so the order-six term does not rescue the cancelling branch. The program's
   `order_six_functional_doubling_and_cancellation` confirms `16 i A n l = 0` at `n l = 0`.
   Consequence: note 187's method on Sigma does not fail by a partial cancellation; the only
   consistent cancelling branch kills the order-six term too and leaves the notes' list empty
   through difference 6, needing a new survivor at difference >= 7 (cancel-branch leaf
   sec 4 and 6). That branch is not taken, because section 3 rules it out: J is T-even.
2. **The "radial scalar is nonzero at all large primes" claim is refuted, and note 187
   survives it.** The difference of the two radial scalars is
   `c_+ - c_- = -i c (M_p/p) N1(t^p)` (leaf `r2-g6b-cplus-minus-nonzero-A-a-B1`, formula
   (star)), which vanishes
   at every prime when `N1 = 0` and at Wieferich-type primes when `N1 != 0`. This is the
   signed-time normalisation; by section 3 the actual radial column still doubles, since J is
   T-even (Corollary D forces the ratio to be `(-1)^{e+m} = +1` on Sigma). Consequence: the
   order-six pole of note 187 is the fifth pole of the **fixed term** `8A(n^2-l^2)` (or
   `n l N2/(4i)` at `N1 = 0`), which does not use the radial scalar. So the `N1 = 0` and
   Wieferich cases do not block note 187. The genuine open sub-join is re-deriving the note
   177 sums to fix the radial phase directly (join I).

**Degenerate launches are kept.** The classification `Sigma = Sigma_l u Sigma_n` of the Sigma
leaf covers `l = 0` (`Sigma_l`) and `n = 0` (`Sigma_n`) and the apsidal corners; the corner
`n = l = 0` (planar) and `|n| = 1` are excluded by the tilt condition `(2)` of note 186, and
the launches with `N1 = 0` are covered by the audit above. The non-sigma cancellation set
`{n l = 0, N1 = 0}` (Sigma leaf sec 7, the set `U_a` of h77) is **not** Sigma and is not
covered by this lemma; it stays open and is a genuine gap for D.

## 7. What is proved, what is conditional, what is open

**Proved (hand, with the program for the polynomial and complex-rational steps).**

* Lemma R and Theorem A: J is T-even and O(3)-invariant; T swaps the Kepler frequencies
  `F_{-w} = F_w o T`.
* Corollary B: on `Sigma_l u Sigma_n` the complete residue doubles for every order and every
  derivative count, and the radial column with it.
* The sigma-structure itself: the division sign, the reflection of the frame and of `v_j`,
  and the row-level pair factor `1 + (-1)^{e+m}`.
* The nonzero functionals: the cubic poles `125 i`, `-125 i/81`, the double poles
  `+-5 i/4`, the radial cubic pole `1/4`, and the order-six fifth pole `8 A (n^2-l^2) =
  192/125` (with `16 i A n l = 0` in the cancelling convention).
* The uniformity of the tie (no partial cancellation) and the survival of note 187 through
  the `N1 = 0` and Wieferich refutations.

**Conditional on the read joins** T, K, Id, K2 (and W for complex arcs); the per-row form and
the radial phase additionally on I. Conditional on the hand proposals of notes 181, 186, 187
themselves.

**Not shown / open.**

* Joins T, K, Id, K2, W, I are read, not re-derived. The one real gap is I: the note 177
  sums behind the radial scalar phase, and the per-row independence.
* The characteristic-`p` transfer of Corollary B (the identity is over the algebraic numbers;
  both sides reduce the same way after the split, but this is a hand join).
* The non-sigma degeneracy `{n l = 0, N1 = 0} = U_a`, where the radial and order-six columns
  do cancel (Sigma leaf sec 7), and the low-spin plunge `U_c`. Neither is Sigma.
* That the doubled number is nonzero is the pole comparison (section 5); the row scalars
  `c1, c2` not both zero are quoted from note 181.

**Named `sorry` steps** (in the program): `the_residue_is_the_pm_p_part_of_J` (join Id) and
`radial_phase_is_real` (join I). No other step is unshown.

## 8. Checks

```
uv run chemlean three_bodies/leaves/h4-k5-tie-symmetry-verdict.chem.py
  -> h4-k5-tie-symmetry-verdict: tie on Sigma DOUBLES (all rows); functionals nonzero
     cubic poles at the zeros of G: 125i and -125i/81 (nonzero)
     double poles at the zeros of G: 5i/4 and -5i/4 (nonzero)
     radial cubic pole at u=i: 1/4 (nonzero)
     order-six fifth pole: 8A(n^2-l^2) = 192/125 (C=A); 0 (C=-A, nl=0)
     not finished (13 theorems; resting 2 on sorry, 5 on assumptions)

uv run chemlean --sorries three_bodies/leaves/h4-k5-tie-symmetry-verdict.chem.py
  -> not finished (13 theorems; resting 2 on sorry, 5 on assumptions)
     sorry: the_residue_is_the_pm_p_part_of_J  (join Id)
     sorry: radial_phase_is_real               (join I)
```

The program uses only exact rational and complex-rational arithmetic; no float appears. Full
repo checks (ruff, pytest, `--sorries` on `general_theorem.chem.py`) belong to the final
judge and were not run here.

## 9. Scope of a refutation

No formal counterexample to the tie was found: on Sigma the residue doubles, so there is no
T-odd survivor to build one from. Had one been found, it would refute note 187's **method**
(the descent contradiction on Sigma) and not automatically the physical claim; only a
realised rational NOHIT sequence, or an actual orbit on the set `U_c`, refutes the physical
orbit statement. The genuine non-sigma cancellation set `{n l = 0, N1 = 0}` is where such a
formal counterexample would have to live, and it stays open.

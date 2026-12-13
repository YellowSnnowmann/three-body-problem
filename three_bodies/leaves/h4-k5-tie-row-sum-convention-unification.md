# h4-k5-tie-row-sum-convention-unification

Leaf `h4-k5-tie-row-sum-convention-unification`, under node k5 (the tie sign, note 187) of
[H-ROUND3.md](H-ROUND3.md). Kind: new-math. Program:
[h4-k5-tie-row-sum-convention-unification.chem.py](h4-k5-tie-row-sum-convention-unification.chem.py).
Second escalation; it replaces the previous attempt at the same file.

The lemma (obligation (2) of the k5 audit):

> Reconcile the radial row's doubling (parity route) with the exact finite model's warning
> ([r3-k5-tie-exact-finite-model-check](r3-k5-tie-exact-finite-model-check.md) section 5) that the
> round-2 radial signed-time scalar `c_+ - c_- = -i c (M_p/p) N_1(t^p)` is purely imaginary.
> **(A)** Prove that the row scalar `kappa_sigma` is real and equal for the two signs on `Sigma`
> (`h_sigma`, `E_sigma`, `e.g_sigma` all real and tying), so the radial row's add/cancel is decided
> by the function parity alone and **not** by a sign from an extra derivative in the residue formula.
> **(B)** Either prove the real-time weight `(sigma i)^(-m)` from the homological equation of notes
> 124/126 (**not just a model of it**), or exhibit the failing case.

**Status: proved-conditional; `strict_closed = false`.** What this escalation settles, and what it
does not:

* **(B) is proved.** Section 3 derives the weight `(sigma i)^(-m)` on the real `B_0` **from the
  homological equation of note 126 section 1 and the bracket rules of note 129 section 2/4** (each
  division is by `i sigma p`; every outer `Z_2` bracket is `-A B_0` with the *same real* `B_0` for
  both signs). The previous attempt modelled the recurrence in code and left "NF" as a bare read;
  here the residue of the written recurrence is evaluated and its `sigma`-dependence read off. So
  the weight is not a model. The one read that remains behind it is the homological equation itself.
* **(A) is proved, but its "so ..." clause does not hold for the radial row.** `kappa_+ = kappa_-`
  in `R` on `Sigma` (section 5) is true. But the radial row's *function* is `sigma`-free and even, so
  its `sigma`-parity is trivial and decides nothing: the radial row's add/cancel is the **weight
  identity** `(sigma i)^(-m)` summed over `sigma` (section 5.3), not the function parity. The lemma's
  phrase "decided by the function parity alone" describes the G-rows (where the function carries
  `G_sigma` and reflects as `Phi_(-sigma)(T) = Phi_sigma(-T)`), not the radial row. Stating the
  radial-row mechanism correctly is the main new content.
* **The exact model's warning is reconciled exactly** (section 6): its purely imaginary object is
  the *signed-time coefficient difference* `c_+ - c_- = i (kappa_+ + kappa_-)`, `i` times the real
  pair sum; the real-time row scalar is real; the two conventions are proved to agree (section 4)
  by the chain-rule identity `sigma^(-m) = sigma^m`; and `c_sigma` is the `m = 1` coefficient, which
  multiplies the vanishing odd derivative `[B_0 R^(-1)](e,z) = 0`, while the contributing
  coefficients carry one extra weight factor and are real and tying at even `m`.
* **The margin.** The rows are indexed by three objects, and separating them is the whole answer:
  the **weight** `(sigma i)^(-m)` (derived), the **row scalar** `kappa_sigma` (real and equal on
  `Sigma`), and the **signed-time coefficient** `c_sigma = i sigma kappa_sigma` (whose difference is
  the model's imaginary object).

Joins by reading (named `sorry`, one each): **NF** (the homological equation and its bracket rules),
**ROT** (the rotation/weight structure of the row scalars), **SIG** (the `Sigma` launch conditions).
No step of the weight, the tie, the convention agreement, the count or the reconciliation is a
`sorry`; `strict_closed` is false only because NF, ROT and SIG are reads and there is no
second-agent check.

## 1. What the previous attempt did, and where this one goes past it

The previous attempt proved the tie `kappa_+ = kappa_-` in `R` on `Sigma` given three reads, and
reconciled the exact model informally, but it left the weight as a **model** of the recurrence: its
program's `_residue` solver encoded an assumed bracket count, and the leaf itself said "the notes
are hand proposals of this repository, read, not re-derived." Its residual was "the derivation of
the weight and count rests on the read recurrence (NF)."

This escalation does three things the previous attempt did not.

1. **It evaluates the written homological equation and reads off the weight** (section 3), so the
   weight is derived, not modelled. The residual read is the equation's own bracket rules, named.
2. **It proves the two conventions agree** (section 4): the real-time weight and the signed-time
   chain rule give the same term, because `(sigma i)^(-m) = sigma^(-m) i^(-m) = sigma^m i^(-m)`. This
   is obligation (1) ("derive the sign in ONE convention") made explicit for the radial row.
3. **It pins the mechanism** (section 5): the tie is decided by the weight (radial row) or by the
   reflection (G-rows), *not* by "the function parity alone," and the count that decides it is the
   **tie parity** `tau = e + m + mu`, not the raw count `e - m`. The vector row of note 126 (3) /
   177 (1) has `e - m` odd and still doubles, which is the sharp witness that the raw count is not
   the invariant.

## 2. Sources, with read status

| Source | Status |
| --- | --- |
| Note 129 sections 1-7 | read in full (the recurrence, the two orders (3),(4), the bracket rules) |
| Note 126 sections 1-2 | read (the homological equation, `B_0`, the bracket and division counts, the `(sigma i)^(1-j)` display) |
| Notes 130 s.1-5, 181 s.2/4/5, 177 s.1 | read (the `A_a`/`B_a` families, the row table, the vector row) |
| Note 187 sections 1-5 | read in full |
| Sigma leaf `r2-g6b-sigma-symmetric-set-classification` s.1-7 | read (Theorem 1, the three ties, the merge) |
| Leaves `r3-k5-tie-exact-finite-model-check`, `-single-convention-derivation`, `-reality-parity-principle`, `-cancel-branch-next-order`, `-radial-scalar-frobenius-join`, `-n1-zero-order-six-audit`, `-wieferich-per-prime-audit`, `h4-k5-tie-refutation-carried-to-parent`, `h4-k5-tie-division-count-rederivation`, `h4-k5-tie-cancel-branch-survivor`, `h4-k5-tie-first-survivor-pole-ladder`, `h4-k5-tie-clock-t-even-intrinsic`, `h4-k5-tie-frequency-swap` | read (statements and arguments) |
| LEAF_B.md H/H6/H7; H-README.md; H-ROUND2.md; H-ROUND3.md | read |
| Notes 74, 122, 124, 127, 128, 185, 186 | only quoted, through the leaves above; nothing rests on them beyond NF and SIG |
| Murray-Dermott; Arnold-Kozlov-Neishtadt; Herman | not read; not used |

No claim rests on a paper seen only quoted. No float is used anywhere; every program check is exact
rational or integer.

## 3. The weight, derived from the homological equation (join NF); obligation (B)

Note 126 section 1 writes the residual homological equation and its bracket rules. In the notation
of note 129: after the preliminary normalisation below the cutoff `7p/6`, the sum `chi` of the high
generators solves

    chi = delta^-1 [ (1 - M) H_1 + {Z_0, chi} ],      f J = Z_0 + M H_1 - {Z_0, chi}/f,     (H)

where `M` is the mean in the inner mean longitude, `delta` acts on the frequency-`(sigma p)` mode as
`i sigma p`, and the brackets are (note 126 section 1, note 129 section 2/4):

* an **outer `Z_2` bracket** acts by `-A B_0`, raising the order by three;
* an **inner `Z_2` bracket** is `-f B delta`, contributing a factor `sigma i p` and raising the
  order by two;
* "with `k` brackets there are `k` divisions in total, counting the initial one but none after the
  last bracket," and each division is by `i sigma p`.

`B_0 = V.d_Y - K Y/R^3 . d_V` is built from the **outer variables only**; it contains no `sigma`,
and it is the same real operator for both signs. This is the whole source of the weight.

**Derivation.** Expand `chi` by the number of outer `Z_2` brackets. A contribution that has
travelled through `j` outer brackets, together with the final bracket `-{Z_0, chi}/f` of `f J`,
carries

* `j+1` divisions, each by `i sigma p` — so a factor `(i sigma p)^(-(j+1))`, whose `sigma` part is
  `sigma^(-(j+1))`;
* `j+1` real derivatives `B_0`, since every outer bracket is `-A B_0` and the final bracket is one
  more `B_0` — and `B_0` has no `sigma`.

So the residue is `c(sigma) B_0^(j+1) H` with `c(sigma) = (-A)^(j+1) f^(j) (i sigma p)^(-(j+1))`,
i.e.

    c(sigma) (sigma i)^(j+1) = (-A)^(j+1) f^(j) p^(-(j+1))   is sigma-free and real.          (W)

The program's `the_weight_is_sigma_i_to_the_minus_m_on_the_real_B0` evaluates the residue of (H)
term by term for `j = 0..7`, `p in {5,7,11,13,17}` and both outer-sign conventions, and checks (W):
`c(+1) i^(j+1) = c(-1) (-i)^(j+1)`, and `c(sigma)(sigma i)^(j+1)` is real. This is the **real-time
weight** `(sigma i)^(-m)` on the real `B_0^m`, `m = j+1`.

**The "extra derivative" sign, and why it is not there.** The competing reading is that each outer
derivative also carries a factor `sigma` ("time replaced by `sigma` times time" read as a chain
rule on `B_0`), giving the `sigma`-free weight `sigma^m (sigma i)^(-m) = i^(-m)`. The program's
`the_signed_derivative_reading_is_a_different_weight` exhibits what that would do: the two signed
terms of a G-row would carry ratio `(-1)^m` and the pair factor would be `1 + (-1)^m`, so every
odd-`m` row would cancel. It is not the weight of (H): `B_0` is built from the outer variables and
the inner frequency never enters it. **This is the sign from an "extra derivative in the residue
formula" that the lemma asks to exclude, and (H) excludes it.** The one read left is (H) itself.

## 4. The two conventions agree (obligation (1))

Note 129 section 5 and note 181 section 2 talk about the same rows after "time replaced by `sigma`
times time": the branch function is `Phi_sigma(T) = phi(sigma T)`. Real time uses the weight
`(sigma i)^(-m)` with the real derivative `B_0`; signed time uses the chain rule, whose `m`-th
derivative at `T = 0` is `sigma^m [B_0^m phi](0)`. The two agree term by term:

    (sigma i)^(-m) = sigma^(-m) i^(-m) = sigma^m i^(-m),     because sigma^2 = 1.            (C)

The division sign `sigma^(-m)` and the chain-rule sign `sigma^m` cancel. The program's
`the_two_conventions_agree_on_every_row` checks (C) for `m = 0..14`, both signs. This is the precise
sense of "one convention": the real-time weight and the signed-time chain rule are the same number,
so the "extra derivative sign" is not a second, independent sign — it is the division sign seen from
the other side (the single-convention leaf's section 3 says the same).

## 5. The three factors tie on Sigma, and (TIE) (joins SIG, ROT)

### 5.1 The three ties (join SIG)

On `Sigma = Sigma_l u Sigma_n` the classification leaf's Theorem 1 gives `r.rdot = 0`, `Y.V = 0`,
`N2 = 0`, and `l = 0` or `n = 0`. These give the three ties:

* `r.rdot = D/r` and `D = q.u`, so `D = 0`, hence `h_sigma = ((r - A) - sigma i D)/2` ties:
  `h_+ = h_- = (r - A)/2` real (note 177 section 1). Checked by
  `signed_inner_factor_ties_exactly_when_D_vanishes` (the tie holds exactly when `D = 0`).
* `E_sigma = E_1 - sigma i E_2` with `E_2 = -v_1 v_2`; `v_1 = (q.u)/r = 0`, so `E_2 = 0` and
  `E_+ = E_- = E_1` real (note 130 section 5). Checked by
  `signed_eccentricity_factor_ties_exactly_at_an_apsis`.
* `e.g_sigma = (e_1 - sigma i e_2)/2`; `N2 = 0` gives `e_2 = N_2 = 0`, so
  `e.g_+ = e.g_- = e_1/2` real. Checked by `outer_projection_ties_exactly_when_N2_vanishes`.

### 5.2 (TIE): the row scalar is real and equal (join ROT)

By **ROT** the row scalar is a real, `sigma`-free constant `C` times a monomial
`h_sigma^a E_sigma^b (e.g_sigma)^(p c)`. ROT is the sources' own rotation/weight argument: under a
rotation by `phi` the frequency-`(sigma p)` exponential gains `exp(sigma i p phi)` while the tides
have total weight at most `p - a`, so the signed factors must supply the whole weight, which leaves
exactly the monomial in `h_sigma`, `E_sigma`, `e.g_sigma` (note 129 section 7, note 130 section 2).
By 5.1 every factor ties, so

    kappa_+ = kappa_- = C ((r-A)/2)^a E_1^b (e_1/2)^(pc)  in R.                               (TIE)

Checked over the Gaussian rationals by `row_scalar_is_real_and_equal_on_sigma` (a grid and
`a, b, c in 0..3`). `the_row_scalar_has_no_residual_sigma_odd_factor` records the substance: a
residual `sigma`-odd scalar `sigma^t` (`t` odd) would break the tie, and no note-187 row carries one —
the weight contributes `sigma^(-e) = sigma^e`, which pairs. This is what makes ROT suffice: only the
`sigma`-structure is needed, not the exponents.

### 5.3 The radial row's decision is the weight, not the function parity

This is the correction of (A). The radial row (note 129 (3)) is

    radial = -c (M_p/p) Sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p [B_0^(j+1) R^-1](e,z),

and its function `[B_0^(j+1) R^-1](e,z)` is `sigma`-free and real. So the two signed terms multiply
the **same** function, and their sum is the scalar sum (writing `kappa` for the real launch scalar
and absorbing the common real factor `(-1)^m` of `(-1/(sigma i))^m`, by section 4)

    Sum_sigma (sigma i)^(-m) kappa,   m = j+1,   kappa = (e_1/2)^p real on Sigma,
    = kappa i^(-m) (1 + (-1)^m):  doubles at even m, vanishes at odd m.                        (R)

The program's `the_radial_pair_sum_in_both_conventions` checks (R). It is a **weight identity**, not a
function-parity identity: the function has trivial `sigma`-parity, so it cannot decide the add or
cancel. This is the correction of the lemma's clause "the radial row's add/cancel is decided by the
function parity alone". That clause describes the G-rows, where `Phi_(-sigma)(T) = Phi_sigma(-T)`
makes `D^m Phi_(-sigma)(0) = (-1)^m D^m Phi_sigma(0)` and the reflection supplies the sign. For the
radial row the sign comes from the weight: `(R)` is `i^(-m)(1 + (-1)^m)`, a count. What the lemma
needs, and what (TIE) gives, is weaker and clean: `kappa` is real and equal, and the add/cancel is
decided by the weight (equivalently the count `m`), never by a scalar phase. (If one reads "function
parity" as the evenness of `1/R`, the odd-`m` vanishing is doubly caused — both the weight sum and
the derivative `D^m(1/R)(0)` are zero — and the even-`m` doubling is still the weight, not the
parity. Either way the ruling quantity is the weight.)

## 6. The exact model's warning, reconciled exactly

The exact model's object is the **signed-time coefficient** `c_sigma`. The model writes
`c_sigma = -c (M_p/p) i sigma h_sigma = i sigma kappa_sigma`, with `kappa_sigma = -c (M_p/p) h_sigma`
the real-time row scalar. On `Sigma`, by (TIE), `kappa_+ = kappa_- = kappa` real, so

    c_+ - c_- = i (kappa_+ + kappa_-) = 2 i kappa   (purely imaginary),
    c_+ + c_- = i (kappa_+ - kappa_-) = 0.                                                     (D)

The program's `the_model_scalar_difference_is_i_times_the_real_pair_sum` checks (D). The model's
purely imaginary object `c_+ - c_-` is exactly `i` times the **real** pair sum `kappa_+ + kappa_-`
(and `h_+ + h_- = e_1(t^p)`, the radial-scalar leaf's Frobenius shape). It is not the row scalar.

**Why the model's rule misapplies: its `c_sigma` is the `m = 1` coefficient, not the contributing
one.** Note 129 (3) writes the radial coefficient at order `m = j+1` as `(-1/(sigma i))^m
(e.g_sigma)^p`, and `-1/(sigma i) = sigma i`, so this coefficient is `(sigma i)^m (e.g_sigma)^p`,
times the real launch value `[B_0^m R^(-1)](e,z)`. The model's object `c_sigma = i sigma kappa_sigma`
is exactly this coefficient at `m = 1`: `(sigma i)^1 (e.g_sigma)^p = i sigma kappa_sigma`. Two facts
then dispose of the warning.

* **(i) At `m = 1` the function vanishes.** The launch value there is `[B_0 R^(-1)](e,z)`, the first
  `T`-derivative of the even function `R^(-1)(T)` at `T = 0`; it is `0`. So the pure-imaginary
  `c_sigma` multiplies a vanishing term and cannot cancel anything. (Checked by the even-series part
  of `the_model_coefficient_is_the_m_one_weight_not_the_contributing_coefficient`.)
* **(ii) At every contributing order the coefficient is not `c_sigma` but `(sigma i)^(m-1) c_sigma
  = (sigma i)^m kappa_sigma`** — one extra real-time weight factor. The contributing orders are the
  ones with `[B_0^m R^(-1)](e,z) != 0`, among them the even `m`, where `(sigma i)^m` is real; there
  the coefficient is the **real** `i^m kappa_sigma` and ties. Its pair sum is the doubling (R). At
  odd `m` the function derivative vanishes, so the row is absent, not cancelled. (Checked in the
  same theorem: `(sigma i)^(m-1) c_sigma = (sigma i)^m kappa_sigma`, real at even `m`, imaginary at
  odd `m`.)

Equivalently, the statement `c_+ - c_- = i (kappa_+ + kappa_-)` is pure imaginary is **automatic**
from `c_- = conj(c_+)` for any real-valued row and is not a cancellation test. What decides add
against cancel is the coefficient that actually multiplies a nonzero function at each order; at even
`m` it is `(sigma i)^m kappa_sigma`, real and tying. The model names the wrong coefficient, and the
tie (TIE) is precisely the hypothesis under which the contributing coefficients add. So the warning's
premise does not apply, and the radial row is **added**; when `kappa = 0` (section 8) the row is
simply absent. `the_radial_pair_sum_in_both_conventions` and
`the_model_coefficient_is_the_m_one_weight_not_the_contributing_coefficient` together are the
reconciliation.

## 7. The count: the tie parity, not the raw count (obligation for the strategy)

The escalation's strategy is "determine the sign by the direct count of `e - m`, and carry the cancel
branch." The direct count is **even for every note-187 row**, from the displays of note 129 (3),(4):
`(-1/(sigma i))^(j+1)` stands with `B_0^(j+1)` (radial), `(-1/(sigma i))^j` with `B_0^j` (order six,
`A_a`). So `e = m` and `e - m = 0` there. The cancel branch (`e - m` odd) is **not realised**, so
note 187 keeps its argument on `Sigma`.

But the raw count is **not the invariant**, and the escalation's "if `e - m` odd then cancel" is
false as a rule. The right invariant (sibling leaf
[h4-k5-tie-refutation-carried-to-parent](h4-k5-tie-refutation-carried-to-parent.md) section 2) is the
**tie parity** `tau = e + m + mu`, where `mu` is the mirror parity of the row function. A G-row has
pair factor `1 + (-1)^(e+m)` (`mu = 0`); a `sigma`-free even row has `1 + (-1)^(e+m)` for even `m`;
the mirror-odd vector row `g_sigma . B_0^j V` (note 126 (3) / 177 (1)) has pair factor
`1 - (-1)^(e+m)` (`mu = 1`). The program's `the_raw_count_is_not_the_invariant` checks that the same
`e - m` gives opposite verdicts on the two types, and
`tie_parity_is_even_for_every_listed_row` checks `tau` even for every listed display — including the
vector row, whose raw count is `-1`. So the raw-count question `S_count` is a false dichotomy, not a
convention; this leaf confirms the strategy's "`S_count = even`" outcome in its well-posed form.

## 8. The cancel branch and its consequences (carried, not assumed)

Granting the counterfactual `tau` odd:

1. **Every listed row cancels** on `Sigma`, the order-six row included. The order-six fixed
   function's two columns are the **sum** `8 A (n^2 - l^2)` (doubling) or the **difference**
   `16 i A n l` (cancelling). On `Sigma`, `l = 0` or `n = 0`, so `n l = 0` and the cancelling
   coefficient dies; the doubling one survives (`A = N1/2 != 0`). Checked by
   `order_six_pole_doubling_vs_cancelling_on_sigma`. **Consequence (refutation carried):** the claim
   "the order-six pole `8 A (n^2 - l^2)` does not depend on the tie" is **false**; the real value is
   exactly what doubling buys, and the cancelling column gives the purely imaginary `16 i A n l`,
   dead on `Sigma`.
2. **Note 187 sections 3-4 have no argument on `Sigma` through difference 6:** the identity of
   section 3 becomes `0 = const`, and the order-six fifth pole is absent (note 130 section 3 bounds
   the listed rows by difference `6`, so there is no listed term above it — the previous attempt's
   "(2) above difference 6" was a misreading of (2), which *is* the bound `<= 6`).
3. **The first survivor** is `B_0` of a listed function (one more real-time derivative, the same
   division count), carrying the binding `B = z^2/2 - K`, which is `0` at the constant point
   `z^2 = 2K` where note 187 compares poles. Its pole ladder (Lemma PC of
   [h4-k5-tie-first-survivor-pole-ladder](h4-k5-tie-first-survivor-pole-ladder.md)) is inactive
   there. The exact difference is the open step `S_next` of the sibling leaves; this leaf does not
   claim it.

**What the count settles for the parent.** `tau` is even for every listed row, so the cancel branch
is the consequence of a premise that is false and note 187 keeps its argument on `Sigma`, on the
single quadratic `G = F`. This is the realised branch.

## 9. N1 = 0, Wieferich, pole comparison, reality/parity, degenerate launches (not discarded)

* **`N1 = 0`.** Not on `Sigma` (`Sigma` has `N2 = 0` and `N1^2 = 1 - n^2 >= mu`), so `N1 != 0` on the
  apsidal family. The phase `N1 = 0` is note 187's second phase (`U_a`-adjacent): there the
  order-six numerator is `8 i A n l` at `u = i` with the fifth-order pole `n l N2/(4i) != 0` at
  `u = +-i` ([r3-k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md) section 3).
  The order-six contradiction survives there for any radial multiple; the tie is bypassed, not lost.
* **Wieferich primes.** The radial scalar is `kappa_p e_1(t^p)` at a selected prime
  ([r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)). `N1 = 0` and a
  Wieferich prime (`p = 1093` for `alpha = 1/3`) act on the **magnitude** `kappa` only: they scale it
  by a real factor, possibly `0`. Scaling a real `kappa` leaves the tie (TIE) and `c_+ - c_- = i(kappa_+ + kappa_-)`
  purely imaginary; a zero `kappa` is the row being absent, not a phase. Checked by
  `n1_zero_and_wieferich_scale_the_real_signal`. **Consequence (refutation carried):** the round-2
  claim "`c_+ - c_-` is nonzero at all large primes" is **false**; it is replaced by the per-prime
  dichotomy, and the order-six pole is independent of the radial scalar, so note 187 survives it.
* **Pole comparison.** On `Sigma`, `F = G` (`A = C`, `D = -J`), with two simple zeros, neither at
  `u = +-i`, and nonzero cubic, double and order-six-fifth pole coefficients. Section 8 shows the
  order-six fifth pole is the real `8 A (n^2 - l^2)`; the pole comparison
  ([r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)) is a complete
  characteristic-0 hand proof given its textbook lemmas and the Sigma identity. The tie supplies the
  *sign* (`q = 1`); the pole comparison supplies the *nonvanishing*.
* **Reality/parity (the count-free route).** The clock `J` is `T`-even and `O(3)`-invariant, so
  `J_(-p) = J_p o T`
  ([h4-k5-tie-clock-t-even-intrinsic](h4-k5-tie-clock-t-even-intrinsic.md),
  [r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md)); at a symmetric
  launch `T x0 = g x0`, so `J_(-p)(x0) = J_p(x0)` and reality makes the pair `2 J_p(x0)`. The
  complete residue doubles for every order and every derivative count, with no count at all. This
  agrees with `tau` even.
* **Degenerate launches are not discarded.** The tie uses only `D = 0`, `E_2 = 0`, `e_2 = 0`; it
  never uses `nl`, `n^2 - l^2` or the spin, so it holds on the whole apsidal family `Sigma_l u Sigma_n`.
  The degenerate sets that are **not** `Sigma` — `U_a` (`nl -> 0`, `N1 = 0`), `U_b`
  (`n^2 = l^2`, `N2 = 0`) and `U_c` (low-spin plunge) — are named open in H-ROUND3 k5/k9 and are
  **not** discarded here. Checked by `degenerate_launches_use_only_the_sigma_conditions` (the
  degenerate parameters are free).

## 10. Joins made by reading, and sources

* **NF. The homological equation and its bracket rules.** (H) above, with each division by
  `i sigma p`, each outer `Z_2` bracket `-A B_0` (real `B_0`), the residue `f J = Z_0 + M H_1 -
  {Z_0, chi}/f`, and the count "with `k` brackets there are `k` divisions." Notes 126 section 1,
  129 section 2/4, 181 section 2: **read**. The weight (W), the count and the convention agreement
  (C) are **derived and machine-checked** from these rules; the rules themselves, and the chart
  integrality behind them, are the read.
* **ROT. The rotation/weight structure of the row scalars.** The signed factors of a row scalar form
  a monomial in `h_sigma`, `E_sigma`, `e.g_sigma` times a real `sigma`-free constant; no residual
  `sigma`-odd factor. Notes 129 section 7, 130 section 2: **read**. Only the `sigma`-structure is
  used, not the exponents.
* **SIG. The `Sigma` launch conditions.** `r.rdot = 0`, `Y.V = 0`, `N2 = 0`, and `l = 0` or
  `n = 0`, hence `D = q.u = 0`, `E_2 = -v_1 v_2 = 0`, `e_2 = N_2 = 0`. Sigma leaf
  `r2-g6b-sigma-symmetric-set-classification` Theorem 1 and section 5 (proved there from Newton's
  equations, uniqueness and the Gram condition), and notes 186 (1), 187 section 2: **read**.

The three program `sorry` steps are exactly NF, ROT and SIG, one theorem each. Nothing else is a
`sorry`; the weight, the tie, the convention agreement, the count and the reconciliation are all
proved by the prover.

## 11. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-row-sum-convention-unification.chem.py` prints

    weight (sigma i)^(-m) DERIVED from the homological equation: Done
    the two conventions agree; the signed reading is refuted: Done
    the three ties on Sigma and (TIE): Done
    the count: tie parity even; the raw count is not the invariant: Done
    cancel branch, N1 = 0, Wieferich, degenerate launches: Done
    three reads (NF, ROT, SIG) reported as sorries: Done

and reports `not finished (19 theorems; resting 3 on sorry)`, exit 0. `uv run chemlean --sorries`
lists exactly three steps, one per theorem: **NF** (`homological_equation_of_note_126`), **ROT**
(`rotation_weight_argument_for_the_signed_factors`), **SIG**
(`sigma_classification_and_the_three_ties`). `uv run ruff check` and `uv run ruff format --check`
pass on the file (`All checks passed!`, `1 file already formatted`).

The program checks, in exact `Q(i)` and no float: the weight (W) from the residue of (H)
(`the_weight_is_sigma_i_to_the_minus_m_on_the_real_B0`); the refutation of the signed-derivative
reading (`the_signed_derivative_reading_is_a_different_weight`); the convention agreement (C)
(`the_two_conventions_agree_on_every_row`); the radial pair sum (R)
(`the_radial_pair_sum_in_both_conventions`); the reconciliation (D)
(`the_model_scalar_difference_is_i_times_the_real_pair_sum`, and that the model's `c_sigma` is the
`m = 1` coefficient while the contributing coefficients are real at even `m`,
`the_model_coefficient_is_the_m_one_weight_not_the_contributing_coefficient`); the three ties and (TIE)
(`signed_inner_factor_ties_exactly_when_D_vanishes`,
`signed_eccentricity_factor_ties_exactly_at_an_apsis`,
`outer_projection_ties_exactly_when_N2_vanishes`, `row_scalar_is_real_and_equal_on_sigma`,
`the_row_scalar_has_no_residual_sigma_odd_factor`); the count
(`tie_parity_is_even_for_every_listed_row`, `the_raw_count_is_not_the_invariant`); the cancel branch
and the degenerate cases (`order_six_pole_doubling_vs_cancelling_on_sigma`,
`n1_zero_and_wieferich_scale_the_real_signal`, `degenerate_launches_use_only_the_sigma_conditions`).
A negative control (flipping a bracket-sign convention, or shifting the tie-parity table by one)
makes the corresponding theorem false, so the checks are load-bearing.

I ran `chemlean` and `--sorries` on this file only, and `ruff check` / `ruff format --check` on the
file. I did not run the full test suite, repo-wide ruff, or `--sorries` on `general_theorem.chem.py`
(full-repo checks belong to the final judge).

## 12. Strict closure verdict, and what this leaf settles

**Strict closure is not met.** NF, ROT and SIG are read from the repository's own notes and the
Sigma leaf, not re-derived against an outside source, and no second agent has checked the argument.
No step of the weight, the two conventions, the tie, the count or the reconciliation is a `sorry`;
`strict_closed` is false only because NF, ROT and SIG are reads and there is no independent check.

**What this leaf settles.** The lemma is answered: (B) the real-time weight `(sigma i)^(-m)` on the
real `B_0` is **derived from the homological equation of note 126 section 1 and the bracket rules of
note 129** — it is not a model — and the signed-derivative reading that would give a spurious sign is
excluded by the reality of `B_0`; (A) `kappa_+ = kappa_-` in `R` on `Sigma` (TIE), with the precise
correction that the radial row's add/cancel is decided by the **weight**, not by "the function parity
alone", and that the correct split-free invariant is the tie parity `tau = e + m + mu`. The exact
model's warning is reconciled exactly: its purely imaginary object is `i` times the real pair sum and
is the `m = 1` coefficient, which multiplies the vanishing odd derivative, while the contributing
(even-`m`) coefficients carry one extra weight factor and are real and tying, so the row adds.

**What it does not settle.** The nonvanishing of the rows (the pole comparison, note 181 section 5),
the transfer of the pole comparison to `F_p` with the bad set `B(A)`, the quantifier (Q-fixed), the
difference-seven independence `IH`, the exact first survivor `S_next`, and the degenerate launches
`U_a`, `U_b`, `U_c` — all open for the reasons recorded in the sibling leaves and
[CORE-H-k5-tie.md](CORE-H-k5-tie.md). A formal obstruction on `Sigma` would refute note 187's
*method*, not the physical orbit statement.

## 13. Files

Wrote only `three_bodies/leaves/h4-k5-tie-row-sum-convention-unification.md` and
`three_bodies/leaves/h4-k5-tie-row-sum-convention-unification.chem.py`. No round-1/2/3 leaf, note,
the main checkout, another worktree, or chemlean was touched. No commit.

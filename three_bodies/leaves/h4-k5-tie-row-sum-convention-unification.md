# h4-k5-tie-row-sum-convention-unification

Leaf `h4-k5-tie-row-sum-convention-unification`, under node k5 (the tie sign, note 187) of
[H-ROUND3.md](H-ROUND3.md). Kind: new-math. Program:
[h4-k5-tie-row-sum-convention-unification.chem.py](h4-k5-tie-row-sum-convention-unification.chem.py).
Second escalation, then a repair round against the independent verdict; it replaces the previous
attempt at the same file.

The lemma (obligation (2) of the k5 audit):

> Reconcile the radial row's doubling (parity route) with the exact finite model's warning
> ([r3-k5-tie-exact-finite-model-check](r3-k5-tie-exact-finite-model-check.md) section 5) that the
> round-2 radial signed-time scalar `c_+ - c_- = -i c (M_p/p) N_1(t^p)` is purely imaginary.
> **(A)** Prove that the row scalar `kappa_sigma` is real and equal for the two signs on `Sigma`
> (`h_sigma`, `E_sigma`, `e.g_sigma` all real and tying), so the radial row's add/cancel is decided
> by the function parity alone and **not** by a sign from an extra derivative in the residue formula.
> **(B)** Either prove the real-time weight `(sigma i)^(-m)` from the homological equation of notes
> 124/126 (**not just a model of it**), or exhibit the failing case.

**Status: reduced, with a correction; `strict_closed = false`.** What this second repair round
settles, and what it does not:

* **(B) is computed from the written homological equation, not derived independently of it.**
  Section 3 iterates the written recurrence `(H)` literally: each step adds one division by
  `i sigma p` and one real `B_0`, and the program accumulates the two counts instead of hardcoding
  the exponent `m`. The `sigma`-dependence `c(sigma)(sigma i)^m` is then sigma-free and real. But `(H)`
  itself, and the bookkeeping "with `k` brackets there are `k` divisions" (join **J3**, still open
  in H-ROUND3 k5 obligation (1)), are the read **NF**. The iteration reproduces the count from the
  written equation; it does not remove the read. So the previous claim "derived, not modelled" was
  too strong, and this round corrects it: the weight is computed from `(H)`, conditional on NF/J3.
* **(A) is proved, but its "so ..." clause is false.** `kappa_+ = kappa_-` in `R` on `Sigma`
  (section 5) is true, and is now checked from the two sets of *signed* factors, with a control
  showing each of `D`, `E_2`, `e_2` is needed. But the radial row's *function* is `sigma`-free and
  even, so its `sigma`-parity is trivial and decides nothing: the radial row's add/cancel is the
  **weight identity** `(sigma i)^(-m)` summed over `sigma` (section 5.3), not the function parity.
  The lemma's phrase "decided by the function parity alone" describes the G-rows (where the function
  carries `G_sigma` and reflects as `Phi_(-sigma)(T) = Phi_sigma(-T)`), not the radial row. The
  exact lemma as stated therefore has a false clause; the corrected statement is what is proved.
  This is disclosed, not hidden.
* **The exact model's warning is reconciled exactly** (section 6): its purely imaginary object is
  the *signed-time coefficient difference* `c_+ - c_- = i (kappa_+ + kappa_-)`, `i` times the real
  pair sum; the real-time row scalar is real; the two conventions are proved to agree (section 4)
  by the chain-rule identity `sigma^(-m) = sigma^m`; and `c_sigma` is the `m = 1` coefficient, which
  multiplies the vanishing odd derivative `[B_0 R^(-1)](e,z) = 0`, while the contributing
  coefficients carry one extra weight factor and are real and tying at even `m`.
* **The margin.** The rows are indexed by three objects, and separating them is the whole answer:
  the **weight** `(sigma i)^(-m)` (computed from the read `(H)`), the **row scalar** `kappa_sigma`
  (real and equal on `Sigma`), and the **signed-time coefficient** `c_sigma = i sigma kappa_sigma`
  (whose difference is the model's imaginary object).

Joins by reading (named `sorry`, one each): **NF** (the homological equation, its bracket rules and
the count J3), **ROT** (the rotation/weight structure of the row scalars), **SIG** (the `Sigma`
launch conditions). No step of the weight, the tie, the convention agreement, the count or the
reconciliation is a `sorry`; `strict_closed` is false because NF/J3, ROT and SIG are reads and there
is no second-agent check. This is a conditional reduction with a correction, not a closure.

## 1. What the previous attempt did, and where this one goes past it

The previous attempt proved the tie `kappa_+ = kappa_-` in `R` on `Sigma` given three reads, and
reconciled the exact model informally, but it left the weight as a **model** of the recurrence: its
program's `_residue` solver encoded an assumed bracket count, and the leaf itself said "the notes
are hand proposals of this repository, read, not re-derived." Its residual was "the derivation of
the weight and count rests on the read recurrence (NF)."

This repair round changes three things the previous attempt got wrong or overclaimed.

1. **It iterates the written homological equation and accumulates the weight** (section 3). The
   earlier program hardcoded the exponent `j+1` in `_residue_weight`, so its check was a
   self-consistency test of an encoded rule. The program now builds the residue by literally
   iterating `(H)` (one `delta^-1` and one outer `-A B_0` per step, the final bracket one more
   `-A B_0`), so the division count and the derivative count are accumulated, and the check also
   verifies they are equal. This reproduces join J3 from the written equation. It does **not**
   remove the read: `(H)` and its bracket-to-(division, derivative) bookkeeping are still NF.
2. **It proves the two conventions agree** (section 4): the real-time weight and the signed-time
   chain rule give the same term, because `(sigma i)^(-m) = sigma^(-m) i^(-m) = sigma^m i^(-m)`. This
   is obligation (1) ("derive the sign in ONE convention") made explicit for the radial row.
3. **It pins the mechanism** (section 5): the tie is decided by the weight (radial row) or by the
   reflection (G-rows), *not* by "the function parity alone," and the count that decides it is the
   **tie parity** `tau = e + m + mu`, not the raw count `e - m`. The vector row of note 126 (3) /
   177 (1) has `e - m` odd and still doubles, which is the sharp witness that the raw count is not
   the invariant; section 7 reconciles its display `(sigma i)^(1-j)` with the generic weight.

The repair round also removes three vacuous checks (section 11): the row-scalar check now compares
the two *signed* factor sets with a necessity control, the degenerate-launch check carries `nl`,
`n^2 - l^2` and the spin freely, and the tie-parity check computes the pair sum from the weight and
the reflection instead of asserting the conclusion.

## 2. Sources, with read status

| Source | Status |
| --- | --- |
| Note 129 sections 1-7 | read in full (the recurrence, the two orders (3),(4), the bracket rules) |
| Note 126 sections 1-2 | read (the homological equation, `B_0`, the bracket and division counts, the `(sigma i)^(1-j)` display, reconciled in section 7) |
| Notes 130 s.1-5, 181 s.2/4/5, 177 s.1 | read (the `A_a`/`B_a` families, the row table, the vector row) |
| Note 187 sections 1-5 | read in full |
| Sigma leaf `r2-g6b-sigma-symmetric-set-classification` s.1-7 | read (Theorem 1, the three ties, the merge) |
| Leaves `r3-k5-tie-exact-finite-model-check`, `-single-convention-derivation`, `-reality-parity-principle`, `-cancel-branch-next-order`, `-radial-scalar-frobenius-join`, `-n1-zero-order-six-audit`, `-wieferich-per-prime-audit`, `h4-k5-tie-refutation-carried-to-parent`, `h4-k5-tie-division-count-rederivation`, `h4-k5-tie-cancel-branch-survivor`, `h4-k5-tie-first-survivor-pole-ladder`, `h4-k5-tie-clock-t-even-intrinsic`, `h4-k5-tie-frequency-swap` | read (statements and arguments) |
| LEAF_B.md H/H6/H7; H-README.md; H-ROUND2.md; H-ROUND3.md | read |
| Notes 74, 122, 124, 127, 128, 185, 186 | only quoted, through the leaves above; nothing rests on them beyond NF and SIG |
| Murray-Dermott; Arnold-Kozlov-Neishtadt; Herman | not read; not used |

No claim rests on a paper seen only quoted. No float is used anywhere; every program check is exact
rational or integer. This repair round read the manifest verdict, the two owned files and the sibling
[h4-k5-tie-division-count-rederivation](h4-k5-tie-division-count-rederivation.md); the note readings
above are as recorded in the earlier rounds and corroborated by the independent verdict.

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

The program's `the_weight_is_sigma_i_to_the_minus_m_on_the_real_B0` does not hardcode the exponent.
It builds `_recurrence_terms` by iterating `(H)` literally: `chi_0 = delta^-1 (1-M)H_1` has one
division and no outer bracket; each step applies one more `delta^-1` and one more outer `-A B_0`;
the final residue bracket adds one more `-A B_0` and no division. Each residue term therefore carries
`divisions = B_0` power `= k+1`, both accumulated, and the check asserts they are equal. For
`k = 0..7` (`m = k+1`), `p in {5,7,11,13,17}` and both outer signs it checks (W):
`c(+1) i^m = c(-1) (-i)^m`, and `c(sigma)(sigma i)^m` is real. This reproduces the count J3 from the
written equation. **The read is `(H)` itself**, including its bracket-to-(division, derivative)
bookkeeping: the iteration computes the weight from `(H)`, and does not derive `(H)`. This is the
precise sense in which (B) is computed from the read homological equation, not independently proved.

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

The row-scalar check is now load-bearing. `kappa_+` and `kappa_-` are computed **separately** from
the two sets of signed factors `h_+, E_+, e.g_+` and `h_-, E_-, e.g_-` (not from the same already-real
inputs): `row_scalar_is_real_and_equal_on_sigma` checks `kappa_+ = kappa_-` real on `Sigma` for a grid
and exponents `a, b, c in 1..2`, and `each_signed_factor_is_needed_for_the_tie` checks that turning on
any one of `D`, `E_2`, `e_2` alone makes the two scalars differ or become non-real. `the_row_scalar_has_no_residual_sigma_odd_factor`
records the remaining substance: a residual `sigma`-odd scalar `sigma^t` (`t` odd) would break the
tie, and no note-187 row carries one — the weight contributes `sigma^(-e) = sigma^e`, which pairs.
This is what makes ROT suffice: only the `sigma`-structure is needed, not the exponents. (ROT itself
remains a read.)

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

**Section 6 does not contradict this.** Section 5.3 sums the two *real-time* signed terms of the
*same* `sigma`-free function; section 6 identifies the exact model's *signed-time coefficient*
`c_sigma` as the `m = 1` coefficient and shows that at `m = 1` its function `[B_0 R^(-1)](e,z)`
vanishes (so the pure-imaginary `c_sigma` multiplies zero), while the contributing even-`m`
coefficients carry one extra weight factor and are real. These are the same statement seen in the
two conventions of section 4, not a competing one: the radial row's add/cancel is governed by the
weight at the orders where the function is nonzero. There is no claim here that the row's residue
is "nonzero exactly when `kappa != 0`"; at `m = 1` it vanishes because `R^(-1)` is even, and the
earlier phrasing that suggested otherwise has been removed.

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
`e - m` gives opposite verdicts on the two types, and `tie_parity_is_even_for_every_listed_row` now
**computes** each listed row's pair sum from the weight `(sigma i)^(-e)` and the reflection
`(-1)^(m+mu)` and checks it equals twice the `sigma = +1` term, with a negative control (shifting
`e` by one makes the pair sum vanish). The displayed `(e, m, mu)` are reads of the sources; the
doubling is computed. So the raw-count question `S_count` is a false dichotomy, not a convention;
this leaf confirms the strategy's "`S_count = even`" outcome in its well-posed form.

**The note 126 (3) vector-row display is reconciled.** Note 126 (3) displays
`(sigma i)^(1-j) g_sigma . v_j` with `v_j = B_0^j V`. Read the weight exponent as `e = j-1` and the
derivative count as `m = j`; then `(sigma i)^(1-j)` is exactly the weight `(sigma i)^(-e)` on
`B_0^j`, i.e. the row `(e, m, mu) = (j-1, j, 1)` of the table. This is the one row where the leaf's
generic form `(sigma i)^(-m)` on `B_0^m` does not have `e = m`: its raw count `e - m = -1` is odd,
but its mirror parity `mu = 1` gives `tau = (j-1) + j + 1 = 2j`, even, so `1 - (-1)^(e+m) = 2` and
it doubles. So the display and the generic weight do not conflict; the exponent `1-j` is the weight
of the mirror-odd vector row, not a different convention. (The reality-parity leaf reads its
division/derivative split slightly differently, `e + m` even; the split is a residual, `tau` is
not, and the row is outside the common class.)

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
  **not** discarded here. Checked by `degenerate_launches_use_only_the_sigma_conditions`: the
  degenerate parameters `nl`, `n^2 - l^2` and the spin are carried freely (they enter none of the
  sigma-dependent parts of the signed factors), the tie is verified for every value, and turning on
  `D`, `E_2` or `e_2` is checked to break it.

## 10. Joins made by reading, and sources

* **NF. The homological equation, its bracket rules, and the count J3.** (H) above, with each
  division by `i sigma p`, each outer `Z_2` bracket `-A B_0` (real `B_0`), the residue
  `f J = Z_0 + M H_1 - {Z_0, chi}/f`, and the count "with `k` brackets there are `k` divisions"
  (join **J3**, still open in H-ROUND3 k5 obligation (1)). Notes 126 section 1, 129 section 2/4,
  181 section 2: **read**. The weight (W) and the convention agreement (C) are **computed and
  machine-checked** from these written rules — the program iterates (H), it does not assume the
  count — but `(H)` and its bracket-to-(division, derivative) bookkeeping, including the chart
  integrality behind them, are the read. The iteration reproduces J3 from `(H)`; it does not
  discharge J3, and this is why `strict_closed` is false.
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
computed and checked by the prover, conditional on the three reads.

## 11. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-row-sum-convention-unification.chem.py` prints

    weight (sigma i)^(-m) computed from the written homological equation: Done
    the two conventions agree; the signed reading is refuted: Done
    the three ties on Sigma and (TIE): Done
    the count: tie parity even; the raw count is not the invariant: Done
    cancel branch, N1 = 0, Wieferich, degenerate launches: Done
    three reads (NF, ROT, SIG) reported as sorries: Done

and reports `not finished (20 theorems; resting 3 on sorry)`, exit 0. `uv run chemlean --sorries`
lists exactly three steps, one per theorem: **NF** (`homological_equation_of_note_126`, including
join J3), **ROT** (`rotation_weight_argument_for_the_signed_factors`), **SIG**
(`sigma_classification_and_the_three_ties`). `uv run ruff check` and `uv run ruff format --check`
pass on the file (`All checks passed!`, `1 file already formatted`).

The program checks, in exact `Q(i)` and no float: the weight (W) computed by **iterating** the
written recurrence (H) and accumulating both counts (`the_weight_is_sigma_i_to_the_minus_m_on_the_real_B0`);
the refutation of the signed-derivative reading (`the_signed_derivative_reading_is_a_different_weight`);
the convention agreement (C) (`the_two_conventions_agree_on_every_row`); the radial pair sum (R)
(`the_radial_pair_sum_in_both_conventions`); the reconciliation (D)
(`the_model_scalar_difference_is_i_times_the_real_pair_sum`, and that the model's `c_sigma` is the
`m = 1` coefficient while the contributing coefficients are real at even `m`,
`the_model_coefficient_is_the_m_one_weight_not_the_contributing_coefficient`); the three ties and
(TIE) (`signed_inner_factor_ties_exactly_when_D_vanishes`,
`signed_eccentricity_factor_ties_exactly_at_an_apsis`,
`outer_projection_ties_exactly_when_N2_vanishes`, `row_scalar_is_real_and_equal_on_sigma` — now
from the two *signed* factor sets — with the necessity control
`each_signed_factor_is_needed_for_the_tie`, and
`the_row_scalar_has_no_residual_sigma_odd_factor`); the count
(`tie_parity_is_even_for_every_listed_row` — the pair sum is **computed** from weight and reflection,
with a parity-shift negative control — and `the_raw_count_is_not_the_invariant`); the cancel branch
and the degenerate cases (`order_six_pole_doubling_vs_cancelling_on_sigma`,
`n1_zero_and_wieferich_scale_the_real_signal`,
`degenerate_launches_use_only_the_sigma_conditions`, with the degenerate parameters free).

The three "checks" the independent verdict called vacuous are repaired: the row-scalar comparison is
no longer computed from the same already-real inputs (it uses the signed factor sets and a
necessity control); the degenerate-launch check no longer sets trivial equalities (it carries `nl`,
`n^2 - l^2` and the spin freely); and the tie-parity check no longer asserts `tau` even (it computes
the pair sum from weight and reflection). Negative controls (flipping a bracket sign, shifting the
tie parity by one, turning on a single launch condition) make the corresponding claims false, so
the checks are load-bearing.

I ran `chemlean` and `--sorries` on this file only, and `ruff check` / `ruff format --check` on the
file. I did not run the full test suite, repo-wide ruff, or `--sorries` on `general_theorem.chem.py`
(full-repo checks belong to the final judge).

## 12. Strict closure verdict, and what this leaf settles

**Strict closure is not met.** NF (including the count J3), ROT and SIG are read from the
repository's own notes and the Sigma leaf, not re-derived against an outside source, and no second
agent has checked the argument. No step of the weight, the two conventions, the tie, the count or
the reconciliation is a `sorry`; `strict_closed` is false because NF/J3, ROT and SIG are reads and
there is no independent check.

**The exact lemma is not proved as stated.** Its clause that the radial row's add/cancel is decided
"by the function parity alone" is false: the radial row's function is `sigma`-free and even, and its
add/cancel is the weight identity `(R)`. The leaf proves the corrected statement. So this is a
reduction carrying a correction, not a conditional proof of the stated lemma. The weight is
computed from the written homological equation, but that equation is the read NF, so (B) is not
proved independently of the read either.

**What this leaf settles.** (B) the real-time weight `(sigma i)^(-m)` on the real `B_0` is
**computed from the written homological equation of note 126 section 1 and the bracket rules of
note 129** by iterating it and accumulating the counts, not by hardcoding the exponent; the
signed-derivative reading that would give a spurious sign is excluded by the reality of `B_0`. The
one read behind this is `(H)` itself, including J3. (A) `kappa_+ = kappa_-` in `R` on `Sigma` (TIE)
is proved, with the precise correction that the radial row's add/cancel is decided by the
**weight**, not by "the function parity alone", and that the correct split-free invariant is the
tie parity `tau = e + m + mu`. The exact model's warning is reconciled exactly: its purely imaginary
object is `i` times the real pair sum and is the `m = 1` coefficient, which multiplies the vanishing
odd derivative, while the contributing (even-`m`) coefficients carry one extra weight factor and
are real and tying, so the row adds. The note 126 (3) display `(sigma i)^(1-j)` is reconciled with
the generic weight (section 7).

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

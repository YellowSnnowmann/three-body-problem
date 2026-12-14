# Independent review: H7 local unit existence

Verdict: **sound as a conditional hand proof of `CNA(W,F) => B2-L`;
`strict_closed = false`.** I found no counterexample and no missing case in the
stated implication. This does not prove CNA for a physical or clock series and
does not close B1, B2, NS, or H7.

## Scope and sources

I read `h7-local-unit-existence.md`, `h7-node-search.md`, and note 125 in full.
I also checked note 186 section 4 and note 181 section 1 against the reciprocal
and order transport in section 6 of the leaf. The standard external algebra and
convergent Puiseux theorem remain read joins, not chemlean-checked facts.

## 1. Completed local structure

The finite-generation and injectivity argument is correct.

* Since `p` is minimal over the nonzero principal ideal `(s)` in a finite-type
  `Q`-domain, `dim R/p=d-1`. The lifted residue transcendence basis gives the
  stated embedding of `k` in `O`, and the residue field is finite over `k`.
  Cancelling the lowest power of `s` and reducing modulo `p` correctly proves
  that `s` is transcendental over `k`. Finiteness of `Frac(R)` over `k(s)` then
  follows from finite generation and equality of transcendence degrees.
* Every prime of `O/sO` corresponds to a prime contained in `p` and containing
  `s`, hence equals the maximal ideal by minimality of `p`. Thus `O/sO` is
  Artinian local. Its maximal ideal is nilpotent, and the finite power
  filtration has finite-dimensional quotients over the residue field, hence
  over `k`. Lifting a finite spanning set and expanding successively gives the
  asserted finite `k[[s]]`-module structure on `B`. The inverse-limit division
  is legitimate because `s` is a nonzerodivisor in the domain `O`.
* The two-coefficient injectivity check also covers `n=0`. Modulo `sB`, the
  condition is `c in sO`, hence `c in pO`. Since nonzero elements of `k` are
  units in `O`, this forces `c=0`. For `n>0`, cancellation of `s^n` in `O` and
  reduction modulo `s` gives the same contradiction. Higher coefficients play
  no role modulo `s^(n+1)`. Therefore `k[[s]]` and then `k((s))` embed as
  claimed.
* A nonzero `x in O` has a minimum polynomial over `k(s)` with nonzero constant
  term. That relation both prevents its image in `B[1/s]` from vanishing and
  displays an inverse there. No separate faithfulness hypothesis is needed.

## 2. From a nonunit to a regular convergent arc

The nonunit argument is sound. Lemma B2-L1 makes `B[1/s]` a nonzero finite
`k((s))`-algebra. A maximal ideal containing a nonunit `F` therefore exists,
and its residue field `L` is finite over `k((s))`. Every element in the image
of `B` is integral over `k[[s]]` by module finiteness.

The field `k` is a finitely generated pure transcendental extension of `Q`.
Choosing algebraically independent complex values for its generators embeds it
in `C`; this requires no reality condition. Fixing `s` extends the embedding to
`k((s))`, and algebraicity allows an extension to `L` inside an algebraic
closure of `C((s))`.

The convergent Puiseux theorem gives one common `s=t^a` on which the finite
coordinate list is convergent. Integrality over `k[[s]]` supplies monic
polynomials with coefficients in `C[[t]]`; comparison of lowest orders excludes
negative powers of `t`. Thus all coordinates, including every adjoined
reciprocal coordinate, are regular.

The all-orders evaluation of `F` is also justified. For each `j`, the tail lies
in `s^jB`, all elements in the image of `B` have nonnegative order, and `F`
maps to zero in `L`. Hence each truncation equals minus a tail of order at
least `aj`, so every coefficient vanishes. This proves exactly the formal
identity `F=0`, not merely convergence to zero or a finite truncation.

## 3. Prepared-tail specialization

Lemma B2-L3 closes the coefficient-specialization gap.

* With `delta=ord P_X(t,y)` and `N>delta`, truncation does not change the
  leading derivative term, and the root condition gives
  `ord P(t,y_0)>=N+delta`. Division by `t^(N+delta)` therefore produces a
  genuine polynomial `Q(t,Z)`, with no negative powers of `t`.
* The constant coefficient `z(0)` is explicitly included in the finitely
  generated algebra. It is not silently obtained from later recursion. The
  linear coefficient at `t=0` is the nonzero `lambda`; all higher Taylor terms
  vanish at `t=0` because `N>delta`.
* Adjoining `lambda^(-1)` makes every later coefficient a finite arithmetic
  expression in earlier coefficients and the fixed input data. Consequently
  all coefficients lie in one finitely generated `Q`-subalgebra of `C`.
* Reduction modulo any maximal ideal preserves `lambda` as a nonzero unit.
  Starting from the reduction of `z(0)`, the same implicit-function recursion
  constructs an exact root in characteristic zero. Reversing the Taylor
  identity gives a root of the full specialized polynomial, not just a root to
  finite order.
* Zariski's lemma makes `S/m` a number field. The nonzero prepared slope also
  prevents the specialized polynomial equation from disappearing, so the
  specialized coordinate is algebraic over that number field's rational
  function field.

Combining the finite generating sets handles all coordinates simultaneously,
including their prepared-tail constants and reciprocal slopes. Polynomial
identities of `W` reduce coefficient by coefficient. The same is true of each
coefficient of `F=0`, since at fixed order it is a finite identity in coordinate
coefficients. The result is precisely an arc forbidden by CNA. This completes
the proof of `(U)` at every chosen minimal prime.

## 4. Reciprocals, orders, and certificates

The transport in section 6 is valid. Regularity of `g` and `u_g`, together with
`g u_g=1`, gives `g(0)u_g(0)=1`; the required nonvanishing therefore survives
both complex extraction and number-field specialization.

For the clock presentation, regularity of `H_c/x_c` and `x_c^2/H_c` gives
`b<=ord H_c<=2b`; in the cited small-variable setup `b>=1`, so the order is
strictly positive. The normalized identity is `U^2+V^2=1`. The two factors
`U(0)±iV(0)` have product one, hence neither vanishes. This proves equal orders
for `h_+`, `h_-`, and `H_c`. After specialization the same regular-ratio and
unit-constant identities prove the same inequalities anew. No real estimate or
positivity argument is being used. The leaf correctly leaves as a presentation
join the requirement that a proposed `W` actually contains all reciprocal and
frame coordinates used by a particular no-arc calculation.

The passage from `(U)` to `(C)` is also correct. Since `s` lies in the maximal
ideal of the Noetherian local ring `O`, its `s`-adic completion is faithfully
flat over `O`, so the displayed ideal membership contracts. Clearing local
denominators gives `h_p notin p`, and the domain argument gives `d_p!=0`. In
the reverse direction, the leaf repairs the ambiguity in `h7-node-search.md`:
`u_0^(-1)=d_p/h_p` belongs to `O`, hence to `B`, so the geometric inverse is
indeed `s`-adically convergent in `B`.

## 5. Real-only premise and case coverage

The example `R=Q[s,x]/(s^2+x^2)`, `F=0` is a valid counterexample to the
real-only weakening. The ring is a one-dimensional `Q`-domain, `s` is nonzero
and nonunit, and `p=(s,x)` is the unique minimal prime over `(s)`. Lowest-order
comparison rules out every nonzero real formal arc with `s=t^a`, while
`x=±it^a` gives complex algebraic arcs. Since `F=0`, unithood and the finite
certificate both fail. Thus the complex quantifier in CNA is essential.

There is no hidden boundedness hypothesis in the extraction or specialization.
The argument applies independently to every `p in Min_R(s)`, and finiteness of
that set supplies a common exponent. The `s=0`, dimension-zero, constant-`s`,
and unit-`s` cases are expressly left to the separate node cases rather than
silently absorbed. No prime or admissible node is dropped from the conditional
statement.

## Status

No mathematical defect requiring a repair was found in `CNA => B2-L`. The proof
is nevertheless hand mathematics with named external joins, so
**`strict_closed = false`** must remain. CNA itself and the per-series `W`
presentation joins remain open; this review supplies no unconditional physical
or clock no-arc theorem.

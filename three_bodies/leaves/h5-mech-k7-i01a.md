# H5 mechanical leaf K7-I01a: the antiderivative behind the turn integral

Leaf of [LEAF_B.md](../../LEAF_B.md), mechanical pass on the K7 direct clock. Serves row
K7-I01 of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md) and section 8 of
[h4-k7-clock-direct-sundman-oscillator.md](h4-k7-clock-direct-sundman-oscillator.md).
Companion program: [h5-mech-k7-i01a.chem.py](h5-mech-k7-i01a.chem.py), which passes
`chemlean` and `chemlean --sorries` with no sorry (3 theorems, 2 resting on their stated
`given` hypotheses).

## 1. The obligation

Let

    F0(u) = u + a*st - b*ct,   du = 1,  da = db = 0,  dst = ct,  dct = -st,

where `st`, `ct` stand for `sin u`, `cos u`. The obligation is the pair

    (D)  dF0/du = 1 + a*cos u + b*sin u,
    (I)  int_0^{2 pi} (1 + a*cos u + b*sin u) du = 2 pi.

(D) is the derivative step that the parent program
`h4-k7-clock-direct-sundman-oscillator.chem.py`
(`turn_integral_of_the_linear_combination`) left to hand; that program checked only the
endpoint arithmetic of (I). (I) is the K7-I01 turn integral itself.

## 2. Statement of what is proved

- **(D) is proved exactly, by the program.** `derivative_of_F0_is_the_integrand` checks
  `change(F0, [(u,1),(a,0),(b,0),(st,ct),(ct,-st)]) == 1 + a*ct + b*st` as an exact rational
  identity. It holds for arbitrary `st`, `ct`; **no Pythagoras is needed** and none is used.
  A second theorem carries the same identity with `st^2 + ct^2 = 1` in force, to record the
  route written in the ledger; the hypothesis is redundant there too.
- **The endpoint arithmetic of (I) is proved exactly, by the program.**
  `F0_at_two_pi_minus_F0_at_zero_is_two_pi` checks
  `F0(2 pi) - F0(0) = 2 pi` from `sin 0 = sin 2 pi = 0`, `cos 0 = cos 2 pi = 1`. The angle
  `2 pi` is carried as a symbolic unknown, not as chemlean's `2 * pi`, which is an inexact
  error ball; the identity is exact for every value of that unknown, so it holds at `2 pi`.
- **(I) follows from (D) by FTC2 and the endpoints.** Given A06 and A15 below, (I) is the
  composition of the two checked facts. This program itself cannot *state* (I): chemlean has
  no term former for a definite integral.

Status: **(D) closed exactly; (I) closed modulo the two joins A06 and A15.** Both joins are
existing dependencies of K7-I01 named in the ledger, not new assumptions.

## 3. Proof

### 3.1 The derivative step (D)

The rate list declares `u` as the variable (`du = 1`), `a` and `b` as fixed (`da = db = 0`),
and the templates `st`, `ct` as the sine and cosine of that same `u` (`dst = ct`,
`dct = -st`). The chain rule that `change` applies is exact and total on formulas in
unknowns, so

    d/du (u + a*st - b*ct)
      = 1 + a*(dst/du) - b*(dct/du)
      = 1 + a*ct - b*(-st)
      = 1 + a*ct + b*st.

The third line is ordinary arithmetic; `change` produces the second line and `show` checks
the equality of the first and third as a rational identity in the five letters. This is the
whole of (D). It is a formal identity: the only content imported is the declared rates.

### 3.2 The endpoint step

With `F0(u) = u + a*sin u - b*cos u` and the endpoint values

    sin 2 pi = sin 0 = 0,   cos 2 pi = cos 0 = 1,

we have

    F0(2 pi) - F0(0)
      = (2 pi + a*0 - b*1) - (0 + a*0 - b*1)
      = 2 pi.

The program checks this with `2 pi` carried as a symbolic angle, so the cancellation of
`-b*1` against `-b*1` and `a*0` against `a*0` is exact and independent of the value of
`2 pi`. The literal `2 * pi` cannot appear in `show`: chemlean's `pi` is an inexact error
ball, and an equality between two error balls is refused (`their bounds overlap; use
agrees`). Carrying the angle symbolically is not a weakening, because the cancellation uses
no property of the angle beyond that the same one appears at both endpoints; the identity
therefore holds for every angle, `2 pi` included. Nothing is approximated and no case is
dropped.

### 3.3 The integral step (I) from A06 and A15

Assume the two joins of section 4. Then:

1. By A15, `st = sin u`, `ct = cos u` for the angle `u` of the integral, with the derivative
   facts and endpoint values used in 3.1 and 3.2. So `F0` is exactly the displayed function
   of `u`, `sin u`, `cos u`, and (D) says `F0'(u) = 1 + a*cos u + b*sin u` for every `u`.
2. By A06 (FTC2), applied to the C1 function `F0` on `[0, 2 pi]`,

       int_0^{2 pi} (1 + a*cos u + b*sin u) du
         = int_0^{2 pi} F0'(u) du
         = F0(2 pi) - F0(0)
         = 2 pi,

   the last equality being 3.2.

Nothing else is used. In particular, no inequality is weakened and no case is dropped: (D)
and the endpoint identity are exact equalities for all `a`, `b`, and (I) is the FTC2
evaluation of the exact antiderivative.

## 4. Joins made by reading

No program checks these. Both are declared dependencies of K7-I01 in the ledger; this leaf
adds no new join.

1. **J-A15 (trig circle at a symbolic angle).** `st = sin u`, `ct = cos u`, with
   `(sin u)' = cos u`, `(cos u)' = -sin u`, and `sin 0 = sin 2 pi = 0`,
   `cos 0 = cos 2 pi = 1`. chemlean refuses `sin` and `cos` of a symbolic angle (they must
   be taken of an exact number), its `pi` is an inexact error ball, and `turn(share)` is
   exact only at a rational share of a turn, not at `u`. So the identification of the
   letters `st`, `ct` with the sine and cosine of `u` is read, not checked, and a literal
   `2 * pi` cannot be written either. Source: `h4-k7-clock-direct-sundman-oscillator.md` section 12
   and K7-MICRO-LEDGER row K7-A15 (**read**).
2. **J-A06 (FTC2).** For C1 `F0` on `[a,b]`, `int_a^b F0' = F0(b) - F0(a)`. chemlean has no
   term former for an integral, so the equality (I) cannot be written as a formula and the
   application of A06 to `F0` cannot be checked. This is the single step between the checked
   facts 3.1 and 3.2 and the stated integral. Source:
   `h4-k7-clock-direct-sundman-oscillator.md` section 12 and K7-MICRO-LEDGER row K7-A06
   (**read**).

## 5. The precise missing certificate

To make (I) itself machine-checkable, chemlean would need one certificate, not a new
derivative rule: a **definite-integral term former with FTC2**, i.e. a construct that forms
`int_a^b h` for `h` an exhibited formula in unknowns and, given that some exhibited `F` has
`change(F, rates) == h` on `[a,b]`, returns `int_a^b h == F(b) - F(a)`. Equivalently, an
`integral(h, a, b, = F(b) - F(a) using=[change identity and endpoints])` rule. Nothing short
of that reaches (I): `change` is a derivative of a formula, `lasts` and `gronwall` assume a
rate and propagate inequalities, and neither can produce an integral. This is the same
missing certificate recorded as item 1 ("one FTC/Leibniz certificate") in
K7-MICRO-LEDGER's "Smallest missing certificates", and it is a tool boundary, not a missing
case of the proof.

**The obligation is therefore left open only at that boundary.** (D), the hand step the
parent program lacked, is now fully machine-checked; (I) is proved from (D), A06, and A15.

## 6. Sources

- `K7-MICRO-LEDGER.md`: **read**.
- `h4-k7-clock-direct-sundman-oscillator.chem.py`, and its `.md` sections 8 and 12: **read**.
- chemlean `docs/specs/language.md`, the `change` row and the `sin`/`cos`/`pi`/`turn` rows:
  **read**.
- chemlean `src/chemlean/prover.py`, `def change`: **read** (confirms `change` is the exact
  chain rule over declared rates and is total on formulas in unknowns).

No other source was read, and no source is merely quoted. Every number in the program is
exact; no float appears; the program states no `sorry`.

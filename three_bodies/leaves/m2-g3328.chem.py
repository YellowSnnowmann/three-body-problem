"""Leaf m2-g3328: from Bq > 1 and xx*Bq = xx + mm, show xx = mm/(Bq - 1).

Micro-obligation g3328, consumer O1-13 under child O1.  The row is the rearrangement case:
the fixed-point equation xx*Bq = xx + mm is rewritten as xx*(Bq - 1) = mm, and because Bq > 1
makes Bq - 1 > 0 (hence nonzero), dividing by it gives xx = mm/(Bq - 1).

The single step is exactly that: subtract xx from both sides to get xx*(Bq - 1) = mm; note
Bq - 1 > 0 from Bq > 1, so Bq - 1 is nonzero; divide both sides by Bq - 1.

Joins made by reading (no program checks them): none.  The inequality Bq > 1 and the equation
xx*Bq = xx + mm are the micro-implication's own antecedents, not proved or read facts.

Sources: none used.  No paper is quoted or read.
Floats: none.  Every number is a symbolic unknown and every step is exact.

The theorem carries one assumption class: the two antecedents `Bq > 1` and `xx*Bq = xx + mm`.
No hypothesis is added, widened, or dropped, and no case is omitted.
"""

from chemlean import *

Bq = unknown("Bq")
xx = unknown("xx")
mm = unknown("mm")


@theorem
def g3328_xx_is_mm_over_Bq_minus_1():
    """Bq > 1 and xx*Bq = xx + mm give xx = mm/(Bq - 1).

    Hypotheses, exactly those of micro-obligation g3328:
    - `Bq > 1`, so `Bq - 1 > 0` and `Bq - 1` is nonzero;
    - `xx * Bq = xx + mm`, the fixed-point equation.

    Subtracting `xx` from both sides gives `xx*(Bq - 1) = mm`; dividing by the nonzero
    `Bq - 1` gives `xx = mm/(Bq - 1)`.  Every step is exact linear arithmetic over the reals,
    checked for every value of the unknowns.
    """
    with given(Bq > 1), given(xx * Bq == xx + mm):
        return show(xx == mm / (Bq - 1))

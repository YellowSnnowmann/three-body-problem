"""The sign rule for towers, and the step of its induction run on the code itself.

Lemma r2-g10-textbook-sign-tower-induction. See the .md beside this file.

Joins by reading (no program checks them):
  1. The bare induction over levels: "if level 0 is right, and each level l >= 1 is right
     whenever level l-1 is right, then every level is right", with termination because each
     recursive call drops the level by one. Held as the named sorry
     `the_induction_over_levels`. Everything that the step of that induction needs is
     checked below, on the very method bodies of `Tower` in a4-sign-tower.chem.py.
  2. Python semantics: the method bodies of `Tower` do not depend on `l` except through the
     calls at level `l - 1` and the stored radicand `self.z[l]`. So running a body with stubs
     at level l-1 is the step for that l. We run it for l = 1 to 5; the text of the body is
     the same for every l >= 1 (read from the source).
  3. `s` stands for sqrt z with z > 0: the facts used are s > 0 and s^2 = z. Textbook.
  4. Every stored radicand z[l] has a value > 0: `Num.sqrt` appends a level only after the
     sign of the radicand, computed at a lower level, is +1 (read from the source; it uses
     the induction itself at that lower level, so it is part of join 1).
Sources: a4-sign-tower.md sections 2 to 4 and a4-sign-tower.chem.py, read in full by the
author. No outside source. No float run.
"""

from fractions import Fraction as Q

from chemlean import *

tower = use("a4-sign-tower")
Tower = tower.Tower

x, y, z, s = unknown("x"), unknown("y"), unknown("z"), unknown("s")
a0, a1, b0, b1 = unknown("a0"), unknown("a1"), unknown("b0"), unknown("b1")
LEVELS = range(1, 6)


def holds(v, sg):
    """The claim 'the sign of v is sg' as a chemlean comparison."""
    return v > 0 if sg > 0 else (v < 0 if sg < 0 else v == 0)


# ---------------------------------------------------------------- the table, over real unknowns


@theorem
def the_conjugate_product_is_the_norm():
    """(x + y s)(x - y s) = x^2 - y^2 z when s^2 = z."""
    with given(s**2 == z):
        return show((x + y * s) * (x - y * s) == x**2 - y**2 * z)


@theorem
def same_signs_or_a_zero_give_that_sign():
    """Rows 1 to 4 of the table, when not both are 0."""
    with given(s > 0, x >= 0, y > 0):
        a = show(x + y * s > 0)
    with given(s > 0, x > 0, y >= 0):
        b = show(x + y * s > 0)
    with given(s > 0, x <= 0, y < 0):
        c = show(x + y * s < 0)
    with given(s > 0, x < 0, y <= 0):
        d = show(x + y * s < 0)
    with given(s > 0, x == 0, y == 0):
        e = show(x + y * s == 0)
    return a and b and c and d and e


@theorem
def opposite_signs_follow_the_norm():
    """Rows 5 and 6: x > 0 > y gives sg N; x < 0 < y gives -sg N. Three cases on N each."""
    n = x**2 - y**2 * z
    base = [s > 0, s**2 == z]
    ok = True
    for sx, ex_x in ((1, 1), (-1, -1)):
        for sn, ex_n in ((1, 3), (-1, 1), (0, 2)):
            # example point: z = 4, s = 2, y = -sx, x = sx * ex_n
            ex = [x == sx * ex_n, y == -sx, z == 4, s == 2]
            with given(*base, holds(x, sx), holds(y, -sx), holds(n, sn), example=ex):
                ok = show(holds(x + y * s, sx * sn)) and ok
    return ok


# ---------------------------------------------------------------- the code, run with stubs below


class SignStub(Tower):
    """A tower whose level l-1 answers signs from a preset table.

    Level l runs the real body of `Tower.sign`. The arguments x, y are the strings 'x', 'y',
    and `norm` gives the string 'N', so the preset says the sign of x, y and N at level l-1.
    """

    def __init__(self, level, preset):
        super().__init__()
        self.level, self.preset, self.asked = level, preset, []

    def sign(self, l, a):
        if l == self.level - 1:
            self.asked.append(a)
            return self.preset[a]
        return Tower.sign(self, l, a)

    def norm(self, l, a):
        assert l == self.level and a == ("x", "y")
        return "N"


def the_code(level, sx, sy, sn):
    """What the body of `Tower.sign` at `level` returns, and whether it asked for N."""
    t = SignStub(level, {"x": sx, "y": sy, "N": sn})
    out = Tower.sign(t, level, ("x", "y"))
    return out, "N" in t.asked


@theorem
def the_code_of_sign_returns_the_true_sign():
    """For each of the 27 sign triples of x, y, N, the body of `Tower.sign` returns sg(x + y s).

    The facts about x, y, N are the true signs at level l-1 (the induction hypothesis). The
    triples that the code never reaches with N (it does not ask) need no N. Inconsistent
    triples, such as sx = 0, sy = + and N > 0, are shown with no example: they are vacuous.
    The exhaustive loop is over all 27 cases; it is not a sample.
    """
    n = x**2 - y**2 * z
    ok = True
    for level in LEVELS:
        for sx in (-1, 0, 1):
            for sy in (-1, 0, 1):
                for sn in (-1, 0, 1):
                    out, asked = the_code(level, sx, sy, sn)
                    if out not in (-1, 0, 1):
                        return False
                    if level > 1:
                        # the same body; it must give what level 1 gave, which is shown below
                        if (out, asked) != the_code(1, sx, sy, sn):
                            return False
                        continue
                    facts = [s > 0, s**2 == z, holds(x, sx), holds(y, sy)]
                    if asked:
                        facts.append(holds(n, sn))
                        # only opposite nonzero signs ask for N; examples are as above
                        ex = [x == sx * {1: 3, -1: 1, 0: 2}[sn], y == sy, z == 4, s == 2]
                    else:
                        if sn != 0:
                            continue  # N not asked: one value of sn covers the case
                        ex = [x == sx, y == sy, z == 4, s == 2]
                    with given(*facts, example=ex):
                        ok = show(holds(x + y * s, out)) and ok
    return ok


@theorem
def the_code_asks_for_n_only_on_opposite_signs():
    """The body asks for the sign of N exactly when x and y have opposite nonzero signs."""
    for level in LEVELS:
        for sx in (-1, 0, 1):
            for sy in (-1, 0, 1):
                for sn in (-1, 0, 1):
                    _, asked = the_code(level, sx, sy, sn)
                    if asked != (sx * sy == -1):
                        return False
    return True


class ValueStub(Tower):
    """A tower whose level l-1 holds real unknowns, with + - * of unknowns.

    Level l runs the real bodies of `Tower.add`, `neg`, `mul`, `norm`, `zero`.
    """

    def __init__(self, level):
        super().__init__()
        self.level = level
        self.z = [None] * level + [z]

    def _low(self, l):
        return l == self.level - 1

    def add(self, l, a, b):
        return a + b if self._low(l) else Tower.add(self, l, a, b)

    def neg(self, l, a):
        return -a if self._low(l) else Tower.neg(self, l, a)

    def mul(self, l, a, b):
        return a * b if self._low(l) else Tower.mul(self, l, a, b)

    def zero(self, l):
        return 0 if self._low(l) else Tower.zero(self, l)


def value(p):
    return p[0] + p[1] * s


@theorem
def the_code_of_add_neg_mul_norm_keeps_values():
    """At each level, with the level below right on values, the bodies are right on values.

    a = a0 + a1 s and b = b0 + b1 s. The checks are polynomial identities given s^2 = z.
    The norm is an element of level l-1, whose value is x^2 - y^2 z.
    """
    ok = True
    for level in LEVELS:
        t = ValueStub(level)
        a, b = (a0, a1), (b0, b1)
        with given(s**2 == z):
            ok = show(value(Tower.add(t, level, a, b)) == value(a) + value(b)) and ok
            ok = show(value(Tower.neg(t, level, a)) == -value(a)) and ok
            ok = show(value(Tower.mul(t, level, a, b)) == value(a) * value(b)) and ok
            ok = show(value(Tower.zero(t, level)) == 0) and ok
        ok = show(Tower.norm(t, level, (x, y)) == x**2 - y**2 * z) and ok
    return ok


# ---------------------------------------------------------------- the lemma text with z >= 0 is false


@theorem
def a_zero_radicand_breaks_the_table():
    """With z = 0 the root is s = 0, and the row 'x = 0, y = +' gives + while the value is 0.

    So the table, and the code, need z > 0. The code never builds such a level: `Num.sqrt`
    returns the constant 0 when the radicand has sign 0. This forces one here by hand.
    """
    t = Tower()
    t.z.append(Q(0))
    code_says = t.sign(1, (Q(0), Q(1)))
    true_value = Q(0) + Q(1) * 0  # s = sqrt 0 = 0
    return code_says == 1 and true_value == 0


@theorem
def sqrt_of_zero_adds_no_level():
    t = Tower()
    r = tower.Num.const(t, 0).sqrt()
    return t.top == 0 and r.l == 0 and r.sign() == 0


# ---------------------------------------------------------------- the induction itself


@theorem
def the_induction_over_levels():
    """For every tower built by `Num.sqrt`, and every element of level n, `Tower.sign` is right.

    Base: level 0 is a Fraction, and `(a > 0) - (a < 0)` is its sign. Step: the three
    theorems above, run on the real method bodies, with the induction hypothesis at level n-1
    as the given facts; join 4 gives z > 0. Termination: every call drops the level by 1.
    """
    step = [
        the_code_of_sign_returns_the_true_sign(),
        the_code_asks_for_n_only_on_opposite_signs(),
        the_code_of_add_neg_mul_norm_keeps_values(),
    ]
    return all(step) and sorry(
        "induction on the level n over nested pairs, with termination by level;"
        " chemlean has no induction over a data structure"
    )


@main
def report():
    print("table, sign body, value bodies checked; induction over levels is a named sorry")
    for sx in (-1, 0, 1):
        print(" ".join(f"{the_code(1, sx, sy, 0)[0]:+d}" for sy in (-1, 0, 1)), "  (sx =", sx, ", N = 0)")

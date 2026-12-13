"""FTC part 1 for the K7 clock (ledger row K7-A05): the obligation, and the tool boundary.

The obligation, stated in h5-mech-k7-a05.md, is: if h is continuous on an interval I and a is in
I, then H(x) = int_a^x h(t) dt is C^1 on I and H'(x) = h(x).

chemlean cannot state it, so this program cannot prove it.  The language has atoms of exactly
three kinds -- unknown, root, inverse -- and formulas that are exact polynomials in them.  There
is no term former for an integral, no function type, and no interval or continuity predicate.
The `sorry` below is the whole obligation, not a reduction and not a special case.

What the program does check is the boundary that makes the `sorry` unavoidable: no surface name
denotes an integral, the certificate reader refuses an integral atom, and `change` is the chain
rule along declared rates, so declaring H' = h would assume the conclusion.  It also checks the
surface and the atom reader for the other two missing pieces: no name offers a function, an
interval or a continuity predicate, and the reader refuses such atom kinds.

Joins made by reading, which no program here checks.  That the fragment's atoms are exactly the
three kinds and its formulas are polynomials, and that there is no function sort, no interval or
set sort and no predicate over a function, are read from `certificates.py` (`_read_atoms`,
`_polynomial`, `_STEPS`, `_check`) and `docs/specs/language.md`; the program witnesses the atom
kinds it is handed and the surface names, not the whole of what the fragment can express.  That
the library `integral` in `src/lib/foundations/calculus.chem.py` is a Taylor-series numerical
routine, not an exact identity, is read and not used as proof.  No paper was read and nothing
rests on one.  No float is used.

Every number here is exact.  No float, no new rule, no claim bent.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _read_atoms

INTEGRAL_NAMES = ("integral", "integrate", "antiderivative", "quadrature", "primitive")
FUNCTION_NAMES = (
    "Function",
    "Interval",
    "Set",
    "Continuous",
    "continuous",
    "interval",
    "domain",
    "Domain",
)


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


@theorem
def ftc_part_1_is_the_open_obligation():
    """If h is continuous on I and a in I, then H(x) = int_a^x h(t) dt is C^1 with H' = h.

    The statement needs a function h, an interval I, a continuity hypothesis and the term
    int_a^x h.  The proof needs the FTC-1 certificate.  Neither exists in chemlean, so the row
    stays open and this is the named `sorry`.
    """
    return sorry(
        "FTC part 1: H(x) = int_a^x h(t) dt is C^1 with H'(x) = h(x) for continuous h on I; "
        "chemlean has no integral term former, no function type and no continuity predicate, "
        "so the statement cannot be written, let alone proved"
    )


@theorem
def there_is_no_integral_name_to_call():
    """No name on chemlean's surface denotes an integral."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in INTEGRAL_NAMES)


@theorem
def the_atom_reader_refuses_an_integral_atom():
    """The certificate reader accepts unknown and root, and refuses an integral atom."""
    read = _read_atoms([{"name": "a"}, {"root": [["1", []]]}])
    refused = _message(lambda: _read_atoms([{"integral": []}]))
    return [atom.kind for atom in read] == ["unknown", "root"] and (
        "nothing is known of atoms of the kind integral" in refused
    )


@theorem
def no_function_interval_or_continuity_name_is_offered():
    """No surface name offers a function, an interval or a continuity predicate.

    This witnesses the names only.  That the fragment cannot express a function, an interval or
    continuity at all is read from `certificates.py` and `language.md`; this is the executable part
    of that read.
    """
    surface = set(chemlean.__all__)
    return all(name not in surface for name in FUNCTION_NAMES)


@theorem
def the_atom_reader_refuses_a_function_or_interval_atom():
    """The reader refuses function, interval and continuity atoms, as it refuses an integral."""
    refused = {
        kind: _message(lambda kind=kind: _read_atoms([{kind: []}]))
        for kind in ("function", "interval", "continuous")
    }
    return (
        all("nothing is known of atoms of the kind" in message for message in refused.values())
        and len(refused) == 3
    )


@theorem
def change_echoes_a_declared_rate_and_derives_no_integral():
    """`change(H, [(H, h)]) == h`: the rate is what was declared, not a derivative of an integral.

    This is the circular step the row must not take.  Declaring H' = h is assuming FTC part 1.
    """
    big_h, small_h = unknown("H"), unknown("h")
    return change(big_h, [(big_h, small_h)]) == small_h

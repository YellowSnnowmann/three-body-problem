from chemlean import *

# Lemma r7-soft-exclusion-impossible.  See r7-soft-exclusion-impossible.md.
#
# JOINS BY READING (no program checks them):
#   J1. That "a measure argument" means: a proof that uses Z only through its Lebesgue
#       measure class. Section 2 of the md makes this exact. The program checks only the
#       counting facts and a tiny exact example.
#   J2. The phase-space dimension count (planar, three bodies): see the md, section 3.
# Sources, NOT READ (named only): Chazy 1922, McGehee 1974, Marchal-Saari 1976.
# Note 143 was read (header); it does not construct Z.

# Dimension count of the planar three-body problem.
POSITIONS = 3 * 2
VELOCITIES = 3 * 2
PHASE = POSITIONS + VELOCITIES  # 12
CENTRE_OF_MASS = 2 + 2  # position and momentum of the centre of mass
REDUCED = PHASE - CENTRE_OF_MASS  # 8
SHELL = REDUCED - 2  # fix E and L: 6
SHELL_MOD_ROTATION = SHELL - 1  # 5
assert (PHASE, REDUCED, SHELL, SHELL_MOD_ROTATION) == (12, 8, 6, 5)

# The shell {E = e, L = l} is one slice of the (E, L) plane. One slice is a null set in the
# plane, but a full slice in itself. Exact toy: the set {(x, y): x = 1/2} is null in the plane
# and holds every point of the slice x = 1/2.
slice_x = exact("1/2")
# (A tautology check only: the toy slice is a rational one. It proves nothing by itself.)


@theorem
def countable_change_keeps_null():
    """Adding or removing countably many points keeps a null set null: a countable set is null.
    The proof is by hand in the md (cover the n-th point by a ball of measure eps / 2^n)."""
    return sorry("countable sets are Lebesgue null: standard, hand proof in the md section 2")


@theorem
def parabolic_escape_exists_on_shell():
    """Z is nonempty on a given shell. Cited (Chazy, McGehee), not read, not shown."""
    return sorry(
        "existence of a no-hit orbit with final zero-speed departure on the shell E=e<0, L=l,"
        " for the fixed masses: Chazy 1922 / McGehee, NOT READ; note 143 does not give it"
    )


@theorem
def parabolic_escape_is_null_in_phase_space():
    """Z (all shells together) is null in the reduced phase space. Cited, not read."""
    return sorry("Marchal-Saari 1976: parabolic escape set has measure zero. NOT READ")

from chemlean import *

# Lemma r2-g1-drift-true-exponent-sharp.  See the .md beside this file.
#
# Scalar arithmetic only. y = S^(-1/2), so 1/S = y^2. S >= 10^12, so y <= 10^-6.
#
# Joins by reading, NOT checked here (each is a hypothesis below or a sorry):
#  J1. Lemma I of s1-spin-and-energy-drift-whole-excursion: on the excursion,
#      v^2 <= v0^2 + 104 y^4 (as 1/R <= 1/S), and a turn forces v0 <= (3/2) y,
#      I2 <= 3.3 y, |h - h0| <= 200 y^3.
#  J2. Theorem B of that leaf (two-sided), itself conditional on its sorry H3.
#  J3. |N'| = |h|/R^2 (vector identity), so |N - N0| <= (|h0| + 200 y^3) I2.

y = unknown("y", above=0)
v = unknown("v", above=0)
v0 = unknown("v0", above=0)
m = unknown("m", above=0)
G = unknown("G", above=0)


@theorem
def speed_cap_on_excursion():
    """v^2 <= v0^2 + 104 y^4 and v0 <= (3/2) y give v <= (152/100) y."""
    with given(y <= exact("1e-6"), v0 <= 3 * y / 2, v**2 <= v0**2 + 104 * y**4,
              example=[y == exact("1e-7"), v0 == exact("1e-7"), v == exact("1e-7")]):
        small = 104 * y**4 <= exact("1/100") * y**2
        sq = v0**2 <= exact("9/4") * y**2
        return show(v**2 <= (exact("152/100") * y) ** 2, using=[small, sq])


@theorem
def i3_lower_constant():
    """Two legs over R in [S, 2S] with |v| <= 1.52 y: I3 >= 2 (3/8) y^4 / (1.52 y) >= 0.49 y^3."""
    with given(y > 0, example=[y == 1]):
        # int_S^{2S} R^-3 dR = (3/8) S^-2 = (3/8) y^4 ; dividing by the speed cap gives the line below
        k = 2 * exact("3/8") / exact("152/100") >= exact("49/100")
        return show(2 * exact("3/8") * y**4 / (exact("152/100") * y) >= exact("49/100") * y**3, using=[k])


@theorem
def direction_change_small():
    """|N - N0| <= 200 y^3 * 3.3 y = 660 y^4 when h0 = 0; then |c - c0| <= 2*660 y^4."""
    with given(y <= exact("1e-6"), example=[y == exact("1e-7")]):
        d = 200 * y**3 * exact("33/10") * y == 660 * y**4
        return show(2 * 660 * y**4 <= 1320 * y**4, using=[d])


@theorem
def net_drift_lower_bound():
    """With m = |mu| e0^2 |c0|, m <= 1, y^2 <= m/10^6, G >= 0.49 y^3 (|c0| - 1320 y^4):
    7.5 |mu| e0^2 G - 3e5 y^5 >= 3 m y^3."""
    c0 = unknown("c0", above=0)
    mu = unknown("mu", above=0)
    e0 = unknown("e0", above=0)
    with given(y <= exact("1e-6"), mu <= 1, e0 <= 1, c0 <= exact("1/2"),
              m == mu * e0**2 * c0, m <= 1, y**2 * 10**6 <= m,
              G >= exact("49/100") * y**3 * (c0 - 1320 * y**4),
              example=[y == exact("1e-7"), mu == exact("1/2"), e0 == exact("1/2"), c0 == exact("1/4"),
                       m == exact("1/32"), G == exact("1e-21")]):
        t1 = 7 * mu * e0**2 * G >= 0 
        a = exact("15/2") * mu * e0**2 * G >= exact("15/2") * mu * e0**2 * exact("49/100") * y**3 * (c0 - 1320 * y**4)
        # 7.5*0.49 = 3.675 ; 3.675 m y^3 - 4851 y^7 - 3e5 y^5 >= 3 m y^3 needs
        # 3e5 y^5 <= 0.6 m y^3 (y^2 <= m/1e6 gives 0.3 m y^3) and 4851 y^7 <= 0.3 m y^3
        b = 300000 * y**5 <= exact("3/10") * m * y**3
        c = 4851 * y**7 <= exact("3/10") * m * y**3
        return show(exact("15/2") * mu * e0**2 * G - 300000 * y**5 >= 3 * m * y**3, using=[t1, a, b, c])


@theorem
def theorem_B_two_sided_input():
    """The two-sided spin estimate (Theorem B) for |s|, including its sorry H3."""
    return sorry(
        "Theorem B of s1-spin-and-energy-drift-whole-excursion, which rests on the note 87 "
        "section 3 averaging remainder (its sorry averaging_remainder_note_87_section_3)"
    )


@theorem
def lemma_I_inputs():
    """J1: v0 <= (3/2) y, v^2 <= v0^2 + 104 y^4, |h - h0| <= 200 y^3, I2 <= 3.3 y, I3 <= 3.3 y^3."""
    return sorry("Lemma I and the bootstrap of s1-spin-and-energy-drift-whole-excursion, by hand there")

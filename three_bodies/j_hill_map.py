"""Ask `j_hill.chem.py` about each of the 195 starts, and write `data/j_hill/table.csv`.

Columns: the start, its class in `what_staying_needs.csv`, K / (the triangle's f), K / (each Euler
f) for body 0, 1, 2 between (the high end of the enclosure, so a number above 1 means "above"),
how many Euler shapes K is above for sure, the pairs that K isolates, the rough and sharp tests of
`tree_who_can_leave`, the best certified circle (pair, s, K / circle number, start ratio, size
bound), whether only the third can be far, and the fate that the long runs gave.
Numbers that are printed as decimals are floats made only to print. Each yes and no is exact.

    nice -n 10 uv run python examples/three_bodies/j_hill_map.py
"""

import csv
import sys
from collections import Counter
from pathlib import Path

import any_start_map
from chemlean.library import check_once

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"


def main():
    """Write the table and print the counts."""
    names = check_once(HERE / "j_hill.chem.py").names
    tree = names["_tree"]
    with (DATA / "what_staying_needs.csv").open(newline="") as file:
        needs = list(csv.DictReader(file))
    with (DATA / "any_start_longer.csv").open(newline="") as file:
        fates = {r["number"]: r["answer"] for r in csv.DictReader(file)}
    out = []
    for row in needs:
        n = int(row["number"])
        drawn = any_start_map.draw("litmas", n)
        st = tree.start(drawn)
        m, g = st.masses, st.g
        sg = names["saddle_signs"](st)
        kl = names["lagrange_number"](m, g)
        above_l = names["spin_number_sign"](st, kl) > 0
        above_rough = names["spin_number_sign"](st, 4 * kl) > 0
        sharp = tree._two_never_leave(st, 0)[0]
        iso = names["isolated_pairs"](sg)
        circle = None
        for i, j in iso or []:
            circle = circle or (i, j, names["hill_circle"](st, i, j))
        cert = None
        for i, j in ((0, 1), (0, 2), (1, 2)):
            c = names["hill_circle"](st, i, j)
            if c:
                cert = (i, j, *c)
        moving0, roots0 = tree._energy_parts(m, st.places, st.velocities, g)
        kf = (
            -2
            * (float(moving0) - sum(float(u) ** 0.5 for u in roots0))
            * float(names["spin_squared"](st))
        )
        w = None
        rec = {
            "number": n,
            "class": row["what is left"],
            "directions": len(drawn[0][1]),
            "K/triangle": f"{kf / float(kl):.4f}",
            "K/euler0": f"{kf / float(sg[0][1]):.4f}",
            "K/euler1": f"{kf / float(sg[1][1]):.4f}",
            "K/euler2": f"{kf / float(sg[2][1]):.4f}",
            "above triangle": int(above_l),
            "euler shapes under K": sum(1 for x in sg if x[2] == 1),
            "undecided euler": sum(1 for x in sg if x[2] == 0),
            "isolated pairs": " ".join(f"{i}{j}" for i, j in iso) or "none",
            "rough test": int(above_rough),
            "sharp test": int(sharp),
        }
        # Shortfall: for each pair, the larger Euler value of its two bodies, over K.
        short = {
            (i, j): max(float(sg[i][1]), float(sg[j][1])) / kf for i, j in ((0, 1), (0, 2), (1, 2))
        }
        best = min(short, key=short.get)
        rec["least shortfall pair"] = f"{best[0]}{best[1]}"
        rec["least shortfall (Euler / K)"] = f"{short[best]:.4f}"
        if cert:
            i, j, s, top = cert
            # w = -E, as a float, only to print the bound
            moving, roots = tree._energy_parts(m, st.places, st.velocities, g)
            bound = float(names["pair_size_bound"](m, i, j, s, g, 1))
            w = -(float(moving) - sum(float(u) ** 0.5 for u in roots))
            rec.update(
                {
                    "circle pair": f"{i}{j}",
                    "circle s": str(s),
                    "K/circle": f"{kf / float(top):.4f}",
                    "start ratio": f"{float(names['ratio_squared'](st, i, j)) ** 0.5:.4f}",
                    "pair size bound": f"{bound / w:.4g}",
                    "only the third is far": int(names["one_far_body_only"](m, i, j, s)),
                }
            )
        else:
            rec.update(
                {
                    k: ""
                    for k in (
                        "circle pair",
                        "circle s",
                        "K/circle",
                        "start ratio",
                        "pair size bound",
                        "only the third is far",
                    )
                }
            )
        a = fates.get(str(n), "")
        rec["fate"] = a if a in ("hit", "leaves", "part", "stay") else ("open" if a else "")
        out.append(rec)
        print(n, rec["euler shapes under K"], rec["circle pair"], file=sys.stderr)
    with (DATA / "j_hill" / "table.csv").open("w", newline="") as file:
        t = csv.DictWriter(file, list(out[0]), lineterminator="\n")
        t.writeheader()
        t.writerows(out)
    print(Counter((r["class"], r["euler shapes under K"], r["circle pair"] != "") for r in out))


if __name__ == "__main__":
    main()

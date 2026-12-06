import csv
import math

with(open("data/round18_results.csv",encoding="utf-8-sig"))as f:
    rows=list(csv.DictReader(f))

def compare(rows, ctrl_col, test_col):
    both = 0
    b = 0
    c = 0
    neither = 0


    for row in rows:
        g0 = row[ctrl_col]
        g1 = row[test_col]
        if g0 == "1" and g1 == "1":
            both += 1
        elif g0 == "1" and g1 == "0":
             b += 1
        elif g0 == "0" and g1 == "1":
            c += 1
        elif g0 == "0" and g1 == "0":
            neither += 1
        else:
            raise ValueError(f"Unexpected value: {g0}, {g1}")   

    n = b + c
    k = min(b, c)
    if n == 0:
        p = 1.0
    else:
        s = sum(math.comb(n, i) for i in range(k + 1))
        p = min(1.0, 2 * s / (2 ** n))
    assert both + b + c + neither == len(rows)
    return b, c, both, neither, p


print("=== Primary & Replication (vs G0) ===")
for g in ["G1", "G2", "G3", "G4", "G5", "G6"]:
    b, c, both, neither, p = compare(rows, "G0改对", f"{g}改对")
    print(f"G0 vs {g} | {b} / {c} / {both} / {neither} | p = {p:.2e}")

print("\n=== Secondary (vs G1) ===")
for g in ["G2", "G3", "G4", "G5", "G6"]:
    b, c, both, neither, p = compare(rows, "G1改对", f"{g}改对")
    print(f"G1 vs {g} | {b} / {c} / {both} / {neither} | p = {p:.2e}")

import csv
import math


def exact_mcnemar_p(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value computed in log-space (overflow-safe)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    log_denom = n * math.log(2.0)
    log_n_fact = math.lgamma(n + 1)
    # Sum P(X = i) for X ~ Binomial(n, 0.5), i = 0..k
    tail_prob = sum(
        math.exp(log_n_fact - math.lgamma(i + 1) - math.lgamma(n - i + 1) - log_denom)
        for i in range(k + 1)
    )
    return min(1.0, 2.0 * tail_prob)


def compare(rows: list[dict], ctrl_col: str, test_col: str) -> tuple[int, int, int, int, float]:
    both = b = c = neither = 0
    for row in rows:
        g0, g1 = row[ctrl_col], row[test_col]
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

    assert both + b + c + neither == len(rows)
    return b, c, both, neither, exact_mcnemar_p(b, c)


def holm_bonferroni(results: list[tuple[str, int, int, int, int, float]], alpha: float = 0.05):
    """Apply Holm-Bonferroni step-down adjustment across a family of tests."""
    m = len(results)
    # Sort indices by raw p-value ascending
    order = sorted(range(m), key=lambda idx: results[idx][5])
    adjusted = [1.0] * m
    passed = [False] * m
    running_max = 0.0
    still_significant = True

    for rank, idx in enumerate(order):
        raw_p = results[idx][5]
        mult = m - rank
        adj_p = min(1.0, raw_p * mult)
        running_max = max(running_max, adj_p)
        adjusted[idx] = running_max
        if still_significant and raw_p <= alpha / mult:
            passed[idx] = True
        else:
            still_significant = False

    return adjusted, passed


def run_family(title: str, rows: list[dict], ctrl_col: str, targets: list[str], alpha: float = 0.05):
    print(f"=== {title} ===")
    results = []
    for g in targets:
        b, c, both, neither, p = compare(rows, ctrl_col, f"{g}改对")
        results.append((g, b, c, both, neither, p))

    adj_ps, passed = holm_bonferroni(results, alpha=alpha)
    for (g, b, c, both, neither, p), adj_p, sig in zip(results, adj_ps, passed):
        tag = "SIG" if sig else "n.s."
        print(
            f"{ctrl_col[:2]} vs {g} | b={b:3d}, c={c:3d}, both={both:3d}, neither={neither:3d} "
            f"| raw p = {p:.2e} | Holm p = {adj_p:.2e} [{tag}]"
        )
    print()


if __name__ == "__main__":
    with open("data/round18_results.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    run_family("Primary & Replication (vs G0)", rows, "G0改对", ["G1", "G2", "G3", "G4", "G5", "G6"])
    run_family("Secondary (vs G1)", rows, "G1改对", ["G2", "G3", "G4", "G5", "G6"])

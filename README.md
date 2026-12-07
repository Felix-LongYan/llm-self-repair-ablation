# Multi-Turn Self-Repair Confound Ablation (Round 18)

Reproducible verification package for a controlled 7-group paired ablation (`1,680` calls across `240` identical Turn-1 error histories on `deepseek-flash`, non-thinking mode, `temperature=1.0`, identical `system_fingerprint`).

## Research Question
In earlier two-turn experiments on a deterministic, zero-luck strategy scenario (warfare and isomorphic business skins), repeating Turn 2 with "no change" allowed DeepSeek (non-thinking) to spontaneously self-repair ~70% of Turn-1 errors, whereas inserting a task-irrelevant neutral message collapsed self-repair to ~10%.  
Round 18 decomposes that neutral message to test whether blocking was driven by: (a) the `"news from afar:"` reporting prefix, (b) an irrelevant event, (c) pure extra text length / unrelated text, or (d) placement at the beginning of Turn 2.

## Summary of Results (`n = 240` paired Turn-1 error histories)

| Group | Turn-2 Insertion | Repaired (`A`) | 2×2 vs. G0 (`b / c / both / neither`) | Exact McNemar `p` vs. G0 | Exact McNemar `p` vs. G1 |
|---|---|---:|---|---:|---:|
| **G0** | None (no-change baseline) | 135 (56%) | — | — | — |
| **G1** | Original neutral message (prefix + event, start) | 13 (5%) | `122 / 0 / 13 / 105` | `3.76e-37` (replicated) | — |
| **G2** | Event only (prefix removed, start) | 37 (15%) | `101 / 3 / 34 / 102` | `1.85e-26` (blocks) | `8.43e-06` |
| **G3** | Irrelevant UI/formatting remark (3 templates, start) | 121 (50%) | `34 / 20 / 101 / 85` | `7.59e-02` (n.s.) | `6.16e-33` |
| **G4** | Prefix only ("no new events" report, start) | 40 (17%) | `96 / 1 / 39 / 104` | `1.24e-27` (blocks) | `4.63e-07` |
| **G5** | Original neutral message moved to end | 95 (40%) | `51 / 11 / 84 / 94` | `2.78e-07` (blocks, milder) | `4.14e-25` |
| **G6** | Length-matched state restatement (start) | 120 (50%) | `32 / 17 / 103 / 88` | `4.44e-02` (n.s., Holm α=0.025) | `1.23e-32` |

*Notes:* `b` = repaired in control only; `c` = repaired in test group only. All five primary comparisons (`G2–G6` vs. `G0`) and five secondary comparisons (`G2–G6` vs. `G1`) use two-sided exact McNemar's tests with Holm–Bonferroni correction.

## Key Takeaways & Scope Limits
- **No significant blocking from length or restatement:** Pure text length, irrelevant UI remarks (`G3`, 50%, `p = 0.076`), and length-matched state restatement (`G6`, 50%, `p = 0.044`, n.s. after Holm α=0.025) did not significantly block self-repair (their ~6 pp gap vs. `G0` is on the same scale as the cross-run drift below).
- **Independent triggers & position effect:** Removing the reporting prefix (`G2`, 15%) or removing the event (`G4`, 17%) each strongly suppressed repair; combining both at the start (`G1`, 5%) was strongest, while moving the message to the end (`G5`, 40%) mitigated but did not eliminate suppression.
- **Cross-run baseline drift:** Under identical prompts and API `system_fingerprint`, `G0` dropped from `167/240` (Round 14) to `135/240` (Round 18, paired `p = 3.3e-06`). Because all 7 groups ran interleaved in the same batch, within-round comparisons remain valid, but absolute rates across dates should not be compared directly.
- **Scope:** Single deterministic rule structure (two story skins), non-thinking mode on `deepseek-flash` (enabling thinking mode saturates this task at 98–100%).

## Quick Reproduction (Zero Dependencies)
Requires Python 3.8+ (standard library `csv` and `math` only):

```bash
python3 mcnemar_round18_felix.py
```

## AI Assistance & Transparency Disclosure
- Experimental design choices, pre-specified criteria (fixed before each run), API execution, and blind extraction spot-checks (`10/10` exact agreement in Round 18) were conducted by Minjian (Felix) Long.
- Prompt-generation, API-runner, and primary summarization/analysis scripts used during data collection were written with AI assistance (Claude). Error-type labels used in the companion Round 17 / Round 18 Block 0 error breakdowns were AI-generated (Claude) and blind spot-checked by me (`8/10` agreement).
- `mcnemar_round18_felix.py` in this repository was written by me in Python (standard library only) to cross-verify all 11 paired 2×2 tables and exact McNemar `p`-values against the primary summary (exact 2×2 and 3-significant-digit match).

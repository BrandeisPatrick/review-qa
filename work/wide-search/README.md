# Wide search, 28 December 2026

| Step | Records |
|---|---|
| Returned (OpenAlex, some arXiv, plus the earlier trial search) | 17,926 |
| After removing doubles | 16,070 |
| After removing data sets, software, errata and similar | 14,794 |
| After removing self-deposits (2,237) and titles not in Latin script (64) | 12,493 |
| Kept after reading titles | 4,476 |
| With an abstract | 4,069 |
| Kept after reading abstracts | 2,747 |

- `title_rules.md`, `abstract_rules.md`: written before screening began.
- `kept_records.csv`: the 2,747 kept records. `priority` 1 means "must be read in full", 2 useful, 3 only to be listed.
- `all_records.csv`: all 16,070 records with what happened to each. `abstract_code` gives the reason letter from `abstract_rules.md`. No abstracts are stored here (they are in the private dataset, see `work/README.md`); the near misses for checkpoint 4 come from here.
- `scripts/`: the code that was run.

Years 2024 to 2026. Screening was done by a smaller Claude model, and the second reader was one too.

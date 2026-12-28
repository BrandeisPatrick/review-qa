# Trial search, 28 December 2026

A rehearsal of the review's search, on titles and abstracts only. It gives rough numbers for the plan. It is not the real search, and nothing here is evidence about any study.

| Step | Records |
|---|---|
| Returned by arXiv, OpenAlex, Crossref and the ACL Anthology | 4,543 |
| After removing duplicates | 3,731 |
| After removing data sets, software, errata and similar | 3,492 |
| Random sample read by title and abstract (seed 20261228) | 150 |
| Kept in the sample: clear 11, unclear 15 | 26 |

- `final_strings.txt`: the exact search strings, all three versions.
- `screening_rules.txt`: the rules written before the sample was drawn. The real rules will be fixed before the real search.
- `records_to_screen.csv`, `sample150.csv`: titles and identifiers only, no abstracts.
- `scripts/`: the code that was run. Paths point to a temporary folder and need changing.

Known limits: one reader (Claude), English strings only; Scopus, Web of Science, DBLP and Semantic Scholar were not searched.

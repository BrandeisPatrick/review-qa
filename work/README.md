# Work and data

`data_list.csv` names every data and result file of this project: where it is, public or private, size and SHA-256. It leaves out itself and this page. Update it when a file changes.

| Where | Holds | Access |
|---|---|---|
| `wide-search/` | the search behind the report: rules, scripts, all 16,070 records with their outcome, the 2,747 kept ones | public |
| `evidence/` | every source with its reading status, and the sources the report cites | public |
| `first-looks/` | small counts made while designing the checkpoints | public |
| `trial-search/` | an earlier, narrower trial search; the wide search started from its records | public |
| Hugging Face dataset `BrandeisPatrick/review-qa-private` | **start here:** eight linked tables in `data/`, described in its data card (copy: `data-card.md`). Also the original files: report, notes, reviews, first plan, raw search answers | private |
| Only on a temporary machine | downloaded papers and web pages, about 2.6 GB. Not saved: they are other people's work and can be fetched again from the links in `evidence/all_sources.csv`. 18 sources have no link, only a description of the place; 3 of these were read in full or in part. The text of 288 papers with an open licence is in the private dataset | will be lost |

No model was trained and no experiment was run, so there are no models and no experiment results.

Python 3 only. The scripts were run in a flat temporary folder, so their paths need changing. In `wide-search/scripts/`: `strings.py` (search words), `openalex_run.py` and `arxiv_run.py` (fetch), `merge.py` (remove doubles), `split.py` (lists for title screening), `stage2.py` (lists for abstract screening), `stage3.py` (counts).

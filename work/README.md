# Work

| Folder | Holds |
|---|---|
| `wide-search/` | the search behind the report: rules, scripts, 2,747 kept records |
| `evidence/` | every source with its reading status, and the sources the report cites |
| `first-looks/` | small counts made while designing the checkpoints |
| `trial-search/` | an earlier, narrower trial search |

Python 3 only. The scripts were run in a flat temporary folder, so their paths need changing. In `wide-search/scripts/`: `strings.py` (search words), `openalex_run.py` and `arxiv_run.py` (fetch), `merge.py` (remove doubles), `split.py` (lists for title screening), `stage2.py` (lists for abstract screening), `stage3.py` (counts).

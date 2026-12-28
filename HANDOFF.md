# Handoff

28 December 2026, 22:25 UTC. The current version is on the branch `main`. The branches `plan-prep` and `curated-data` are older and hold nothing that `main` lacks.

## Where we are
- **The report is finished** and with the owner, not public: how far agents get, from finding a bug to carrying a product on. It cites 93 sources. Two fresh reviewers (both Claude) backed it; one rival study was added afterwards. No person has checked its numbers.
- **A narrow review paper is only proposed.** Its question is in `plan/GOAL.md`, its six checkpoints are in `checkpoints/`. Two critics (both Claude) back them. None has started.
- Nothing is locked, launched or spent.
- Proof: `log/journal.md` says what was done, `log/runs.md` what was run, `work/data_list.csv` where every file is.

- **The data is ready to use:** the private Hugging Face dataset `BrandeisPatrick/review-qa-private` holds eight cleaned and linked tables (sources, findings, corrections, notes, search records, known papers, outside test sets, paper texts). Start with its data card (copy: `work/data-card.md`), which also lists what is missing.

## Open decisions, all the owner's
| Decision | Advice |
|---|---|
| Stay with the report, or go on to the paper? | Stay with the report. The first look suggests 20 to 27 unread success claims per topic, and the paper needs 40 (`checkpoints/3-enough-studies.md`) |
| If the paper: who are the two readers and the third person? | Ask people first. Without them there is no paper (`plan/DESIGN.md`) |
| If the paper: approve `plan/GOAL.md`, `plan/DESIGN.md` and the pass rules | Only after the two answers above |
| May the report become public? | Not before a person has checked its main numbers |

## First next step
Ask the owner: report or paper? The owner wanted to review the decisions of 28 December again, so don't assume an answer.
- **Report:** note it in `log/decisions.md`, mark `plan/GOAL.md` as "not pursued", and stop.
- **Paper:** once the goal, the design and the pass rules are approved in the owner's own words and the readers have agreed, change "draft" and "proposed" to "approved", lock those pages (`AGENTS.md`, drift rule 7) and start with `checkpoints/1-still-open.md`.

## What not to do
- Don't start any checkpoint, not even the free ones, and don't contact readers.
- Don't open the full text of any study marked unread in `work/first-looks/pool_two_topics.csv`. The main result needs studies nobody has read. Reviews are the exception: checkpoint 1 reads them.
- Don't put the report, reviewers' notes, abstracts or anything about the owner's other projects here. Private files go to the private dataset named below.
- Don't push to `main`, open a pull request or rewrite history without the owner's yes. Work on a branch of your own.

## Traps
- The search missed or misplaced half or more of the papers we knew. "We found no rival" is weak evidence until it is repaired; one rival sat unread in our own results.
- arXiv's search service refused most requests, and ACM, IEEE, Scopus and Web of Science were not searched. A close review, PeerJ CS-3695, could not be opened.
- Claude did all the reading. Digits were mostly copied well; meanings were often wrong.
- Read a paper's own page before trusting a note: the notes were not corrected after the reviews, the report was. The known errors are in the dataset's table `corrections`.
- Scripts in `work/` ran in a flat temporary folder; their paths need changing.

## What is running, and what it costs
Nothing. The check for locked pages runs on each push and is free.

## Access needed, by name only
- GitHub: write access to this repository.
- Hugging Face: read access to the private dataset `BrandeisPatrick/review-qa-private`, and write access if private files are to be added. It holds the eight tables, the report, the reading notes, the reviews and the search records with abstracts.
- The owner's private pages show the same report, notes and checkpoint overview. Not needed for the work.
- No Runpod, no paid interface, no other key.

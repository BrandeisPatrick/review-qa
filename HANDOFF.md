# Handoff

28 December 2026, 20:54 UTC. Branch: `plan-prep`, which is also the default branch.

## Where we are
- The report (how far agents get, from finding a bug to carrying a product on) is finished and with the owner, on a private page. Two fresh reviewers backed it; one rival study was added afterwards. No person has checked its numbers.
- Six checkpoints for a possible narrow review paper are written and **proposed**, not approved.
- Nothing is locked, launched or spent. The repository is public, by the owner's choice.

## Next step
Wait for the owner, who reviews the research decisions of 28 December again (see the end of `log/decisions.md`). They decide whether this stays a report or becomes the narrow paper. If they choose the paper: they approve `plan/GOAL.md`, `plan/DESIGN.md` and the pass rules in `checkpoints/` in their own words, and two readers agree to take part. Then change "draft" and "proposed" to "approved", lock those pages and start with `checkpoints/1-still-open.md`.

## What not to do
- Don't start any checkpoint, not even the free ones, and don't contact readers.
- Don't open the full text of any study marked unread in `work/first-looks/pool_two_topics.csv`. The main result needs studies nobody has read. Reviews are the exception: checkpoint 1 reads them.
- Don't put the report or anything about the owner's other projects here.
- Don't push to `main`, open a pull request or rewrite history.

## Traps
- As the search stands, neither topic probably has enough studies (`checkpoints/3-enough-studies.md`). Say so before anyone gives time.
- The search missed or misplaced half or more of the papers we knew. "We found no rival" is weak evidence until it is repaired; one rival sat unread in our own results.
- arXiv's search service refused most requests, and ACM, IEEE, Scopus and Web of Science were not searched. A close review, PeerJ CS-3695, could not be opened.
- Claude did all the reading. Digits were mostly copied well; meanings were often wrong.

## What exists only on a temporary machine
Downloaded papers and abstracts. Both can be fetched again.

## What still runs
Nothing. The lock check runs on each push and costs nothing.

## Access, by name only
- The report, the reading notes behind it, the checkpoint overview and the first plan with its notes: private pages of the owner. Ask them.
- GitHub: this repository. Nothing else is needed.

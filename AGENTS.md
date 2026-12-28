# Instructions for any agent that picks this up

Read in this order: this file, `PROGRESS.md`, `PLAN.md`. That is enough to start.

## What this is
A literature study. It answers: how good are AI agents at each step of software quality work, and what must a person still do? The output is a report for the owner. It may become a review paper later. No goal has been approved, so there is no `GOAL.md`.

## What you may do without asking
- Read, search and take notes.
- Correct or extend the report, the source lists and these files.
- Commit to the branch `plan-prep` and push it.

## Ask the owner first, each time
- Any experiment, test run, model run or paid call. Nothing may be launched yet.
- Spending or renting anything.
- Publishing: the report, a paper, a data set, a model, or any upload of a manuscript.
- Pushing to `main`, opening or merging a pull request.
- Contacting people, opening accounts, accepting terms, deleting what can't be made again.
- Locking a goal. Only the owner approves or changes it, in their own words, and it then goes into `GOAL.md`.

## Rules for the evidence
1. Quote a number only from text you have read, never from an abstract or a summary. Note the table or section.
2. For each number, look for the paper's own caveat, its control and any result that points the other way. Most errors found so far were right digits with a wrong meaning.
3. Never compare numbers across different tests. Compare only inside one study.
4. Mark who stands behind each study: **Outside** (they neither made nor sell what they score), **Stake** (an author's company sells AI models, coding agents or tests of them), **Own** (they score their own tool, method or company).
5. Mark old models as old. State which model and which month.
6. Claude did the search and the reading, and Claude is among the agents studied. Say so wherever results are shown, and don't let Claude alone judge Claude.
7. If a site refuses you, stop and log it. Don't work around it. Don't pretend to be a browser.
8. Report failures and slips in `LOG.md`.

## Reviews
Before the owner sees a result, two fresh reviewers check it: one as a product builder, one as a researcher. They get the question and the work, not your opinion. Fix what is valid, say why you rejected the rest, and let them look again.

## Privacy
This repository is public. Keep out: passwords and keys, the owner's personal details, their answers and ratings, their other projects, private notes, and the report itself until the owner agrees to publish it. The reading notes and the report are in the owner's private pages; ask them for access.

## When you finish a step
Update `PROGRESS.md`, add one dated line to `LOG.md` (UTC), commit and push. This machine can be wiped at any time.

## Tools
Python 3 only. In `wide-search/scripts/`: `strings.py` (search words), `openalex_run.py` and `arxiv_run.py` (fetch), `merge.py` (remove doubles), `split.py` (lists for title screening), `stage2.py` (lists for abstract screening), `stage3.py` (counts). They were run in a flat temporary folder, so paths need changing.

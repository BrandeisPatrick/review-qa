# Rules for any agent that works here

Read this, then `HANDOFF.md`, `plan/GOAL.md` and the page of the checkpoint you work on. Each fact stands in one place only: link to it, don't copy it.

The owner's research skill, `.claude/skills/research/SKILL.md`, says how a project runs from idea to paper. Follow it; where it and this page differ, this page wins. It asks for private repositories by default; the owner chose to make this one public.

## Drift rules
1. Only the owner changes the question, the words that define it, a pass rule, the data that counts, or the budget.
2. If the work needs such a change: stop and ask. On a yes, keep the old page beside the new one with its version number, for example `plan/GOAL-v1.md`, and add a line to `log/decisions.md`. On a no, go back to the old one. Steps and tools may change without a yes, with the reason in `log/decisions.md`.
3. Results seen before a goal change are only hints. They can't confirm the new goal.
4. Reread `plan/GOAL.md` before each checkpoint.
5. At each checkpoint a fresh agent sees only `plan/GOAL.md` and that checkpoint's page with its result. It answers: does this still answer the question? Was a question, rule, data set or budget changed on the way? Then it writes go, change or stop. The agent that did the work never judges it. Because the judge sees nothing else, the result must state every earlier change that affects it, such as a dropped question.
6. After each checkpoint a fresh agent takes over from this repository alone. If it can't, the handoff is repaired before anything else.
7. Once the owner approves a page, lock it: run `python3 .github/check_locks.py lock <page>` and commit the line it adds to `plan/locks.txt`. On checkpoint pages only the part above "Result" is locked, so change the Status line before locking and write progress under Result.
8. The check runs free on every push and flags edits to locked pages and to old log entries. It flags, it can't prevent, and it can't tell who wrote an acceptance. A flag is cleared only by the owner's yes, noted at the end of `log/decisions.md` on a line of its own that starts with `ACCEPTED BY OWNER <commit>`.

## Ask the owner first, each time
- Any experiment, test run, model run or paid call; spending or renting anything.
- Publishing a report, paper, data set or model; uploading a manuscript.
- Pushing to `main`, opening or merging a pull request.
- Contacting people, opening accounts, accepting terms, deleting what can't be made again.

Reading, searching, taking notes and correcting mistakes need no yes, within what `HANDOFF.md` rules out. Commit to a working branch of your own and push it; it goes onto `main` only with the owner's yes. Never rewrite history.

## Rules for the evidence
1. Quote a number only from text you have read, never from an abstract or summary. Note the table or section.
2. For each number, look for the paper's own caveat, its control, and any result that points the other way. Most errors so far were right digits with a wrong meaning.
3. Never compare numbers across different tests. Compare only inside one study.
4. Mark who stands behind each study: **Outside** (they neither made nor sell what they score), **Stake** (an author's company sells AI models, coding agents or tests of them), **Own** (they score their own tool, method or company).
5. State which model and which month. Mark old models as old.
6. Claude did the search and the reading, and Claude is among the agents studied. Say so wherever results are shown, and don't let Claude alone judge Claude.
7. If a site refuses you, stop and log it. Don't work around it. Don't pretend to be a browser.
8. Report failures and slips in `log/journal.md`.

## Before the owner sees a result
Two fresh reviewers check it. They get the question and the work, not your opinion. Fix what is valid, say why you rejected the rest, and let them look again.

## Privacy
This repository is public. Keep out: passwords and keys, the owner's personal details, answers and ratings, their other projects, private notes, reviewers' full notes (a short summary in the log is fine), and the report until the owner agrees to publish it. There is one repository per project; private files go to the private Hugging Face dataset named in `HANDOFF.md`, which stays private.

## Layout
Every research repository of the owner has the same layout, shown in the skill. No folders inside `plan/`, `checkpoints/`, `log/` or `paper/`. Old drafts are deleted, not kept beside the current page; the git history has them.

## When you finish a step
Add one dated line (UTC) at the end of `log/journal.md`, update `HANDOFF.md`, commit and push. The machine can be wiped at any time. Pages in `log/` only grow at the end.

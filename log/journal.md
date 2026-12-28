# Log (times in UTC)

## 2026-12-28
- 01:38 Start of the planning stage. Only reading, searching and checks that a tool opens. No model runs, no spending.
- 01:45 Downloaded 12 arXiv papers and two published reviews (MDPI Electronics 15(18):4059; Frontiers in Computer Science 2026.1936730).
- 01:50 The SBC mapping study was identified: "LLM-Based Usability Inspection: A Systematic Mapping of Automation Strategies, Evidence, and Validation Practices", ISE 2026, DOI 10.5753/ise.2026.32618. Its page opened; only the abstract could be read. The PDF link returned the landing page.
- 02:00 Twelve parallel reading and search tasks started.
- 01:46 Six papers comparing a model with people on usability were read in full. No ordinary checker was run in any of them.
- 01:47 The replication package of arXiv 2411.00634 (figshare) could not be opened: bot check. Not worked around.
- 01:49 Four posts by MeasuringU could not be opened: bot check. No number from them will be quoted until a person has read them.
- 01:49 Found a contradiction inside arXiv 2612.36825: Table 14 credits the checker with defect FOR-A3 and not BKG-A1; Table 15 shows the reverse. Checked against the PDF.
- 01:50 Eleven bug-finding benchmarks read. None has a human-tester arm or an ordinary tool as a rival.
- 01:50 The SBC mapping study was opened through the conference's own site and read in full.
- 01:51 PeerJ CS-3695, the nearest review on functional GUI testing, is still unread: the site refuses automated access.

- 02:27 UTC. Trial search finished. 3,492 records to screen after duplicates and non-papers; 26 of a random 150 kept. A narrow rule (found, missed or false reports against a list, people or a tool) would leave about 116 (50 to 265). That rule was written after seeing the sample, so it is a guess until fixed. The first string found 13 of 16 known papers; the second, not tuned on them, 75 of 99 further known papers; the last, tuned on both, 106 of 115.
- Slip: two arXiv jobs overlapped for a few minutes, against that site's one-at-a-time rule. Stopped; no data affected.

- Correction: the entry timed "02:00 Twelve parallel reading and search tasks started" has a wrong time. It was about 01:42.
- 02:36 UTC. A fresh checker compared about 60 study figures in the draft plan with the papers. One was wrong: the best single panel in arXiv 2612.36825 found 21 of 60, not 15 (15 is one agent repeated). Several table labels did not say when a tool was the authors' own. All fixed. The results table now shows every fully read study that prints a share for both sides, not a selection.
- 02:36 UTC. Two independent critics started. They see only the draft goal and the plan.

- 02:48 UTC. First review round. Both critics said "back after fixes". They are fresh Claude sessions, so not independent of Claude. Shared critical points: say on page one that a firm answer is unlikely; the rule for "not better" was unsound; results for one average person were missing from the table; the human check was too weak; too many papers may stay closed. I checked their factual claims in the papers and they were right.
- Changes: new rule based on one vote per problem list and an exact range for the middle gain; success no longer counts side questions as the answer; the owner grades 8 studies and checks key numbers; a stop rule for closed papers. Two entries in the map of studies were wrong and are corrected.
- Free copies: an open index lists a legal free copy for 20 of the 26 kept trial papers, not only the 6 on arXiv.
- Tried on the 20 studies read so far, the new rule gives no job a verdict.
- 02:48 UTC. Second review round started.

- 02:54 UTC. Rounds two and three: both critics again said "back after fixes". Main points: my trial of the new rule broke the rule in agents' favour (corrected; still no job gets a verdict); makers' tests could still decide a verdict; users score 100% by definition when their own findings are the list; the early stop is likely and page one had to say so; three of the four false-alarm studies ran on Claude models. All fixed. Final check started.

- 02:55 UTC. Fourth check: both critics back the plan. Same scores from both, out of 5: new 3, sound 4, clear 4, fit 4. Both are Claude, so this is not an outside opinion.
- 02:55 UTC. Plan delivered to the owner as a private page. The hourly check is turned off. Work stops here until the owner approves the goal in their own words. No goal is locked, no experiment run, nothing rented or spent.

- 04:57 to 05:05 UTC. The owner changed the aim: no paper plan for now, but a report on how far agents get from finding a bug to carrying a product on. The earlier plan is parked. The hourly check was turned on again.
- 05:05 to 05:35 UTC. Wide search and screening, then reading by step. Counts are in `wide-search/README.md` and `PROGRESS.md`.
- About 05:35 UTC. First full draft of the report. Two fresh reviewers (a builder's view and a researcher's view, both Claude) said no. About 170 numbers were compared with the papers: nearly all digits were right, but several meanings were wrong. Examples: an average shown as a best result; a label "4,068 bugs" where the test used 684; a rule "stop after three repair rounds" that had no source; results that pointed the other way left out.
- 05:43 UTC. All of these corrected, five missed papers read in full and added. Second review started.
- Slip: the search scripts sent a browser's name to arXiv and OpenAlex instead of an honest client name. Corrected in the copies here; found only afterwards.
- 05:45 UTC. The owner asked for the plan, instructions and progress to be kept here so that any agent can take over, and for nothing to be launched. Added `AGENTS.md`, `PLAN.md`, `PROGRESS.md`, the wide search and the source lists.
- 05:49 UTC. Second review came back: both reviewers still said no. Worst points: the most relevant study (arXiv 2611.24924) was told too weakly, since its agents did choose what to build; a 53% figure for fresh reviewing agents was described as self-review; the suggested working loop asked for "done when" lines before choosing the feature. All corrected, plus a section on the latest progress. Last check started.
- 05:52 UTC. Last check: one reviewer found that the new section on progress drew a wrong conclusion ("building jumped, carrying on barely moved"). The first test also measures carrying on, and the same paper shows adding a feature rising from 51% to 89%. The section now says: fast on two tests, almost none on a third, and that the tests can't be compared. Both reviewers then backed the report. It was given to the owner as a private page. The hourly check is off.
- 06:02 UTC. The owner asked for checkpoints like those of a real lab. While designing them a missed rival turned up: arXiv 2610.27610, an audit of 114 studies on agents that improve themselves. It was in our own search results, unread. Read in full now, added to the source lists and to the owner's report.
- 06:05 to 06:20 UTC. First looks for the checkpoints, reading only (see `runs.md`). Two unwelcome findings: the search had found and sorted correctly only 15 of 51 known papers on noticing and 40 of 84 on carrying on; and as it stands neither topic probably has the 40 unread success claims a paper would need.
- 06:09 to 06:20 UTC. Two fresh critics (a review-methods expert and a lab head, both Claude) rejected the first list of eight checkpoints. Worst points: the yardstick for "full proof" nearly decided the result in advance; readers were asked for too late; some scores had no outcome. The list was rebuilt as six. Second look: both call the design sound and would back it with nine wording fixes, all put in.
- 06:12 UTC. The owner approved a shared framework for research repositories. This repository was rearranged: nothing deleted, history kept, older pages in `old-notes/`. A free check for locked pages was added.
- 06:17 UTC. A fresh agent tried to take over from this repository alone. It could for today's waiting state, but would have had to guess at seven points once work starts. All closed: the words and proof questions moved to `plan/goal.md`, which the drift judge sees; "noticing" was narrowed; the draws, the re-sorting and the choice of topic are now spelled out; unread studies must stay closed.
- 06:21 UTC. Slips it found, corrected in `work/first-looks/`: 14 studies that had been opened were marked unread, and four known papers were counted twice. Corrected first look: the search had found and sorted correctly 16 of 51 known papers on noticing and 39 of 80 on carrying on (the line of 06:05 says 15 of 51 and 40 of 84). The conclusion is the same.
- Correction of times: the entries above that end at 06:20, and the two entries of 06:25 in `decisions.md`, were written before 06:17 UTC; those times were guessed.
- 06:18 UTC. Both critics backed the six checkpoints and gave five last fixes, all put in but one: they wanted the drift judge to see more pages, which the owner's framework rules out. Instead the result must state every earlier change that affects it.
- 06:26 UTC. The same fresh agent looked again: five of its seven points closed, two not fully, and the counts match the data. Its remaining fixes are in: which reviews checkpoint 1 must read, what a "fresh" test paper is, how a topic is chosen, and when an unclear paper counts as a success claim. Checkpoints stay proposed and not started.
- 06:24 UTC. Last look by the fresh agent: no blockers left, the rules are clear enough to be put to the owner. Several fixes are in its own words, so this is not an independent check of them. The entry marked 06:26 was written at 06:23; from here on times come from the clock. Work stops here until the owner decides between report and paper.
- 20:46 UTC. The owner asked whether every research project has its plan drafted and pushed, and whether the setup is the same everywhere. Checked here: everything was pushed. Two things existed only on the temporary machine and are now safe: the screening outcome of all 16,070 records (`work/wide-search/all_records.csv`) and the reading notes behind the report (a private page of the owner). Nothing was started.
- 20:54 UTC. Applied the owner's common format: `log/old-notes/` deleted (still in the git history), `plan/goal.md` and `plan/design.md` renamed to `GOAL.md` and `DESIGN.md`, README rewritten, research skill added as it is. Older lines in these logs use the old names. `work/trial-search/` stays, because the wide search started from its records.

# Abstract screening rules (written 2026-12-28 05:12 UTC, before any abstract of this set was judged)
Report question: how good are AI agents at each step of a ladder, and where is a person still needed?
S1 find a bug or usability problem in running software | S2 repeat or explain a bug | S3 fix it | S4 check the fix, review agent work | S5 notice a missing feature or unstated need, propose what to build |
S6 build a feature or a whole app/repository | S7 keep a product or code base going over many rounds, or an agent/harness improving itself.
Each record: number|steps from the search|year|venue|title, then the start of its abstract.
KEEP if title and abstract show EVIDENCE (measured result: benchmark, experiment, field or repository study, user study, industrial report; or a review of such) on an LLM or AI agent doing S1 to S7 for software,
or acting as a software user, or judging software work.
LEAVE OUT, first reason that fits: A not about S1-S7 for software; B no measured result (vision, proposal, demo, tutorial); C small code snippets only (function level); D training method, no new evidence on a step;
E security attack/vulnerability only; F other field (hardware, data science, robotics, medicine, education, chat); G no LLM/agent; H not a paper or unreadable.
Quality hint, not a reason to leave out: a title from an unknown outlet with grand claims and no numbers is B.
OUTPUT, one line per record, for EVERY record: number|K or reason letter|step(s)|type (bench/tool/field/user/industry/review)|read
 read = 1 must be read in full (it changes the answer for a step: independent, large, recent, real software, whole loops, S5 or S7; at most 25 per file), 2 useful, 3 only to be listed. For left-out records write only number|letter

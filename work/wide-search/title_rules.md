# Title screening rules (written 2026-12-28 05:13 UTC, before any title was judged)
The report: how good are AI agents at each step of a ladder: S1 find a bug or usability problem in running software -> S2 repeat/explain a bug -> S3 fix it -> S4 check the fix or review agent work
-> S5 notice a missing feature / unstated need, propose what to build -> S6 build a feature or a whole app/repository -> S7 keep a product or code base going over many rounds, or improve itself.
Each line of your file: number|year|title.
KEEP a title if it plausibly reports EVIDENCE (a benchmark, an experiment, a field study, a user study, an industrial report or a review) on an LLM or AI agent doing one of S1-S7 for software.
Also KEEP: agents acting as users of software; synthetic users; LLM judges of code, apps or UI; studies of agent-written pull requests; productivity or quality after teams adopt coding agents; reward hacking
or false "done" in coding agents; harness comparisons; surveys on any of these.
LEAVE OUT: code completion or small function generation (HumanEval type); training methods for code models with no new evaluation of a step; security attacks on agents; vulnerability detection only; hardware/Verilog;
data-science, SQL, robotics, medicine, education, chatbots; smart contracts; unit tests from code only, unless used to check agent work; theory; opinion pieces without data; news, slides; games unless used for testing.
When unsure from the title: keep.
OUTPUT: one line per kept title: number|step(s)|p  where p = 1 (central: whole ladder steps with real evaluation, S5 to S7, or loops joining steps), 2 (relevant), 3 (unsure).

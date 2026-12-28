# Checkpoint 2: can our questions tell good proof from bad?

**Status: proposed.** Needs: agent only, reading only.

## Question
Do the proof questions in `plan/GOAL.md` separate strong studies from weak ones? Weak spot it shows early: an unfair yardstick that decides the result in advance. Three questions met by 60% of studies each, independently, would leave only 22% passing all three.

## Prediction
Some known studies pass all three questions, most don't.

## Test
For each topic, take the studies marked "Read in full" in `work/evidence/all_sources.csv` (step 5 is noticing, step 7 carrying on). Leave out reviews (papers whose main data are other papers) and those that aren't relevant by `plan/GOAL.md`. Shuffle the rest with seed 20261228, take the first 20 and answer the three questions. If fewer than 20 are left, ask the owner.

## Pass rule
Each topic is judged alone. Look at "stop" first.
- **Stop:** every question gets the same answer in 18 or more of the 20. The topic is dropped; if both are, the paper ends.
- **Go:** 2 to 14 of the 20 pass all three.
- **Change:** anything else. "Full proof" is dropped, each question is reported alone, and checkpoint 5 gets no main sentence.

## Result
Not run.

## Decision
None yet.

## Next
Checkpoint 3. There is no point in counting studies for a yardstick that can't measure.

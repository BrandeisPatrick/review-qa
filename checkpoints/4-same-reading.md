# Checkpoint 4: do two people see the same thing in a study?

**Status: proposed.** Needs: two readers who took no part, and a third person who settles differences.

## Question
Do two people, working apart and without our answers, sort and judge studies the same way, and do they find the proof questions fair? Weak spot it shows early: fuzzy words, unfair questions, and trust in Claude's reading.

## Prediction
Yes, after one question is reworded. Claude does worse than either person.

## Test
1. Before seeing the proof questions, each reader names five studies they find convincing and five they find weak, from anywhere. The other reader then scores them.
2. Each says for every proof question whether a claim can do without it.
3. Both sort 100 random abstracts: 50 we kept and 50 near misses, that is records from `work/wide-search/all_records.csv` left out by title or abstract, whose abstract names agents, software and the topic. Relevant? Success claim?
4. Both answer the proof questions for 30 studies that were already read here.

## Pass rule
- **Sorting:** the same answer on 85 of 100 abstracts, for "relevant" and for "success claim", and in two of three cases where either says yes, both do. They want back at most 3 of the 50 near misses.
- **Reading:** for each proof question, the same answer in 26 of 30, and in two of three cases where either says yes, both do.
- **Fairness:** at least 8 of the 10 convincing studies show full proof, and at least 8 of the 10 weak ones don't.

If checkpoint 2 dropped "full proof", fairness is not scored.

What follows:
- **Go:** all three hold.
- **Change:** a question both call unnecessary is dropped; if only one does, the third person decides. A question that fails is reworded once and tried on 15 other studies, passing at 13. If sorting fails or more than 3 are wanted back, the sorting is redone once and checkpoint 3 is counted again. If fairness fails, the questions are reworded once; if it fails again, "full proof" is dropped as in checkpoint 2. If a question was dropped or reworded, checkpoint 2 is repeated before the lock; if that drops the chosen topic, the paper ends.
- **Stop:** fewer than two proof questions survive, or sorting fails twice.

Whatever comes out, the paper prints how many studies we probably missed.

## Result
Not run. Known from elsewhere: in the audit arXiv 2610.27610 an AI reader matched the settled answer in 81% of 900 cases. Where it and a person differed, a third reader sided with the person in 174 of 177.

## Decision
None yet.

## Next
The lock, then checkpoint 5. This needs people, so it comes after everything that is free. It comes before the main count, because a count is worth nothing if two people count differently.

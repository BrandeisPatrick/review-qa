# Checkpoint 3: are there enough studies, and do we find them?

**Status: proposed.** Needs: agent only, reading only. The owner, if possible, for access to paid paper databases.

## Question
Does at least one topic have enough unread success claims, and does our search find most of what exists? Weak spot it shows early: a topic that sounds big but is nearly empty, and a review of only what was easy to find.

## Prediction
As the search stands, neither topic has 40. After the repair, at least one has.

## Test
1. Repair the search with the known papers it missed. Then sort all kept records again by the words in `plan/goal.md`. What is left for a topic is its final list. Reviews that the repaired search adds go through the rule of checkpoint 1 before a topic is chosen.
2. Test it once, on 40 fresh papers per topic, collected from 2026 conference lists and citation links by a helper who never saw the search words. If fewer exist, use the same shares, rounded up, but never fewer than 20 papers. "Fresh" means: not in `work/first-looks/known_papers_found.csv`; being in our list is no reason to leave a paper out. "Found" means: in our final list for that topic.
3. Count every unread success claim in the final list; no sampling.

## Pass rule
Each topic is judged alone.
- **Go:** 32 of 40 found (80%), and 40 unread success claims: 30 to read and 10 in reserve for studies that turn out not to fit.
- **Change:** 40 claims, but only 20 to 31 of 40 found. The paper speaks only for the databases searched and prints the miss rate.
- **Stop:** fewer than 40 claims, fewer than 20 of 40 found, or fewer than 20 test papers. The topic is dropped; if both are, the paper ends and at most a short position paper remains.

Topics that stopped are out. If both are left, the one that kept "full proof" at checkpoint 2 beats the one that lost it; then "go" beats "change"; then the one with more unread success claims is taken.

## Result
Not run. First look, which doesn't count as the test (one Claude reader, 30 random abstracts per topic, data in `work/first-looks/`):

| | Noticing | Carrying on |
|---|---|---|
| Known papers the search found and sorted correctly | 16 of 51 | 39 of 80 |
| Studies in our list, reviews left out | 182 | 492 |
| of these unread | 151 | 410 |
| Relevant in the sample | 7 of 30 | 5 of 30 |
| Success claims in the sample | 4 of 30 | 2 of 30 |
| Unread success claims this suggests | about 20 (8 to 45) | about 27 (8 to 87) |

The lists were sorted by an older, different definition, and 12 of the 30 on carrying on were about agents that improve themselves, which are out.

## Decision
None yet.

## Next
Checkpoint 4. This is the last step that takes nobody's time.

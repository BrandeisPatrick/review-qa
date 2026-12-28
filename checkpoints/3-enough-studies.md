# Checkpoint 3: are there enough studies, and do we find them?

**Status: proposed.** Needs: agent only, reading only. The owner, if possible, for access to paid paper databases.

## Question
Does at least one topic have enough unread success claims, and does our search find most of what exists? Weak spot it shows early: a topic that sounds big but is nearly empty, and a review of only what was easy to find.

## Prediction
As the search stands, neither topic has 40. After the repair, at least one has.

## Test
1. Repair the search with the known papers it missed.
2. Test it once, on 40 fresh papers per topic, collected from 2026 conference lists and citation links by a helper who never saw the search words. If fewer exist, use the same shares, but never fewer than 20 papers. "Found" means: in our final list for that topic.
3. Count the unread success claims in the final list.

## Pass rule
Each topic is judged alone.
- **Go:** 32 of 40 found (80%), and 40 unread success claims: 30 to read and 10 in reserve for studies that turn out not to fit.
- **Change:** 40 claims, but only 20 to 31 of 40 found. The paper speaks only for the databases searched and prints the miss rate.
- **Stop:** fewer than 40 claims, fewer than 20 of 40 found, or fewer than 20 test papers. The topic is dropped; if both are, the paper ends and at most a short position paper remains.

If both topics pass, the one with more unread success claims is taken.

## Result
Not run. First look, which doesn't count as the test (one Claude reader, 30 random abstracts per topic, data in `work/first-looks/`):

| | Noticing | Carrying on |
|---|---|---|
| Known papers the search found and sorted correctly | 15 of 51 | 40 of 84 |
| Studies in our list, reviews left out | 182 | 492 |
| of these unread | 156 | 419 |
| Relevant in the sample | 7 of 30 | 5 of 30 |
| Success claims in the sample | 4 of 30 | 2 of 30 |
| Unread success claims this suggests | about 21 (8 to 46) | about 28 (8 to 89) |

## Decision
None yet.

## Next
Checkpoint 4. This is the last step that takes nobody's time.

# Checkpoint 1: has someone already answered it?

**Status: proposed.** Needs: agent only, reading only.

## Question
Is the question in `plan/GOAL.md` still open for at least one of its two topics? Weak spot it shows early: calling something new after a poor search.

## Prediction
Both topics are free.

## Test
Read every review our search kept on the two topics (43, marked `is_review` in `work/first-looks/pool_two_topics.csv`), plus every review with step 5 or 7 in `work/evidence/all_sources.csv` (a review is a paper whose main data are other papers; list the chosen ones under Result), plus arXiv 2612.11858, and search for newer ones. If a review can't be opened and its abstract suggests that it might take a topic, ask the owner for access before deciding.

## Pass rule
A review has taken a topic if it covers the topic and judges the proof study by study, unless more than half of our relevant studies on that topic are newer than its search. For this rule the relevant studies are the topic's rows in `work/first-looks/pool_two_topics.csv` that are not reviews, judged by abstract with the words of `plan/GOAL.md`.
- **Go:** at least one topic is free.
- **Change:** one is taken; it is dropped.
- **Stop:** both are taken.

## Result
Not run. First look, which doesn't count as the test:
- "Agents that improve themselves" is taken: an audit of 114 studies, October 2026 (arXiv 2610.27610). It sat unread in our own search results until after the report was finished.
- The nearest wide survey is arXiv 2612.11858 (344 studies on trust in coding agents). Of the other arXiv papers we had read in full, it cites 2 of 50 on noticing and 3 of 79 on carrying on.
- Of the 43 reviews, one has been read in full and three in part.

## Decision
None yet.

## Next
Checkpoint 2. This one comes first because it costs only reading and can end the paper.

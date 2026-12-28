# Plan

Version of 28 December 2026. **Not approved as a goal. The owner decides the points under "Open decisions".**

## Question
How far do AI agents get on each step of software quality work, and what does a person still have to do? The interest is the newest kind of work, where an agent doesn't only report a problem but fixes it, builds what is missing and carries the product on.

## The seven steps
| Step | Question asked of every study |
|---|---|
| 1 Find | Does it find a bug or a usability problem by using the product? |
| 2 Explain | Can it repeat the bug or show its cause? |
| 3 Fix | Does the fix hold? |
| 4 Check | Can it tell whether finished work is right? |
| 5 Notice | Does it see, unasked, what is missing or what people would want? |
| 6 Build | Does it finish a feature or a whole app from written requests? |
| 7 Carry on | Does the product stay sound over many changes? Can the tool improve itself? |

For each step: the best measured result, how sure that is, where it fails, and what a person still does.

The report also answers five questions: driving a product to completion, noticing what is missing, testing and improving itself, acting as a real user from start to end, and judging how something looks.

## Design
1. **Search** open paper indexes with fixed words, one set per step, plus targeted searches for the newest work. Done.
2. **Screen** titles, then abstracts, with rules written beforehand; a second reader repeats a sample. Done.
3. **Read** the most important studies in full and log every source with its reading status. Done for the report.
4. **Write** one page that opens with the answer, with company claims kept apart from outside checks. Done.
5. **Review** by two fresh reviewers, fix, review again. Done, three rounds.
6. **Deliver** to the owner. Done.

No averages are pooled across studies: they measure different things.

## Known limits
- The search service of arXiv refused most requests, so very new papers may be missing. Paid libraries (ACM, IEEE, Scopus, Web of Science) were not searched.
- All reading and screening was done by Claude. No person has checked the numbers.
- Most sources are preprints.

## Open decisions (the owner's)
| Decision | Choices | Recommendation |
|---|---|---|
| Should this become a paper? | no / short position paper / full review | Report first. A full review only if narrowed to steps 5 and 7, where evidence is thin |
| May the report be public? | private / public | Private until a person has checked key numbers |
| A small test of our own? | none / a small one | None now |

### What a full review would need
A search plan fixed and registered beforehand, paid libraries, two human screeners, a quality grade per study, numbers extracted by someone other than Claude, and an answer to the nearest rival: arXiv 2612.11858, a survey of 344 studies on the trustworthiness of coding agents.

## Earlier plan, parked
Before this report the plan was a review paper on two narrower questions: how well agents find functional bugs through the screen, and how well they judge what real people find hard. Two reviewers backed that plan. It was never approved. What it found stays valid: nobody has published a set where real users, current agents and an ordinary automatic checker were all tried on the same apps, beyond very small ones. The trial search for it is in `trial-search/`.

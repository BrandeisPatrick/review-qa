# Data card of the private dataset

A copy, so that anyone can see what the dataset holds without opening it. The original is the `README.md` of the Hugging Face dataset `BrandeisPatrick/review-qa-private`; if they differ, the original is right.

How good are AI agents at testing a software product and developing it further by themselves? This private data set holds what was read, found and noted for that question up to 28 December 2026. The plan, checkpoints and logs are in the public repository `BrandeisPatrick/review-qa`; read `AGENTS.md` and `HANDOFF.md` there first.

**Keep this private.** It holds abstracts and paper texts that belong to others, reviewers' notes and an unpublished report.

## Start here

```python
from datasets import load_dataset
sources = load_dataset("BrandeisPatrick/review-qa-private", "sources", split="train")
```

| Table | Rows | Holds |
|---|---|---|
| `sources` | 1,061 | One row per source read or logged |
| `findings` | 96 | One row per statement in the report, with its sources |
| `corrections` | 82 | Errors that reviewers found in earlier versions of the report and in the notes |
| `notes` | 2,850 | Reading notes, one row per point |
| `search_records` | 16,070 | Every paper the search returned, with what happened to it |
| `known_papers` | 131 | Papers known beforehand, used to test the search |
| `test_sets` | 53 | Outside data sets compared by maker, licence, size and truth |
| `paper_texts` | 288 | Full text of papers read that carry an open licence |

Every table joins on `source_id`; `search_records` also has `record_id`.

- **What do we claim, and from where?** `findings`, then `sources`.
- **What does a paper say?** `notes` filtered by `source_id`, then `corrections`, then the paper itself.
- **What is still unread on the two topics of the possible paper?** `search_records` where `topics` is not empty and `is_review` and `full_text_opened` are false; count each `same_study_as` pair once. Don't open these texts before the owner has decided and the plan is locked: the test needs studies nobody has read.

## How far to trust it

- Claude did all searching, reading, labelling and reviewing, and Claude is among the agents studied. No person has checked a number yet.
- `notes` are as written while reading. Where a note and `corrections` disagree, `corrections` is right. Take a number for publication only from the paper itself.
- 1,810 of 2,850 notes have a source: 1,180 name it themselves, the rest were matched by name, code or heading, and some of those matches are wrong. The others are advice, search notes or summaries.
- `stake` was checked for the 93 cited sources only.

## Licences and allowed use

- `licence` and `allowed_use` stand on each source and each kept record. They come from OpenAlex, which copies them from the publisher or arXiv. Look at the paper's own page before reusing text.
- `paper_texts` holds only papers with an open licence. Those marked `nd` may be shared only unchanged, those marked `nc` only without commercial use.
- Abstracts are for private screening only.
- Notes, labels, findings and corrections were written by Claude. Ask the owner before training any model on them: Anthropic's usage policy limits that.

## What is missing

- **Text of 332 of the 620 sources read:** no open licence was found, or it is a web page. The links are there.
- **Reading:** 366 sources were read as abstracts only and 75 were never opened. 17 have no link.
- **Licence:** none found for 497 of 1,061 sources and 1,152 of 2,747 kept records. The dropped records were not looked up.
- **Abstracts:** 1,184 of 16,070 records have none.
- **The search itself:** it missed many papers we already knew. It found and sorted correctly 17 of 51 on noticing and 39 of 80 on carrying on (`known_papers`). It ends on 28 December 2026.
- **Labels for the possible paper:** only 60 abstracts were tried. No study has been scored with the three proof questions, and no person has labelled anything.
- **Outside test sets:** listed and compared, not downloaded or run.
- **Results of our own:** none. No experiment was run.

## Columns

<details><summary>sources</summary>

| Column | Meaning |
|---|---|
| `source_id` | key used in all tables |
| `also_logged_as` | other names under which the same paper was logged |
| `title` | full title where an index had it |
| `short_name` | name used in the report and notes |
| `authors` | authors |
| `date` | first posted: month from the arXiv number, else the date in OpenAlex |
| `year` | year |
| `venue` | venue |
| `url` | url |
| `place_if_no_link` | where it was seen when no link is known |
| `arxiv_id` | arxiv id |
| `doi` | doi |
| `steps` | steps of the ladder it speaks to: 1 find, 2 explain, 3 fix, 4 check, 5 notice, 6 build, 7 carry on |
| `read_status` | full = main text, part, abstract, not opened |
| `stake` | outside, stake (company with something to sell or its own test), own (makers testing their own tool) |
| `stake_basis` | checked for the report, or only the reader's first label |
| `claude_role` | whether Claude is tested, judges or takes no part; filled for cited sources |
| `cited_in_report` | cited in report |
| `where_the_number_stands` | table or section of the quoted number; filled for cited sources |
| `record_id` | row in `search_records` |
| `licence` | licence of the paper, empty when none was found |
| `licence_basis` | licence basis |
| `allowed_use` | what the licence lets you do with the text |
| `notes` | number of notes on it |
| `text_included` | whether `paper_texts` holds its text |

</details>

<details><summary>findings</summary>

| Column | Meaning |
|---|---|
| `finding_id` | finding id |
| `section` | section |
| `subsection` | subsection |
| `statement` | the sentence or table row as in the report |
| `source_ids` | source ids |
| `sources` | sources |
| `places` | where each number stands in its source |
| `checked_by` | checked by |

</details>

<details><summary>corrections</summary>

| Column | Meaning |
|---|---|
| `correction_id` | correction id |
| `source_id` | source id |
| `source` | source |
| `short_name` | short name |
| `wrong_statement` | wrong statement |
| `right_statement` | right statement |
| `place` | place |
| `kind` | kind |
| `still_in_notes` | note files that still carry the error; empty when only an earlier report did |
| `checked_in_paper` | checked in paper |

</details>

<details><summary>notes</summary>

| Column | Meaning |
|---|---|
| `note_id` | note id |
| `written_for` | report, or first plan (parked) |
| `topic` | the original file name |
| `topic_title` | topic title |
| `section` | section |
| `text` | text |
| `source_ids` | the note itself names the link or number of the source |
| `source_ids_inferred` | mentioned by name or code, or taken from the heading above; some are wrong, so check before you rely on one |

</details>

<details><summary>search_records</summary>

| Column | Meaning |
|---|---|
| `record_id` | same as `id` in the public `all_records.csv` |
| `title` | title |
| `abstract` | abstract |
| `date` | date |
| `venue` | venue |
| `types` | types |
| `arxiv_id` | arxiv id |
| `doi` | doi |
| `found_by` | openalex, or the earlier trial search |
| `searched_for` | step whose search words found it |
| `outcome` | outcome |
| `reason` | why it was dropped |
| `steps` | steps given to kept papers |
| `kind` | bench, tool, field study, user study, industry report or review |
| `reading_priority` | 1 highest |
| `topics` | noticing, carrying on, or both: the two topics of the possible paper |
| `is_review` | is review |
| `full_text_opened` | full text opened |
| `source_id` | row in `sources` |
| `first_look_tests_it` | label in the 60-abstract first look |
| `first_look_claims_success` | same |
| `same_study_as` | another version of the same study, matched by title, abstract and authors |
| `licence` | licence |
| `licence_looked_up` | only kept papers were looked up |
| `abstract_use` | abstract use |

</details>

<details><summary>known_papers</summary>

| Column | Meaning |
|---|---|
| `topic` | topic |
| `title` | title |
| `arxiv_id` | arxiv id |
| `source_id` | source id |
| `returned_by_search` | returned by search |
| `kept` | kept |
| `sorted_into_this_topic` | sorted into this topic |

</details>

<details><summary>test_sets</summary>

| Column | Meaning |
|---|---|
| `set_id` | set id |
| `group` | group |
| `name` | name |
| `links` | links |
| `licence_and_allowed_use` | licence and allowed use |
| `size` | size |
| `truth` | real or planted, and who labelled it |
| `people_or_checker_on_same_app` | people or checker on same app |
| `open_and_runnable` | open and runnable |
| `fit_for_the_first_plan` | F = functional bugs, U = what people find hard |
| `how_checked` | GIT, HF, ZEN, PAGE, DL = opened; PAPER-FULL, PAPER-PART = read |
| `source_ids` | source ids |
| `checked_on` | checked on |

</details>

<details><summary>paper_texts</summary>

| Column | Meaning |
|---|---|
| `source_id` | source id |
| `title` | title |
| `authors` | authors |
| `url` | url |
| `version` | arXiv version read |
| `licence` | licence |
| `allowed_use` | allowed use |
| `read_status` | read status |
| `pages` | pages |
| `text` | plain text with page marks |
| `pdf_sha256` | pdf sha256 |

</details>

## Original files

The tables above are built from these; use them only to check something.

| Folder | Holds |
|---|---|
| `report/` | the finished report as a web page, its source list, and the files that build it |
| `checkpoints-page/` | the overview page of the six proposed checkpoints |
| `notes/` | the notes as files: `report/`, `source-lists/`, and `first-plan/` for the parked first plan |
| `first-plan/` | that plan, its draft goal and its table of comparisons |
| `reviews/` | what the reviewers wrote about the report and the checkpoints |
| `search/` | raw answers of the paper indexes, screening marks, the trial search |
| `build/` | the scripts that made the tables; their paths point to a temporary machine |

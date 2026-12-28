# Sources

- `cited_sources.csv`: the 93 sources the report cites, with who wrote them, whether they have a stake, whether Claude is tested or judges, and where the quoted number stands.
- `all_sources.csv`: every source logged while reading (1,063), with its reading status. Two papers are logged twice under different names; the private dataset merges them. `stake_if_cited` is filled only for sources the report cites; `place_if_no_link` says where a source without a link was found.

Steps: 1 find, 2 explain, 3 fix, 4 check, 5 notice, 6 build, 7 carry on. No abstracts or full texts are stored here.

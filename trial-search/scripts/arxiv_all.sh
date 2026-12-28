#!/bin/bash
# usage: arxiv_all.sh VERSION KIND NPARTS   (splits the AI block, because long queries time out with HTTP 500)
cd /tmp/claude-0/s/320286942917/scratchpad/trial/raw
for i in $(seq 0 $(($3-1))); do python3 -I /tmp/claude-0/s/320286942917/scratchpad/trial/scripts/arxiv_run.py $1 $2 /tmp/claude-0/s/320286942917/scratchpad/trial/raw/arxiv_$1_$2 0 10 200 $i $3; sleep 6; done; echo DONE $1 $2

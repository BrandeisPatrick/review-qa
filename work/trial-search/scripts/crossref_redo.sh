#!/bin/bash
cd /tmp/claude-0/s/320286942917/scratchpad/trial/raw
while pgrep -f "crossref_run.py" >/dev/null; do sleep 2; done
python3 -I /tmp/claude-0/s/320286942917/scratchpad/trial/scripts/crossref_run.py F /tmp/claude-0/s/320286942917/scratchpad/trial/raw/crossref_F 200 0,2,3; sleep 3
python3 -I /tmp/claude-0/s/320286942917/scratchpad/trial/scripts/crossref_run.py U /tmp/claude-0/s/320286942917/scratchpad/trial/raw/crossref_U 200 5
echo DONE

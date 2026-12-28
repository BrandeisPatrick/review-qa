#!/bin/bash
cd /tmp/claude-0/s/320286942917/scratchpad/trial/raw
R="python3 -I /tmp/claude-0/s/320286942917/scratchpad/trial/scripts/arxiv_adapt.py V3"; O=/tmp/claude-0/s/320286942917/scratchpad/trial/raw/arxiv_V3
$R F 1 ${O}_F; $R F 2 ${O}_F; $R U 2 ${O}_U; $R U 3 ${O}_U; echo ALLDONE

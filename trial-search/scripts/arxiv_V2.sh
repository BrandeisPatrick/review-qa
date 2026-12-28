#!/bin/bash
cd /tmp/claude-0/s/320286942917/scratchpad/trial/raw
R="python3 -I /tmp/claude-0/s/320286942917/scratchpad/trial/scripts/arxiv_adapt.py V2"; O=/tmp/claude-0/s/320286942917/scratchpad/trial/raw/arxiv_V2
$R U 1 ${O}_U; $R U 0 ${O}_U; $R F 0 ${O}_F

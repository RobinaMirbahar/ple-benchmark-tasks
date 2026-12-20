#!/usr/bin/env bash
set -euo pipefail
mkdir -p /logs/verifier
SCORE=$(python3 /tests/grader.py | awk '{print $2}')
echo "${SCORE:-0.0}" > /logs/verifier/reward.txt
echo "Final score: ${SCORE:-0.0}"

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHONPATH=src python3 -m zero_track.pipeline_demo --results-dir examples/sample_results
echo "See examples/sample_results/triage/OPEN_FIRST.md"

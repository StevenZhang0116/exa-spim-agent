#!/bin/bash
# Declared merge candidates near capsule merge sites, cut on one search brain and judged by the
# capsule (candidate/discovery/replay_cuts.py), on a compute node, from anywhere:
#
#     bash candidate/discovery/replay_cuts_brain.sh 754613 \
#         > candidate/discovery/results/logs/replay_cuts_754613.log 2>&1
#
# The two cut graphs are written in panda, then the capsule runs on both in its own environment
# (never mix the two), side by side with four threads each. After a run only its small files stay:
# the capsule's fragment archives and the cut graph are deleted, and the same command writes them
# again. Afterwards, for all brains: python candidate/discovery/replay_cuts.py --summarize
#
# With the name of a merge run as a second argument the cuts are made at nodes of that run's chosen
# rule (replay_cuts.py --run), on the graphs won and kept, under results/replay_cuts/<run>/:
#
#     bash candidate/discovery/replay_cuts_brain.sh 754613 merge_trial10 \
#         > candidate/discovery/results/logs/replay_cuts_merge_trial10_754613.log 2>&1
#
# and afterwards: python candidate/discovery/replay_cuts.py --summarize --run merge_trial10
set -euo pipefail

BRAIN=$1
RUN=${2:-}
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
OUT=$REPO/candidate/discovery/results/replay_cuts/${RUN:+$RUN/}$BRAIN
GRAPHS="at_site near"
if [ -n "$RUN" ]; then GRAPHS="won kept"; fi
PANDA=${PANDA_PYTHON:-/home/zihan.zhang/.conda/envs/panda/bin/python}
CAPSULE=${CAPSULE_PYTHON:-/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/arborist_eval/bin/python}
# The capsule's Python must not see ~/.local; a few numerical threads per run, so that runs can go side by side.
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd "$REPO"
printf '\n===== %s  %s  the cut graphs =====\n' "$BRAIN" "$(date '+%F %T')"
"$PANDA" -u candidate/discovery/replay_cuts.py --brain "$BRAIN" ${RUN:+--run "$RUN"}

judge() {       # the capsule on one cut graph; its console goes to capsule.log beside the graph
    local graph=$OUT/$1
    if "$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --overwrite \
            --fragments "$graph/fragments.zip" --out "$graph/capsule" > "$graph/capsule.log" 2>&1; then
        rm -rf "$graph/capsule/original/original_fragments" "$graph/capsule/original/original_fragments_with_merges.zip" \
            "$graph/fragments.zip"
        printf '%s  %s/%s done\n' "$(date '+%T')" "$BRAIN" "$1"
    else
        printf '%s  %s/%s FAILED, see capsule.log there\n' "$(date '+%T')" "$BRAIN" "$1"
        return 1
    fi
}

printf '\n===== %s  %s  the capsule on each graph =====\n' "$BRAIN" "$(date '+%F %T')"
PIDS=()
for name in $GRAPHS; do
    judge "$name" &
    PIDS+=($!)
done
STATUS=0
for pid in "${PIDS[@]}"; do wait "$pid" || STATUS=1; done
printf '\n===== %s  %s  done (status %s) =====\n' "$BRAIN" "$(date '+%F %T')" "$STATUS"
exit "$STATUS"

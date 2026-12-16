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
#     bash candidate/discovery/replay_cuts_brain.sh 754613 <merge run> \
#         > candidate/discovery/results/logs/replay_cuts_<merge run>_754613.log 2>&1
#
# and afterwards: python candidate/discovery/replay_cuts.py --summarize --run <merge run>
#
# A third argument names the version of segmentation_skeleton_metrics (candidate/capsule_version.py:
# old, the capsule's own, when it is absent, or new; "" as the second argument for no run). The sites,
# the pack and the capsule that judges are then of that version, under results/replay_cuts_<commit>/:
#
#     bash candidate/discovery/replay_cuts_brain.sh 754613 "" new \
#         > candidate/discovery/results/logs/replay_cuts_4d3b20a_754613.log 2>&1
#
# and afterwards: python candidate/discovery/replay_cuts.py --summarize --metric new
set -euo pipefail

BRAIN=$1
RUN=${2:-}
METRIC=${3:-old}
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
PANDA=${PANDA_PYTHON:-/home/zihan.zhang/.conda/envs/panda/bin/python}
# The python of the version's environment, its script in evaluation/ and the capsule's output folder.
read -r ENVIRONMENT SCRIPT FOLDER < <("$PANDA" "$REPO/candidate/capsule_version.py" "$METRIC")
CAPSULE=${CAPSULE_PYTHON:-$ENVIRONMENT}
OUT=$REPO/candidate/discovery/results/replay_cuts${FOLDER#capsule}/${RUN:+$RUN/}$BRAIN
GRAPHS="at_site near"
if [ -n "$RUN" ]; then GRAPHS="won kept"; fi
# The capsule's Python must not see ~/.local; a few numerical threads per run, so that runs can go side by side.
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd "$REPO"
printf '\n===== %s  %s  the cut graphs =====\n' "$BRAIN" "$(date '+%F %T')"
"$PANDA" -u candidate/discovery/replay_cuts.py --brain "$BRAIN" ${RUN:+--run "$RUN"} --metric "$METRIC"

judge() {       # the capsule on one cut graph; its console goes to capsule.log beside the graph
    local graph=$OUT/$1
    if "$CAPSULE" -s -u "evaluation/$SCRIPT" --brain "$BRAIN" --overwrite \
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

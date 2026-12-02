#!/bin/bash
# Kept split candidates of chosen rules, joined on one search brain and judged by the capsule
# (candidate/discovery/README.md), on a compute node, from anywhere:
#
#     bash candidate/discovery/replay_brain.sh 754613 split_trial01 split_trial02 \
#         > candidate/discovery/results/logs/replay_754613.log 2>&1
#     REPLAY_GRAPHS=joined_at_splits bash candidate/discovery/replay_brain.sh 754613 split_trial01
#     bash candidate/discovery/replay_brain.sh --random-place 754610 split_trial04      # the control
#
# The joined graphs are written in panda (replay_joins.py), then the capsule runs on each in its own
# environment (never mix the two), REPLAY_JOBS of them at a time (default 5, four threads each).
# REPLAY_GRAPHS names the graphs (default all three: joined, joined_s50, joined_at_splits). The
# declared rule's joined and joined_s50 are the runs of candidate/results/ and are not made again;
# its joined_at_splits is written and judged here. A graph that has its capsule result is left
# alone. After a run only its small files stay: the capsule's fragment archives and the joined graph
# are deleted, and the same command writes them again.
# Afterwards, for all brains: python candidate/discovery/replay_joins.py --summarize
set -euo pipefail

PLACE=()
SUFFIX=""
GRAPHS=${REPLAY_GRAPHS:-joined joined_s50 joined_at_splits}
if [ "$1" = "--random-place" ]; then PLACE=(--random-place); SUFFIX=_random_place; GRAPHS=joined; shift; fi
BRAIN=$1; shift
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
OUT=$REPO/candidate/discovery/results/replay
PANDA=${PANDA_PYTHON:-/home/zihan.zhang/.conda/envs/panda/bin/python}
CAPSULE=${CAPSULE_PYTHON:-/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/arborist_eval/bin/python}
# The capsule's Python must not see ~/.local; a few numerical threads per run, so that runs can go side by side.
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
export BRAIN CAPSULE OUT

cd "$REPO"
printf '\n===== %s  %s  the joined graphs =====\n' "$BRAIN" "$(date '+%F %T')"
# shellcheck disable=SC2086
"$PANDA" -u candidate/discovery/replay_joins.py --brain "$BRAIN" --runs "$@" --graphs $GRAPHS "${PLACE[@]}"

judge() {       # the capsule on one joined graph; its console goes to capsule.log beside the graph
    local graph=$1
    if "$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --overwrite \
            --fragments "$graph/fragments.zip" --connections "$graph/fragments_connections.txt" \
            --out "$graph/capsule" > "$graph/capsule.log" 2>&1; then
        rm -rf "$graph/capsule/original/original_fragments" "$graph/capsule/original/original_fragments_with_merges.zip" \
            "$graph/fragments.zip"
        printf '%s  %s done\n' "$(date '+%T')" "${graph#"$OUT"/}"
    else
        printf '%s  %s FAILED, see capsule.log there\n' "$(date '+%T')" "${graph#"$OUT"/}"
        return 1
    fi
}
export -f judge

printf '\n===== %s  %s  the capsule on each graph =====\n' "$BRAIN" "$(date '+%F %T')"
LINES=("$@")
if [ -z "$SUFFIX" ]; then LINES=(declared "$@"); fi
for run in "${LINES[@]}"; do
    for name in $GRAPHS; do
        # the declared rule's joined and joined_s50 are the runs of candidate/results/
        if [ "$run" = declared ] && [ "$name" != joined_at_splits ]; then continue; fi
        graph=$OUT/$run$SUFFIX/$BRAIN/$name
        if [ -f "$graph/capsule/original/original_results.csv" ]; then rm -f "$graph/fragments.zip"; else printf '%s\n' "$graph"; fi
    done
done | xargs -r -P "${REPLAY_JOBS:-5}" -I{} bash -c 'judge "$1"' _ {}
printf '\n===== %s  %s  done =====\n' "$BRAIN" "$(date '+%F %T')"

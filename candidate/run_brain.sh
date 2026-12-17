#!/bin/bash
# One brain through the steps of candidate/README.md, on a compute node, from anywhere:
#
#     bash candidate/run_brain.sh 802449 > candidate/results/802449.log 2>&1
#
# Steps 1 and 3 run in panda, steps 2 and 4 in the capsule's environment (never mix the two); the
# list of the nodes that reach each merge site, which follows the capsule's first run of step 4, in
# panda again.
# Steps 5 and 6, the comparisons of all brains, are run once afterwards:
# candidate/compare_with_capsule.py --metric old, then candidate/compare_with_reference.py.
#
# A second argument names the version of segmentation_skeleton_metrics the capsule counts with
# (candidate/capsule_version.py: old, the capsule's own, when it is absent, or new). Here the absent
# argument stays old, though the option --metric of the scripts is new without a value since
# 2026-12-16: the run without it is the brain's own run, on which that of another version stands.
#
#     bash candidate/run_brain.sh 802449 new > candidate/results/802449.new.log 2>&1
#
# For another version than the capsule's own only step 4 is run, in that version's environment and
# into folders of its own beside the capsule's. Steps 1 to 3 (candidates, segments, graphs) are
# those of the brain's run without the argument, which no version of the metric changes; step 5
# then takes the same name (compare_with_capsule.py --metric new, or no option).
set -euo pipefail

BRAIN=$1
METRIC=${2:-old}
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
OUT=$REPO/candidate/results/$BRAIN
PANDA=${PANDA_PYTHON:-/home/zihan.zhang/.conda/envs/panda/bin/python}
# The python of the version's environment, its script in evaluation/ and the capsule's output folder.
read -r ENVIRONMENT SCRIPT FOLDER < <("$PANDA" "$REPO/candidate/capsule_version.py" "$METRIC")
CAPSULE=${CAPSULE_PYTHON:-$ENVIRONMENT}
# The capsule's Python must not see ~/.local; a few numerical threads per brain, so that brains can run side by side.
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd "$REPO"
mkdir -p "$OUT"
step() { printf '\n===== %s  %s  %s =====\n' "$BRAIN" "$(date '+%F %T')" "$1"; }

if [ "$FOLDER" = capsule ]; then
    step "1 candidates of the declared rules"
    "$PANDA" -u candidate/enumerate_candidates.py --brain "$BRAIN"

    step "2 segments under ground truth, as the capsule labels them"
    "$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --segments-only --out "$OUT/capsule_segments"

    step "3 the cache graph for the capsule, unedited and with the split candidates labeled 1 joined"
    "$PANDA" -u candidate/build_capsule_inputs.py --brain "$BRAIN"
elif [ -f "$OUT/joined_s50/fragments.zip" ]; then
    step "1 to 3 not run for $METRIC: the candidates, segments and graphs of the brain's own run"
else
    echo "$OUT/joined_s50/fragments.zip is missing: bash candidate/run_brain.sh $BRAIN first" >&2
    exit 1
fi

step "4 the capsule on the unedited graph, keeping the places of its splits"
"$CAPSULE" -s -u "evaluation/$SCRIPT" --brain "$BRAIN" --overwrite --split-places \
    --fragments "$OUT/unedited/fragments.zip" --out "$OUT/unedited/$FOLDER"
step "4 the nodes at which a cut removes each of the capsule's merge sites"
"$PANDA" -u candidate/merge_reach.py --brain "$BRAIN" --metric "$METRIC"
for name in joined joined_s50; do
    step "4 the capsule on $name"
    "$CAPSULE" -s -u "evaluation/$SCRIPT" --brain "$BRAIN" --overwrite \
        --fragments "$OUT/$name/fragments.zip" --connections "$OUT/$name/fragments_connections.txt" \
        --out "$OUT/$name/$FOLDER"
done
step "done"

#!/bin/bash
# The test brain of the discovery through the steps that a brain of candidate/ goes through, with
# everything written under candidate/discovery/results/, so that the tables of candidate/ keep their
# eight brains:
#
#     bash candidate/discovery/prepare_test_brain.sh 794495 > candidate/discovery/results/logs/prepare_794495.log 2>&1
#
# Steps 1 to 4 of candidate/README.md (the declared candidates in panda; the segments under ground
# truth and the capsule on the unedited cache graph, with the places of its splits, in the capsule's
# environment; the nodes that reach each of its merge sites in panda), then the brain's arrays and
# truth tables (build_packs.py). No rule of a search is evaluated here.
#
# A second argument names the version of segmentation_skeleton_metrics the capsule counts with
# (candidate/capsule_version.py: old, the capsule's own, when it is absent, or new; the absent
# argument stays old here, as in candidate/run_brain.sh, though the scripts' option --metric is new
# without a value since 2026-12-16: the other version's run stands on the brain's own):
#
#     bash candidate/discovery/prepare_test_brain.sh 794495 new > candidate/discovery/results/logs/prepare_794495_new.log 2>&1
#
# For another version only step 4 and the pack are made, as candidate/run_brain.sh does: the capsule
# of that version on the unedited graph of the brain's own preparation, into a folder beside the
# first, and the pack of that version (results/hidden_<commit>/). It is a measurement on the test
# brain: at the user's word, with a line in results/hidden_use.log first.
set -euo pipefail

BRAIN=$1
METRIC=${2:-old}
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
OUT=$REPO/candidate/discovery/results/test_source/$BRAIN
PANDA=${PANDA_PYTHON:-/home/zihan.zhang/.conda/envs/panda/bin/python}
# The python of the version's environment, its script in evaluation/ and the capsule's output folder.
read -r ENVIRONMENT SCRIPT FOLDER < <("$PANDA" "$REPO/candidate/capsule_version.py" "$METRIC")
CAPSULE=${CAPSULE_PYTHON:-$ENVIRONMENT}
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd "$REPO"
mkdir -p "$OUT"
step() { printf '\n===== %s  %s  %s =====\n' "$BRAIN" "$(date '+%F %T')" "$1"; }

if [ "$FOLDER" = capsule ]; then
    step "1 candidates of the declared rules"
    "$PANDA" -u candidate/enumerate_candidates.py --brain "$BRAIN" --out "$OUT"

    step "2 segments under ground truth, as the capsule labels them"
    "$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --segments-only --out "$OUT/capsule_segments"

    step "3 the cache graph for the capsule"
    "$PANDA" -u candidate/build_capsule_inputs.py --brain "$BRAIN" --results "$OUT"
elif [ -f "$OUT/unedited/fragments.zip" ]; then
    step "1 to 3 not run for $METRIC: the candidates, segments and graph of the brain's own preparation"
else
    echo "$OUT/unedited/fragments.zip is missing: bash candidate/discovery/prepare_test_brain.sh $BRAIN first" >&2
    exit 1
fi

step "4 the capsule on the unedited graph, keeping the places of its splits"
"$CAPSULE" -s -u "evaluation/$SCRIPT" --brain "$BRAIN" --overwrite --split-places \
    --fragments "$OUT/unedited/fragments.zip" --out "$OUT/unedited/$FOLDER"
step "4 the nodes at which a cut removes each of the capsule's merge sites"
"$PANDA" -u candidate/merge_reach.py --brain "$BRAIN" --results "$OUT" --metric "$METRIC"

step "5 arrays and truth tables"
"$PANDA" -u candidate/discovery/build_packs.py --brain "$BRAIN" --source "$OUT" --metric "$METRIC"
step "done"

#!/bin/bash
# One brain through the steps of candidate/README.md, on a compute node, from anywhere:
#
#     bash candidate/run_brain.sh 802449 > candidate/results/802449.log 2>&1
#
# Steps 1 and 3 run in panda, steps 2 and 4 in the capsule's environment (never mix the two); the
# list of the nodes that reach each merge site, which follows the capsule's first run of step 4, in
# panda again.
# Steps 5 and 6, the comparisons of all brains, are run once afterwards:
# candidate/compare_with_capsule.py, then candidate/compare_with_reference.py.
set -euo pipefail

BRAIN=$1
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
OUT=$REPO/candidate/results/$BRAIN
PANDA=${PANDA_PYTHON:-/home/zihan.zhang/.conda/envs/panda/bin/python}
CAPSULE=${CAPSULE_PYTHON:-/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/arborist_eval/bin/python}
# The capsule's Python must not see ~/.local; a few numerical threads per brain, so that brains can run side by side.
export PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4

cd "$REPO"
mkdir -p "$OUT"
step() { printf '\n===== %s  %s  %s =====\n' "$BRAIN" "$(date '+%F %T')" "$1"; }

step "1 candidates of the declared rules"
"$PANDA" -u candidate/enumerate_candidates.py --brain "$BRAIN"

step "2 segments under ground truth, as the capsule labels them"
"$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --segments-only --out "$OUT/capsule_segments"

step "3 the cache graph for the capsule, unedited and with the split candidates labeled 1 joined"
"$PANDA" -u candidate/build_capsule_inputs.py --brain "$BRAIN"

step "4 the capsule on the unedited graph, keeping the places of its splits"
"$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --overwrite --split-places \
    --fragments "$OUT/unedited/fragments.zip" --out "$OUT/unedited/capsule"
step "4 the nodes at which a cut removes each of the capsule's merge sites"
"$PANDA" -u candidate/merge_reach.py --brain "$BRAIN"
for name in joined joined_s50; do
    step "4 the capsule on $name"
    "$CAPSULE" -s -u evaluation/run_capsule_original.py --brain "$BRAIN" --overwrite \
        --fragments "$OUT/$name/fragments.zip" --connections "$OUT/$name/fragments_connections.txt" \
        --out "$OUT/$name/capsule"
done
step "done"

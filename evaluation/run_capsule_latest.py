"""Run the capsule's evaluation with the newest ``segmentation_skeleton_metrics`` on our own inputs.

``run_capsule_original.py`` in the capsule's environment (``conda_envs/arborist_eval``, the package at
``478aede``, the commit the capsule fixes) is the control. This script is the other arm: the same
program, options and inputs in a second environment (``conda_envs/arborist_eval_4d3b20a``) that differs
in one package, ``segmentation_skeleton_metrics`` at ``4d3b20a`` (version 5.11.0, 2026-12-08). There the
merge search was replaced (``c738326``: junctions, other distances) and a count of self merges was added
(``5fef934``). Give each arm its own ``--out``; the two can run at the same time, and
``compare_capsule_runs.py`` compares their outputs.

One thing differs from the control. The capsule's ``main.py`` wraps the package's
``MergeCountMetric.record_merge_site`` to drop the sites of a reviewed ignore list, and the package now
calls that method with a further argument (``component_id``), which the wrapper does not take. Our runs
have no ignore list, so the wrapper only passes every site on; the package's own method is put back
before the evaluation and ``run_info.json`` says so under ``adaptations``. No file of the capsule or of
a package is changed. The script stops in an environment that holds another commit of the package.

Run on a compute node, from the repository root, with the options of ``run_capsule_original.py``:

    ENV=/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/arborist_eval_4d3b20a
    PYTHONNOUSERSITE=1 $ENV/bin/python -s -u evaluation/run_capsule_latest.py --brain 754610 --overwrite \\
        --split-places --fragments candidate/results/754610/unedited/fragments.zip \\
        --out candidate/results/754610/unedited/capsule_4d3b20a
"""
import json
import sys

import run_capsule_original as control

COMMIT = "4d3b20aa4ddb16c0fff0829b4e96dd116c06cc8d"
ADAPTATION = ("MergeCountMetric.record_merge_site: the package's own method in place of the capsule's wrapper, "
              "which does not take the component_id the package passes (no ignore list, so the wrapper only "
              "passed every site on)")


def main():
    installed = control.installed_commits()["segmentation_skeleton_metrics"]["commit"]
    if installed != COMMIT:
        sys.exit(f"segmentation_skeleton_metrics is at {installed} in this environment, not at {COMMIT}: "
                 "use the python of conda_envs/arborist_eval_4d3b20a")
    sys.dont_write_bytecode = True          # as in the control: nothing is written into the capsule snapshot
    sys.path.insert(0, str(control.CAPSULE_CODE))
    import main as capsule                  # importing it wraps record_merge_site
    capsule._ssm.MergeCountMetric.record_merge_site = capsule._orig_record_merge_site

    control.main()                          # finds the capsule's module already imported
    options = control.parse_args()
    if not options.segments_only:           # the control writes run_info.json at the end of a full run
        info = options.out.resolve() / "run_info.json"
        record = json.loads(info.read_text())
        record["adaptations"].append(ADAPTATION)
        info.write_text(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
